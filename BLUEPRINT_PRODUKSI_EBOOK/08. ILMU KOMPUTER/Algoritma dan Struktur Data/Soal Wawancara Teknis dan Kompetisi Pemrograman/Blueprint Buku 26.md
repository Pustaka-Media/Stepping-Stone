<h1>Perancangan Sistem: Sharding, Cache, dan Konsistensi</h1>

<h2>Daftar Bab Buku 26</h2>

<p><strong>Batas Cakupan:</strong> Perancangan sistem terdistribusi untuk wawancara teknis rekayasawan perangkat lunak di perusahaan global dan startup unicorn (skalabilitas, estimasi kapasitas, DNS/CDN, penyeimbang beban, caching, replikasi, sharding &amp; consistent hashing, SQL vs. NoSQL, Teorema CAP/PACELC, konsistensi &amp; konsensus, antrean pesan, pembatas laju, generator ID unik, observabilitas, ketahanan sistem, serta studi kasus lengkap). TIDAK membahas arsitektur kode OOP/UML terperinci (Buku 01–06 rumpun Analisis, Desain, dan Arsitektur Perangkat Lunak) maupun algoritma pemrograman kompetitif (Buku 22–25).</p>

<details>
<summary><h2>Bab 1: Peta Wawancara Perancangan Sistem &amp; Kerangka Kerja 4 Langkah</h2></summary>
<p><strong>Catatan:</strong> Menguasai struktur evaluasi wawancara desain sistem berdurasi 45–60 menit dari klarifikasi awal hingga pendalaman bottleneck.</p>
<details>
<summary><h3>A. Lanskap Wawancara System Design di Perusahaan Teknologi Global &amp; Startup Unicorn</h3></summary>
<p><strong>Catatan:</strong> Memahami perbedaan ekspektasi wawancara desain sistem antara perusahaan global dan startup unicorn regional.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengidentifikasi fokus penilaian pewawancara pada soal perancangan sistem terbuka.</p>
<h4>Poin bahasan</h4>
<ul><li>Karakteristik soal terbuka tanpa satu jawaban tunggal yang benar</li><li>Perbedaan penekanan: skala global multi-wilayah vs. efisiensi biaya dan waktu rilis pada startup unicorn</li><li>Sinyal kompetensi yang dicari: kejelasan asumsi, kemampuan berhitung kapasitas, dan ketajaman trade-off</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Wawancara Perancangan Sistem (System Design Interview) ialah evaluasi rekayasa berdurasi 45–60 menit untuk mengukur kemampuan kandidat merancang arsitektur perangkat lunak terdistribusi yang memenuhi target fungsional, skalabilitas, dan keandalan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Alokasikan waktu 45 menit secara proporsional: 3–5 menit klarifikasi, 10–15 menit desain tingkat tinggi, 15–20 menit pendalaman komponen kritis, dan 5 menit evaluasi bottleneck.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika wawancara berdurasi 45 menit, menghabiskan 15 menit hanya untuk klarifikasi menyisakan 30 menit (66,7%) untuk desain inti dan pendalaman. Dengan menjaga klarifikasi di 4 menit (8,9%), kandidat memiliki 12 menit desain awal dan 24 menit (53,3%) untuk pendalaman sharding dan konsistensi. Latihan: Susun jadwal pembagian waktu wawancara 60 menit untuk merancang sistem Notifikasi bagi kandidat level Senior.</p>
<h4>Batas Cakupan</h4>
<p>Fokus: wawancara desain sistem rekayasawan perangkat lunak; wawancara arsitektur solusi cloud spesifik vendor atau manajemen proyek di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 12, Bab 18. Sumber: Alex Xu, System Design Interview Vol. 1 (2020) §3; Roberto Vitillo, Understanding Distributed Systems (2022) §1.</p>
<h4>Kesalahan umum</h4>
<p>Langsung menggambar kotak database dan cache di menit pertama tanpa menanyakan skala pengguna atau kebutuhan fungsional utama.</p>
</details>
<details>
<summary><h3>B. Kerangka 4 Langkah: Klarifikasi Kebutuhan, Desain Tingkat Tinggi, Pendalaman, &amp; Evaluasi</h3></summary>
<p><strong>Catatan:</strong> Mengikuti alur terstruktur empat langkah agar pembahasan tidak melebar atau kehilangan fokus teknis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan kerangka kerja 4 langkah secara disiplin pada setiap soal perancangan sistem baru.</p>
<h4>Poin bahasan</h4>
<ul><li>Langkah 1: Memahami masalah dan menetapkan batas ruang lingkup</li><li>Langkah 2: Mengusulkan desain tingkat tinggi dan meminta persetujuan pewawancara</li><li>Langkah 3: Melakukan pendalaman desain</li><li>Langkah 4: Merangkum desain, mengidentifikasi titik kegagalan tunggal, dan membahas optimasi lanjutan</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Kerangka 4 Langkah ialah protokol terstruktur dari Alex Xu untuk memecah masalah perancangan sistem ambigu menjadi keputusan arsitektural yang terukur dan dapat diverifikasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan rumus alokasi 4 fase: T_total = T_klarifikasi (10%) + T_HLD (30%) + T_deepdive (45%) + T_wrapup (15%). Validasi arah desain dengan pewawancara pada setiap transisi fase.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada sesi 50 menit untuk merancang URL Shortener, alokasi ideal memberi 5 menit untuk klarifikasi (target 100 juta URL/hari), 15 menit untuk diagram API + basis data, 22,5 menit untuk Base62 vs. hashing + cache, dan 7,5 menit untuk penutupan serta metrik pemantauan. Latihan: Apa langkah yang harus dilakukan pada Fase 2 jika pewawancara tiba-tiba menambahkan fitur 'analitik waktu nyata'?</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: kerangka wawancara terstruktur; manajemen proyek perangkat lunak (Agile/Scrum) di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 18.E. Sumber: Alex Xu, System Design Interview Vol. 1 (2020) §3; Martin Kleppmann, Designing Data-Intensive Applications (2017) §1.</p>
<h4>Kesalahan umum</h4>
<p>Melompat langsung ke detail partisi Redis sebelum menyepakati API dasar dan alur data tingkat tinggi dengan pewawancara.</p>
</details>
<details>
<summary><h3>C. Kebutuhan Fungsional vs. Non-Fungsional (SLA, SLO, Latensi P99, Ketersediaan)</h3></summary>
<p><strong>Catatan:</strong> Menerjemahkan kata sifat seperti 'cepat' dan 'andal' menjadi metrik kuantitatif P99 dan persentase ketersediaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan kebutuhan fungsional dan non-fungsional serta menghitung anggaran waktu henti dari target ketersediaan (nines).</p>
<h4>Poin bahasan</h4>
<ul><li>Kebutuhan fungsional: tindakan spesifik yang dapat dilakukan pengguna atau sistem (API endpoints)</li><li>Kebutuhan non-fungsional: latensi persentil (P50, P95, P99), throughput (QPS), ketersediaan, dan konsistensi</li><li>Perbedaan SLA, SLO, dan SLI (indikator terukur)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Ketersediaan (Availability) ialah rasio waktu layanan beroperasi normal terhadap total waktu, sering dinyatakan dalam jumlah angka sembilan (nines): A = (T_total - T_downtime) / T_total.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung batas waktu henti tahunan: Downtime_tahun = 365 × 24 × 60 × (1 - A) menit, dengan 1 tahun = 525.600 menit (365 hari).</p>
<h4>Contoh &amp; latihan</h4>
<p>Layanan dengan target SLA 99,99% (four nines) memiliki batas downtime tahunan 525.600 × (1 - 0,9999) = 52,56 menit per tahun, atau hanya 4,38 menit per bulan. Sebaliknya, SLA 99,9% mengizinkan 525,6 menit (8,76 jam) per tahun. Latihan: Hitung batas waktu henti per bulan (asumsi 30 hari) jika suatu sistem pembayaran menargetkan ketersediaan 99,995%.</p>
<h4>Batas Cakupan</h4>
<p>Fokus: perumusan metrik kualitas layanan untuk wawancara; penyusunan kontrak legal SLA komersial di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 5, Bab 17. Sumber: Martin Kleppmann, Designing Data-Intensive Applications (2017) §1; Roberto Vitillo, Understanding Distributed Systems (2022) §1.4.</p>
<h4>Kesalahan umum</h4>
<p>Menjawab 'sistem harus berlatensi rendah' tanpa menyebut angka konkret seperti P99 &lt; 100 ms atau memilih ketersediaan tanpa memahami dampak biaya replikasi.</p>
</details>
<details>
<summary><h3>D. Anatomi Evolusi Arsitektur: Dari Server Tunggal ke Skala Jutaan Pengguna</h3></summary>
<p><strong>Catatan:</strong> Memahami alasan kemunculan setiap komponen infrastruktur bertahap seiring pertumbuhan trafik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan urutan evolusi arsitektur dari satu server hingga sistem terdistribusi multi-pusat data.</p>
<h4>Poin bahasan</h4>
<ul><li>Tahap 1: Server tunggal dan batas penskalaan vertikal</li><li>Tahap 2: Pemisahan lapisan web/aplikasi (stateless) dan basis data, ditambah Load Balancer</li><li>Tahap 3: Penambahan Cache (Redis/Memcached), CDN untuk aset statis, dan replikasi baca basis data</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Penskalaan horizontal (scale-out) ialah penambahan jumlah simpul peladen (server) paralel untuk membagi beban, sedangkan penskalaan vertikal (scale-up) ialah peningkatan kapasitas CPU dan RAM pada satu mesin.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menjaga lapisan web tetap stateless, pindahkan seluruh state sesi pengguna ke penyimpanan bersama seperti Redis atau token JWT agar permintaan apa pun dapat dilayani oleh server mana saja.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika 1 server aplikasi mampu menangani 1.000 RPS dan trafik tumbuh menjadi 15.000 RPS, penskalaan vertikal 16× sering terbentur batas perangkat keras atau biaya eksponensial. Dengan arsitektur stateless di belakang Load Balancer, cukup jalankan 18 server berkapasitas 1.000 RPS (total kapasitas 18.000 RPS dengan cadangan 20%). Latihan: Mengapa pemisahan server aplikasi stateless lebih mendesak dilakukan lebih dulu sebelum menerapkan sharding basis data?</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: evolusi arsitektur infrastruktur tingkat tinggi; konfigurasi orkestrator Kubernetes tingkat detail di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 3, Bab 10. Sumber: Alex Xu, System Design Interview Vol. 1 (2020) §1; Maarten van Steen &amp; Andrew S. Tanenbaum, Distributed Systems (2023) §1.2.4.</p>
<h4>Kesalahan umum</h4>
<p>Memasang Kafka, sharding multi-region, dan microservices sejak awal untuk sistem bertrafik rendah yang cukup ditangani 1 basis data SQL.</p>
</details>
<details>
<summary><h3>E. Peta Keterkaitan dengan Buku Algoritma/Wawancara Lainnya &amp; Batas Cakupan</h3></summary>
<p><strong>Catatan:</strong> Memetakan posisi buku ini agar tidak bertabrakan dengan buku wawancara algoritma maupun buku rekayasa perangkat lunak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami batas cakupan antara perancangan sistem terdistribusi dengan algoritma kompetitif maupun arsitektur kode.</p>
<h4>Poin bahasan</h4>
<ul><li>Buku 26 memfokuskan analisis pada arsitektur terdistribusi, penyimpanan, caching, dan konsistensi, sedangkan Buku 22–25 membahas algoritma kompetitif</li><li>Buku 26 memfokuskan analisis pada arsitektur terdistribusi, penyimpanan skala besar, caching, dan konsistensi</li><li>Buku 01–06 rumpun Rekayasa Perangkat Lunak membahas UML, Clean Architecture, dan pola desain OOP</li><li>Kapan harus menyebut algoritma inti tanpa menulis kode sintaks penuh</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Wawancara Perancangan Sistem menilai komposisi komponen makro (jaringan, penyimpanan, replikasi, antrean) beserta trade-off kuantitatifnya, bukan implementasi fungsi baris demi baris.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Saat struktur data muncul di wawancara sistem (misalnya Trie pada Autocomplete atau Geohash pada Proximity), jelaskan model data, memori yang dibutuhkan, dan cara partisi antar-server.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dalam perancangan Search Autocomplete untuk 5 juta istilah sepanjang rata-rata 20 byte, ukuran data mentah hanya 100 MB, namun struktur Trie penuh dengan pointer bisa membengkak 10× menjadi 1 GB. Penjelasan diarahkan ke cara menaruh Trie di RAM dan memperbaruinya asinkron, bukan menulis kelas Node C++. Latihan: Jelaskan bagaimana Anda menanggapi pewawancara yang meminta skema penyimpanan Trie tanpa menulis sintaks kelas Java/C++.</p>
<h4>Batas Cakupan</h4>
<p>Berperan sebagai peta navigasi antar-buku; tidak mengulang teori dasar struktur data maupun pola desain OOP.</p>
<h4>Keterkaitan</h4>
<p>Menjaga fokus seluruh 18 bab tetap pada rekayasa sistem. Sumber: Alex Xu, System Design Interview Vol. 1 (2020) §3; Martin Kleppmann, Designing Data-Intensive Applications (2017) §1.</p>
<h4>Kesalahan umum</h4>
<p>Menghabiskan 20 menit wawancara system design untuk menulis implementasi kode lengkap algoritma Dijkstra atau LRU Cache di papan tulis.</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Estimasi Kapasitas &amp; Perhitungan Skala (Back-of-the-Envelope Estimation)</h2></summary>
<p><strong>Catatan:</strong> Melatih kecepatan berhitung kapasitas QPS, penyimpanan, lebar pita, dan memori RAM akurat dalam 3–4 menit.</p>
<details>
<summary><h3>A. Hukum Pangkat Dua, Satuan Data, &amp; Angka Latensi yang Wajib Diketahui</h3></summary>
<p><strong>Catatan:</strong> Menjadikan tabel pangkat dua dan hierarki latensi memori-jaringan sebagai intuisi cepat saat menghitung skala.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengonversi satuan bita (KB, MB, GB, TB, PB) dengan cepat dan membandingkan urutan besaran latensi perangkat keras.</p>
<h4>Poin bahasan</h4>
<ul><li>Konversi pangkat dua: 2^10 ≈ 10^3 (KB), 2^20 ≈ 10^6 (MB), 2^30 ≈ 10^9 (GB), 2^40 ≈ 10^12 (TB), 2^50 ≈ 10^15 (PB)</li><li>Konstanta waktu harian: 1 hari = 86.400 detik ≈ 10^5 detik untuk pembulatan mental cepat</li><li>Hierarki latensi: referensi L1 cache (~0,5 ns), RAM (~100 ns), SSD acak (~150 µs), HDD seek (~10 ms), paket antar-benua (~150 ms)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Estimasi Back-of-the-Envelope ialah perhitungan kasar berorde besaran (order-of-magnitude) menggunakan pembulatan pangkat sepuluh dan dua untuk memvalidasi kelayakan arsitektur sebelum menulis kode.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan aproksimasi 1 hari = 86.400 detik (atau 10^5 detik untuk batas atas konservatif QPS) dan 1 bulan = 2,592 × 10^6 detik (≈ 2,5 × 10^6 detik).</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika suatu sistem memproses 100 juta permintaan baca per hari, rata-rata QPS tepatnya adalah 100.000.000 / 86.400 = 1.157,4 QPS. Dengan pembulatan cepat 10^8 / 10^5 = 1.000 QPS, kandidat langsung memperoleh orde besaran ribuan QPS dalam 2 detik. Latihan: Berapa waktu baca berurutan 100 MB dari SSD NVMe (~1 GB/detik) dibandingkan 100 kali pembacaan acak 4 KB di HDD?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: konversi dan konstanta latensi praktis untuk estimasi wawancara; fisika semikonduktor memori tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 2.B, Bab 2.E. Sumber: Alex Xu, System Design Interview Vol. 1 (2020) §2; Martin Kleppmann, Designing Data-Intensive Applications (2017) §1.</p>
<h4>Kesalahan umum</h4>
<p>Tertukar antara bit (bps) dan byte (Bps) saat menghitung kebutuhan lebar pita jaringan sehingga hasil meleset faktor 8×.</p>
</details>
<details>
<summary><h3>B. Estimasi QPS (Queries Per Second) Rata-Rata vs. Puncak (Peak QPS)</h3></summary>
<p><strong>Catatan:</strong> Merancang kapasitas agar sistem tidak tumbang saat terjadi lonjakan trafik harian maupun acara khusus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung QPS rata-rata dari DAU (Daily Active Users) serta menentukan faktor pengali QPS puncak.</p>
<h4>Poin bahasan</h4>
<ul><li>Penurunan trafik dari DAU × rata-rata aksi per pengguna per hari</li><li>Pemisahan rasio baca dan tulis (Read-Heavy 100:1 vs. Write-Heavy 1:1)</li><li>Penentuan Peak QPS: umumnya 2× hingga 5× dari rata-rata QPS (atau 10× pada jam sibuk/flash sale)</li><li>Menghitung jumlah server aplikasi dari kapasitas QPS per mesin</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>QPS Rata-Rata = (DAU × Permintaan_per_pengguna_per_hari) / 86.400, sedangkan Peak QPS = Faktor_puncak × QPS_rata_rata.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Selalu pisahkan Write QPS dan Read QPS karena keduanya membutuhkan infrastruktur berbeda (tulis membebani basis data utama, baca dapat diserap oleh cache dan replika).</p>
<h4>Contoh &amp; latihan</h4>
<p>Diketahui DAU = 50 juta pengguna, setiap pengguna rata-rata mengirim 2 permintaan tulis dan membaca 40 kali per hari. Write QPS rata-rata = (50 × 10^6 × 2) / 86.400 = 1.157,4 QPS; Read QPS rata-rata = (50 × 10^6 × 40) / 86.400 = 23.148 QPS. Dengan faktor puncak 3×, Peak Write QPS = 3.472 dan Peak Read QPS = 69.444. Latihan: Jika sebuah layanan memiliki 20 juta DAU yang tiap mengunggah 3 foto/hari, hitung rata-rata dan puncak Write QPS (faktor 4×).</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: pemodelan beban trafik rata-rata dan puncak; teori antrean stokastik M/M/c lanjutan tidak diturunkan.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 3, Bab 4, Bab 11. Sumber: Alex Xu, System Design Interview Vol. 1 (2020) §2; Roberto Vitillo, Understanding Distributed Systems (2022) §1.3.</p>
<h4>Kesalahan umum</h4>
<p>Merancang kapasitas server berdasarkan QPS rata-rata saja sehingga sistem gagal beruntun pada jam sibuk malam hari.</p>
</details>
<details>
<summary><h3>C. Estimasi Penyimpanan Harian, Tahunan, &amp; Retensi Multi-Tahun</h3></summary>
<p><strong>Catatan:</strong> Menghitung volume penyimpanan mentah, metadata, indeks, dan faktor replikasi multi-tahun.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung total ruang cakram selama 5 tahun dengan memperhitungkan metadata, indeks, dan faktor replikasi.</p>
<h4>Poin bahasan</h4>
<ul><li>Menghitung ukuran satu rekaman (record): panjang ID, timestamp, teks/payload, dan overhead indeks B-Tree/LSM</li><li>Memisahkan penyimpanan metadata terstruktur (SQL/NoSQL) dari penyimpanan objek biner (S3/Blob Storage)</li><li>Memperhitungkan faktor replikasi (umumnya 3×) untuk keandalan data</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Total Penyimpanan(T tahun) = Write_per_hari × Ukuran_rekaman × 365 × T × Faktor_replikasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Sertakan overhead indeks sekitar 20–30% untuk tabel relasional dan gunakan faktor replikasi 3× agar estimasi kapasitas cakram realistis.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika ada 100 juta postingan teks baru per hari dengan ukuran 1 KB per rekaman (termasuk metadata dan indeks), penyimpanan mentah harian = 100 × 10^6 × 10^3 B = 100 GB/hari. Dalam 5 tahun (1.825 hari), data mentah mencapai 182,5 TB; dengan replikasi 3×, total ruang cakram ialah 547,5 TB. Latihan: Hitung total ruang cakram 3 tahun untuk 40 juta log transaksi/hari berukuran 512 byte per baris dengan replikasi 3×.</p>
<h4>Batas Cakupan</h4>
<p>Fokus: kalkulasi kapasitas penyimpanan logis dan fisik; sistem berkas RAID atau blok SSD fisik di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 6, Bab 7. Sumber: Alex Xu, System Design Interview Vol. 1 (2020) §2; Martin Kleppmann, Designing Data-Intensive Applications (2017) §3.</p>
<h4>Kesalahan umum</h4>
<p>Melupakan perkalian faktor replikasi 3× dan mengabaikan media biner (foto/video) yang mendominasi 99% ruang penyimpanan.</p>
</details>
<details>
<summary><h3>D. Estimasi Lebar Pita Jaringan (Ingress &amp; Egress Bandwidth) serta Memori Cache (Aturan 80-20)</h3></summary>
<p><strong>Catatan:</strong> Menghitung kebutuhan jaringan masuk/keluar dan kapasitas RAM Redis menggunakan distribusi Pareto 80-20.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung kebutuhan bandwidth (Gbps) serta ukuran RAM klaster cache untuk menampung data panas harian.</p>
<h4>Poin bahasan</h4>
<ul><li>Bandwidth Ingress (tulis masuk) = Write_QPS × Ukuran_payload_tulis × 8 bit/byte</li><li>Bandwidth Egress (baca keluar) = Read_QPS × Ukuran_payload_baca × 8 bit/byte</li><li>Aturan 80-20: 20% data terpopuler menyerap 80% trafik baca harian</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Memori Cache Harian (80-20) = 0,20 × Total_permintaan_baca_unik_harian × Ukuran_entri_cache.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Konversi byte/detik ke bit/detik dengan mengali 8, lalu bagi dengan 10^9 untuk memperoleh satuan Gbps agar langsung dapat dibandingkan dengan antarmuka jaringan 10 Gbps atau 25 Gbps.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan Read QPS puncak 50.000 dan ukuran respons rata-rata 20 KB, Egress Bandwidth = 50.000 × 20.000 B × 8 bit = 8 × 10^9 bps = 8 Gbps. Untuk cache, jika ada 100 juta item baca harian berukuran 2 KB per item, aturan 20% membutuhkan 0,2 × 10^8 × 2.000 B = 40 GB RAM (cukup 1–2 node Redis berkapasitas 64 GB). Latihan: Jika aturan 80-20 berlaku pada 200 juta permintaan baca/hari (ukuran 4 KB/item), berapa node Redis 64 GB yang dibutuhkan?</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: estimasi jaringan dan RAM di tingkat aplikasi; protokol BGP atau routing lapisan fisik ISP tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 4. Sumber: Alex Xu, System Design Interview Vol. 1 (2020) §2; Roberto Vitillo, Understanding Distributed Systems (2022) §1.3.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan 100% seluruh data historis selama 5 tahun dalam RAM Redis tanpa menerapkan prinsip 80-20 dan TTL.</p>
</details>
<details>
<summary><h3>E. Studi Kasus Estimasi Cepat: Layanan Berbagi Foto vs. Sistem Pesan Instan</h3></summary>
<p><strong>Catatan:</strong> Membandingkan profil estimasi kapasitas dua tipe sistem yang bertolak belakang: dominan media vs. dominan pesan kecil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun tabel estimasi lengkap dalam 3 menit untuk dua arsitektur dengan beban berbeda.</p>
<h4>Poin bahasan</h4>
<ul><li>Profil Layanan Berbagi Foto (Read-Heavy + Blob besar): dominasi Egress CDN dan Object Storage</li><li>Profil Sistem Pesan Instan (Write-Heavy + Payload kecil): dominasi koneksi persisten dan antrean tulis</li><li>Mengidentifikasi komponen termahal dari angka estimasi</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Profil Beban Sistem ialah pengelompokan arsitektur berdasarkan rasio baca-tulis serta ukuran payload rata-rata yang menentukan titik kemacetan utama (CPU, I/O cakram, RAM, atau jaringan).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Lakukan perbandingan tiga metrik wajib untuk setiap studi kasus: Peak QPS, Penyimpanan 5 tahun, dan Bandwidth Egress.</p>
<h4>Contoh &amp; latihan</h4>
<p>Layanan Foto (5 juta foto/hari × 500 KB = 2,5 TB/hari; 5 tahun = 4,56 PB mentah) dibatasi oleh bandwidth CDN dan penyimpanan objek. Sistem Pesan (50 miliar pesan/hari × 100 B = 5 TB/hari; rata-rata 578.703 pesan/detik) dibatasi oleh Write IOPS dan manajemen 50 juta koneksi WebSocket bersamaan. Latihan: Bandingkan metrik mana yang lebih dulu jenuh antara CPU, RAM, atau Bandwidth pada aplikasi streaming siaran langsung 1080p.</p>
<h4>Batas Cakupan</h4>
<p>Fokus: teknik perhitungan perbandingan kapasitas; desain arsitektur penuh kedua sistem dibahas di Bab 14 dan Bab 15.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 2, Bab 12, Bab 16. Sumber: Alex Xu, System Design Interview Vol. 1 (2020) §2, §12; Alex Xu &amp; Sahn Lam, System Design Interview Vol. 2 (2022) §9.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan asumsi ukuran payload seragam (misalnya 1 KB) untuk semua jenis aplikasi termasuk layanan streaming video atau penyimpanan foto.</p>
</details>
</details>
<details>
<summary><h2>Bab 3: Lapisan Jaringan, DNS, CDN, &amp; Penyeimbang Beban (Load Balancing)</h2></summary>
<p><strong>Catatan:</strong> Mengatur jalur masuk trafik global agar berlatensi rendah, aman dari serangan beban, dan bebas titik kegagalan tunggal.</p>
<details>
<summary><h3>A. DNS, Anycast, &amp; Resolusi Trafik Global Multi-Wilayah</h3></summary>
<p><strong>Catatan:</strong> Mengarahkan pengguna ke pusat data terdekat otomatis sebelum koneksi TCP pertama terbentuk.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan peran DNS, GeoDNS, dan BGP Anycast dalam merutekan lalu lintas pengguna lintas benua.</p>
<h4>Poin bahasan</h4>
<ul><li>Alur resolusi DNS</li><li>GeoDNS vs. Weighted Round Robin DNS</li><li>Anycast IP: banyak pusat data mengumumkan prefiks IP sama sehingga BGP mengarahkan ke rute terpendek</li><li>Peran TTL (Time-To-Live) pada catatan DNS saat terjadi failover pusat data</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>DNS (Domain Name System) ialah sistem penamaan hierarkis terdistribusi yang menerjemahkan nama domain menjadi alamat IP, sementara Anycast ialah metode perutean di mana satu alamat IP dimiliki bersama oleh banyak simpul global.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tetapkan TTL catatan DNS cukup rendah (misalnya 30–60 detik) untuk layanan kritis agar failover antar-wilayah tidak tertahan oleh cache resolver lama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika sebuah situs memiliki catatan DNS dengan TTL 86.400 detik (24 jam) dan pusat data utama mati pada pukul 09.00, sebagian besar pengguna tetap diarahkan ke IP mati hingga 24 jam ke depan. Dengan menurunkan TTL ke 60 detik sebelum migrasi atau memanfaatkan Anycast BGP, trafik dialihkan dalam hitungan puluhan detik. Latihan: Mengapa penggunaan IP tunggal berbasis Anycast tetap aman meski salah satu pusat data mengalami pemadaman total?</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: resolusi DNS dan perutean tingkat layanan; konfigurasi protokol BGP antar-ASN di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 3.B–3.C. Sumber: Alex Xu, System Design Interview Vol. 1 (2020) §1; Roberto Vitillo, Understanding Distributed Systems (2022) §4.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap perubahan catatan DNS langsung berlaku seketika bagi seluruh pengguna internet tanpa memperhitungkan propagasi TTL cache.</p>
</details>
<details>
<summary><h3>B. Jaringan Pengiriman Konten (CDN): Push vs. Pull, Invalidation, &amp; Edge Caching</h3></summary>
<p><strong>Catatan:</strong> Memangkas latensi unduh aset statis dan video dengan menempatkan salinan konten di server tepi dekat pengguna.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih strategi Push CDN vs. Pull CDN serta merancang mekanisme invalidasi cache di server tepi (edge).</p>
<h4>Poin bahasan</h4>
<ul><li>Mekanisme kerja Pull CDN vs. Push CDN</li><li>Parameter kontrol cache HTTP: Cache-Control (max-age, s-maxage), ETag, dan Stale-While-Revalidate</li><li>Strategi invalidasi konten: TTL kedaluwarsa, Purge API, dan Versioned URLs (content hashing)</li><li>Dampak CDN terhadap penghematan biaya egress server asal (origin shield)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>CDN (Content Delivery Network) ialah jaringan server tepi (edge PoP) yang tersebar secara geografis untuk menyajikan konten statis maupun dinamis ter-cache sedekat mungkin dengan pengguna akhir.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung penghematan beban origin: Beban_Origin = Total_Permintaan × (1 - Cache_Hit_Ratio_CDN). Gunakan URL berversi (misal app.a8f3d.js) agar pembaruan instan tanpa biaya Purge massal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah platform menerima 100.000 permintaan gambar per detik berukuran rata-rata 200 KB (total egress 20 GB/s = 160 Gbps). Dengan Pull CDN mencapai Cache Hit Ratio 95%, server asal hanya melayani 5% trafik = 5.000 RPS atau 8 Gbps egress, menghemat 95% biaya bandwidth server asal. Latihan: Kapan strategi Push CDN lebih unggul daripada Pull CDN pada platform e-commerce menjelang Hari Belanja Nasional?</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: arsitektur CDN dalam desain sistem; protokol HTTP/3 QUIC secara mendalam di tingkat paket tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 13, Bab 15. Sumber: Alex Xu, System Design Interview Vol. 1 (2020) §1, §14; Maarten van Steen &amp; Andrew S. Tanenbaum, Distributed Systems (2023) §7.4.3.</p>
<h4>Kesalahan umum</h4>
<p>Memaksa pengguna mengunduh aset JS/gambar berukuran megabita langsung dari satu server origin tanpa CDN atau lupa memikirkan invalidasi aset saat rilis baru.</p>
</details>
<details>
<summary><h3>C. Reverse Proxy, API Gateway, &amp; Perbedaan Load Balancer L4 vs. L7</h3></summary>
<p><strong>Catatan:</strong> Memilih lapisan penyeimbang beban yang tepat berdasarkan kebutuhan inspeksi paket, TLS termination, dan throughput.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan tugas Load Balancer Lapisan 4 (Transport) dan Lapisan 7 (Aplikasi) serta fungsi API Gateway.</p>
<h4>Poin bahasan</h4>
<ul><li>Load Balancer L4 (TCP/UDP): meneruskan paket berdasarkan IP dan port</li><li>Load Balancer L7 (HTTP/gRPC): membaca URL path, header, cookie untuk perutean cerdas dan TLS termination</li><li>Kombinasi berjenjang: L4 di lapisan terluar (NLB/Maglev) diikuti L7/API Gateway (Envoy/Nginx)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Load Balancer L4 beroperasi pada lapisan Transport (IP dan port tujuan tanpa mendekripsi payload aplikasi), sedangkan Load Balancer L7 beroperasi pada lapisan Aplikasi dengan memahami protokol HTTP/gRPC.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan arsitektur dua lapis untuk skala besar: DNS/Anycast → L4 Load Balancer (menangani jutaan koneksi TCP) → L7 Load Balancer / API Gateway (merutekan berdasarkan /api/v1/users vs. /api/v1/orders).</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika 1 node L7 Load Balancer mampu memproses 50.000 permintaan HTTP/detik dengan TLS termination, tetapi trafik puncak mencapai 300.000 RPS, memasang L4 Load Balancer di depan 8 node L7 Load Balancer (total kapasitas 400.000 RPS) membagi koneksi TCP merata tanpa menjadi bottleneck CPU enkripsi. Latihan: Mengapa terminasi TLS umumnya diletakkan di L7 Load Balancer atau API Gateway daripada di setiap server aplikasi backend?</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: arsitektur Load Balancer dan API Gateway; konfigurasi Nginx atau Envoy spesifik tidak ditulis.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 11. Sumber: Alex Xu, System Design Interview Vol. 1 (2020) §1; Roberto Vitillo, Understanding Distributed Systems (2022) §5.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan Reverse Proxy dengan Forward Proxy, atau memasang hanya satu L7 Load Balancer untuk jutaan koneksi WebSocket tanpa lapisan L4.</p>
</details>
<details>
<summary><h3>D. Algoritma Penyeimbangan Beban (Round Robin, Least Connections, Consistent Hash) &amp; Health Check</h3></summary>
<p><strong>Catatan:</strong> Menghindari ketimpangan beban antar-server akibat perbedaan durasi permintaan atau hilangnya afinitas cache lokal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih algoritma penyeimbangan beban yang paling sesuai dengan pola beban kerja aplikasi.</p>
<h4>Poin bahasan</h4>
<ul><li>Statis: Round Robin dan Weighted Round Robin</li><li>Dinamis: Least Connections dan Least Response Time</li><li>Berbasis kunci: IP Hash / Consistent Hash</li><li>Active Health Check vs. Passive Health Check (mendeteksi 5xx berturut-turut)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Algoritma Penyeimbangan Beban ialah aturan pemilihan peladen tujuan (backend) oleh Load Balancer untuk mengoptimalkan pemanfaatan sumber daya dan meminimalkan latensi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan Weighted Round Robin jika spesifikasi CPU antar-server berbeda; gunakan Least Connections jika waktu proses tiap permintaan bervariasi 10× lipat (misalnya 10 ms vs. 500 ms).</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan Server A dan B tiap berkapasitas 100 koneksi. Dengan Round Robin murni, jika 50% permintaan adalah unduhan laporan lambat (2 detik) dan kebetulan masuk ke Server A secara bergantian dengan cepat, antrean Server A menumpuk 40 koneksi aktif sementara Server B hanya 5. Least Connections langsung mengirim permintaan baru ke Server B (5 koneksi). Latihan: Bandingkan risiko ketimpangan beban antara Round Robin dan Least Connections saat 10% kueri mengakses laporan analitik berat.</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: logika pemilihan backend di Load Balancer; consistent hashing secara mendalam dibahas di Bab 6.B.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 3.C, Bab 17.D. Sumber: Roberto Vitillo, Understanding Distributed Systems (2022) §1.3, §4; Alex Xu, System Design Interview Vol. 1 (2020) §1.</p>
<h4>Kesalahan umum</h4>
<p>Mengaktifkan Sticky Session berbasis cookie pada layanan stateless.</p>
</details>
<details>
<summary><h3>E. Penanganan Kegagalan Load Balancer (Active-Passive, Active-Active, &amp; Graceful Shutdown)</h3></summary>
<p><strong>Catatan:</strong> Menghilangkan Load Balancer sebagai titik kegagalan tunggal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang redundansi Load Balancer (Active-Passive vs. Active-Active) dan mekanisme penghentian anggun (graceful shutdown).</p>
<h4>Poin bahasan</h4>
<ul><li>Mengapa satu unit Load Balancer tetap merupakan Single Point of Failure (SPOF)</li><li>Active-Passive dengan Virtual IP (VRRP/Keepalived) dan heartbeat gagal-ambil-alih</li><li>Active-Active multi-node di belakang DNS Round Robin atau BGP ECMP (Equal-Cost Multi-Path)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Connection Draining (Graceful Shutdown) ialah proses mengeluarkan node dari rotasi aktif Load Balancer sambil memberi tenggat waktu (drain timeout) agar permintaan yang sudah terlanjur masuk selesai dengan aman.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Atur heartbeat interval T_hb (misal 1 detik) dengan ambang gagal k = 3 kali, sehingga deteksi kegagalan failover Active-Passive terjadalam T_failover = k × T_hb = 3 detik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dalam skenario Active-Active dengan 4 node Load Balancer berkapasitas tiap 100.000 RPS (total 400.000 RPS), beban normal 240.000 RPS terbagi 60.000 RPS per node (utilitas 60%). Jika 1 node mati mendadak, 3 node tersisa menanggung 240.000 / 3 = 80.000 RPS per node (utilitas 80%), tetap aman di bawah batas 100% tanpa downtime. Latihan: Apa yang terjadi pada koneksi WebSocket berdurasi panjang ketika batas waktu drain timeout ditetapkan terlalu singkat (misal 5 detik)?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: arsitektur redundansi lapisan penyeimbang beban; konfigurasi kernel Linux keepalived tidak ditulis rinci.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 3, Bab 4. Sumber: Alex Xu, System Design Interview Vol. 1 (2020) §1; Roberto Vitillo, Understanding Distributed Systems (2022) §7.</p>
<h4>Kesalahan umum</h4>
<p>Mematikan proses server aplikasi secara paksa (SIGKILL) saat deployment.</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Strategi Caching Terdistribusi &amp; Manajemen Eviksi</h2></summary>
<p><strong>Catatan:</strong> Memangkas latensi baca hingga orde sub-milidetik dan melindungi basis data dari lonjakan beban menggunakan pola cache yang tepat.</p>
<details>
<summary><h3>A. Hierarki Cache (Client, CDN, Application/Redis, Database Buffer) &amp; Cache Hit Ratio</h3></summary>
<p><strong>Catatan:</strong> Memahami lapisan penyimpanan sementara dari peramban hingga buffer pool basis data beserta dampaknya terhadap latensi rata-rata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung kontribusi Cache Hit Ratio terhadap latensi efektif sistem berlapis.</p>
<h4>Poin bahasan</h4>
<ul><li>Empat lapisan utama: Client/Browser Cache, CDN Edge Cache, Distributed In-Memory Cache (Redis/Memcached), dan DB Buffer Pool</li><li>Metrik kunci: Cache Hit Ratio = Hit / (Hit + Miss)</li><li>Pengaruh latensi gabungan: T_efektif = h · T_hit + (1 - h) · (T_hit + T_db)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Cache Hit Ratio (h) ialah proporsi permintaan baca yang berhasil dilayani langsung dari memori cepat tanpa mengakses penyimpanan cakram atau basis data utama.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan rumus latensi rata-rata efektif: T_efektif = h · T_cache + (1 - h) · (T_cache + T_db). Untuk menurunkan beban basis data 10× lipat, dibutuhkan h ≥ 90%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan T_cache = 1 ms (Redis) dan T_db = 40 ms (PostgreSQL). Pada h = 95%, T_efektif = 0,95(1) + 0,05(41) = 0,95 + 2,05 = 3,0 ms, dan hanya 5% dari 20.000 QPS = 1.000 QPS yang menyentuh basis data. Jika h turun ke 60%, beban basis data melonjak 8× lipat menjadi 8.000 QPS dan T_efektif naik ke 17,0 ms. Latihan: Hitung T_efektif jika T_cache = 0,8 ms, T_db = 25 ms, dan Cache Hit Ratio meningkat dari 80% menjadi 98%.</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: hierarki cache di tingkat sistem aplikasi; manajemen cache L1/L2 CPU perangkat keras tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 12, Bab 13. Sumber: Alex Xu, System Design Interview Vol. 1 (2020) §1, §6; Roberto Vitillo, Understanding Distributed Systems (2022) §1.3.</p>
<h4>Kesalahan umum</h4>
<p>Menaruh cache pada data yang dibaca tepat satu kali (one-time access) sehingga kapasitas RAM terbuang dan hit ratio anjlok.</p>
</details>
<details>
<summary><h3>B. Pola Baca &amp; Tulis Cache (Cache-Aside, Read-Through, Write-Through, Write-Back)</h3></summary>
<p><strong>Catatan:</strong> Memilih mekanisme sinkronisasi antara aplikasi, cache, dan basis data berdasarkan toleransi latensi tulis dan kehilangan data.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan empat pola baca/tulis cache serta menganalisis risiko inkonsistensi dan kehilangan data masing-masing.</p>
<h4>Poin bahasan</h4>
<ul><li>Cache-Aside (Lazy Loading): aplikasi memeriksa cache dulu; jika miss, baca DB lalu isi cache</li><li>Read-Through &amp; Write-Through: lapisan cache mengelola pembacaan/penulisan sinkron ke DB</li><li>Write-Back (Write-Behind): tulis cepat ke cache lalu flush ke DB asinkron per batch</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Cache-Aside ialah pola di mana kode aplikasi mengorkestrasi cache eksplisit sebagai penyimpan sampingan, sedangkan Write-Back menunda penulisan ke basis data permanen asinkron demi throughput tulis maksimal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dalam pola Cache-Aside saat pembaruan data, jalankan urutan: (1) tulis ke basis data utama, lalu (2) hapus (DEL) kunci di cache, bukan memperbarui nilai cache bersamaan untuk mencegah race condition.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Write-Through dengan T_cache = 1 ms dan T_db = 15 ms, setiap operasi tulis membutuhkan 1 + 15 = 16 ms (maksimal 62,5 tulis/detik per thread sinkron). Dengan Write-Back, aplikasi selesai dalam 1 ms lalu menggabungkan 100 pembaruan penghitung view video menjadi 1 kali UPDATE ke DB setiap 5 detik, memangkas Write IOPS sebesar 99%, namun berisiko kehilangan data 5 detik terakhir jika node cache mati mendadak. Latihan: Jelaskan skenario race condition ketika dua permintaan tulis paralel menimpa cache alih-alih menghapusnya.</p>
<h4>Batas Cakupan</h4>
<p>Fokus: pola integrasi aplikasi-cache-basis data; internal engine InnoDB Buffer Pool tidak dirinci.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 10.D, Bab 14.E. Sumber: Alex Xu, System Design Interview Vol. 1 (2020) §1; Martin Kleppmann, Designing Data-Intensive Applications (2017) §3.</p>
<h4>Kesalahan umum</h4>
<p>Memakai Write-Back untuk data saldo dompet digital atau transaksi pembayaran.</p>
</details>
<details>
<summary><h3>C. Kebijakan Eviksi Memori: LRU, LFU, &amp; Desain Struktur Data O(1) di Baliknya</h3></summary>
<p><strong>Catatan:</strong> Memilih algoritma pengusiran entri saat kapasitas RAM cache penuh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan perilaku LRU dan LFU serta menjelaskan mekanisme pencapaian kompleksitas waktu O(1).</p>
<h4>Poin bahasan</h4>
<ul><li>LRU (Least Recently Used): mengusir kunci yang paling lama tidak diakses</li><li>LFU: mengusir kunci dengan frekuensi akses terendah</li><li>Masalah scan pollution pada LRU saat terjadi pembacaan massal satu kali</li><li>FIFO dan Random Replacement serta variasi aproksimasi Redis (sampled LRU/LFU)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Kebijakan Eviksi (Eviction Policy) ialah aturan deterministik yang menentukan entri mana yang harus dihapus dari memori cache ketika ukuran data mencapai batas maksimal RAM.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan kombinasi Hash Map (kunci → pointer simpul) dan Doubly Linked List untuk LRU O(1), serta tambahkan peta frekuensi (frekuensi → Doubly Linked List simpul) dengan pelacak min_freq untuk LFU O(1).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah cache berkapasitas 3 slot menerima urutan akses: A, B, C, A, D. Pada LRU, urutan dari terbaru ke terlama sebelum D masuk ialah [A, C, B], sehingga B diusir saat D masuk dan isi menjadi [D, A, C]. Jika sebelumnya ada lonjakan baca satu kali untuk 3 item baru X, Y, Z, LRU murni akan mengusir item panas A, sedangkan LFU mempertahankan A karena frekuensi akses A jauh lebih tinggi. Latihan: Telusuri isi cache berkapasitas 3 slot memakai LFU untuk urutan akses: K1, K1, K2, K3, K4 (asumsi tie-breaker LRU).</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: strategi eviksi pada sistem caching terdistribusi; kode lengkap struktur data dibahas di Buku 22–25.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 4.D–4.E, Bab 13. Sumber: Alex Xu, System Design Interview Vol. 1 (2020) §1, §6; Martin Kleppmann, Designing Data-Intensive Applications (2017) §3.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan cache tanpa batas maxmemory dan tanpa kebijakan eviksi sehingga proses Redis mati oleh Out-Of-Memory (OOM) killer.</p>
</details>
<details>
<summary><h3>D. Tiga Bencana Cache: Cache Stampede (Thundering Herd), Cache Penetration (Bloom Filter), &amp; Cache Avalanche</h3></summary>
<p><strong>Catatan:</strong> Mencegah keruntuhan basis data secara mendadak akibat ribuan miss serentak atau permintaan kunci fiktif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mendiagnosis serta merancang mitigasi teknis untuk Cache Stampede, Cache Penetration, dan Cache Avalanche.</p>
<h4>Poin bahasan</h4>
<ul><li>Cache Stampede (Thundering Herd): satu kunci sangat populer kedaluwarsa, ribuan thread serentak menghantam DB</li><li>Mitigasi Stampede: Mutex/Singleflight (hanya 1 permintaan ke DB) atau Probabilistic Early Expiration</li><li>Cache Penetration: kueri berulang untuk ID yang tidak ada di cache maupun DB</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Cache Stampede ialah lonjakan konkurensi ke basis data akibat satu entri panas kedaluwarsa bersamaan dengan ribuan permintaan masuk; Cache Penetration ialah penembusan kueri data fiktif langsung ke basis data; Cache Avalanche ialah kedaluwarsa massal serentak.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tambahkan random jitter pada TTL: TTL_akhir = TTL_dasar + random(0, ΔT), misalnya 3.600 + rand(0, 300) detik, serta pasang Singleflight/mutex per kunci saat miss.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika 10.000 QPS mengakses profil artis yang di-cache dengan TTL tetap 3.600 detik, tepat saat kedaluwarsa ke-10.000 thread mengalami miss dalam jendela 50 ms dan serentak mengirim 10.000 kueri ke PostgreSQL (kapasitas maksimal 2.000 QPS) hingga DB lumpuh. Dengan Singleflight, 1 thread mengambil data dari DB (50 ms) sementara 9.999 thread menunggu hasil yang sama; beban DB turun dari 10.000 kueri menjadi 1 kueri. Latihan: Hitung jumlah kueri ke DB jika 50.000 kunci dimuat ulang serentak setiap pukul 00.00 tanpa jitter vs. dengan jitter acak merata selama 600 detik.</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: pola mitigasi kegagalan cache pada sistem produksi; penurunan rumus probabilitas false positive Bloom Filter secara formal dibahas di buku struktur data.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 10.E, Bab 18.E. Sumber: Roberto Vitillo, Understanding Distributed Systems (2022) §1.4; Alex Xu, System Design Interview Vol. 1 (2020) §1.</p>
<h4>Kesalahan umum</h4>
<p>Menetapkan TTL identik (misal tepat 1 jam) pada seluruh batch data saat pemanasan cache (cache warming) tanpa menambahkan jitter.</p>
</details>
<details>
<summary><h3>E. Masalah Hot Key pada Redis Klaster &amp; Strategi Replikasi/Sharding Kunci Lokal</h3></summary>
<p><strong>Catatan:</strong> Mengatasi satu simpul Redis yang mencapai 100% CPU akibat satu kunci selebritas meskipun total kapasitas klaster masih longgar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mendeteksi ketimpangan trafik Hot Key pada klaster terpartisi dan menerapkan replikasi kunci atau cache in-process lokal.</p>
<h4>Poin bahasan</h4>
<ul><li>Mengapa Consistent Hashing tidak menyelesaikan masalah Hot Key tunggal (seluruh permintaan tetap menuju 1 shard)</li><li>Strategi 1 — Local In-Memory Cache di server aplikasi (TTL sangat singkat 1–5 detik) untuk meredam puncak baca</li><li>Strategi 2 — Key Splitting / Salting: memecah kunci hot_item menjadi hot_item#0 s.d. hot_item#k-1 di beberapa shard Redis</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Hot Key ialah satu kunci tunggal dalam klaster cache terpartisi yang menerima porsi lalu lintas jauh melampaui kapasitas I/O atau CPU tunggal dari simpul Redis pemiliknya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pecah beban kunci panas ke k replika kunci: Shard_pilih = hash(kunci + '#' + random(0, k-1)), sehingga beban per shard turun menjadi QPS_hot / k.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan klaster terdiri atas 10 node Redis yang tiap sanggup melayani 80.000 QPS (total kapasitas klaster 800.000 QPS). Jika berita viral menyebabkan 240.000 QPS membaca satu kunci news:991, node pemilik news:991 menerima 240.000 QPS (300% beban!) dan gagal, sementara 9 node lain menganggur. Dengan memecah menjadi 6 salinan berimbuhan (#0 s.d. #5), tiap salinan hanya menanggung 40.000 QPS (50% kapasitas). Latihan: Bandingkan trade-off kesegaran data antara Local In-Memory Cache (TTL 2 detik) vs. Key Splitting ke 8 shard Redis.</p>
<h4>Batas Cakupan</h4>
<p>Fokus: penanganan Hot Key pada lapisan cache memori; penanganan Hotspot pada penyimpanan permanen dibahas di Bab 6.C.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 5, Bab 6. Sumber: Alex Xu, System Design Interview Vol. 1 (2020) §5, §6; Martin Kleppmann, Designing Data-Intensive Applications (2017) §6.</p>
<h4>Kesalahan umum</h4>
<p>Menambah jumlah node Redis klaster dari 10 menjadi 50 untuk mengatasi Hot Key tunggal tanpa mengubah skema penamaan kunci.</p>
</details>
</details>
<details>
<summary><h2>Bab 5: Replikasi Basis Data &amp; Skalabilitas Baca-Tulis</h2></summary>
<p><strong>Catatan:</strong> Menyalin data ke banyak mesin secara aman untuk meningkatkan throughput baca dan ketahanan bencana.</p>
<details>
<summary><h3>A. Replikasi Pemimpin Tunggal (Single-Leader): Sinkron vs. Asinkron &amp; Replication Lag</h3></summary>
<p><strong>Catatan:</strong> Memisahkan jalur tulis ke satu simpul utama dan menyebarkan trafik baca ke banyak pengikut (followers).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan replikasi sinkron, semi-sinkron, dan asinkron.</p>
<h4>Poin bahasan</h4>
<ul><li>Arsitektur Single-Leader (Primary-Replica): semua operasi tulis wajib melalui Leader</li><li>Replikasi Sinkron: Leader menunggu konfirmasi tulis dari Follower sebelum membalas klien</li><li>Replikasi Asinkron &amp; Semi-Sinkron: asinkron membalas klien seketika (risiko hilang data), sedangkan semi-sinkron menunggu minimal 1 Follower</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Replication Lag ialah selisih waktu antara selesainya suatu transaksi tulis pada simpul Leader hingga perubahan tersebut diterapkan penuh pada simpul Follower.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dalam topologi 1 Leader + k Follower asinkron, kapasitas baca total ialah (k + 1) × QPS_baca_mesin, sedangkan kapasitas tulis tetap dibatasi oleh 1 × QPS_tulis_mesin.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika 1 mesin PostgreSQL menangani 3.000 QPS baca dan 1.000 QPS tulis, sistem yang menerima 18.000 QPS baca dan 800 QPS tulis dapat ditangani oleh 1 Leader + 6 Follower (total 7 node × 3.000 = 21.000 QPS baca). Apabila replikasi dibuat sinkron penuh lintas benua dengan RTT 120 ms, setiap transaksi tulis terhambat minimal 120 ms. Latihan: Mengapa sistem produksi umumnya memilih mode semi-sinkron daripada sinkron penuh ke seluruh 5 Follower?</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: replikasi Single-Leader di tingkat sistem basis data; konfigurasi pg_hba atau MySQL replication slot tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 5.B, Bab 8. Sumber: Martin Kleppmann, Designing Data-Intensive Applications (2017) §5; Roberto Vitillo, Understanding Distributed Systems (2022) §10.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap penambahan 10 Follower dapat menggandakan kapasitas operasi TULIS (Write QPS) pada arsitektur Single-Leader.</p>
</details>
<details>
<summary><h3>B. Anomali Replication Lag: Read-Your-Writes, Monotonic Reads, &amp; Consistent Prefix Reads</h3></summary>
<p><strong>Catatan:</strong> Mencegah pengguna kebingungan melihat datanya sendiri menghilang atau komentar muncul sebelum pertanyaan induknya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengidentifikasi tiga anomali utama akibat lag replikasi asinkron dan merancang solusi mitigasi praktis.</p>
<h4>Poin bahasan</h4>
<ul><li>Read-Your-Writes Consistency: pengguna baru saja memperbarui profil/komentar namun saat me-refresh melihat data lama dari Follower</li><li>Monotonic Reads: pengguna melakukan refresh berulang kali dan melihat waktu seolah mundur</li><li>Consistent Prefix Reads: pengamat membaca balasan sebelum pertanyaan akibat urutan kausal antar-partisi berbeda</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Read-Your-Writes ialah jaminan konsistensi bahwa setelah seorang pengguna memodifikasi suatu data, setiap pembacaan berikutnya oleh pengguna yang sama pasti melihat pembaruan tersebut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menjamin Read-Your-Writes tanpa membebani Leader, arahkan pembacaan profil pribadi ke Leader hanya dalam jendela waktu Δt_lag (misalnya 5 detik setelah tulis terakhir) atau sertakan nomor urut log (LSN) klien ke Follower.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan Follower A tertinggal 50 ms dan Follower B tertinggal 2.500 ms. Jika pengguna mengirim komentar pada t = 0 dan me-refresh pada t = 300 ms ke Follower A (sudah sinkron), ia melihat komentarnya; pada t = 600 ms Load Balancer mengarahkan refresh kedua ke Follower B (belum sinkron), sehingga komentarnya lenyap. Mengarahkan pengguna ke hash(user_id) % num_replicas menjamin Monotonic Reads. Latihan: Berikan contoh skenario nyata pelanggaran Consistent Prefix Reads pada sistem tanya-jawab atau siaran skor pertandingan.</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: konsistensi sisi klien akibat lag asinkron; model konsistensi terdistribusi formal dibahas di Bab 8.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 13, Bab 14. Sumber: Martin Kleppmann, Designing Data-Intensive Applications (2017) §5; Maarten van Steen &amp; Andrew S. Tanenbaum, Distributed Systems (2023) §7.3.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan algoritma Round Robin murni untuk merutekan kueri baca pengguna ke sekumpulan replika yang memiliki lag tidak seragam.</p>
</details>
<details>
<summary><h3>C. Replikasi Multi-Pemimpin (Multi-Leader) untuk Multi-Pusat Data &amp; Resolusi Konflik</h3></summary>
<p><strong>Catatan:</strong> Mengizinkan penulisan lokal berlatensi rendah di beberapa benua.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menganalisis kapan Multi-Leader layak digunakan serta membandingkan teknik resolusi konflik tulis.</p>
<h4>Poin bahasan</h4>
<ul><li>Keunggulan Multi-Leader: latensi tulis lokal rendah lintas wilayah dan ketahanan bila satu pusat data terputus</li><li>Kelemahan utama: konflik tulis bersamaan (concurrent writes) pada rekaman yang sama di dua pemimpin berbeda</li><li>Teknik resolusi konflik: Last-Write-Wins, penentuan prioritas ID replika, penggabungan saat baca, atau CRDT</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Replikasi Multi-Leader ialah arsitektur di mana lebih dari satu simpul diizinkan menerima operasi tulis independen dan saling bertukar log perubahan asinkron.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hindari Last-Write-Wins berbasis jam fisik bila kehilangan suntingan tidak dapat diterima; gunakan Version Vector atau tipe data CRDT untuk menggabungkan pembaruan deterministik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pengguna di Jakarta menulis judul dokumen 'Laporan Q1' pada t = 10:00:01.050 (jam Jakarta lebih cepat 100 ms), sedangkan pengguna di Tokyo menulis 'Laporan Keuangan' pada waktu nyata t = 10:00:01.100 (jam lokal tercatat 10:00:01.000). Dengan LWW naif berbasis timestamp lokal, suntingan Tokyo yang lebih baru fisik justru kalah dan hilang diam-diam karena jamnya tertinggal. Latihan: Mengapa topologi replikasi Ring dan Star memiliki titik kegagalan tunggal pada salah satu simpul perantara?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: arsitektur Multi-Leader lintas pusat data; matematis CRDT dibahas terpisah di Bab 8.E.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 17.E. Sumber: Martin Kleppmann, Designing Data-Intensive Applications (2017) §5; Roberto Vitillo, Understanding Distributed Systems (2022) §10–§11.</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan arsitektur Multi-Leader dalam satu pusat data tunggal yang sama tanpa kebutuhan latensi lintas wilayah.</p>
</details>
<details>
<summary><h3>D. Replikasi Tanpa Pemimpin (Leaderless / Gaya Dynamo): Kuorum W + R &gt; N &amp; Sloppy Quorum</h3></summary>
<p><strong>Catatan:</strong> Menghilangkan ketergantungan pada satu Leader.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung konfigurasi kuorum (N, W, R) untuk menjamin pembacaan data terbaru.</p>
<h4>Poin bahasan</h4>
<ul><li>Arsitektur Leaderless: klien atau koordinator mengirim tulis dan baca ke beberapa replika paralel</li><li>Syarat Kuorum Ketat (Strict Quorum): W + R &gt; N menjamin irisan replika tulis dan baca, sementara Sloppy Quorum menjaga ketersediaan saat partisi</li><li>Penyetelan kinerja: Write-Heavy (W=1, R=N) vs. Read-Heavy (W=N, R=1) vs. Seimbang (N=3, W=2, R=2)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Kuorum Baca/Tulis ialah syarat matematis W + R &gt; N, dengan N total replika data, W jumlah replika yang harus mengonfirmasi tulis, dan R jumlah replika yang harus ditanya saat baca.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pilih W + R &gt; N untuk menjamin setidaknya satu simpul dalam himpunan R memiliki versi data terbaru dari operasi tulis W terakhir.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan N = 5 replika, jika kita menetapkan W = 3 dan R = 3, maka W + R = 6 &gt; 5, sehingga irisan antara 3 simpul tulis dan 3 simpul baca minimal berisi 1 simpul terbaru. Jika kita menurunkan ke W = 2 dan R = 2 (W + R = 4 ≤ 5), dua simpul baca bisa saja kebetulan seluruhnya berasal dari 3 simpul yang belum menerima pembaruan terakhir. Latihan: Tentukan kombinasi (N, W, R) untuk sistem dengan N = 3 replika yang mampu mentoleransi matinya 1 simpul pada operasi baca maupun tulis.</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: prinsip kuorum gaya Dynamo; keterbatasan kuorum terhadap Linearizability dibahas di Bab 8.C.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 12.C–12.D. Sumber: Martin Kleppmann, Designing Data-Intensive Applications (2017) §5; Roberto Vitillo, Understanding Distributed Systems (2022) §11.3.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap W + R &gt; N pada sistem Leaderless otomatis menjamin konsistensi kuat Linearizable tanpa memperhitungkan tulis bersamaan atau kegagalan parsial.</p>
</details>
<details>
<summary><h3>E. Mekanisme Pemulihan Replika: Read Repair, Anti-Entropy (Merkle Tree), &amp; Failover</h3></summary>
<p><strong>Catatan:</strong> Memastikan replika yang sempat mati atau tertinggal kembali sinkron.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan kerja Read Repair, Merkle Tree pada Anti-Entropy, dan risiko Split-Brain saat Failover otomatis.</p>
<h4>Poin bahasan</h4>
<ul><li>Read Repair: saat kueri baca menemukan replika dengan versi usang, klien/koordinator menulis balik versi terbaru ke replika tersebut</li><li>Anti-Entropy di latar belakang menggunakan Merkle Tree (pohon hash) untuk mendeteksi blok kunci yang berbeda di O(log N)</li><li>Proses Failover pada Single-Leader: deteksi timeout, pemilihan Leader baru, dan rekonfigurasi perutean klien</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Merkle Tree ialah struktur pohon biner ber-hash hierarkis di mana tiap simpul daun memuat hash dari rentang kunci tertentu dan simpul induk memuat hash dari gabungan anak-anaknya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menyinkronkan dua replika berisi M blok data yang hanya berbeda di d blok, Merkle Tree cukup bertukar O(d · log2(M)) hash alih-alih mentransfer seluruh M blok data.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dua replika tiap menyimpan 1 juta kunci yang dibagi menjadi 1.024 bucket (kedalaman pohon 10). Jika hanya 1 kunci yang berbeda akibat downtime singkat, kedua replika cukup membandingkan 1 root hash, lalu 2 anak, dan seterusnya hingga kedalaman 10 (total ~20 hash berukuran &lt; 1 KB) untuk menemukan tepat 1 bucket dari 1.024 bucket yang perlu dikirim ulang (~0,1% data). Latihan: Mengapa Read Repair saja tidak cukup untuk menyinkronkan data dingin (cold data) yang jarang dibaca?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: sinkronisasi replika dan failover tingkat sistem; mekanisme protokol konsensus Raft dibahas di Bab 9.D.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 5.D, Bab 12.D. Sumber: Martin Kleppmann, Designing Data-Intensive Applications (2017) §5; Alex Xu, System Design Interview Vol. 1 (2020) §6.</p>
<h4>Kesalahan umum</h4>
<p>Menetapkan timeout deteksi kegagalan Leader terlalu singkat (misal 500 ms).</p>
</details>
</details>
<details>
<summary><h2>Bab 6: Partisi Data (Sharding) &amp; Consistent Hashing</h2></summary>
<p><strong>Catatan:</strong> Memecah basis data berukuran ratusan terabita ke puluhan atau ratusan mesin merata dan dapat diperbesar.</p>
<details>
<summary><h3>A. Partisi Rentang Kunci (Range-Based) vs. Partisi Hash (Hash-Based Sharding)</h3></summary>
<p><strong>Catatan:</strong> Memilih cara memetakan setiap rekaman data ke shard fisik berdasarkan pola kueri rentang vs. keseragaman beban tulis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan kelebihan dan kelemahan Range-Based Sharding dan Hash-Based Sharding.</p>
<h4>Poin bahasan</h4>
<ul><li>Range-Based Sharding: membagi data berdasarkan interval berurutan</li><li>Keunggulan Range: kueri rentang sangat efisien dalam satu shard</li><li>Kelemahan Range: sangat rentan hotspot temporal</li><li>Hash-Based Sharding: menggunakan fungsi hash seragam (MurmurHash/MD5) modulo N shard agar tulis tersebar rata</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Partisi (Sharding) ialah pembagian horizontal himpunan data besar menjadi himpunan bagian saling lepas (shard) yang disimpan pada simpul basis data terpisah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada Hash-Based Sharding sederhana: shard_id = hash(partition_key) mod N; pada Range-Based Sharding, batas rentang disimpan dalam tabel metadata terpisah agar dapat disesuaikan dinamis.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah sistem IoT menerima 50.000 tulis/detik dengan kunci partisi berupa timestamp harian di 10 shard menggunakan Range-Based Sharding. Seluruh 50.000 tulis/detik hari ini menumpuk di 1 shard aktif (100% beban), sedangkan 9 shard lama menganggur (0% beban). Mengubah kunci partisi menjadi hash(device_id) menyebar beban rata menjadi 5.000 tulis/detik per shard. Latihan: Kapan Range-Based Sharding tetap menjadi pilihan terbaik meskipun berisiko menimbulkan hotspot?</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: pemetaan logis partisi; penghindaran perpindahan massal saat N berubah dibahas di Bab 6.B.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 7, Bab 12–16. Sumber: Martin Kleppmann, Designing Data-Intensive Applications (2017) §6; Alex Xu, System Design Interview Vol. 1 (2020) §1, §5.</p>
<h4>Kesalahan umum</h4>
<p>Memakai fungsi modulo hash(key) mod N pada klaster dinamis sehingga penambahan 1 server memindahkan hampir 100% kunci.</p>
</details>
<details>
<summary><h3>B. Consistent Hashing Klasik &amp; Virtual Nodes untuk Keseimbangan Beban</h3></summary>
<p><strong>Catatan:</strong> Meminimalkan jumlah kunci yang berpindah saat simpul klaster bertambah atau berkurang menggunakan cincin hash.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung fraksi perpindahan kunci pada Consistent Hashing.</p>
<h4>Poin bahasan</h4>
<ul><li>Cincin Hash (Hash Ring) berentang [0, 2^32 - 1]: server dan kunci dipetakan ke cincin dengan fungsi hash sama</li><li>Aturan penempatan: kunci disimpan pada server pertama yang ditemui searah jarum jam</li><li>Masalah Consistent Hashing dasar: dengan sedikit server fisik, pembagian busur cincin sangat timpang (non-uniform)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Consistent Hashing ialah teknik pemetaan kunci ke simpul pada ruang hash melingkar sehingga penambahan atau penghapusan 1 simpul dari N simpul rata-rata hanya memindahkan K / N kunci.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Saat menambah 1 node ke klaster berisi N node dengan total K kunci, perpindahan rata-rata hanya K / (N + 1). Dengan v virtual nodes per server fisik, standar deviasi distribusi kunci berkurang sebanding dengan 1 / √v.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada klaster dengan 10 juta kunci dan N = 4 server, menggunakan hash(key) mod 4 lalu menambah menjadi 5 server memindahkan sekitar 4/5 = 80% kunci (8 juta kunci). Dengan Consistent Hashing, penambahan 1 server hanya memindahkan 10.000.000 / 5 = 2.000.000 kunci (20%). Menetapkan v = 200 virtual nodes per server menekan selisih beban antar-server dari &gt;30% menjadi di bawah 5%. Latihan: Hitung persentase kunci yang berpindah ketika 1 dari 10 node server mati mendadak pada skema Consistent Hashing.</p>
<h4>Batas Cakupan</h4>
<p>Fokus: algoritma cincin hash dan vnodes untuk partisi sistem; struktur TreeMap di memori tidak ditulis rinci.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 12.C, Bab 4. Sumber: Alex Xu, System Design Interview Vol. 1 (2020) §5; Martin Kleppmann, Designing Data-Intensive Applications (2017) §6.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan jumlah virtual nodes terlalu kecil (v = 1 hingga 5) sehingga sebagian server menanggung 3× lebih banyak data daripada yang lain.</p>
</details>
<details>
<summary><h3>C. Masalah Hotspot / Celebrity Problem &amp; Teknik Salting pada Kunci Partisi</h3></summary>
<p><strong>Catatan:</strong> Melindungi shard basis data agar tidak lumpuh akibat satu pengguna populer dengan puluhan juta pengikut atau komentar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang teknik Partition Key Salting untuk menyebar rekaman selebritas ke beberapa shard sekaligus.</p>
<h4>Poin bahasan</h4>
<ul><li>Mengapa sharding berdasarkan user_id gagal saat satu akun selebritas menerima 50% trafik baca/tulis</li><li>Teknik Salting (Compound Key): menambahkan akhiran acak [0, S-1] pada kunci selebritas tertentu saja</li><li>Konsekuensi pada operasi baca: aplikasi harus melakukan fan-out baca ke seluruh S partisi lalu menggabungkan hasil</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Partition Key Salting ialah teknik memodifikasi kunci partisi entitas sangat populer dengan menambahkan imbuhan bilangan kecil (salt) agar datanya terpecah ke beberapa shard terpisah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk entitas populer dengan faktor salt S, tulis diarahkan ke key + '#' + rand(0, S-1), sedangkan baca melakukan Scatter-Gather ke S shard dengan biaya baca meningkat faktor S×.</p>
<h4>Contoh &amp; latihan</h4>
<p>Seorang selebritas menerima 40.000 komentar/detik pada satu unggahan (kapasitas tulis 1 shard hanya 5.000/detik). Dengan menambahkan salt S = 10 pada kunci partisi unggahan tersebut (post_123#0 hingga post_123#9), beban tulis terbagi rata menjadi 4.000 komentar/detik per shard. Saat menampilkan halaman komentar, sistem cukup membaca dari 10 shard tersebut secara paralel. Latihan: Apa trade-off utama jika kita menerapkan faktor salt S = 50 ke SEMUA pengguna seragam tanpa membedakan selebritas?</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: strategi salting pada lapisan penyimpanan data; pembagian hot key pada Redis Cache dibahas di Bab 4.E.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 13.A, Bab 14.B. Sumber: Martin Kleppmann, Designing Data-Intensive Applications (2017) §6; Alex Xu, System Design Interview Vol. 1 (2020) §11.</p>
<h4>Kesalahan umum</h4>
<p>Memakai fungsi hash murni tanpa salting untuk sistem media sosial lalu terkejut ketika satu shard tumbang saat akun populer mengunggah konten viral.</p>
</details>
<details>
<summary><h3>D. Indeks Sekunder Terdistribusi: Local Index (Scatter/Gather) vs. Global Index</h3></summary>
<p><strong>Catatan:</strong> Menjawab kueri berdasarkan kolom selain kunci partisi (misal mencari produk berdasarkan kategori atau warna) lintas banyak shard.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan arsitektur Local Secondary Index (Document-Partitioned) dan Global Secondary Index (Term-Partitioned).</p>
<h4>Poin bahasan</h4>
<ul><li>Local Index (Document-Partitioned): setiap shard memelihara indeks sekunder untuk datanya sendiri</li><li>Masalah Tail Latency pada Scatter-Gather: respons total menunggu shard paling lambat</li><li>Global Index (Term-Partitioned): indeks sekunder ikut dipartisi berdasarkan nilai atributnya ke shard indeks terpisah</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Local Secondary Index ialah indeks yang hanya mengindeks dokumen pada partisi yang sama, sedangkan Global Secondary Index ialah indeks terpisah yang dipartisi berdasarkan kata kunci indeks dan mencakup seluruh shard data.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada Local Index dengan M shard dan probabilitas 1 shard lambat (&gt;100 ms) sebesar p, probabilitas kueri Scatter-Gather lambat ialah 1 - (1 - p)^M.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan basis data memiliki M = 32 shard dan setiap shard memiliki peluang p = 0,02 (2%) mengalami latensi ekor &gt; 100 ms. Pada Local Index (Scatter-Gather ke 32 shard), peluang permintaan mengalami latensi &gt; 100 ms melonjak menjadi 1 - (0,98)^32 = 1 - 0,524 = 47,6%! Sebaliknya, Global Index hanya menghubungi 1 shard indeks (latensi lambat tetap 2%), namun pembaruan indeks umumnya dilakukan asinkron (eventual). Latihan: Hitung peluang latensi ekor jika jumlah shard ditingkatkan dari 32 menjadi 64 dengan p = 0,01 per shard.</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: trade-off indeks sekunder terdistribusi; struktur internal B-Tree dan Inverted Index dibahas di Bab 7.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 9.B. Sumber: Martin Kleppmann, Designing Data-Intensive Applications (2017) §6; Roberto Vitillo, Understanding Distributed Systems (2022) §10.</p>
<h4>Kesalahan umum</h4>
<p>Mendesain kueri SELECT * WHERE email = ... pada tabel yang di-shard berdasarkan user_id tanpa menyadari kueri tersebut memicu Scatter-Gather ke seluruh shard.</p>
</details>
<details>
<summary><h3>E. Strategi Rebalancing Partisi (Fixed Partitions, Dynamic Partitioning) &amp; Migrasi Tanpa Henti</h3></summary>
<p><strong>Catatan:</strong> Memindahkan data antar-shard saat klaster membesar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih strategi jumlah partisi tetap vs. partisi dinamis.</p>
<h4>Poin bahasan</h4>
<ul><li>Fixed Number of Partitions (misal 1.024 v-shards logis): jumlah partisi jauh lebih banyak dari node fisik, saat node baru masuk cukup pindahkan partisi utuh</li><li>Dynamic Partitioning: membelah partisi otomatis saat ukurannya melampaui ambang batas (misal 10 GB) seperti di HBase/CockroachDB</li><li>Pola Migrasi Tanpa Downtime (Dual-Write + Backfill): (1) tulis ganda ke lama dan baru, (2) salin historis (backfill), (3) verifikasi konsistensi, (4) alihkan baca ke baru</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Rebalancing Partisi ialah proses memindahkan kepemilikan sebagian partisi data dari satu simpul ke simpul lain agar beban penyimpanan dan komputasi kembali seimbang setelah perubahan topologi klaster.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dengan jumlah partisi tetap P jauh lebih besar daripada jumlah simpul fisik N (misal P = 1.024 dan N = 16, rata-rata 64 partisi/node), penambahan node ke-17 cukup memindahkan 1.024/17 ≈ 60 partisi utuh tanpa menghitung ulang fungsi hash kunci.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah layanan memiliki 16 server basis data yang menyimpan total 16 TB data dan ingin bermigrasi ke klaster baru berkapasitas 32 server tanpa downtime. Dengan pola Dual-Write, sistem menyalin 16 TB data historis di latar belakang berkecepatan 500 MB/s (selesai dalam 32.000 detik ≈ 8,9 jam) sambil tetap melayani 100% trafik produksi, lalu mengalihkan baca bertahap (canary 1%, 10%, 100%). Latihan: Mengapa langkah verifikasi checksum data wajib dijalankan setelah backfill selesai sebelum memutus penulisan ke klaster lama?</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: strategi rebalancing partisi dan migrasi langsung; protokol Raft untuk replikasi metadata klaster dibahas di Bab 9.D.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 6, Bab 7. Sumber: Martin Kleppmann, Designing Data-Intensive Applications (2017) §6; Alex Xu, System Design Interview Vol. 1 (2020) §5–§6.</p>
<h4>Kesalahan umum</h4>
<p>Menghentikan aplikasi selama berjam-jam (maintenance window) untuk memindahkan data antar-shard, atau langsung memutus klaster lama sebelum Dual-Write sinkron.</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Penyimpanan Data, Indeks Basis Data, &amp; Pemilihan SQL vs. NoSQL</h2></summary>
<p><strong>Catatan:</strong> Memilih mesin penyimpanan (B-Tree vs. LSM-Tree) dan paradigma basis data (relasional vs. NoSQL) berdasarkan profil beban I/O.</p>
<details>
<summary><h3>A. Mesin Penyimpanan: B-Tree (Berbasis Halaman) vs. LSM-Tree &amp; SSTable (Berbasis Log)</h3></summary>
<p><strong>Catatan:</strong> Memahami alasan di balik perbedaan kecepatan baca dan tulis antara PostgreSQL/MySQL (B-Tree) dengan Cassandra/RocksDB (LSM-Tree).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan struktur fisik, amplifikasi tulis (write amplification), dan kecepatan kueri titik/rentang antara B-Tree dan LSM-Tree.</p>
<h4>Poin bahasan</h4>
<ul><li>B-Tree: membagi cakram menjadi halaman berukuran tetap (4–16 KB) dan menimpa halaman di tempat (in-place update)</li><li>LSM-Tree (Log-Structured Merge-Tree): menulis berurutan ke Memtable (RAM) lalu di-flush menjadi SSTable (Sorted String Table) yang tak dapat diubah (immutable)</li><li>Trade-off utama: LSM-Tree unggul pada throughput tulis tinggi (I/O berurutan)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>LSM-Tree ialah struktur indeks berbasis log yang menggabungkan penyangga memori terurut (Memtable) dengan berkas cakram terurut tak dapat diubah (SSTable), sedangkan B-Tree ialah pohon seimbang berbasis halaman cakram berukuran tetap.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bandingkan kompleksitas baca titik: B-Tree membutuhkan O(log_B(N)) pembacaan halaman (biasanya 3–4 halaman untuk ratusan juta baris), sedangkan LSM-Tree terburuk memeriksa Memtable + hingga k level SSTable jika tanpa Bloom Filter.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan ukuran halaman B-Tree 8 KB dan faktor percabangan B = 500, pohon berkedalaman 4 level sanggup mengindeks hingga 500^3 × 500 ≈ 62,5 miliar kunci hanya dalam 4 lompatan. Namun saat menerima 30.000 tulis acak/detik, B-Tree harus menimpa halaman acak plus menulis WAL (write amplification tinggi), sedangkan LSM-Tree menampung tulis di Memtable lalu melakukan flush berurutan ke SSTable. Latihan: Mengapa sistem seperti Cassandra dan RocksDB lebih memilih LSM-Tree dibandingkan B-Tree untuk beban tulis masif?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: perbandingan arsitektur B-Tree vs. LSM-Tree di tingkat mesin penyimpanan; algoritma penyeimbangan simpul B+Tree detail dibahas di buku basis data.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 7.C–7.D, Bab 12.C. Sumber: Martin Kleppmann, Designing Data-Intensive Applications (2017) §3; Alex Xu, System Design Interview Vol. 1 (2020) §6.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan performa tulis acak B-Tree dengan tulis berurutan LSM-Tree pada beban kerja log atau telemetri berkecepatan tinggi.</p>
</details>
<details>
<summary><h3>B. Optimasi Tulis &amp; Baca: Write-Ahead Log (WAL), Bloom Filter, &amp; Compaction</h3></summary>
<p><strong>Catatan:</strong> Mengatasi kelemahan baca pada LSM-Tree dan menjaga integritas transaksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan peran WAL, penghematan I/O cakram oleh Bloom Filter, serta proses Compaction pada SSTable.</p>
<h4>Poin bahasan</h4>
<ul><li>Write-Ahead Log (WAL): setiap mutasi dicatat berurutan ke log cakram sebelum mengubah struktur memori/halaman</li><li>Bloom Filter di depan setiap SSTable: langsung menjawab 'pasti tidak ada'</li><li>Compaction di latar belakang: menggabungkan SSTable, membuang kunci usang (tombstone), dan menekan space amplification</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Bloom Filter ialah struktur data probabilistik ringkas berbasis larik m bit dan k fungsi hash yang menguji keanggotaan himpunan tanpa false negative, dengan peluang false positive terukur.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk n kunci dengan target peluang false positive p, ukuran memori bit optimal ialah m ≈ -n · ln(p) / (ln(2))^2, atau sekitar 9,6 bit per kunci untuk p = 1%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah node Cassandra memiliki 10 juta kunci tersebar di 10 berkas SSTable. Tanpa Bloom Filter, mencari kunci yang belum pernah ada memaksa 10 pembacaan cakram acak (10 × 150 µs = 1,5 ms). Dengan Bloom Filter berukuran 9,6 bit/kunci (~12 MB RAM total) pada p = 1%, rata-rata 99% SSTable dilewati di RAM sehingga pembacaan cakram turun menjadi 0,1 kali (99% lebih hemat I/O). Latihan: Hitung kebutuhan RAM Bloom Filter untuk 100 juta kunci jika target false positive p = 1% (~9,6 bit/kunci).</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: optimasi operasional mesin penyimpanan; penurunan kalkulus variasi untuk rumus m/n optimal tidak diturunkan.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 4.D, Bab 12.D. Sumber: Martin Kleppmann, Designing Data-Intensive Applications (2017) §3; Alex Xu, System Design Interview Vol. 1 (2020) §6.</p>
<h4>Kesalahan umum</h4>
<p>Mematikan fsync pada WAL untuk mengejar angka benchmark lalu kehilangan data transaksi terakhir saat server mati mendadak.</p>
</details>
<details>
<summary><h3>C. Taksonomi NoSQL: Key-Value, Wide-Column (Cassandra), Document, &amp; Graph</h3></summary>
<p><strong>Catatan:</strong> Memetakan empat keluarga besar basis data NoSQL.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih tipe basis data NoSQL yang paling sesuai dengan struktur data serta pola kueri aplikasi.</p>
<h4>Poin bahasan</h4>
<ul><li>Key-Value Store (Redis, DynamoDB): akses O(1) lewat kunci primer untuk sesi, cache, dan keranjang belanja</li><li>Wide-Column Store (Cassandra, HBase): tabel berbaris-kolom fleksibel (Partition Key + Clustering Key) untuk data deret waktu dan pesan</li><li>Document Store (MongoDB, Couchbase): objek JSON/BSON bersarang untuk katalog produk dengan skema beragam</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Wide-Column Store ialah basis data non-relasional yang menyimpan data dalam baris berpartisi dengan kolom dinamis terurut berdasarkan Clustering Key, dioptimalkan untuk tulis cepat dan baca rentang dalam satu partisi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada Wide-Column Store, rancang PRIMARY KEY ((partition_key), clustering_key) sehingga satu kueri baca hanya menyentuh tepat satu partisi berurutan tanpa JOIN.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada sistem obrolan berisi 100 miliar pesan, menyimpan pesan di Wide-Column dengan kunci partisi channel_id dan kunci klaster message_id DESC memungkinkan pembacaan 50 pesan terakhir sebuah kanal hanya dalam 1 pembacaan berurutan di satu shard (~2 ms), lebih cepat daripada kueri JOIN lintas tabel relasional raksasa. Latihan: Tentukan keluarga NoSQL paling tepat untuk: (1) katalog e-commerce dengan atribut beragam per kategori, (2) graf deteksi pencucian uang 4 hop.</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: karakteristik arsitektural empat keluarga NoSQL; kueri CQL/MongoQL/Cypher di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 14.C, Bab 16. Sumber: Martin Kleppmann, Designing Data-Intensive Applications (2017) §2; Alex Xu, System Design Interview Vol. 1 (2020) §1, §12.</p>
<h4>Kesalahan umum</h4>
<p>Memakai Document Store untuk data transaksi keuangan yang penuh relasi banyak-ke-banyak lalu terpaksa melakukan JOIN manual di kode aplikasi.</p>
</details>
<details>
<summary><h3>D. Perbandingan Sistematis SQL vs. NoSQL dalam Wawancara Perancangan Sistem</h3></summary>
<p><strong>Catatan:</strong> Menyajikan alasan teknis yang tajam saat memilih SQL atau NoSQL, bukan sekadar mengikuti tren.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan matriks keputusan pemilihan antara basis data SQL dan non-relasional (NoSQL).</p>
<h4>Poin bahasan</h4>
<ul><li>Kapan wajib SQL (PostgreSQL, MySQL): transaksi ACID ketat, integritas referensial, kueri ad-hoc kompleks, dan skema terstruktur</li><li>Kapan unggul NoSQL: skala tulis horizontal sangat masif (&gt;50.000 write/s), skema cepat berubah, data tak terstruktur, latensi baca P99 ketat via kunci tunggal</li><li>Mitos yang harus diluruskan: SQL modern juga dapat di-sharding (Vitess/Citus) dan NoSQL modern mendukung transaksi terbatas</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Polyglot Persistence ialah pola arsitektur yang memakai beberapa jenis mesin penyimpanan berbeda dalam satu sistem, menyesuaikan tiap layanan dengan model data dan jaminan konsistensi yang dibutuhkan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan tiga pertanyaan penentu di wawancara: (1) Apakah butuh transaksi ACID lintas baris? (2) Apakah skala tulis melampaui kapasitas 1 mesin? (3) Apakah pola akses bersifat relasional dinamis atau kunci-nilai statis?</p>
<h4>Contoh &amp; latihan</h4>
<p>Dalam sistem pemesanan hotel (Bab 16.A), tabel reservasi kamar (5.000 pemesanan/detik) wajib memakai SQL karena butuh transaksi ACID dan penguncian baris agar dua tamu tidak memesan kamar yang sama, sementara log aktivitas pencarian (500.000 event/detik) lebih hemat disimpan ke Cassandra/ClickHouse. Latihan: Jelaskan mengapa platform dompet digital tidak disarankan menyimpan saldo pengguna hanya di NoSQL eventual consistency.</p>
<h4>Batas Cakupan</h4>
<p>Fokus: kriteria pemilihan SQL vs. NoSQL untuk wawancara; administrasi klaster Kubernetes/cloud RDS di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 18.C, Bab 16. Sumber: Alex Xu, System Design Interview Vol. 1 (2020) §1; Martin Kleppmann, Designing Data-Intensive Applications (2017) §2, §7.</p>
<h4>Kesalahan umum</h4>
<p>Mengatakan 'Saya memilih NoSQL karena SQL tidak bisa di-scale' tanpa menjelaskan aspek partisi atau kebutuhan transaksi ACID.</p>
</details>
<details>
<summary><h3>E. Connection Pooling, Read/Write Splitting, &amp; Denormalisasi Terkendali</h3></summary>
<p><strong>Catatan:</strong> Meningkatkan throughput basis data SQL sebelum melakukan sharding fisik yang kompleks dan mahal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung batas koneksi basis data serta menerapkan Read/Write Splitting dan denormalisasi aman.</p>
<h4>Poin bahasan</h4>
<ul><li>Mengapa membuka koneksi TCP/TLS baru per permintaan menghabiskan memori RAM server DB (~5–10 MB per koneksi PostgreSQL)</li><li>Peran Connection Pooler (PgBouncer/ProxySQL): memultipleks ribuan koneksi aplikasi ke puluhan koneksi DB aktif</li><li>Read/Write Splitting: mengarahkan INSERT/UPDATE/DELETE ke Primary dan SELECT toleran-lag ke Read Replicas</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Connection Pooling ialah mekanisme memelihara sekumpulan koneksi basis data yang sudah terbuka dan dipakai ulang bersama oleh banyak utas aplikasi untuk menghindari overhead handshake dan alokasi proses.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Aturan praktis ukuran pool aktif DB per mesin: Koneksi_optimal ≈ (2 × Jumlah_Core_CPU) + Jumlah_Disk_Efektif (misalnya ~20–50 koneksi aktif per server DB, bukan 5.000).</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika 100 server aplikasi tiap membuka 50 koneksi langsung ke PostgreSQL (total 5.000 koneksi), RAM server DB habis 5.000 × 8 MB = 40 GB hanya untuk status koneksi dan context switching CPU meruntuhkan throughput. Memasang PgBouncer di mode transaction pooling memadatkan 5.000 koneksi aplikasi menjadi 40 koneksi aktif ke PostgreSQL, meningkatkan QPS efektif 3× lipat. Latihan: Apa risiko yang muncul jika transaksi aplikasi menggunakan prepared statement atau session variable pada transaction pooling?</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: teknik optimasi basis data di lapisan aplikasi dan proxy; tuning parameter kernel OS (sysctl) tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 1.D, Bab 6. Sumber: Martin Kleppmann, Designing Data-Intensive Applications (2017) §2–§3; Alex Xu, System Design Interview Vol. 1 (2020) §1.</p>
<h4>Kesalahan umum</h4>
<p>Menaikkan nilai max_connections basis data ke 10.000 sebagai respons atas galat 'too many connections'.</p>
</details>
</details>
<details>
<summary><h2>Bab 8: Teorema CAP, PACELC, &amp; Spektrum Model Konsistensi</h2></summary>
<p><strong>Catatan:</strong> Memahami batas teoretis dan pilihan desain nyata antara konsistensi, ketersediaan, dan latensi pada sistem terdistribusi.</p>
<details>
<summary><h3>A. Teorema CAP: Mengapa Partisi Jaringan (P) Memaksa Pilihan CP vs. AP</h3></summary>
<p><strong>Catatan:</strong> Meluruskan kesalahpahaman umum tentang Teorema CAP dan menjelaskan implikasinya saat jaringan antar-pusat data terputus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mendefinisikan C, A, dan P secara presisi serta menentukan kapan sistem harus memilih CP atau AP.</p>
<h4>Poin bahasan</h4>
<ul><li>Definisi tepat: Consistency, Availability, Partition Tolerance (sistem tetap berjalan meski pesan antar-node hilang/tertunda)</li><li>Mengapa 'CA' bukan pilihan realistis di sistem terdistribusi</li><li>Pilihan saat terjadi partisi (P): CP vs. AP</li><li>Peran Quorum Mayoritas (⌊N/2⌋ + 1) dalam sistem CP</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Teorema CAP (Brewer / Gilbert-Lynch) menyatakan bahwa dalam sistem penyimpan data terdistribusi yang mengalami partisi jaringan (P), tidak mungkin bersamaan menjamin konsistensi linearizable (C) dan ketersediaan 100% di seluruh simpul sehat (A).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada sistem CP berjumlah N simpul dengan kuorum mayoritas Q = ⌊N/2⌋ + 1, saat jaringan terpecah menjadi dua bagian berukuran N1 dan N2, maksimal hanya satu sisi yang memenuhi ≥ Q sehingga sisi lain wajib mengembalikan galat atau timeout.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah klaster 5 simpul (kuorum Q = 3) terbelah akibat putus kabel antara Zona A (3 simpul) dan Zona B (2 simpul). Dalam desain CP, permintaan ke Zona A sukses karena 3 ≥ 3, sedangkan permintaan ke Zona B ditolak (unavailable) agar tidak bercabang. Dalam desain AP, Zona B tetap menerima tulis namun kedua zona mengalami divergensi data yang harus direkonsiliasi saat kabel tersambung kembali. Latihan: Jika klaster berisi 4 simpul terbelah rata menjadi 2 vs. 2 saat partisi jaringan, berapa banyak sisi yang dapat melayani tulis pada sistem CP berbasis mayoritas (Q = 3)?</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: Teorema CAP di tingkat rekayasa sistem terdistribusi; bukti formal asinkron Gilbert &amp; Lynch tidak diturunkan.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 8.B. Sumber: Martin Kleppmann, Designing Data-Intensive Applications (2017) §9; Alex Xu, System Design Interview Vol. 1 (2020) §6.</p>
<h4>Kesalahan umum</h4>
<p>Mengatakan 'Basis data PostgreSQL tunggal saya adalah sistem CA yang kebal partisi' atau menganggap pilihan CP/AP berlaku permanen bahkan ketika jaringan sehat.</p>
</details>
<details>
<summary><h3>B. Teorema PACELC: Trade-off Latensi vs. Konsistensi Saat Jaringan Sehat</h3></summary>
<p><strong>Catatan:</strong> Mengatasi kelemahan CAP yang hanya berbicara saat partisi terjadi, padahal 99,9% waktu jaringan berjalan normal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengklasifikasikan basis data terdistribusi modern menggunakan kerangka PACELC (PC/EC, PA/EL, PA/EC).</p>
<h4>Poin bahasan</h4>
<ul><li>Keterbatasan Teorema CAP: tidak menjelaskan kompromi latensi vs. konsistensi ketika tidak ada partisi jaringan</li><li>Rumusan PACELC: jika terjadi Partisi (P), pilih Availability (A) atau Consistency (C)</li><li>Contoh PA/EL: utamakan ketersediaan saat partisi dan latensi rendah via replikasi asinkron saat sehat</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Teorema PACELC (Abadi, 2012) memperluas CAP dengan menyatakan bahwa jika ada partisi (P) sistem memilih antara A dan C, dan jika tidak ada partisi (E) sistem tetap harus memilih antara Latensi rendah (L) dan Konsistensi (C).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Saat jaringan sehat (kondisi E), jaminan konsistensi ketat (EC) membutuhkan koordinasi lintas pusat data minimal 1 RTT jaringan antar-wilayah, sedangkan latensi lokal (EL) cukup menulis ke 1 simpul lokal (&lt; 2 ms).</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan jarak antar-wilayah Jakarta–Singapura memiliki RTT 15 ms dan Jakarta–Tokyo memiliki RTT 75 ms. Sistem PC/EC (seperti Spanner dengan kuorum lintas wilayah) membayar minimal 15–75 ms untuk setiap konfirmasi tulis demi menjamin pembacaan global selalu mutakhir, sedangkan sistem PA/EL (seperti Cassandra dengan W = 1 lokal) menyelesaikan tulis dalam 2 ms tetapi mengambil risiko stale read sementara. Latihan: Klasifikasikan MongoDB dengan konfigurasi default (Primary-Replica asinkron, write concern w:1, gagal pilih Primary saat mayoritas hilang) ke dalam kategori PACELC.</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: kerangka konseptual PACELC untuk membandingkan basis data; jam atomik TrueTime Google Spanner disinggung seperlunya.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 8.A, Bab 8.C–8.D, Bab 16. Sumber: Martin Kleppmann, Designing Data-Intensive Applications (2017) §9; Roberto Vitillo, Understanding Distributed Systems (2022) §10.3.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap sistem PC/EC selalu lebih baik daripada PA/EL tanpa memperhitungkan penalti latensi lintas benua terhadap pengalaman pengguna.</p>
</details>
<details>
<summary><h3>C. Linearizability (Strong Consistency) vs. Serializability (Perbedaan &amp; Gabungannya)</h3></summary>
<p><strong>Catatan:</strong> Meluruskan dua istilah konsistensi yang paling sering tertukar: jaminan urutan waktu nyata pada satu objek vs. isolasi transaksi banyak objek.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan Linearizability dan Serializability tepat serta memahami Strict Serializability.</p>
<h4>Poin bahasan</h4>
<ul><li>Linearizability (Atomic Consistency): jaminan pada SATU objek/register</li><li>Serializability: jaminan isolasi pada TRANSAKSI multi-objek</li><li>Strict Serializability (External Consistency): gabungan Linearizability + Serializability</li><li>Mengapa kuorum Dynamo (W + R &gt; N) tidak otomatis menjamin Linearizability saat tulis konkuren atau kegagalan parsial</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Linearizability ialah model konsistensi objek tunggal yang menjamin setiap operasi baca setelah selesainya operasi tulis selalu mengembalikan nilai terbaru (atau nilai dari tulis yang lebih baru lagi), sedangkan Serializability ialah properti isolasi transaksi multi-objek.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan rumus hubungan: Strict Serializability = Serializability + Linearizability. Sistem dapat bersifat Serializable tanpa Linearizable (misalnya urutan transaksi sah tetapi tertinggal di belakang waktu nyata), atau Linearizable tanpa Serializable (hanya aman untuk operasi tunggal).</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan saldo A = 100 dan B = 100. Transaksi T1 mentransfer 50 dari A ke B dan selesai pada pukul 12:00:00.100. Klien lain menjalankan pembacaan tunggal pada pukul 12:00:00.200: sistem yang hanya Serializable (misal Snapshot Isolation tanpa urutan waktu nyata) boleh saja mengembalikan keadaan lama (A = 100, B = 100) asalkan konsisten berpasangan, sedangkan sistem Linearizable wajib mengembalikan nilai baru (A = 50, B = 150). Latihan: Mengapa mekanisme pemilihan Leader tunggal (single-leader election) membutuhkan sistem penyimpanan yang Linearizable?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: pembedaan semantik konsistensi; teknik implementasi isolasi 2PL dan SSI dibahas di Bab 9.A.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 8.D, Bab 9.D. Sumber: Martin Kleppmann, Designing Data-Intensive Applications (2017) §7, §9; Roberto Vitillo, Understanding Distributed Systems (2022) §10.3, §12.2.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan istilah 'Strong Consistency' secara kabur untuk transaksi perbankan tanpa membedakan isolasi multi-baris (Serializability) dengan keterbaruan replika (Linearizability).</p>
</details>
<details>
<summary><h3>D. Eventual Consistency &amp; Causal Consistency (Vektor Jam / Lamport &amp; Vector Clocks)</h3></summary>
<p><strong>Catatan:</strong> Membangun urutan kejadian yang logis (sebab mendahului akibat).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan Eventual Consistency dan Causal Consistency serta melacak ketergantungan kausal menggunakan Vector Clocks.</p>
<h4>Poin bahasan</h4>
<ul><li>Eventual Consistency: jika tidak ada tulis baru, semua replika akhirnya konvergen</li><li>Causal Consistency: model konsistensi terkuat yang tetap tersedia saat terjadi partisi jaringan (hubungan happens-before A → B)</li><li>Lamport Timestamps: jam logis skalar untuk memberi urutan total parsial, tetapi tidak membedakan kejadian paralel (concurrent)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Hubungan Kausal (Happens-Before, A → B) berarti operasi A logis memengaruhi operasi B (misal A menulis komentar dan B membalas komentar A), sehingga setiap simpul wajib melihat A sebelum B.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bandingkan dua Vector Clock V_A dan V_B: V_A ≤ V_B (A mendahului B) jika semua elemen V_A[i] ≤ V_B[i] dan ada minimal satu lebih kecil. Jika sebagian elemen lebih besar dan sebagian lebih kecil, maka A dan B bersifat konkuren (konflik).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada sistem beranggotakan 3 simpul [S1, S2, S3], penulisan X oleh S1 menghasilkan V1 = [1, 0, 0]. Simpul S2 membaca V1 lalu memperbarui menjadi V2 = [1, 1, 0] (jelas V1 ≤ V2, kausal). Sementara S3 yang belum menerima V1 menulis paralel menjadi V3 = [0, 0, 1]. Membandingkan V2 = [1,1,0] dan V3 = [0,0,1] menunjukkan elemen ke-1 lebih besar di V2 namun elemen ke-3 lebih besar di V3, sehingga sistem otomatis mendeteksi konflik konkuren. Latihan: Diberikan dua Vector Clock [2, 1, 0] dan [2, 2, 1]; tentukan apakah keduanya memiliki hubungan kausal atau merupakan konflik paralel.</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: jam logis dan konsistensi kausal; penggunaan Vector Clock pada studi kasus Key-Value Store dibahas di Bab 12.D.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 8.C, Bab 8.E. Sumber: Martin Kleppmann, Designing Data-Intensive Applications (2017) §8–§9; Roberto Vitillo, Understanding Distributed Systems (2022) §8.2–§8.3, §11.5.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan jam dinding fisik (NTP timestamp) untuk menentukan urutan kausal antar-server yang dapat mundur akibat sinkronisasi NTP.</p>
</details>
<details>
<summary><h3>E. CRDT (Conflict-Free Replicated Data Types) untuk Kolaborasi Tanpa Koordinasi</h3></summary>
<p><strong>Catatan:</strong> Memungkinkan banyak pengguna menyunting data bersamaan secara luring atau lintas benua lalu bergabung otomatis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan prinsip matematis CRDT dan menerapkannya pada penghitung terdistribusi, himpunan, dan penyunting teks kolaboratif.</p>
<h4>Poin bahasan</h4>
<ul><li>Syarat struktur semilattice pada State-Based CRDT: operasi merge bersifat komutatif, asosiatif, dan idempoten</li><li>G-Counter (Grow-Only Counter) dan PN-Counter (Increment/Decrement) terdistribusi</li><li>OR-Set (Observed-Remove Set) untuk keranjang belanja atau daftar anggota tanpa anomali penghapusan ulang</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>CRDT (Conflict-Free Replicated Data Types) ialah tipe data tereplikasi yang menjamin secara matematis bahwa setiap replika yang menerima himpunan pembaruan sama—dalam urutan apa pun—akan selalu konvergen ke keadaan akhir yang identik tanpa koordinasi kunci.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada PN-Counter beranggotakan N simpul, setiap simpul i memiliki vektor tambah P[i] dan kurang N[i]. Nilai total = ∑ P[i] - ∑ N[i], dan fungsi merge mengambil nilai maksimum per elemen: max(P_A[i], P_B[i]) serta max(N_A[i], N_B[i]).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah sistem 3 simpul memakai PN-Counter untuk melacak jumlah stok tersimpan awal 0. Simpul 1 menambah +10 (P=[10,0,0]), Simpul 2 menambah +5 dan mengurangi -2 (P=[0,5,0], N=[0,2,0]). Saat keduanya bertukar pesan dalam urutan acak atau duplikat, fungsi merge mengambil max per indeks menghasilkan P=[10,5,0] dan N=[0,2,0], sehingga nilai konvergen tepat (10 + 5) - 2 = 13 di semua simpul. Latihan: Mengapa operasi pengurangan pada G-Counter sederhana dilarang, dan bagaimana PN-Counter mengatasinya menggunakan dua larik?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: pola desain CRDT populer (Counter dan Set) untuk sistem terdistribusi; struktur urutan teks RGA/LSEQ tingkat lanjut tidak dirinci.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 8, Bab 9. Sumber: Roberto Vitillo, Understanding Distributed Systems (2022) §11.2; Martin Kleppmann, Designing Data-Intensive Applications (2017) §5.</p>
<h4>Kesalahan umum</h4>
<p>Mengira CRDT cocok untuk semua skenario seperti pengecekan saldo rekening agar tidak minus (CRDT tidak bisa menegakkan batas invariant negatif tanpa koordinasi).</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Transaksi Terdistribusi, Konsensus, &amp; Penguncian (Distributed Locking)</h2></summary>
<p><strong>Catatan:</strong> Menjaga keakuratan data lintas layanan dan lintas shard menggunakan isolasi transaksi, pola Saga, konsensus Raft, dan Fencing Token.</p>
<details>
<summary><h3>A. Tingkat Isolasi Transaksi (Read Committed, Snapshot Isolation, Serializable / 2PL &amp; SSI)</h3></summary>
<p><strong>Catatan:</strong> Mencegah bug finansial halus seperti Lost Update dan Write Skew akibat transaksi konkuren di basis data.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan anomali konkurensi pada tiap tingkat isolasi serta memilih mekanisme penguncian (2PL vs. SSI).</p>
<h4>Poin bahasan</h4>
<ul><li>Read Committed: mencegah Dirty Read dan Dirty Write, tetapi tetap rentan terhadap Read Skew dan Lost Update</li><li>Snapshot Isolation: tiap transaksi membaca potret konsisten, namun masih rentan Write Skew</li><li>Write Skew: dua transaksi membaca data sama lalu memperbarui baris BERBEDA</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Write Skew ialah anomali konkurensi di bawah Snapshot Isolation ketika dua transaksi membaca himpunan objek yang sama, memodifikasi baris yang saling lepas, dan bersama-sama melanggar invarian gabungan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk mencegah Lost Update pada penghitung atau saldo di bawah Read Committed/Snapshot Isolation, gunakan atomic update (UPDATE ... SET x = x - 1 WHERE x &gt;= 1) atau kunci eksplisit SELECT ... FOR UPDATE.</p>
<h4>Contoh &amp; latihan</h4>
<p>Aturan rumah sakit mewajibkan minimal 1 dokter jaga dari 2 dokter (Alice dan Bob). Keduanya serentak mengeklik 'izin cuti' pada pukul 08:00 di bawah Snapshot Isolation. Transaksi Alice melihat jumlah aktif = 2 (&gt; 1) lalu mengubah status Alice; transaksi Bob juga melihat jumlah aktif = 2 (&gt; 1) lalu mengubah status Bob. Keduanya sukses commit dan menyisakan 0 dokter jaga! SSI atau SELECT FOR UPDATE mencegah hal ini. Latihan: Bagaimana klausa SELECT ... FOR UPDATE mencegah anomali Write Skew pada kasus jadwal dokter jaga tersebut?</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: tingkat isolasi di tingkat arsitektur sistem dan transaksi; detail struktur versi MVCC per mesin DB tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 16.A, Bab 16.B–16.C. Sumber: Martin Kleppmann, Designing Data-Intensive Applications (2017) §7; Roberto Vitillo, Understanding Distributed Systems (2022) §12.1–§12.2.</p>
<h4>Kesalahan umum</h4>
<p>Mengandalkan Snapshot Isolation (default Repeatable Read di banyak DB) untuk logika cek-lalu-tulis tanpa penguncian eksplisit.</p>
</details>
<details>
<summary><h3>B. Komit Dua Fase (Two-Phase Commit / 2PC) &amp; Masalah Pemblokiran Koordinator</h3></summary>
<p><strong>Catatan:</strong> Memahami cara transaksi atomik lintas banyak shard atau basis data bekerja beserta alasan mengapa sistem skala besar menghindarinya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan fase Prepare dan Commit pada 2PC serta menganalisis titik kegagalan pemblokiran koordinator.</p>
<h4>Poin bahasan</h4>
<ul><li>Fase 1 (Prepare / Voting): Koordinator bertanya ke semua Partisipan apakah siap commit</li><li>Fase 2 (Commit / Abort): Jika semua Yes, Koordinator menulis keputusan Commit ke log lokal lalu memerintahkan semua Partisipan commit</li><li>Masalah Fatal 2PC: jika Koordinator mati SETELAH Partisipan menjawab Yes tetapi SEBELUM pesan Commit terkirim, Partisipan terjebak dalam status 'in-doubt' dan terus memegang lock!</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Two-Phase Commit (2PC) ialah protokol komit atomik terdistribusi yang menjamin seluruh simpul partisipan bulat sepakat untuk melakukan commit atau bulat membatalkan (abort) transaksi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Setiap transaksi 2PC membutuhkan minimal 2 fase RTT jaringan (Prepare + Commit) dan 2 kali fsync WAL paksa pada Koordinator maupun tiap Partisipan sebelum kunci baris dilepaskan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah transaksi pemesanan penerbangan+hotel memakai 2PC lintas dua basis data berbeda. Partisipan Hotel mengunci kamar 101 dan menjawab 'Yes' pada t = 10 ms. Tepat pada t = 12 ms, server Koordinator mengalami crash disk permanen. Hingga Koordinator pulih (bisa membutuhkan 10 menit), kamar 101 tetap terkunci oleh transaksi 'in-doubt' sehingga ratusan pengguna lain gagal memesan. Latihan: Mengapa Three-Phase Commit (3PC) pun tidak kebal terhadap kondisi partisi jaringan asinkron di dunia nyata?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: mekanisme dan keterbatasan 2PC dalam arsitektur microservices/sharding; standar XA API spesifik tidak ditulis.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 9.C, Bab 16.C. Sumber: Martin Kleppmann, Designing Data-Intensive Applications (2017) §9; Maarten van Steen &amp; Andrew S. Tanenbaum, Distributed Systems (2023) §8.5.1.</p>
<h4>Kesalahan umum</h4>
<p>Mengusulkan 2PC sinkron untuk seluruh panggilan antar-microservices bertrafik 20.000 RPS.</p>
</details>
<details>
<summary><h3>C. Pola Saga (Choreography vs. Orchestration) &amp; Outbox Pattern untuk Konsistensi Eventual</h3></summary>
<p><strong>Catatan:</strong> Menggantikan transaksi 2PC lintas layanan dengan rangkaian transaksi lokal dan tindakan kompensasi yang aman.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang pola Saga dan Transactional Outbox Pattern untuk mencegah inkonsistensi antara basis data dan message broker.</p>
<h4>Poin bahasan</h4>
<ul><li>Pola Saga: memecah transaksi terdistribusi T menjadi T1, T2, ..., Tn lokal yang tiap punya aksi kompensasi C1, C2, ..., Cn-1</li><li>Choreography Saga (berbasis event antar-layanan, cocok untuk ≤ 4 langkah) vs. Orchestration Saga</li><li>Masalah Dual-Write: menulis ke DB lokal sukses, lalu gagal mengirim event ke Kafka (atau sebaliknya)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pola Saga ialah urutan transaksi lokal di mana setiap transaksi memperbarui data pada satu layanan lalu memicu langkah berikutnya; jika satu langkah gagal, transaksi kompensasi dijalankan mundur untuk membatalkan efek sebelumnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Urutan kompensasi saat T3 gagal pada alur T1 → T2 → T3 ialah C2 → C1 (dijalankan terbalik dan wajib bersifat idempoten serta dapat diulang hingga sukses).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada alur e-commerce: T1 (Buat Pesanan) → T2 (Reservasi Stok) → T3 (Debet Pembayaran). Jika T3 gagal karena kartu ditolak, Orkestrator Saga memicu C2 (Kembalikan Stok) lalu C1 (Ubah Status Pesanan menjadi Batal). Dengan Outbox Pattern, penyimpanan T1 dan penyisipan pesan 'OrderCreated' masuk dalam 1 transaksi PostgreSQL lokal, menjamin pesan pasti terkirim ke Kafka meski proses aplikasi mati tepat setelah commit. Latihan: Mengapa aksi kompensasi (seperti pengembalian dana atau pembatalan stok) tidak boleh mengasumsikan isolasi penuh dari transaksi paralel lain (masalah Dirty Read pada Saga)?</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: arsitektur Saga dan Outbox Pattern; kerangka kerja Temporal/Camunda tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 16.B, Bab 18.E. Sumber: Roberto Vitillo, Understanding Distributed Systems (2022) §12; Alex Xu &amp; Sahn Lam, System Design Interview Vol. 2 (2022) §11.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan penulisan ke basis data lalu langsung memanggil kafka.send() di luar transaksi lokal tanpa Outbox Pattern atau mekanisme retry.</p>
</details>
<details>
<summary><h3>D. Algoritma Konsensus Raft &amp; Paxos: Pemilihan Pemimpin, Log Replication, &amp; Quorum</h3></summary>
<p><strong>Catatan:</strong> Memahami cara sistem koordinasi seperti etcd, ZooKeeper, dan CockroachDB mencapai kesepakatan tunggal yang kebal Split-Brain.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan siklus Term, Leader Election, dan Log Replication pada Raft.</p>
<h4>Poin bahasan</h4>
<ul><li>Fungsi konsensus terdistribusi: Total Order Broadcast dan State Machine Replication (SMR)</li><li>Tiga peran simpul di Raft: Leader, Follower, dan Candidate dengan nomor periode logis (Term)</li><li>Leader Election: randomized election timeout (misal 150–300 ms) mencegah split vote</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Konsensus ialah masalah membuat sekelompok simpul terdistribusi menyepakati satu nilai atau urutan log tunggal bulat, aman terhadap kegagalan simpul hingga f buah pada klaster berjumlah 2f + 1 simpul.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk mentoleransi maksimal f simpul mati (crash fault), dibutuhkan minimal N = 2f + 1 simpul dengan ukuran kuorum Q = f + 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Klaster kontrol berjumlah N = 5 simpul (2f + 1 = 5 → f = 2) mampu bertahan meskipun 2 simpul mati serentak karena 3 simpul tersisa masih membentuk kuorum 3 &gt; 2,5. Apabila jumlah simpul dibuat genap N = 4, toleransi kegagalannya tetap hanya f = 1 (kuorum 3), karena kehilangan 2 simpul menyisakan 2 simpul yang gagal memenuhi kuorum 3. Latihan: Mengapa klaster Raft atau etcd di produksi selalu berjumlah ganjil (3 atau 5) dan jarang memakai jumlah genap (4 atau 6)?</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: prinsip konsensus Raft dan ukuran kuorum untuk wawancara sistem; bukti formal safety proof Paxos/Raft tidak diturunkan.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 16.D, Bab 9.E, Bab 6.E. Sumber: Roberto Vitillo, Understanding Distributed Systems (2022) §9–§10; Martin Kleppmann, Designing Data-Intensive Applications (2017) §9.</p>
<h4>Kesalahan umum</h4>
<p>Menempatkan 2 simpul saja untuk layanan koordinasi sambil berharap tetap aktif saat 1 simpul mati (2 simpul tidak bisa membentuk kuorum mayoritas saat 1 mati).</p>
</details>
<details>
<summary><h3>E. Kunci Terdistribusi (Redis Redlock / ZooKeeper / etcd) &amp; Bahaya GC Pause (Fencing Token)</h3></summary>
<p><strong>Catatan:</strong> Mengamankan eksklusivitas akses terhadap sumber daya bersama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menganalisis kelemahan lease berbasis TTL semata dan merancang proteksi menggunakan Fencing Token.</p>
<h4>Poin bahasan</h4>
<ul><li>Tujuan Distributed Lock: efisiensi vs. kebenaran mutlak</li><li>Mengapa TTL pada Redis SET NX PX tidak cukup jika proses pemegang kunci mengalami Stop-the-World GC Pause</li><li>Fencing Token: layanan pengunci (etcd/ZooKeeper) memberi token angka monoton naik (33, 34, ...)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Fencing Token ialah bilangan bulat monoton menaik yang diterbitkan oleh layanan pengunci setiap kali sebuah kunci berhasil diperoleh, digunakan oleh peladen penyimpanan untuk menolak penulisan dari pemegang kunci yang kedaluwarsa.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Peladen penyimpanan menyimpan last_token tertinggi per sumber daya: terima tulis jika token_masuk &gt; last_token, tolak dengan galat jika token_masuk ≤ last_token.</p>
<h4>Contoh &amp; latihan</h4>
<p>Klien 1 memperoleh kunci dengan Fencing Token = 33 dan TTL 10 detik, lalu mengalami GC Pause selama 15 detik. Pada detik ke-10, kunci kedaluwarsa dan Klien 2 memperoleh kunci yang sama dengan Token = 34 lalu menulis data ke penyimpanan (last_token menjadi 34). Saat Klien 1 bangun pada detik ke-15 dan mencoba menulis dengan Token = 33, penyimpanan menolak karena 33 ≤ 34 sehingga korupsi data dicegah. Latihan: Mengapa pengecekan token wajib dilakukan di sisi server penyimpanan (storage), bukan di sisi kode Klien 1 sebelum mengirim request?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: pola penguncian terdistribusi dan Fencing Token; klien Redis atau ZooKeeper API tidak ditulis rinci.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 16, Bab 18.E. Sumber: Martin Kleppmann, Designing Data-Intensive Applications (2017) §8; Roberto Vitillo, Understanding Distributed Systems (2022) §9.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan Redis SET NX dengan TTL tanpa Fencing Token untuk operasi finansial kritis yang tidak boleh berjalan ganda.</p>
</details>
</details>
<details>
<summary><h2>Bab 10: Antrean Pesan Terdistribusi, Streaming, &amp; Pemrosesan Asinkron</h2></summary>
<p><strong>Catatan:</strong> Meratakan lonjakan trafik, memisahkan ketergantungan antar-layanan, dan menjamin pesan diproses.</p>
<details>
<summary><h3>A. Antrean Pesan (Point-to-Point) vs. Publish-Subscribe &amp; Backpressure</h3></summary>
<p><strong>Catatan:</strong> Memilih pola perpesanan asinkron yang sesuai serta mencegah produsen cepat membanjiri konsumen yang lambat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan model Point-to-Point dan Pub/Sub serta menerapkan mekanisme Backpressure.</p>
<h4>Poin bahasan</h4>
<ul><li>Point-to-Point: setiap pesan hanya diproses oleh tepat satu pekerja (worker) dalam satu kelompok</li><li>Publish-Subscribe (Event Streaming): satu kejadian disiarkan ke banyak pelanggan independen</li><li>Manfaat asinkron: pemulusan lonjakan trafik (peak shaving) dan isolasi kegagalan hilir</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Backpressure ialah mekanisme kendali aliran ketika komponen konsumen lebih lambat daripada produsen, sehingga konsumen menolak, membatasi permintaan pull, atau memperlambat produsen demi mencegah kehabisan memori (OOM).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika laju masuk puncak R_in &gt; kapasitas proses konsumen R_out selama durasi Δt, ukuran buffer antrean minimal ialah B_min = (R_in - R_out) × Δt pesan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Saat kampanye flash sale, laju masuk pesanan mencapai R_in = 15.000 pesan/detik selama Δt = 120 detik, sementara layanan pemrosesan pembayaran hanya sanggup memproses R_out = 5.000 pesan/detik. Tanpa antrean, 10.000 permintaan/detik langsung gagal. Dengan antrean pesan, lonjakan diserap dalam buffer sebesar (15.000 - 5.000) × 120 = 1.200.000 pesan (~1,2 GB untuk 1 KB/pesan) dan habis terkuras dalam 1.200.000 / 5.000 = 240 detik berikutnya. Latihan: Hitung waktu yang diperlukan untuk menguras antrean jika R_in = 20.000/detik selama 60 detik dan R_out = 8.000/detik.</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: konsep dasar antrean dan Pub/Sub; konfigurasi spesifik RabbitMQ exchange atau AWS SQS tidak dirinci.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 10.B, Bab 13.C. Sumber: Alex Xu &amp; Sahn Lam, System Design Interview Vol. 2 (2022) §4; Martin Kleppmann, Designing Data-Intensive Applications (2017) §11.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan antrean pesan besar hanya di RAM proses aplikasi tanpa persistensi cakram.</p>
</details>
<details>
<summary><h3>B. Arsitektur Kafka: Topik, Partisi, Consumer Group, Offset, &amp; Append-Only Log</h3></summary>
<p><strong>Catatan:</strong> Memahami alasan di balik throughput jutaan pesan per detik pada Kafka.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan relasi antara Partisi, Consumer Group, dan Offset serta batasan pengurutan pesan.</p>
<h4>Poin bahasan</h4>
<ul><li>Topik dibagi menjadi P Partisi (setiap partisi ialah berkas log append-only berurutan pada cakram)</li><li>Jaminan urutan pesan: hanya dijamin ketat DI DALAM satu partisi, bukan lintas partisi</li><li>Consumer Group: dalam satu grup, satu partisi hanya dibaca oleh maksimal 1 consumer (sehingga paralelisme maksimal = jumlah partisi P)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Consumer Group ialah sekumpulan pekerja pelanggan yang berbagi beban membaca satu topik sehingga setiap partisi topik ditugaskan ke tepat satu pekerja dalam grup tersebut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Batas paralelisme maksimum dalam 1 Consumer Group ialah P pekerja untuk topik berjumlah P partisi. Menambah pekerja ke-(P + 1) hanya menjadikannya pekerja menganggur (idle).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah topik 'payment-events' dibuat dengan P = 12 partisi dan tiap partisi dapat dibaca dengan kecepatan 5.000 pesan/detik oleh satu pekerja. Jika kita menyalakan 12 pekerja dalam Consumer Group yang sama, throughput total mencapai 12 × 5.000 = 60.000 pesan/detik. Namun jika kita menyalakan 20 pekerja tanpa menambah jumlah partisi, 8 pekerja akan menganggur dan throughput tetap tertahan di 60.000 pesan/detik. Latihan: Apa yang terjadi pada urutan pemrosesan event 'OrderCreated' dan 'OrderCancelled' untuk pesanan yang sama jika producer mengirim pesan dengan kunci acak (round-robin)?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: model partisi dan log Kafka; konfigurasi parameter ZooKeeper/KRaft internal broker tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 17.C, Bab 13.C. Sumber: Alex Xu &amp; Sahn Lam, System Design Interview Vol. 2 (2022) §4; Martin Kleppmann, Designing Data-Intensive Applications (2017) §11.</p>
<h4>Kesalahan umum</h4>
<p>Membuat topik dengan hanya 1 partisi saat awal lalu mengira penambahan 10 instance microservice akan mempercepat konsumsi pesan.</p>
</details>
<details>
<summary><h3>C. Semantik Pengiriman: At-Most-Once, At-Least-Once, &amp; Exactly-Once dengan Idempotensi</h3></summary>
<p><strong>Catatan:</strong> Menjamin tidak ada pembayaran ganda maupun pesan hilang meskipun jaringan terputus di tengah pengakuan (ACK).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih semantik pengiriman pesan yang tepat dan mengimplementasikan konsumen idempoten.</p>
<h4>Poin bahasan</h4>
<ul><li>At-Most-Once: commit offset sebelum proses</li><li>At-Least-Once: commit offset SETELAH proses selesai (tidak ada pesan hilang, tetapi pesan bisa diproses ≥ 2 kali saat retry)</li><li>Mengapa Exactly-Once sejati di jaringan mustahil tanpa koordinasi, sehingga praktik standar ialah At-Least-Once + Idempotent Consumer</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Operasi Idempoten ialah operasi yang jika dieksekusi berkali-kali dengan masukan yang sama menghasilkan status akhir sistem yang identik dengan eksekusi tepat satu kali.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pola konsumen idempoten: dalam satu transaksi ACID, lakukan INSERT INTO processed_events(event_id) ON CONFLICT DO NOTHING; hanya jika baris baru berhasil masuk, jalankan mutasi bisnis.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada sistem pembayaran dengan At-Least-Once, pekerja memproses debet Rp100.000 untuk event_id = 'evt_991' lalu mati sebelum mengirim commit offset ke broker. Broker mengirim ulang 'evt_991' ke pekerja pengganti. Tanpa idempotensi, pengguna terdebet Rp200.000. Dengan tabel processed_events ber-UNIQUE constraint pada 'evt_991', eksekusi kedua langsung ditolak dan saldo tetap terpotong tepat Rp100.000. Latihan: Mengapa pengecekan 'IF NOT EXISTS di Redis lalu proses DB' di luar transaksi tunggal masih bisa bocor jika pekerja mati di antara kedua langkah tersebut?</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: semantik pengiriman pesan dan idempotensi konsumen; protokol transaksi Kafka internal (EOS) disinggung seperlunya.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 16.B, Bab 16.D. Sumber: Roberto Vitillo, Understanding Distributed Systems (2022) §5.7; Martin Kleppmann, Designing Data-Intensive Applications (2017) §11.</p>
<h4>Kesalahan umum</h4>
<p>Mengandalkan klaim 'Exactly-Once' dari broker tanpa membuat logika konsumen yang idempoten terhadap pemanggilan ulang.</p>
</details>
<details>
<summary><h3>D. Change Data Capture (CDC) &amp; Sinkronisasi Cache/Indeks Pencarian dari Basis Data</h3></summary>
<p><strong>Catatan:</strong> Menjaga Elasticsearch, Redis Cache, dan Data Warehouse selalu sinkron dengan basis data utama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang alur CDC berbasis pembacaan log transaksi (Binlog/WAL) untuk menyinkronkan sistem turunan secara andal.</p>
<h4>Poin bahasan</h4>
<ul><li>Masalah Dual-Write dari aplikasi ke PostgreSQL + Elasticsearch</li><li>Arsitektur CDC (Debezium): membaca langsung Write-Ahead Log / Binlog basis data utama dan menerbitkannya ke Kafka</li><li>Keunggulan CDC: nol beban kueri tambahan ke tabel produksi utama dan urutan mutasi terjaga per kunci primer</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Change Data Capture (CDC) ialah pola integrasi data yang mengamati dan menangkap setiap perubahan tingkat baris (INSERT, UPDATE, DELETE) langsung dari log transaksi basis data lalu mengalirkannya sebagai event berurutan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan arsitektur: DB Utama (WAL/Binlog) → Konektor CDC (Debezium) → Kafka (partisi berdasar primary_key) → Pekerja Sinkronisasi → Redis/Elasticsearch.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah e-commerce memiliki 20 juta produk di MySQL yang harus dapat dicari di Elasticsearch. Sebelumnya, 2 transaksi paralel memperbarui harga produk X menjadi Rp50.000 lalu Rp60.000, namun jaringan lambat membuat pembaruan ke Elasticsearch tiba terbalik (Rp60.000 lalu Rp50.000). Dengan CDC membaca Binlog MySQL berurutan ke 1 partisi Kafka berdasarkan product_id, Elasticsearch pasti menerima Rp50.000 diikuti Rp60.000. Latihan: Apa yang terjadi pada pipeline CDC jika konektor Debezium berhenti beroperasi selama 2 jam, dan bagaimana cara mengatasinya?</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: arsitektur CDC tingkat sistem; konfigurasi konektor Debezium atau Kafka Connect tidak ditulis rinci.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 7, Bab 4, Bab 13. Sumber: Martin Kleppmann, Designing Data-Intensive Applications (2017) §11–§12; Roberto Vitillo, Understanding Distributed Systems (2022) §10.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan kueri polling SELECT * WHERE updated_at &gt; last_run setiap menit yang membebani indeks DB dan melewatkan operasi DELETE keras.</p>
</details>
<details>
<summary><h3>E. Dead Letter Queue (DLQ), Exponential Backoff + Jitter, &amp; Circuit Breaker</h3></summary>
<p><strong>Catatan:</strong> Mencegah satu pesan rusak menyumbat seluruh antrean.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang penanganan kegagalan otomatis menggunakan DLQ, Backoff dengan Jitter, dan pola Circuit Breaker.</p>
<h4>Poin bahasan</h4>
<ul><li>Poison Pill Message: satu pesan korup yang selalu memicu crash pekerja dan diulang terus</li><li>Dead Letter Queue (DLQ): memindahkan pesan gagal setelah N kali percobaan ke antrean karantina untuk inspeksi manual/replay</li><li>Retry dengan Exponential Backoff + Full Jitter untuk menghindari gelombang retry serentak (retry storm)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Circuit Breaker ialah pola ketahanan yang membungkus panggilan jaringan ke layanan eksternal dengan mesin status tiga keadaan (Closed, Open, Half-Open) untuk gagal cepat saat rasio galat melampaui ambang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus Exponential Backoff dengan Full Jitter pada percobaan ke-k: T_tunggu = random(0, min(T_maks, T_dasar × 2^k)).</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan 1.000 permintaan gagal serentak pada t = 0 dengan T_dasar = 1 detik dan T_maks = 30 detik. Tanpa jitter, ke-1.000 klien mencoba ulang tepat pada detik ke-1, ke-2, ke-4, dan ke-8 secara serentak (gelombang kejut). Dengan Full Jitter pada percobaan k = 3 (batas atas min(30, 1 × 8) = 8 detik), ke-1.000 percobaan ulang tersebar merata sepanjang 0–8 detik (~125 permintaan/detik), memberi ruang layanan pulih. Latihan: Jelaskan transisi status Circuit Breaker dari Open ke Half-Open lalu kembali ke Closed atau Open.</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: pola ketahanan antrean dan panggilan antar-layanan; pustaka Resilience4j tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 16.B, Bab 17.D. Sumber: Roberto Vitillo, Understanding Distributed Systems (2022) §1.4, §5; Alex Xu &amp; Sahn Lam, System Design Interview Vol. 2 (2022) §4.</p>
<h4>Kesalahan umum</h4>
<p>Mengatur retry tak terbatas dengan jeda tetap 100 ms tanpa Circuit Breaker.</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Pembatas Laju (Rate Limiter) &amp; Generator ID Unik Terdistribusi</h2></summary>
<p><strong>Catatan:</strong> Merancang dua blok bangunan infrastruktur paling sering ditanyakan: pelindung API dari penyalahgunaan.</p>
<details>
<summary><h3>A. Algoritma Rate Limiting: Token Bucket vs. Leaking Bucket</h3></summary>
<p><strong>Catatan:</strong> Memilih algoritma pembatas laju yang mengizinkan lonjakan singkat (burst) vs. yang meratakan aliran keluar secara konstan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan mekanisme Token Bucket dan Leaking Bucket.</p>
<h4>Poin bahasan</h4>
<ul><li>Token Bucket: ember berkapasitas B token diisi dengan laju r token/detik</li><li>Leaking Bucket: permintaan masuk ke antrean FIFO berkapasitas B lalu diproses keluar pada laju tetap r/detik</li><li>Keunggulan memori Token Bucket: cukup menyimpan 2 angka per pengguna</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Token Bucket ialah algoritma pembatasan laju di mana token ditambahkan ke ember berkapasitas B pada laju tetap r; suatu permintaan diizinkan jika tersedia minimal 1 token, sehingga lonjakan hingga B permintaan dapat dilayani seketika.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Saat permintaan baru tiba pada waktu t_now, hitung ulang token: tokens = min(B, tokens_lama + (t_now - last_ts) × r). Jika tokens ≥ 1, kurangi 1 dan izinkan; jika &lt; 1, kembalikan HTTP 429.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah API memakai Token Bucket dengan kapasitas B = 10 token dan laju isi ulang r = 2 token/detik. Pada t = 0 ember penuh (10 token). Jika 8 permintaan datang bersamaan pada t = 0, semuanya diizinkan dan sisa token = 2. Setelah diam 2,5 detik, pada t = 2,5 jumlah token terisi menjadi min(10, 2 + 2,5 × 2) = 7 token. Memori per pengguna di Redis hanya ~16–32 byte, sehingga 10 juta pengguna aktif hanya memakan ~320 MB RAM. Latihan: Kapan algoritma Leaking Bucket lebih disukai oleh layanan pemrosesan pembayaran eksternal dibandingkan Token Bucket?</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: dua algoritma ember untuk pembatas laju; algoritma berbasis jendela waktu dibahas di Bab 11.B.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 3.C, Bab 11.C. Sumber: Alex Xu, System Design Interview Vol. 1 (2020) §4; Roberto Vitillo, Understanding Distributed Systems (2022) §1.4.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan pengisian ulang token menggunakan cron job tiap detik untuk jutaan pengguna.</p>
</details>
<details>
<summary><h3>B. Algoritma Jendela Waktu: Fixed Window, Sliding Window Log, &amp; Sliding Window Counter</h3></summary>
<p><strong>Catatan:</strong> Mengatasi celah lonjakan batas jendela (boundary spike) sambil menjaga jejak memori RAM tetap minimal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan akurasi dan kompleksitas memori antara Fixed Window, Sliding Window Log, dan Sliding Window Counter.</p>
<h4>Poin bahasan</h4>
<ul><li>Fixed Window Counter: membagi waktu per blok tetap (misal tiap menit)</li><li>Sliding Window Log: menyimpan seluruh timestamp permintaan dalam Redis Sorted Set</li><li>Sliding Window Counter: menggabungkan bobot jendela sebelumnya dan jendela berjalan saat ini</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Sliding Window Counter ialah algoritma aproksimasi pembatasan laju yang mengestimasi jumlah permintaan dalam jendela berjalan terakhir menggunakan bobot proporsional antara jendela tetap sebelumnya dan jendela tetap saat ini.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika batas ialah L per menit, dan permintaan tiba pada persentase p (0 ≤ p ≤ 1) ke dalam menit berjalan: Perkiraan_Permintaan = Hitung_menit_lalu × (1 - p) + Hitung_menit_ini.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan batas L = 100 permintaan/menit, pada Fixed Window seseorang bisa mengirim 100 permintaan di pukul 12:00:55 dan 100 lagi di 12:01:05 (total 200 dalam 10 detik!). Dengan Sliding Window Counter, jika menit lalu tercatat 80 permintaan dan pada detik ke-15 menit ini (p = 15/60 = 0,25) sudah ada 30 permintaan, maka perkiraan jendela berjalan = 80 × (1 - 0,25) + 30 = 60 + 30 = 90 ≤ 100 (diizinkan), dan memori hanya butuh 2 bilangan bulat per kunci. Latihan: Hitung kebutuhan RAM Sliding Window Log jika 1 juta pengguna diizinkan mengirim 500 permintaan/jam (asumsi 8 byte per timestamp plus overhead ~40 byte di Redis Sorted Set).</p>
<h4>Batas Cakupan</h4>
<p>Fokus: algoritma jendela waktu pembatas laju; penggunaan jendela waktu pada pemrosesan stream dibahas di Bab 17.C.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 11.A, Bab 11.C. Sumber: Alex Xu, System Design Interview Vol. 1 (2020) §4; Martin Kleppmann, Designing Data-Intensive Applications (2017) §11.</p>
<h4>Kesalahan umum</h4>
<p>Memakai Sliding Window Log untuk pembatasan laju berbatas sangat tinggi (misal 10.000 permintaan/menit per pengguna) hingga memori Redis habis.</p>
</details>
<details>
<summary><h3>C. Implementasi Rate Limiter Terdistribusi pada Redis (Skrip Lua Atomik &amp; Race Condition)</h3></summary>
<p><strong>Catatan:</strong> Mencegah kondisi balapan (race condition) ketika puluhan server API membaca dan memperbarui penghitung Redis bersamaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan terjadinya race condition pada operasi GET-lalu-SET.</p>
<h4>Poin bahasan</h4>
<ul><li>Mengapa pemisahan langkah GET counter → cek batas → INCR/SET counter di kode aplikasi gagal di lingkungan paralel</li><li>Redis Lua Scripting: seluruh logika baca-cek-tulis dijalankan atomik dalam satu utas (single-threaded) Redis</li><li>Penempatan Rate Limiter: di API Gateway / Middleware terpusat dan penyinkronan aturan lewat file konfigurasi</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Race Condition pada Rate Limiter terjadi ketika dua atau lebih peladen API membaca nilai penghitung Redis yang sama paralel sebelum salah satunya sempat menulis nilai baru, menyebabkan kedua permintaan lolos melebihi kuota.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kemas seluruh langkah cek dan pembaruan ke dalam satu skrip Lua Redis (EVALSHA) sehingga eksekusi bersifat atomik tanpa perlu penguncian terdistribusi lambat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sisa kuota pengguna X adalah 9 dari batas 10. Server API 1 dan API 2 menerima permintaan dari X pada milidetik yang sama. Tanpa Lua, keduanya membaca 9 (&lt; 10), keduanya meloloskan permintaan, dan keduanya menulis 10 (total 11 permintaan lolos!). Dengan skrip Lua Redis, eksekusi bersifat sekuensial: permintaan pertama menaikkan ke 10 (lolos), permintaan kedua membaca 10 (ditolak 429) dalam satu round-trip jaringan ~0,5 ms. Latihan: Kapan sebuah layanan lebih tepat memilih kebijakan Fail-Open vs. Fail-Closed jika klaster Redis pembatas laju terganggu?</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: sinkronisasi terdistribusi Rate Limiter di Redis; detail bahasa Lua tidak diajarkan lengkap.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 11.A–11.C, Bab 3.C. Sumber: Alex Xu, System Design Interview Vol. 1 (2020) §4; Roberto Vitillo, Understanding Distributed Systems (2022) §5.</p>
<h4>Kesalahan umum</h4>
<p>Memakai transaksi Redis MULTI/EXEC tanpa WATCH saat logika bergantung pada hasil baca sebelumnya, atau membiarkan klien tetap lolos saat timeout tanpa kebijakan Fail-Open/Closed yang jelas.</p>
</details>
<details>
<summary><h3>D. Generator ID Unik Terdistribusi: UUID, Ticket Server, &amp; Twitter Snowflake (64-bit)</h3></summary>
<p><strong>Catatan:</strong> Menghasilkan jutaan ID unik terurut berdasarkan waktu per detik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan UUID, Ticket Server, dan Twitter Snowflake serta membedah tata letak 64-bit Snowflake.</p>
<h4>Poin bahasan</h4>
<ul><li>Kelemahan AUTO_INCREMENT tunggal (SPOF) dan UUID v4 128-bit (terlalu besar, acak sehingga merusak lokalitas B-Tree)</li><li>Ticket Server (Flickr): basis data khusus penghasil blok angka dengan langkah genap/ganjil</li><li>Twitter Snowflake (64-bit integer terurut waktu): 1 bit tanda (0) + 41 bit timestamp (ms) + 5 bit Datacenter ID + 5 bit Machine ID + 12 bit Sequence</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Twitter Snowflake ialah skema generator ID terdistribusi 64-bit bebas-koordinasi yang menyematkan cap waktu milidetik di bit paling signifikan sehingga ID yang dihasilkan berurutan secara kasar menurut waktu dan ramah terhadap indeks B-Tree.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung kapasitas Snowflake: 41 bit timestamp = 2^41 ms ≈ 69,7 tahun; 10 bit (5 Datacenter + 5 Machine) = 2^10 = 1.024 mesin; 12 bit sequence = 2^12 = 4.096 ID/ms per mesin = 4.096.000 ID/detik per mesin.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan epoch kustom 1 Januari 2020, 41 bit milidetik bertahan hingga 2^41 / (1000 × 86400 × 365,25) ≈ 69,7 tahun (hingga tahun 2089). Sebuah layanan dengan 32 mesin (5 bit) di 4 pusat data mampu menghasilkan 32 × 4.096 = 131.072 ID unik dalam setiap 1 milidetik, dan menyimpannya dalam kolom BIGINT 8 byte (hemat 50% dibanding UUID 16 byte). Latihan: Jika suatu aplikasi membutuhkan masa pakai 139 tahun alih-alih 69 tahun namun hanya butuh maksimal 512 ID/ms per mesin, bagaimana cara memodifikasi alokasi bit Snowflake 64-bit?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: perancangan generator ID 64-bit untuk sistem terdistribusi; varian UUID v7 disinggung sebagai perbandingan modern.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 12.A, Bab 14.C, Bab 16.B. Sumber: Alex Xu, System Design Interview Vol. 1 (2020) §7; Martin Kleppmann, Designing Data-Intensive Applications (2017) §8.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan UUID v4 acak sebagai Clustered Primary Key di MySQL InnoDB berkapasitas ratusan juta baris.</p>
</details>
<details>
<summary><h3>E. Penanganan Clock Skew pada Snowflake &amp; Strategi Alokasi ID Multi-Pusat Data</h3></summary>
<p><strong>Catatan:</strong> Mencegah duplikasi ID Snowflake ketika jam NTP server mundur atau terjadi lonjakan trafik melebihi 4.096 ID dalam satu milidetik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang mitigasi Clock Skew (NTP rollback) dan pengelolaan nomor mesin otomatis pada lingkungan kontainer dinamis.</p>
<h4>Poin bahasan</h4>
<ul><li>Bahaya Clock Skew: jika NTP memundurkan jam sistem 50 ms, generator bisa menghasilkan ID duplikat atau tidak monoton</li><li>Mitigasi selisih kecil (&lt; 5 ms) dengan menunda penerbitan ID, dan penghentian node jika rollback besar</li><li>Alokasi Worker/Machine ID otomatis via ZooKeeper/etcd saat autoscaling kontainer agar tidak ada dua pod memakai ID mesin sama</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Clock Skew (NTP Drift/Rollback) ialah penyimpangan atau lompatan mundur jam fisik sistem operasi akibat sinkronisasi Network Time Protocol (NTP) yang mengancam keunikan dan keurutan generator ID berbasis waktu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Simpan last_timestamp; jika current_ts &lt; last_timestamp dan selisihnya δ ≤ 5 ms, tunda selama δ ms; jika δ &gt; 5 ms, hentikan penerbitan pada mesin tersebut dan keluarkan node dari rotasi sementara.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah pod Snowflake di Kubernetes menerima 5.000 permintaan pada milidetik ke-1.000. Sequence 12-bit mencapai batas maksimal 4.095 pada permintaan ke-4.096; mesin otomatis menahan 904 permintaan tersisa hingga milidetik ke-1.001 (tunggu ≤ 1 ms) lalu mereset sequence ke 0. Jika terjadi NTP rollback sebesar 200 ms, pod menolak menerbitkan ID alih-alih menimpa ID 200 ms sebelumnya. Latihan: Mengapa mengandalkan alamat IP pod Kubernetes langsung untuk mengisi 10-bit Machine ID Snowflake berisiko menimbulkan tabrakan di klaster besar?</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: aspek reliabilitas operasional generator ID berbasis waktu; mekanisme protokol NTP itu sendiri dibahas ringkas di referensi sistem terdistribusi.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 11, Bab 12, Bab 16. Sumber: Alex Xu, System Design Interview Vol. 1 (2020) §7; Roberto Vitillo, Understanding Distributed Systems (2022) §8.1.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan kode Snowflake mereset jam mundur tanpa pengecekan last_timestamp.</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Studi Kasus Inti I — URL Shortener, Key-Value Store, &amp; Web Crawler</h2></summary>
<p><strong>Catatan:</strong> Menerapkan prinsip partisi, hashing, kuorum, dan antrean terdistribusi pada tiga studi kasus klasik bertrafik miliaran entitas.</p>
<details>
<summary><h3>A. Perancangan URL Shortener (TinyURL): Base62 Encoding vs. Hash + Collision</h3></summary>
<p><strong>Catatan:</strong> Membandingkan dua pendekatan utama pembuatan kode pendek 7 karakter.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung panjang karakter Base62 yang diperlukan dan merancang alur penanganan tabrakan (collision) fungsi hash.</p>
<h4>Poin bahasan</h4>
<ul><li>Kebutuhan skala: misal 100 juta URL baru/hari selama 10 tahun = 365 miliar URL unik</li><li>Pendekatan 1 — Hash (MD5/SHA-256) 7 karakter Base62: bebas generator ID, tetapi wajib cek DB &amp; tangani tabrakan memakai salt</li><li>Pendekatan 2 — Konversi Base62 dari ID Unik 64-bit: dijamin 100% bebas tabrakan tanpa cek DB saat tulis</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Base62 Encoding ialah representasi bilangan bulat menggunakan 62 karakter alfanumerik aman-URL ([0-9], [a-z], [A-Z]) sehingga nilai besar dapat dikodekan menjadi string pendek.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung kapasitas kombinasi panjang L karakter Base62: K = 62^L. Untuk L = 6: 62^6 = 56,8 miliar; untuk L = 7: 62^7 = 3.521.614.606.208 (≈ 3,52 triliun kombinasi).</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan laju pembuatan 100 juta URL/hari (~1.157 Write QPS), selama 10 tahun dibutuhkan 365 miliar URL unik. Panjang L = 6 (56,8 miliar) tidak mencukupi (habis dalam 568 hari), sedangkan L = 7 (3,52 triliun) mencukupi hampir 96 tahun. Menggunakan pendekatan Hash + Bloom Filter untuk memeriksa keberadaan short_url di RAM sebelum menyentuh DB memangkas 99% pengecekan cakram saat tidak ada tabrakan. Latihan: Jika rasio pembuatan URL naik menjadi 1 miliar/hari, berapa tahun kapasitas 7 karakter Base62 (3,52 triliun) akan bertahan?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: perancangan algoritma pemetaan URL pendek; desain UI dasbor analitik klik di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 11.D, Bab 7.B. Sumber: Alex Xu, System Design Interview Vol. 1 (2020) §8; Martin Kleppmann, Designing Data-Intensive Applications (2017) §3.</p>
<h4>Kesalahan umum</h4>
<p>Memakai fungsi hash CRC32 saja untuk URL Shortener (hanya 32-bit ≈ 4,29 miliar kombinasi).</p>
</details>
<details>
<summary><h3>B. Skala Baca Tinggi URL Shortener: 301 vs. 302 Redirect, Cache, &amp; Partisi Basis Data</h3></summary>
<p><strong>Catatan:</strong> Mengoptimalkan jalur pengalihan (redirect) yang mencapai ratusan ribu QPS dengan tetap mempertahankan kemampuan analitik klik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih kode status HTTP 301 vs. 302 serta merancang arsitektur cache dan partisi untuk pola baca ekstrem.</p>
<h4>Poin bahasan</h4>
<ul><li>HTTP 301 (Moved Permanently): peramban men-cache tujuan</li><li>HTTP 302: peramban selalu menghubungi server kita tiap klik</li><li>Skala Read-Heavy (misal rasio baca:tulis = 100:1 → 115.700 Read QPS): lapisan Redis Cache menyerap tautan viral</li><li>Partisi basis data: sharding berdasarkan short_url hash</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pengalihan 301 memberi tahu peramban bahwa pemetaan URL bersifat permanen dan dapat disimpan di cache lokal klien, sedangkan pengalihan 302 menandakan pengalihan sementara sehingga setiap kunjungan tetap melewati peladen pemendek URL.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada rasio baca:tulis 100:1 dengan Write QPS = 1.157, Read QPS rata-rata = 115.700 (Peak ≈ 347.000 QPS). Dengan ukuran entri cache 500 byte (short_url + long_url) dan aturan 80-20 untuk 100 juta klik harian unik, memori Redis harian hanya 0,2 × 10^8 × 500 B = 10 GB.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah tautan kampanye 302 diklik 200.000 kali per detik oleh pengguna media sosial. Tanpa cache, basis data SQL tumbang. Dengan Cache-Aside Redis berkapasitas 64 GB (Cache Hit Ratio 99%), 198.000 QPS dilayani dari RAM dalam &lt; 1 ms dan hanya 2.000 QPS (tautan ekor panjang/lama) menyentuh basis data yang dipartisi menjadi 8 shard. Latihan: Bagaimana cara mendukung fitur kustom alias (misal short.ly/promo2026) tanpa bentrok dengan pemetaan ID Base62 otomatis?</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: arsitektur jalur baca dan pilihan kode HTTP pada URL Shortener; proteksi spam/phishing link disinggung singkat.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 4, Bab 6. Sumber: Alex Xu, System Design Interview Vol. 1 (2020) §8; Roberto Vitillo, Understanding Distributed Systems (2022) §5.4.</p>
<h4>Kesalahan umum</h4>
<p>Memilih kode 301 saat pewawancara eksplisit meminta fitur pelacakan statistik jumlah klik waktu nyata.</p>
</details>
<details>
<summary><h3>C. Perancangan Distributed Key-Value Store (Gaya Dynamo/Cassandra): Partisi &amp; Replikasi</h3></summary>
<p><strong>Catatan:</strong> Membangun sistem penyimpanan kunci-nilai terdistribusi dari nol yang mampu menyimpan petabita data dengan ketersediaan tinggi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggabungkan Consistent Hashing, replikasi kuorum N/W/R, dan mesin penyimpanan LSM-Tree dalam satu arsitektur utuh.</p>
<h4>Poin bahasan</h4>
<ul><li>API sederhana: put(key, value) dan get(key) dengan latensi P99 &lt; 10 ms dan skalabilitas linear</li><li>Partisi data memakai Consistent Hashing dengan Virtual Nodes di cincin [0, 2^32 - 1]</li><li>Replikasi otomatis ke N simpul searah jarum jam berikutnya</li><li>Konfigurasi konsistensi dapat disetel (Tunable Consistency): N = 3, W = 2, R = 2</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Distributed Key-Value Store ialah sistem basis data terdesentralisasi (peer-to-peer tanpa simpul Master tunggal) yang memetakan kunci ke himpunan simpul replika lewat Consistent Hashing dan menyinkronkan versi lewat kuorum.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dalam klaster dengan N = 3 replika fisik yang disimpan pada N simpul fisik berbeda searah jarum jam, pastikan daftar preferensi (preference list) melewati simpul virtual milik mesin fisik yang sudah terpilih.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah klaster berisi 6 mesin fisik (S0–S5) dengan tiap 100 virtual nodes dan N = 3. Saat kunci K jatuh ke vnode milik S2, koordinator menulis ke S2 serta 2 mesin fisik berbeda berikutnya di cincin (misal S4 dan S0). Dengan W = 2 dan R = 2, jika S4 mati mendadak, S2 dan S0 masih membentuk kuorum 2 sehingga operasi put dan get tetap sukses dengan latensi rendah. Latihan: Mengapa mekanisme melewati vnode milik mesin fisik yang sama penting saat menentukan N simpul replika pada cincin hash?</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: arsitektur penyimpanan kunci-nilai terdesentralisasi; konsensus Raft untuk Key-Value Store CP (etcd) telah dibahas di Bab 9.D.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 5.D, Bab 6.B, Bab 7.A. Sumber: Alex Xu, System Design Interview Vol. 1 (2020) §6; Martin Kleppmann, Designing Data-Intensive Applications (2017) §5–§6.</p>
<h4>Kesalahan umum</h4>
<p>Menempatkan seluruh N = 3 replika pada tiga virtual node berturut-turut di cincin tanpa memeriksa apakah ketiganya kebetulan berada di satu mesin fisik atau satu rak yang sama.</p>
</details>
<details>
<summary><h3>D. Penanganan Konflik &amp; Kegagalan pada Key-Value Store: Vector Clock, Hinted Handoff, &amp; SSTable</h3></summary>
<p><strong>Catatan:</strong> Menangani kegagalan sementara, kegagalan permanen, dan konflik pembaruan paralel pada penyimpanan kunci-nilai terdesentralisasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan integrasi Gossip Protocol, Hinted Handoff, Merkle Tree, dan Vector Clock dalam satu alur kerja koordinator.</p>
<h4>Poin bahasan</h4>
<ul><li>Deteksi kegagalan terdesentralisasi via Gossip Protocol</li><li>Kegagalan sementara: Sloppy Quorum + Hinted Handoff</li><li>Kegagalan permanen: Anti-Entropy berbasis Merkle Tree untuk menyinkronkan simpul pengganti baru</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Hinted Handoff ialah teknik menjaga ketersediaan tulis saat satu replika tujuan tidak terjangkau sementara dengan menitipkan data ke simpul sehat lain disertai petunjuk (hint) alamat tujuan aslinya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Penyimpanan lokal di tiap simpul mengikuti jalur LSM-Tree: tulis ke Commit Log (WAL) + Memtable di RAM bersamaan, lalu flush ke SSTable di cakram.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika klaster memiliki 100 simpul dan memakai Gossip Protocol di mana tiap simpul mengirim detak jantung ke 3 simpul acak per detik, informasi kematian 1 simpul menyebar ke seluruh klaster dalam O(log3(100)) ≈ 4–5 detik dengan bandwidth sangat kecil. Saat simpul S3 mati selama 10 menit, S4 menampung tulis dengan hint 'untuk S3' lalu mengirimnya balik begitu S3 pulih. Latihan: Bagaimana cara mencegah daftar pasangan [server, counter] pada Vector Clock tumbuh membesar tanpa batas setelah ribuan kali pembaruan?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: penanganan kegagalan dan konflik pada Key-Value Store gaya Dynamo; sistem CP seperti Spanner menggunakan arsitektur berbeda.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 8.D, Bab 5.E. Sumber: Alex Xu, System Design Interview Vol. 1 (2020) §6; Martin Kleppmann, Designing Data-Intensive Applications (2017) §5, §8.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan semua simpul saling ping all-to-all (O(N^2) pesan tiap detik) alih-alih memakai Gossip Protocol.</p>
</details>
<details>
<summary><h3>E. Perancangan Web Crawler Skala Miliaran Halaman: URL Frontier, Politeness, &amp; DNS Cache</h3></summary>
<p><strong>Catatan:</strong> Mengunduh miliaran halaman web paralel tanpa membuat situs target tumbang atau tersumbat oleh resolusi DNS lambat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang arsitektur URL Frontier (antrean prioritas + kesantunan/politeness) dan optimasi DNS lokal pada Web Crawler.</p>
<h4>Poin bahasan</h4>
<ul><li>Skala sistem: 1 miliar halaman/bulan (~400 halaman/detik rata-rata, puncak ~800 halaman/detik, 500 TB/bulan)</li><li>URL Frontier dengan dua antrean: Front Queues dan Back Queues (1 antrean per host)</li><li>Politeness (Kesantunan): Mapping Router memastikan hanya 1 thread pekerja mengakses 1 domain pada satu waktu dengan jeda antar-unduhan + kepatuhan robots.txt</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>URL Frontier ialah subsistem penjadwalan pada Web Crawler yang menyimpan antrean URL belum diunduh sambil menyeimbangkan dua tujuan yang bertentangan: prioritas kepentingan halaman dan kesantunan (politeness) agar tidak membanjiri satu host.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika 1 host hanya boleh diakses 1 kali per 2 detik (politeness delay = 2 detik), untuk mencapai throughput 400 halaman/detik crawler harus mendistribusikan unduhan paralel ke minimal 400 × 2 = 800 host berbeda bersamaan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Crawler mengunduh 1 miliar halaman berukur rata-rata 500 KB per bulan: penyimpanan bulanan mencapai 10^9 × 5 × 10^5 B = 500 TB (5 tahun = 30 PB). Tanpa Local DNS Cache, resolusi DNS eksternal berlatensi 50 ms menyita 400 × 0,05 = 20 detik waktu tunggu CPU tiap detik; dengan cache DNS lokal yang diperbarui berkala (hit rate 95%), waktu resolusi rata-rata turun ke 2,5 ms. Latihan: Mengapa pemisahan Front Queue (prioritas) dan Back Queue (politeness per host) jauh lebih aman daripada menggunakan satu Priority Queue tunggal?</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: arsitektur pengunduhan dan penjadwalan Web Crawler; algoritma pengurutan halaman PageRank tidak diturunkan.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 10, Bab 3.A, Bab 12.F. Sumber: Alex Xu, System Design Interview Vol. 1 (2020) §9; Martin Kleppmann, Designing Data-Intensive Applications (2017) §10.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan 500 thread paralel tanpa pemetaan per host sehingga seluruh 500 thread serentak menghantam satu situs berita hingga diblokir IP-nya.</p>
</details>
<details>
<summary><h3>F. Deduplikasi Konten &amp; URL pada Web Crawler: SimHash, Bloom Filter, &amp; Crawler Trap</h3></summary>
<p><strong>Catatan:</strong> Menghindari pengunduhan dan penyimpanan jutaan halaman kembar maupun jebakan tautan tak berujung (infinite loops).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan Bloom Filter untuk deduplikasi URL, SimHash untuk kemiripan konten, serta aturan anti-Crawler Trap.</p>
<h4>Poin bahasan</h4>
<ul><li>Deduplikasi URL: memakai Bloom Filter (hemat RAM) atau Hash Table terpartisi (untuk 100% bebas false positive)</li><li>Deduplikasi Konten: mengapa hash kriptografis (MD5/SHA) gagal mendeteksi halaman yang hanya berbeda iklan atau timestamp 1 baris</li><li>SimHash (Locality-Sensitive Hashing 64-bit): halaman mirip menghasilkan hash dengan jarak Hamming sangat kecil (≤ 3 bit berbeda)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>SimHash ialah algoritma hashing sensitif-lokalitas yang memetakan dokumen teks ke sidik jari biner berukuran tetap (misal 64-bit) sehingga dua dokumen yang hampir identik memiliki jarak Hamming kecil.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung kebutuhan RAM Bloom Filter untuk 1 miliar URL dengan peluang false positive p = 0,1% (membutuhkan ~14,4 bit/URL): Total_RAM ≈ 10^9 × 14,4 bit = 1,8 GB (bandingkan dengan Hash Table 1 miliar URL × 100 byte = 100 GB!).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sekitar 30% halaman web merupakan duplikat atau hampir duplikat (misal halaman cetak atau perbedaan banner tanggal). Dengan SimHash 64-bit, dua halaman dengan kemiripan 97% hanya berbeda di 2 bit (jarak Hamming = 2 ≤ ambang batas 3). Crawler langsung membuang halaman duplikat tersebut, menghemat 30% dari 500 TB = 150 TB ruang penyimpanan per bulan. Latihan: Bagaimana teknik membagi 64-bit SimHash menjadi 4 blok 16-bit membantu pencarian dokumen berjarak Hamming ≤ 3 cepat tanpa memindai miliaran entri?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: mekanisme deduplikasi dan ketahanan Web Crawler; proses pengindeksan mesin pencari (Inverted Index) disinggung pada Bab 7 dan Bab 13.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 12, Bab 13. Sumber: Alex Xu, System Design Interview Vol. 1 (2020) §9; Martin Kleppmann, Designing Data-Intensive Applications (2017) §3.</p>
<h4>Kesalahan umum</h4>
<p>Mengandalkan pencocokan string URL persis atau hash MD5 penuh untuk deduplikasi konten.</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Studi Kasus Inti II — News Feed, Sistem Notifikasi, &amp; Search Autocomplete</h2></summary>
<p><strong>Catatan:</strong> Menguasai pola penyebaran konten (fan-out) hibrida, pengiriman notifikasi jutaan perangkat, dan pencarian instan berbasis Trie.</p>
<details>
<summary><h3>A. Perancangan News Feed: Fanout-on-Write (Push) vs. Fanout-on-Read (Pull) &amp; Model Hibrida</h3></summary>
<p><strong>Catatan:</strong> Menyeimbangkan latensi baca beranda pengguna dengan beban tulis masif ketika akun selebritas memublikasikan unggahan baru.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan Fanout-on-Write, Fanout-on-Read, serta merancang arsitektur hibrida berdasar ambang jumlah pengikut.</p>
<h4>Poin bahasan</h4>
<ul><li>Fanout-on-Write (Push Model): saat pengguna menulis unggahan, pekerja mendorong post_id ke cache feed seluruh pengikutnya (baca instan O(1), tulis berat)</li><li>Masalah selebritas (Hotkey Fanout): 1 unggahan dari akun ber-30 juta pengikut memicu 30 juta penulisan Redis seketika</li><li>Fanout-on-Read (Pull Model): feed dirakit saat pengguna membuka beranda</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Fanout-on-Write ialah strategi pra-komputasi lini masa di mana setiap unggahan baru langsung disebarkan ke daftar cache milik seluruh pengikut penulisnya oleh pekerja asinkron.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bandingkan biaya tulis per unggahan: Push murni memakan F operasi tulis Redis (F = jumlah pengikut), sedangkan Model Hibrida membatasi F ≤ F_ambang (misal 10.000) dan menggabungkan k selebritas di memori saat baca.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika seorang selebritas dengan 20 juta pengikut mengunggah 1 foto, Push murni membutuhkan 20.000.000 operasi tulis ke Redis; pada kecepatan pekerja 100.000 tulis/detik, penyebaran membutuhkan 200 detik (lag &gt; 3 menit!). Dengan Model Hibrida (ambang 10.000 pengikut), unggahan selebritas hanya ditulis ke 1 daftar miliknya sendiri, lalu saat pengguna membuka beranda sistem cukup menggabungkan feed pra-komputasi miliknya dengan unggahan terbaru dari 3–5 selebritas yang ia ikuti dalam &lt; 15 ms. Latihan: Bagaimana cara menangani pengguna tidak aktif (tidak login selama 6 bulan) agar memori cache Redis tidak terbuang oleh fan-out Push?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: arsitektur distribusi feed; model pembelajaran mesin untuk perangkingan relevansi dibahas di buku ML Systems.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 6.C, Bab 10.A. Sumber: Alex Xu, System Design Interview Vol. 1 (2020) §11; Martin Kleppmann, Designing Data-Intensive Applications (2017) §1.</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan Fanout-on-Write murni untuk seluruh pengguna termasuk akun selebritas atau sebaliknya memakai Fanout-on-Read penuh untuk 100 juta pengguna.</p>
</details>
<details>
<summary><h3>B. Optimasi Cache News Feed, Pagination Berbasis Kursor, &amp; Peringkat (Ranking)</h3></summary>
<p><strong>Catatan:</strong> Menghindari duplikasi halaman atau item terlewat saat menggulir lini masa yang terus bertambah setiap detik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang penyimpanan cache News Feed berbasis ID ringkas serta mengimplementasikan Cursor-Based Pagination.</p>
<h4>Poin bahasan</h4>
<ul><li>Simpan hanya tuple (post_id, timestamp) berukuran 16 byte di Redis Sorted Set Feed Cache (hemat RAM), bukan seluruh objek JSON unggahan</li><li>Ambil objek unggahan lengkap secara batch (MGET) dari Post Cache / DB hanya untuk 20 item yang ditampilkan di layar</li><li>Mengapa Offset Pagination (LIMIT 20 OFFSET 40) gagal pada lini masa dinamis</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Cursor-Based Pagination ialah teknik penomoran halaman yang menggunakan penanda unik terurut (seperti timestamp atau Snowflake ID dari item terakhir halaman sebelumnya) sebagai titik awal kueri berikutnya, bukan indeks numerik offset.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kueri ZREVRANGEBYSCORE di Redis Sorted Set mengambil maksimal 20 item dengan skor &lt; cursor_terakhir pada kompleksitas O(log N + 20), terlepas dari seberapa dalam pengguna menggulir.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk 50 juta pengguna aktif yang tiap menyimpan maksimal 500 post_id di Feed Cache (16 byte per entri = 8 KB per pengguna), total RAM yang diperlukan ialah 50 × 10^6 × 8.000 B = 400 GB (~7 node Redis 64 GB), lebih hemat daripada menyimpan objek JSON lengkap 2 KB/postingan yang memakan 50 TB RAM! Pada offset pagination, jika 3 unggahan baru masuk sebelum pengguna membuka halaman 2, 3 item terakhir halaman 1 muncul ulang di halaman 2. Latihan: Hitung penghematan RAM jika ukuran entri di Feed Cache hanya 8 byte (Snowflake ID 64-bit saja karena sudah memuat timestamp) untuk 50 juta pengguna.</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: struktur cache feed dan pagination; algoritma feed ranking berbasis fitur pengguna tidak dibahas mendalam.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 11.D, Bab 4. Sumber: Alex Xu, System Design Interview Vol. 1 (2020) §11; Alex Xu &amp; Sahn Lam, System Design Interview Vol. 2 (2022) §10.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan seluruh isi teks, URL gambar, dan jumlah like dalam setiap salinan daftar feed jutaan pengikut (duplikasi data parah dan mustahil diperbarui saat jumlah like berubah).</p>
</details>
<details>
<summary><h3>C. Perancangan Sistem Notifikasi Multi-Kanal (APNs, FCM, SMS, Email) &amp; Deduplikasi</h3></summary>
<p><strong>Catatan:</strong> Mengirim jutaan notifikasi dorong, SMS, dan email per hari secara andal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang arsitektur antrean per kanal pada Sistem Notifikasi beserta mekanisme template, deduplikasi, dan rate limiting pengguna.</p>
<h4>Poin bahasan</h4>
<ul><li>Pemisahan antrean Kafka per kanal eksternal agar gangguan SMS tidak menyumbat push notification</li><li>Penggunaan Templat Notifikasi dan Layanan Preferensi Pengguna (opt-in/opt-out, Do Not Disturb)</li><li>Deduplikasi menggunakan notification_id unik di Redis dan pembatasan laju sisi penerima</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Sistem Notifikasi Multi-Kanal ialah platform terdistribusi yang menerima pemicu kejadian internal, memvalidasi preferensi serta batas frekuensi penerima, merakit templat pesan, dan mengirimkannya lewat penyedia pihak ketiga (APNs/FCM/SMS/Email).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Sediakan pekerja (workers) dan antrean terpisah untuk tiap penyedia eksternal agar isolasi kegagalan (bulkhead) berjalan: kegagalan latensi SMS 5 detik tidak memblokir pekerja FCM 50 ms.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah aplikasi mengirim 10 juta notifikasi promo sekaligus dalam 10 menit (~16.667 pesan/detik). Dengan memisahkan topik Kafka 'notif-push' dan 'notif-sms' serta memakai cache Redis untuk preferensi pengguna (hit rate 98%), 9,8 juta preferensi diperiksa di RAM (&lt; 0,5 ms) tanpa membebani PostgreSQL. Pekerja mengecek kunci dedup:notif_id sebelum memanggil FCM sehingga percobaan ulang akibat timeout jaringan tidak mengirim notifikasi ganda ke ponsel pengguna. Latihan: Mengapa panggilan sinkron langsung ke penyedia SMS/Email dari layanan utama (misal layanan Checkout) sangat berbahaya bagi latensi transaksi?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: perancangan backend pengiriman notifikasi berskala jutaan pesan; format payload spesifik protokol HTTP/2 APNs tidak dirinci.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 10.A, Bab 10.E, Bab 10.C. Sumber: Alex Xu, System Design Interview Vol. 1 (2020) §10; Roberto Vitillo, Understanding Distributed Systems (2022) §5.7.</p>
<h4>Kesalahan umum</h4>
<p>Menggabungkan seluruh pengiriman Push, SMS, dan Email dalam satu antrean tunggal tanpa pembatas laju sisi pengguna.</p>
</details>
<details>
<summary><h3>D. Perancangan Search Autocomplete (Typeahead): Trie Terdistribusi &amp; Pembobotan Frekuensi</h3></summary>
<p><strong>Catatan:</strong> Menampilkan 5 saran kueri terpopuler dalam waktu di bawah 100 milidetik pada setiap ketukan tombol keyboard pengguna.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang struktur data Trie yang diperkaya daftar top-k ter-cache di setiap simpul.</p>
<h4>Poin bahasan</h4>
<ul><li>Skala beban: 10 juta DAU × 10 pencarian/hari × 20 ketukan = 2 miliar ketukan/hari (~23.000 QPS rata-rata, Peak ~46.000 QPS)</li><li>Trie standar lambat jika harus menelusuri seluruh sub-pohon untuk mengurutkan frekuensi di setiap ketukan</li><li>Optimasi kunci: menyimpan daftar top-k (misal 5 istilah teratas beserta frekuensinya) langsung di setiap simpul prefiks → kueri menjadi O(panjang_prefiks) saja!</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Prefix Trie dengan Top-k Caching ialah varian pohon prefiks di mana setiap simpul menyimpan daftar k istilah pencarian terpopuler dari sub-pohonnya, sehingga pencarian saran membutuhkan konstan O(p) untuk prefiks sepanjang p.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dengan batas panjang prefiks p ≤ 50 dan k = 5 saran teratas per simpul, pencarian saran selalu selesai dalam ≤ 50 langkah penelusuran pointer RAM (&lt; 1 ms) tanpa melakukan pengurutan saat kueri tiba.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika kamus berisi 10 juta kueri unik sepanjang rata-rata 15 karakter (~150 MB teks mentah), menyimpannya dalam Trie dengan top-5 saran di setiap simpul memakan sekitar 1–2 GB RAM, sehingga seluruh Trie dapat dimuat utuh di RAM satu mesin atau di-shard berdasarkan 1–2 huruf pertama ('a'–'m' vs 'n'–'z'). Saat pengguna mengetik 'be', server langsung melompat 2 tingkat ke simpul 'be' dan mengembalikan 5 string yang sudah tersimpan di simpul tersebut. Latihan: Mengapa pemangkasan (sharding) Trie berdasarkan 1 huruf pertama ('a' sampai 'z' ke 26 server) menghasilkan distribusi beban yang sangat timpang?</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: perancangan struktur Trie di memori untuk Autocomplete; pembaruan asinkron data frekuensinya dibahas pada Bab 13.E.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 1.E, Bab 6. Sumber: Alex Xu, System Design Interview Vol. 1 (2020) §13; Martin Kleppmann, Designing Data-Intensive Applications (2017) §3.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan kueri SQL LIKE 'prefix%' langsung ke basis data SQL pada setiap ketukan keyboard pengguna.</p>
</details>
<details>
<summary><h3>E. Pembaruan Asinkron Trie (Agregasi MapReduce / Stream), Sharding Awalan, &amp; Cache Browser</h3></summary>
<p><strong>Catatan:</strong> Memperbarui bobot popularitas istilah pencarian tanpa mengganggu pembacaan latensi rendah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang pipeline pembaruan Trie di latar belakang (Data Gathering → Aggregation → Workers → Trie DB) dan mengoptimalkan sharding awalan.</p>
<h4>Poin bahasan</h4>
<ul><li>Pemisahan jalur baca (Trie Server di RAM, baca-saja) dari jalur tulis</li><li>Alur pembaruan: kumpulkan log pencarian → agregasi frekuensi tiap jam/hari → bangun potret Trie baru di pekerja → tukar versi (atomic swap / blue-green)</li><li>Sharding cerdas: pantau distribusi histori prefiks</li><li>Optimasi sisi klien &amp; peramban: debouncing 150–200 ms dan caching prefiks pendek via Cache-Control</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pembaruan Trie Berbasis Snapshot (Atomic Swap) ialah teknik membangun struktur Trie baru secara luring di pekerja terpisah lalu menggantikan penunjuk atau replika peladen atomik tanpa mengunci kueri baca produksi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dengan Debouncing 150–200 ms di sisi klien dan Cache-Control pada prefiks 1–2 huruf pertama, beban QPS yang mencapai peladen Autocomplete dapat dipangkas hingga 60–80%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan log pencarian harian berjumlah 2 miliar entri (~40 GB/hari). Alih-alih memperbarui simpul Trie langsung per ketukan (yang memicu 23.000 tulis/detik dan penguncian pohon), sistem mengumpulkan log, melakukan agregasi frekuensi tiap 15–60 menit di pipeline MapReduce/Flink, lalu memperbarui basis data Trie. Pada sisi klien, jika pengguna mengetik kata 'sistem' dalam 400 ms dengan debounce 150 ms, peramban cukup mengirim 1–2 permintaan API alih-alih 6 permintaan. Latihan: Bagaimana cara menghapus istilah pencarian ilegal atau berbahaya dari layanan Autocomplete dalam hitungan detik tanpa menunggu siklus build ulang Trie 1 jam?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: arsitektur pembaruan asinkron dan sharding Autocomplete; kode MapReduce tidak ditulis rinci.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 13, Bab 10. Sumber: Alex Xu, System Design Interview Vol. 1 (2020) §13; Martin Kleppmann, Designing Data-Intensive Applications (2017) §10–§11.</p>
<h4>Kesalahan umum</h4>
<p>Memutasi pohon Trie di RAM langsung (in-place update) pada tiap ketukan pencarian pengguna.</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Studi Kasus Inti III — Sistem Obrolan (Chat), Proximity Service, &amp; Leaderboard</h2></summary>
<p><strong>Catatan:</strong> Merancang sistem interaktif waktu nyata dengan koneksi persisten WebSocket, indeks spasial Geohash/Quadtree, dan papan peringkat Redis.</p>
<details>
<summary><h3>A. Protokol Komunikasi Real-Time: Polling, Long Polling, SSE, &amp; WebSocket</h3></summary>
<p><strong>Catatan:</strong> Memilih protokol komunikasi dua arah yang hemat sumber daya untuk pesan instan, notifikasi langsung, dan pembaruan lokasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan overhead jaringan dan pola koneksi antara HTTP Polling, Long Polling, SSE, dan WebSocket.</p>
<h4>Poin bahasan</h4>
<ul><li>Short Polling: klien bertanya tiap t detik</li><li>Long Polling: server menahan permintaan HTTP hingga ada pesan baru atau timeout, lalu klien langsung membuka permintaan baru</li><li>Server-Sent Events (SSE): aliran satu arah server → klien di atas HTTP standar</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>WebSocket ialah protokol komunikasi dua arah (full-duplex) persisten di atas satu koneksi TCP tunggal yang memungkinkan peladen maupun klien mengirim pesan kapan saja tanpa overhead header HTTP berulang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bandingkan overhead header HTTP (~500–800 byte per permintaan) dengan frame WebSocket (2–6 byte per pesan). Untuk 100 juta pesan/hari, WebSocket menghemat puluhan gigabita overhead header.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika 1 juta pengguna memakai Short Polling setiap 2 detik, server menerima 500.000 permintaan HTTP/detik meskipun 99% mengembalikan respons kosong! Dengan WebSocket, 1 juta koneksi persisten dipertahankan asinkron (menggunakan epoll/kqueue di ~10–20 server Gateway berkapasitas 50.000–100.000 koneksi/mesin) dan hanya mengirim paket saat ada pesan nyata. Latihan: Mengapa sistem notifikasi satu arah atau streaming dasbor pemantauan sering lebih memilih SSE daripada WebSocket?</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: pemilihan protokol komunikasi waktu nyata di tingkat sistem; frame biner RFC 6455 tidak dirinci.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 14.B, Bab 14.D. Sumber: Alex Xu, System Design Interview Vol. 1 (2020) §12; Roberto Vitillo, Understanding Distributed Systems (2022) §2, §5.</p>
<h4>Kesalahan umum</h4>
<p>Memakai HTTP Short Polling berinterval 1 detik untuk aplikasi obrolan berjuta-juta pengguna atau lupa mempertahankan tabel pemetaan user_id → server_websocket.</p>
</details>
<details>
<summary><h3>B. Arsitektur Chat System (WhatsApp/Slack): Presence Service, Pesan 1-on-1, &amp; Grup Besar</h3></summary>
<p><strong>Catatan:</strong> Merutekan pesan instan antar-jutaan koneksi stateful, mengelola status online/offline, dan menghindari badai grup raksasa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang alur pengiriman pesan 1-on-1 dan grup serta mendesain Presence Service yang tahan terhadap putus-nyambung jaringan.</p>
<h4>Poin bahasan</h4>
<ul><li>Lapisan Stateful vs. Lapisan Stateless</li><li>Alur Pesan 1-on-1: Pengirim → Chat Server A → Antrean Pesan / Router → Chat Server B (jika online) atau Push Notification (jika offline)</li><li>Grup Kecil (≤ 500 anggota) memakai fan-out ke kotak masuk tiap anggota, sedangkan Grup Besar (&gt; 500 anggota) memakai model tarik (pull) dari riwayat kanal</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Presence Service ialah subsistem yang melacak status ketersediaan waktu nyata pengguna (online/offline/last_seen) berdasarkan sinyal detak jantung dari koneksi aktif dan menyiarkannya ke daftar kontak terkait.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk mencegah badai status online pada pengguna dengan K teman (jika semua 500 teman serentak menerima push status tiap 5 detik), gunakan model fan-out status hanya saat pengguna membuka daftar kontak (lazy fetch) atau pub/sub terbatas.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan 1 pengguna dengan 300 teman masuk ke jaringan kereta bawah tanah dan sinyalnya putus-nyambung 10 kali dalam 2 menit. Tanpa grace period pada heartbeat (misal interval 5 detik dengan ambang timeout 30 detik), status pengguna berubah online-offline 20 kali dan mengirim 20 × 300 = 6.000 notifikasi status sia-sia. Dengan grace period 30 detik, status tetap 'online' hingga benar-benar terputus melampaui 30 detik. Latihan: Bagaimana Chat Server A mengetahui Chat Server mana yang saat ini memegang koneksi WebSocket aktif milik Pengguna B?</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: arsitektur routing pesan dan Presence Service; enkripsi End-to-End (Signal Protocol) di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 14.A, Bab 13.A. Sumber: Alex Xu, System Design Interview Vol. 1 (2020) §12; Alex Xu &amp; Sahn Lam, System Design Interview Vol. 2 (2022) §2.</p>
<h4>Kesalahan umum</h4>
<p>Menaruh informasi koneksi WebSocket hanya di memori lokal tiap Chat Server tanpa mendaftarkan pemetaan user_id → chat_server_id di Redis/Service Discovery.</p>
</details>
<details>
<summary><h3>C. Penyimpanan &amp; Sinkronisasi Multi-Perangkat pada Chat System (Sequence ID &amp; Message Sync)</h3></summary>
<p><strong>Catatan:</strong> Menjamin urutan pesan tampil konsisten di ponsel, tablet, dan peramban web.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang skema penyimpanan Wide-Column serta mekanisme sinkronisasi antar-perangkat menggunakan Sequence ID per kanal.</p>
<h4>Poin bahasan</h4>
<ul><li>Pemilihan basis data pesan: Wide-Column Store (Cassandra/HBase)</li><li>Skema kunci: Partition Key = channel_id (atau hash(userA, userB) untuk 1-on-1), Clustering Key = message_id DESC</li><li>Mengapa jam fisik tidak boleh menentukan urutan pesan: gunakan Sequence ID / Snowflake ID yang monoton naik per kanal</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Per-Channel Sequence ID ialah nomor urut lokal (atau ID Snowflake terurut waktu) yang dihasilkan di peladen untuk setiap pesan dalam sebuah ruang obrolan sehingga seluruh perangkat klien menyepakati urutan tampil yang identik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Saat perangkat membuka aplikasi, ia mengirim GET /sync?channel_id=C&amp;after_seq_id=S_lokal sehingga basis data cukup memindai rentang terurut (S_lokal, ∞) pada satu partisi C.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pengguna membuka chat di ponsel (cur_max_seq_id = 1.050) dan laptop (terakhir aktif kemarin, cur_max_seq_id = 890). Ketika laptop menyala, ia mengirim permintaan sinkronisasi dengan after_seq_id = 890 untuk setiap kanal aktifnya. Wide-Column Store langsung mengambil tepat 160 pesan baru (891 s.d. 1.050) dari satu partisi disk berurutan dalam ~2 ms tanpa memindai seluruh riwayat jutaan pesan lama. Latihan: Mengapa cukup memiliki keunikan Sequence ID per ruang obrolan (lokal per channel_id), bukan harus berurutan ketat global di seluruh dunia?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: penyimpanan dan sinkronisasi pesan teks multi-perangkat; penyimpanan media lampiran menggunakan Object Storage + CDN (Bab 15).</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 7.C, Bab 11.D. Sumber: Alex Xu, System Design Interview Vol. 1 (2020) §12; Martin Kleppmann, Designing Data-Intensive Applications (2017) §2, §5.</p>
<h4>Kesalahan umum</h4>
<p>Memakai tabel SQL tunggal dengan kueri ORDER BY created_at dari timestamp perangkat pengirim.</p>
</details>
<details>
<summary><h3>D. Proximity Service &amp; Nearby Friends: Geohash, Quadtree, &amp; Indeks Spasial Google S2</h3></summary>
<p><strong>Catatan:</strong> Menemukan seluruh restoran atau teman dalam radius 5 km dari lokasi GPS pengguna secara instan di antara ratusan juta titik koordinat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan Geohash, Quadtree, dan Google S2 untuk pengindeksan spasial 2D.</p>
<h4>Poin bahasan</h4>
<ul><li>Mengapa indeks B-Tree 2D lambat karena harus memotong irisan dua daftar besar</li><li>Geohash: memetakan koordinat (lat, lon) 2D menjadi string 1D base32</li><li>Masalah Boundary Edge pada Geohash: dua titik berjarak 50 meter di sisi berseberangan garis tengah punya prefiks berbeda → wajib periksa sel saat ini + 8 sel tetangga!</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Geohash ialah sistem pengkodean spasial hierarkis yang membagi permukaan bumi menjadi kisi persegi panjang berulang dan menyandikannya ke dalam string 1D berbasis kurva Z-order.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk pencarian radius R menggunakan Geohash, pilih panjang string presisi L yang ukuran selnya sedikit lebih besar dari R (misal L = 6 ≈ 1,2 km × 0,6 km; L = 5 ≈ 4,9 km × 4,9 km), lalu kueri 9 sel (1 sel pusat + 8 tetangga).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah layanan direktori bisnis memiliki 200 juta lokasi toko. Jika setiap toko disimpan dengan pasangan (geohash_6, business_id) (~24 byte), seluruh indeks geospasial hanya memakan ~4,8 GB RAM di Redis atau Quadtree tunggal. Saat pengguna mencari restoran dalam radius 2 km, sistem menghitung Geohash panjang 5 milik pengguna plus 8 sel tetangganya (total 9 key di Redis MGET), lalu menyaring jarak pasti (Haversine) dari ~150 kandidat dalam &lt; 5 ms. Latihan: Mengapa arsitektur Nearby Friends (posisi pengguna bergerak tiap 30 detik) lebih cocok memakai Redis Pub/Sub + pembaruan lokasi daripada membangun ulang Quadtree statis?</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: indeks spasial 2D dan perbandingan strategi spasial; rumus trigonometri bola Haversine tidak diturunkan penuh.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 6, Bab 10.A. Sumber: Alex Xu &amp; Sahn Lam, System Design Interview Vol. 2 (2022) §1–§2; Martin Kleppmann, Designing Data-Intensive Applications (2017) §3.</p>
<h4>Kesalahan umum</h4>
<p>Hanya mengkueri tepat 1 sel Geohash tempat pengguna berada sehingga restoran berjarak 100 meter di seberang batas grid tidak pernah muncul di hasil pencarian.</p>
</details>
<details>
<summary><h3>E. Real-Time Gaming Leaderboard: Redis Sorted Set (ZADD/ZREVRANGE) &amp; Sharding Jutaan Pemain</h3></summary>
<p><strong>Catatan:</strong> Menampilkan peringkat 10 pemain teratas sekaligus posisi peringkat diri sendiri waktu nyata di antara puluhan juta pemain.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggunakan Redis Sorted Set pada skala jutaan pemain serta merancang strategi sharding jika satu node Redis tidak lagi mencukupi.</p>
<h4>Poin bahasan</h4>
<ul><li>Struktur internal Redis Sorted Set (ZSET): kombinasi Hash Table (pemetaan user_id → skor di O(1)) dan Skip List (terurut berdasarkan skor di O(log N))</li><li>Operasi utama: ZINCRBY (perbarui skor O(log N)), ZREVRANGE 0 9 (ambil Top-10 di O(log N + 10)), dan ZREVRANK (cek peringkat sendiri di O(log N))</li><li>Kapasitas 1 node Redis: 25 juta pemain × ~64 byte/entri ≈ 1,6 GB RAM (masih muat di 1 node Redis!)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Redis Sorted Set (ZSET) ialah struktur data dalam memori yang memelihara kumpulan anggota unik terurut berdasarkan skor numerik menggunakan Skip List dan Hash Table bersamaan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika papan peringkat dipecah dengan Hash Partitioning ke S shard, untuk mencari Top-K global cukup ambil Top-K dari tiap S shard (total S·K kandidat) lalu gabungkan dengan Min-Heap ukuran K di O(S·K log K).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah turnamen memiliki 10 juta pemain aktif dengan puncak 50.000 pembaruan skor/detik. Satu node Redis ZSET hanya memakan ~650 MB RAM untuk 10 juta entri dan sanggup memproses ZINCRBY serta ZREVRANK di O(log2(10^7)) ≈ 23 lompatan Skip List (&lt; 0,2 ms). Jika berkembang ke 500 juta pemain, memecah berdasarkan rentang skor tetap (0–999, 1000–1999, dst.) memungkinkan Top-10 global diambil langsung dari shard rentang tertinggi tanpa Scatter-Gather. Latihan: Mengapa pada Hash Partitioning kita harus menjaga agar penghitungan ZREVRANK pemain tertentu tidak sering dilakukan langsung di setiap layar?</p>
<h4>Batas Cakupan</h4>
<p>Menutup Studi Kasus Inti III Bab 14; kode Skip List dari nol dibahas di buku struktur data.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 4, Bab 6. Sumber: Alex Xu &amp; Sahn Lam, System Design Interview Vol. 2 (2022) §10; Alex Xu, System Design Interview Vol. 1 (2020) §5.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan kueri SQL SELECT COUNT(*) FROM scores WHERE score &gt; my_score pada tabel 10 juta baris setiap kali pengguna membuka halaman peringkat.</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Studi Kasus Sistem Penyimpanan &amp; Media — S3-like Object Storage, Google Drive, &amp; YouTube</h2></summary>
<p><strong>Catatan:</strong> Merancang sistem berkas berskala eksabita yang hemat ruang via Erasure Coding, sinkronisasi delta blok, dan alur transcoding video.</p>
<details>
<summary><h3>A. S3-like Object Storage: Pemisahan Metadata Store &amp; Data Store serta Erasure Coding</h3></summary>
<p><strong>Catatan:</strong> Menyimpan triliunan objek biner tak terstruktur dengan durabilitas 11 nines (99,999999999%).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memisahkan arsitektur Metadata Store dan Data Store serta menghitung penghematan ruang dan toleransi gagal pada Erasure Coding.</p>
<h4>Poin bahasan</h4>
<ul><li>Arsitektur berlapis: API Service → Metadata Store + Data Store (Append-Only Volume Files)</li><li>Mengapa jutaan berkas kecil menyiksa sistem berkas OS (kehabisan inode): gabungkan objek ke dalam berkas kontainer besar (misal ukuran blok/volume 10 GB) dengan indeks offset</li><li>Replikasi 3× (overhead 200%, tahan 2 gagal) vs. Reed-Solomon Erasure Coding (k + m): pecah data menjadi k fragmen + m fragmen paritas</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Erasure Coding (k, m) ialah teknik perlindungan data yang membagi objek menjadi k bagian data dan menghitung m bagian paritas (total k + m fragmen) sehingga objek asli dapat direkonstruksi utuh dari sembarang k fragmen yang tersisa.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung rasio overhead penyimpanan Erasure Coding (k, m): Overhead = m / k, dan total ruang fisik = (k + m) / k × Ukuran_asli, dengan toleransi kegagalan hingga m disk/node sekaligus.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk menyimpan 100 TB data dingin, Replikasi 3× membutuhkan 300 TB ruang cakram (overhead 200%) dan tahan 2 kegagalan. Dengan Reed-Solomon Erasure Coding (8, 4) (8 fragmen data + 4 paritas), sistem justru tahan hingga 4 kegagalan disk serentak (2× lebih tangguh!) namun hanya memakan (8 + 4)/8 × 100 TB = 150 TB ruang cakram (overhead hanya 50%, menghemat 150 TB atau 50% biaya penyimpanan). Latihan: Hitung persentase overhead ruang dan batas toleransi kegagalan disk untuk skema Erasure Coding (10, 4).</p>
<h4>Batas Cakupan</h4>
<p>Fokus: arsitektur Object Storage dan perhitungan overhead Erasure Coding; aljabar medan hingga Galois Field GF(2^w) di balik Reed-Solomon tidak diturunkan.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 15.B, Bab 15.C. Sumber: Alex Xu &amp; Sahn Lam, System Design Interview Vol. 2 (2022) §9; Martin Kleppmann, Designing Data-Intensive Applications (2017) §3.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan ratusan juta file kecil langsung sebagai berkas terpisah di direktori Linux ext4 atau memaksa memakai replikasi 3× untuk arsip data dingin eksabita.</p>
</details>
<details>
<summary><h3>B. Google Drive: Block-Level Delta Sync, Deduplication, &amp; Penanganan Konflik Berkas</h3></summary>
<p><strong>Catatan:</strong> Menghemat 90% bandwidth unggahan saat pengguna hanya menyunting beberapa baris dalam dokumen atau presentasi berukuran 50 MB.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang mekanisme pemecahan blok (chunking), kompresi, deduplikasi berbasis hash SHA-256, dan resolusi konflik suntingan.</p>
<h4>Poin bahasan</h4>
<ul><li>Block-Level Sync: memotong berkas di klien menjadi blok berukuran tetap (misal 4 MB) atau berbasis konten (Rolling Hash)</li><li>Delta Sync: saat berkas disunting, klien cukup mengunggah blok yang nilai hash SHA-256-nya berubah saja</li><li>Deduplication global/per-pengguna: jika blok ber-hash SHA-256 sama sudah ada di Data Store, lewati unggahan</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Block-Level Delta Sync ialah teknik sinkronisasi berkas yang membagi berkas menjadi potongan blok terindeks hash sehingga hanya blok yang termodifikasi yang perlu ditransfer melalui jaringan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika berkas berukuran S terbagi menjadi N = ⌈S / B⌉ blok berukuran B dan hanya c blok berubah, penghematan bandwidth ialah (1 - c/N) × 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Seorang desainer menyunting 1 slide dalam berkas presentasi berukuran 40 MB yang terbagi menjadi 10 blok berukuran 4 MB. Tanpa Delta Sync, setiap menekan tombol simpan aplikasi harus mengunggah ulang 40 MB. Dengan Delta Sync, hanya 1 blok (4 MB) yang berubah hash SHA-256-nya yang diunggah, menghemat 90% bandwidth dan mempercepat sinkronisasi 10× lipat. Latihan: Mengapa pemotongan blok berukuran tetap 4 MB gagal menghemat bandwidth jika pengguna menyisipkan 1 byte di baris paling awal sebuah file teks 40 MB, dan bagaimana Content-Defined Chunking (Rolling Hash) mengatasinya?</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: arsitektur penyimpanan dan sinkronisasi klien-server Google Drive; algoritma CRDT penyuntingan teks real-time (Google Docs) telah dibahas di Bab 8.E.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 15.A, Bab 15.D. Sumber: Alex Xu, System Design Interview Vol. 1 (2020) §15; Martin Kleppmann, Designing Data-Intensive Applications (2017) §5.</p>
<h4>Kesalahan umum</h4>
<p>Mengunggah ulang keseluruhan berkas utuh setiap kali ada perubahan kecil atau menimpa diam-diam suntingan luring pengguna lain dengan LWW.</p>
</details>
<details>
<summary><h3>C. YouTube / Streaming Video: Transcoding Pipeline (DAG), ABR (HLS/DASH), &amp; CDN</h3></summary>
<p><strong>Catatan:</strong> Mengubah satu video mentah beresolusi 4K menjadi berbagai ukuran layar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang alur pemrosesan video paralel berbasis DAG dan menjelaskan mekanisme Adaptive Bitrate Streaming (ABR).</p>
<h4>Poin bahasan</h4>
<ul><li>Mengapa video dipecah per Group of Pictures (GOP) pendek (2–10 detik) sebelum di-transcode paralel oleh ratusan pekerja</li><li>Transcoding Pipeline berbasis DAG: Inspeksi → Pemecahan Video/Audio → Encoding paralel (360p, 720p, 1080p, 4K) → Penggabungan/Watermark</li><li>Adaptive Bitrate Streaming (HLS/DASH): video dipotong menjadi segmen .ts/.m4s berdurasi beberapa detik dengan file manifest .m3u8/.mpd</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Adaptive Bitrate Streaming (ABR) ialah teknologi pengaliran media di mana sumber video dikodekan ke dalam beberapa tingkatan bitrate dan dipecah menjadi segmen pendek, sehingga pemutar video otomatis memilih kualitas segmen terbaik sesuai lebar pita jaringan terkini.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika 1 video berdurasi 60 menit (3.600 detik) dipotong menjadi segmen GOP 5 detik (720 segmen) dan diproses oleh 60 pekerja paralel, waktu transcoding turun mendekati 60× lebih cepat (plus overhead sinkronisasi DAG).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah video mentah 4K berukuran 4 GB diunggah ke platform. Sistem memecahnya menjadi 360 segmen @10 detik dan menyebarkannya ke klaster pekerja DAG untuk menghasilkan 4 profil bitrate: 360p (0,5 Mbps), 720p (2,5 Mbps), 1080p (5 Mbps), dan 4K (15 Mbps). Saat penonton masuk ke area sinyal lemah (1,5 Mbps), pemutar HLS langsung meminta segmen berikutnya pada kualitas 360p (0,5 Mbps) dalam &lt; 1 detik tanpa menghentikan pemutaran. Latihan: Hitung total ruang penyimpanan yang diperlukan untuk 1 juta jam video baru per hari jika rata-rata gabungan semua profil bitrate memakan 1,5 GB per jam video.</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: arsitektur backend distribusi dan transcoding video; algoritma kompresi codec H.264/AV1 di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 3.B, Bab 10.A, Bab 15.A. Sumber: Alex Xu, System Design Interview Vol. 1 (2020) §14; Alex Xu &amp; Sahn Lam, System Design Interview Vol. 2 (2022) §9.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba mengonversi satu berkas video 2 jam secara tunggal di satu server atau mengirim satu berkas MP4 utuh berkapasitas 2 GB langsung dari server aplikasi tanpa CDN dan segmen ABR.</p>
</details>
<details>
<summary><h3>D. Optimasi Unggah Berkas Besar (Multipart Upload &amp; Presigned URL)</h3></summary>
<p><strong>Catatan:</strong> Menghindari kemacetan server API akibat aliran biner berukuran gigabita.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang mekanisme Presigned URL langsung ke Object Storage dan protokol Multipart Upload dengan kemampuan resume.</p>
<h4>Poin bahasan</h4>
<ul><li>Anti-Pattern: melewatkan unggahan video 5 GB melalui server aplikasi backend (menghabiskan bandwidth 2× dan memblokir thread server API)</li><li>Presigned URL: server aplikasi hanya memverifikasi autentikasi lalu menerbitkan URL bertanda tangan kriptografis ber-TTL singkat</li><li>Multipart Upload: memecah berkas 5 GB menjadi 500 bagian @10 MB yang diunggah paralel dan dapat dilanjutkan (resumable) jika putus di bagian ke-312</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Presigned URL ialah URL sementara yang ditandatangani secara kriptografis oleh server berwenang untuk memberi izin terbatas kepada klien mengunggah atau mengunduh satu objek spesifik langsung ke penyimpanan objek tanpa melewati server API.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada Multipart Upload ukuran berkas S dengan ukuran bagian P dan koneksi paralel C, jumlah bagian ialah N = ⌈S / P⌉; jika 1 bagian gagal, biaya kirim ulang maksimal hanya P (misal 10 MB), bukan seluruh S.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika 5.000 pengguna serentak mengunggah video 1 GB melalui server API ber-NIC 10 Gbps, lalu lintas masuk (5.000 × 1 GB) membanjiri server API dan melumpuhkan seluruh permintaan ringan seperti login. Dengan Presigned URL + Multipart Upload (bagian 10 MB, 4 utas paralel per klien), server API hanya memproses metadata JSON &lt; 1 KB (tuntas dalam 5 ms), sementara aliran 5 TB data mengalir langsung ke infrastruktur Object Storage yang elastis. Latihan: Mengapa TTL pada Presigned URL untuk unggah harus dibatasi singkat (misal 15 menit) dan disertai pembatasan Content-Length?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: pola unggah langsung berskala besar; spesifikasi kriptografi AWS Signature V4 di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 15.B, Bab 15.C. Sumber: Alex Xu, System Design Interview Vol. 1 (2020) §14–§15; Alex Xu &amp; Sahn Lam, System Design Interview Vol. 2 (2022) §9.</p>
<h4>Kesalahan umum</h4>
<p>Mengirim payload biner video atau lampiran puluhan megabita lewat REST API JSON Base64 ke server aplikasi sebelum meneruskannya ke S3.</p>
</details>
<details>
<summary><h3>E. Manajemen Versi, Garbage Collection Blok Yatim, &amp; Keamanan Akses Konten</h3></summary>
<p><strong>Catatan:</strong> Mencegah kebocoran ruang penyimpanan akibat blok data tak terpakai.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang tabel versi objek dan pembersihan asinkron blok yatim (orphan blocks) menggunakan Reference Counting dan Grace Period.</p>
<h4>Poin bahasan</h4>
<ul><li>Manajemen Versi (Versioning): tiap suntingan membuat rekaman versi baru (daftar block_id)</li><li>Blok Yatim (Orphan Blocks): blok yang tidak lagi dirujuk oleh versi berkas mana pun setelah penghapusan atau kedaluwarsa retensi</li><li>Garbage Collection Aman: gunakan Reference Counting di Metadata DB + Masa Tenggang (Grace Period misal 7 hari) sebelum penghapusan fisik oleh pekerja latar</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Garbage Collection Blok Yatim ialah proses latar belakang periodik yang mengidentifikasi dan menghapus blok fisik di Data Store yang memiliki jumlah referensi nol di Metadata Store setelah melewati masa tenggang aman.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jangan pernah langsung menghapus blok saat reference_count mencapai 0 karena balapan dengan unggahan deduplikasi baru; tandai deleted_at = NOW() dan hapus fisik hanya jika NOW() - deleted_at &gt; T_grace.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dalam sistem Object Storage 10 PB, sekitar 2% data (~200 TB) menjadi blok yatim setiap bulan akibat penghapusan berkas dan deduplikasi. Pekerja GC memindai tabel blok berstatus orphan &gt; 7 hari di luar jam sibuk (pukul 02.00–05.00) dengan batasan kecepatan I/O (throttling) agar tidak mengganggu latensi baca pengguna aktif, membebaskan kembali 200 TB kapasitas cakram per bulan. Latihan: Mengapa penghapusan fisik blok yatim wajib dibatasi lajunya (rate-limited) di klaster produksi?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: pengelolaan versi, GC blok yatim, dan kontrol akses konten; mekanisme DRM enkripsi video tingkat perangkat keras tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 15, Bab 16. Sumber: Alex Xu &amp; Sahn Lam, System Design Interview Vol. 2 (2022) §9; Alex Xu, System Design Interview Vol. 1 (2020) §15.</p>
<h4>Kesalahan umum</h4>
<p>Menghapus blok data sinkron tepat ketika pengguna menekan tombol hapus atau menaruh URL file privat langsung di CDN publik tanpa tanda tangan TTL.</p>
</details>
</details>
<details>
<summary><h2>Bab 16: Studi Kasus Transaksional &amp; Konsistensi Ketat — Hotel Reservation, Payment, &amp; Digital Wallet</h2></summary>
<p><strong>Catatan:</strong> Menjamin akurasi saldo dan inventaris tanpa overbooking maupun transaksi ganda menggunakan penguncian, buku besar ganda, dan Event Sourcing.</p>
<details>
<summary><h3>A. Hotel Reservation System: Mencegah Overbooking dengan Pessimistic vs. Optimistic Locking</h3></summary>
<p><strong>Catatan:</strong> Mengamankan reservasi kamar hotel saat ratusan pengguna berebut memesan kamar terakhir pada tanggal yang sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan Pessimistic Locking, Optimistic Locking (kolom versi), dan batasan SQL CHECK terhadap risiko overbooking.</p>
<h4>Poin bahasan</h4>
<ul><li>Skala &amp; kebutuhan konsistensi ACID ketat pada reservasi inventaris kamar hotel</li><li>Pessimistic Locking: mengunci baris inventaris selama transaksi berjalan</li><li>Optimistic Locking (kolom version): UPDATE room_inventory SET total_reserved = total_reserved + 1, version = version + 1 WHERE hotel_id = ? AND date = ? AND version = ? AND total_reserved + 1 &lt;= total_inventory</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Optimistic Locking ialah teknik pengendalian konkurensi yang memeriksa apakah nomor versi rekaman tidak berubah sejak dibaca sebelum melakukan pembaruan, alih-alih menahan kunci baris selama durasi transaksi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan kondisi atomik: UPDATE inventory SET reserved = reserved + 1 WHERE date = D AND reserved &lt; total_room. Jika jumlah baris terpengaruh (rows_affected) = 0, langsung tolak dengan status kamar habis.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada hari libur nasional, 50 pengguna bersamaan mencoba memesan 1 kamar tersisa pada tanggal 25 Desember (total_inventory = 100, total_reserved = 99). Dengan Optimistic Locking berkolom version = 42, hanya 1 transaksi yang pertama mengeksekusi UPDATE ... WHERE version = 42 AND total_reserved &lt; 100 yang mendapat rows_affected = 1 (version naik ke 43, reserved = 100); 49 transaksi sisanya mendapat rows_affected = 0 dan ditolak seketika tanpa mengunci tabel. Latihan: Kapan Pessimistic Locking lebih cocok daripada Optimistic Locking meskipun keduanya mencegah overbooking?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: pencegahan overbooking pada reservasi; strategi overbooking komersial maskapai (kuota +10%) hanya disinggung sebagai parameter konfigurasi total_inventory.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 9.A, Bab 7.D. Sumber: Alex Xu &amp; Sahn Lam, System Design Interview Vol. 2 (2022) §7; Martin Kleppmann, Designing Data-Intensive Applications (2017) §7.</p>
<h4>Kesalahan umum</h4>
<p>Membaca sisa kamar dengan SELECT di kode aplikasi lalu mengurangi stok pada kueri UPDATE terpisah tanpa WHERE version atau FOR UPDATE.</p>
</details>
<details>
<summary><h3>B. Payment System: Idempotency Key, Payment Service Provider (PSP), &amp; Rekonsiliasi</h3></summary>
<p><strong>Catatan:</strong> Memastikan pembayaran kartu kredit atau transfer bank tidak pernah terdebet dua kali akibat tombol klik ganda atau timeout jaringan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang alur Pay-in dan Pay-out, penerapan Idempotency Key, webhook asinkron, serta rekonsiliasi pembayaran.</p>
<h4>Poin bahasan</h4>
<ul><li>Dua alur utama: Pay-in (pembeli → sistem) dan Pay-out (sistem → penjual), berkomunikasi ke PSP eksternal (Stripe/Midtrans)</li><li>Idempotency Key (UUID per checkout): header HTTP yang memastikan percobaan ulang API mengembalikan respons transaksi awal</li><li>Asynchronous Payment Callback (Webhook) untuk mengatasi keterlambatan penyelesaian pembayaran dari bank</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Idempotency Key pada sistem pembayaran ialah pengenal unik yang dihasilkan klien per niat pembayaran sehingga server pembayaran dapat mengenali pengiriman ulang permintaan yang sama dan mengembalikan hasil transaksi sebelumnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Simpan idempotency_key sebagai UNIQUE INDEX pada tabel payment_order; pada permintaan duplikat, kembalikan status tersimpan (misal 200 OK atau 409 Conflict jika masih in-flight) tanpa memanggil API PSP.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pembeli menekan 'Bayar Rp500.000' namun koneksi terputus tepat setelah PSP menyetujui kartu sebelum respons tiba di ponsel. Klien otomatis mengirim ulang permintaan dengan Idempotency-Key = 'pay_881a' setelah 3 detik. Server melihat 'pay_881a' sudah berstatus SUCCEEDED di basis data sehingga langsung mengembalikan bukti sukses tanpa menagih Rp500.000 kedua kalinya. Malam harinya, job rekonsiliasi memverifikasi 100.000 baris settlement PSP cocok 100% dengan ledger internal. Latihan: Mengapa sistem pembayaran tetap wajib menjalankan Rekonsiliasi harian dengan laporan Settlement PSP meskipun Idempotency Key dan Outbox Pattern sudah dipasang?</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: arsitektur orkestrasi pembayaran skala besar; standar kepatuhan kartu PCI-DSS tidak dirinci di level infrastruktur fisik.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 10.C, Bab 9.C, Bab 10.E. Sumber: Alex Xu &amp; Sahn Lam, System Design Interview Vol. 2 (2022) §11; Roberto Vitillo, Understanding Distributed Systems (2022) §5.7.</p>
<h4>Kesalahan umum</h4>
<p>Mengandalkan satu kolom status boolean 'is_paid' yang langsung ditimpa tanpa jejak status transisi (INIT → PENDING → SUCCESS/FAILED) dan tanpa rekonsiliasi.</p>
</details>
<details>
<summary><h3>C. Buku Besar Ganda (Double-Entry Ledger) untuk Audit Keuangan Tanpa Selisih</h3></summary>
<p><strong>Catatan:</strong> Mencatat setiap pergerakan uang dalam dua baris berpasangan (debet dan kredit).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang skema Double-Entry Ledger yang tak dapat diubah (immutable) dan memverifikasi invariannya.</p>
<h4>Poin bahasan</h4>
<ul><li>Mengapa tabel saldo tunggal (UPDATE accounts SET balance = balance - 100) tidak cukup untuk audit keuangan</li><li>Prinsip Double-Entry Accounting: setiap transfer Rp100.000 dari Akun A ke Akun B menghasilkan 2 baris tak dapat diubah: (A, -100.000) dan (B, +100.000)</li><li>Invarian Mutlak Ledger: jumlah seluruh entri debet dan kredit dalam satu transaksi (dan global) wajib tepat sama dengan 0</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Double-Entry Ledger ialah sistem pencatatan akuntansi terkomputerisasi di mana setiap transaksi keuangan direkam sebagai sekumpulan baris debet dan kredit yang berjumlah tepat nol pada tabel buku besar append-only.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Verifikasi invarian setiap transaksi T: ∑_{e ∈ T} jumlah(e) = 0. Saldo akun A pada titik waktu t ialah akumulasi baris entri ditambah snapshot saldo periodik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pembeli membayar pesanan Rp250.000 (potongan biaya platform Rp10.000 dan hak penjual Rp240.000). Ledger mencatat 3 baris dalam 1 transaksi ACID: [Akun Pembeli: -250.000], [Akun Penjual: +240.000], [Akun Pendapatan Platform: +10.000]. Penjumlahan ketiganya = -250.000 + 240.000 + 10.000 = 0. Jika terjadi pengembalian dana, sistem menulis 3 baris kebalikannya tanpa menghapus histori lama. Latihan: Bagaimana cara mempercepat kueri pengecekan saldo terkini pada tabel Ledger jika seorang pedagang telah memiliki 10 juta baris transaksi?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: perancangan skema Double-Entry Ledger untuk transaksi sistem; aturan perpajakan akuntansi komersial di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 16.B, Bab 16.D. Sumber: Alex Xu &amp; Sahn Lam, System Design Interview Vol. 2 (2022) §11–§12; Martin Kleppmann, Designing Data-Intensive Applications (2017) §7, §11.</p>
<h4>Kesalahan umum</h4>
<p>Mengizinkan perintah SQL UPDATE atau DELETE pada tabel transaksi keuangan demi memperbaiki kesalahan pencatatan.</p>
</details>
<details>
<summary><h3>D. Digital Wallet: Arsitektur Event Sourcing &amp; Raft State Machine untuk Saldo Konsisten</h3></summary>
<p><strong>Catatan:</strong> Mencapai throughput ratusan ribu transaksi saldo per detik dengan konsistensi ketat dan jejak audit penuh menggunakan Event Sourcing.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan gabungan Event Sourcing, CQRS, dan State Machine Replication (Raft) pada perancangan Digital Wallet.</p>
<h4>Poin bahasan</h4>
<ul><li>Keterbatasan basis data SQL terdistribusi (2PC) saat transaksi dompet mencapai 1.000.000 TPS</li><li>Event Sourcing: jangan simpan hanya state saldo akhir, simpan urutan event perintah (Command → Event) yang deterministik di append-only log</li><li>CQRS: jalur tulis memvalidasi &amp; mencatat event ke log, sedangkan jalur baca melayani kueri dari proyeksi saldo</li><li>Reproducibility &amp; audit penuh: rekonstruksi saldo kapan pun melalui replay log dan snapshot periodik</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Event Sourcing ialah pola arsitektur penyimpanan di mana seluruh perubahan keadaan aplikasi direkam sebagai urutan kejadian (event) tak dapat diubah, dan keadaan terkini diperoleh dengan memutar ulang (replay) log kejadian tersebut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk memulihkan state setelah restart tanpa memutar ulang miliaran event dari hari pertama, simpan Snapshot periodik setiap K event (misal setiap 100.000 event) sehingga pemulihan hanya memutar ulang sisa event setelah snapshot terakhir.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah layanan Digital Wallet melayani 100.000 transfer/detik. Menggunakan 2PC lintas partisi SQL hanya menghasilkan ~5.000 TPS karena kunci silang. Dengan mempartisi akun ke beberapa kelompok Raft State Machine yang menyimpan saldo di memori lokal (ditambah WAL + Snapshot tiap 10 detik) dan memproses perintah deterministik, setiap kelompok Raft memproses 25.000 TPS dalam &lt; 5 ms dengan konsistensi Linearizable dan kemampuan audit ulang 100%. Latihan: Apa perbedaan utama antara Event Sourcing murni dengan Change Data Capture (CDC) yang dibahas pada Bab 10.D?</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: arsitektur Event Sourcing + Raft untuk Digital Wallet; pustaka implementasi Raft tertentu tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 9.D, Bab 10.B. Sumber: Alex Xu &amp; Sahn Lam, System Design Interview Vol. 2 (2022) §12; Martin Kleppmann, Designing Data-Intensive Applications (2017) §11.</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan Event Sourcing dengan event yang tidak deterministik (misal memanggil fungsi waktu acak atau API eksternal saat replay log).</p>
</details>
<details>
<summary><h3>E. Stock Exchange (Ringkasan Arsitektur): Matching Engine Deterministik &amp; Latensi Mikrodetik</h3></summary>
<p><strong>Catatan:</strong> Memahami teknik ekstrem untuk mencapai latensi sub-milidetik pada mesin pencocokan pesanan bursa saham.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan prinsip single-threaded matching engine, mmap IPC, dan sequencing deterministik pada bursa saham.</p>
<h4>Poin bahasan</h4>
<ul><li>Tiga aliran utama bursa: Trading Flow (sensitif latensi), Market Data Flow (Order Book L2), dan Reporting Flow</li><li>Menghilangkan hop jaringan: menempatkan Order Manager, Sequencer, dan Matching Engine dalam satu mesin via shared memory / mmap</li><li>Single-Threaded Event Loop yang disematkan ke satu core CPU (CPU pinning) untuk menghilangkan context switching dan mutex lock</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Matching Engine Deterministik ialah mesin pencocokan pesanan beli (bid) dan jual (ask) berbasis loop utas tunggal yang jika menerima urutan pesan ber-ID sama akan selalu menghasilkan eksekusi perdagangan yang persis identik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dengan loop tunggal tanpa kunci (lock-free) pada satu mesin via mmap IPC, latensi antar-komponen turun dari ~500 µs (jaringan TCP + serialisasi JSON) menjadi ~1–5 µs (memori bersama).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah bursa menargetkan 100.000 pesanan/detik dengan latensi P99 &lt; 100 µs. Jika arsitektur memakai microservices terpisah melalui HTTP/gRPC dan basis data SQL per langkah, 5 hop jaringan saja sudah memakan 2.500 µs (25× melebihi batas!). Dengan menggabungkan Order Manager, Sequencer, dan Matching Engine ber-utas tunggal pada satu server melalui mmap serta menyalin event ke mesin cadangan lewat Raft, bursa mencapai 200.000 pesanan/detik pada latensi ~20 µs. Latihan: Mengapa sistem bursa saham berfrekuensi tinggi justru menghindari pola microservices terpisah pada jalur Trading Flow intinya?</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: ringkasan prinsip arsitektur latensi mikrodetik bursa saham; aturan regulasi pasar modal dan protokol FIX spesifik tidak dirinci.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 16. Sumber: Alex Xu &amp; Sahn Lam, System Design Interview Vol. 2 (2022) §13; Roberto Vitillo, Understanding Distributed Systems (2022) §10.1.</p>
<h4>Kesalahan umum</h4>
<p>Menaruh panggilan kueri basis data disk atau mutex multi-thread dalam jalur kritis Matching Engine.</p>
</details>
</details>
<details>
<summary><h2>Bab 17: Observabilitas, Metrics Monitoring, &amp; Ketahanan Sistem (Resiliency)</h2></summary>
<p><strong>Catatan:</strong> Memantau kesehatan ratusan layanan terdistribusi, mengagregasi aliran event waktu nyata, dan menjaga layanan tetap bertahan saat badai kegagalan.</p>
<details>
<summary><h3>A. Tiga Pilar Observabilitas: Metrics, Logging, &amp; Distributed Tracing (Trace/Span ID)</h3></summary>
<p><strong>Catatan:</strong> Melacak akar masalah lonjakan latensi P99 di antara puluhan layanan mikro yang saling memanggil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan peran Metrics, Logs, dan Distributed Tracing.</p>
<h4>Poin bahasan</h4>
<ul><li>Metrics (angka teragregasi per waktu: QPS, Error Rate, Latensi P99) untuk deteksi anomali cepat</li><li>Structured Logging</li><li>Distributed Tracing: menyematkan Trace-ID unik pada gerbang masuk dan Span-ID pada tiap lompatan antar-layanan</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Distributed Tracing ialah teknik melacak alur satu permintaan pengguna menyeluruh saat melintasi berbagai layanan mikro terdistribusi dengan meneruskan Trace-ID tunggal di setiap header panggilan RPC/HTTP.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika trafik masuk 100.000 RPS dan setiap trace menghasilkan 10 span @500 byte (5 KB/trace), menyimpan 100% trace memakan 500 MB/s (~43,2 TB/hari). Dengan Sampling 1%, volume turun menjadi 5 MB/s (~432 GB/hari).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pengguna mengeluhkan halaman Checkout lambat (2,1 detik). Metrics hanya menunjukkan rata-rata latensi API Gateway naik ke 1,8 detik. Melalui Distributed Tracing pada trace_id = 'tr_7721', tim melihat Span API Gateway (5 ms) → Span Order Service (15 ms) → Span Tax Service (2.050 ms akibat kueri N+1 ke DB). Akar masalah teridentifikasi dalam 30 detik tanpa menebak-nebak. Latihan: Mengapa Head-Based Sampling (acak 1% sejak awal permintaan) berisiko melewatkan jejak error langka yang hanya terjadi 0,05% dari total trafik?</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: konsep arsitektur tiga pilar observabilitas; konfigurasi OpenTelemetry atau Prometheus PromQL tidak ditulis.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 17.B. Sumber: Roberto Vitillo, Understanding Distributed Systems (2022) §1.5; Alex Xu &amp; Sahn Lam, System Design Interview Vol. 2 (2022) §5.</p>
<h4>Kesalahan umum</h4>
<p>Mencatat seluruh payload permintaan mentah tanpa sampling di level DEBUG pada layanan produksi.</p>
</details>
<details>
<summary><h3>B. Perancangan Metrics Monitoring &amp; Alerting System: Time-Series DB (TSDB) &amp; Pull vs. Push</h3></summary>
<p><strong>Catatan:</strong> Mengumpulkan dan mengagregasi miliaran titik data metrik CPU, memori, dan QPS dari ribuan server waktu nyata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang arsitektur pengumpulan metrik (Pull vs. Push), penyimpanan Time-Series Database, dan mekanisme downsampling retensi.</p>
<h4>Poin bahasan</h4>
<ul><li>Skala besar: 100 juta metrik/hari × 100 server = puluhan juta titik data per menit</li><li>Model Pull vs. Model Push</li><li>Optimasi Time-Series DB (TSDB): penyimpanan berorientasi kolom, kompresi Gorilla (Delta-of-Delta untuk timestamp dan XOR untuk float)</li><li>Strategi retensi &amp; Downsampling: 10 detik (7 hari), 1 menit (30 hari), 1 jam (1 tahun)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Time-Series Database (TSDB) ialah basis data yang dioptimalkan khusus untuk menyimpan, mengompresi, dan mengkueri data berindeks waktu berurutan (append-only) beserta label dimensi (tags).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dengan kompresi Gorilla (Delta-of-Delta timestamp + XOR float), satu titik metrik 16 byte (8 B timestamp + 8 B double) dapat dipadatkan hingga rata-rata ~1,37 byte per sampel (~10× lebih hemat).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah infrastruktur berisi 10.000 server, tiap melaporkan 100 metrik setiap 10 detik (100.000 sampel/detik = 8,64 miliar sampel/hari). Tanpa kompresi dan downsampling, penyimpanan 1 tahun memakan 8,64 × 10^9 × 16 B × 365 ≈ 50,4 TB. Dengan kompresi TSDB (~1,5 B/sampel) dan downsampling 1 jam setelah 30 hari, total penyimpanan 1 tahun menyusut di bawah 1 TB. Latihan: Mengapa sistem Alerting harus melakukan deduplikasi dan pengelompokan peringatan (alert grouping) sebelum mengirim pesan ke tim on-call?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: perancangan sistem monitoring metrik dan TSDB; aturan penulisan dasbor Grafana tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 7, Bab 17.A. Sumber: Alex Xu &amp; Sahn Lam, System Design Interview Vol. 2 (2022) §5; Martin Kleppmann, Designing Data-Intensive Applications (2017) §3.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan ratusan miliar titik metrik deret waktu dalam basis data SQL biasa (MySQL/PostgreSQL tanpa partisi waktu) hingga indeks B-Tree melambat parah.</p>
</details>
<details>
<summary><h3>C. Ad Click Event Aggregation: Tumbling/Sliding Window, Watermark, &amp; Penanganan Late Event</h3></summary>
<p><strong>Catatan:</strong> Menghitung jumlah klik iklan per menit akurat di tengah aliran jutaan klik per detik termasuk kejadian yang terlambat tiba dari ponsel luring.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan Tumbling Window vs. Sliding Window dan merancang penanganan data terlambat menggunakan Watermark.</p>
<h4>Poin bahasan</h4>
<ul><li>Skala &amp; arsitektur agregasi klik iklan waktu nyata (1 miliar klik/hari via Kafka dan Flink)</li><li>Event Time vs. Processing Time</li><li>Tumbling Window (jendela tetap tak tumpang tindih, misal tiap 1 menit) vs. Sliding Window (jendela bergeser)</li><li>Watermark &amp; allowed lateness untuk menangani kejadian yang datang terlambat (late events)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Watermark dalam pemrosesan stream ialah penanda waktu logis W(t) yang menyatakan bahwa sistem meyakini tidak ada lagi kejadian dengan Event Time lebih kecil dari t yang akan tiba, sehingga agregasi jendela hingga t dapat dipancarkan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk mencegah duplikasi klik dalam agregasi stream skala besar, pertahankan State Store lokal (RocksDB) di tiap pekerja Flink per (ad_id, window) ditambah Checkpointing berkala ke Object Storage.</p>
<h4>Contoh &amp; latihan</h4>
<p>Iklan A menerima 1.000 klik pada menit 12:00–12:01 (Event Time). Satu pengguna di terowongan kereta mengeklik pada 12:00:50 namun paket baru tiba di server pada 12:01:08. Jika server menutup jendela berdasarkan Processing Time tepat pukul 12:01:00, klik itu salah masuk ke menit berikutnya. Dengan memakai Event Time + Watermark bertoleransi keterlambatan (allowed lateness) 15 detik, jendela 12:00–12:01 masih menerima klik tersebut pada 12:01:08 dan memperbarui total agregat akurat. Latihan: Mengapa arsitektur Lambda (jalur stream cepat + jalur batch rekonsiliasi malam) atau Kappa sering dipakai pada sistem agregasi iklan penagihan?</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: perancangan sistem agregasi stream waktu nyata; kode API Apache Flink tidak ditulis rinci.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 10.B. Sumber: Alex Xu &amp; Sahn Lam, System Design Interview Vol. 2 (2022) §6; Martin Kleppmann, Designing Data-Intensive Applications (2017) §11.</p>
<h4>Kesalahan umum</h4>
<p>Mengagregasi klik berdasarkan waktu kedatangan server (Processing Time) untuk sistem penagihan iklan tanpa mekanisme deduplikasi click_id.</p>
</details>
<details>
<summary><h3>D. Chaos Engineering, Load Shedding, &amp; Graceful Degradation Saat Lonjakan Trafik</h3></summary>
<p><strong>Catatan:</strong> Menjaga fungsi inti sistem tetap hidup saat trafik melonjak 10× lipat atau ketika layanan pendukung gagal total.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang prioritas Load Shedding, Graceful Degradation, dan eksperimen Chaos Engineering aman.</p>
<h4>Poin bahasan</h4>
<ul><li>Load Shedding (Pelepasan Beban): menolak permintaan berprioritas rendah lebih awal di gerbang</li><li>Graceful Degradation: mematikan fitur non-esensial lalu mengembalikan respons statis/cache usang saat DB tertekan</li><li>Bulkhead Pattern: memisahkan thread pool/connection pool per layanan hilir</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Graceful Degradation ialah kemampuan sistem terdistribusi untuk terus menyediakan fungsionalitas inti yang paling penting pada kapasitas menurun ketika sebagian subsistem pendukungnya terganggu atau kelebihan beban.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tetapkan kelas prioritas trafik (P0: Checkout/Pembayaran, P1: Pencarian Produk, P2: Rekomendasi/Ulasan); saat utilisasi CPU melampaui 85%, aktifkan Load Shedding bertahap mulai dari P2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Saat lonjakan trafik 5× lipat di e-commerce, kapasitas layanan rekomendasi berbasis ML (P2) jenuh dan latensinya naik ke 3 detik, mengancam halaman produk (P1) dan checkout (P0). Dengan pola Bulkhead + Graceful Degradation, API Gateway mendeteksi Circuit Breaker layanan rekomendasi terbuka lalu langsung menyajikan daftar 'Produk Terlaris Umum' dari cache statis (0,5 ms) sehingga layanan Checkout P0 tetap berjalan 100% normal. Latihan: Mengapa prinsip Bulkhead (memisahkan connection pool per dependensi hilir) sangat efektif mencegah kegagalan beruntun (cascading failure)?</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: pola ketahanan operasional sistem terdistribusi; skrip chaos spesifik Chaos Mesh tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 11, Bab 10.E, Bab 17.E. Sumber: Roberto Vitillo, Understanding Distributed Systems (2022) §1.4, §5; Martin Kleppmann, Designing Data-Intensive Applications (2017) §8.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan seluruh layanan berbagi satu thread pool global tanpa batas waktu (timeout).</p>
</details>
<details>
<summary><h3>E. Strategi Multi-Region Active-Active &amp; Disaster Recovery (RPO vs. RTO)</h3></summary>
<p><strong>Catatan:</strong> Merancang kelangsungan bisnis saat satu pusat data atau seluruh wilayah cloud padam total dengan target pemulihan terukur.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan topologi Disaster Recovery (Active-Passive vs. Active-Active) berdasarkan anggaran biaya.</p>
<h4>Poin bahasan</h4>
<ul><li>RPO: batas maksimal data yang boleh hilang diukur dalam waktu (misal RPO = 0 untuk transaksi finansial, RPO = 5 menit untuk analitik)</li><li>RTO: batas maksimal waktu henti layanan hingga pulih kembali (misal RTO &lt; 1 menit vs. 4 jam)</li><li>Empat tingkat strategi DR: Backup &amp; Restore, Pilot Light, Warm Standby, hingga Multi-Region Active-Active</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>RPO (Recovery Point Objective) ialah toleransi maksimal kehilangan data akibat bencana yang diukur ke belakang dalam satuan waktu, sedangkan RTO (Recovery Time Objective) ialah target waktu maksimal pemulihan layanan setelah insiden.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk mencapai RPO = 0 lintas wilayah, replikasi basis data wajib bersifat sinkron atau berbasis kuorum mayoritas antar-wilayah (membayar minimal 1 RTT lintas wilayah di setiap tulis).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah bank digital menetapkan target RTO ≤ 60 detik dan RPO = 0 untuk saldo inti. Strategi Backup &amp; Restore harian (RPO = 24 jam, RTO = 4 jam) jelas gagal. Dengan arsitektur Multi-Region Active-Active memakai 3 wilayah berkuorum Raft (Jakarta, Surabaya, Batam dengan RTT ~10–15 ms), setiap transaksi tercatat di minimal 2 wilayah sebelum sukses (RPO = 0); jika 1 wilayah padam total, Anycast + Load Balancer mengalihkan trafik dalam ~15 detik (RTO &lt; 60 detik). Latihan: Mengapa Multi-Region Active-Active tidak selalu menurunkan latensi tulis jika basis data tetap mewajibkan konsistensi kuat (RPO = 0) lintas benua?</p>
<h4>Batas Cakupan</h4>
<p>Menutup Bab 17 mengenai observabilitas dan pemulihan bencana tingkat sistem; prosedur standar manajemen insiden organisasi tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 5, Bab 8.B, Bab 3.A. Sumber: Roberto Vitillo, Understanding Distributed Systems (2022) §1.4, §10; Martin Kleppmann, Designing Data-Intensive Applications (2017) §5, §9.</p>
<h4>Kesalahan umum</h4>
<p>Menjanjikan 'RPO = 0 dan RTO = 0' kepada pemangku kepentingan tanpa memperhitungkan replikasi asinkron yang pasti memiliki celah kehilangan data saat wilayah utama padam.</p>
</details>
</details>
<details>
<summary><h2>Bab 18: Pola Anti-Gagal Wawancara Senior/Staff, Trade-Off Kompleks, &amp; Simulasi Jawaban</h2></summary>
<p><strong>Catatan:</strong> Mengintegrasikan seluruh ilmu perancangan sistem ke dalam performa wawancara tingkat Senior/Staff yang tajam, terstruktur, dan meyakinkan.</p>
<details>
<summary><h3>A. Rubrik Penilaian Pewawancara (Mid-Level vs. Senior vs. Staff Engineer)</h3></summary>
<p><strong>Catatan:</strong> Mengetahui dengan tepat sinyal teknis apa yang membedakan kandidat level Mid, Senior, dan Staff di mata penguji.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memetakan ekspektasi kedalaman desain, inisiatif diskusi trade-off, dan kesadaran operasional berdasarkan tingkatan karier.</p>
<h4>Poin bahasan</h4>
<ul><li>Mid-Level (SDE II): mampu merakit komponen dasar (LB, API, DB, Cache) sesuai Kerangka 4 Langkah dengan panduan pewawancara</li><li>Senior Engineer: proaktif menghitung kapasitas, mengidentifikasi bottleneck sebelum ditanya, serta membandingkan trade-off 2–3 opsi arsitektur secara objektif</li><li>Staff / Principal Engineer: memandu arah diskusi, mempertimbangkan biaya infrastruktur, evolusi migrasi</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Kalibrasi Level Wawancara ialah pemetaan sinyal kedalaman rekayasa yang ditunjukkan kandidat selama 45 menit—mulai dari kelengkapan desain dasar hingga kemandirian mengantisipasi kegagalan dan biaya skala besar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk lolos tingkat Senior/Staff, pastikan setiap keputusan besar menyertakan tiga unsur: Pilihan + Alternatif yang Ditolak + Alasan Kuantitatif/Trade-Off.</p>
<h4>Contoh &amp; latihan</h4>
<p>Saat merancang penyimpanan pesan obrolan, kandidat Mid cukup berkata 'Saya pakai Cassandra'. Kandidat Senior/Staff berkata 'Saya memilih Wide-Column Store seperti Cassandra dibandingkan PostgreSQL tunggal karena beban Write-Heavy mencapai 500.000 pesan/detik dan kueri baca hanya memindai 50 pesan terbaru per channel_id di satu partisi berurutan; kekurangannya adalah kita kehilangan transaksi JOIN lintas tabel, yang memang tidak dibutuhkan di sini'. Latihan: Susun kalimat perbandingan berunsur tiga (Pilihan + Alternatif + Alasan Kuantitatif) untuk memilih Kafka dibandingkan RabbitMQ pada sistem analitik klik iklan.</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: rubrik evaluasi teknis wawancara; aspek negosiasi gaji dan wawancara perilaku (behavioral) di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 1.B. Sumber: Alex Xu, System Design Interview Vol. 1 (2020) §3; Alex Xu &amp; Sahn Lam, System Design Interview Vol. 2 (2022) §1–§13.</p>
<h4>Kesalahan umum</h4>
<p>Menunggu pewawancara menanyakan semua masalah skala atau menyebutkan teknologi canggih ('pakai Kubernetes dan Kafka') tanpa alasan kebutuhan yang jelas.</p>
</details>
<details>
<summary><h3>B. 12 Kesalahan Fatal dalam Wawancara Perancangan Sistem &amp; Cara Menghindarinya</h3></summary>
<p><strong>Catatan:</strong> Mengenali jebakan umum yang sering menggugurkan kandidat kuat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengidentifikasi dan menghindari 12 kesalahan fatal dari fase klarifikasi hingga fase penutupan wawancara.</p>
<h4>Poin bahasan</h4>
<ul><li>Kesalahan 1–4 (Fase Awal): melompati klarifikasi kebutuhan, tidak menulis asumsi skala, berdiam diri terlalu lama, atau mengabaikan petunjuk pewawancara</li><li>Kesalahan 5–8 (Fase Desain): over-engineering sejak detik pertama, mengabaikan SPOF, salah memilih SQL vs. NoSQL</li><li>Kesalahan 9–12 (Fase Pendalaman): menganggap jam server selalu sinkron, memakai offset pagination untuk feed dinamis, melupakan idempotensi retry, atau kehabisan waktu sebelum membahas bottleneck</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Over-Engineering Dini ialah kecenderungan menambahkan kompleksitas terdistribusi (seperti sharding multi-region atau CQRS) sebelum memvalidasi apakah skala masalah membutuhkannya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Terapkan aturan 'Mulai Sederhana, Skalakan Saat Angka Memaksa': hanya tambahkan sharding jika perkiraan penyimpanan 5 tahun melampaui ~2–4 TB atau Write QPS melampaui ~5.000–10.000/detik untuk satu mesin SQL.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika estimasi kapasitas awal menunjukkan hanya ada 500.000 rekaman baru/tahun (~500 MB/tahun) dan Peak QPS = 200, langsung mengusulkan 16 shard Cassandra + Kafka + ZooKeeper justru menurunkan skor desain karena menambah kompleksitas operasional sia-sia. Cukup gunakan 1 Primary SQL + 1 Read Replica + Redis Cache, lalu jelaskan titik pemicu kapan sharding akan ditambahkan di masa depan. Latihan: Bagaimana cara merespons profesional jika di menit ke-30 pewawancara menunjukkan bahwa pendekatan Cache-Aside Anda memiliki celah Stampede?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: pencegahan kesalahan wawancara desain sistem; kesalahan wawancara pengodean algoritma dibahas di Buku 22–25.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 1, Bab 17. Sumber: Alex Xu, System Design Interview Vol. 1 (2020) §3; Roberto Vitillo, Understanding Distributed Systems (2022) §1.</p>
<h4>Kesalahan umum</h4>
<p>Bersikeras mempertahankan keputusan desain awal yang keliru secara matematis meskipun pewawancara sudah memberi sinyal adanya bottleneck.</p>
</details>
<details>
<summary><h3>C. Matriks Keputusan Trade-Off Lintas Komponen (Konsistensi vs. Latensi, Push vs. Pull, SQL vs. NoSQL)</h3></summary>
<p><strong>Catatan:</strong> Menyediakan kompas keputusan cepat untuk membenarkan setiap pilihan arsitektur di hadapan pewawancara.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggunakan matriks keputusan lintas komponen untuk menentukan arsitektur optimal berdasar karakteristik beban kerja.</p>
<h4>Poin bahasan</h4>
<ul><li>Matriks Penyimpanan: SQL ACID vs. Key-Value (sesi, cache) vs. Wide-Column (pesan, log waktu) vs. Object Storage (media biner)</li><li>Matriks Konsistensi: Linearizable/Raft vs. Kuorum AP/Eventual vs. CRDT (kolaborasi luring)</li><li>Matriks Distribusi Data: Push/Fanout-on-Write (latensi baca cepat, pengikut &lt; 10.000) vs. Pull/Hibrida (selebritas)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Matriks Trade-Off Komponen ialah tabel pemetaan terstruktur yang menghubungkan karakteristik kebutuhan non-fungsional (konsistensi, latensi, rasio baca-tulis) dengan kelas teknologi paling tepat beserta konsekuensinya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Setiap kali memilih satu sel pada matriks, selalu sebutkan satu biaya yang harus dibayar (misalnya memilih Push mengorbankan biaya tulis dan RAM; memilih konsistensi kuat EC mengorbankan latensi RTT lintas wilayah).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada sistem e-commerce: (1) Katalog produk (Read-Heavy 99:1, boleh stale 5 detik) memakai PostgreSQL + Redis Cache + Elasticsearch via CDC; (2) Keranjang belanja (ketersediaan tinggi, tulis cepat) memakai Key-Value / Redis dengan TTL; (3) Inventaris &amp; Pembayaran (konsistensi ketat, nol double-spend) memakai PostgreSQL ACID + Optimistic Locking + Idempotency Key + Double-Entry Ledger. Latihan: Tentukan sel matriks yang tepat (penyimpanan, model konsistensi, pola komunikasi) untuk fitur 'jumlah tayangan (view count) video' vs. fitur 'pembelian tiket konser'.</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: perbandingan trade-off di level arsitektur sistem; benchmark mikro antar-vendor cloud tertentu tidak dibandingkan.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 4, Bab 16. Sumber: Martin Kleppmann, Designing Data-Intensive Applications (2017) §2, §5, §9; Alex Xu &amp; Sahn Lam, System Design Interview Vol. 2 (2022) §1–§13.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan satu pilihan teknologi tunggal untuk seluruh sub-sistem dalam aplikasi kompleks tanpa membedakan karakteristik tiap fitur.</p>
</details>
<details>
<summary><h3>D. Menjawab Pertanyaan Lanjutan (Deep-Dive &amp; Bottleneck Drill) Secara Terstruktur</h3></summary>
<p><strong>Catatan:</strong> Menaklukkan 15 menit terakhir wawancara ketika penguji mulai menyerang desain dengan skenario lonjakan 100× atau kegagalan jaringan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan pola diagnosis sistematis untuk menjawab pertanyaan lanjutan terkait bottleneck CPU, memori, cakram, dan jaringan.</p>
<h4>Poin bahasan</h4>
<ul><li>Pola serangan pewawancara: 'Bagaimana jika trafik naik 10× lipat?', 'Bagaimana jika 1 pusat data mati?', 'Bagaimana jika muncul Hot Key selebritas?'</li><li>Teknik diagnosis 4 Lapisan Bottleneck: Jaringan (Bandwidth/Koneksi) → Komputasi (CPU/Thread Pool) → Memori (Cache Hit Ratio/OOM) → Penyimpanan (IOPS/Lock Contention)</li><li>Menghitung angka dampak perbaikan sebelum dan sesudah optimasi saat menjawab</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Bottleneck Drill ialah sesi tanya jawab terarah di paruh akhir wawancara di mana penguji menguji ketahanan rancangan terhadap kondisi ekstrem seperti kegagalan simpul, lonjakan beban mendadak, atau degradasi jaringan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jawab setiap skenario krisis dengan alur 3 langkah: (1) Identifikasi komponen pertama yang jenuh secara kuantitatif, (2) Sebutkan mekanisme proteksi/skala spesifik, (3) Jelaskan efek samping baru yang muncul.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pewawancara bertanya: 'Bagaimana jika 1 juta pengguna serentak me-refresh halaman utama tepat saat Redis mati?'. Jawaban terstruktur: (1) Tanpa proteksi, 1 juta permintaan langsung menghantam DB utama hingga koneksi habis; (2) Solusi berlapis: aktifkan Local In-Memory Cache darurat di server aplikasi + Rate Limiter/Load Shedding + Singleflight agar hanya 1 kueri per kunci yang menyentuh DB, sambil menyalakan replika Redis cadangan; (3) Efek sampingnya, sebagian kecil pengguna melihat data usang beberapa detik (Graceful Degradation) namun DB tetap selamat. Latihan: Latih jawaban 3 langkah untuk skenario: 'Apa yang terjadi pada desain Rate Limiter Anda jika klaster Redis mengalami partisi jaringan selama 2 menit?'</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: strategi menghadapi pertanyaan lanjutan di wawancara; simulasi penuh 45 menit disajikan di subbab berikutnya (18.E).</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 4.D, Bab 10.E, Bab 17.D. Sumber: Alex Xu, System Design Interview Vol. 1 (2020) §3; Roberto Vitillo, Understanding Distributed Systems (2022) §1.4.</p>
<h4>Kesalahan umum</h4>
<p>Menjawab pertanyaan skenario kegagalan dengan kalimat umum 'Saya tinggal menyalakan auto-scaling'.</p>
</details>
<details>
<summary><h3>E. Simulasi Lengkap Wawancara 45 Menit: Merancang Sistem E-Commerce Flash Sale (Stok Ketat + Antrean)</h3></summary>
<p><strong>Catatan:</strong> Menggabungkan seluruh konsep dari Bab 1 hingga Bab 18 dalam satu skenario wawancara nyata bertekanan tinggi yang memadukan skalabilitas ekstrem dan konsistensi ketat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjalankan seluruh Kerangka 4 Langkah pada soal E-Commerce Flash Sale bertrafik ratusan ribu QPS dengan stok sangat terbatas.</p>
<h4>Poin bahasan</h4>
<ul><li>Menit 0–5: 10.000 unit barang promo diperebutkan 2 juta pengguna serentak (~200.000 Peak QPS baca halaman, ~50.000 QPS klik beli)</li><li>Menit 5–18: Halaman statis di CDN, API Gateway + Rate Limiter + Waiting Room Queue, Layanan Reservasi Stok, dan Payment Saga</li><li>Menit 18–38 (Pendalaman Kritis): pra-muat stok ke Redis dengan skrip Lua atomik DECR (nol overselling, &lt; 1 ms) dan antrean Kafka</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Sistem Flash Sale ialah arsitektur transaksional berkonkurensi ekstrem yang memisahkan serapan lonjakan trafik masif (via CDN, Rate Limiter, dan Antrean) dari titik penegakan konsistensi stok yang sempit dan atomik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung rasio penyaringan trafik: 200.000 QPS halaman promo diserap oleh CDN (95% hit → 10.000 QPS ke origin); 50.000 QPS klik beli disaring oleh Rate Limiter + Waiting Room + skrip Lua Redis atomik sehingga hanya tepat 10.000 pemenang yang melanjutkan ke transaksi basis data dan PSP.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan 10.000 stok barang, jika seluruh 50.000 QPS klik beli langsung menjalankan transaksi SELECT FOR UPDATE pada 1 baris tabel PostgreSQL, antrean kunci baris membuat latensi meledak &gt; 30 detik dan DB crash. Sebaliknya, menempatkan stok awal 10.000 pada kunci Redis lalu memakai skrip Lua atomik (if stock &gt; 0 then DECR; return 1 else return 0) memproses 50.000 QPS dalam &lt; 1 ms di RAM tanpa satu pun oversell, lalu hanya meneruskan tepat 10.000 pesanan sukses ke antrean Kafka untuk diproses oleh layanan Order + Payment (100% aman dari badai trafik). Latihan: Bagaimana cara mengembalikan unit stok ke Redis dengan aman jika 1.200 dari 10.000 pemenang awal tidak menyelesaikan pembayaran setelah batas waktu 10 menit?</p>
<h4>Batas Cakupan</h4>
<p>Merupakan simulasi sintesis penutup seluruh buku (Bab 1–Bab 18); antarmuka frontend animasi hitungan mundur tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Terkait Bab 1, Bab 2, Bab 3, Bab 11.C, Bab 10, Bab 16. Sumber: Alex Xu, System Design Interview Vol. 1 (2020) §3–§4; Alex Xu &amp; Sahn Lam, System Design Interview Vol. 2 (2022) §7, §11.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan seluruh klik tombol 'Beli Sekarang' pada Flash Sale menghantam langsung baris stok tunggal di basis data SQL tanpa lapisan penyaring atau atomik Redis.</p>
</details>
</details>
