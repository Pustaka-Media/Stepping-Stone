<h1>Streaming: Kafka dan Flink</h1>

<h2>Daftar Bab Buku 14</h2>

<p><strong>Batas Cakupan:</strong> Streaming (Kafka: topic, partition, consumer group; Flink: window, watermark; Spark Streaming); aplikasi (real-time analytics, fraud detection, IoT); aplikasi di industri. TIDAK membahas ETL batch (dibahas di Buku 13)</p>

<details>
<summary><h2>Bab 1: Paradigma Pemrosesan Aliran Data (Stream Processing)</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka memetakan perbedaan fundamental antara pemrosesan aliran tak terbatas dan pemrosesan batch, peran log append-only, pola arsitektur Kappa vs Lambda, semantik pengiriman, serta dualitas stream-table sebagai landasan teknis seluruh buku.</p>
<details>
<summary><h3>A. Stream Tak Terbatas vs Batch Terbatas dan Spektrum Latensi</h3></summary>
<p><strong>Catatan:</strong> Membandingkan karakteristik dataset tak terbatas (unbounded) terhadap dataset terbatas (bounded).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan kebutuhan bisnis yang mensyaratkan pemrosesan streaming berlatensi rendah dibanding batch terjadwal.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sifat data bounded vs unbounded dan pemicu eksekusi</li>
<li>Spektrum latensi: milidetik, detik, menit, hingga harian</li>
<li>Trade-off biaya komputasi terhadap kesegaran hasil analitik</li>
<li>Pemilihan model eksekusi sesuai SLA bisnis</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Stream processing memproses aliran rekaman data tak terbatas secara kontinu seiring kedatangannya, menghasilkan latensi end-to-end L dari hitungan milidetik hingga beberapa detik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>L_e2e = t_emit - t_event, dengan t_event adalah waktu kejadian di sumber dan t_emit waktu hasil tersedia di sink. Jika SLA menuntut L_p99 &le; 2 detik, maka arsitektur batch harian (86.400 detik) tidak memenuhi syarat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sistem deteksi penipuan kartu membutuhkan keputusan dalam 250 ms; dengan overhead jaringan 40 ms dan lookup fitur 60 ms, anggaran waktu komputasi stream tersisa 250 - (40 + 60) = 150 ms. Latihan: Hitung selisih latensi antara agregasi streaming tiap 5 detik dan batch tiap 1 jam. Jawaban: 3.600 - 5 = 3.595 detik (720 kali lebih cepat).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas konfigurasi spesifik operator ETL batch seperti Airflow atau dbt (dibahas di Buku 13).</p>
<h4>Keterkaitan</h4>
<p>Menjadi fondasi konseptual sebelum arsitektur log di Bab 1B dan perbandingan engine di Bab 12.</p>
<h4>Kesalahan umum</h4>
<p>Memilih streaming untuk semua laporan keuangan bulanan padahal batch lebih sederhana dan hemat biaya.</p>
<p><strong>Sumber:</strong> Martin Kleppmann, <em>Designing Data-Intensive Applications</em>, Bab 11: Stream Processing (O'Reilly) (<a href="https://www.oreilly.com/library/view/designing-data-intensive-applications/9781491903063/ch11.html">oreilly.com</a>)</p>
</details>
<details>
<summary><h3>B. Log Append-Only Terdistribusi sebagai Fondasi Aliran Peristiwa</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan struktur log berurutan yang tidak dapat diubah (immutable) sebagai media penyimpanan aliran.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan cara kerja log append-only, offset monotonik, dan keunggulannya dibanding message queue destruktif.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbedaan message queue (hapus setelah dibaca) vs event log (retensi)</li>
<li>Penomoran offset berurutan mulai dari 0 dalam satu partisi</li>
<li>Kemampuan multi-consumer independen dan replay historis</li>
<li>Pemisahan produsen (producer) dari konsumen (consumer)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Event log adalah urutan rekaman tak berubah (immutable) di mana data baru selalu ditambahkan di akhir (append-only) dan setiap rekaman diberi indeks integer unik bernama offset.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Urutan pembacaan: untuk offset O_1 &lt; O_2 pada log yang sama, peristiwa di O_1 selalu ditulis lebih dahulu daripada O_2. Consumer menyimpan posisi baca c_i tanpa menghapus data dari log.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Satu log berisi 1.000.000 peristiwa dengan ukuran rata-rata 512 byte menempati 1.000.000 &times; 512 = 512 MB. Jika 3 layanan berbeda membaca log yang sama, total kapasitas penyimpanan di broker tetap 512 MB (bukan 1.536 MB). Latihan: Jika consumer B tertinggal di offset 850.000 saat log berakhir di 900.000, berapa lag consumer B? Jawaban: 900.000 - 850.000 = 50.000 peristiwa.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada konsep log terdistribusi; detail segmen fisik dan page cache Kafka dibahas di Bab 2C–2D.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan paradigma Bab 1A dengan implementasi topic/partition di Bab 2B.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan event log dengan antrean pesan tradisional yang langsung menghapus pesan begitu diakui satu konsumen.</p>
<p><strong>Sumber:</strong> Martin Kleppmann, <em>Designing Data-Intensive Applications</em>, Bab 11: Stream Processing (O'Reilly) (<a href="https://www.oreilly.com/library/view/designing-data-intensive-applications/9781491903063/ch11.html">oreilly.com</a>)</p>
</details>
<details>
<summary><h3>C. Arsitektur Kappa vs Lambda untuk Sistem Analitik Waktu Nyata</h3></summary>
<p><strong>Catatan:</strong> Membandingkan pemeliharaan dua jalur kode (Lambda) dengan satu jalur log dan pemutaran ulang (Kappa).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memilih antara arsitektur Lambda dan Kappa berdasarkan kebutuhan konsistensi logika dan retensi peristiwa.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Komponen speed layer, batch layer, dan serving layer pada Lambda</li>
<li>Konsep single processing path dengan replay log pada Kappa</li>
<li>Biaya pemeliharaan dua basis kode vs kapasitas retensi log</li>
<li>Strategi migrasi bertahap dari Lambda ke Kappa</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Arsitektur Lambda menjalankan dua pipeline terpisah (batch untuk akurasi historis dan speed untuk latensi rendah), sedangkan Kappa menyatukan keduanya melalui satu mesin streaming yang memutar ulang log saat logika berubah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Total usaha pemeliharaan Lambda sebanding dengan C_batch + C_speed + C_merge, sedangkan Kappa C_stream + C_replay. Jika durasi replay V / R_replay &le; batas jendela rilis T_sla, Kappa unggul secara operasional.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Log retensi 30 hari berkapasitas 3 TB diputar ulang dengan throughput 100 MB/detik; durasi replay = 3.000.000 MB / 100 MB/s = 30.000 detik (&approx; 8,33 jam). Latihan: Jika tim ingin memangkas replay menjadi 2 jam (7.200 detik), berapa throughput minimum yang diperlukan? Jawaban: 3.000.000 / 7.200 &approx; 416,7 MB/detik.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas orkestrasi data warehouse tradisional (dibahas di Buku 13).</p>
<h4>Keterkaitan</h4>
<p>Mendasari pemilihan sink OLAP di Bab 16C dan peta jalan industri di Bab 18E.</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan Kappa tanpa retensi log yang cukup panjang untuk kebutuhan backfill atau perubahan logika bisnis.</p>
<p><strong>Sumber:</strong> Martin Kleppmann, <em>Designing Data-Intensive Applications</em>, Bab 11: Stream Processing (O'Reilly) (<a href="https://www.oreilly.com/library/view/designing-data-intensive-applications/9781491903063/ch11.html">oreilly.com</a>)</p>
</details>
<details>
<summary><h3>D. Semantik Pengiriman: At-Most-Once, At-Least-Once, dan Exactly-Once</h3></summary>
<p><strong>Catatan:</strong> Memetakan jaminan pemrosesan pesan saat terjadi kegagalan jaringan atau crash node.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan konsekuensi kehilangan data vs duplikasi pada tiap semantik pengiriman.</p>
<h4>Poin bahasan</h4>
<ul>
<li>At-most-once: commit offset sebelum pemrosesan selesai</li>
<li>At-least-once: retry dan risiko pemrosesan ganda</li>
<li>Exactly-once semantics (EOS) melalui transaksi atau idempotensi</li>
<li>Kesesuaian semantik dengan kasus penggunaan bisnis</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Semantik pengiriman menyatakan berapa kali sebuah pesan dijamin tiba atau diproses: paling banyak sekali (0 atau 1), minimal sekali (&ge; 1), atau tepat sekali (1).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika probabilitas kegagalan satu kirim adalah p, maka dengan r retry pada at-least-once, peluang pesan hilang turun menjadi p^(r+1), tetapi peluang duplikasi meningkat seiring timeout ack.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada laju 10.000 pesan/detik dengan peluang duplikasi 0,1% akibat retry jaringan, mode at-least-once tanpa deduplikasi menghasilkan 10.000 &times; 0,001 = 10 pesan ganda/detik (864.000/hari). Latihan: Untuk metrik suhu ruangan IoT setiap detik, mana yang lebih efisien antara EOS penuh atau at-least-once dengan key timestamp? Jawaban: at-least-once idempoten karena overhead transaksi lebih rendah.</p>
<h4>Batas Cakupan</h4>
<p>Detail protokol idempotent dan transactional Kafka dibahas di Bab 3D–3E.</p>
<h4>Keterkaitan</h4>
<p>Menjadi acuan langsung untuk durabilitas producer Bab 3 dan checkpointing Flink Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Mengklaim sistem bersifat exactly-once hanya karena memakai transaksi Kafka tanpa memastikan sink eksternal juga idempoten.</p>
<p><strong>Sumber:</strong> Apache Software Foundation, <em>Apache Kafka 4.1 Documentation: Design</em> (<a href="https://kafka.apache.org/41/design/design/">kafka.apache.org</a>)</p>
</details>
<details>
<summary><h3>E. Dualitas Stream dan Table serta Event Sourcing</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan bagaimana perubahan pada tabel dapat dipandang sebagai aliran peristiwa dan sebaliknya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memodelkan transformasi antara stream perubahan (changelog) dan state tabel terkini.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Stream sebagai rangkaian event perubahan (insert/update/delete)</li>
<li>Table sebagai hasil materialisasi atau lipatan (fold) stream</li>
<li>Konsep changelog stream dan log compaction</li>
<li>Hubungan erat dengan pola Event Sourcing dan CDC</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dualitas stream-table menyatakan bahwa setiap table adalah snapshot dari akumulasi stream perubahan, dan setiap stream dapat direkonstruksi dari urutan mutasi sebuah table.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Materialisasi: T(t) = fold(S[0..t], T_0). Jika stream berisi +100, -30, +50 untuk akun A dengan saldo awal T_0 = 200, maka nilai tabel T(t) = 200 + 100 - 30 + 50 = 320.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Akun saldo menerima 4 mutasi: +Rp500.000, -Rp120.000, +Rp75.000, -Rp200.000 dari saldo awal Rp1.000.000; nilai materialized table = 1.000.000 + 500.000 - 120.000 + 75.000 - 200.000 = Rp1.255.000. Latihan: Jika tabel disimpan dalam log yang dikompaksi, berapa baris akhir untuk kunci akun A? Jawaban: 1 baris terkini dengan saldo Rp1.255.000.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas CDC berbasis trigger SQL relasional secara mendalam (dibahas di Buku 05–06).</p>
<h4>Keterkaitan</h4>
<p>Mendasari KStream vs KTable di Bab 5D dan Temporal Table Join di Bab 10B.</p>
<h4>Kesalahan umum</h4>
<p>Menghapus peristiwa negatif/koreksi alih-alih menulis tombstone atau event kompensasi baru pada log.</p>
<p><strong>Sumber:</strong> Apache Software Foundation, <em>Apache Kafka 3.3 Documentation: Kafka Streams Core Concepts</em> (<a href="https://kafka.apache.org/33/streams/core-concepts/">kafka.apache.org</a>)</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Arsitektur Inti Apache Kafka: Broker, Topic, dan Partition</h2></summary>
<p><strong>Catatan:</strong> Membahas struktur internal cluster Apache Kafka modern berbasis KRaft, organisasi topic dan partition, segmen log fisik, efisiensi I/O zero-copy, strategi partitioning, serta mekanisme replikasi leader-follower dan ISR.</p>
<details>
<summary><h3>A. Broker, Cluster, dan Peran KRaft dalam Manajemen Metadata</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan arsitektur node broker dan transisi dari ZooKeeper ke konsensus Raft (KRaft).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan fungsi broker, controller quorum, dan manfaat penghapusan ZooKeeper di Kafka modern.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Peran broker sebagai penerima tulis dan pelayan baca klien</li>
<li>Arsitektur KRaft: controller quorum berbasis Raft dan topic __cluster_metadata</li>
<li>Pemisahan mode combined vs isolated controller pada produksi</li>
<li>Kecepatan failover controller dibanding ZooKeeper</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Cluster Kafka terdiri atas satu atau lebih broker yang menyimpan data partisi; sejak mode KRaft, metadata cluster dikelola secara internal oleh quorum controller menggunakan protokol konsensus Raft.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk quorum controller berukuran N ganjil, toleransi kegagalan adalah F = (N - 1) / 2. Dengan N = 3 controller, cluster tetap dapat memilih leader jika maksimal 1 controller mati.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Cluster produksi memiliki 6 broker data dan 3 node controller KRaft terpisah (total 9 node). Quorum membutuhkan mayoritas (3 / 2) + 1 = 2 node controller hidup untuk memproses perubahan metadata. Latihan: Jika tersedia 5 node controller, berapa kegagalan simultan maksimum yang masih ditoleransi? Jawaban: (5 - 1) / 2 = 2 node.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas instalasi sistem operasi Linux atau konfigurasi jaringan VPC dasar.</p>
<h4>Keterkaitan</h4>
<p>Menyiapkan pemahaman cluster sebelum membahas replikasi ISR di Bab 2F dan metrik broker di Bab 14A.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan jumlah node controller genap (misalnya 2 atau 4) yang tidak menambah toleransi kegagalan terhadap split-brain.</p>
<p><strong>Sumber:</strong> Apache Software Foundation, <em>Apache Kafka Documentation: Introduction</em> (<a href="https://kafka.apache.org/documentation/">kafka.apache.org</a>)</p>
</details>
<details>
<summary><h3>B. Topic, Partition, Offset, dan Jaminan Urutan Per Partisi</h3></summary>
<p><strong>Catatan:</strong> Menguraikan pembagian logis topic menjadi partisi fisik yang menjadi unit paralelisme utama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan jumlah partisi dan memahami batas jaminan urutan pesan di Kafka.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Struktur hierarki: Cluster &rarr; Topic &rarr; Partition &rarr; Offset</li>
<li>Jaminan urutan FIFO hanya berlaku dalam satu partisi</li>
<li>Partisi sebagai unit skalabilitas penyimpanan dan paralelisme consumer</li>
<li>Trade-off terlalu sedikit vs terlalu banyak partisi per broker</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Topic adalah kategori logis aliran pesan yang dipecah menjadi P partisi independen. Offset adalah nomor urut 64-bit yang meningkat monotonik di dalam setiap partisi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Throughput maksimum consumer group dibatasi oleh min(P, jumlah consumer) &times; throughput satu consumer. Jika 1 consumer mengolah 50 MB/s dan target 300 MB/s, dibutuhkan minimal P = 300 / 50 = 6 partisi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Topic `pesanan` memiliki 12 partisi; pesan M1 masuk partisi 3 di offset 42 dan M2 masuk partisi 3 di offset 43, sehingga consumer selalu membaca M1 sebelum M2. Namun pesan M3 di partisi 7 tidak dijamin urutannya terhadap M1. Latihan: Jika 15 consumer bergabung pada group untuk topic 12 partisi, berapa consumer yang menganggur? Jawaban: 15 - 12 = 3 consumer.</p>
<h4>Batas Cakupan</h4>
<p>Strategi hashing key dan pencegahan skew dibahas lebih lanjut di Bab 2E.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar paralelisme consumer group di Bab 4B dan kapasitas cluster di Bab 15D.</p>
<h4>Kesalahan umum</h4>
<p>Mengasumsikan urutan global lintas seluruh partisi pada topic berpartisi banyak.</p>
<p><strong>Sumber:</strong> Apache Software Foundation, <em>Apache Kafka Documentation: Introduction</em> (<a href="https://kafka.apache.org/documentation/">kafka.apache.org</a>)</p>
</details>
<details>
<summary><h3>C. Penyimpanan Segmen Log, Retensi Berbasis Waktu/Ukuran, dan Log Compaction</h3></summary>
<p><strong>Catatan:</strong> Mengupas tata letak file `.log`, `.index`, `.timeindex`, kebijakan retensi, dan kompaksi kunci.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memilih antara kebijakan retensi `delete` dan `compact` sesuai pola akses data.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemecahan partisi menjadi segmen berukuran tetap (log.segment.bytes)</li>
<li>Kebijakan retensi delete berbasis retention.ms dan retention.bytes</li>
<li>Mekanisme log compaction untuk menyimpan nilai terbaru per key</li>
<li>Tombstone (value null) untuk menandai penghapusan kunci</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Setiap partisi disimpan di disk sebagai kumpulan segmen; kebijakan `delete` membuang segmen tua, sedangkan `compact` menghapus rekaman lama yang memiliki key sama dengan rekaman lebih baru.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kapasitas disk satu partisi dengan retensi T hari: S = R_bytes/detik &times; 86.400 &times; T. Jika topik menulis 2 MB/s selama 7 hari, ukuran per replika = 2 &times; 86.400 &times; 7 = 1.209.600 MB (&approx; 1,21 TB).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Topic `profil-pengguna` dikompaksi dengan 500.000 pengguna unik dan ukuran rata-rata 1 KB per rekaman; ukuran log pasca-kompaksi stabil di sekitar 500 MB meskipun terdapat 20 juta pembaruan. Latihan: Dengan segment 1 GB dan tulis 100 MB/menit, tiap berapa menit segmen baru bergulir? Jawaban: 1.000 / 100 = 10 menit.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas tiered storage pihak ketiga secara detail.</p>
<h4>Keterkaitan</h4>
<p>Berhubungan langsung dengan materialisasi KTable di Bab 5D dan Event Sourcing di Bab 1E.</p>
<h4>Kesalahan umum</h4>
<p>Menyetel segment.bytes terlalu kecil sehingga menghabiskan file descriptor dan memperlambat operasi pembersihan disk.</p>
<p><strong>Sumber:</strong> Apache Software Foundation, <em>Apache Kafka 4.1 Documentation: Design</em> (<a href="https://kafka.apache.org/41/design/design/">kafka.apache.org</a>)</p>
</details>
<details>
<summary><h3>D. Zero-Copy I/O, Page Cache OS, dan Optimasi Throughput Broker</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan alasan Kafka mampu melayani throughput tinggi melalui sequential disk I/O dan syscall `sendfile`.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan alokasi heap JVM broker dari ruang memori page cache sistem operasi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemanfaatan page cache Linux alih-alih menyimpan cache data di JVM heap</li>
<li>Eliminasi penyalinan buffer ruang kernel-user via syscall sendfile (zero-copy)</li>
<li>Keunggulan penulisan disk sekuensial dibanding akses acak</li>
<li>Dampak garbage collection (GC) bila JVM heap terlalu besar</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Zero-copy transfer memindahkan byte segmen log langsung dari page cache kernel ke socket buffer jaringan tanpa menyalinnya melalui ruang memori aplikasi JVM.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pengurangan konteks & salinan: jalur I/O tradisional membutuhkan 4 penyalinan data dan 4 context switch, sedangkan jalur `sendfile` (zero-copy) memangkasnya menjadi 2 penyalinan DMA (atau 0 salinan CPU) dan 2 context switch.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Broker dengan RAM 64 GB umumnya mengalokasikan JVM heap hanya 6 GB–8 GB dan menyisakan ~54 GB untuk OS page cache agar consumer aktif membaca langsung dari RAM. Latihan: Jika ada 10 consumer real-time membaca laju tulis 40 MB/s tanpa cache miss, berapa traffic baca ke disk fisik? Jawaban: 0 MB/s karena seluruhnya dilayani page cache.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas tuning parameter kernel Linux tingkat rendah di luar cakupan Kafka.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi perhitungan kapasitas jaringan dan broker di Bab 15D.</p>
<h4>Kesalahan umum</h4>
<p>Mengalokasikan 80% RAM server ke JVM heap Kafka sehingga menyempitkan page cache dan memicu jeda GC panjang.</p>
<p><strong>Sumber:</strong> Apache Software Foundation, <em>Apache Kafka 4.1 Documentation: Design</em> (<a href="https://kafka.apache.org/41/design/design/">kafka.apache.org</a>)</p>
</details>
<details>
<summary><h3>E. Pemilihan Partition Key, Strategi Partisi, dan Mitigasi Hot Partition</h3></summary>
<p><strong>Catatan:</strong> Menganalisis pengaruh fungsi hash pada key terhadap distribusi beban dan urutan peristiwa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu merancang strategi key yang menjaga urutan lokal sekaligus mencegah ketimpangan beban partisi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemetaan key ke partisi menggunakan hash murmur2 modulo P</li>
<li>Perilaku sticky partitioner untuk pesan tanpa key (null key)</li>
<li>Risiko hot partition akibat nilai key dominan (skewed traffic)</li>
<li>Teknik salting key atau pemisahan topic untuk entitas raksasa</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Partitioner menentukan partisi tujuan p = hash(key) mod P. Jika satu key menerima porsi trafik jauh di atas 1/P, partisi tersebut mengalami bottleneck CPU, disk, dan consumer lag.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rasio skew s = trafik_partisi_tertinggi / rata-rata_trafik_per_partisi. Jika P = 10 partisi dan 1 key menyumbang 40% dari 10.000 msg/s (4.000 msg/s), sementara rata-rata 1.000 msg/s, maka s = 4,0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pedagang besar menghasilkan 6.000 pesanan/detik sedangkan 99% pedagang lain hanya 10/detik; menambahkan salt 0..5 (`merchant_id#k`) memecah beban menjadi 6.000 / 6 = 1.000 msg/s per sub-key. Latihan: Apa konsekuensi menambahkan salt pada partition key? Jawaban: Urutan global per merchant hilang dan agregasi membutuhkan tahap re-keying/combine kedua.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas algoritma skew join di Spark (dibahas pada konsep engine Bab 11).</p>
<h4>Keterkaitan</h4>
<p>Terhubung dengan deteksi data skew di Bab 14D dan pemodelan clickstream Bab 16A.</p>
<h4>Kesalahan umum</h4>
<p>Mengubah jumlah partisi P di produksi tanpa mempertimbangkan perpindahan hasil hash(key) mod P yang merusak locality urutan.</p>
<p><strong>Sumber:</strong> Apache Software Foundation, <em>Apache Kafka Documentation: Introduction</em> (<a href="https://kafka.apache.org/documentation/">kafka.apache.org</a>)</p>
</details>
<details>
<summary><h3>F. Replikasi Partisi, Leader-Follower, dan In-Sync Replicas (ISR)</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan mekanisme replikasi tingkat partisi, high watermark, dan pencegahan kehilangan data.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan hubungan replication factor, ISR, dan kondisi unclean leader election.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Satu replika leader melayani tulis/baca dan N-1 follower mereplikasi log</li>
<li>Definisi In-Sync Replicas (ISR) berdasarkan ketertinggalan waktu</li>
<li>Konsep High Watermark (HW) dan batas pesan yang boleh dibaca consumer</li>
<li>Implikasi unclean.leader.election.enable=false terhadap konsistensi</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk replication factor RF = N, Kafka mampu menoleransi hingga N - 1 kegagalan broker tanpa kehilangan pesan yang sudah di-commit selama minimal satu replika tetap berada di dalam himpunan ISR.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Toleransi kegagalan: F_max = RF - 1. Jika RF = 3 dan `min.insync.replicas = 2`, maka cluster tetap bisa menerima tulis dengan `acks=all` selama maksimal 1 broker replika mati (2 hidup).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Topic kritis dengan RF = 3 memiliki replika di broker 1 (leader, offset 500), broker 2 (offset 500), broker 3 (offset 495). Jika `replica.lag.time.max.ms` terlampaui oleh broker 3, ISR = {1, 2} dan HW hanya maju setelah broker 1 dan 2 sama-sama memiliki offset tersebut. Latihan: Dengan RF = 3 dan `min.insync.replicas = 2`, apa yang terjadi jika 2 broker mati bersamaan? Jawaban: Producer dengan `acks=all` menerima error `NotEnoughReplicasException` demi menjaga durabilitas.</p>
<h4>Batas Cakupan</h4>
<p>Detail parameter sisi producer dibahas lebih rinci di Bab 3B.</p>
<h4>Keterkaitan</h4>
<p>Menjadi acuan pemantauan under-replicated partitions di Bab 14A.</p>
<h4>Kesalahan umum</h4>
<p>Mengaktifkan `unclean.leader.election.enable=true` pada topic finansial sehingga memicu pemotongan log (data loss) saat leader lama kembali.</p>
<p><strong>Sumber:</strong> Apache Software Foundation, <em>Apache Kafka 4.1 Documentation: Design</em> (<a href="https://kafka.apache.org/41/design/design/">kafka.apache.org</a>)</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Producer Kafka dan Jaminan Durabilitas Penulisan</h2></summary>
<p><strong>Catatan:</strong> Mengupas siklus penulisan pesan di sisi klien producer, penyetelan batching dan kompresi, semantik acks dan min.insync.replicas, hingga mekanisme idempotent dan transactional producer.</p>
<details>
<summary><h3>A. Alur Serialisasi, Batching, dan Buffer Memori Producer</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan perjalanan pesan dari aplikasi melalui serializer, partitioner, accumulator, dan thread I/O sender.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyetel `batch.size`, `linger.ms`, dan `buffer.memory` untuk menyeimbangkan throughput dan latensi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Komponen RecordAccumulator dan pengelompokan batch per partisi</li>
<li>Interaksi batch.size (byte) dan linger.ms (waktu tunggu)</li>
<li>Kapasitas buffer.memory dan perilaku max.block.ms saat penuh</li>
<li>Serialisasi efisien menggunakan Avro/Protobuf dibanding JSON</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Producer mengumpulkan pesan ke dalam batch per partisi di memori sebelum dikirim oleh background thread; batch dikirim saat ukuran mencapai `batch.size` atau waktu tunggu mencapai `linger.ms`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Estimasi jumlah pesan per batch: n_batch = floor(batch.size / ukuran_pesan). Dengan `batch.size = 65536` byte (64 KB) dan pesan 512 byte, satu batch menampung sekitar 128 pesan sebelum overhead header.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Aplikasi mengirim 200 pesan/s (tiap 5 ms) dengan ukuran 1 KB. Dengan `linger.ms = 0`, hampir setiap pesan dikirim terpisah; dengan `linger.ms = 20` ms, satu batch menggabungkan sekitar 20 / 5 = 4 pesan (4 KB) sehingga mengurangi jumlah RPC ke broker sebesar 75%. Latihan: Jika laju kirim melampaui jaringan hingga `buffer.memory = 32 MB` penuh, apa yang terjadi pada panggilan `send()` berikutnya? Jawaban: Memblokir hingga `max.block.ms` lalu melempar `TimeoutException`.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas penulisan serializer kustom lintas bahasa secara rinci.</p>
<h4>Keterkaitan</h4>
<p>Menyiapkan konfigurasi klien sebelum pengaturan durabilitas di Bab 3B dan kompresi Bab 3C.</p>
<h4>Kesalahan umum</h4>
<p>Menyetel `linger.ms` terlalu besar pada aplikasi pembayaran yang memiliki anggaran latensi ketat.</p>
<p><strong>Sumber:</strong> Apache Software Foundation, <em>Apache Kafka Documentation: Introduction</em> (<a href="https://kafka.apache.org/documentation/">kafka.apache.org</a>)</p>
</details>
<details>
<summary><h3>B. Konfigurasi acks (0, 1, all), min.insync.replicas, dan Durabilitas</h3></summary>
<p><strong>Catatan:</strong> Menganalisis kombinasi parameter acks dan ISR yang menentukan jaminan ketahanan data tertulis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memilih tingkat acks sesuai risiko kehilangan data dan target latensi tulis.</p>
<h4>Poin bahasan</h4>
<ul>
<li>acks=0: fire-and-forget tanpa menunggu balasan broker</li>
<li>acks=1: menunggu penulisan lokal di leader saja</li>
<li>acks=all (-1): menunggu seluruh replika di ISR saat ini</li>
<li>Kombinasi wajib produksi: acks=all, RF=3, min.insync.replicas=2</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Parameter `acks` mengontrol jumlah replika yang harus mengonfirmasi penerimaan pesan sebelum broker membalas sukses kepada producer.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada `acks=all`, latensi tulis p99 minimum mendekati waktu kirim jaringan + replikasi ke replika ISR paling lambat: L_ack &approx; max(RTT_follower_i) + T_flush_pagecache.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Cluster lintas 3 Availability Zone (AZ) memiliki RTT antar-AZ 1,5 ms. Dengan `acks=0`, latensi lokal ~0,1 ms tetapi rentan hilang total; dengan `acks=1`, latensi ~0,8 ms tetapi pesan hilang jika leader mati sebelum replikasi; dengan `acks=all`, latensi ~2,3 ms namun tahan kegagalan 1 AZ penuh. Latihan: Mengapa `acks=all` tetap berisiko kehilangan data bila `min.insync.replicas=1`? Jawaban: Karena saat hanya 1 replika tersisa di ISR, leader tetap menyetujui tulis lalu dapat mati sebelum sempat tereplikasi.</p>
<h4>Batas Cakupan</h4>
<p>Mekanisme ISR di sisi broker dijelaskan di Bab 2F.</p>
<h4>Keterkaitan</h4>
<p>Langsung menentukan standar reliabilitas pada studi kasus pembayaran Bab 17A.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan `acks=1` untuk peristiwa transaksi keuangan karena mengira replikasi selalu berlangsung instan.</p>
<p><strong>Sumber:</strong> Apache Software Foundation, <em>Apache Kafka 4.1 Documentation: Design</em> (<a href="https://kafka.apache.org/41/design/design/">kafka.apache.org</a>)</p>
</details>
<details>
<summary><h3>C. Kompresi Pesan, Retries, dan Mitigasi Backpressure Producer</h3></summary>
<p><strong>Catatan:</strong> Membandingkan algoritma kompresi batch dan penanganan error sementara (retriable exceptions).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memilih codec kompresi yang sesuai rasio CPU/jaringan serta mengonfigurasi retry yang aman.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbandingan none, gzip, snappy, lz4, dan zstd pada ukuran batch</li>
<li>Kategori exception Kafka: RetriableException vs AbortableException</li>
<li>Konfigurasi retries, retry.backoff.ms, dan delivery.timeout.ms</li>
<li>Bahaya pembalikan urutan jika max.in.flight.requests.per.connection > 1 tanpa idempotensi</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kompresi di Kafka dilakukan di sisi producer pada tingkat batch (bukan per pesan tunggal) sehingga rasio kompresi meningkat tajam pada payload JSON atau teks yang berulang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rasio penghematan bandwidth: S_hemat = 1 - (ukuran_terkompresi / ukuran_awal). Jika batch 64 KB dikompresi zstd menjadi 16 KB, penghematan = 1 - (16/64) = 75%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Throughput mentah 100 MB/s dikompresi dengan lz4 rasio 2,5:1 menurunkan beban jaringan broker menjadi 100 / 2,5 = 40 MB/s (menghemat 60 MB/s egress). Latihan: Mengapa `gzip` kurang disarankan untuk pipeline latensi sangat rendah? Jawaban: Karena penggunaan CPU kompresi/dekompresi gzip jauh lebih tinggi dibanding lz4 atau snappy.</p>
<h4>Batas Cakupan</h4>
<p>Penanganan error di level konsumen dan DLQ dibahas di Bab 13A.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi pengaturan batching Bab 3A dan idempotensi Bab 3D.</p>
<h4>Kesalahan umum</h4>
<p>Menyetel `retries = 0` pada aplikasi kritis sehingga gangguan jaringan sementara 100 ms langsung menghilangkan pesan.</p>
<p><strong>Sumber:</strong> Apache Software Foundation, <em>Apache Kafka 4.1 Documentation: Design</em> (<a href="https://kafka.apache.org/41/design/design/">kafka.apache.org</a>)</p>
</details>
<details>
<summary><h3>D. Idempotent Producer dengan Producer ID dan Sequence Number</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan mekanisme Kafka mencegah duplikasi akibat retry jaringan pada satu partisi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengaktifkan dan mengaudit perilaku `enable.idempotence=true`.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penetapan Producer ID (PID) unik per sesi producer</li>
<li>Penomoran sequence number monotonik per pasangan (PID, partisi)</li>
<li>Deteksi duplikat oleh broker tanpa menyimpan ulang pesan</li>
<li>Prasyarat otomatis: acks=all, retries > 0, in-flight &le; 5</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Idempotent producer menjamin setiap pesan ditulis tepat sekali ke satu partisi meskipun producer melakukan retry berulang karena balasan acknowledgment hilang di jaringan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Broker menyimpan sequence number terakhir seq_last untuk setiap (PID, partisi). Jika pesan tiba dengan seq = seq_last + 1, pesan diterima; jika seq &le; seq_last, broker langsung mengembalikan ack tanpa menulis ulang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Producer mengirim batch dengan PID=104 dan seq=7; broker sukses menulis ke log tetapi koneksi putus sebelum ack tiba. Producer melakukan retry (PID=104, seq=7); broker mengenali 7 &le; 7 sehingga tidak menduplikasi rekaman di log. Latihan: Apakah idempotensi mencegah duplikasi bila aplikasi crash lalu dijalankan ulang sebagai instance baru? Jawaban: Tidak, karena PID baru diterbitkan; diperlukan transaksi atau kunci idempotensi domain di sink.</p>
<h4>Batas Cakupan</h4>
<p>Cakupan terbatas pada satu sesi producer dan satu partisi; atomisitas lintas partisi dibahas di Bab 3E.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar transactional producer di Bab 3E dan Kafka Streams EOS v2 di Bab 5E.</p>
<h4>Kesalahan umum</h4>
<p>Menyetel `max.in.flight.requests.per.connection` lebih dari 5 saat idempotensi aktif sehingga ditolak validasi konfigurasi klien.</p>
<p><strong>Sumber:</strong> Apache Software Foundation, <em>Apache Kafka 4.1 Documentation: Design</em> (<a href="https://kafka.apache.org/41/design/design/">kafka.apache.org</a>)</p>
</details>
<details>
<summary><h3>E. Transactional Producer dan Pengiriman Atomik Lintas Partisi</h3></summary>
<p><strong>Catatan:</strong> Menguraikan pola read-process-write atomik dengan Transaction Coordinator dan transaction marker.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu merancang alur transaksi Kafka beserta dampak `isolation.level=read_committed` di sisi consumer.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Peran transactional.id tetap lintas restart aplikasi</li>
<li>Koordinasi tulis lintas beberapa partisi dan commit offset consumer</li>
<li>Penulisan control record (COMMIT/ABORT) ke log partisi</li>
<li>Perbedaan pembacaan read_uncommitted vs read_committed pada consumer</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Transactional producer mengelompokkan beberapa penulisan pesan dan commit offset menjadi satu unit atomik: seluruhnya terlihat oleh consumer `read_committed`, atau tidak satu pun terlihat jika di-abort.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Durasi satu transaksi T_tx dibatasi oleh `transaction.timeout.ms`. Jika producer gagal dalam fase tulis dan rata-rata laju 5.000 msg/s, membatasi transaksi tiap 100 ms menghasilkan ~500 pesan per commit atomik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pipeline mentransfer dana dengan menulis debit ke partisi `rekening_A`, kredit ke `rekening_B`, dan offset sumber ke `__consumer_offsets` dalam satu transaksi. Jika penulisan ke `rekening_B` gagal, marker `ABORT` ditulis sehingga consumer `read_committed` mengabaikan debit `rekening_A`. Latihan: Apa akibatnya bila consumer downstream tetap memakai default `read_uncommitted`? Jawaban: Consumer tetap membaca pesan dari transaksi yang sudah dibatalkan (dirty read).</p>
<h4>Batas Cakupan</h4>
<p>Tidak menggantikan distributed transaction 2PC ke basis data relasional eksternal (lihat Buku 06).</p>
<h4>Keterkaitan</h4>
<p>Terhubung erat dengan pemrosesan Exactly-Once v2 di Bab 5E dan Flink sink dua-fase di Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Membuka transaksi terlalu panjang (puluhan detik) sehingga menahan advancement Last Stable Offset (LSO) dan menunda semua consumer `read_committed`.</p>
<p><strong>Sumber:</strong> Apache Software Foundation, <em>Apache Kafka 4.1 Documentation: Design</em> (<a href="https://kafka.apache.org/41/design/design/">kafka.apache.org</a>)</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Consumer, Consumer Group, dan Manajemen Offset</h2></summary>
<p><strong>Catatan:</strong> Membahas mekanisme penarikan data berbasis pull oleh consumer, pembagian partisi dalam consumer group, strategi penugasan partisi, protokol rebalance, serta pemantauan consumer lag.</p>
<details>
<summary><h3>A. Model Pull, Loop poll(), fetch.min.bytes, dan Parameter Fetch</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan keunggulan model pull di mana consumer mengontrol sendiri laju konsumsi data.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengatur parameter fetch untuk mencegah consumer kelebihan beban maupun pemborosan CPU akibat polling kosong.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Alasan Kafka memakai model pull dibanding push dari broker</li>
<li>Interaksi fetch.min.bytes dan fetch.max.wait.ms (default 500 ms)</li>
<li>Batas ukuran respons fetch.max.bytes dan max.poll.records</li>
<li>Batas jeda eksekusi max.poll.interval.ms agar tidak dianggap mati</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dalam model pull, consumer meminta chunk data dari broker mulai dari offset tertentu dan mengendalikan kecepatan baca sesuai kapasitas pemrosesan lokalnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika `max.poll.records = 500` dan waktu pemrosesan 1 rekaman adalah 15 ms, maka waktu satu siklus poll adalah 500 &times; 15 = 7.500 ms (7,5 detik). Nilai `max.poll.interval.ms` wajib jauh di atas 7,5 detik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Layanan memproses 1 rekaman dalam 800 ms (memanggil API eksternal). Dengan default `max.poll.records = 500`, total waktu loop = 500 &times; 0,8 = 400 detik, melewati default `max.poll.interval.ms = 300` detik sehingga memicu rebalance terus-menerus. Solusi: turunkan `max.poll.records = 50` (40 detik). Latihan: Jika broker menunggu `fetch.min.bytes = 1 MB` dengan `fetch.max.wait.ms = 500 ms` pada trafik rendah 50 KB/s, tiap berapa ms respons dikirim? Jawaban: Setiap 500 ms (25 KB per fetch).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas arsitektur Share Groups pratinjau Kafka 4.1 secara mendalam.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar pencegahan rebalance storm pada Bab 4D dan Bab 14D.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan operasi I/O lambat langsung di thread polling tanpa membatasi `max.poll.records`.</p>
<p><strong>Sumber:</strong> Apache Software Foundation, <em>Apache Kafka 4.1 Documentation: Basic Kafka Operations</em> (<a href="https://kafka.apache.org/41/operations/basic-kafka-operations/">kafka.apache.org</a>)</p>
</details>
<details>
<summary><h3>B. Consumer Group, Group Coordinator, dan Paralelisme Partisi</h3></summary>
<p><strong>Catatan:</strong> Menguraikan pembagian beban baca secara horizontal serta pola fan-out lintas grup berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan penskalaan paralel (satu group) dari broadcast independen (multi group).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Aturan satu partisi dibaca tepat satu consumer dalam satu group.id</li>
<li>Pola fan-out: beberapa consumer group membaca topic yang sama mandiri</li>
<li>Peran broker sebagai Group Coordinator berbasis hash group.id</li>
<li>Batas penskalaan paralel oleh jumlah partisi P</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Consumer group adalah sekumpulan instansi consumer yang berbagi `group.id` untuk membagi pembacaan seluruh partisi suatu topic secara paralel tanpa saling tumpang tindih.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika topic memiliki P = 12 partisi dan consumer group memiliki C = 4 anggota aktif, tiap consumer mendapat P / C = 3 partisi. Menambah anggota hingga C &gt; 12 meninggalkan C - 12 consumer dalam keadaan menganggur.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Topic `transaksi` (8 partisi) dibaca oleh grup `analitik` (4 worker &rarr; 2 partisi/worker) dan grup `fraud` (8 worker &rarr; 1 partisi/worker). Keduanya menyimpan offset commit terpisah di `__consumer_offsets` sehingga gangguan pada `analitik` tidak memperlambat `fraud`. Latihan: Jika grup `notifikasi` memiliki 10 worker untuk topic 8 partisi, berapa maksimum partisi yang dibaca satu worker aktif? Jawaban: 1 partisi (dan 2 worker idle).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas replikasi lintas cluster (MirrorMaker 2).</p>
<h4>Keterkaitan</h4>
<p>Mendasari konsep tugas paralel Kafka Streams di Bab 5E dan pemantauan lag Bab 14A.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan `group.id` yang sama pada dua microservice berbeda sehingga masing-masing hanya menerima sebagian pesan.</p>
<p><strong>Sumber:</strong> Apache Software Foundation, <em>Apache Kafka 4.1 Documentation: Basic Kafka Operations</em> (<a href="https://kafka.apache.org/41/operations/basic-kafka-operations/">kafka.apache.org</a>)</p>
</details>
<details>
<summary><h3>C. Strategi Penugasan Partisi: Range, RoundRobin, Sticky, dan CooperativeSticky</h3></summary>
<p><strong>Catatan:</strong> Membandingkan algoritma pembagian partisi dan dampaknya terhadap perpindahan beban saat rebalance.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memilih strategi assignor yang meminimalkan perpindahan partisi yang tidak perlu.</p>
<h4>Poin bahasan</h4>
<ul>
<li>RangeAssignor: risiko ketidakseimbangan saat subscribe multi-topic</li>
<li>RoundRobinAssignor: distribusi merata tetapi rentan pergeseran luas</li>
<li>StickyAssignor: mempertahankan penugasan lama saat anggota berubah</li>
<li>CooperativeStickyAssignor: rebalance inkremental tanpa menghentikan semua partisi</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Partition assignor adalah algoritma di sisi group leader yang memetakan daftar partisi topic ke setiap anggota consumer group aktif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Misal 3 topic masing-masing 2 partisi (total 6 partisi) dibaca oleh 2 consumer. RangeAssignor memberi consumer 1 partisi 0 dari tiap topic (3 partisi) dan consumer 2 partisi 1 (3 partisi); bila masing-masing 3 partisi (total 9) dan 2 consumer, Range memberi consumer 1 sebanyak 6 partisi vs consumer 2 sebanyak 3 partisi (skew 2:1).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada skenario 3 topic &times; 3 partisi (9 partisi) dengan 2 consumer, RoundRobin membagikan 5 dan 4 partisi (rasio 1,25:1) jauh lebih merata dibanding Range (6 vs 3). Dengan CooperativeSticky, saat consumer ke-3 bergabung, hanya 3 partisi yang dicabut sementara 6 partisi lainnya tetap diproses. Latihan: Mengapa CooperativeSticky lebih disukai pada produksi berlatensi rendah? Jawaban: Karena menghindari jeda stop-the-world di seluruh grup.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada protokol klien consumer standar; StreamsPartitionAssignor dibahas di Bab 5E.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan struktur grup Bab 4B dengan mekanisme rebalance di Bab 4D.</p>
<h4>Kesalahan umum</h4>
<p>Memakai default `RangeAssignor` saat satu group membaca puluhan topic kecil sehingga beban CPU antar pod sangat timpang.</p>
<p><strong>Sumber:</strong> Apache Software Foundation, <em>Apache Kafka 4.1 Documentation: Basic Kafka Operations</em> (<a href="https://kafka.apache.org/41/operations/basic-kafka-operations/">kafka.apache.org</a>)</p>
</details>
<details>
<summary><h3>D. Mekanisme Rebalance, Heartbeat, dan Pencegahan Stop-the-World</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan pemicu rebalance, peran background heartbeat thread, dan static group membership.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menekan frekuensi dan durasi rebalance saat deployment bergulir (rolling restart).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemicu rebalance: anggota masuk/keluar, crash, perubahan partisi</li>
<li>Parameter session.timeout.ms dan heartbeat.interval.ms</li>
<li>Penggunaan group.instance.id untuk Static Group Membership</li>
<li>Callback onPartitionsRevoked untuk commit aman sebelum kehilangan partisi</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Rebalance adalah proses penugasan ulang kepemilikan partisi antar anggota consumer group setiap kali keanggotaan grup atau jumlah partisi topic berubah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kaidah umum: `heartbeat.interval.ms` disetel sekitar 1/3 dari `session.timeout.ms`. Jika `session.timeout.ms = 45.000 ms`, maka `heartbeat.interval.ms` idealnya 15.000 ms (3 kesempatan heartbeat sebelum eviction).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Rolling restart 10 pod aplikasi tanpa static membership memicu 20 kali rebalance (saat pod turun dan naik kembali). Dengan menyetel `group.instance.id` unik per pod dan `session.timeout.ms = 120.000 ms` (restart pod &lt; 40 detik), jumlah rebalance turun dari 20 menjadi 0. Latihan: Apa dampak buruk bila `session.timeout.ms` disetel terlalu kecil (misalnya 3 detik)? Jawaban: Jeda GC atau fluktuasi jaringan singkat langsung memicu pengusiran anggota dan badai rebalance.</p>
<h4>Batas Cakupan</h4>
<p>Diagnosis rebalance storm di lingkungan produksi dibahas lebih lanjut di Bab 14D.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi pengaturan poll Bab 4A dan strategi assignor Bab 4C.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan commit offset setelah partisi sudah dicabut saat rebalance, menyebabkan CommitFailedException.</p>
<p><strong>Sumber:</strong> Apache Software Foundation, <em>Apache Kafka 4.1 Documentation: Basic Kafka Operations</em> (<a href="https://kafka.apache.org/41/operations/basic-kafka-operations/">kafka.apache.org</a>)</p>
</details>
<details>
<summary><h3>E. Commit Offset Manual vs Otomatis, Consumer Lag, dan Reset Offset</h3></summary>
<p><strong>Catatan:</strong> Mengulas perbedaan `commitSync()`, `commitAsync()`, auto-commit, pengukuran lag, dan prosedur replay.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengukur lag secara presisi dan mereset offset secara aman tanpa kehilangan atau duplikasi yang tidak terkendali.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Risiko kehilangan data atau duplikasi pada enable.auto.commit=true</li>
<li>Pola hibrida commitAsync() di dalam loop dan commitSync() saat shutdown</li>
<li>Perhitungan Consumer Lag = Log-End-Offset (LEO) - Current-Offset</li>
<li>Penggunaan kafka-consumer-groups.sh --reset-offsets pada kondisi grup nonaktif</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Offset commit menyimpan posisi baca terakhir consumer group di topic internal `__consumer_offsets`; consumer lag adalah selisih jumlah pesan yang sudah ditulis broker tetapi belum di-commit oleh grup.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Lag partisi i: Lag_i = LEO_i - CommittedOffset_i. Total lag grup = &Sigma; Lag_i. Estimasi waktu kejar (catch-up time) saat laju konsumsi R_c &gt; laju produksi R_p adalah T_catch = Lag / (R_c - R_p).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Consumer lag tercatat 120.000 pesan; laju masuk produsen R_p = 1.000 msg/s dan kapasitas konsumsi R_c = 1.600 msg/s. Waktu yang dibutuhkan hingga lag kembali ke 0 adalah 120.000 / (1.600 - 1.000) = 200 detik (3 menit 20 detik). Latihan: Mengapa `--reset-offsets --to-latest` hanya boleh dijalankan saat seluruh instance consumer dihentikan? Jawaban: Karena broker menolak reset offset untuk grup yang masih memiliki anggota aktif.</p>
<h4>Batas Cakupan</h4>
<p>Prosedur replay selektif pada insiden produksi dibahas lebih detail di Bab 14E.</p>
<h4>Keterkaitan</h4>
<p>Terhubung dengan pemantauan SLO lag di Bab 14C.</p>
<h4>Kesalahan umum</h4>
<p>Memanggil `commitSync()` setiap 1 pesan tunggal sehingga throughput anjlok drastis akibat round-trip jaringan berulang.</p>
<p><strong>Sumber:</strong> Apache Software Foundation, <em>Apache Kafka 4.1 Documentation: Basic Kafka Operations</em> (<a href="https://kafka.apache.org/41/operations/basic-kafka-operations/">kafka.apache.org</a>)</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Ekosistem Kafka: Kafka Connect, Schema Registry, dan Kafka Streams</h2></summary>
<p><strong>Catatan:</strong> Memperkenalkan komponen integrasi data standar (Connect), pengelolaan kontrak skema antarprodusen-konsumen, serta pustaka pemrosesan aliran tertanam Kafka Streams.</p>
<details>
<summary><h3>A. Arsitektur Kafka Connect: Source Connector, Sink Connector, dan Task</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan kerangka integrasi deklaratif untuk menarik/mendorong data antara Kafka dan sistem eksternal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan peran Connector, Task, Worker, serta mode standalone vs distributed.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemisahan definisi tugas (Connector) dan eksekusi paralel (Task)</li>
<li>Mode distributed Connect dengan topik internal config, offsets, status</li>
<li>Fault tolerance dan rebalancing task otomatis antar worker</li>
<li>Dukungan exactly-once source connectors sejak Kafka 3.3+</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kafka Connect adalah kerangka kerja berbasis konfigurasi yang mengeksekusi plugin Source (mengimpor data ke Kafka) dan Sink (mengekspor data dari Kafka) melalui unit kerja paralel bernama Task.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika sebuah Source Connector menargetkan 16 tabel dan dikonfigurasi `tasks.max = 4`, tiap worker task menangani rata-rata 16 / 4 = 4 tabel secara paralel.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Cluster Connect terdiri atas 3 worker node menjalankan 12 task sink; jika 1 worker mati, 4 task yang sebelumnya di sana otomatis didistribusikan ulang ke 2 worker yang tersisa (menjadi 6 task/worker). Latihan: Apa prasyarat agar source connector mendukung exactly-once? Jawaban: Konektor harus mampu mendefinisikan batas offset sumber yang presisi dan mengaktifkan `exactly.once.support=required`.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas penulisan plugin Java kustom tingkat lanjut di luar kontrak dasar Connect.</p>
<h4>Keterkaitan</h4>
<p>Menyiapkan integrasi sumber CDC/basis data sebelum pemrosesan di Flink (Bab 6) atau Spark (Bab 11).</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan mode standalone di produksi sehingga tidak ada failover otomatis saat node mati.</p>
<p><strong>Sumber:</strong> Apache Software Foundation, <em>Apache Kafka 3.9 Documentation: Kafka Connect Connector Development Guide</em> (<a href="https://kafka.apache.org/39/kafka-connect/connector-development-guide/">kafka.apache.org</a>)</p>
</details>
<details>
<summary><h3>B. Manajemen Offset Konektor, Converter, dan Single Message Transforms (SMT)</h3></summary>
<p><strong>Catatan:</strong> Mengulas mekanisme konversi format wire, penyimpanan offset eksternal, dan transformasi ringan per pesan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan batas kapan SMT tepat dipakai versus kapan logika harus dipindah ke Flink/Kafka Streams.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbedaan Converter (serialisasi byte) vs Transform/SMT (mutasi record)</li>
<li>Penyimpanan offset source connector di topic connect-offsets</li>
<li>Penggunaan SMT untuk masking ringan, rename field, dan routing topic</li>
<li>Penanganan record gagal melalui Errant Record Reporter dan DLQ</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Single Message Transform (SMT) memodifikasi setiap pesan secara stateless saat melintas di Kafka Connect tanpa perlu menulis dan men-deploy aplikasi stream processing terpisah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Overhead SMT per pesan bersifat O(1) dan stateless. Jika satu worker memproses 20.000 msg/s, penambahan SMT dengan latensi 0,02 ms masih menyerap 20.000 &times; 0,02 = 400 ms waktu CPU per detik (0,4 core).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: SMT `ReplaceField` menyembunyikan kolom `nik` sebelum data dikirim ke sink analitik, lalu `TimestampRouter` mengarahkan rekaman tanggal `2026-12-17` ke topic `logs-2026.12.17`. Latihan: Mengapa SMT tidak dapat digunakan untuk menghitung rata-rata penjualan 5 menit terakhir? Jawaban: Karena SMT bersifat stateless dan hanya melihat 1 pesan pada satu waktu tanpa jendela maupun join.</p>
<h4>Batas Cakupan</h4>
<p>Validasi kualitas data menyeluruh dan tata kelola DLQ dibahas di Bab 13A.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Connect Bab 5A dengan tata kelola PII di Bab 13D.</p>
<h4>Kesalahan umum</h4>
<p>Menumpuk puluhan SMT kompleks untuk menggantikan logika ETL atau agregasi stateful.</p>
<p><strong>Sumber:</strong> Apache Software Foundation, <em>Apache Kafka 3.9 Documentation: Kafka Connect Connector Development Guide</em> (<a href="https://kafka.apache.org/39/kafka-connect/connector-development-guide/">kafka.apache.org</a>)</p>
</details>
<details>
<summary><h3>C. Evolusi Skema Data dan Kompatibilitas Backward/Forward/Full</h3></summary>
<p><strong>Catatan:</strong> Membahas kontrak skema (Avro/Protobuf/JSON Schema) untuk mencegah kerusakan konsumen saat produsen berubah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan mode kompatibilitas skema dan urutan upgrade producer vs consumer yang aman.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Masalah coupling implisit pada JSON tanpa skema terpusat</li>
<li>Perbedaan BACKWARD, FORWARD, dan FULL compatibility</li>
<li>Aturan penambahan kolom wajib memiliki nilai default pada Avro</li>
<li>Penggunaan Schema ID 4-byte pada header pesan alih-alih menyertakan skema penuh</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Schema Registry memvalidasi dan menyimpan versi skema secara terpusat sehingga setiap pesan Kafka hanya membawa ID skema 4-byte (plus 1 magic byte) diikuti payload biner ringkas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Penghematan ukuran payload: JSON mentah 420 byte (termasuk nama field berulang) menjadi payload Avro + header 5 byte = ~115 byte, atau penghematan 1 - (115/420) &approx; 72,6%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Skema `Transaksi` v1 memiliki `{id, jumlah}`. Mode `BACKWARD` mengizinkan penambahan `mata_uang` dengan `default: "IDR"` agar consumer v2 tetap dapat membaca data lama v1. Mode `FULL` mensyaratkan perubahan kompatibel maju sekaligus mundur (menambah/menghapus field ber-default saja). Latihan: Jika produsen menghapus field wajib tanpa default saat consumer lama masih aktif, kompatibilitas apa yang dilanggar? Jawaban: `BACKWARD` dan `FORWARD` sekaligus.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas instalasi klaster Schema Registry tertentu (Confluent/Apicurio) secara spesifik vendor.</p>
<h4>Keterkaitan</h4>
<p>Menjadi acuan deteksi drift skema di Bab 13B.</p>
<h4>Kesalahan umum</h4>
<p>Mengubah nama field atau tipe data langsung di produksi tanpa menaikkan versi skema kompatibel sehingga meracuni topic dengan Poison Pill.</p>
<p><strong>Sumber:</strong> Martin Kleppmann, <em>Designing Data-Intensive Applications</em>, Bab 11: Stream Processing (O'Reilly) (<a href="https://www.oreilly.com/library/view/designing-data-intensive-applications/9781491903063/ch11.html">oreilly.com</a>)</p>
</details>
<details>
<summary><h3>D. Topologi Kafka Streams: KStream, KTable, dan GlobalKTable</h3></summary>
<p><strong>Catatan:</strong> Memperkenalkan abstraksi pemrosesan aliran pustaka Java/Scala Kafka Streams tanpa cluster terpisah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memilih antara KStream, KTable, dan GlobalKTable untuk operasi filter, agregasi, dan join.</p>
<h4>Poin bahasan</h4>
<ul>
<li>KStream sebagai aliran append-only peristiwa tak terbatas</li>
<li>KTable sebagai tabel changelog yang menyimpan nilai terakhir per key</li>
<li>GlobalKTable yang mereplikasi seluruh partisi ke semua instance untuk join non-co-partitioned</li>
<li>Pembuatan DAG topology dengan StreamsBuilder (source &rarr; processor &rarr; sink)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kafka Streams memodelkan aplikasi sebagai Directed Acyclic Graph (DAG) dari stream processor; KStream merepresentasikan fakta historis, sedangkan KTable merepresentasikan state terkini yang dapat ditimpa.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk join KStream-KTable standar, kedua topic wajib co-partitioned (jumlah partisi sama dan key identik). Jika dimensi GlobalKTable berukuran 50 MB dan dijalankan pada 8 pod, total memori replika dimensi = 8 &times; 50 = 400 MB.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Topic `klik` (KStream, 12 partisi) digabung dengan `produk` (GlobalKTable, 3 partisi, ukuran 40 MB) sehingga join tidak memerlukan repartition topic `klik`. Latihan: Kapan GlobalKTable sebaiknya diganti menjadi lookup eksternal? Jawaban: Ketika ukuran dataset dimensi terlalu besar untuk ditampung RAM/disk setiap pod aplikasi.</p>
<h4>Batas Cakupan</h4>
<p>Perbandingan komprehensif Kafka Streams vs Flink vs Spark dibahas di Bab 12.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan langsung dualitas stream-table dari Bab 1E.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan KStream-KTable join pada dua topic yang berbeda jumlah partisi sehingga memicu exception `TopologyException`.</p>
<p><strong>Sumber:</strong> Apache Software Foundation, <em>Apache Kafka 4.2 Documentation: Kafka Streams Introduction</em> (<a href="https://kafka.apache.org/42/streams/introduction/">kafka.apache.org</a>)</p>
</details>
<details>
<summary><h3>E. State Store Lokal RocksDB, Standby Replica, dan Exactly-Once v2</h3></summary>
<p><strong>Catatan:</strong> Mengupas ketahanan state lokal pada Kafka Streams, pemulihan cepat, serta EOS v2 (KIP-447).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyetel `num.standby.replicas` dan mode `EXACTLY_ONCE_V2` pada produksi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Local state store RocksDB yang dicadangkan oleh compacted changelog topic</li>
<li>Peran standby replica untuk memangkas waktu pemulihan saat failover task</li>
<li>Mekanisme StreamsPartitionAssignor dan probing rebalance</li>
<li>Peningkatan efisiensi EXACTLY_ONCE_V2 dibanding EOS v1</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Setiap task Kafka Streams menyimpan state lokal di RocksDB yang setiap mutasinya dicatat ke changelog topic Kafka terkompaksi; `num.standby.replicas` menjaga salinan hangat state tersebut di node lain.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Waktu pemulihan task tanpa standby adalah T_restore = ukuran_state / throughput_changelog. Untuk state 12 GB pada laju baca 60 MB/s, T_restore = 12.000 / 60 = 200 detik; dengan 1 standby hangat, pemulihan hanya ~1–5 detik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Mengaktifkan `processing.guarantee=exactly_once_v2` (membutuhkan broker &ge; 2.5) mengurangi jumlah koneksi producer transaksional dari 1 per task menjadi 1 per thread aplikasi. Untuk 20 task di atas 2 thread, koneksi turun dari 20 menjadi 2 (penghematan 90%). Latihan: Berapa konsumsi disk total untuk state 5 GB dengan `num.standby.replicas=2`? Jawaban: 5 &times; (1 aktif + 2 standby) = 15 GB.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada Kafka Streams; state backend Flink dibahas di Bab 9B.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi pemahaman transaksi Bab 3E dan dasar perbandingan fault tolerance Bab 12B.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan aplikasi stateful Kafka Streams di container ephemeral tanpa Persistent Volume sehingga setiap restart harus memulihkan seluruh changelog dari nol.</p>
<p><strong>Sumber:</strong> Apache Software Foundation, <em>Apache Kafka 2.6 Documentation: Kafka Streams Architecture</em> (<a href="https://kafka.apache.org/26/streams/architecture/">kafka.apache.org</a>)</p>
</details>
</details>

<details>
<summary><h2>Bab 6: Arsitektur Runtime dan Model Eksekusi Apache Flink</h2></summary>
<p><strong>Catatan:</strong> Membahas arsitektur terdistribusi Apache Flink, penjadwalan task slot, chaining operator, manajemen memori dan backpressure berbasis kredit, antarmuka DataStream vs SQL, serta integrasi konektor Kafka.</p>
<details>
<summary><h3>A. JobManager, TaskManager, Task Slot, dan Siklus Hidup Job</h3></summary>
<p><strong>Catatan:</strong> Membedakan komponen master-worker dan isolasi resource komputasi di dalam cluster Flink.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung kebutuhan jumlah TaskManager dan task slot untuk sebuah job Flink.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tiga komponen JobManager: Dispatcher, ResourceManager, dan JobMaster</li>
<li>TaskManager sebagai worker JVM dengan sejumlah task slot tetap</li>
<li>Slot sharing group untuk membagi slot antar operator berbeda dalam satu pipeline</li>
<li>Alur eksekusi dari JobGraph &rarr; ExecutionGraph &rarr; Task fisik</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>TaskManager membagi sumber daya memorinya secara merata ke dalam S task slot; satu task slot dapat menampung satu subtask dari setiap operator berbeda melalui mekanisme slot sharing.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika job memiliki paralelisme maksimum P_max dan setiap TaskManager menyediakan S slot, jumlah TaskManager minimum adalah N_TM = ceil(P_max / S).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Job Flink memiliki paralelisme Source=8, Filter=8, WindowAgg=16, Sink=8, sehingga P_max = 16. Dengan 4 slot per TaskManager, dibutuhkan ceil(16 / 4) = 4 TaskManager. Latihan: Jika 1 TaskManager mati dan cluster tidak punya slot cadangan, apa status job? Jawaban: Job beralih ke `RESTARTING` dan gagal bila melampaui restart strategy sampai slot tersedia kembali.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas deployment Kubernetes Operator YAML secara mendalam (dibahas di Bab 12C).</p>
<h4>Keterkaitan</h4>
<p>Menyiapkan dasar operasional sebelum membahas memori dan backpressure di Bab 6C.</p>
<h4>Kesalahan umum</h4>
<p>Mengira satu task slot menyediakan isolasi CPU keras padahal slot di Flink secara default hanya membagi porsi managed memory.</p>
<p><strong>Sumber:</strong> Martin Kleppmann, <em>Designing Data-Intensive Applications</em>, Bab 11: Stream Processing (O'Reilly) (<a href="https://www.oreilly.com/library/view/designing-data-intensive-applications/9781491903063/ch11.html">oreilly.com</a>)</p>
</details>
<details>
<summary><h3>B. Operator Chaining, Parallelism, dan Distribusi DataStream</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan penggabungan operator se-thread dan strategi partisi data antar task (rebalance, keyBy, broadcast).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengurangi overhead serialisasi dan jaringan dengan merancang operator chaining yang tepat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Syarat chaining: paralelisme sama, relasi forward 1-ke-1, slot sharing sama</li>
<li>Perbedaan forward, rebalance, rescale, keyBy (hash), dan broadcast</li>
<li>Dampak data shuffle jaringan akibat keyBy antar operator</li>
<li>Penggunaan disableChaining() hanya saat diperlukan isolasi diagnostik</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Operator chaining menggabungkan beberapa operator berurutan menjadi satu task yang berjalan pada satu thread JVM untuk menghilangkan overhead serialisasi byte dan antrean antar-thread.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika serialisasi dan antrean menambah latensi 0,15 ms per hop jaringan/thread, maka menggabungkan 4 operator (Source &rarr; Map &rarr; Filter &rarr; FlatMap) menjadi 1 chain memangkas 3 &times; 0,15 = 0,45 ms per batch kecil.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pipeline `source(8) &rarr; parse(8) &rarr; keyBy(userId) &rarr; agg(8)` membentuk 2 chain: `source+parse` dan `agg`. Perpindahan data hanya melewati jaringan di batas `keyBy`. Latihan: Apa akibatnya bila operator `map` diberi paralelisme 12 setelah `source` 8? Jawaban: Chaining terputus dan Flink otomatis menyisipkan shuffle `rebalance` ke jaringan.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada perilaku DataStream Flink; penanganan data skew runtime dibahas di Bab 14D.</p>
<h4>Keterkaitan</h4>
<p>Berhubungan langsung dengan efisiensi window dan join di Bab 8 dan Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Mematikan operator chaining secara global pada pipeline berkecepatan tinggi sehingga CPU habis untuk serialisasi internal.</p>
<p><strong>Sumber:</strong> Martin Kleppmann, <em>Designing Data-Intensive Applications</em>, Bab 11: Stream Processing (O'Reilly) (<a href="https://www.oreilly.com/library/view/designing-data-intensive-applications/9781491903063/ch11.html">oreilly.com</a>)</p>
</details>
<details>
<summary><h3>C. Pengelolaan Memori Flink, Backpressure Berbasis Kredit, dan Spill</h3></summary>
<p><strong>Catatan:</strong> Menguraikan struktur memori TaskManager dan mekanisme alami propagasi tekanan balik (backpressure).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mendiagnosis bottleneck dari status backpressure dan menyesuaikan porsi managed memory untuk RocksDB.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Segmen memori TaskManager: Framework, Task Heap, Managed Memory, dan Network Buffers</li>
<li>Credit-based flow control pada lapisan jaringan Netty Flink</li>
<li>Propagasi backpressure dari Sink lambat mundur menuju Source</li>
<li>Pemisahan beban memori antara operator stateful (RocksDB) vs stateless</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Managed memory dikelola langsung oleh Flink di luar JVM Heap (off-heap) untuk menampung cache/memtable RocksDB, sementara network buffer menopang mekanisme flow control berbasis kredit antar task.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dengan Total Process Memory 8 GB: setelah overhead JVM (~1 GB) dan Framework/Network (~1 GB), sisa ~6 GB dibagi antara Task Heap (misalnya 35% &approx; 2,1 GB) dan Managed Memory RocksDB (misalnya 65% &approx; 3,9 GB).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sink basis data melambat hingga kapasitasnya turun dari 20.000 msg/s menjadi 8.000 msg/s. Buffer jaringan hilir cepat habis, kredit tidak lagi dikirim ke operator Window, dan dalam hitungan detik Source Kafka berhenti menarik pesan sehingga laju turun stabil di 8.000 msg/s tanpa kehabisan memori (OOM). Latihan: Mengapa operator yang melabeli `100% backpressured` biasanya BUKAN akar masalah? Jawaban: Karena operator tersebut hanya tertahan menunggu ruang di operator hilirnya (penyebab sebenarnya berada di operator paling hilir yang `busy` 100%).</p>
<h4>Batas Cakupan</h4>
<p>Penanganan checkpointing saat backpressure tinggi dibahas pada Unaligned Checkpoints Bab 9D.</p>
<h4>Keterkaitan</h4>
<p>Menjadi rujukan langsung saat troubleshooting backpressure Bab 14B.</p>
<h4>Kesalahan umum</h4>
<p>Menyetel managed memory terlalu kecil untuk RocksDB sehingga memicu thrashing disk dan pelambatan checkpoint drastis.</p>
<p><strong>Sumber:</strong> Martin Kleppmann, <em>Designing Data-Intensive Applications</em>, Bab 11: Stream Processing (O'Reilly) (<a href="https://www.oreilly.com/library/view/designing-data-intensive-applications/9781491903063/ch11.html">oreilly.com</a>)</p>
</details>
<details>
<summary><h3>D. DataStream API vs Table API dan Flink SQL untuk Logika Deklaratif</h3></summary>
<p><strong>Catatan:</strong> Membandingkan API prosedural tingkat rendah dengan antarmuka relasional deklaratif berbasis SQL.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memilih API yang paling tepat untuk kebutuhan logika bisnis, optimasi query, dan produktivitas tim.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Keunggulan DataStream API: kontrol penuh state, timer, dan ProcessFunction</li>
<li>Keunggulan Flink SQL: optimasi query otomatis (Calcite), kecepatan iterasi</li>
<li>Interoperabilitas antara DataStream dan Table API dalam satu job</li>
<li>Keterbatasan Flink SQL pada pola sekuensial atau custom eviction kompleks</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Flink SQL dan Table API menyusun eksekusi secara deklaratif menggunakan optimizer Apache Calcite yang menghasilkan rencana fisik DataStream optimal tanpa boilerplate Java.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk agregasi tumbling window 5 menit sederhana, kode DataStream umumnya membutuhkan 60–90 baris Java, sedangkan Flink SQL hanya memerlukan ~8 baris `SELECT ... GROUP BY TUMBLE(...)` dengan efisiensi eksekusi setara.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Tim analitik menghitung total transaksi per merchant setiap 1 menit memakai Flink SQL, lalu mengonversi hasilnya ke DataStream (`toDataStream`) untuk memanggil klien notifikasi khusus ber-timer. Latihan: Kapan DataStream API wajib dipakai alih-alih SQL? Jawaban: Saat membutuhkan manipulasi timer level milidetik, state kompleks kustom, atau integrasi aturan dinamis BroadcastState (Bab 17C).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas sintaks SQL dasar relasional (dibahas di Buku 05).</p>
<h4>Keterkaitan</h4>
<p>Terhubung dengan Temporal Join di Bab 10B dan agregasi real-time analytics Bab 16A.</p>
<h4>Kesalahan umum</h4>
<p>Mengeksekusi `SELECT *` tanpa batas waktu atau TTL pada dua tabel streaming raksasa di Flink SQL sehingga state membengkak tanpa henti.</p>
<p><strong>Sumber:</strong> Martin Kleppmann, <em>Designing Data-Intensive Applications</em>, Bab 11: Stream Processing (O'Reilly) (<a href="https://www.oreilly.com/library/view/designing-data-intensive-applications/9781491903063/ch11.html">oreilly.com</a>)</p>
</details>
<details>
<summary><h3>E. Konektor Sumber/Sink Flink dan Integrasi Terdistribusi dengan Kafka</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan konfigurasi `KafkaSource`, `KafkaSink`, serta mode pengiriman Exactly-Once antara Flink dan Kafka.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengintegrasikan Flink dengan Kafka secara idempoten maupun transaksional end-to-end.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Arsitektur Source API terpadu Flink: SplitEnumerator dan SourceReader</li>
<li>Konfigurasi start offset: earliest, latest, timestamp, committed</li>
<li>Pemetaan DeliveryGuarantee.AT_LEAST_ONCE vs EXACTLY_ONCE pada KafkaSink</li>
<li>Penanganan timeout transaksi Kafka agar selaras dengan checkpoint interval</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>KafkaSource membagi partisi menjadi split yang dibaca paralel oleh subtask Flink; posisi offset tiap split disimpan di dalam state checkpoint Flink (bukan hanya bergantung pada `__consumer_offsets`).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Syarat aman EOS KafkaSink: `transaction.timeout.ms` di Flink wajib lebih kecil dari `transaction.max.timeout.ms` broker (default 15 menit = 900.000 ms), namun harus jauh lebih besar dari interval checkpoint ditambah downtime maksimum.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Job Flink berjalan dengan interval checkpoint 60 detik; `transaction.timeout.ms` disetel 600.000 ms (10 menit) agar transaksi yang terbuka tetap valid saat terjadi gangguan sementara, sementara broker tetap menerima karena 10 menit &lt; 15 menit. Latihan: Apa yang terjadi jika job berhenti 20 menit lalu pulih dari checkpoint? Jawaban: Transaksi yang belum di-commit kedaluwarsa di broker dan data harus direplay dari offset checkpoint.</p>
<h4>Batas Cakupan</h4>
<p>Detail algoritma checkpoint barrier dibahas di Bab 9C.</p>
<h4>Keterkaitan</h4>
<p>Menyatukan ekosistem Kafka (Bab 2–4) dengan mekanisme watermark Flink (Bab 7).</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan `group.id` yang sama pada dua job Flink berbeda saat `setCommitOffsetsOnCheckpoints(true)` sehingga saling menimpa metrik lag.</p>
<p><strong>Sumber:</strong> Apache Software Foundation, <em>Apache Kafka 4.1 Documentation: Design</em> (<a href="https://kafka.apache.org/41/design/design/">kafka.apache.org</a>)</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Semantik Waktu dan Watermark di Apache Flink</h2></summary>
<p><strong>Catatan:</strong> Membahas tiga konsep waktu dalam pemrosesan aliran, cara kerja watermark sebagai penunjuk kemajuan waktu kejadian, strategi bounded out-of-orderness, deteksi partisi sepi (idleness), dan penanganan data terlambat.</p>
<details>
<summary><h3>A. Event Time, Ingestion Time, dan Processing Time pada Aliran Terdistribusi</h3></summary>
<p><strong>Catatan:</strong> Membedakan waktu kejadian nyata di sumber, waktu masuk ke sistem, dan waktu eksekusi di operator.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memilih semantik waktu yang menjamin hasil deterministik saat data tiba tidak berurutan atau di-replay.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Processing time: cepat tanpa overhead tetapi tidak deterministik</li>
<li>Ingestion time: timestamp saat rekaman diterima broker/source</li>
<li>Event time: timestamp yang melekat pada payload di perangkat asal</li>
<li>Kewajiban event time untuk hasil analitik yang reproducible saat backfill</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Event time adalah timestamp t_e saat peristiwa benar-benar terjadi di sumber; processing time adalah waktu jam sistem t_p saat operator Flink memproses peristiwa tersebut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Skew latensi ingest d = t_p - t_e. Pada sistem dengan gangguan jaringan sementara 45 detik, sebuah peristiwa t_e = 10:00:10 diproses pada t_p = 10:00:55 (d = 45 detik) dan masuk ke jendela yang berbeda bila memakai processing time.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dua transaksi terjadi pukul 09:59:55 tetapi tiba di Flink pukul 10:00:08 akibat kemacetan jaringan seluler. Dengan processing time keduanya salah masuk jendela 10:00–10:01; dengan event time keduanya tetap masuk jendela 09:59–10:00. Latihan: Saat melakukan replay log historis kemarin selama 10 menit hari ini, mengapa processing time merusak laporan per jam? Jawaban: Seluruh data 24 jam akan terkompresi masuk ke jendela 10 menit hari ini.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada definisi semantik waktu; desain window berbasis waktu dibahas di Bab 8.</p>
<h4>Keterkaitan</h4>
<p>Menjadi fondasi sebelum membahas mekanisme watermark di Bab 7B.</p>
<h4>Kesalahan umum</h4>
<p>Memakai processing time untuk agregasi keuangan harian lalu terkejut ketika hasil replay berbeda dari eksekusi awal.</p>
<p><strong>Sumber:</strong> Conduktor, <em>Event Time and Watermarks in Flink</em> (<a href="https://www.conduktor.io/glossary/event-time-and-watermarks-in-flink">conduktor.io</a>)</p>
</details>
<details>
<summary><h3>B. Definisi Watermark, Monotonitas, dan Propagasi Multi-Partisi</h3></summary>
<p><strong>Catatan:</strong> Menguraikan peran watermark W(t) sebagai penegasan kemajuan waktu kejadian di sepanjang DAG.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menelusuri bagaimana nilai watermark dihitung saat beberapa aliran atau partisi digabung.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Makna W(t): asersi bahwa seluruh event bertimestamp &le; t telah tiba</li>
<li>Sifat watermark yang meningkat secara monotonik</li>
<li>Aturan propagasi di operator multi-input: W_out = min(W_in_1, W_in_2, ..., W_in_k)</li>
<li>Interval emisi periodik default pipeline.auto-watermark-interval = 200 ms</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Watermark adalah rekaman kontrol khusus berstempel waktu t yang mengalir di dalam stream untuk memberi tahu operator hilir kapan jendela event-time dapat ditutup.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada operator hilir yang menerima K input paralel dengan watermark masing-masing W_1, ..., W_K, watermark efektif operator tersebut adalah W_eff = min_{i=1..K}(W_i).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sebuah window operator membaca 3 subtask sumber dengan watermark masing-masing 10:05:10, 10:05:08, dan 10:04:12. Watermark efektif operator tertahan di min(10:05:10, 10:05:08, 10:04:12) = 10:04:12 sehingga jendela [10:04:00, 10:05:00) belum bisa ditutup. Latihan: Apa yang terjadi jika satu subtask tidak pernah mengirim event baru? Jawaban: Watermark global membeku (stalled) di nilai terakhir subtask tersebut; solusinya dibahas di Bab 7D.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas debugging API REST metrik watermark secara mendalam (dibahas di Bab 14D).</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan semantik waktu Bab 7A dengan strategi bounded out-of-orderness di Bab 7C.</p>
<h4>Kesalahan umum</h4>
<p>Mengharapkan jendela tertutup hanya berdasarkan datangnya data baru tanpa memeriksa nilai watermark efektif.</p>
<p><strong>Sumber:</strong> Conduktor, <em>Event Time and Watermarks in Flink</em> (<a href="https://www.conduktor.io/glossary/event-time-and-watermarks-in-flink">conduktor.io</a>)</p>
</details>
<details>
<summary><h3>C. Strategi Bounded Out-of-Orderness dan Penalaan Batas Keterlambatan</h3></summary>
<p><strong>Catatan:</strong> Menghitung parameter delay keterlambatan berdasarkan distribusi empiris p99 jaringan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan batas `forBoundedOutOfOrderness` secara terukur dan menghindari tebakan sembarang.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbedaan forMonotonousTimestamps vs forBoundedOutOfOrderness</li>
<li>Rumus emisi: W = max(observed_ts) - B (dengan B = maxOutOfOrderness)</li>
<li>Trade-off antara B terlalu kecil (data terbuang) vs B terlalu besar (latensi naik)</li>
<li>Penentuan B secara empiris dari persentil p99 lag ingest</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Strategi Bounded Out-of-Orderness menghasilkan watermark yang tertinggal sebesar konstanta durasi B di belakang timestamp terbesar yang pernah diamati di partisi sumber.</p>
<h4>Rumus &amp; prosedur</h4>
<p>W(t) = max(t_obs) - B. Jika B = p99(t_ingest - t_event) + margin, maka sekitar 99%+ peristiwa datang tepat waktu sebelum watermark melewatinya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pengukuran 1 juta event menunjukkan p99 keterlambatan jaringan 1,2 detik; tim menambahkan margin keamanan 0,8 detik sehingga B = 2,0 detik. Saat event bertimestamp 10:01:05,000 tiba, watermark yang dipancarkan adalah 10:01:05,000 - 2,000 = 10:01:03,000. Latihan: Jika B dinaikkan dari 2 detik menjadi 30 detik, apa dampak pada jendela 1 menit? Jawaban: Setiap hasil jendela baru keluar minimal 30 detik lebih lambat dan state jendela bertahan lebih lama di memori.</p>
<h4>Batas Cakupan</h4>
<p>Penanganan ekor distribusi &gt; 1% yang masih datang melewati watermark dibahas di Bab 7E.</p>
<h4>Keterkaitan</h4>
<p>Menentukan kapan jendela pada Bab 8A–8B dipicu.</p>
<h4>Kesalahan umum</h4>
<p>Menetapkan `forMonotonousTimestamps()` pada aliran dari aplikasi mobile yang sering mengalami keterlambatan acak.</p>
<p><strong>Sumber:</strong> Conduktor, <em>Event Time and Watermarks in Flink</em> (<a href="https://www.conduktor.io/glossary/event-time-and-watermarks-in-flink">conduktor.io</a>)</p>
</details>
<details>
<summary><h3>D. Deteksi Idle Source dengan withIdleness untuk Partisi Kafka Sepi</h3></summary>
<p><strong>Catatan:</strong> Mencegah satu partisi kosong atau subtask tanpa tugas menahan kemajuan watermark seluruh job.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengonfigurasi timeout `withIdleness` agar jendela tetap tertutup saat trafik tidak merata.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Akar masalah partisi Kafka sepi yang memblokir min(W_i)</li>
<li>Aktivasi .withIdleness(Duration) pada WatermarkStrategy</li>
<li>Mekanisme pelepasan status idle otomatis begitu event baru tiba</li>
<li>Pemilihan ambang durasi idle agar tidak terlalu agresif</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Deteksi idle source menandai input paralel yang tidak menerima satu pun peristiwa selama durasi T_idle sebagai nonaktif (idle) sehingga dikecualikan sementara dari perhitungan `min(W_i)`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika subtask s tidak menerima record pada selang [t_now - T_idle, t_now], maka W_eff = min_{i &ne; s}(W_i). Begitu 1 record tiba di s, s kembali aktif dalam perhitungan minimum.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Topik transaksi memiliki 12 partisi, tetapi pada malam hari partisi 11 tidak menerima trafik selama 3 menit sementara 11 partisi lain sudah di 02:10:00. Dengan `.withIdleness(Duration.ofSeconds(30))`, setelah 30 detik partisi 11 diabaikan dari perhitungan minimum sehingga jendela 02:09–02:10 tetap tertutup tepat waktu. Latihan: Apa risiko jika `T_idle` disetel terlalu singkat (misalnya 100 ms)? Jawaban: Partisi aktif berjeda singkat dianggap idle, menyebabkan watermark melompat terlalu cepat dan meningkatkan data late dropped.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada penanganan di sisi sumber; pemantauan metrik `currentOutputWatermark` dibahas di Bab 14D.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi aturan propagasi multi-partisi pada Bab 7B.</p>
<h4>Kesalahan umum</h4>
<p>Menyalin contoh pipeline Flink produksi tanpa menyertakan `withIdleness()`, lalu gagal menutup jendela saat staging sepi.</p>
<p><strong>Sumber:</strong> Factor House, <em>How to Fix Flink Windows That Never Fire or Drop Late Events</em> (<a href="https://factorhouse.io/resources/flink/troubleshooting/flink-watermarks-late-data/">factorhouse.io</a>)</p>
</details>
<details>
<summary><h3>E. Penanganan Data Terlambat: Allowed Lateness dan Side Output</h3></summary>
<p><strong>Catatan:</strong> Mengelola tiga lapis pertahanan terhadap keterlambatan: out-of-orderness, allowed lateness, dan side output.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu merancang jalur koreksi hasil (re-firing) sekaligus menangkap data terlalu terlambat untuk audit.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perilaku default drop dan kenaikan metrik numLateRecordsDropped</li>
<li>Konfigurasi allowedLateness(Duration) untuk menahan state jendela tetap hidup</li>
<li>Pemicuan ulang (update/retraction) saat event terlambat tiba dalam masa lateness</li>
<li>Pengarahan data super-terlambat ke OutputTag Side Output</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Allowed lateness memperpanjang masa simpan state jendela dari W = window_end hingga W = window_end + L_allow; data yang tiba melewati W = window_end + L_allow dialihkan ke Side Output alih-alih hilang diam-diam.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Total waktu tunggu maksimum sebuah jendela sebelum dihapus permanen adalah window_size + B + L_allow. Untuk jendela 5 menit, B = 10 detik, dan L_allow = 1 menit, state dipertahankan setidaknya 6 menit 10 detik dalam event time.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jendela [10:00, 10:01) ditutup awal saat watermark mencapai 10:01:00. Dengan `allowedLateness(30s)`, event bertimestamp 10:00:45 yang tiba pada watermark 10:01:12 tetap digabungkan dan memicu emisi pembaruan ke sink. Event bertimestamp 10:00:20 yang tiba pada watermark 10:02:00 ditangkap ke Side Output untuk rekonsiliasi batch. Latihan: Mengapa sink yang menerima output jendela dengan `allowedLateness &gt; 0` wajib mendukung upsert? Jawaban: Karena satu jendela dapat dipancarkan lebih dari sekali dengan nilai yang diperbarui.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas arsitektur pemrosesan batch rekonsiliasi penuh (lihat Buku 13).</p>
<h4>Keterkaitan</h4>
<p>Terhubung dengan pemodelan telemetri perangkat offline di Bab 18B.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan data terlambat di-drop diam-diam tanpa Side Output maupun alarm pada metrik `numLateRecordsDropped`.</p>
<p><strong>Sumber:</strong> Factor House, <em>How to Fix Flink Windows That Never Fire or Drop Late Events</em> (<a href="https://factorhouse.io/resources/flink/troubleshooting/flink-watermarks-late-data/">factorhouse.io</a>)</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Operasi Window dan Agregasi Berbasis Waktu di Flink</h2></summary>
<p><strong>Catatan:</strong> Memetakan jenis-jenis jendela waktu (tumbling, sliding, session, global) serta pola fungsi agregasi inkremental dan penuh untuk menjaga efisiensi memori state.</p>
<details>
<summary><h3>A. Tumbling Window dan Sliding Window untuk Agregasi Periodik</h3></summary>
<p><strong>Catatan:</strong> Membandingkan jendela tidak tumpang tindih dengan jendela bergeser yang saling beririsan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung faktor duplikasi memori saat menerapkan sliding window berukuran besar.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tumbling window: ukuran tetap S tanpa irisan (setiap event masuk 1 jendela)</li>
<li>Sliding window: ukuran S dan langkah geser H (setiap event masuk S/H jendela)</li>
<li>Biaya state dan CPU sebanding dengan rasio tumpang tindih S / H</li>
<li>Penyelarasan offset zona waktu (mis. UTC+7) pada jendela harian</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Tumbling window membagi waktu menjadi interval diskret yang saling lepas [kS, (k+1)S). Sliding window membentuk interval berukuran S yang dimulai setiap interval slide H.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jumlah jendela tempat satu peristiwa masuk adalah R = ceil(S / H). Jika S = 1 jam (60 menit) dan H = 1 menit, setiap peristiwa direplikasi ke dalam R = 60 jendela aktif secara bersamaan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pipeline memproses 10.000 event/s dalam sliding window S = 10 menit (600 detik), H = 10 detik. Faktor duplikasi R = 600 / 10 = 60, sehingga 10.000 event/s memicu 600.000 pembaruan state/s (dibanding hanya 10.000/s pada tumbling window). Latihan: Berapa jendela per hari untuk tumbling window 15 menit? Jawaban: (24 &times; 60) / 15 = 96 jendela.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada window berbasis event time; session window dibahas di Bab 8B.</p>
<h4>Keterkaitan</h4>
<p>Mendasari perhitungan fitur velocity deteksi penipuan di Bab 17B.</p>
<h4>Kesalahan umum</h4>
<p>Membuat sliding window 24 jam dengan slide 1 detik secara langsung tanpa pre-aggregation bertingkat sehingga menghabiskan memori RocksDB.</p>
<p><strong>Sumber:</strong> Conduktor, <em>Event Time and Watermarks in Flink</em> (<a href="https://www.conduktor.io/glossary/event-time-and-watermarks-in-flink">conduktor.io</a>)</p>
</details>
<details>
<summary><h3>B. Session Window dengan Gap Dinamis dan Penggabungan Sesi</h3></summary>
<p><strong>Catatan:</strong> Mengelompokkan peristiwa aktivitas pengguna berdasarkan jarak keheningan (inactivity gap).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu merancang session window statis maupun dinamis beserta dampak penggabungan (merging) state.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Session window menutup setelah tidak ada aktivitas selama gap G</li>
<li>Mekanisme window merging saat event terlambat menjembatani dua sesi</li>
<li>Perbedaan static gap vs dynamic gap (bergantung pada atribut event)</li>
<li>Penggunaan sessionization pada clickstream dan interaksi IoT</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Session window mengelompokkan peristiwa per kunci menjadi satu sesi selama jeda antara dua peristiwa berurutan kurang dari atau sama dengan gap G.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dua sesi [a, b] dan [c, d] dengan c - b &le; G digabung menjadi satu sesi tunggal [a, d] beserta gabungan state keduanya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pengguna mengklik halaman pada menit 01, 04, 10, dan 25 dengan gap G = 10 menit. Karena 04-01 = 3 &le; 10 dan 10-04 = 6 &le; 10, tiga klik pertama masuk Sesi 1 [01, 20); karena 25-10 = 15 &gt; 10, klik keempat membuka Sesi 2 [25, 35). Latihan: Jika kemudian event terlambat masuk pada menit 18, apa yang terjadi? Jawaban: Karena 18-10 = 8 &le; 10 dan 25-18 = 7 &le; 10, Sesi 1 dan Sesi 2 digabung menjadi satu sesi [01, 35).</p>
<h4>Batas Cakupan</h4>
<p>Pemodelan funnel bisnis berbasis sesi dibahas pada studi kasus Bab 16B.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan konsep merging window dengan fungsi agregasi di Bab 8D.</p>
<h4>Kesalahan umum</h4>
<p>Memakai session window pada data dengan interval rapat tanpa henti sehingga sesi tidak pernah menutup dan state tumbuh tak terbatas.</p>
<p><strong>Sumber:</strong> Conduktor, <em>Event Time and Watermarks in Flink</em> (<a href="https://www.conduktor.io/glossary/event-time-and-watermarks-in-flink">conduktor.io</a>)</p>
</details>
<details>
<summary><h3>C. Global Window, Custom Trigger, dan Evictor Berbasis Kondisi</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan kontrol penuh kapan perhitungan jendela dipicu dan elemen mana yang dibuang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mencegah kebocoran state pada GlobalWindow dengan mendefinisikan custom trigger yang tepat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sifat GlobalWindow yang melempar semua event per key ke satu jendela raksasa</li>
<li>Default NeverTrigger pada GlobalWindow (tidak pernah memicu hasil!)</li>
<li>Pembuatan custom trigger berbasis hitungan (CountTrigger), waktu, atau nilai</li>
<li>Penggunaan Evictor untuk membuang elemen lama (mis. mempertahankan N terakhir)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>GlobalWindow menempatkan seluruh peristiwa untuk suatu kunci dalam satu jendela tunggal berbatas akhir Long.MAX_VALUE; tanpa Trigger kustom, hasil tidak akan pernah dikeluarkan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika trigger `CountTrigger.of(100)` dipasangkan dengan `PurgingTrigger`, setiap 100 elemen jendela dipicu lalu state dibersihkan sehingga memori per kunci konstan O(100) bukan O(N).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sensor getaran mengirim 500 bacaan/menit; tim menggunakan `GlobalWindow` + `PurgingTrigger(CountTrigger.of(250))` sehingga rata-rata dikeluarkan tepat 2 kali per menit (tiap 250 sampel) tanpa bergantung pada clock. Latihan: Mengapa memakai `CountTrigger.of(100)` tanpa purging berisiko menyebabkan OOM? Jawaban: Karena Flink hanya memicu evaluasi tanpa menghapus daftar elemen lama di dalam state jendela.</p>
<h4>Batas Cakupan</h4>
<p>Penggunaan CEP untuk urutan pola sekuensial dibahas di Bab 10D.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi jenis window standar di Bab 8A–8B.</p>
<h4>Kesalahan umum</h4>
<p>Lupa menambahkan trigger saat memilih `GlobalWindows.create()` sehingga pipeline tampak berjalan tetapi menghasilkan 0 output.</p>
<p><strong>Sumber:</strong> Factor House, <em>How to Fix Flink Windows That Never Fire or Drop Late Events</em> (<a href="https://factorhouse.io/resources/flink/troubleshooting/flink-watermarks-late-data/">factorhouse.io</a>)</p>
</details>
<details>
<summary><h3>D. Fungsi Agregasi Inkremental: ReduceFunction dan AggregateFunction</h3></summary>
<p><strong>Catatan:</strong> Menjaga ukuran state tetap konstan O(1) dengan mengakumulasi nilai seiring kedatangan setiap rekaman.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengubah fungsi window berbasis buffer mentah menjadi `AggregateFunction` yang hemat memori.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbedaan tipe input-output pada ReduceFunction (tipe sama) vs AggregateFunction (IN, ACC, OUT)</li>
<li>Kompleksitas memori O(1) per kunci/jendela dibanding O(N) penyimpanan list mentah</li>
<li>Dukungan operasi merge() pada AggregateFunction untuk Session Window</li>
<li>Efisiensi untuk perhitungan count, sum, avg, min, max, dan HyperLogLog</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Agregasi inkremental memproses setiap peristiwa satu per satu saat masuk ke jendela dan hanya menyimpan satu nilai akumulator ringkas di state, alih-alih menampung seluruh daftar peristiwa mentah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk jendela 1 jam berisi N = 1.000.000 transaksi @ 200 byte, buffer mentah menghabiskan 200 MB per kunci; akumulator `AggregateFunction` rata-rata `(sum: 8B, count: 8B)` hanya menghabiskan 16 byte (penghematan 99,99999%).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Menghitung rata-rata harga dengan akumulator `(sum, count)`. Tiga event harga Rp10.000, Rp20.000, Rp30.000 memperbarui state berturut-turut: `(10.000, 1) &rarr; (30.000, 2) &rarr; (60.000, 3)` dan mengeluarkan `60.000 / 3 = Rp20.000`. Latihan: Mengapa `ReduceFunction` kurang fleksibel untuk menghitung rata-rata? Jawaban: Karena tipe input dan state wajib identik; `AggregateFunction` memisahkan tipe akumulator `(sum, count)` dari output akhir `double`.</p>
<h4>Batas Cakupan</h4>
<p>Kasus perhitungan median tepat (non-decomposable) memerlukan struktur data aproksimasi seperti T-Digest di luar cakupan bab ini.</p>
<h4>Keterkaitan</h4>
<p>Menjadi pasangan optimal saat digabungkan dengan `ProcessWindowFunction` di Bab 8E.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan `ProcessWindowFunction` tunggal untuk menghitung sekadar SUM/COUNT sehingga memori jendela meledak saat trafik memuncak.</p>
<p><strong>Sumber:</strong> Conduktor, <em>Event Time and Watermarks in Flink</em> (<a href="https://www.conduktor.io/glossary/event-time-and-watermarks-in-flink">conduktor.io</a>)</p>
</details>
<details>
<summary><h3>E. ProcessWindowFunction dan Kombinasi dengan Agregasi Inkremental</h3></summary>
<p><strong>Catatan:</strong> Mengakses metadata jendela (start, end, key, watermark) tanpa mengorbankan efisiensi memori state.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menerapkan pola hibrida `aggregate(AggregateFunction, ProcessWindowFunction)`.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kemampuan ProcessWindowFunction mengakses Context (window.getStart/End, currentWatermark)</li>
<li>Kelemahan ProcessWindowFunction tunggal: buffer seluruh elemen mentah hingga jendela tutup</li>
<li>Pola gabungan: AggregateFunction mereduksi per event, ProcessWindowFunction membungkus 1 hasil akhir</li>
<li>Pengayaan hasil dengan key, rentang waktu ISO-8601, dan flag late update</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kombinasi `aggregate(aggFunc, processFunc)` menyatukan efisiensi memori O(1) agregasi inkremental dengan akses penuh metadata jendela saat jendela dipicu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Saat jendela ditutup, `processFunc.process(...)` hanya menerima `Iterable` berisi tepat 1 elemen (hasil akhir dari `aggFunc`), sehingga latensi penutupan jendela O(1).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Job menghitung jumlah klik per kampanye tiap 5 menit dan menambahkan `window_start`, `window_end`, dan `processing_ts` ke payload JSON keluaran. Memakai pola kombinasi memangkas ukuran checkpoint state dari 40 GB (list klik mentah) menjadi 180 MB (akumulator hitung). Latihan: Kapan `ProcessWindowFunction` tunggal tetap diperlukan? Jawaban: Hanya bila logika memerlukan pengurutan ulang atau perbandingan seluruh elemen mentah dalam satu jendela.</p>
<h4>Batas Cakupan</h4>
<p>Untuk pola state bebas tanpa window tetap, gunakan KeyedProcessFunction (dirujuk di Bab 9A).</p>
<h4>Keterkaitan</h4>
<p>Menyiapkan dasar agregasi efisien untuk studi kasus analitik Bab 16A.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan koleksi ArrayList besar di dalam variable instance Java alih-alih di Flink Managed State sehingga hilang saat failover.</p>
<p><strong>Sumber:</strong> Conduktor, <em>Event Time and Watermarks in Flink</em> (<a href="https://www.conduktor.io/glossary/event-time-and-watermarks-in-flink">conduktor.io</a>)</p>
</details>
</details>

<details>
<summary><h2>Bab 9: State Management dan Fault Tolerance di Apache Flink</h2></summary>
<p><strong>Catatan:</strong> Mengupas pengelolaan state terkelola (Keyed & Operator State), perbandingan state backend Heap vs RocksDB, algoritma checkpoint Chandy-Lamport, unaligned/incremental checkpoints, dan perbedaan savepoint.</p>
<details>
<summary><h3>A. Keyed State vs Operator State dan Pemilihan Primitif State</h3></summary>
<p><strong>Catatan:</strong> Membedakan state yang dipartisi per kunci dari state yang terikat pada tiap instansi paralel operator.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memilih struktur primitif state (`ValueState`, `ListState`, `MapState`, `ReducingState`) yang optimal.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Keyed State (terikat keyBy): ValueState, ListState, MapState, ReducingState, AggregatingState</li>
<li>Operator State (tanpa keyBy): ListState untuk menyimpan offset split sumber</li>
<li>UnionListState dan BroadcastState untuk distribusi aturan/konfigurasi dinamis</li>
<li>Kewajiban memakai managed state agar dijamin ikut ter-checkpoint</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Keyed State menyimpan satu nilai terisolasi untuk setiap kunci unik pada `KeyedStream`, sedangkan Operator State terikat pada subtask operator dan digunakan oleh sumber/sink atau broadcast rule.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jumlah entri state pada `MapState<String, Long>` untuk 1 juta pengguna dengan rata-rata 5 kategori per pengguna adalah 5.000.000 entri; akses satu kategori bersifat O(1) tanpa perlu mendeserialisasi seluruh map.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sistem deteksi penipuan menyimpan `ValueState<Long>` jumlah transaksi 1 jam terakhir per `user_id` dan `BroadcastState<RuleId, Rule>` berisi aturan batas nominal aktif yang dikirim ke seluruh TaskManager. Latihan: Mengapa memakai `MapState` lebih efisien daripada `ValueState<HashMap>` pada RocksDB? Jawaban: Karena `MapState` hanya membaca/menulis 1 sub-key yang berubah, bukan menserialisasi ulang seluruh `HashMap`.</p>
<h4>Batas Cakupan</h4>
<p>Pengaturan kadaluwarsa state (TTL) dibahas terpisah di Bab 10E.</p>
<h4>Keterkaitan</h4>
<p>Langsung digunakan dalam pola Broadcast State deteksi penipuan Bab 17C.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan `static HashMap` biasa di JVM yang tidak pernah ikut checkpoint dan tidak terdistribusi antar TaskManager.</p>
<p><strong>Sumber:</strong> Ververica (Stefan Richter, Dawid Wysakowicz, Markos Sfikas), <em>Flink Checkpoints vs Savepoints: 3 Differences</em> (<a href="https://www.ververica.com/developers/flink-checkpoints-vs-savepoints">ververica.com</a>)</p>
</details>
<details>
<summary><h3>B. HashMapStateBackend vs EmbeddedRocksDBStateBackend</h3></summary>
<p><strong>Catatan:</strong> Membandingkan state backend berbasis RAM JVM terhadap basis data LSM-tree off-heap di disk lokal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memilih state backend yang sesuai ukuran total state, target latensi, dan kebutuhan incremental checkpoint.</p>
<h4>Poin bahasan</h4>
<ul>
<li>HashMapStateBackend: sangat cepat (objek Java di heap), tanpa serialisasi per baca/tulis, terbatas RAM</li>
<li>EmbeddedRocksDBStateBackend: kapasitas hingga terabyte di SSD lokal, biaya serialisasi per akses</li>
<li>Pemilihan NVMe/SSD lokal cepat untuk direktori data RocksDB</li>
<li>Trade-off ukuran state vs latensi p99 per event</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>State backend menentukan bagaimana state disimpan di memori/disk saat runtime dan bagaimana state tersebut diunggah ke penyimpanan persisten (S3/GCS/HDFS) saat checkpoint.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika state total 120 GB tersebar di 8 TaskManager (15 GB/TM) dan tiap TM hanya punya RAM 16 GB, `HashMapStateBackend` akan mengalami OOM; `EmbeddedRocksDBStateBackend` menampungnya dengan aman di disk lokal plus block cache RAM.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pipeline agregasi 10.000 kunci aktif dengan ukuran state total 250 MB berjalan 3&times; lebih cepat memakai `HashMapStateBackend` dibanding RocksDB karena tanpa biaya serialisasi protobuf/kryo. Sebaliknya, join stream-stream 48 jam berkapasitas 300 GB wajib memakai RocksDB. Latihan: Apa syarat wajib agar **incremental checkpoint** dapat diaktifkan di Flink? Jawaban: Menggunakan `EmbeddedRocksDBStateBackend` (HashMapStateBackend hanya mendukung full snapshot).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas tuning internal C++ RocksDB tingkat lanjut seperti compaction threads.</p>
<h4>Keterkaitan</h4>
<p>Menentukan efektivitas strategi checkpoint di Bab 9D.</p>
<h4>Kesalahan umum</h4>
<p>Menempatkan direktori kerja RocksDB di disk jaringan lambat (NFS/EFS) sehingga operasi baca/tulis state menjadi bottleneck berat.</p>
<p><strong>Sumber:</strong> Ververica (Stefan Richter, Dawid Wysakowicz, Markos Sfikas), <em>Flink Checkpoints vs Savepoints: 3 Differences</em> (<a href="https://www.ververica.com/developers/flink-checkpoints-vs-savepoints">ververica.com</a>)</p>
</details>
<details>
<summary><h3>C. Algoritma Chandy-Lamport dan Checkpoint Barrier Alignment</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan cara Flink mengambil snapshot konsisten terdistribusi tanpa menghentikan aliran data.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan perbedaan barrier alignment (`EXACTLY_ONCE`) terhadap tanpa alignment (`AT_LEAST_ONCE`).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penyuntikan checkpoint barrier secara periodik oleh JobManager ke seluruh Source</li>
<li>Barrier alignment: menahan channel cepat hingga barrier dari semua channel tiba</li>
<li>Konsekuensi latensi &amp; tekanan memori saat backpressure menghambat barrier</li>
<li>Pengiriman metadata lokasi snapshot S3/HDFS ke JobManager setelah sink selesai</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Checkpoint barrier membagi aliran menjadi rekaman sebelum snapshot (pra-barrier) dan sesudah snapshot (pasca-barrier), sehingga seluruh operator merekam state yang konsisten terhadap posisi offset sumber yang sama.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Waktu alignment T_align kira-kira sama dengan selisih waktu tiba barrier paling cepat dan paling lambat di sebuah operator: T_align = max(t_barrier_i) - min(t_barrier_i).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Operator `keyBy` menerima data dari 4 channel paralel; barrier #10 tiba di channel 1–3 pada t=0,1 s, tetapi channel 4 mengalami antrean sehingga barrier #10 baru tiba pada t=8,5 s. Dalam mode alignment, T_align = 8,4 detik di mana pesan pasca-barrier dari channel 1–3 dibuffer di memori. Latihan: Mengapa mode `AT_LEAST_ONCE` meniadakan buffering selama alignment? Jawaban: Karena operator langsung memproses pesan dari channel cepat tanpa menunggu barrier lambat, sehingga rekaman pasca-barrier bisa ikut terproses dua kali saat recovery.</p>
<h4>Batas Cakupan</h4>
<p>Solusi alignment lambat pada kondisi backpressure berat dibahas di Bab 9D.</p>
<h4>Keterkaitan</h4>
<p>Menjamin konsistensi Exactly-Once bersama KafkaSink Bab 6E.</p>
<h4>Kesalahan umum</h4>
<p>Menyetel timeout checkpoint terlalu pendek (10 detik) padahal ukuran snapshot awal dan alignment membutuhkan 45 detik sehingga checkpoint gagal terus.</p>
<p><strong>Sumber:</strong> Ververica (Stefan Richter, Dawid Wysakowicz, Markos Sfikas), <em>Flink Checkpoints vs Savepoints: 3 Differences</em> (<a href="https://www.ververica.com/developers/flink-checkpoints-vs-savepoints">ververica.com</a>)</p>
</details>
<details>
<summary><h3>D. Unaligned Checkpoints, Incremental Checkpoints, dan Penalaan Interval</h3></summary>
<p><strong>Catatan:</strong> Mengoptimalkan keandalan checkpoint pada state besar dan kondisi backpressure tinggi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menekan durasi checkpoint agar pemulihan dari crash tetap memenuhi target RTO.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Unaligned checkpoints: menyertakan in-flight buffers ke dalam state snapshot untuk melewati antrean</li>
<li>Incremental checkpoints RocksDB: hanya mengunggah file SST baru yang berubah sejak checkpoint terakhir</li>
<li>Penalaan checkpointing.interval, min.pause.between.checkpoints, dan timeout</li>
<li>Risiko pemangkasan throughput jika interval checkpoint terlalu sering</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Incremental checkpoint mengunggah hanya file SSTable RocksDB yang baru terbentuk (delta) ke object storage, sedangkan unaligned checkpoint memotong antrean in-flight buffer agar barrier tidak tertahan oleh backpressure.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika state total 100 GB tetapi laju perubahan data baru antar checkpoint hanya 800 MB, incremental checkpoint memangkas volume unggah S3 sebesar 1 - (0,8 / 100) = 99,2% dibanding full checkpoint.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada job 50 GB dengan bandwidth unggah S3 100 MB/s, full checkpoint memakan 50.000 / 100 = 500 detik (&gt; 8 menit). Dengan RocksDB incremental checkpoint (delta 500 MB), durasi unggah turun menjadi 500 / 100 = 5 detik! Latihan: Apa konsekuensi negatif mengaktifkan unaligned checkpoint secara permanen saat tidak ada backpressure? Jawaban: Ukuran file checkpoint membengkak karena menyalin buffer jaringan in-flight yang tidak perlu.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada checkpoint otomatis; manajemen savepoint manual dibahas di Bab 9E.</p>
<h4>Keterkaitan</h4>
<p>Menjadi rujukan langsung saat menginvestigasi lonjakan Checkpoint Duration di Bab 14B.</p>
<h4>Kesalahan umum</h4>
<p>Menyetel `min.pause.between.checkpoints = 0` sehingga job sibuk melakukan checkpoint nonstop tanpa sempat memproses data.</p>
<p><strong>Sumber:</strong> Ververica (Stefan Richter, Dawid Wysakowicz, Markos Sfikas), <em>Flink Checkpoints vs Savepoints: 3 Differences</em> (<a href="https://www.ververica.com/developers/flink-checkpoints-vs-savepoints">ververica.com</a>)</p>
</details>
<details>
<summary><h3>E. Perbedaan Savepoint vs Checkpoint untuk Upgrade dan Rescaling Job</h3></summary>
<p><strong>Catatan:</strong> Membandingkan snapshot pemulihan otomatis (checkpoint) dengan backup portabel yang dikelola pengguna (savepoint).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjalankan prosedur upgrade kode dan perubahan paralelisme job tanpa kehilangan state.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tujuan: Checkpoint untuk recovery crash otomatis; Savepoint untuk maintenance/upgrade terencana</li>
<li>Format: Checkpoint dapat memakai format internal backend (incremental); Savepoint bersifat kanonis &amp; portabel</li>
<li>Lifecycle: Checkpoint dikelola/dihapus otomatis oleh Flink; Savepoint dikelola manual pengguna</li>
<li>Kewajiban menetapkan explicit operator `.uid("nama")` untuk pemetaan state saat upgrade</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Savepoint adalah snapshot state kanonis dan independen-backend yang dipicu secara manual oleh pengguna untuk menjeda, menaikkan versi Flink/kode, atau mengubah paralelisme (rescaling) job secara aman.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Aturan pemetaan ulang: jika sebuah operator di-rescale dari paralelisme P_1 = 8 ke P_2 = 16, Flink membagi ulang key-group dari `maxParallelism` (default mis. 128) sehingga setiap subtask baru menerima 128 / 16 = 8 key-group (turun dari 16).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Tim ingin menaikkan paralelisme job dari 8 ke 16 sekaligus memperbaiki bug logika notifikasi. Langkah aman: (1) trigger `flink stop --savepointPath s3://.../sp-v1`, (2) pastikan semua operator memiliki `.uid(...)` stabil, (3) jalankan job baru `flink run -s s3://.../sp-v1 -p 16`. Latihan: Apa yang terjadi saat upgrade jika developer lupa memasang `.uid()` pada operator stateful? Jawaban: Flink menghasilkan UUID otomatis baru dari hash graf sehingga gagal memetakan state lama dari savepoint.</p>
<h4>Batas Cakupan</h4>
<p>Integrasi savepoint dalam pipeline CI/CD Blue-Green dibahas di Bab 15C.</p>
<h4>Keterkaitan</h4>
<p>Menutup rangkaian inti fault tolerance sebelum masuk ke Join dan CEP di Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Menjadikan checkpoint eksternal sementara sebagai satu-satunya sandaran migrasi lintas versi mayor Flink.</p>
<p><strong>Sumber:</strong> Ververica (Stefan Richter, Dawid Wysakowicz, Markos Sfikas), <em>Flink Checkpoints vs Savepoints: 3 Differences</em> (<a href="https://www.ververica.com/developers/flink-checkpoints-vs-savepoints">ververica.com</a>)</p>
</details>
</details>

<details>
<summary><h2>Bab 10: Join Aliran Data dan Complex Event Processing (CEP)</h2></summary>
<p><strong>Catatan:</strong> Membahas teknik penggabungan dua stream secara real-time, enrichment terhadap tabel dimensi berversi, lookup asinkron ke basis data eksternal, pencocokan pola sekuensial CEP, serta pengelolaan State TTL.</p>
<details>
<summary><h3>A. Window Join dan Interval Join antar Dua Stream di Flink</h3></summary>
<p><strong>Catatan:</strong> Membandingkan penggabungan berdasarkan irisan jendela waktu tetap dengan rentang selisih timestamp relatif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memilih Interval Join dibanding Window Join untuk mencegah kegagalan pencocokan di batas jendela.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Window Join: menggabungkan record dari Stream A dan B yang jatuh di window identik</li>
<li>Masalah boundary effect pada Window Join (A di 10:00:59, B di 10:01:01 gagal cocok)</li>
<li>Interval Join: cocok bila B.ts berada di [A.ts + lowerBound, A.ts + upperBound]</li>
<li>Penggunaan inner join vs kebutuhan left outer join pada ProcessFunction</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Interval Join menggabungkan setiap elemen kunci K dari aliran A dengan elemen kunci K dari aliran B yang timestamp kejadiannya memenuhi `A.ts + lower &le; B.ts &le; A.ts + upper`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Estimasi ukuran state buffer pada Interval Join: S_buf = (R_A &times; |upper| + R_B &times; |lower|) &times; ukuran_record. Jika A dan B masing-masing 1.000 msg/s @ 1 KB dengan rentang [0, +60s], buffer menampung ~60 MB.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Event `Pesanan` (A) dan `Pembayaran` (B) sering berselisih hingga 5 menit. Dengan tumbling window 5 menit, pesanan 09:59:50 dan bayar 10:00:10 gagal bertemu. Dengan `IntervalJoin.between(0, +5 menit)`, 10:00:10 - 09:59:50 = 20 detik (&le; 300 detik) sehingga cocok dengan sempurna. Latihan: Apa dampak memperpanjang `upperBound` dari 5 menit menjadi 24 jam? Jawaban: Ukuran state buffer Flink membengkak 288 kali lipat.</p>
<h4>Batas Cakupan</h4>
<p>Untuk enrichment terhadap tabel referensi lambat berubah, gunakan Temporal Table Join di Bab 10B.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi dasar window di Bab 8 dan pengendalian memori state di Bab 10E.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan Window Join pada dua event kausal yang waktunya sering melintasi batas jam/menit.</p>
<p><strong>Sumber:</strong> Martin Kleppmann, <em>Designing Data-Intensive Applications</em>, Bab 11: Stream Processing (O'Reilly) (<a href="https://www.oreilly.com/library/view/designing-data-intensive-applications/9781491903063/ch11.html">oreilly.com</a>)</p>
</details>
<details>
<summary><h3>B. Temporal Table Join dan Enrichment Dimensi Berbasis Versi</h3></summary>
<p><strong>Catatan:</strong> Menghubungkan fakta stream dengan versi historis tabel dimensi pada waktu kejadian (as-of/point-in-time join).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memodelkan Temporal Table Join di Flink SQL untuk menjaga akurasi nilai tukar atau harga historis.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Konsep Versioned Table berbasis primary key dan event-time attribute</li>
<li>Sintaks FOR SYSTEM_TIME AS OF orders.order_time di Flink SQL</li>
<li>Pencegahan distorsi nilai historis ketika harga atau kurs berubah</li>
<li>Penggunaan compacted Kafka topic (CDC) sebagai sumber tabel versi</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Temporal Table Join menggabungkan aliran transaksi dengan status tabel dimensi tepat pada timestamp kejadian transaksi tersebut, bukan status dimensi saat ini.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk transaksi dengan event time `t_order`, sistem memilih versi dimensi `d` dengan `t_valid_from &le; t_order &lt; t_valid_to` yang terhubung oleh primary key yang sama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Kurs USD/IDR bernilai Rp15.500 sejak 08:00 dan berubah menjadi Rp16.000 pukul 12:00. Transaksi $100 pukul 11:30 yang tiba terlambat pukul 12:05 dicocokkan terhadap kurs 11:30 sehingga bernilai 100 &times; 15.500 = Rp1.550.000 (bukan Rp1.600.000). Latihan: Mengapa join reguler (tanpa `FOR SYSTEM_TIME AS OF`) berisiko mengubah angka historis? Jawaban: Karena setiap perubahan dimensi akan memicu update/retraction ulang pada seluruh transaksi lama yang tersimpan di state.</p>
<h4>Batas Cakupan</h4>
<p>Detail join dimensi dalam SQL batch/warehouse dibahas di Buku 13.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan dualitas stream-table dari Bab 1E dan semantik event-time Bab 7A.</p>
<h4>Kesalahan umum</h4>
<p>Lupa membatasi ukuran riwayat versi dimensi pada topik CDC sehingga state Flink membengkak seiring berjalannya tahun.</p>
<p><strong>Sumber:</strong> Martin Kleppmann, <em>Designing Data-Intensive Applications</em>, Bab 11: Stream Processing (O'Reilly) (<a href="https://www.oreilly.com/library/view/designing-data-intensive-applications/9781491903063/ch11.html">oreilly.com</a>)</p>
</details>
<details>
<summary><h3>C. Lookup Join ke Basis Data Eksternal dengan Caching dan Async I/O</h3></summary>
<p><strong>Catatan:</strong> Menarik atribut eksternal (Redis/PostgreSQL/HTTP API) tanpa memblokir thread pemrosesan aliran.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengonfigurasi Async I/O dan LRU cache untuk menjaga throughput saat memanggil sistem eksternal.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Bahaya panggilan HTTP/SQL sinkron yang memblokir worker Flink</li>
<li>Mekanisme AsyncDataStream.orderedWait vs unorderedWait</li>
<li>Penurunan beban DB eksternal melalui TTL/LRU cache lokal</li>
<li>Pengaturan capacity (max in-flight requests) dan timeout fallback</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Async I/O memungkinkan satu operator paralel Flink mengirimkan banyak permintaan ke layanan eksternal secara bersamaan tanpa menunggu balasan satu per satu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Menurut Hukum Little, jumlah permintaan concurrent yang dibutuhkan adalah L_req = &lambda; &times; W. Untuk laju 2.000 msg/s (&lambda;) dan latensi Redis/API 10 ms (W = 0,01 s), dibutuhkan kapasitas async minimal 2.000 &times; 0,01 = 20 permintaan in-flight per operator.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dengan panggilan sinkron latensi 20 ms, 1 thread hanya mampu mengolah 1.000 / 20 = 50 msg/s. Dengan `AsyncDataStream.unorderedWait` berkapasitas 100 in-flight requests, throughput satu thread melonjak mendekati 5.000 msg/s. Latihan: Dengan hit rate LRU cache 85% pada laju 10.000 msg/s, berapa QPS yang benar-benar mengenai basis data eksternal? Jawaban: 10.000 &times; (1 - 0,85) = 1.500 QPS.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas arsitektur replikasi basis data eksternal Redis/PostgreSQL (lihat Buku 05–06).</p>
<h4>Keterkaitan</h4>
<p>Mendukung inferensi skor risiko real-time pada studi kasus Bab 17D.</p>
<h4>Kesalahan umum</h4>
<p>Memanggil basis data produksi eksternal tanpa circuit breaker maupun cache sehingga lonjakan trafik aliran ikut melumpuhkan basis data OLTP.</p>
<p><strong>Sumber:</strong> Martin Kleppmann, <em>Designing Data-Intensive Applications</em>, Bab 11: Stream Processing (O'Reilly) (<a href="https://www.oreilly.com/library/view/designing-data-intensive-applications/9781491903063/ch11.html">oreilly.com</a>)</p>
</details>
<details>
<summary><h3>D. Pemrosesan Pola Sekuensial dengan Flink CEP untuk Urutan Peristiwa</h3></summary>
<p><strong>Catatan:</strong> Mendeteksi pola kompleks seperti rangkaian kegagalan login diikuti perubahan kata sandi dalam jendela waktu tertentu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mendefinisikan pattern NFA (`begin`, `next`, `followedBy`, `within`) untuk mendeteksi anomali.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Model Non-deterministic Finite Automaton (NFA) internal Flink CEP</li>
<li>Strict contiguity (next) vs relaxed contiguity (followedBy)</li>
<li>Pembatasan masa berlaku pola wajib menggunakan .within(Time)</li>
<li>Strategi skip-to-next / after-match untuk mencegah duplikasi peringatan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Complex Event Processing (CEP) mengevaluasi urutan peristiwa terpartisi terhadap mesin state pola (NFA) dan memancarkan peringatan ketika seluruh kondisi dan batas waktu `.within()` terpenuhi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika pola mendefinisikan 3 tahap A &rarr; B &rarr; C dengan `.within(10 menit)`, Flink secara otomatis membuang kandidat parsial yang berusia &gt; 10 menit dalam event time agar state NFA tetap terbatas.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Aturan keamanan: 3 kali `login_gagal` berturut-turut diikuti `login_sukses` dari IP berbeda dalam 5 menit memicu peringatan akun diretas. Penggunaan `followedBy` menangkap rangkaian meskipun terselip event `buka_halaman` di antaranya. Latihan: Apa bahaya jika developer menghilangkan klausa `.within(...)` pada pola CEP di produksi? Jawaban: Kandidat parsial yang tidak pernah selesai akan menumpuk selamanya di memori hingga memicu OOM.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada pola sekuensial; deteksi berbasis skor/ML dibahas di Bab 17D.</p>
<h4>Keterkaitan</h4>
<p>Menjadi komponen lanjutan pada deteksi penipuan Bab 17 dan anomali sensor Bab 18C.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan `next()` (ketat) saat peristiwa pengganggu lain dapat masuk di tengah aliran sehingga pola gagal terdeteksi.</p>
<p><strong>Sumber:</strong> Conduktor, <em>Event Time and Watermarks in Flink</em> (<a href="https://www.conduktor.io/glossary/event-time-and-watermarks-in-flink">conduktor.io</a>)</p>
</details>
<details>
<summary><h3>E. Pembersihan State TTL untuk Mencegah Pembengkakan Memori Jangka Panjang</h3></summary>
<p><strong>Catatan:</strong> Mengatur masa hidup (Time-to-Live) otomatis pada entri Keyed State yang tidak lagi aktif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengonfigurasi `StateTtlConfig` untuk menjaga ukuran checkpoint dan disk RocksDB tetap stabil.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbedaan update type: OnCreateAndWrite vs OnReadAndWrite</li>
<li>Opsi visibilitas NeverReturnExpired vs ReturnExpiredIfNotCleanedUp</li>
<li>Strategi pembersihan latar belakang (RocksDB compaction filter)</li>
<li>Perhitungan kapasitas state jangka panjang berdasarkan retensi TTL</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>State TTL secara otomatis menandai dan menghapus entri state yang tidak diperbarui atau dibaca melampaui durasi kedaluwarsa T_ttl (berbasis processing time di Flink).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukuran state mapan (steady-state) adalah S_max &approx; laju_kunci_baru &times; T_ttl &times; ukuran_per_kunci. Jika 500 user baru aktif/detik selama TTL 7 hari (604.800 detik) @ 200 byte, state stabil di ~60,5 GB.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika 50 juta pengguna pernah aktif selama 2 tahun namun hanya 2 juta pengguna aktif dalam 30 hari terakhir, memasang TTL 30 hari pada profil sesi memangkas ukuran state checkpoint hingga (1 - 2/50) = 96%. Latihan: Apa perbedaan antara `cleanupFullSnapshot()` dan `cleanupInRocksdbCompactFilter()`? Jawaban: Cleanup saat compaction menghapus entri kedaluwarsa langsung di disk secara inkremental, sedangkan full snapshot hanya membersihkannya saat snapshot penuh.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada pembersihan Keyed State; penghapusan data hukum (GDPR right to be forgotten) dibahas di Bab 13D.</p>
<h4>Keterkaitan</h4>
<p>Menutup aspek keandalan state sebelum beralih ke Apache Spark Structured Streaming di Bab 11.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan state tanpa TTL pada domain dengan kardinalitas kunci tak terbatas (seperti `session_id` atau `order_id`).</p>
<p><strong>Sumber:</strong> Ververica (Stefan Richter, Dawid Wysakowicz, Markos Sfikas), <em>Flink Checkpoints vs Savepoints: 3 Differences</em> (<a href="https://www.ververica.com/developers/flink-checkpoints-vs-savepoints">ververica.com</a>)</p>
</details>
</details>

<details>
<summary><h2>Bab 11: Apache Spark Structured Streaming</h2></summary>
<p><strong>Catatan:</strong> Membahas model eksekusi tabel tak terbatas Spark Structured Streaming, mode output, watermarking dan deduplikasi, join aliran, serta konfigurasi trigger, checkpoint, dan RocksDB state store.</p>
<details>
<summary><h3>A. Model Tabel Tak Terbatas dan Eksekusi Micro-Batch vs Continuous</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan filosofi Spark yang memperlakukan aliran sebagai tabel tak terbatas yang terus bertambah barisnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan karakteristik latensi micro-batch bawaan Spark dari mode Continuous Processing eksperimental.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Konsep Input Table (unbounded) dan Result Table yang diperbarui inkremental</li>
<li>Eksekusi Micro-Batch (default): latensi ~100 ms hingga beberapa detik dengan jaminan EOS</li>
<li>Continuous Processing: latensi ~1 ms tetapi terbatas pada operasi map-like stateless</li>
<li>Keuntungan integrasi API DataFrame/Dataset yang identik antara batch dan streaming</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Structured Streaming mengeksekusi query DataFrame secara inkremental; setiap trigger micro-batch memproses seluruh data baru yang tiba sejak trigger sebelumnya sebagai satu batch Spark kecil.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Latensi minimum micro-batch kira-kira L_batch &ge; T_trigger + T_schedule + T_exec. Jika jadwal overhead driver 80 ms dan eksekusi 120 ms, target latensi end-to-end realistis berada di kisaran &ge; 500 ms.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Tim data yang sudah menguasai PySpark batch memindahkan agregasi harian ke streaming hanya dengan mengganti `spark.read` menjadi `spark.readStream` dan `write` menjadi `writeStream`. Latihan: Mengapa Continuous Processing tidak dapat digunakan untuk agregasi windowed maupun join? Jawaban: Karena mode tersebut saat ini hanya mendukung operasi per-baris tanpa state (select, filter, map).</p>
<h4>Batas Cakupan</h4>
<p>Perbandingan langsung dengan Flink dan Kafka Streams dirangkum pada Bab 12.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar pemilihan mode output pada Bab 11B.</p>
<h4>Kesalahan umum</h4>
<p>Mengharapkan latensi konsisten &lt; 20 ms dari engine micro-batch Structured Streaming.</p>
<p><strong>Sumber:</strong> Apache Software Foundation, <em>Apache Spark 3.5.8 Structured Streaming Programming Guide</em> (<a href="https://spark.apache.org/docs/3.5.8/structured-streaming-programming-guide.html">spark.apache.org</a>)</p>
</details>
<details>
<summary><h3>B. Mode Output: Append, Update, dan Complete pada Query Streaming</h3></summary>
<p><strong>Catatan:</strong> Menentukan bagaimana baris berubah pada Result Table ditulis ke penyimpanan eksternal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memilih mode output yang sah dan kompatibel dengan tipe agregasi serta jenis sink.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Append Mode: hanya menulis baris baru yang tidak akan berubah lagi (wajib watermark untuk agregasi)</li>
<li>Update Mode: hanya menulis baris yang berubah sejak trigger terakhir</li>
<li>Complete Mode: menulis ulang seluruh Result Table di setiap trigger (hanya untuk agregasi kecil)</li>
<li>Matriks kompatibilitas sink (mis. Parquet/file hanya mendukung Append)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Output Mode mendefinisikan subset baris dari Result Table yang dikirim ke sink eksternal pada akhir setiap micro-batch trigger.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika tabel hasil agregasi memiliki 100.000 kunci dan hanya 1.200 kunci berubah dalam satu trigger, mode `Update` menulis 1.200 baris, sedangkan mode `Complete` menulis ulang 100.000 baris (83,3&times; lebih besar).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Query streaming menghitung total pesanan per toko tiap 5 menit dan menulis ke file Parquet; `Append` hanya bisa dijalankan bila `withWatermark()` dipasang agar Spark yakin jendela lama sudah final dan tidak akan diubah lagi. Latihan: Mengapa `Complete` mode dilarang pada query tanpa agregasi? Jawaban: Karena tanpa agregasi, seluruh baris mentah tak terbatas harus disimpan di memori selamanya.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas implementasi kustom `foreachBatch` untuk upsert database secara rinci.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan konsep watermark Spark Bab 11C dengan penulisan sink OLAP.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan `Complete` mode pada agregasi ber-kardinalitas jutaan kunci sehingga driver dan disk sink kewalahan di tiap trigger.</p>
<p><strong>Sumber:</strong> Apache Software Foundation, <em>Apache Spark 3.5.8 Structured Streaming Programming Guide</em> (<a href="https://spark.apache.org/docs/3.5.8/structured-streaming-programming-guide.html">spark.apache.org</a>)</p>
</details>
<details>
<summary><h3>C. Watermarking, Window Event-Time, dan Deduplikasi Aliran di Spark</h3></summary>
<p><strong>Catatan:</strong> Mengulas mekanisme `withWatermark`, pembersihan state jendela, dan `dropDuplicatesWithinWatermark`.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mencegah kebocoran state pada deduplikasi maupun agregasi jendela di Structured Streaming.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penentuan watermark per trigger: max(event_time) - delayThreshold</li>
<li>Perilaku late data dropping setelah watermark melampaui batas jendela</li>
<li>Deduplikasi tanpa batas (dropDuplicates) vs terbatas (dropDuplicatesWithinWatermark)</li>
<li>Dukungan tumbling, sliding, dan session window berbasis kolom event time</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada Structured Streaming, `withWatermark(col, threshold)` memberitahu engine berapa lama menahan state historis sebelum baris jendela yang selesai atau kunci duplikat boleh dibersihkan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Batas watermark batch k+1 ditentukan dari nilai maksimum `event_time` pada akhir batch k dikurangi `delayThreshold`. Untuk batch k dengan max_ts = 10:15:00 dan threshold = 10 menit, watermark baru adalah 10:05:00.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Aliran klik memiliki event duplikat akibat retry browser; `df.withWatermark("ts", "15 minutes").dropDuplicates(["event_id", "ts"])` hanya menyimpan ID unik selama 15 menit (bukan selamanya). Pada laju 5.000 event/s @ 64B, memori state stabil di 5.000 &times; 900 &times; 64 &approx; 288 MB. Latihan: Apa yang terjadi jika kolom `ts` lupa disertakan pada `dropDuplicates`? Jawaban: Spark tidak tahu kapan kunci boleh dibersihkan sehingga state tumbuh tanpa batas.</p>
<h4>Batas Cakupan</h4>
<p>Perbedaan penangananWatermark multi-input di Flink dibahas di Bab 7B.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi join streaming Spark di Bab 11D.</p>
<h4>Kesalahan umum</h4>
<p>Memakai `dropDuplicates(["id"])` tanpa watermark pada aliran produksi berjalan 24/7.</p>
<p><strong>Sumber:</strong> Apache Software Foundation, <em>Apache Spark 3.5.8 Structured Streaming Programming Guide</em> (<a href="https://spark.apache.org/docs/3.5.8/structured-streaming-programming-guide.html">spark.apache.org</a>)</p>
</details>
<details>
<summary><h3>D. Stream-Static Join dan Stream-Stream Join dengan Watermark</h3></summary>
<p><strong>Catatan:</strong> Memetakan penggabungan aliran Spark dengan tabel statis (Parquet/Delta) maupun aliran lain.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menetapkan syarat watermark dan kendala rentang waktu pada outer stream-stream join.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Stream-static join bersifat stateless di sisi aliran dan membaca snapshot dimensi terbaru</li>
<li>Stream-stream inner join (watermark opsional namun sangat disarankan untuk pruning)</li>
<li>Kewajiban watermark dan constraint waktu pada stream-stream outer/semi join</li>
<li>Kebijakan penanganan multiple watermarks (min vs max)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Stream-stream join mempertahankan state kedua aliran di State Store agar baris yang datang belakangan dari satu sisi tetap dapat dicocokkan dengan baris yang tiba lebih dulu dari sisi lainnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dengan constraint `B.ts BETWEEN A.ts AND A.ts + interval 1 hour`, Spark menghapus entri A yang `A.ts + 1 hour &lt; watermark`, menjaga state tetap terbatas.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Aliran `impressions` (10.000/s) di-join dengan `clicks` (500/s) memakai `LEFT OUTER JOIN` dalam selang `[impressions.ts, impressions.ts + 30 minutes]`. Setelah 30 menit berlalu dari watermark, baris impression tanpa klik dapat dikeluarkan dengan `click_id = null` lalu dibersihkan dari state. Latihan: Mengapa `LEFT OUTER JOIN` wajib menunggu watermark melewati batas +30 menit sebelum mengeluarkan baris tidak cocok? Jawaban: Karena sebelum itu masih mungkin ada event `click` sah yang datang terlambat.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas optimasi broadcast hint tabel statis tingkat lanjut.</p>
<h4>Keterkaitan</h4>
<p>Bandingkan dengan Interval Join Flink pada Bab 10A.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan stream-stream join tanpa predikat rentang waktu sehingga kedua State Store membengkak hingga kehabisan disk.</p>
<p><strong>Sumber:</strong> Apache Software Foundation, <em>Apache Spark 3.5.8 Structured Streaming Programming Guide</em> (<a href="https://spark.apache.org/docs/3.5.8/structured-streaming-programming-guide.html">spark.apache.org</a>)</p>
</details>
<details>
<summary><h3>E. Trigger, Checkpoint, RocksDB State Store, dan Integrasi Kafka</h3></summary>
<p><strong>Catatan:</strong> Mengonfigurasi jadwal trigger, lokasi checkpoint persisten, dan backend state RocksDB pada produksi Spark.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyetel `trigger`, `checkpointLocation`, dan `RocksDBStateStoreProvider` untuk operasi stabil.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tipe trigger: default (secepatnya), processingTime, availableNow (pengganti Trigger.Once), continuous</li>
<li>Isi checkpointLocation: offsets, commits, state, metadata</li>
<li>Mengganti HDFSStateStoreProvider bawaan dengan RocksDBStateStoreProvider untuk state besar</li>
<li>Opsi Kafka source: startingOffsets, maxOffsetsPerTrigger (pengendali lonjakan trafik)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>`maxOffsetsPerTrigger` membatasi jumlah rekaman maksimum yang ditarik dari Kafka per micro-batch untuk melindungi cluster dari lonjakan beban saat baru pulih dari downtime panjang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika lag Kafka 1.000.000 pesan dan `maxOffsetsPerTrigger = 100.000` dengan `processingTime = '10 seconds'`, backlog dibersihkan secara mulus dalam 10 batch (100 detik) tanpa memicu OOM.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Mengaktifkan `spark.sql.streaming.stateStore.providerClass = ...RocksDBStateStoreProvider` beserta changelog checkpointing memangkas jeda GC driver/executor saat menyimpan 8 juta kunci agregasi dibanding provider HDFS berbasis JVM heap. Latihan: Mengapa `Trigger.AvailableNow` lebih unggul daripada `Trigger.Once` untuk job batch inkremental terjadwal? Jawaban: Karena `AvailableNow` memecah backlog besar menjadi beberapa micro-batch terkelola dengan `maxOffsetsPerTrigger`, bukan memaksa semuanya dalam satu batch raksasa.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas konfigurasi spesifik cloud Databricks atau EMR.</p>
<h4>Keterkaitan</h4>
<p>Menjadi acuan langsung saat membandingkan tiga engine di Bab 12.</p>
<h4>Kesalahan umum</h4>
<p>Menghapus folder `checkpointLocation` saat deploy kode ringan sehingga seluruh state dan tracking offset Kafka hilang.</p>
<p><strong>Sumber:</strong> Apache Software Foundation, <em>Apache Spark 3.5.8 Structured Streaming Programming Guide</em> (<a href="https://spark.apache.org/docs/3.5.8/structured-streaming-programming-guide.html">spark.apache.org</a>)</p>
</details>
</details>

<details>
<summary><h2>Bab 12: Perbandingan Arsitektur Engine: Kafka Streams, Flink, dan Spark Streaming</h2></summary>
<p><strong>Catatan:</strong> Menyajikan kerangka keputusan objektif lintas tiga mesin pemrosesan aliran utama dari sisi latensi, model state/fault tolerance, kompleksitas deployment, serta pola migrasi.</p>
<details>
<summary><h3>A. Profil Latensi, Throughput, dan Granularitas State antar Engine</h3></summary>
<p><strong>Catatan:</strong> Membandingkan performa dasar Kafka Streams, Apache Flink, dan Spark Structured Streaming pada beban kerja sejenis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memetakan pilihan engine terhadap target SLA latensi (ms vs detik) dan skala throughput.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kafka Streams: pustaka embedded JVM, latensi 1–20 ms, tanpa hop ke cluster terpisah</li>
<li>Apache Flink: stream-native sejati, latensi 5–100 ms, throughput sangat tinggi dengan event-time matang</li>
<li>Spark Structured Streaming: micro-batch, latensi 0,5–10 detik, throughput batch/stream tinggi</li>
<li>Fleksibilitas timer, CEP, dan join kompleks tiap engine</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Latensi end-to-end dipengaruhi oleh model eksekusi: pemrosesan per-event (Flink, Kafka Streams) memancarkan hasil segera tanpa menunggu penutupan batas batch, sedangkan micro-batch (Spark) menunggu siklus trigger.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Perbandingan anggaran tipikal latensi p99: Kafka Streams (1–20 ms) &approx; Flink (10–100 ms) &ll; Spark Micro-Batch (500–5.000 ms). Pada laju &gt; 500.000 event/s dengan state puluhan GB, Flink dan Spark unggul dalam penskalaan elastis.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk microservice validasi pesanan yang hanya membaca/menulis topik Kafka (5.000 msg/s, SLA &lt; 30 ms), Kafka Streams cukup tanpa mengelola cluster eksternal. Untuk join 4 sumber lintas TB dengan CEP dan watermark rumit, Flink adalah kandidat utama. Latihan: Untuk tim data dengan SLA dashboard 5 menit dan basis kode PySpark eksisting, engine mana yang paling rendah risiko? Jawaban: Spark Structured Streaming dengan trigger 30–60 detik.</p>
<h4>Batas Cakupan</h4>
<p>Angka latensi bersifat referensi arsitektural umum; benchmark wajib diuji pada beban aktual.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Bab 5D–E, Bab 6–10, dan Bab 11 ke keputusan arsitektur Bab 12D.</p>
<h4>Kesalahan umum</h4>
<p>Memilih Spark untuk fraud detection 50 ms atau sebaliknya membangun cluster Flink terpisah untuk transformasi satu-topic sederhana.</p>
<p><strong>Sumber:</strong> Martin Kleppmann, <em>Designing Data-Intensive Applications</em>, Bab 11: Stream Processing (O'Reilly) (<a href="https://www.oreilly.com/library/view/designing-data-intensive-applications/9781491903063/ch11.html">oreilly.com</a>)</p>
</details>
<details>
<summary><h3>B. Perbandingan Model Fault Tolerance dan Pemulihan Bencana</h3></summary>
<p><strong>Catatan:</strong> Menganalisis bagaimana masing-masing engine menjaga konsistensi state saat node gagal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membandingkan kecepatan failover dan ketergantungan penyimpanan eksternal antar engine.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kafka Streams: replay compacted changelog topic + standby replicas lokal</li>
<li>Flink: Chandy-Lamport distributed snapshots (checkpoint &amp; savepoint) ke S3/GCS/HDFS</li>
<li>Spark Structured Streaming: write-ahead/offset log + state delta di object storage</li>
<li>Cakupan jaminan exactly-once end-to-end ke sink eksternal</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kecepatan pemulihan (RTO) ditentukan oleh ukuran state yang harus dimuat ulang serta apakah salinan hangat (standby) atau file snapshot inkremental tersedia.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika state 20 GB pulih tanpa standby melalui jaringan 100 MB/s, RTO dasar &ge; 200 detik. Flink incremental checkpoint dan Kafka Streams standby replica memangkas pemindahan data awal menjadi hitungan detik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada Kafka Streams, `num.standby.replicas=1` memulihkan task dalam ~3 detik setelah container mati. Pada Flink, kegagalan 1 TaskManager memicu pemulihan seluruh job ke checkpoint terakhir (mode regional failover bila tidak saling bergantung). Latihan: Engine mana yang paling tidak membutuhkan sistem penyimpanan eksternal tambahan seperti S3/HDFS untuk fault tolerance state? Jawaban: Kafka Streams, karena seluruh changelog disimpan langsung di cluster Kafka.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas prosedur multi-region DR aktif-aktif.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi pemahaman penyimpanan state di Bab 5E, Bab 9B–D, dan Bab 11E.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan retensi/aksesibilitas storage eksternal (S3/HDFS) saat merancang SLA RTO job Flink dan Spark.</p>
<p><strong>Sumber:</strong> Ververica (Stefan Richter, Dawid Wysakowicz, Markos Sfikas), <em>Flink Checkpoints vs Savepoints: 3 Differences</em> (<a href="https://www.ververica.com/developers/flink-checkpoints-vs-savepoints">ververica.com</a>)</p>
</details>
<details>
<summary><h3>C. Model Deployment, Orkestrasi Kubernetes, dan Kompleksitas Operasional</h3></summary>
<p><strong>Catatan:</strong> Menilai beban tim platform saat mengoperasikan library tertanam dibanding cluster terkelola.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memperkirakan kebutuhan operasional (SRE/DevOps) untuk masing-masing arsitektur.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kafka Streams: dikemas bersama aplikasi/microservice (Docker/K8s Deployment standar)</li>
<li>Apache Flink: Flink Kubernetes Operator, JobManager/TaskManager, HA storage</li>
<li>Spark Structured Streaming: Spark-on-K8s / EMR / Databricks, resource autoscaling</li>
<li>Kemudahan debugging lokal, CI/CD, dan isolasi versi dependensi</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Beban operasional berbanding lurus dengan jumlah komponen infrastruktur stateful yang wajib dikelola, ditingkatkan versinya, dan dipantau 24/7.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tim dengan 3 developer umumnya menanggung beban operasional ~20% waktu untuk microservice Kafka Streams, dibanding membangun dan memelihara cluster Flink/Spark mandiri dari nol tanpa layanan managed.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Perusahaan rintisan tanpa tim Data Platform khusus dapat men-deploy 4 microservice Kafka Streams di atas cluster Kubernetes eksisting dengan Helm chart yang sama seperti layanan REST lainnya. Saat skala tumbuh melampaui 100.000 msg/s dan muncul kebutuhan analitik SQL terpadu, mereka mulai mengadopsi Flink SQL. Latihan: Apa keuntungan utama memakai Flink Kubernetes Operator? Jawaban: Mengotomatiskan siklus savepoint, upgrade job, dan pemulihan deklaratif langsung melalui CRD Kubernetes.</p>
<h4>Batas Cakupan</h4>
<p>Prosedur CI/CD dan Blue-Green deployment dibahas di Bab 15C.</p>
<h4>Keterkaitan</h4>
<p>Menjadi pertimbangan langsung pada matriks keputusan Bab 12D.</p>
<h4>Kesalahan umum</h4>
<p>Mengadopsi cluster Flink self-hosted HA tanpa mengalokasikan waktu pemeliharaan rutin dan alerting.</p>
<p><strong>Sumber:</strong> Apache Software Foundation, <em>Apache Kafka 2.6 Documentation: Kafka Streams Architecture</em> (<a href="https://kafka.apache.org/26/streams/architecture/">kafka.apache.org</a>)</p>
</details>
<details>
<summary><h3>D. Pemilihan Teknologi Berdasarkan SLA, Ukuran Tim, dan Biaya Infrastruktur</h3></summary>
<p><strong>Catatan:</strong> Menyusun matriks pemilihan teknis yang dapat dipertanggungjawabkan ke manajemen engineering.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuat Architecture Decision Record (ADR) pemilihan engine streaming berbasis angka.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Dimensi keputusan: SLA latensi, kompleksitas state/CEP, sumber-sink non-Kafka, keahlian bahasa (Java/Scala/Python)</li>
<li>Peran Python/PySpark &amp; PyFlink vs dominasi performa JVM</li>
<li>TCO = biaya komputasi cloud + biaya penyimpanan state + jam rekayasa tim</li>
<li>Skenario di mana pendekatan hybrid (Kafka Streams + Flink/Spark) masuk akal</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pemilihan engine dihitung menggunakan Total Cost of Ownership (TCO) yang menggabungkan biaya infrastruktur cloud dengan biaya pemeliharaan dan kecepatan iterasi tim.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Skor tertimbang: S = &Sigma;(w_i &times; s_i) dengan &Sigma;w_i = 1. Jika bobot latensi w_L = 0,4, ekosistem tim w_T = 0,3, kompleksitas state w_S = 0,2, dan biaya w_C = 0,1, alternatif dengan skor tertinggi dipilih dan dicatat risikonya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Tim didominasi engineer Python dan butuh analitik jendela 1 menit dari Kafka ke Delta Lake: Spark mendapat skor tinggi karena ekosistem Python matang dan konektor Delta asli. Sebaliknya, tim Java yang butuh deteksi penipuan sub-50 ms memilih Flink. Latihan: Sebutkan 1 skenario di mana **keduanya** tidak diperlukan (cukup Kafka Connect + basis data). Jawaban: Saat kebutuhan hanya menyalin data mentah dari Kafka ke Elasticsearch/Snowflake tanpa agregasi maupun join.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mencakup evaluasi vendor SaaS berbayar spesifik.</p>
<h4>Keterkaitan</h4>
<p>Menjadi jembatan menuju tata kelola kualitas dan observabilitas di Bab 13–14.</p>
<h4>Kesalahan umum</h4>
<p>Memilih engine semata-mata karena tren industri tanpa mencocokkannya dengan kompetensi bahasa dan SLA aktual tim.</p>
<p><strong>Sumber:</strong> Apache Software Foundation, <em>Apache Kafka 3.3 Documentation: Kafka Streams Core Concepts</em> (<a href="https://kafka.apache.org/33/streams/core-concepts/">kafka.apache.org</a>)</p>
</details>
<details>
<summary><h3>E. Pola Koeksistensi dan Migrasi Bertahap antar Mesin Streaming</h3></summary>
<p><strong>Catatan:</strong> Merancang transisi aman (mis. dari Spark batch/micro-batch ke Flink) tanpa menghentikan layanan produksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menerapkan pola Strangler Fig dan shadow running untuk memverifikasi kesetaraan hasil.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemanfaatan Kafka sebagai pemutus ketergantungan (decoupling bus) antar engine</li>
<li>Pola shadow run: menjalankan engine baru secara paralel membaca consumer group terpisah</li>
<li>Perbandingan output rekaman-demi-rekaman (diffing) sebelum cutover</li>
<li>Rencana rollback instan dengan mengembalikan traffic ke output topic lama</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Migrasi aman dilakukan dengan menyalin input dari topik Kafka yang sama ke engine lama dan engine baru secara paralel (dual-run/shadow), lalu memvalidasi kesetaraan metrik sebelum memutus aliran lama.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ambang batas cutover: selisih nilai agregasi |y_baru - y_lama| / y_lama &le; &epsilon; (mis. 0,1%) selama minimal 7 hari berturut-turut mencakup jam sibuk dan akhir pekan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Tim bermigrasi dari Spark micro-batch (latensi 10 detik) ke Flink (latensi 200 ms) untuk dashboard penjual. Selama 14 hari kedua engine menulis ke topik terpisah (`sales-v1` dan `sales-v2`); skrip rekonsiliasi memverifikasi selisih GMV harian &lt; 0,01% sebelum UI dialihkan ke `sales-v2`. Latihan: Mengapa topik input Kafka harus memiliki retensi memadai selama migrasi? Jawaban: Agar engine baru dapat melakukan backfill dan replay bila ditemukan bug logika selama fase shadow run.</p>
<h4>Batas Cakupan</h4>
<p>Detail strategi rekonsiliasi end-to-end dibahas pada Bab 16E.</p>
<h4>Keterkaitan</h4>
<p>Menutup bagian fondasi dan engine sebelum masuk ke kualitas, keamanan, dan observabilitas.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan cutover big-bang tanpa periode shadow run sehingga bug watermark baru terdeteksi saat pengguna mengeluh.</p>
<p><strong>Sumber:</strong> Apache Software Foundation, <em>Apache Kafka 4.2 Documentation: Kafka Streams Introduction</em> (<a href="https://kafka.apache.org/42/streams/introduction/">kafka.apache.org</a>)</p>
</details>
</details>

<details>
<summary><h2>Bab 13: Rekayasa Kualitas, Keamanan, dan Tata Kelola Aliran</h2></summary>
<p><strong>Catatan:</strong> Membahas perlindungan pipeline streaming terhadap data cacat (DLQ), pemantauan drift skema dan kesegaran, pengamanan TLS/SASL/ACL di Kafka, perlindungan PII/GDPR, serta audit trail dan lineage peristiwa.</p>
<details>
<summary><h3>A. Validasi Skema, Filter Rekaman Cacat, dan Dead Letter Queue (DLQ)</h3></summary>
<p><strong>Catatan:</strong> Menangani pesan rusak (poison pill) tanpa menghentikan pemrosesan seluruh partisi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu merancang jalur karantina DLQ lengkap dengan metadata konteks kegagalan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Bahaya poison pill yang menghentikan consumer secara berulang pada offset yang sama</li>
<li>Validasi struktural dan aturan domain (mis. nilai negatif, timestamp masa depan)</li>
<li>Pengiriman payload cacat ke topik DLQ bersama header alasan error, topic asal, dan offset</li>
<li>Prosedur inspeksi, perbaikan, dan pemutaran ulang (replay) pesan dari DLQ</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dead Letter Queue (DLQ) adalah topik Kafka khusus yang menampung pesan yang gagal dideserialisasi atau melanggar validasi sehingga aliran utama tetap berjalan lancar tanpa terhenti.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rasio DLQ: r_dlq = (jumlah_pesan_dlq / total_pesan_masuk) &times; 100%. Ambang peringatan sehat umumnya r_dlq &lt; 0,01%; lonjakan &gt; 1% biasanya menandakan bug deployment producer baru.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dari 500.000 event pesanan dalam 10 menit, 250 pesan ditolak ke DLQ karena kolom `currency` kosong (`r_dlq = 250 / 500.000 = 0,05%`). Alert otomatis aktif di atas 0,01% dan tim menemukan kesalahan serialisasi pada versi aplikasi mobile v4.2. Latihan: Mengapa pesan asli dan stack trace error wajib disertakan di DLQ? Jawaban: Agar engineer dapat memperbaiki skema/kode lalu mereplay tepat pesan tersebut tanpa kehilangan data.</p>
<h4>Batas Cakupan</h4>
<p>Validasi kualitas data batch pada data warehouse dibahas di Buku 13.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi penanganan error producer Bab 3C dan evolusi skema Bab 5C.</p>
<h4>Kesalahan umum</h4>
<p>Menangkap exception deserialisasi lalu menelannya diam-diam (silent drop) tanpa mengirim ke DLQ maupun menaikkan metrik error.</p>
<p><strong>Sumber:</strong> Apache Software Foundation, <em>Apache Kafka 3.9 Documentation: Kafka Connect Connector Development Guide</em> (<a href="https://kafka.apache.org/39/kafka-connect/connector-development-guide/">kafka.apache.org</a>)</p>
</details>
<details>
<summary><h3>B. Deteksi Anomali Volume, Drift Skema, dan Kesegaran Data Aliran</h3></summary>
<p><strong>Catatan:</strong> Mendeteksi penurunan trafik mendadak, lonjakan null, atau keterlambatan sumber sebelum merusak dashboard.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mendefinisikan pemeriksaan kualitas streaming berbasis jendela pendek (1–5 menit).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemantauan laju event (throughput) dibanding baseline musiman per jam</li>
<li>Pengecekan null-rate kolom kritis dan pergeseran distribusi nilai</li>
<li>Pengukuran kesegaran data (data freshness) = now - max(event_timestamp)</li>
<li>Pencegahan silent failure saat upstream berhenti mengirim event</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kesegaran data (freshness) mengukur jeda antara waktu sistem saat ini dan timestamp peristiwa terbaru yang berhasil melewati pipeline menuju sink.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika `baseline` trafik pukul 14:00 adalah 10.000 msg/menit dan trafik saat ini 1.800 msg/menit, deviasi penurunan adalah (10.000 - 1.800) / 10.000 = 82%, yang langsung memicu peringatan potensi putusnya konektor sumber.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Kolom `payment_method` biasanya memiliki null-rate 0,2%. Setelah rilis layanan checkout, null-rate melonjak menjadi 18% dalam jendela 5 menit (naik 90&times; lipat), sehingga alert memicu rollback sebelum merusak laporan pendapatan real-time. Latihan: Mengapa pemeriksaan berbasis volume tetap penting meskipun tidak ada error exception di log aplikasi? Jawaban: Karena upstream bisa saja macet atau mengirim payload valid tetapi kosong (silent drop).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas algoritma ML deteksi anomali multivariat yang mendalam.</p>
<h4>Keterkaitan</h4>
<p>Menjadi input langsung pada aturan alerting SLO di Bab 14C.</p>
<h4>Kesalahan umum</h4>
<p>Hanya memantau status pod `RUNNING` tanpa mengukur volume maupun freshness aliran data aktual.</p>
<p><strong>Sumber:</strong> Martin Kleppmann, <em>Designing Data-Intensive Applications</em>, Bab 11: Stream Processing (O'Reilly) (<a href="https://www.oreilly.com/library/view/designing-data-intensive-applications/9781491903063/ch11.html">oreilly.com</a>)</p>
</details>
<details>
<summary><h3>C. Enkripsi TLS in-Transit, Autentikasi SASL, dan Otorisasi ACL Kafka</h3></summary>
<p><strong>Catatan:</strong> Mengamankan komunikasi jaringan, identitas klien, dan hak akses tingkat topic/group pada cluster Kafka.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menerapkan prinsip least-privilege ACL bagi microservice produsen dan konsumen.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Enkripsi mTLS / TLS untuk lalu lintas klien-broker maupun antar-broker</li>
<li>Mekanisme autentikasi SASL/SCRAM-SHA-512 atau OAuthBearer/OIDC</li>
<li>Konfigurasi Access Control Lists (ACL) per Principal, Topic, dan Consumer Group</li>
<li>Rotasi sertifikat TLS otomatis tanpa memutus koneksi produksi</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>ACL Kafka membatasi operasi (`READ`, `WRITE`, `CREATE`, `DESCRIBE`) yang boleh dijalankan oleh suatu identitas (Principal) pada sumber daya spesifik (Topic, Group, Cluster).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prinsip hak akses minimum (least privilege): layanan produsen `checkout-svc` hanya diberi `WRITE` dan `DESCRIBE` pada topik `orders`, tanpa izin `READ` topik lain maupun `DELETE`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sebuah microservice kompromi hanya memiliki ACL `WRITE` ke topik `telemetry-edge`. Upaya membaca topik `payments` atau mengubah konfigurasi cluster langsung ditolak oleh broker dengan `TopicAuthorizationException`. Latihan: Mengapa `allow.everyone.if.no.acl.found` wajib disetel `false` di produksi? Jawaban: Agar topik baru yang belum diberi ACL eksplisit tidak otomatis dapat dibaca dan ditulis oleh semua klien.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas manajemen KMS fisik atau hardening firewall VPC tingkat cloud.</p>
<h4>Keterkaitan</h4>
<p>Menjadi prasyarat kepatuhan keamanan pada transaksi pembayaran Bab 17A.</p>
<h4>Kesalahan umum</h4>
<p>Membagikan satu kredensial SASL admin bersama ke seluruh tim aplikasi sehingga audit akses mustahil dilakukan.</p>
<p><strong>Sumber:</strong> Apache Software Foundation, <em>Apache Kafka Documentation: Introduction</em> (<a href="https://kafka.apache.org/documentation/">kafka.apache.org</a>)</p>
</details>
<details>
<summary><h3>D. Perlindungan Data Pribadi (PII), Masking, dan Kepatuhan Retensi/GDPR</h3></summary>
<p><strong>Catatan:</strong> Menangani data sensitif di dalam log append-only yang bersifat tidak dapat diubah (immutable).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menerapkan strategi crypto-shredding atau pemisahan topik untuk memenuhi permintaan penghapusan data.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penghindaran penyimpanan PII mentah di topik analitik umum</li>
<li>Pseudonimisasi dan hashing ber-salt pada bidang sensitif</li>
<li>Pola crypto-shredding: enkripsi payload per user_id dan penghapusan kunci untuk hak dilupakan (RTBF)</li>
<li>Penerapan kebijakan retensi terbatas dan compacted tombstone</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Crypto-shredding memungkinkan pemenuhan hak penghapusan data (right to be forgotten) di log append-only dengan mengenkripsi data pribadi memakai kunci unik per pengguna, lalu menghapus kunci tersebut saat pengguna meminta data dihapus.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dengan retensi topik 30 hari, permintaan penghapusan pengguna yang masuk hari ke-10 tidak memerlukan penulisan ulang segmen log; penghancuran kunci enkripsi K_user langsung membuat seluruh salinan historis pengguna tidak terbaca.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Peristiwa registrasi dienkripsi dengan AES-256 memakai `K_u881` yang disimpan di brankas kunci eksternal. Saat pengguna `u881` meminta penghapusan akun sesuai UU PDP/GDPR, sistem menghapus `K_u881` dan memancarkan tombstone ke topik compacted `profil-pengguna`. Latihan: Apa kelemahan hashing SHA-256 tanpa salt untuk melindungi nomor telepon atau email di stream? Jawaban: Rentan diserang menggunakan tabel pelangi (rainbow table) atau brute-force karena ruang input terbatas.</p>
<h4>Batas Cakupan</h4>
<p>Penjelasan ini bersifat arsitektural teknis, bukan nasihat hukum/regulasi formal.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi penggunaan SMT masking di Bab 5B.</p>
<h4>Kesalahan umum</h4>
<p>Menyalin nomor kartu kredit atau kata sandi teks biasa ke topik log debug yang memiliki retensi panjang dan akses luas.</p>
<p><strong>Sumber:</strong> Martin Kleppmann, <em>Designing Data-Intensive Applications</em>, Bab 11: Stream Processing (O'Reilly) (<a href="https://www.oreilly.com/library/view/designing-data-intensive-applications/9781491903063/ch11.html">oreilly.com</a>)</p>
</details>
<details>
<summary><h3>E. Audit Trail, Lineage Peristiwa, dan Reproducibility Pemutaran Ulang</h3></summary>
<p><strong>Catatan:</strong> Menjamin setiap angka keluaran dapat ditelusuri kembali ke offset sumber, versi kode, dan skema yang menghasilkannya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyisipkan metadata provenance pada setiap peristiwa keluaran untuk mempermudah audit.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penyertaan correlation_id, source_topic, source_partition, dan source_offset di header</li>
<li>Pelacakan versi aplikasi/job dan versi skema (schema_id) pada keluaran</li>
<li>Reproducibility melalui penyimpanan log imutabel dan determinisme event-time</li>
<li>Integrasi metadata lineage dengan katalog data perusahaan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Event lineage mencatat rantai asal-usul setiap rekaman turunan (topik asal, rentang offset, transformasi, dan versi job) sehingga anomali bisnis dapat diinvestigasi sampai ke peristiwa sumber.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tambahan metadata header tipikal (`trace_id` 16B, `job_ver` 8B, `schema_id` 4B, `ingest_ts` 8B) = 36 byte/pesan, yang hanya menambah 3,6% ukuran pada payload 1 KB.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Laporan pendapatan real-time pukul 15:00 berbeda Rp2.500.000 dari sistem akuntansi. Berkat metadata `source_offset` dan `job_version`, tim langsung melacak bahwa perbedaan berasal dari job v2.3.0 sebelum patch pembulatan pajak diterapkan. Latihan: Mengapa `ingest_timestamp` dari broker berbeda dari `event_timestamp` payload dan keduanya layak disimpan? Jawaban: `event_timestamp` menentukan kebenaran analitik, sedangkan `ingest_timestamp` mengukur latensi jaringan/keterlambatan sumber.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas platform katalog data komersial tertentu.</p>
<h4>Keterkaitan</h4>
<p>Mendukung audit keputusan otomatis pada sistem deteksi penipuan Bab 17E.</p>
<h4>Kesalahan umum</h4>
<p>Menimpa pesan secara destruktif tanpa mempertahankan jejak sumber ketika terjadi koreksi manual.</p>
<p><strong>Sumber:</strong> Martin Kleppmann, <em>Designing Data-Intensive Applications</em>, Bab 11: Stream Processing (O'Reilly) (<a href="https://www.oreilly.com/library/view/designing-data-intensive-applications/9781491903063/ch11.html">oreilly.com</a>)</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Observabilitas, Monitoring, dan Troubleshooting Pipeline Streaming</h2></summary>
<p><strong>Catatan:</strong> Memetakan metrik vital Kafka dan Flink, perancangan dashboard dan alerting berbasis SLO, teknik diagnosis akar masalah (watermark macet, skew, rebalance storm), serta runbook insiden.</p>
<details>
<summary><h3>A. Metrik Kunci Kafka: Under-Replicated Partitions, Request Latency, dan Lag</h3></summary>
<p><strong>Catatan:</strong> Menentukan indikator kesehatan cluster broker dan koneksi klien Kafka yang paling menentukan ketersediaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan gejala beban broker dari bottleneck consumer berdasarkan metrik JMX.</p>
<h4>Poin bahasan</h4>
<ul>
<li>UnderReplicatedPartitions &gt; 0 dan OfflinePartitionsCount (kritis!)</li>
<li>RequestHandlerAvgIdlePercent untuk menilai saturasi CPU/I/O broker</li>
<li>Consumer Lag dan lag berbasis waktu (estimated time lag)</li>
<li>Pemanfaatan disk per broker dan laju bytes-in/bytes-out jaringan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>`UnderReplicatedPartitions` menghitung jumlah partisi yang replika pengikutnya (follower) gagal mengikuti replika pemimpin (leader) dan keluar dari himpunan ISR.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Nilai sehat: `OfflinePartitionsCount = 0` dan `UnderReplicatedPartitions = 0`. Jika `RequestHandlerAvgIdlePercent &lt; 20%` berkelanjutan, broker mulai jenuh melayani permintaan klien.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Saat 1 dari 6 broker mengalami kerusakan SSD, `UnderReplicatedPartitions` melompat dari 0 ke 480 dan `RequestLatency p99` naik dari 4 ms menjadi 180 ms. Tim segera mengganti broker bermasalah sebelum broker ke-2 ikut terganggu. Latihan: Mengapa `OfflinePartitionsCount &gt; 0` lebih genting daripada `UnderReplicatedPartitions &gt; 0`? Jawaban: Karena `OfflinePartitionsCount &gt; 0` berarti partisi sama sekali tidak memiliki leader sehingga baca dan tulis gagal total.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas konfigurasi spesifik agen Prometheus/Grafana YAML.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi pengelolaan replikasi ISR Bab 2F dan kapasitas Bab 15D.</p>
<h4>Kesalahan umum</h4>
<p>Hanya memantau penggunaan CPU server Linux tanpa memantau metrik internal JMX Kafka seperti `UnderReplicatedPartitions`.</p>
<p><strong>Sumber:</strong> Apache Software Foundation, <em>Apache Kafka 4.1 Documentation: Basic Kafka Operations</em> (<a href="https://kafka.apache.org/41/operations/basic-kafka-operations/">kafka.apache.org</a>)</p>
</details>
<details>
<summary><h3>B. Metrik Kunci Flink: Checkpoint Duration, Backpressure, dan Watermark Lag</h3></summary>
<p><strong>Catatan:</strong> Membaca tanda-tanda kesehatan runtime Flink dari Web UI, REST API, dan reporter metrik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mendeteksi degradasi throughput dan kebocoran state lebih dini sebelum job crash.</p>
<h4>Poin bahasan</h4>
<ul>
<li>lastCheckpointDuration, lastCheckpointSize, dan numberOfFailedCheckpoints</li>
<li>Rasio idleTimeMsPerSecond, busyTimeMsPerSecond, dan backPressuredTimeMsPerSecond</li>
<li>Selisih currentInputWatermark terhadap wall-clock time (watermark lag)</li>
<li>Pemantauan numRecordsInPerSecond dan numLateRecordsDropped</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada Flink, `backPressuredTimeMsPerSecond` mengukur waktu operator tertahan karena buffer jaringan hilir penuh, sedangkan `busyTimeMsPerSecond` mengukur waktu aktual CPU memproses data.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Identifikasi akar masalah: operator bottleneck sejati memiliki `busyTimeMsPerSecond &approx; 1000 ms` (100% sibuk) dan `backPressuredTimeMsPerSecond &approx; 0 ms`; seluruh operator di hulunya akan menunjukkan `backPressuredTimeMsPerSecond` tinggi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Job Flink melaporkan `lastCheckpointDuration` merangkak naik dari 4 detik menjadi 55 detik (mendekati timeout 60 detik) dan `lastCheckpointSize` tumbuh dari 10 GB menjadi 90 GB dalam 3 hari. Pemeriksaan menemukan lupa memasang State TTL pada `MapState` join. Latihan: Jika sebuah job mengalami `backPressured` 95% di operator Source dan `busy` 99% di operator Sink, di mana perbaikan harus difokuskan? Jawaban: Di sisi Sink (optimasi batching/koneksi DB hilir atau menaikkan paralelisme Sink).</p>
<h4>Batas Cakupan</h4>
<p>Konsep backpressure kredit Flink dibahas di Bab 6C.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar diagnosis praktis watermark macet di Bab 14D.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan tren kenaikan `numLateRecordsDropped` hingga pelanggan mengeluhkan angka dashboard yang berkurang.</p>
<p><strong>Sumber:</strong> Factor House, <em>How to Fix Flink Windows That Never Fire or Drop Late Events</em> (<a href="https://factorhouse.io/resources/flink/troubleshooting/flink-watermarks-late-data/">factorhouse.io</a>)</p>
</details>
<details>
<summary><h3>C. Pemantauan Lag Terdistribusi, Alerting SLO, dan Error Budget Aliran</h3></summary>
<p><strong>Catatan:</strong> Merancang peringatan yang dapat ditindaklanjuti (actionable alerts) berdasarkan kesepakatan tingkat layanan bisnis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menerjemahkan SLO kesegaran dan ketersediaan menjadi ambang burn-rate alert tanpa alert fatigue.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Definisi SLI streaming: end-to-end latency p99, completeness, dan freshness</li>
<li>Pengukuran time-based lag dibanding sekadar jumlah pesan mentah</li>
<li>Strategi multi-window burn rate untuk mengurangi false alarm</li>
<li>Pemisahan notifikasi page (kritis) vs tiket (peringatan dini)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Time-based lag mengukur berapa detik data tertinggal dari waktu nyata, sehingga jauh lebih akurat sebagai indikator SLO dibanding jumlah pesan mentah yang berubah drastis antar jam sibuk dan sepi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dengan target ketersediaan SLO 99,9% dalam 30 hari (43.200 menit), error budget total adalah 0,001 &times; 43.200 = 43,2 menit downtime/degradasi per bulan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Lag 50.000 pesan pada pukul 13:00 (laju 25.000 msg/s) hanya berarti lag 2 detik (aman), tetapi 50.000 pesan pada pukul 03:00 (laju 100 msg/s) berarti lag 500 detik (&gt; 8 menit, melanggar SLO!). Karena itu alert wajib memakai lag waktu atau rasio terhadap throughput. Latihan: Berapa sisa error budget jika terjadi 1 insiden degradasi 18 menit di bulan yang sama? Jawaban: 43,2 - 18 = 25,2 menit (58,3% tersisa).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas struktur organisasi tim SRE.</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan metrik freshness dari Bab 13B dan lag dari Bab 4E.</p>
<h4>Kesalahan umum</h4>
<p>Memasang alert statis `lag &gt; 10.000` sehingga tim on-call terbangun berulang kali setiap terjadi lonjakan trafik promosi normal.</p>
<p><strong>Sumber:</strong> Apache Software Foundation, <em>Apache Kafka 4.1 Documentation: Basic Kafka Operations</em> (<a href="https://kafka.apache.org/41/operations/basic-kafka-operations/">kafka.apache.org</a>)</p>
</details>
<details>
<summary><h3>D. Diagnosis Watermark Macet, Data Skew, dan Rebalance Storm</h3></summary>
<p><strong>Catatan:</strong> Menyediakan pohon keputusan cepat untuk tiga gangguan paling umum pada pipeline streaming produksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengisolasi penyebab jendela tak pernah tertutup, subtask timpang, atau loop rebalance consumer.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Diagnosis watermark macet via endpoint /jobs/:id/vertices/:vid/watermarks</li>
<li>Deteksi data skew melalui sebaran numRecordsIn per subtask</li>
<li>Diagnosis rebalance storm akibat GC pause panjang atau max.poll.interval terlampaui</li>
<li>Tindakan korektif cepat tanpa kehilangan state berjalan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Watermark macet terjadi ketika satu subtask sumber memiliki nilai `currentOutputWatermark` jauh tertinggal (atau `Long.MIN_VALUE`) sehingga menahan perhitungan `min()` di operator window hilir.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rasio skew subtask dihitung: skew = max(numRecordsIn_i) / avg(numRecordsIn). Nilai skew &gt; 3,0 menandakan satu atau segelintir key dominan membebani satu TaskManager.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada 8 subtask window Flink, 7 subtask menerima ~1.000 msg/s sementara subtask #3 menerima 14.000 msg/s (`avg = 2.625`, `skew = 5,33`). Solusi: lakukan *two-phase aggregation* (pre-aggregate lokal dengan salt acak 0..9, lalu combine final per key). Latihan: Jika consumer group mengalami rebalance setiap 320 detik secara periodik (default `max.poll.interval.ms = 300s`), apa dugaan penyebab utamanya? Jawaban: Satu siklus `poll()` membutuhkan waktu lebih dari 300 detik untuk selesai memproses batch pesan.</p>
<h4>Batas Cakupan</h4>
<p>Mekanisme `withIdleness` dan `CooperativeSticky` dijelaskan di Bab 7D dan Bab 4C.</p>
<h4>Keterkaitan</h4>
<p>Menjadi panduan tindakan langsung dalam runbook insiden Bab 14E.</p>
<h4>Kesalahan umum</h4>
<p>Menaikkan CPU/RAM secara membabi buta pada seluruh cluster saat masalah sebenarnya adalah 1 hot key atau 1 partisi idle.</p>
<p><strong>Sumber:</strong> Factor House, <em>How to Fix Flink Windows That Never Fire or Drop Late Events</em> (<a href="https://factorhouse.io/resources/flink/troubleshooting/flink-watermarks-late-data/">factorhouse.io</a>)</p>
</details>
<details>
<summary><h3>E. Runbook Penanganan Insiden, Replay Selektif, dan Pemulihan State</h3></summary>
<p><strong>Catatan:</strong> Menyusun prosedur terstandar agar tim on-call dapat memulihkan layanan dengan risiko kesalahan manusia minimal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu merencanakan langkah replay selektif berdasarkan timestamp maupun offset pasca-perbaikan bug.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Struktur runbook: deteksi, mitigasi segera (stop bleeding), pemulihan, verifikasi</li>
<li>Prosedur replay selektif dengan `kafka-consumer-groups.sh --to-datetime`</li>
<li>Pemulihan job Flink dari savepoint sehat sebelum bug terjadi</li>
<li>Kewajiban sink idempoten (upsert) agar replay tidak menduplikasi metrik bisnis</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Replay selektif memutar ulang aliran peristiwa mulai dari timestamp atau offset tepat sebelum insiden terjadi menggunakan kode yang telah diperbaiki untuk mengisi kembali data yang hilang atau salah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dengan lag pasca-reset 3.600.000 pesan dan kapasitas catch-up bersih (R_c - R_p) = 15.000 msg/s, durasi pemulihan penuh adalah 3.600.000 / 15.000 = 240 detik (4 menit).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Bug parsing mata uang berjalan pukul 10:00–10:30. Langkah runbook: (1) hentikan job bermasalah, (2) deploy versi perbaikan, (3) reset offset/start timestamp ke `2026-12-17T09:59:00Z` ke sink upsert, (4) pantau lag turun ke 0 dan verifikasi total nominal terhadap sistem pembayaran. Latihan: Mengapa replay **wajib** memakai start time sedikit lebih awal (mis. -1 menit)? Jawaban: Untuk menjamin state jendela dan event yang sempat melintasi batas jam sudah terisi lengkap.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mencakup template manajemen post-mortem organisasi.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan seluruh operasi keamanan dan observabilitas sebelum bab pengujian dan kapasitas Bab 15.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan replay langsung ke topik produksi tanpa menguji kode perbaikan di lingkungan staging atau tanpa mematikan sink non-idempoten.</p>
<p><strong>Sumber:</strong> Apache Software Foundation, <em>Apache Kafka 4.1 Documentation: Basic Kafka Operations</em> (<a href="https://kafka.apache.org/41/operations/basic-kafka-operations/">kafka.apache.org</a>)</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Pengujian, CI/CD, dan Manajemen Kapasitas Sistem Streaming</h2></summary>
<p><strong>Catatan:</strong> Membahas pengujian otomatis logika aliran, simulasi beban dan chaos testing, pola deployment tanpa downtime, rumus kapasitas cluster, serta efisiensi biaya cloud (FinOps).</p>
<details>
<summary><h3>A. Pengujian Unit dan Integrasi Topologi dengan Test Harness Lokal</h3></summary>
<p><strong>Catatan:</strong> Memvalidasi logika window, watermark, dan penanganan late data secara deterministik sebelum masuk staging.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menulis tes otomatis deterministik menggunakan mock waktu dan container Kafka sementara.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pengujian unit operator stateful dan watermark via Flink TestHarness / Kafka Streams TopologyTestDriver</li>
<li>Pengujian kontrak skema (compatibility check) otomatis di pipeline CI</li>
<li>Pengujian integrasi end-to-end dengan ephemeral broker (Testcontainers)</li>
<li>Validasi kasus tepi: data duplikat, out-of-order ekstrem, dan null field</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Test harness memungkinkan penyuntikan peristiwa beserta timestamp dan watermark sintetis secara deterministik sehingga pengujian jendela 1 jam selesai dalam hitungan milidetik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Cakupan uji wajib minimal mencakup 4 skenario: jalur normal (happy path), peristiwa keluar urutan dalam batas B, peristiwa terlambat melewati allowed lateness, dan rekaman duplikat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di `TopologyTestDriver`, pengujian memajukan watermark melampaui 10:01:00 lalu menyuntikkan event 10:00:50 untuk memverifikasi tepat 1 output update keluar dan 0 exception. Eksekusi 40 skenario uji unit selesai dalam &lt; 5 detik di CI. Latihan: Mengapa pengujian `Thread.sleep()` tidak layak dipakai untuk menguji jendela waktu streaming? Jawaban: Membuat tes lambat, tidak deterministik (flaky), dan bergantung pada kecepatan CPU runner CI.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas sintaks framework uji bahasa tertentu secara terperinci.</p>
<h4>Keterkaitan</h4>
<p>Menjadi gerbang kualitas sebelum load testing pada Bab 15B.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan kode streaming baru langsung ke cluster produksi karena menganggap unit test sulit dibuat untuk data tak terbatas.</p>
<p><strong>Sumber:</strong> Conduktor, <em>Event Time and Watermarks in Flink</em> (<a href="https://www.conduktor.io/glossary/event-time-and-watermarks-in-flink">conduktor.io</a>)</p>
</details>
<details>
<summary><h3>B. Load Testing, Chaos Engineering, dan Simulasi Lonjakan Trafik</h3></summary>
<p><strong>Catatan:</strong> Menguji ketahanan cluster terhadap lonjakan trafik ekstrem (mis. 5&times; peak) dan kegagalan broker/TaskManager.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjalankan pengujian ketahanan terukur untuk memverifikasi target latensi dan RTO.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pembuatan generator beban realistis yang meniru distribusi key (Zipfian skew)</li>
<li>Pengujian soak test berdurasi panjang (24 jam) untuk menangkap kebocoran memori</li>
<li>Skenario chaos: mematikan 1 broker leader, menunda jaringan, dan menghentikan 1 TaskManager</li>
<li>Verifikasi pemulihan otomatis dan nol kehilangan data pada mode EOS</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Load test streaming mengukur throughput puncak berkelanjutan (max sustainable throughput) tanpa peningkatan consumer lag atau pertumbuhan durasi checkpoint yang tak terkendali.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika target trafik puncak bisnis adalah 20.000 msg/s, sistem diuji pada 30.000 msg/s (headroom 1,5&times;) selama 2 jam sambil memastikan `lag &approx; 0` dan penggunaan heap JVM stabil pasca-GC.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Selama chaos test, 1 TaskManager dimatikan secara paksa pada beban 25.000 msg/s. Job Flink otomatis pulih dari checkpoint dalam 22 detik dan membersihkan backlog dalam 45 detik tanpa kehilangan satu pun ID transaksi unik. Latihan: Mengapa distribusi key acak seragam (uniform) tidak cukup untuk load testing? Jawaban: Karena di dunia nyata trafik selalu skewed (hukum Zipf); tes uniform gagal mengungkap hot partition.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas skrip alat generator beban pihak ketiga secara mendalam.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi perhitungan kapasitas teoretis di Bab 15D.</p>
<h4>Kesalahan umum</h4>
<p>Hanya melakukan pengujian 5 menit sehingga kebocoran memori lambat RocksDB baru muncul di produksi dua hari kemudian.</p>
<p><strong>Sumber:</strong> Apache Software Foundation, <em>Apache Kafka 4.1 Documentation: Design</em> (<a href="https://kafka.apache.org/41/design/design/">kafka.apache.org</a>)</p>
</details>
<details>
<summary><h3>C. Deployment Blue-Green, Canary, dan Migrasi Savepoint Tanpa Downtime</h3></summary>
<p><strong>Catatan:</strong> Menerapkan rilis kode baru dengan aman sambil menjaga keberlanjutan state produksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memilih strategi pembaruan job (in-place savepoint upgrade vs Blue-Green paralel).</p>
<h4>Poin bahasan</h4>
<ul>
<li>In-place upgrade Flink dengan `stop --savepoint` dan pemetaan ulang `.uid()`</li>
<li>Blue-Green streaming: menjalankan versi baru paralel membaca ke topik baru</li>
<li>Canary rollout berbasis subset trafik atau wilayah geografis</li>
<li>Validasi kompatibilitas skema output dan rencana rollback instan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Upgrade berbasis savepoint menghentikan sementara versi lama sambil menyimpan state kanonis untuk dimuat versi baru, sedangkan Blue-Green menjalankan dua versi paralel sehingga downtime mendekati nol.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Estimasi downtime in-place savepoint: T_down = T_savepoint + T_deploy + T_restore. Jika masing-masing 15 s, 25 s, dan 20 s, maka total jeda adalah 60 detik; untuk layanan yang menolak jeda &gt; 5 detik, gunakan Blue-Green.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada rilis perubahan besar algoritma skor penipuan, tim menjalankan job Green di samping Blue selama 48 jam (dual-write ke topik bayangan). Setelah false-positive rate terbukti turun 12%, traffic keputusan dialihkan ke Green. Latihan: Kapan upgrade savepoint tidak dapat dilakukan tanpa transformasi manual? Jawaban: Saat tipe data state internal berubah tidak kompatibel tanpa migrator State Processor API.</p>
<h4>Batas Cakupan</h4>
<p>Perbedaan teknis Savepoint vs Checkpoint dijelaskan di Bab 9E.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan pola koeksistensi dari Bab 12E pada siklus CI/CD rutin.</p>
<h4>Kesalahan umum</h4>
<p>Mengubah nama/menghapus `.uid()` operator stateful di tengah rilis sehingga state historis puluhan GB hilang saat restart.</p>
<p><strong>Sumber:</strong> Ververica (Stefan Richter, Dawid Wysakowicz, Markos Sfikas), <em>Flink Checkpoints vs Savepoints: 3 Differences</em> (<a href="https://www.ververica.com/developers/flink-checkpoints-vs-savepoints">ververica.com</a>)</p>
</details>
<details>
<summary><h3>D. Kalkulasi Kapasitas Broker, Ukuran Partisi, dan Bandwidth Jaringan</h3></summary>
<p><strong>Catatan:</strong> Menghitung kebutuhan disk, jaringan, RAM, dan jumlah node secara kuantitatif sebelum provisioning cluster.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyusun tabel estimasi kapasitas cluster Kafka berdasarkan laju masuk, RF, dan retensi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Rumus kapasitas penyimpanan disk total dengan Replication Factor dan rasio kompresi</li>
<li>Rumus kebutuhan bandwidth jaringan masuk (produsen) dan keluar (replikasi + consumer)</li>
<li>Penentuan jumlah broker minimum untuk headroom kegagalan 1–2 node</li>
<li>Batas aman jumlah partisi per broker (umumnya 2.000–4.000 partisi/broker)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kapasitas disk cluster Kafka dipengaruhi oleh laju data terkompresi R_comp, faktor replikasi RF, lama retensi T, serta margin ruang bebas disk (disk overhead) minimal 25–30% untuk kompaksi dan lonjakan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Disk_total = (R_raw / rasio_kompresi) &times; 86.400 &times; T_hari &times; RF &times; 1,35. Bandwidth_keluar = R_in &times; ((RF - 1) + N_consumer_groups).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Trafik mentah R_raw = 50 MB/s, rasio kompresi lz4 = 2,0 (R_comp = 25 MB/s), retensi T = 7 hari, RF = 3, headroom 35%. Disk_total = 25 &times; 86.400 &times; 7 &times; 3 &times; 1,35 = 61,2 TB. Dengan 4 consumer group, bandwidth keluar = 25 &times; ((3-1) + 4) = 150 MB/s. Latihan: Jika tiap broker berkapasitas 12 TB, berapa minimum broker agar saat 1 broker mati utilisasi tetap aman? Jawaban: ceil(61,2 / 12) + 1 = 6 + 1 = 7 broker (lebih baik genapkan atau sesuaikan 3 AZ menjadi 9 broker).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas perbandingan harga instansi antar penyedia cloud spesifik.</p>
<h4>Keterkaitan</h4>
<p>Menjadi input langsung pada strategi FinOps di Bab 15E.</p>
<h4>Kesalahan umum</h4>
<p>Lupa memasukkan trafik replikasi antar-broker `(RF - 1) &times; R_in` dalam estimasi bandwidth jaringan sehingga NIC jenuh saat lonjakan.</p>
<p><strong>Sumber:</strong> Apache Software Foundation, <em>Apache Kafka 4.1 Documentation: Design</em> (<a href="https://kafka.apache.org/41/design/design/">kafka.apache.org</a>)</p>
</details>
<details>
<summary><h3>E. Optimasi Biaya Cloud (FinOps) untuk Cluster Streaming Skala Besar</h3></summary>
<p><strong>Catatan:</strong> Menekan pemborosan biaya jaringan lintas AZ, penyimpanan berlebih, dan node over-provisioned.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menerapkan teknik penghematan biaya nyata tanpa menurunkan keandalan SLA.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Aktivasi rack-aware follower fetching untuk memangkas biaya transfer lintas-AZ</li>
<li>Kompresi batch producer (zstd/lz4) untuk mengurangi biaya egress &amp; disk</li>
<li>Right-sizing TaskManager dan autoscaling elastis berdasarkan jam puncak vs sepi</li>
<li>Pemindahan retensi dingin ke object storage murah (tiered storage / S3)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada infrastruktur cloud publik, biaya jaringan lintas Availability Zone (cross-AZ) sering kali melampaui biaya CPU/RAM pada pipeline streaming berkecepatan tinggi jika consumer selalu membaca dari leader di AZ berbeda.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dengan rack-aware fetching (`client.rack`), bila trafik baca consumer 100 MB/s (&approx; 259 TB/bulan) dan tarif lintas-AZ $0,01/GB, pengalihan 90% pembacaan ke follower lokal menghemat 259.000 &times; 0,9 &times; $0,01 &approx; $2.331/bulan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Cluster Flink siang hari memerlukan 12 TaskManager (48 vCPU), namun malam hari trafik turun 70%. Menerapkan autoscaling terjadwal/reaktif menjadi 4 TaskManager selama 10 jam/hari memangkas konsumsi jam-vCPU sebesar (10 &times; (48-16)) / (24 &times; 48) = 27,8%. Latihan: Selain cross-AZ dan autoscaling, perubahan tunggal apa di sisi producer yang serentak memangkas biaya disk dan jaringan? Jawaban: Mengaktifkan kompresi batch seperti `lz4` atau `zstd`.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada aspek teknis arsitektural FinOps, bukan negosiasi kontrak cloud.</p>
<h4>Keterkaitan</h4>
<p>Menutup bagian rekayasa operasional sebelum masuk ke tiga studi kasus industri di Bab 16–18.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan retensi data 90 hari penuh di SSD NVMe broker Kafka yang mahal padahal hanya 2 hari terakhir yang aktif dibaca waktu nyata.</p>
<p><strong>Sumber:</strong> Apache Software Foundation, <em>Apache Kafka 4.1 Documentation: Basic Kafka Operations</em> (<a href="https://kafka.apache.org/41/operations/basic-kafka-operations/">kafka.apache.org</a>)</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Studi Kasus: Real-Time Analytics dan Dashboard Operasional</h2></summary>
<p><strong>Catatan:</strong> Merancang arsitektur lengkap analitik clickstream dan dashboard metrik operasional waktu nyata mulai dari ingesti edge hingga sink OLAP dan rekonsiliasi batch.</p>
<details>
<summary><h3>A. Arsitektur Ingesti Clickstream dan Agregasi Metrik Sub-Detik</h3></summary>
<p><strong>Catatan:</strong> Menyusun alur peristiwa klik pengguna menuju ringkasan metrik langsung per halaman, produk, dan kampanye.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memetakan kapasitas partisi, watermark, dan jendela agregasi untuk trafik e-commerce tinggi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Topologi edge collector &rarr; Kafka (raw-clicks) &rarr; Flink SQL &rarr; OLAP sink</li>
<li>Skema ringkas Avro untuk klik (event_id, user_id, product_id, ts, device)</li>
<li>Pra-agregasi jendela tumbling 10 detik dan 1 menit memakai AggregateFunction</li>
<li>Pemisahan jalur metrik panas (real-time) dari arsip mentah</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pipeline analitik clickstream menerima laju event sangat tinggi dan mereduksinya menjadi baris metrik teragregasi per dimensi sebelum disajikan ke dashboard operasional.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Reduksi volume tulis ke sink: dari 50.000 klik/detik (500.000 klik per 10 detik), jika terdapat 5.000 produk aktif, jendela tumbling 10 detik menghasilkan hanya 5.000 baris ringkasan (rasio reduksi 100:1).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: E-commerce nasional mencatat 50.000 klik/detik saat jam makan siang; memakai 24 partisi Kafka (`key = product_id` dengan salt bila produk flash sale dominan) dan Flink parallelism 24, setiap subtask hanya menangani ~2.083 klik/detik dengan latensi dashboard p99 &lt; 2 detik. Latihan: Apa keuntungan menempatkan `event_id` untuk deduplikasi di jalur klik? Jawaban: Mencegah hitung ganda akibat mekanisme retry otomatis SDK aplikasi mobile pada jaringan tidak stabil.</p>
<h4>Batas Cakupan</h4>
<p>Pipeline ETL harian untuk laporan finansial final tetap dijalankan terpisah (lihat Buku 13).</p>
<h4>Keterkaitan</h4>
<p>Mengintegrasikan konsep Bab 2E, Bab 7C, dan Bab 8E ke domain e-commerce.</p>
<h4>Kesalahan umum</h4>
<p>Menulis langsung 50.000 klik mentah per detik ke basis data OLTP transaksional untuk query dashboard `COUNT(*)`.</p>
<p><strong>Sumber:</strong> Martin Kleppmann, <em>Designing Data-Intensive Applications</em>, Bab 11: Stream Processing (O'Reilly) (<a href="https://www.oreilly.com/library/view/designing-data-intensive-applications/9781491903063/ch11.html">oreilly.com</a>)</p>
</details>
<details>
<summary><h3>B. Pemodelan Funnel Konversi dan Sessionization Waktu Nyata</h3></summary>
<p><strong>Catatan:</strong> Melacak perjalanan pengguna (`view &rarr; add_to_cart &rarr; checkout &rarr; paid`) secara langsung.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memodelkan konversi antar tahap dalam session window maupun pola CEP.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pengelompokan klik per pengguna dengan Session Window gap 30 menit</li>
<li>Pelacakan tahap funnel unik menggunakan bitmap/state bitmask per sesi</li>
<li>Perhitungan rasio konversi bergeser per kampanye iklan</li>
<li>Penanganan pengguna anonim yang kemudian login (identity stitching)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Funnel konversi mengukur persentase sesi unik yang berhasil mencapai tahap berurutan dari tampilan produk hingga pembayaran selesai dalam satu sesi aktivitas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rasio konversi tahap i ke i+1: CR_i = (Sesi_tahap_{i+1} / Sesi_tahap_i) &times; 100%. Dengan bitmask 4-bit per sesi (view=1, cart=2, checkout=4, paid=8), state tiap sesi hanya membutuhkan 1 byte status.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dalam jendela 15 menit tercatat 20.000 sesi `view`, 4.000 `add_to_cart`, 1.200 `checkout`, dan 900 `paid`. Konversi view-to-cart = 20%, cart-to-checkout = 30%, checkout-to-paid = 75%, konversi total = 900 / 20.000 = 4,5%. Latihan: Jika tiba-tiba rasio `checkout-to-paid` anjlok dari 75% menjadi 22% dalam 5 menit, apa indikasi operasional utamanya? Jawaban: Gangguan pada payment gateway atau layanan OTP yang perlu segera dieskalasi.</p>
<h4>Batas Cakupan</h4>
<p>Analisis retensi kohor multi-bulan di luar cakupan sesi streaming ini.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan Session Window Bab 8B dan pola CEP Bab 10D.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung konversi memakai total klik mentah alih-alih sesi unik sehingga 1 pengguna yang me-refresh halaman 20 kali mendistorsi metrik.</p>
<p><strong>Sumber:</strong> Conduktor, <em>Event Time and Watermarks in Flink</em> (<a href="https://www.conduktor.io/glossary/event-time-and-watermarks-in-flink">conduktor.io</a>)</p>
</details>
<details>
<summary><h3>C. Penulisan Hasil Agregasi ke Sink OLAP (ClickHouse/Druid/Pinot)</h3></summary>
<p><strong>Catatan:</strong> Memilih pola penulisan micro-batch efisien dari Flink/Spark ke mesin analitik kolumnar real-time.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengoptimalkan ukuran batch insert dan menangani pembaruan idempoten (upsert/replacing merge).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Bahaya insert per-baris ke mesin OLAP kolumnar (overhead part file kecil)</li>
<li>Buffering sink: flush setiap 1.000–10.000 baris atau setiap 1–2 detik</li>
<li>Dukungan pembaruan late data memakai ReplacingMergeTree / upsert key</li>
<li>Pemantauan latensi tulis sink agar tidak memicu backpressure ke Flink</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Mesin OLAP waktu nyata dirancang untuk menerima penyisipan berkelompok (bulk micro-batch) agar dapat menyusun indeks kolumnar secara efisien dan melayani query dashboard sub-detik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Frekuensi flush: dengan 5.000 baris agregasi per 10 detik, pengiriman batch 2.500 baris hanya menghasilkan 2 operasi insert per 10 detik (turun 99,96% dibanding 5.000 insert tunggal).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sink Flink menulis ke tabel ClickHouse `ReplacingMergeTree` ber-ORDER BY `(window_start, product_id)` dengan kolom versi `updated_at`. Saat data terlambat memicu ulang jendela, baris baru menggantikan nilai lama saat merge sehingga replay tetap idempoten. Latihan: Apa dampak jika buffer flush sink disetel terlalu besar (misalnya 60 detik) pada dashboard real-time? Jawaban: Menambah latensi tampil visualisasi minimal 60 detik sehingga melanggar SLA sub-detik.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas administrasi cluster internal ClickHouse/Druid/Pinot secara spesifik.</p>
<h4>Keterkaitan</h4>
<p>Menjaga sink tetap sehat agar tidak memicu backpressure Bab 6C.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan commit per baris tunggal dari Flink ke OLAP sehingga memicu ledakan partisi kecil dan kegagalan compaction.</p>
<p><strong>Sumber:</strong> Martin Kleppmann, <em>Designing Data-Intensive Applications</em>, Bab 11: Stream Processing (O'Reilly) (<a href="https://www.oreilly.com/library/view/designing-data-intensive-applications/9781491903063/ch11.html">oreilly.com</a>)</p>
</details>
<details>
<summary><h3>D. Pengelolaan Lonjakan Trafik Flash Sale dan Degradasi Anggun</h3></summary>
<p><strong>Catatan:</strong> Menjaga pipeline analitik tetap bertahan saat trafik melonjak 10&times; dalam hitungan detik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menerapkan pembatasan laju, isolasi topik, dan penurunan akurasi terkendali (sampling).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemisahan cluster/topic analitik dari jalur transaksi inti (blast radius isolation)</li>
<li>Sampling probabilistik terkendali untuk event non-kritis (hover/impression)</li>
<li>Penggunaan struktur aproksimasi HyperLogLog untuk hitung pengguna unik</li>
<li>Penggunaan autoscaling reaktif dan pre-warming broker sebelum jadwal flash sale</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Degradasi anggun (graceful degradation) mengorbankan fitur sekunder (seperti detail klik non-kritis) agar pemrosesan metrik pendapatan dan pembayaran tetap berjalan tanpa kegagalan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Penghematan memori unique count: himpunan tepat (exact HashSet) untuk 10 juta `user_id` 16B membutuhkan ~160 MB/jendela; struktur HyperLogLog (galat standar ~0,81%) hanya membutuhkan ~12 KB (hemat &gt; 13.000&times;).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Saat flash sale pukul 12:00, laju `impression` melonjak dari 30.000 menjadi 300.000 msg/s. Kebijakan otomatis mengaktifkan sampling 10% pada `impression` (dengan bobot &times;10) sambil tetap memproses 100% event `checkout` dan `paid`. Latihan: Mengapa event `paid` tidak boleh di-sampling selama flash sale? Jawaban: Karena akurasi nominal pendapatan dan stok wajib 100% tepat.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada ketahanan jalur streaming; load balancer web berada di luar cakupan buku.</p>
<h4>Keterkaitan</h4>
<p>Terhubung dengan manajemen kapasitas Bab 15D dan alert SLO Bab 14C.</p>
<h4>Kesalahan umum</h4>
<p>Menaruh event `impression` dan `paid` pada satu topik dan consumer group yang sama sehingga banjir impression menahan pemrosesan metrik pembayaran.</p>
<p><strong>Sumber:</strong> Apache Software Foundation, <em>Apache Spark 3.5.8 Structured Streaming Programming Guide</em> (<a href="https://spark.apache.org/docs/3.5.8/structured-streaming-programming-guide.html">spark.apache.org</a>)</p>
</details>
<details>
<summary><h3>E. Evaluasi Akurasi End-to-End dan Rekonsiliasi terhadap Sistem Batch</h3></summary>
<p><strong>Catatan:</strong> Membandingkan angka real-time dengan laporan batch harian untuk mendeteksi selisih tersembunyi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membangun pemeriksaan rekonsiliasi otomatis dan mengklasifikasikan akar perbedaan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penyebab wajar selisih: batas zona waktu, cutoff late data ekstrem, pembatalan transaksi</li>
<li>Target toleransi selisih (mis. &le; 0,5% untuk klik, 0,0% untuk nilai bayar final)</li>
<li>Laporan selisih otomatis harian (streaming vs batch warehouse)</li>
<li>Umpan balik ke penalaan out-of-orderness watermark</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Rekonsiliasi membandingkan total metrik yang dihasilkan jalur streaming (per hari) terhadap total dari jalur batch sumber kebenaran (source of truth) untuk mengukur kelengkapan aliran.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Selisih relatif: &Delta;_rel = |M_stream - M_batch| / M_batch &times; 100%. Jika M_batch = 1.000.000 dan M_stream = 996.000, maka &Delta;_rel = 0,40% (kekurangan 4.000 event).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Rekonsiliasi menemukan &Delta;_rel = 0,40% pada jumlah klik dan ternyata 3.800 dari 4.000 klik yang hilang jatuh pada Side Output karena keterlambatan jaringan &gt; 2 menit. Tim menaikkan `allowedLateness` dari 30 detik menjadi 3 menit dan selisih turun ke 0,02%. Latihan: Apa tanda bahwa selisih disebabkan oleh bug duplikasi bukan kehilangan data? Jawaban: Nilai `M_stream` konsisten lebih besar daripada `M_batch`.</p>
<h4>Batas Cakupan</h4>
<p>Pembangunan tabel rekonsiliasi di data warehouse dibahas di Buku 13.</p>
<h4>Keterkaitan</h4>
<p>Menutup studi kasus analitik sebelum beralih ke deteksi penipuan Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap hasil streaming sebagai angka akuntansi final tanpa rekonsiliasi periodik terhadap ledger transaksi.</p>
<p><strong>Sumber:</strong> Factor House, <em>How to Fix Flink Windows That Never Fire or Drop Late Events</em> (<a href="https://factorhouse.io/resources/flink/troubleshooting/flink-watermarks-late-data/">factorhouse.io</a>)</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Studi Kasus: Deteksi Penipuan (Fraud Detection) Waktu Nyata</h2></summary>
<p><strong>Catatan:</strong> Membangun sistem penilaian risiko transaksi pembayaran sub-detik dengan fitur velocity, aturan dinamis berbasis Broadcast State, inferensi skor risiko, dan audit keputusan otomatis.</p>
<details>
<summary><h3>A. Arsitektur Pipa Transaksi Pembayaran Berlatensi Rendah</h3></summary>
<p><strong>Catatan:</strong> Merancang alur keputusan transaksi dari payment gateway menuju mesin skor risiko dengan SLA ketat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyusun anggaran latensi per komponen untuk mencapai keputusan di bawah 200 ms.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Komponen: Ingestion API &rarr; Kafka (acks=all, RF=3) &rarr; Flink Risk Engine &rarr; Decision Topic</li>
<li>Kewajiban ketahanan data (unclean.leader.election.enable=false, idempotensi)</li>
<li>Pemisahan jalur sinkron (keputusan blokir cepat) dari jalur asinkron (investigasi analis)</li>
<li>Penentuan partition key `account_id` agar urutan transaksi tiap akun terjaga</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pipa deteksi penipuan menuntut perpaduan unik: latensi sangat rendah (&lt; 200 ms p99) sekaligus jaminan durabilitas penuh (nol kehilangan peristiwa transaksi).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Anggaran latensi: serialisasi/kirim Kafka (15 ms) + konsumsi Flink (15 ms) + hitung fitur &amp; aturan (40 ms) + lookup profil Redis (25 ms) + kirim keputusan (15 ms) = 110 ms (menyisakan buffer 90 ms di bawah SLA 200 ms).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Payment gateway mengirim transaksi dengan `acks=all`, `min.insync.replicas=2`, dan `linger.ms=2 ms` (bukan 50 ms) demi menjaga latensi ujung-ke-ujung tetap rendah. Pada laju 4.000 transaksi/detik dengan 16 partisi, tiap partisi hanya melayani 250 tx/s. Latihan: Mengapa `key = transaction_id` salah untuk fitur velocity per akun? Jawaban: Transaksi dari akun yang sama akan tersebar ke banyak partisi sehingga tidak bisa dihitung tanpa shuffle ulang.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas kepatuhan PCI-DSS fisik maupun kriptografi HSM kartu pembayaran.</p>
<h4>Keterkaitan</h4>
<p>Mengaplikasikan konfigurasi durabilitas Bab 3B dan keamanan Bab 13C.</p>
<h4>Kesalahan umum</h4>
<p>Menyetel `linger.ms=100` ms pada topik transaksi demi menghemat sedikit RPC hingga menghabiskan separuh anggaran SLA keputusan.</p>
<p><strong>Sumber:</strong> Apache Software Foundation, <em>Apache Kafka 4.1 Documentation: Design</em> (<a href="https://kafka.apache.org/41/design/design/">kafka.apache.org</a>)</p>
</details>
<details>
<summary><h3>B. Perhitungan Fitur Jendela Geser (Velocity Check) per Akun dan Perangkat</h3></summary>
<p><strong>Catatan:</strong> Mendeteksi lonjakan frekuensi transaksi atau akumulasi nominal mencurigakan dalam hitungan detik/menit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung fitur velocity multi-jendela secara hemat memori dengan state terpartisi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Fitur velocity umum: jumlah tx 1 menit, total nominal 10 menit, jumlah kartu unik per perangkat 1 jam</li>
<li>Penggunaan keyBy bertingkat atau dual-key stream (per account_id dan per device_id)</li>
<li>Implementasi via Sliding Window kecil atau KeyedProcessFunction + MapState + Timer</li>
<li>Pengendalian ukuran state dengan pembersihan bucket kadaluwarsa</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Velocity check menghitung intensitas aktivitas transaksi suatu entitas (akun, kartu, atau perangkat) selama jendela waktu bergeser singkat guna menangkap serangan *card testing* atau pengambilalihan akun.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk jendela 1 jam yang dibagi menjadi 60 bucket per menit (masing-masing `(sum: 8B, count: 8B)` = 16B), memori state per akun hanya 60 &times; 16 = 960 byte (di bawah 1 KB!).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Aturan `card testing` memblokir perangkat yang melakukan &gt; 5 percobaan transaksi ditolak dalam 2 menit. Dengan 60 bucket 1-menit per `device_id`, pembaruan berlangsung O(1) dan evaluasi 2 menit terakhir cukup menjumlahkan 2 bucket terbaru. Latihan: Jika ada 2 juta `device_id` aktif, berapa total RAM state bucket 1 jam? Jawaban: 2.000.000 &times; 960 byte &approx; 1,92 GB.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas rekayasa fitur offline di feature store batch.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan optimasi agregasi inkremental Bab 8D dan State TTL Bab 10E.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan seluruh objek JSON transaksi mentah selama 24 jam di `ListState` untuk sekadar menghitung jumlah dan total nominal.</p>
<p><strong>Sumber:</strong> Conduktor, <em>Event Time and Watermarks in Flink</em> (<a href="https://www.conduktor.io/glossary/event-time-and-watermarks-in-flink">conduktor.io</a>)</p>
</details>
<details>
<summary><h3>C. Integrasi Mesin Aturan Dinamis dengan Broadcast State di Flink</h3></summary>
<p><strong>Catatan:</strong> Memungkinkan tim risiko memperbarui ambang batas pemblokiran secara langsung tanpa me-restart job Flink.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengimplementasikan pola `KeyedBroadcastProcessFunction` untuk evaluasi aturan dinamis.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemisahan dua stream: `transactions` (keyed by account_id) dan `fraud-rules` (broadcast)</li>
<li>Distribusi pembaruan aturan ke seluruh subtask melalui `BroadcastState`</li>
<li>Mode `dry-run` (shadow rule) untuk menguji aturan baru sebelum memblokir nyata</li>
<li>Urutan startup aman agar aturan aktif dimuat sebelum evaluasi transaksi</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pola Broadcast State menyebarkan satu aliran aturan berkecepatan rendah ke seluruh instance operator paralel sehingga setiap transaksi dievaluasi menggunakan versi aturan paling mutakhir tanpa jeda restart.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dengan 500 aturan aktif @ 1 KB, ukuran `BroadcastState` per TaskManager hanya 500 KB, sangat ringan untuk ikut di-checkpoint secara penuh.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pukul 14:15 analis mendeteksi gelombang serangan dari negara/BIN kartu tertentu dan menerbitkan aturan baru `R-904: block if amount &gt; Rp500.000 &amp; tx_10m &gt; 3` ke topik `fraud-rules`. Dalam &lt; 1 detik seluruh 16 subtask Flink memperbarui `BroadcastState` dan langsung menerapkan `R-904`. Latihan: Mengapa method `processElement()` hanya diberi akses *read-only* terhadap `BroadcastState`? Jawaban: Agar setiap subtask tetap konsisten dan deterministik terhadap urutan pembaruan aturan lintas partisi.</p>
<h4>Batas Cakupan</h4>
<p>Mekanisme dasar Operator State dan BroadcastState dijelaskan di Bab 9A.</p>
<h4>Keterkaitan</h4>
<p>Menunjukkan cara menghindari downtime CI/CD Bab 15C untuk perubahan aturan bisnis harian.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan aturan di file konfigurasi statis sehingga setiap perubahan ambang mendesak memerlukan build dan redeploy 15 menit.</p>
<p><strong>Sumber:</strong> Ververica (Stefan Richter, Dawid Wysakowicz, Markos Sfikas), <em>Flink Checkpoints vs Savepoints: 3 Differences</em> (<a href="https://www.ververica.com/developers/flink-checkpoints-vs-savepoints">ververica.com</a>)</p>
</details>
<details>
<summary><h3>D. Inferensi Skor Risiko Real-Time dan Mekanisme Circuit Breaker</h3></summary>
<p><strong>Catatan:</strong> Menggabungkan fitur streaming dengan panggilan model skor risiko eksternal secara aman.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu melindungi jalur pembayaran dari kegagalan layanan ML eksternal dengan fallback circuit breaker.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Panggilan layanan ML scoring secara asinkron (Async I/O) dengan timeout ketat (mis. 50 ms)</li>
<li>Status Circuit Breaker: CLOSED &rarr; OPEN (saat error rate tinggi) &rarr; HALF-OPEN</li>
<li>Strategi fallback fail-open (loloskan transaksi kecil + aturan dasar) vs fail-closed (tolak transaksi besar)</li>
<li>Pembatasan laju konkurensi agar lonjakan transaksi tidak menjatuhkan server model</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Circuit breaker memutus panggilan ke layanan skor ML yang lambat atau gagal secara sementara dan mengalihkan keputusan ke aturan heuristik lokal untuk mencegah penumpukan antrean.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ambang pemicu umum: jika timeout/error melebihi 20% dari 100 panggilan terakhir dalam 10 detik, circuit breaker beralih `OPEN` selama 30 detik lalu menguji 5% trafik pada status `HALF-OPEN`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Server ML mengalami lonjakan latensi dari 20 ms menjadi 400 ms akibat masalah GPU. Tanpa circuit breaker, antrean Flink penuh dan seluruh transaksi pembayaran ikut timeout; dengan circuit breaker (timeout 50 ms), transaksi &lt; Rp1.000.000 lolos melalui aturan velocity lokal sementara transaksi &gt; Rp10.000.000 diarahkan ke verifikasi OTP tambahan. Latihan: Mengapa transaksi kecil cenderung memakai fallback `fail-open`? Jawaban: Kerugian penolakan massal pengguna sah (false positive) jauh lebih tinggi dibanding risiko fraud nominal kecil.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pelatihan model klasifikasi fraud offline maupun algoritma gradient boosting.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan Async I/O dari Bab 10C.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan retry otomatis HTTP tanpa batas ke server ML yang sedang kewalahan (retry storm).</p>
<p><strong>Sumber:</strong> Martin Kleppmann, <em>Designing Data-Intensive Applications</em>, Bab 11: Stream Processing (O'Reilly) (<a href="https://www.oreilly.com/library/view/designing-data-intensive-applications/9781491903063/ch11.html">oreilly.com</a>)</p>
</details>
<details>
<summary><h3>E. Audit Keputusan Otomatis, Umpan Balik Label, dan Pencegahan False Positive</h3></summary>
<p><strong>Catatan:</strong> Menutup siklus data dengan mencatat alasan pemblokiran dan menggabungkan label chargeback terlambat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu merancang topik umpan balik agar tim risiko dapat mengukur presisi dan recall model.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pencatatan snapshot fitur, skor, dan `rule_id` pemicu pada setiap keputusan</li>
<li>Penggabungan label tertunda (chargeback/konfirmasi pelanggan 7–60 hari) ke log fitur</li>
<li>Perhitungan rasio False Positive Rate (FPR) dan Precision per aturan</li>
<li>Prosedur banding cepat dan daftar putih (whitelist) sementara</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Audit keputusan menyimpan keadaan tepat pada saat keputusan diambil (point-in-time feature snapshot) agar tim dapat menjelaskan alasan blokir dan melatih ulang model tanpa data leakage.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika 1.000 transaksi diblokir dan hasil investigasi menunjukkan 220 benar-benar fraud sementara 780 sah, maka Precision = 220 / 1.000 = 22% dan False Positive Rate pada pemblokiran = 78%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Aturan `R-904` memblokir 500 transaksi saat liburan akhir pekan tetapi hanya 15 yang terbukti fraud (Precision = 3%). Dasbor audit menandai `R-904` untuk segera dilonggarkan atau dipindah ke mode verifikasi OTP agar tidak menggerus omzet pengguna sah. Latihan: Mengapa label fraud (chargeback) sering menyulitkan pelatihan ulang cepat? Jawaban: Karena label fraud baru tiba berminggu-minggu setelah transaksi terjadi (delayed feedback).</p>
<h4>Batas Cakupan</h4>
<p>Pelatihan ulang model ML terjadwal di luar cakupan studi kasus ini.</p>
<h4>Keterkaitan</h4>
<p>Mengaplikasikan audit trail dan lineage Bab 13E.</p>
<h4>Kesalahan umum</h4>
<p>Menimpa status akun secara langsung tanpa mencatat fitur dan aturan mana yang memicu keputusan blokir.</p>
<p><strong>Sumber:</strong> Martin Kleppmann, <em>Designing Data-Intensive Applications</em>, Bab 11: Stream Processing (O'Reilly) (<a href="https://www.oreilly.com/library/view/designing-data-intensive-applications/9781491903063/ch11.html">oreilly.com</a>)</p>
</details>
</details>

<details>
<summary><h2>Bab 18: Studi Kasus: Telemetri IoT dan Integrasi ke Ekosistem Industri</h2></summary>
<p><strong>Catatan:</strong> Menutup buku dengan arsitektur telemetri ribuan sensor edge melalui MQTT-Kafka bridge, penanganan perangkat offline yang mengirim backlog ekstrem, deteksi anomali, pengarsipan kolumnar, serta jembatan menuju lakehouse.</p>
<details>
<summary><h3>A. Arsitektur Ingesti Telemetri Perangkat Edge via MQTT-Kafka Bridge</h3></summary>
<p><strong>Catatan:</strong> Menghubungkan perangkat lapangan berdaya rendah dan jaringan seluler fluktuatif menuju cluster Kafka.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan peran broker MQTT di edge dan Kafka di pusat pemrosesan aliran.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Alasan protokol MQTT (header kecil, QoS 0/1/2, koneksi persisten ringan) unggul di edge</li>
<li>Fungsi MQTT-Kafka Bridge / Sink Connector dalam memetakan topic MQTT ke partisi Kafka</li>
<li>Pemilihan `device_id` sebagai partition key untuk urutan pembacaan per sensor</li>
<li>Pengaturan keep-alive dan pembatasan payload telemetri biner (Protobuf)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>MQTT broker menangani jutaan koneksi perangkat lapangan yang sering putus-sambung, lalu meneruskan pesan terverifikasi secara agregat ke cluster Kafka sebagai tulang punggung analitik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk 100.000 sensor mengirim 1 bacaan tiap 10 detik (10.000 msg/s) dengan payload Protobuf 60 byte, laju masuk bersih hanya 600 KB/s (sekitar 51,8 GB/hari sebelum kompresi).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jaringan armada logistik di daerah terpencil mengirim GPS + suhu kargo via MQTT QoS 1 (at-least-once) ke broker regional, lalu diteruskan ke topik Kafka 12 partisi `telemetry-coldchain`. Latihan: Mengapa menghubungkan 100.000 perangkat IoT langsung sebagai klien TCP ke broker Kafka tidak disarankan? Jawaban: Kafka tidak dirancang untuk menampung ratusan ribu koneksi klien jangka panjang ber-bandwidth sangat kecil dengan putus-sambung tinggi.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas desain firmware mikrokontroler maupun protokol radio LoRaWAN.</p>
<h4>Keterkaitan</h4>
<p>Mengaplikasikan arsitektur konektor Bab 5A dan kompresi Bab 3C.</p>
<h4>Kesalahan umum</h4>
<p>Mengirim payload JSON verbose berulang (400 byte) dari perangkat seluler berkuota terbatas alih-alih format biner ringkas.</p>
<p><strong>Sumber:</strong> Apache Software Foundation, <em>Apache Kafka 3.9 Documentation: Kafka Connect Connector Development Guide</em> (<a href="https://kafka.apache.org/39/kafka-connect/connector-development-guide/">kafka.apache.org</a>)</p>
</details>
<details>
<summary><h3>B. Penanganan Perangkat Offline, Event Terlambat Ekstrem, dan Deduplikasi</h3></summary>
<p><strong>Catatan:</strong> Mengelola lonjakan backlog saat kendaraan atau sensor kembali mendapat sinyal setelah offline berjam-jam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memisahkan jalur real-time dari data historis terlambat ekstrem agar watermark tidak lumpuh.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Dampak event dari 6 jam lalu terhadap watermark bila tidak difilter</li>
<li>Pemisahan jalur cepat (real-time &le; 5 menit) vs side output backlog offline</li>
<li>Deduplikasi idempoten memakai `(device_id, sensor_ts)` saat QoS 1 melakukan retry</li>
<li>Penggunaan `maxOutOfOrderness` dan `withIdleness` untuk sensor jarang aktif</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Backlog offline terjadi ketika perangkat menyimpan pembacaan di memori lokal selama kehilangan koneksi lalu mengirimkannya sekaligus (burst) begitu jaringan kembali tersedia.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika 1 perangkat offline 4 jam mengirim 1 bacaan/10 detik, burst yang masuk saat online kembali adalah (4 &times; 3600) / 10 = 1.440 pesan dalam beberapa detik; 1.000 perangkat serentak menghasilkan 1.440.000 pesan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pipa membatasi `forBoundedOutOfOrderness(60s)` dan `allowedLateness(5m)`. Data suhu dari truk yang offline 3 jam ditangkap ke Side Output `telemetry-late` untuk langsung diarsipkan ke penyimpanan historis tanpa memundurkan watermark atau memblokir alert suhu aktif armada lain. Latihan: Bagaimana cara mencegah pesan ganda akibat MQTT QoS 1 saat perangkat reconnect? Jawaban: Deduplikasi berbasis kunci komposit `(device_id, sensor_ts)` menggunakan watermark terbatas (seperti Bab 11C) atau upsert di sink.</p>
<h4>Batas Cakupan</h4>
<p>Detail mekanisme allowed lateness dan side output dijelaskan di Bab 7E.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi perlindungan kualitas aliran dari Bab 13A.</p>
<h4>Kesalahan umum</h4>
<p>Memperpanjang `maxOutOfOrderness` menjadi 24 jam demi menampung 1% perangkat offline sehingga alert real-time 99% sensor lain tertunda seharian.</p>
<p><strong>Sumber:</strong> Factor House, <em>How to Fix Flink Windows That Never Fire or Drop Late Events</em> (<a href="https://factorhouse.io/resources/flink/troubleshooting/flink-watermarks-late-data/">factorhouse.io</a>)</p>
</details>
<details>
<summary><h3>C. Deteksi Anomali Sensor Berbasis Sliding Window dan Ambang Dinamis</h3></summary>
<p><strong>Catatan:</strong> Menghitung rata-rata bergerak, simpangan baku, dan deteksi pelanggaran suhu atau getaran secara langsung.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membangun detektor anomali sederhana berbasis z-score tanpa bergantung pada model ML berat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penggunaan Sliding Window (mis. ukuran 5 menit, geser 30 detik) per `device_id`</li>
<li>Perhitungan skor z-score inkremental: z = (x - &mu;) / &sigma;</li>
<li>Pencegahan alarm palsu dengan syarat pelanggaran bertahan N bacaan berurutan (debounce)</li>
<li>Integrasi pola Flink CEP untuk pola penurunan baterai atau suhu naik terus-menerus</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Deteksi anomali berbasis statistik jendela bergeser membandingkan pembacaan sensor terbaru terhadap rata-rata (&mu;) dan simpangan baku (&sigma;) jangka pendek dari sensor yang sama.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Skor anomali: z = |x - &mu;| / &sigma;. Rumus varians inkremental (algoritma Welford) menyimpan hanya `(n, mean, M2)` (24 byte/sensor) agar kebal terhadap galat presisi floating-point.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sensor lemari pendingin vaksin memiliki &mu; = 4,0&deg;C dan &sigma; = 0,5&deg;C. Saat pintu dibiarkan terbuka dan bacaan mencapai x = 6,5&deg;C selama 3 kali berturut-turut, nilai z = |6,5 - 4,0| / 0,5 = 5,0 (&gt; ambang 3,0) memicu peringatan segera ke operator gudang. Latihan: Mengapa syarat debounce 3 bacaan berurutan penting? Jawaban: Mencegah lonjakan gangguan listrik sesaat (single-sample spike) menimbulkan alarm palsu.</p>
<h4>Batas Cakupan</h4>
<p>Model deteksi anomali deep learning multivariat di luar cakupan bab ini.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan window Bab 8A dan pola CEP Bab 10D.</p>
<h4>Kesalahan umum</h4>
<p>Memakai satu ambang statis global untuk seluruh mesin industri tanpa mempertimbangkan perbedaan profil operasi normal antar perangkat.</p>
<p><strong>Sumber:</strong> Conduktor, <em>Event Time and Watermarks in Flink</em> (<a href="https://www.conduktor.io/glossary/event-time-and-watermarks-in-flink">conduktor.io</a>)</p>
</details>
<details>
<summary><h3>D. Pengarsipan Jangka Panjang dari Aliran ke Penyimpanan Objek Terkompresi</h3></summary>
<p><strong>Catatan:</strong> Menyimpan aliran telemetri mentah secara hemat biaya dalam format kolumnar (Parquet) terpartisi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyusun kebijakan rolling file agar tidak memicu masalah small files di object storage.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penulisan streaming ke S3/GCS melalui Flink FileSink atau Spark writeStream</li>
<li>Kebijakan rolling file berdasarkan ukuran (mis. 128 MB) dan waktu (mis. 15 menit)</li>
<li>Partisi direktori berdasarkan `date=YYYY-MM-DD/hour=HH` (event time, bukan processing time)</li>
<li>Kompresi Parquet + Zstd/Snappy untuk efisiensi query analitik historis</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Rolling policy menentukan kapan file terbuka di sink penyimpanan objek ditutup dan di-commit menjadi objek imutabel sehingga pembaca batch hilir selalu melihat file utuh dan berukuran optimal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk laju data terkompresi 20 MB/menit, rolling tiap 10 menit menghasilkan 1 file berukuran 200 MB/partisi (144 file/hari/partisi), bukan ribuan file kecil berukuran KB.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: `FileSink` Flink menulis 50.000 telemetri/s terkompresi menjadi Parquet dengan `maxPartSize = 128 MB` dan `rolloverInterval = 15 menit`, lalu meng-commit file hanya ketika checkpoint Flink berhasil agar menjamin tepat-sekali (exactly-once). Latihan: Mengapa partisi arsip harus menggunakan `event_time` bukan `processing_time`? Jawaban: Agar backlog offline dari kemarin tersimpan pada folder tanggal kejadian aslinya, memudahkan audit dan query historis.</p>
<h4>Batas Cakupan</h4>
<p>Strategi kompaksi file kecil di data warehouse batch dibahas di Buku 13.</p>
<h4>Keterkaitan</h4>
<p>Menyiapkan data historis terstruktur untuk jembatan ke lakehouse pada Bab 18E.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan rolling file setiap 10 detik pada 32 task paralel sehingga membanjiri bucket S3 dengan lebih dari 276.000 file kecil per hari.</p>
<p><strong>Sumber:</strong> Apache Software Foundation, <em>Apache Spark 3.5.8 Structured Streaming Programming Guide</em> (<a href="https://spark.apache.org/docs/3.5.8/structured-streaming-programming-guide.html">spark.apache.org</a>)</p>
</details>
<details>
<summary><h3>E. Peta Jalan Operasional Industri dan Kesiapan Menuju Arsitektur Lakehouse</h3></summary>
<p><strong>Catatan:</strong> Merangkum transisi bertahap organisasi dari satu pipa aliran sederhana menuju ekosistem data terpadu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu merencanakan prioritas adopsi streaming yang selaras dengan kematangan tim dan kebutuhan Lakehouse.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tahap 1: Ingesti event log + consumer group dasar dengan DLQ dan monitoring lag</li>
<li>Tahap 2: Pemrosesan stateful (window/watermark) dengan checkpoint dan Schema Registry</li>
<li>Tahap 3: Semantik EOS end-to-end, keamanan ACL/PII, dan otomasi savepoint CI/CD</li>
<li>Tahap 4: Penyatuan lapisan streaming dan batch di atas format tabel terbuka Lakehouse (Iceberg/Delta)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kesiapan operasional streaming dicapai secara bertahap dimulai dari ketahanan dasar log dan observabilitas sebelum melangkah ke join stateful rumit dan penyatuan tabel Lakehouse.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Indikator kesiapan naik tahap: ketersediaan SLO &ge; 99,9%, `UnderReplicatedPartitions = 0` stabil, checkpoint sukses &gt; 99%, dan waktu pemulihan savepoint/replay teruji di staging &le; RTO target.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Perusahaan logistik pada Kuartal 1 memindahkan pelacakan kurir ke Kafka + consumer stateless (latensi turun dari 15 menit ke 5 detik). Setelah monitoring stabil, Kuartal 2 menambahkan Flink untuk estimasi ETA jendela bergeser, dan Kuartal 3 menulis langsung dari Flink ke tabel Lakehouse terbuka agar tim BI dan ML membaca satu sumber data yang sama. Latihan: Mengapa melompat langsung ke Tahap 4 tanpa menguasai DLQ dan observabilitas Tahap 1 berisiko tinggi? Jawaban: Kesalahan skema atau lag tersembunyi akan langsung merusak tabel Lakehouse produksi secara luas tanpa jejak audit.</p>
<h4>Batas Cakupan</h4>
<p>Rincian internal format tabel Delta Lake dan Apache Iceberg tidak dibahas di Buku 14 (menjadi bahasan buku lanjutan Lakehouse pada kelompok Rekayasa Data dan Pipeline).</p>
<h4>Keterkaitan</h4>
<p>Menutup seluruh rangkaian Buku 14 sekaligus menghubungkannya ke Buku 13 (ETL Batch) dan buku berikutnya di rumpun Rekayasa Data dan Pipeline.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan seluruh arsitektur streaming kompleks sekaligus pada proyek percontohan pertama tanpa membangun kapabilitas observability terlebih dahulu.</p>
<p><strong>Sumber:</strong> Martin Kleppmann, <em>Designing Data-Intensive Applications</em>, Bab 11: Stream Processing (O'Reilly) (<a href="https://www.oreilly.com/library/view/designing-data-intensive-applications/9781491903063/ch11.html">oreilly.com</a>)</p>
</details>
</details>
