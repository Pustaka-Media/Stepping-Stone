<h1>MongoDB: Document Model dan Aggregation</h1>

<h2>Daftar Bab Buku 07</h2>

<p><strong>Batas Cakupan:</strong> MongoDB (document: BSON, collection; query; aggregation pipeline; index; replica set; sharding); aplikasi (web, mobile, real-time analytics); aplikasi startup Indonesia. TIDAK membahas relasional (dibahas di Buku 01-06, rumpun Basis Data Relasional dan SQL), maupun Redis, Cassandra, Neo4j, Elasticsearch, atau Vector Database secara mendalam (dibahas di Buku 08-12).</p>

<details>
<summary><h2>Bab 1: Peta Kedudukan Basis Data Dokumen dan MongoDB</h2></summary>

<p><strong>Catatan:</strong> Bab ini memetakan posisi MongoDB dalam ekosistem basis data NoSQL serta keterkaitan antarbagian buku tanpa mengulang pembahasan model relasional (Buku 01–06).</p>

  <details>
  <summary><h3>A. Pergeseran dari tabel kaku ke model dokumen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan alasan munculnya basis data berorientasi dokumen dan membedakan unit penyimpanan dokumen dengan baris tabel tanpa tumpang tindih dengan teori relasional.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketidakcocokan objek-relasional (impedance mismatch) pada aplikasi modern</li>
    <li>Konsep agregat (aggregate) sebagai satu kesatuan baca-tulis</li>
    <li>Fleksibilitas skema (schema-on-read) dan evolusi struktur data</li>
    <li>Posisi buku ini terhadap Buku 01–06 (Relasional) dan Buku 08–12 (NoSQL lain)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Model dokumen menyimpan entitas terstruktur sebagai dokumen JSON/BSON bersarang dalam koleksi (collection), bukan baris datar. Menurut Sadalage dan Fowler (2012), agregat adalah kumpulan objek terkait yang diperlakukan sebagai satu unit akses atomik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat efektivitas model dokumen: mayoritas akses aplikasi membaca atau menulis satu agregat utuh dalam satu operasi, dengan rasio latensi baca target $L_{doc} \le 0{,}5 \cdot L_{join}$ dibanding penggabungan banyak tabel terpisah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah profil pengguna e-commerce dengan 3 alamat pengiriman dan 2 metode pembayaran disimpan sebagai 1 dokumen bersarang berukuran 1.420 byte. Pengambilan profil lengkap hanya memerlukan 1 kali pembacaan I/O disk, bukan 3 operasi penggabungan terpisah.</p>
  <p>Latihan: Identifikasi 3 entitas pada aplikasi pemesanan makanan daring yang layak digabung ke dalam 1 dokumen pesanan, lalu jelaskan alasan aksesnya.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Model dokumen meminimalkan biaya perakitan objek di lapisan aplikasi dengan menyatukan data yang sering diakses bersama ke dalam satu dokumen.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

  <details>
  <summary><h3>B. Teorema CAP dan posisi CP pada MongoDB</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menganalisis perilaku MongoDB saat terjadi partisi jaringan berdasarkan teorema CAP dan PACELC.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi Consistency, Availability, dan Partition Tolerance</li>
    <li>Mengapa sistem terdistribusi tidak dapat mengabaikan partisi jaringan (P)</li>
    <li>Posisi default MongoDB sebagai sistem CP (Consistent & Partition-Tolerant)</li>
    <li>Perbandingan singkat dengan Redis (Buku 08) dan Cassandra (Buku 09)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teorema CAP (Brewer; Gilbert & Lynch) menyatakan bahwa saat terjadi partisi jaringan ($P$), sistem terdistribusi harus memilih antara konsistensi linear ($C$) atau ketersediaan penuh ($A$). MongoDB secara default mengarahkan baca-tulis ke satu simpul Primary sehingga bersifat CP.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat kuorum pemilihan Primary pada replica set beranggota $N$ simpul pemilih adalah $Q = \lfloor N / 2 \rfloor + 1$. Jika partisi menyisakan kurang dari $Q$ simpul yang saling terhubung, sisi minoritas tidak dapat memilih Primary dan menolak operasi tulis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada replica set 5 simpul ($N = 5$), kuorum $Q = \lfloor 5 / 2 \rfloor + 1 = 3$. Jika partisi jaringan memisahkan 2 simpul dari 3 simpul lainnya, grup berisi 3 simpul tetap beroperasi (1 Primary + 2 Secondary), sedangkan grup 2 simpul menjadi read-only.</p>
  <p>Latihan: Hitung kuorum minimum $Q$ untuk cluster 7 simpul, lalu jelaskan status baca dan tulis di masing-masing sisi jika jaringan terbelah menjadi 4 dan 3 simpul.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>MongoDB mengutamakan konsistensi di atas ketersediaan tulis saat partisi melalui mekanisme primary-election berbasis kuorum mayoritas.</p>
  <p>Sumber: Kleppmann (2017); Sadalage &amp; Fowler (2012).</p>
  </details>

  <details>
  <summary><h3>C. Persistensi poliglot dalam arsitektur aplikasi modern</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan peran MongoDB dalam arsitektur persistensi poliglot bersama penyimpanan khusus lainnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi persistensi poliglot (polyglot persistence)</li>
    <li>Pembagian beban: MongoDB untuk dokumen operasional, Redis untuk cache, Elasticsearch untuk pencarian teks kompleks</li>
    <li>Kriteria pemilihan MongoDB sebagai penyimpanan utama layanan mikro</li>
    <li>Batas pemisahan layanan agar kompleksitas operasional tetap terkendali</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persistensi poliglot adalah penggunaan beberapa teknologi penyimpanan data yang berbeda dalam satu sistem aplikasi sesuai karakteristik beban kerja masing-masing layanan (Sadalage & Fowler, 2012).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kelayakan pemakaian persistensi poliglot diukur dari rasio manfaat latensi $\Delta L / L_{base} \ge 0{,}30$ dibanding tambahan biaya operasional pemeliharaan mesin basis data baru.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah startup dompet digital menyimpan riwayat transaksi dan profil merchant (45 juta dokumen, ~60 GB) di MongoDB sebagai sumber kebenaran, sementara token sesi berdurasi 15 menit diletakkan di cache in-memory untuk menjaga latensi login di bawah 5 ms.</p>
  <p>Latihan: Rancang pembagian penyimpanan data untuk platform edukasi daring (katalog kursus, progres belajar, sesi login, analitik klik) dengan menempatkan MongoDB pada komponen yang tepat.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>MongoDB berperan kuat sebagai penyimpanan operasional berkinerja tinggi bagi data semi-terstruktur yang membutuhkan kueri kaya dan agregasi.</p>
  <p>Sumber: Kleppmann (2017); Sadalage &amp; Fowler (2012).</p>
  </details>

  <details>
  <summary><h3>D. Arsitektur inti mongod, mongos, dan driver klien</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan fungsi proses mongod, mongos, config server, serta jalur komunikasi driver aplikasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran proses daemon mongod sebagai pengelola penyimpanan dan replikasi</li>
    <li>Peran mongos sebagai router kueri pada arsitektur sharded</li>
    <li>Connection pooling dan protokol wire MongoDB pada driver modern</li>
    <li>Alur eksekusi kueri dari aplikasi hingga mesin penyimpanan WiredTiger</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Proses `mongod` adalah daemon inti yang menangani permintaan data, manajemen memori, jurnal, dan replikasi. Proses `mongos` bertindak sebagai router stateless yang meneruskan kueri klien ke shard yang tepat berdasarkan metadata dari config server.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Total koneksi masuk ke satu `mongod` dibatasi oleh rumus $C_{total} = N_{app} \times P_{max}$, dengan $N_{app}$ adalah jumlah instance aplikasi dan $P_{max}$ ukuran pool per instance; nilainya harus berada di bawah batas sistem operasi dan ambang `maxIncomingConnections`.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika aplikasi Node.js berjalan pada 24 pod Kubernetes dengan `maxPoolSize = 50`, maka potensi koneksi serentak mencapai $24 \times 50 = 1.200$ koneksi. Dengan 3 instance `mongos`, setiap `mongos` rata-rata melayani 400 koneksi klien.</p>
  <p>Latihan: Hitung total koneksi maksimum jika 16 layanan mikro masing-masing membuka pool berukuran 30 ke 2 router `mongos`, lalu tentukan apakah perlu penyesuaian `maxPoolSize`.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Pemisahan peran antara `mongod`, `mongos`, dan connection pool di sisi driver menjaga kestabilan latensi saat jumlah instance aplikasi bertambah.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

  <details>
  <summary><h3>E. Peta arsitektur aplikasi web, mobile, dan startup Indonesia</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan kebutuhan khas aplikasi web, mobile, dan startup di Indonesia ke dalam kapabilitas MongoDB.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kebutuhan sinkronisasi data skema dinamis pada aplikasi mobile dan web</li>
    <li>Karakteristik beban trafik tinggi saat kampanye flash sale dan hari gajian</li>
    <li>Analitik real-time untuk dasbor merchant dan pemantauan kurir</li>
    <li>Peta bahasan Bab 2 sampai Bab 20 dalam buku ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aplikasi startup di Indonesia umumnya menghadapi variasi atribut produk lokal (misalnya varian ukuran, warna, lokasi kecamatan/kelurahan, dan metode pembayaran QRIS/VA) serta lonjakan trafik periodik hingga 5–10 kali lipat beban normal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kapasitas puncak sistem dihitung dengan faktor lonjakan $k_{peak} = T_{peak} / T_{avg}$; perencanaan kapasitas MongoDB harus menyisakan ruang CPU dan IOPS minimal $30\%$ di atas $T_{peak}$ agar replikasi tidak tertinggal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah platform logistik di Jakarta memproses rata-rata 800 pembaruan lokasi kurir per detik, melonjak menjadi 4.800 pembaruan per detik ($k_{peak} = 6$) pada jam makan siang. Arsitektur MongoDB dengan indeks `2dsphere` dan time-series menampung lonjakan tersebut.</p>
  <p>Latihan: Buat diagram alur arsitektur tingkat tinggi (dalam bentuk daftar komponen berurutan) untuk aplikasi kasir UMKM (POS) di Indonesia yang sinkron luring-daring ke MongoDB.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Karakteristik skema fleksibel, kueri geospasial, dan aggregation pipeline menjadikan MongoDB selaras dengan pola pertumbuhan cepat startup digital.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Format BSON dan Anatomi Dokumen MongoDB</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah representasi biner BSON, tipe data, struktur ObjectId, validasi skema, dan perhitungan ukuran dokumen di penyimpanan.</p>

  <details>
  <summary><h3>A. JSON vs BSON dan efisiensi pengkodean biner</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan format teks JSON dengan format biner BSON dari sisi ukuran, kecepatan parsing, dan dukungan tipe data.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur length-prefixed pada dokumen BSON</li>
    <li>Dukungan tipe biner langsung: Date, BinData, Decimal128, ObjectId</li>
    <li>Kecepatan traversal field menggunakan lompatan byte panjang</li>
    <li>Trade-off ukuran teks vs overhead header BSON</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>BSON (Binary JSON) adalah format serialisasi biner yang mengkodekan dokumen seperti JSON dengan tambahan header panjang byte dan penanda tipe data eksplisit (Bradshaw, Brazil, & Chodorow, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap dokumen BSON diawali 4 byte `int32` untuk total panjang dokumen, diakhiri 1 byte `0x00`, dan setiap elemen terdiri dari 1 byte tipe + nama field C-string + panjang/nilai. Traversal melompati field tak relevan dalam waktu $O(1)$ per field.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dokumen `{"ok": 1}` dalam JSON teks berukuran 9 byte, sedangkan dalam BSON berukuran $4 + (1 + 3 + 4) + 1 = 13$ byte (4 byte panjang total, 1 byte tipe `0x10` int32, `"ok\x00"` 3 byte, nilai int32 4 byte, terminator `0x00` 1 byte). Sebaliknya, angka `123456789` memakan 9 byte di JSON tetapi hanya 4 byte di BSON int32.</p>
  <p>Latihan: Hitung ukuran byte BSON untuk dokumen `{"id": 42, "aktif": true}` dengan merinci header, penanda tipe, string kunci, nilai, dan terminator.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>BSON mengorbankan sedikit overhead nama field demi kecepatan pemindaian biner dan kekayaan tipe data yang tidak dimiliki JSON standar.</p>
  <p>Sumber: Bradshaw et al. (2019); MongoDB Docs.</p>
  </details>

  <details>
  <summary><h3>B. Tipe data BSON inti dan presisi numerik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih tipe data BSON yang tepat untuk bilangan bulat, desimal finansial, tanggal, dan data biner.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan Int32, Int64, Double (IEEE 754), dan Decimal128</li>
    <li>Kesalahan pembulatan floating-point pada perhitungan rupiah/mata uang</li>
    <li>Representasi UTC Date (milidetik sejak epoch) dan Timestamp internal</li>
    <li>Tipe BinData untuk hash, UUID, dan aset biner kecil</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>MongoDB menyediakan tipe `Double` (64-bit IEEE 754 biner), `Int32` (32-bit), `Int64` (64-bit), dan `Decimal128` (IEEE 754 desimal 128-bit dengan 34 digit signifikan) untuk menjaga ketepatan angka.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk transaksi keuangan, nilai moneter $M$ wajib disimpan sebagai `Decimal128` atau bilangan bulat `Int64` dalam satuan terkecil (misalnya sen atau rupiah bulat), menghindari galat representasi biner $2^{-k}$ pada `Double`.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam `Double`, operasi `0.1 + 0.2` menghasilkan `0.30000000000000004` (galat $4 \times 10^{-17}$). Pada sistem akuntansi dengan 1 juta transaksi bernilai Rp10.000,50 per hari, akumulasi galat pembulatan berisiko mengacaukan rekonsiliasi saldo jika memakai `Double`.</p>
  <p>Latihan: Tentukan tipe BSON yang paling tepat untuk kolom harga produk (IDR dengan PPN 11%), waktu transaksi, UUID pesanan, dan jumlah stok, beserta alasannya.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Pemilihan tipe numerik dan tanggal BSON yang akurat mencegah bug presisi finansial dan kesalahan zona waktu.</p>
  <p>Sumber: Bradshaw et al. (2019); MongoDB Docs.</p>
  </details>

  <details>
  <summary><h3>C. Struktur ObjectId 12-byte dan urutan kronologis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendekode komponen ObjectId 12-byte dan memahami konsekuensi pengurutan serta penyebarannya pada indeks.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Komposisi 12 byte: 4-byte timestamp, 5-byte random value, 3-byte counter</li>
    <li>Keunikan global tanpa koordinator terpusat</li>
    <li>Ekstraksi waktu pembuatan dokumen dari ObjectId tanpa field tambahan</li>
    <li>Sifat monotonik naik pada indeks _id dan dampaknya pada write locality</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>`ObjectId` adalah pengidentifikasi unik standar 12-byte (24 karakter heksadesimal) untuk field `_id` pada MongoDB. Sejak MongoDB 3.4/4.0, susunannya adalah 4 byte detik Unix epoch (big-endian), 5 byte nilai acak per proses/mesin, dan 3 byte penghitung (counter) berawal acak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kapasitas unik per detik per proses mencapai $2^{24} = 16.777.216$ dokumen sebelum counter melingkar, sedangkan ruang acak proses sebesar $2^{40} \approx 1{,}10 \times 10^{12}$ kombinasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada `ObjectId("657c1a20a1b2c3d4e5f60001")`, 4 byte pertama `0x657c1a20` bernilai desimal `1702631968` detik sejak epoch Unix (setara 15 Desember 2023). Karena terurut waktu, penyisipan dokumen baru selalu masuk ke daun paling kanan B-tree `_id`.</p>
  <p>Latihan: Konversi prefix heksadesimal `0x675e2000` dari sebuah `ObjectId` menjadi nilai detik desimal dan jelaskan mengapa pengurutan berdasarkan `_id` mendekati urutan waktu penyisipan.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>`ObjectId` menggabungkan keunikan terdistribusi tanpa titik pusat dengan keterurutan kronologis yang ramah terhadap cache B-tree.</p>
  <p>Sumber: Bradshaw et al. (2019); MongoDB Docs.</p>
  </details>

  <details>
  <summary><h3>D. Batas ukuran dokumen 16 MB dan implikasi desain</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan alasan teknis batas dokumen 16 MB dan strategi memecah data yang melampaui batas tersebut.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan batas 16 MB (16.777.216 byte) terkait RAM dan latensi jaringan</li>
    <li>Perhitungan jumlah maksimum subdokumen dalam satu dokumen induk</li>
    <li>Strategi pemecahan: referencing ke koleksi terpisah atau GridFS untuk berkas biner</li>
    <li>Peringatan terhadap dokumen yang terus tumbuh tanpa batas (unbounded growth)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>MongoDB membatasi ukuran maksimum satu dokumen BSON sebesar 16 MiB ($16 \times 1.024 \times 1.024 = 16.777.216$ byte) agar satu dokumen tidak mengonsumsi RAM berlebih atau memblokir bandwidth jaringan saat transfer (MongoDB Database Manual).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlah maksimum elemen $K_{max}$ dalam larik bersarang berukuran rata-rata $S_{item}$ byte dengan header dasar dokumen $S_{base}$ memenuhi $K_{max} = \lfloor (16.777.216 - S_{base}) / S_{item} \rfloor$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika satu log aktivitas berukuran 256 byte (termasuk kunci dan overhead BSON) dan header dokumen induk 512 byte, maka satu dokumen dapat menampung maksimal $\lfloor (16.777.216 - 512) / 256 \rfloor = 65.534$ entri log sebelum gagal tulis.</p>
  <p>Latihan: Sebuah dokumen proyek menyimpan daftar komentar berukuran rata-rata 400 byte. Hitung batas teoretis jumlah komentar sebelum melanggar limit 16 MB dan tentukan ambang aman pemisahan koleksi.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Batas 16 MB bertindak sebagai pagar pengaman arsitektur yang mendorong pengembang memodelkan data pertumbuhan tak terbatas ke koleksi terpisah.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

  <details>
  <summary><h3>E. Validasi skema BSON dengan $jsonSchema</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang aturan validasi skema tingkat koleksi menggunakan `$jsonSchema` serta memilih tingkat dan aksi validasi yang aman.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sintaks `validator` dan `$jsonSchema` pada `createCollection` / `collMod`</li>
    <li>Penentuan `bsonType`, `required`, `minimum`, `maximum`, dan `enum`</li>
    <li>Perbedaan `validationLevel` (`strict` vs `moderate`) saat migrasi</li>
    <li>Perbedaan `validationAction` (`error` vs `warn`) pada sistem produksi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>MongoDB mendukung validasi skema di sisi server menggunakan operator `$jsonSchema` (mengacu spesifikasi JSON Schema Draft 4 dengan ekstensi `bsonType`) yang dievaluasi saat operasi tulis (insert/update).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Saat menambahkan validasi pada koleksi lama berisi dokumen warisan, kombinasi aman tahap awal adalah `validationLevel: "moderate"` dan `validationAction: "warn"` sehingga dokumen lama yang belum sesuai tetap dapat dibaca sambil mencatat pelanggaran di log.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada koleksi `pesanan`, aturan `required: ["kode_order", "total_idr", "status"]` dengan `total_idr` bertipe `long` atau `decimal` dan `minimum: 0` menolak dokumen bernilai negatif di tingkat basis data, mencegah bug kode klien merusak integritas finansial.</p>
  <p>Latihan: Tuliskan struktur JSON aturan `$jsonSchema` untuk koleksi `pengguna` yang mewajibkan `email` (string), `umur` (int, minimum 17), dan `peran` (enum: pembeli, penjual).</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>`$jsonSchema` memberikan jaminan kualitas data di tingkat penyimpanan tanpa mengorbankan fleksibilitas menambah field opsional baru.</p>
  <p>Sumber: Bradshaw et al. (2019); MongoDB Docs.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Pemodelan Data Dokumen: Embedding vs Referencing</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas prinsip pemodelan skema MongoDB, pola desain lanjutan, serta anti-pola yang sering menurunkan performa aplikasi.</p>

  <details>
  <summary><h3>A. Pola relasi satu-ke-satu dan satu-ke-banyak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan relasi 1:1, 1:few, 1:many, dan 1:squillions menggunakan embedding atau referencing yang sesuai.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Embedding langsung untuk relasi 1:1 dan 1:few (puluhan item)</li>
    <li>Referencing sisi anak ke induk untuk relasi 1:many dan 1:squillions</li>
    <li>Two-way referencing untuk relasi banyak-ke-banyak (M:N)</li>
    <li>Keterkaitan pola akses baca terhadap bentuk dokumen</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Embedding menyematkan subdokumen atau larik langsung di dalam dokumen induk, sedangkan referencing menyimpan `_id` dokumen lain sebagai tautan logis yang diselesaikan lewat kueri kedua atau `$lookup`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan praktis kardinalitas: jika jumlah elemen anak $K \le 100$ dan tidak tumbuh tanpa batas, embedding unggul; jika $K > 1.000$ atau diakses independen, gunakan referencing dari dokumen anak ke `_id` induk.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah aplikasi berita memiliki artikel dengan rata-rata 15 tag (embedding di dokumen `artikel`) dan hingga 50.000 komentar pada berita viral (referencing `artikel_id` di koleksi `komentar` agar dokumen artikel tetap ringan sekitar 8 KB).</p>
  <p>Latihan: Tentukan strategi pemodelan (embed vs reference) untuk hubungan: (1) Pasien dan golongan darah, (2) Toko dan daftar produk (10.000 SKU), (3) Pesanan dan item pesanan (rata-rata 4 item).</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Kardinalitas hubungan dan frekuensi akses bersama menentukan batas antara embedding dan referencing.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

  <details>
  <summary><h3>B. Kriteria keputusan embedding vs referencing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi pilihan pemodelan berdasarkan rasio baca/tulis, atomisitas pembaruan, dan pertumbuhan dokumen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio baca dibanding tulis (read-to-write ratio)</li>
    <li>Kebutuhan atomisitas pembaruan dalam satu operasi dokumen</li>
    <li>Tingkat volatilitas data dan biaya penulisan ulang dokumen besar</li>
    <li>Dampak duplikasi data terkendali (denormalisasi) terhadap konsistensi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keputusan pemodelan data di MongoDB mengikuti prinsip "data yang diakses bersama disimpan bersama" (data that is accessed together should be stored together), dengan mempertimbangkan biaya pembaruan dan duplikasi (Kleppmann, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika sebuah sub-entitas berubah sebanyak $W$ kali per menit dan dibaca $R$ kali per menit, denormalisasi (duplikasi ringkas di dokumen induk) efisien bila $R \gg W$ dan field yang diduplikasi jarang berubah (seperti `nama_toko` pada ringkasan pesanan).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada aplikasi e-commerce, nama dan harga produk saat transaksi disematkan (snapshot) ke dalam dokumen `pesanan` meskipun produk di koleksi `produk` bisa berubah harga di kemudian hari. Ini menjamin riwayat faktur tetap akurat tanpa join.</p>
  <p>Latihan: Analisis kasus aplikasi HR: apakah nama departemen sebaiknya diduplikasi ke dokumen `karyawan` jika perusahaan memiliki 500 karyawan dan restrukturisasi departemen terjadi 1 kali per tahun?</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Denormalisasi di MongoDB bukan sekadar optimasi kecepatan, melainkan cara menjaga kebenaran historis pada data transaksional.</p>
  <p>Sumber: Kleppmann (2017); Sadalage &amp; Fowler (2012).</p>
  </details>

  <details>
  <summary><h3>C. Pola Bucket, Outlier, dan Computed untuk skala besar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan pola Bucket, Outlier, dan Computed untuk mengatasi jutaan titik data dan lonjakan ukuran larik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bucket Pattern untuk mengelompokkan data deret waktu per jam/hari</li>
    <li>Outlier Pattern untuk menangani entitas ekstrem (misal akun selebriti)</li>
    <li>Computed Pattern untuk menyimpan hasil agregasi yang sering dibaca</li>
    <li>Pengurangan jumlah dokumen dan ukuran indeks melalui bucketing</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pola Bucket menggabungkan banyak peristiwa kecil berurutan ke dalam satu dokumen berkapasitas tetap (misal 60 pembacaan sensor per jam). Pola Outlier memisahkan limpahan relasi ekstrem ke dokumen ekstensi dengan flag `has_overflow: true`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dengan Bucket berukuran $B$ entri per dokumen, jumlah dokumen dan entri indeks turun sebesar faktor $B$: $N_{doc\_bucket} = \lceil N_{events} / B \rceil$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah sensor suhu mengirim data tiap menit (1.440 titik/hari). Tanpa bucket, 1.000 sensor menghasilkan 1,44 juta dokumen per hari. Dengan Bucket per jam ($B = 60$), jumlahnya turun 60 kali lipat menjadi hanya 24.000 dokumen per hari.</p>
  <p>Latihan: Hitung pengurangan jumlah dokumen per bulan (30 hari) untuk 500 perangkat IoT yang mengirim metrik setiap 10 detik jika dikelompokkan dalam bucket 10 menit.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Pola Bucket, Outlier, dan Computed menekan pertumbuhan indeks dan mempercepat kueri analitik tanpa mengubah mesin basis data.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

  <details>
  <summary><h3>D. Pola Polymorphic dan Attribute untuk katalog e-commerce</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan katalog produk dengan atribut beragam menggunakan pola Polymorphic dan Attribute.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Polymorphic Pattern: dokumen berbeda bentuk dalam satu koleksi</li>
    <li>Attribute Pattern: mengubah pasangan kunci-nilai dinamis menjadi larik `{k, v}`</li>
    <li>Pembuatan satu compound index pada `atribut.k` dan `atribut.v`</li>
    <li>Efisiensi pencarian spesifikasi produk yang beragam</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pola Attribute memindahkan atribut produk yang sangat bervariasi (misalnya ukuran layar TV, kapasitas RAM laptop, ukuran sepatu) dari field tingkat atas ke dalam larik subdokumen seragam `[{k: "ram_gb", v: 16}, {k: "warna", v: "hitam"}]`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tanpa Attribute Pattern, $M$ variasi atribut membutuhkan hingga $M$ indeks terpisah (melampaui batas 64 indeks per koleksi). Dengan Attribute Pattern, cukup 1 multikey compound index `{ "atribut.k": 1, "atribut.v": 1 }`.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah marketplace di Indonesia menjual 2 juta SKU dari 400 kategori berbeda yang total memiliki 1.200 atribut unik. Memakai Attribute Pattern memangkas jumlah indeks dari ratusan menjadi 1 indeks utama pada larik atribut dengan ukuran indeks terkendali.</p>
  <p>Latihan: Ubah dokumen produk berkunci dinamis `{nama: "Kemeja", ukuran: "L", bahan: "Katun", motif: "Batik"}` menjadi struktur Attribute Pattern dan tuliskan definisi indeksnya.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Pola Polymorphic dan Attribute memungkinkan satu koleksi melayani entitas heterogen sambil tetap efisien diindeks.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

  <details>
  <summary><h3>E. Anti-pola skema: unbounded array dan lookup berlebihan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi dan memperbaiki anti-pola skema MongoDB sebelum berdampak pada produksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Unbounded array yang memicu fragmentasi dan relokasi dokumen</li>
    <li>Nested document terlalu dalam (di atas 4–5 tingkat) yang menyulitkan kueri</li>
    <li>Penggunaan `$lookup` berantai layaknya sistem relasional</li>
    <li>Koleksi berjumlah ribuan (massive number of collections) dan overhead metadata WiredTiger</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Anti-pola skema adalah keputusan desain yang bertentangan dengan arsitektur penyimpanan BSON dan WiredTiger, seperti larik tumbuh tak terbatas (unbounded array) dan ribuan koleksi per tenant.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap koleksi dan indeks membuka berkas/handle di WiredTiger; jika 1 tenant memiliki 10 koleksi dengan 3 indeks, maka 1.000 tenant terpisah menciptakan $1.000 \times (10 + 30) = 40.000$ berkas aktif, menghabiskan deskriptor berkas dan memori metadata.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Startup SaaS B2B yang awalnya membuat 1 koleksi `transaksi_<tenantId>` untuk tiap dari 3.000 UMKM mengalami kelambatan startup dan kehabisan memori. Menggabungkannya ke satu koleksi `transaksi` dengan field `tenant_id` di indeks memangkas berkas terbuka dari ribuan menjadi belasan.</p>
  <p>Latihan: Audit skema berikut: koleksi `user` berisi larik `riwayat_login` (rata-rata 5.000 item/user) dan 500 koleksi terpisah per cabang toko. Jelaskan masalahnya dan usulkan perbaikan.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Menghindari unbounded array, multi-koleksi per tenant, dan join berantai menjaga performa MongoDB tetap konsisten seiring pertumbuhan data.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Operasi CRUD Dasar dan Semantik Penulisan</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas operasi Create, Read, Update, dan Delete pada MongoDB beserta semantik atomisitas dokumen tunggal dan kontrol konkurensi.</p>

  <details>
  <summary><h3>A. Operasi penyisipan insertOne, insertMany, dan atomisitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan `insertOne` dan `insertMany` serta memahami perbedaan mode `ordered: true` dan `ordered: false`.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Semantik atomik pada level dokumen tunggal (single-document atomicity)</li>
    <li>Perilaku `insertMany` dengan `ordered: true` (berhenti saat error) vs `false`</li>
    <li>Penanganan duplikasi `_id` atau pelanggaran unique index (kode error 11000)</li>
    <li>Pembuatan `_id` di sisi klien vs server</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap operasi tulis pada satu dokumen di MongoDB bersifat atomik: perubahan pada beberapa field maupun subdokumen di dalam dokumen yang sama berhasil seluruhnya atau gagal seluruhnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada `insertMany` terhadap $N$ dokumen dengan `ordered: true`, jika dokumen ke-$k$ gagal, dokumen $1 \dots k-1$ tetap tersimpan dan dokumen $k+1 \dots N$ tidak diproses. Dengan `ordered: false`, server mencoba menyisipkan seluruh $N$ dokumen secara paralel/independen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat mengimpor batch 1.000 baris log transaksi di mana baris ke-120 memiliki `_id` duplikat, `ordered: true` menghentikan proses di baris ke-120 (880 baris tertinggal), sedangkan `ordered: false` tetap menyisipkan 999 baris valid dan melaporkan 1 error duplikat.</p>
  <p>Latihan: Jelaskan skenario kapan Anda harus memakai `ordered: false` dibanding `ordered: true` saat melakukan migrasi 50.000 data pelanggan awal.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Pemilihan `ordered` pada `insertMany` menentukan ketahanan proses ingesti batch terhadap data kotor.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

  <details>
  <summary><h3>B. Kueri dasar find, proyeksi, dan manajemen kursor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis kueri `find()` dengan proyeksi inklusi/eksklusi yang efisien serta mengelola siklus hidup kursor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Filter dokumen dan proyeksi field (`1` inklusi, `0` eksklusi)</li>
    <li>Aturan larangan pencampuran inklusi dan eksklusi (kecuali `_id`)</li>
    <li>Cara kerja kursor, ukuran batch (`batchSize`), dan batas waktu idle kursor (10 menit)</li>
    <li>Metode `limit()`, `skip()`, dan bahaya `skip()` besar pada paginasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Proyeksi membatasi field yang dikirim server ke klien sehingga menghemat bandwidth dan serialisasi BSON. Kursor adalah penunjuk hasil kueri di server yang mengirim dokumen dalam kelompok (batch), default batch pertama 101 dokumen atau maksimal 16 MB.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kompleksitas paginasi berbasis `skip(S).limit(L)` adalah $O(S + L)$ karena server tetap memindai dan membuang $S$ dokumen pertama; paginasi berbasis kursor (`_id > last_id` atau keyset) menjaga kompleksitas $O(L)$ dengan bantuan indeks.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada halaman ke-500 sebuah daftar produk (20 produk/halaman), `skip(9980).limit(20)` memaksa pemindaian 10.000 entri indeks. Beralih ke kueri keyset `{ _id: { $gt: lastSeenId } }` dengan `limit(20)` hanya membaca 20 entri.</p>
  <p>Latihan: Tuliskan kueri `find` untuk mengambil hanya `nama` dan `harga` (tanpa `_id`) dari produk kategori `elektronik`, diurutkan dari termurah, halaman berikutnya setelah `last_id`.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Proyeksi selektif dan paginasi berbasis keyset mencegah pemborosan I/O jaringan dan CPU pada dataset besar.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

  <details>
  <summary><h3>C. Operator pembaruan $set, $inc, $push, $pull, dan positional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memodifikasi field dan elemen larik secara inkremental menggunakan operator update tanpa menimpa seluruh dokumen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Operator skalar: `$set`, `$unset`, `$inc`, `$min`, `$max`, `$currentDate`</li>
    <li>Operator larik: `$push`, `$addToSet`, `$pull`, `$pop`</li>
    <li>Modifikasi bersyarat dengan `$each`, `$slice`, dan `$sort` di dalam `$push`</li>
    <li>Positional operator `$`, `$[]`, dan `arrayFilters` (`$[elem]`)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Operator pembaruan memungkinkan modifikasi parsial dokumen di sisi server secara atomik tanpa perlu pola baca-ubah-tulis-ulang di aplikasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menjaga ukuran larik tetap terbatas (capped array) saat menambahkan item baru, kombinasikan `$push` dengan `$each`, `$sort`, dan `$slice: -K` agar panjang larik tidak pernah melebihi $K$ elemen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk mengurangi stok barang secara aman dari balapan (race condition), gunakan filter bersyarat `db.produk.updateOne({ _id: id, stok: { $gte: qty } }, { $inc: { stok: -qty } })`. Operasi ini hanya berhasil jika stok mencukupi pada saat eksekusi atomik.</p>
  <p>Latihan: Tuliskan perintah `updateOne` menggunakan `arrayFilters` untuk menaikkan `harga` sebesar 10% hanya pada item di larik `varian` yang memiliki `ukuran: "XL"`.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Operator update atomik seperti `$inc` dengan prakondisi filter menghilangkan kebutuhan kunci terdistribusi untuk pembaruan angka sederhana.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

  <details>
  <summary><h3>D. Operasi penghapusan dan koleksi berumur terbatas (TTL)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih mekanisme penghapusan data yang efisien antara `deleteOne`/`deleteMany`, TTL index, dan `drop()`.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan `deleteOne`, `deleteMany`, dan `collection.drop()`</li>
    <li>Konfigurasi TTL index untuk kedaluwarsa otomatis dokumen</li>
    <li>Siklus kerja background thread TTL (setiap 60 detik)</li>
    <li>Dampak penghapusan massal terhadap fragmentasi dan ruang kosong WiredTiger</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>`deleteMany()` menghapus dokumen satu per satu dan mencatat setiap penghapusan ke oplog sehingga mahal untuk jutaan dokumen; `drop()` menghapus seluruh koleksi dan indeksnya hampir seketika.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>TTL index mewajibkan field bertipe `Date` (atau larik `Date`) dan indeks tunggal (bukan compound index); thread pembersih berjalan tiap 60 detik, sehingga kedaluwarsa tidak dijamin tepat pada milidetik `expireAfterSeconds`.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Koleksi `otp_verifikasi` menyimpan 200.000 kode OTP per hari. Dengan TTL index `{ created_at: 1 }, { expireAfterSeconds: 300 }`, dokumen otomatis terhapus sekitar 5–6 menit setelah dibuat tanpa perlu cron job penghapusan manual.</p>
  <p>Latihan: Mengapa TTL index tidak bekerja pada field `created_at` yang disimpan sebagai string `"2026-12-15"` atau angka Unix timestamp? Bagaimana memperbaikinya?</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>TTL index mengotomatiskan pembersihan data sementara, sedangkan `drop()` atau partisi koleksi per bulan jauh lebih efisien untuk penghapusan arsip massal.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

  <details>
  <summary><h3>E. Kontrol konkurensi optimistik dan findOneAndUpdate</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan kontrol konkurensi optimistik (OCC) dengan field versi serta menggunakan `findOneAndUpdate` secara tepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola `findOneAndUpdate` dan opsi `returnDocument: "after"` vs `"before"`</li>
    <li>Implementasi Optimistic Concurrency Control (OCC) menggunakan field `version`</li>
    <li>Pola `upsert: true` dengan `$setOnInsert` untuk operasi idempoten</li>
    <li>Kasus penggunaan antrean tugas sederhana (claim task) secara atomik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>`findOneAndUpdate` mengeksekusi pencarian dan pembaruan dalam satu langkah atomik serta mengembalikan dokumen sebelum atau sesudah perubahan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada OCC, aplikasi membaca dokumen dengan versi $v$, melakukan komputasi, lalu memperbarui dengan syarat `{ _id: id, version: v }` dan `{ $inc: { version: 1 }, $set: ... }`. Jika `modifiedCount == 0`, berarti ada proses lain yang lebih dulu mengubah dokumen tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada worker pengirim email, dua worker bersamaan memanggil `findOneAndUpdate({ status: "pending" }, { $set: { status: "processing", worker_id: W } })`. Karena atomik, hanya 1 worker yang mendapatkan dokumen tertentu; tidak ada email terkirim ganda.</p>
  <p>Latihan: Rancang kueri `findOneAndUpdate` dengan `upsert: true` dan `$setOnInsert` untuk mencatat ringkasan kunjungan harian per URL tanpa menimpa tanggal pembuatan awal.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Kombinasi `findOneAndUpdate` dan OCC memberi jaminan konsistensi tinggi tanpa penguncian pesimistis lintas jaringan.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Bahasa Kueri MongoDB (MQL) dan Evaluasi Ekspresi</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas operator kueri MQL untuk dokumen bersarang, larik, pola teks, dan perbandingan antar-field beserta implikasinya terhadap indeks.</p>

  <details>
  <summary><h3>A. Operator perbandingan, logika, dan keberadaan elemen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun predikat kueri kompleks menggunakan operator perbandingan, logika, dan pemeriksaan tipe/keberadaan field.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Operator perbandingan: `$eq`, `$ne`, `$gt`, `$gte`, `$lt`, `$lte`, `$in`, `$nin`</li>
    <li>Operator logika: `$and`, `$or`, `$nor`, `$not`</li>
    <li>Operator elemen: `$exists` dan `$type`</li>
    <li>Perbedaan perilaku `{ field: null }` dengan `{ field: { $exists: false } }`</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>MQL (MongoDB Query Language) mengekspresikan filter dalam bentuk dokumen BSON. Pengujian `{ field: null }` mencocokkan dokumen yang bernilai `null` sekaligus dokumen yang tidak memiliki `field` tersebut sama sekali.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk mencocokkan hanya dokumen yang benar-benar memiliki `field` bernilai `null`, gunakan `{ field: { $type: "null" } }` (atau kode BSON tipe 10).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam koleksi 5 juta produk, filter `{ diskon: null }` mengembalikan 4,2 juta produk (termasuk yang tidak memiliki field `diskon`), sedangkan `{ diskon: { $type: "null" } }` hanya mengembalikan 12.000 produk yang eksplisit disetel `diskon: null`.</p>
  <p>Latihan: Tuliskan filter MQL untuk mencari transaksi berstatus bukan `batal` (`$ne`), nominal antara Rp100.000 dan Rp500.000 inklusif, serta memiliki field `kode_promo`.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Ketelitian membedakan nilai `null`, field hilang, dan operator `$ne`/`$nin` mencegah kesalahan logika penyaringan data.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

  <details>
  <summary><h3>B. Kueri larik dengan $elemMatch, $all, dan $size</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan semantik pencocokan elemen larik terpisah dengan `$elemMatch` pada larik subdokumen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencocokan langsung pada larik skalar dan notasi indeks posisi (`items.0`)</li>
    <li>Perbedaan `{ "items.qty": {$gt: 5}, "items.harga": {$lt: 10000} }` vs `$elemMatch`</li>
    <li>Penggunaan `$all` untuk mensyaratkan seluruh elemen hadir tanpa peduli urutan</li>
    <li>Keterbatasan `$size` yang tidak dapat menerima rentang dan tidak memakai indeks</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tanpa `$elemMatch`, dua syarat pada elemen larik yang sama dapat dipenuhi oleh dua elemen berbeda di dalam larik. `$elemMatch` memaksa minimal satu elemen tunggal di dalam larik memenuhi seluruh kondisi sekaligus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Karena `$size: k` tidak memanfaatkan indeks B-tree, untuk kueri rentang jumlah elemen larik (misal `jumlah_item >= 3`), simpan field tambahan `jumlah_item` yang diindeks dan diperbarui lewat `$inc`.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah pesanan memiliki `items: [{ nama: "A", qty: 10, harga: 50000 }, { nama: "B", qty: 1, harga: 5000 }]`. Kueri tanpa `$elemMatch` tetap meloloskan pesanan ini meski tidak ada satu pun item yang `qty > 5` sekaligus `harga < 10000`. Dengan `$elemMatch`, pesanan tersebut tersaring dengan benar.</p>
  <p>Latihan: Tuliskan kueri mencari mahasiswa yang memiliki nilai mata kuliah `Basis Data` dengan skor $\ge 80$ pada larik `transkrip: [{ mk, skor }]`.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>`$elemMatch` wajib dipakai whenever dua atau lebih kondisi harus berlaku pada elemen larik subdokumen yang sama.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

  <details>
  <summary><h3>C. Kueri dokumen bersarang dan notasi titik (dot notation)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan kueri pada subdokumen bertingkat menggunakan notasi titik tanpa terjebak pencocokan urutan field.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencocokan persis subdokumen vs notasi titik (`alamat.kota`)</li>
    <li>Sensitivitas urutan field pada pencocokan objek utuh</li>
    <li>Akses elemen spesifik larik lewat notasi titik (`alamat.0.kota`)</li>
    <li>Pemasangan indeks pada field bersarang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pencocokan subdokumen utuh seperti `{ alamat: { kota: "Bandung", provinsi: "Jawa Barat" } }` menuntut kesamaan jumlah field dan urutan kunci BSON yang identik, sedangkan notasi titik `{ "alamat.kota": "Bandung", "alamat.provinsi": "Jawa Barat" }` bebas dari ketergantungan urutan dan toleran terhadap field tambahan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Indeks pada `{ "alamat.kota": 1 }` mendukung kueri notasi titik secara penuh dengan kompleksitas pencarian B-tree $O(\log N)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ketika layanan mobile mengirim JSON dengan urutan field berubah (`provinsi` sebelum `kota`), kueri pencocokan objek utuh gagal menemukan 100% dokumen lama. Mengubahnya ke notasi titik langsung memulihkan akurasi kueri.</p>
  <p>Latihan: Berikan contoh dokumen `pengguna` dengan subdokumen `kontak.darurat.telepon` dan tuliskan kueri serta definisi indeks untuk mencarinya.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Selalu gunakan notasi titik untuk menyaring isi subdokumen kecuali Anda memang menguji kesamaan biner seluruh struktur objek.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

  <details>
  <summary><h3>D. Pencarian teks dan ekspresi reguler yang aman indeks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan `$regex` secara aman tanpa melumpuhkan indeks B-tree dan memahami batas pencarian teks di MongoDB.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspresi reguler berjangkar (`^prefix`) vs tidak berjangkar (`contains`)</li>
    <li>Pengaruh opsi `i` (case-insensitive) terhadap pemanfaatan indeks</li>
    <li>Alternatif case-insensitive index menggunakan `collation` (`strength: 2`)</li>
    <li>Batas pencarian full-text kompleks (diserahkan ke Elasticsearch di Buku 11)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Operator `$regex` hanya dapat melakukan pemindaian rentang indeks (index range scan) yang efisien apabila pola berjangkar di awal string (`^abc`) dan bersifat case-sensitive (atau memakai collation yang cocok dengan indeks).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika pola `$regex` tidak berjangkar (misalnya `/kopi/i`), server harus memindai seluruh entri indeks atau seluruh koleksi ($O(N)$), dengan tambahan biaya kompilasi regex per dokumen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada koleksi 2 juta pengguna, pencarian `{ email: { $regex: "^budi@", $options: "i" } }` pada indeks standar memindai seluruh 2 juta kunci indeks (~1.400 ms). Menambahkan indeks dengan `collation: { locale: "en", strength: 2 }` dan kueri berjangkar menurunkan waktu eksekusi menjadi kurang dari 2 ms.</p>
  <p>Latihan: Ubah kueri `{ sku: { $regex: "ELEC", $options: "i" } }` yang lambat agar dapat memanfaatkan indeks B-tree secara optimal jika kode `ELEC` selalu berada di awal SKU.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Gunakan regex berjangkar atau collation untuk pencocokan awalan, dan delegasikan pencarian kata bebas berskala besar ke mesin pencari khusus.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

  <details>
  <summary><h3>E. Evaluasi $expr dan perbandingan antar-field</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan operator `$expr` untuk membandingkan dua field dalam satu dokumen serta memahami keterbatasan indeksnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sintaks `$expr` dengan ekspresi agregasi (`$gt`, `$subtract`, `$strLenCP`)</li>
    <li>Kapan `$expr` dapat dan tidak dapat menggunakan indeks (MongoDB 5.0+)</li>
    <li>Kombinasi predikat terindeks di luar `$expr` untuk mempersempit kandidat</li>
    <li>Alternatif komputasi field turunan saat penulisan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Operator `$expr` memungkinkan penggunaan ekspresi pipeline agregasi di dalam kueri `find`, termasuk membandingkan nilai satu field dengan field lain dalam dokumen yang sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menjaga kinerja kueri `$expr` pada koleksi besar, sertakan predikat selektif terindeks di tingkat atas kueri agar jumlah dokumen yang dievaluasi `$expr` berkurang dari $N$ menjadi $N_{filtered} \ll N$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mencari transaksi yang biaya kirimnya melebihi harga barang: `{ status: "selesai", $expr: { $gt: ["$ongkir", "$subtotal"] } }`. Indeks `{ status: 1 }` menyaring dari 10 juta dokumen menjadi 50.000 transaksi selesai sebelum `$expr` dijalankan.</p>
  <p>Latihan: Tuliskan kueri memakai `$expr` untuk menemukan produk di mana `stok_aktual` kurang dari `stok_minimum`, disertai filter awal kategori aktif.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>`$expr` sangat ekspresif untuk perbandingan internal dokumen, tetapi kinerjanya bergantung pada penyaringan awal atau komputasi field flag saat tulis.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Arsitektur Indeks B-Tree dan Strategi Pengindeksan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas struktur internal B-tree pada WiredTiger, penyusunan compound index dengan aturan ESR, tipe indeks khusus, dan analisis rencana eksekusi.</p>

  <details>
  <summary><h3>A. Struktur B-tree pada WiredTiger dan kompleksitas pencarian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan cara kerja indeks B-tree di MongoDB serta menghitung kedalaman pohon dan biaya penyisipan indeks.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Organisasi kunci terurut pada node internal dan leaf B-tree</li>
    <li>Kompleksitas pencarian $O(\log_B N)$ dengan faktor percabangan $B$</li>
    <li>Biaya tambahan pada operasi tulis: memperbarui B-tree untuk setiap indeks</li>
    <li>Batas praktis jumlah indeks per koleksi (maksimal 64 indeks)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>MongoDB menggunakan struktur B-tree (pada mesin penyimpanan WiredTiger) untuk menyimpan nilai field terpilih dalam keadaan terurut beserta penunjuk record menuju dokumen asli.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kedalaman pohon B-tree untuk $N$ dokumen dengan faktor percabangan efektif $B$ adalah $h \approx \lceil \log_B N \rceil$. Jika $N = 10^8$ dan $B = 200$, maka $h \approx \lceil \log_{200}(10^8) \rceil = 4$ tingkat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah koleksi dengan 100 juta dokumen hanya memerlukan sekitar 4 lompatan halaman B-tree untuk menemukan kunci. Namun, jika koleksi tersebut memiliki 12 indeks, setiap operasi `insert` harus memperbarui 12 B-tree berbeda, meningkatkan amplifikasi tulis secara nyata.</p>
  <p>Latihan: Hitung perkiraan kedalaman B-tree untuk koleksi berisi 10 juta dokumen jika tiap halaman node menampung rata-rata 150 kunci ($B = 150$).</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Indeks mempercepat pembacaan secara logaritmik namun menambah biaya memori RAM dan penulisan pada setiap operasi mutasi.</p>
  <p>Sumber: Bradshaw et al. (2019); MongoDB Docs.</p>
  </details>

  <details>
  <summary><h3>B. Single-field, compound index, dan aturan ESR</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang compound index yang optimal untuk kueri gabungan filter, pengurutan, dan rentang memakai aturan ESR.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prefix rule pada compound index `{ a: 1, b: 1, c: 1 }`</li>
    <li>Aturan ESR: Equality terlebih dahulu, lalu Sort, lalu Range</li>
    <li>Mengapa menempatkan field Range sebelum Sort memicu in-memory sort</li>
    <li>Arah pengurutan (`1` vs `-1`) pada compound index dan pemindaian terbalik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Compound index mengindeks beberapa field secara berurutan. Aturan ESR (Equality, Sort, Range) adalah pedoman menyusun urutan field dalam compound index: field persamaan persis (`=`, `$in` kecil) diletakkan pertama, diikuti field pengurutan (`sort`), lalu field rentang (`$gt`, `$lt`, `$ne`).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Indeks `{ a: 1, b: 1, c: 1 }` dapat melayani kueri pada `{ a }`, `{ a, b }`, dan `{ a, b, c }`, tetapi tidak efektif untuk kueri yang hanya menyebut `{ b }` atau `{ c }` tanpa `{ a }`.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk kueri `find({ kota: "Surabaya", harga: { $gte: 100000 } }).sort({ rating: -1 })`, indeks `{ kota: 1, harga: 1, rating: -1 }` tetap memaksa tahap `SORT` di memori (terbatas 100 MB). Mengubah urutan menjadi `{ kota: 1, rating: -1, harga: 1 }` (ESR) menghilangkan tahap `SORT` sepenuhnya.</p>
  <p>Latihan: Tentukan compound index terbaik berdasarkan aturan ESR untuk kueri: `find({ toko_id: 42, tanggal: { $gte: D1, $lte: D2 }, status: "lunas" }).sort({ total: -1 })`.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan aturan ESR mencegah kesalahan pengurutan memori berlebih yang menjadi penyebab tersering kueri melambat saat data membesar.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

  <details>
  <summary><h3>C. Multikey index untuk larik dan batas produk Kartesius</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan multikey index pada larik dan menghindari ledakan entri indeks akibat dua larik sekaligus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cara kerja multikey index: satu entri indeks untuk setiap elemen larik</li>
    <li>Aturan larangan mengindeks dua field larik dalam satu compound index</li>
    <li>Dampak pembaruan larik panjang terhadap biaya penulisan indeks</li>
    <li>Kombinasi multikey index dengan `$elemMatch`</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika sebuah field yang diindeks bernilai larik, MongoDB otomatis menandai indeks tersebut sebagai multikey index dan membuat satu entri kunci untuk setiap elemen unik di dalam larik tersebut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>MongoDB melarang dua field larik berbeda diindeks dalam satu compound index karena produk Kartesius antara larik berukuran $m$ dan $n$ akan menghasilkan $m \times n$ entri indeks per dokumen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika dokumen memiliki `tag` berisi 20 elemen pada 1 juta dokumen, multikey index menyimpan hingga 20 juta entri kunci. Jika developer mencoba membuat compound index `{ tag: 1, kategori_larik: 1 }` di mana keduanya larik, MongoDB langsung menolak dengan error `cannot index parallel arrays`.</p>
  <p>Latihan: Jelaskan mengapa penyisipan 1 dokumen baru dengan larik berisi 50 elemen ke koleksi berindeks multikey membutuhkan jauh lebih banyak pembaruan kunci dibanding dokumen biasa.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Multikey index sangat efisien untuk mencari isi larik, asalkan panjang larik terkendali dan hanya ada maksimal satu field larik per compound index.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

  <details>
  <summary><h3>D. Partial, sparse, unique, dan TTL index</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperkecil ukuran indeks dan menegakkan keunikan bersyarat memakai partial, sparse, dan unique index.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan `sparse` index (hanya dokumen yang punya field) vs `partial` index (`partialFilterExpression`)</li>
    <li>Keunggulan `partial` index untuk mengindeks subhimpunan aktif saja</li>
    <li>Kombinasi `unique: true` dengan `partialFilterExpression` untuk field opsional</li>
    <li>Pengurangan jejak RAM indeks dengan mengecualikan dokumen arsip</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>`Partial index` hanya mengindeks dokumen yang memenuhi `partialFilterExpression`, sehingga ukuran indeks menyusut drastis. `Sparse index` hanya mengindeks dokumen yang memiliki field terkait (meski bernilai `null`).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika fraksi dokumen yang memenuhi syarat partial filter adalah $p$ (misal $p = 0{,}05$ untuk status `pending`), ukuran indeks berkurang sekitar $(1 - p) = 95\%$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada koleksi 20 juta pesanan di mana 98% sudah selesai dan hanya 2% (400.000 dokumen) berstatus `menunggu_bayar`, indeks partial `{ pelanggan_id: 1 }` dengan filter `{ status: "menunggu_bayar" }` menyusut dari ~600 MB menjadi ~12 MB dan muat sepenuhnya di RAM.</p>
  <p>Latihan: Tuliskan perintah `createIndex` untuk membuat indeks unik pada `nomor_ktp` yang hanya berlaku jika `nomor_ktp` bertipe string (mengabaikan dokumen tanpa KTP).</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Partial index adalah teknik paling efektif untuk menjaga indeks tetap muat di cache WiredTiger pada tabel historis berukuran raksasa.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

  <details>
  <summary><h3>E. Covered query dan analisis explain("executionStats")</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca keluaran `explain("executionStats")` dan merancang covered query tanpa membaca dokumen dari disk.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membaca tahap rencana: `IXSCAN`, `FETCH`, `COLLSCAN`, `SORT`, `PROJECTION_COVERED`</li>
    <li>Syarat terjadinya covered query (`totalDocsExamined == 0`)</li>
    <li>Mengapa proyeksi harus mengecualikan `_id` jika `_id` tidak ada di indeks</li>
    <li>Batasan covered query pada multikey index dan sharded cluster</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Covered query adalah kueri yang seluruh filter dan field proyeksinya terpenuhi langsung dari entri indeks B-tree, sehingga server tidak perlu melakukan tahap `FETCH` ke dokumen asli (`totalDocsExamined = 0`).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat mutlak covered query: (1) seluruh field pada filter dan proyeksi termasuk dalam satu indeks, (2) `_id: 0` (kecuali `_id` ada di indeks), dan (3) tidak ada field yang merupakan larik atau subdokumen yang memicu pemeriksaan dokumen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk indeks `{ email: 1, nama: 1 }`, kueri `db.users.find({ email: "a@b.id" }, { _id: 0, nama: 1 }).explain("executionStats")` menampilkan `stage: "PROJECTION_COVERED"` dan `totalDocsExamined: 0`, memangkas latensi dari ~3 ms menjadi kurang dari 0,3 ms.</p>
  <p>Latihan: Analisis hasil `explain`: `nReturned: 10`, `totalKeysExamined: 10`, `totalDocsExamined: 10`, `stage: "FETCH"`. Apa satu perubahan proyeksi yang bisa membuatnya menjadi covered query jika indeksnya `{ kode: 1, judul: 1 }`?</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Menguasai `explain("executionStats")` mengubah optimasi kueri dari tebakan menjadi diagnosis berbasis metrik pasti.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Indeks Khusus: Geospasial, Teks, dan Wildcard</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas indeks MongoDB khusus untuk lokasi geografis, pencarian teks dasar, skema dinamis, dan analisis biaya pemeliharaan indeks.</p>

  <details>
  <summary><h3>A. Indeks 2dsphere dan objek GeoJSON untuk aplikasi transportasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyimpan koordinat geografis dalam format GeoJSON dan membangun indeks `2dsphere` untuk geometri bola bumi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Format standar GeoJSON: `Point`, `LineString`, `Polygon`</li>
    <li>Aturan urutan koordinat GeoJSON: `[longitude, latitude]` (bukan lat, long!)</li>
    <li>Perbedaan indeks `2dsphere` (bola bumi) vs `2d` (bidang datar)</li>
    <li>Pemasangan compound `2dsphere` dengan filter kategori/status</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Indeks `2dsphere` mendukung kueri yang menghitung geometri pada permukaan menyerupai bola bumi (WGS84). Format GeoJSON mensyaratkan struktur `{ type: "Point", coordinates: [bujur, lintang] }`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rentang valid koordinat GeoJSON adalah bujur (longitude) $[-180, 180]$ dan lintang (latitude) $[-90, 90]$; untuk Indonesia berada di sekitar bujur $95^{\circ}$ hingga $141^{\circ}$ BT dan lintang $-11^{\circ}$ hingga $6^{\circ}$ LU.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk aplikasi ojek daring di Jakarta, koordinat pengemudi disimpan sebagai `{ type: "Point", coordinates: [106.8456, -6.2088] }` dengan compound index `{ status_aktif: 1, lokasi: "2dsphere" }` agar pencarian pengemudi `tersedia` di sekitar penumpang langsung tersaring di indeks.</p>
  <p>Latihan: Perbaiki dokumen salah berikut `{ lokasi: { type: "Point", coordinates: [-6.9175, 107.6191] } }` (Bandung) dan tuliskan perintah `createIndex` bersama field `tipe_kendaraan`.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Urutan `[longitude, latitude]` dan penggabungan predikat kesamaan di depan indeks `2dsphere` krusial bagi aplikasi berbasis lokasi.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

  <details>
  <summary><h3>B. Kueri $near, $geoWithin, dan perhitungan jarak bola</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih operator `$nearSphere`, `$geoWithin`, dan tahap agregasi `$geoNear` sesuai kebutuhan aplikasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>`$near` dan `$nearSphere` dengan `$maxDistance` dalam meter</li>
    <li>`$geoWithin` dengan `$centerSphere` dan poligon wilayah (geofencing)</li>
    <li>Tahap `$geoNear` dalam aggregation pipeline untuk mengembalikan jarak terhitung</li>
    <li>Konversi jarak meter ke radian untuk `$centerSphere`</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>`$nearSphere` mengembalikan dokumen terurut dari terdekat ke terjauh di sekitar titik pusat, sedangkan `$geoWithin` menyaring dokumen di dalam area (lingkaran atau poligon) tanpa mengurutkan hasil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada `$centerSphere: [[lon, lat], radiusRadian]`, jari-jari dalam radian dihitung sebagai $\theta = d_{km} / R_{bumi}$ dengan radius ekuatorial rata-rata bumi $R_{bumi} \approx 6.378{,}1$ km.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk mencari gerai kopi dalam radius 5 km di sekitar Monas (`[106.8272, -6.1754]`) memakai `$centerSphere`, radian yang dipakai adalah $5 / 6.378{,}1 \approx 0{,}0007839$ radian. Jika butuh jarak pasti dalam meter di hasil respons, gunakan `$geoNear` dengan `distanceField: "jarak_m"`.</p>
  <p>Latihan: Hitung nilai radian untuk radius pencarian 12 km pada `$centerSphere` dan tuliskan kueri `$geoWithin` untuk mengecek apakah titik kurir berada di dalam poligon zona pengiriman.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>`$geoNear` menjadi standar produksi untuk tampilan daftar lokasi terdekat karena otomatis menyertakan jarak terukur di tiap dokumen.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

  <details>
  <summary><h3>C. Indeks teks multi-bahasa dan pembobotan relevansi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan `text index` bawaan MongoDB untuk pencarian kata sederhana dan memahami batasannya dibanding Elasticsearch.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembuatan `text index` tunggal atau berbobot (`weights`) per koleksi</li>
    <li>Tokenisasi, stemming, dan stop words bawaan (keterbatasan Bahasa Indonesia)</li>
    <li>Kueri `$text: { $search: ... }` dan pengurutan dengan `$meta: "textScore"`</li>
    <li>Kapan tetap di MongoDB vs beralih ke Elasticsearch (Buku 11)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>`Text index` mendukung pencarian kata kunci pada field string dengan dukungan stemming dan stop words untuk sekitar 15 bahasa bawaan (seperti `english`), namun belum menyertakan stemmer Bahasa Indonesia secara native.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap koleksi hanya boleh memiliki maksimal 1 `text index`. Untuk dokumen berbahasa Indonesia, setel `default_language: "none"` agar kata tidak dipotong keliru oleh aturan stemming bahasa Inggris.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada katalog kecil berisi 30.000 artikel blog berbahasa Indonesia, `createIndex({ judul: "text", isi: "text" }, { weights: { judul: 10, isi: 2 }, default_language: "none" })` memberi bobot kecocokan judul 5 kali lebih tinggi daripada isi tanpa pemotongan kata yang salah.</p>
  <p>Latihan: Tuliskan definisi `text index` pada koleksi `resep` dengan bobot `nama_masakan: 5` dan `bahan: 2`, serta jelaskan mengapa `default_language: "none"` disarankan untuk konten Bahasa Indonesia.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>`Text index` bawaan cukup untuk fitur pencarian sederhana pada dataset kecil-menengah, sementara fitur fuzzy, sinonim, dan Bahasa Indonesia tingkat lanjut ditangani di Buku 11.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

  <details>
  <summary><h3>D. Wildcard index untuk skema dinamis dan konsekuensi ruang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan wildcard index secara terbatas pada subdokumen atribut dinamis dan menghitung dampaknya terhadap penyimpanan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sintaks wildcard index (`"metadata.$**": 1`) vs seluruh dokumen (`"$**": 1`)</li>
    <li>Opsi `wildcardProjection` untuk mengecualikan field berisiko tinggi</li>
    <li>Batasan wildcard index (tidak mendukung `unique`, `TTL`, atau pengurutan antar field)</li>
    <li>Perbandingan ruang penyimpanan dengan Attribute Pattern</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Wildcard index mengindeks seluruh field (atau seluruh field di bawah subdokumen tertentu) tanpa harus mengetahui nama field-nya terlebih dahulu saat pembuatan indeks.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika rata-rata dokumen memiliki $F$ field di bawah `metadata`, wildcard index `"metadata.$**": 1` menghasilkan $F$ entri kunci indeks per dokumen sehingga ukuran indeks sebanding dengan $N \times F$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada platform webhook dengan payload `metadata` acak berisi rata-rata 18 field per event dan 5 juta event, `"metadata.$**": 1` menciptakan 90 juta entri kunci (~3,2 GB). Menggunakan `wildcardProjection` untuk mengecualikan field `metadata.raw_log` yang tak pernah dicari memangkas ukuran indeks sebesar 65%.</p>
  <p>Latihan: Tuliskan perintah membuat wildcard index hanya pada subdokumen `custom_fields` sambil mengecualikan `custom_fields.catatan_panjang`.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Wildcard index berguna untuk metadata dinamis yang benar-benar tak terprediksi, namun harus selalu dibatasi pada jalur subdokumen tertentu.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

  <details>
  <summary><h3>E. Perbandingan biaya pemeliharaan indeks terhadap throughput tulis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi keseimbangan antara percepatan baca melalui indeks dengan penurunan throughput operasi tulis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Amplifikasi tulis pada B-tree saat jumlah indeks bertambah</li>
    <li>Dampak ukuran seluruh indeks terhadap rasio cache WiredTiger</li>
    <li>Deteksi indeks tidak terpakai dengan `$indexStats`</li>
    <li>Prosedur penghapusan dan pembangunan indeks aman di produksi (`rolling` / background)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap indeks tambahan mempercepat kueri baca tertentu tetapi memaksa mesin penyimpanan memperbarui satu B-tree ekstra dan menahan lebih banyak halaman kotor (dirty pages) di cache pada setiap insert, update, atau delete.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika waktu tulis dasar dengan 1 indeks `_id` adalah $t_0$ dan tiap indeks baru menambah beban $\delta$, maka total waktu tulis untuk $k$ indeks mendekati $T(k) = t_0 + (k - 1)\delta$; pada sistem write-heavy, kenaikan $k$ dari 2 menjadi 10 sering menurunkan throughput tulis sebesar $35\%$–$60\%$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menjalankan `db.transaksi.aggregate([{ $indexStats: {} }])` setelah 30 hari di produksi mengungkap 4 indeks lama dengan `accesses.ops = 0` yang menyita 14 GB RAM. Menghapus keempat indeks tersebut meningkatkan throughput insert sebesar 28%.</p>
  <p>Latihan: Sebuah koleksi log menerima 15.000 insert/detik dan saat ini memiliki 9 indeks, namun 3 di antaranya tidak pernah dipakai dalam 60 hari terakhir. Susun langkah aman untuk mengevaluasi dan membersihkannya.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Audit indeks berkala memakai `$indexStats` merupakan langkah pemeliharaan rutin untuk menjaga keseimbangan antara kecepatan baca dan kapasitas tulis.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Fondasi Aggregation Pipeline</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas paradigma pemrosesan bertahap pada Aggregation Pipeline, tahap-tahap inti, dan pengelolaan batas memori 100 MB.</p>

  <details>
  <summary><h3>A. Paradigma aliran data bertahap vs kueri tunggal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan kemampuan kueri `find()` dengan pemrosesan bertahap `aggregate()` serta memetakan alur dokumen antar-tahap.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep pipa Unix (Unix pipe) pada array tahapan pipeline</li>
    <li>Bentuk masukan dan keluaran dokumen di setiap stage</li>
    <li>Kapan cukup memakai `find()` vs wajib memakai `aggregate()`</li>
    <li>Eksekusi di server dibanding menarik seluruh data ke memori aplikasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aggregation Pipeline adalah kerangka kerja pemrosesan data di MongoDB yang mengalirkan dokumen melalui serangkaian tahapan (stages) berurutan, di mana keluaran satu tahap menjadi masukan tahap berikutnya (MongoDB Database Manual).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk $K$ tahap dengan ukuran aliran dokumen di tahap ke-$i$ sebesar $N_i$, total pekerjaan sistem proporsional dengan $\sum_{i=1}^{K} c_i N_i$; menyusutkan $N_1$ di tahap awal menurunkan biaya seluruh tahap hilir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menghitung total nilai belanja per kota untuk 1 juta pesanan di sisi aplikasi memaksa transfer ~400 MB data melalui jaringan. Dengan Aggregation Pipeline di server (`$match` lalu `$group`), hanya 500 dokumen ringkasan (~40 KB) yang dikirim ke aplikasi.</p>
  <p>Latihan: Jelaskan mengapa perhitungan rata-rata nilai pesanan per kategori produk lebih tepat dilakukan dengan `aggregate()` ketimbang `find()` plus loop di Python/Node.js.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Memindahkan transformasi dan agregasi ke Aggregation Pipeline memangkas lalu lintas jaringan dan beban memori aplikasi secara drastis.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

  <details>
  <summary><h3>B. Tahap penyaringan dan transformasi awal: $match, $project, $addFields</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyaring dokumen dengan `$match`, membentuk ulang skema dengan `$project`, dan menambah field komputasi dengan `$addFields` / `$set`.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sintaks `$match` yang identik dengan predikat `find()`</li>
    <li>Inklusi, eksklusi, dan penggantian nama field pada `$project`</li>
    <li>Menambah atau menimpa field tanpa menghapus field lain lewat `$addFields` (`$set`)</li>
    <li>Penghapusan field secara ringkas menggunakan `$unset`</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>`$match` menyaring aliran dokumen berdasarkan predikat MQL. `$project` menentukan field mana saja yang diteruskan (termasuk field hasil ekspresi), sedangkan `$addFields` (beserta aliasnya `$set`) menambahkan atau memperbarui field sambil mempertahankan seluruh field yang sudah ada.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Penempatan `$match` pada indeks tahap 0 memungkinkan optimizer memakai indeks B-tree sehingga kompleksitas penyaringan turun dari $O(N)$ menjadi $O(\log N + M)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada pipeline faktur, tahap `{ $match: { tahun: 2026 } }` menyisakan 120.000 dokumen dari 3 juta total, lalu `{ $set: { total_dengan_ppn: { $multiply: ["$subtotal", 1.11] } } }` menghitung nilai akhir langsung di aliran pipeline.</p>
  <p>Latihan: Tuliskan 2 tahap pipeline awal untuk mengambil pesanan berstatus `lunas` lalu menambahkan field `margin_idr` berupa selisih `harga_jual` dan `harga_modal` tanpa membuang field lainnya.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>`$match`, `$project`, dan `$set` membentuk fondasi pembersihan dan pembentukan ulang dokumen sebelum tahap pengelompokan berat.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

  <details>
  <summary><h3>C. Pengelompokan dan akumulator: $group, $sum, $avg, $push</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengelompokkan dokumen berdasarkan kunci `_id` majemuk dan menerapkan operator akumulator secara tepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur `{ $group: { _id: <ekspresi>, hasil: { <akumulator>: <ekspresi> } } }`</li>
    <li>Akumulator numerik: `$sum`, `$avg`, `$min`, `$max`, `$count`</li>
    <li>Akumulator larik: `$push`, `$addToSet`, `$first`, `$last`, `$topN`</li>
    <li>Pengelompokan global menggunakan `_id: null`</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tahap `$group` mengumpulkan seluruh dokumen dengan nilai kunci `_id` yang sama menjadi satu dokumen keluaran per kelompok unik dan menghitung ringkasan menggunakan operator akumulator.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlah dokumen keluaran `$group` sama dengan jumlah nilai `_id` unik ($G$). Jika $G$ sangat besar (mendekati $N$), penggunaan RAM `$group` meningkat linear terhadap $G$ dan rentan menyentuh batas memori 100 MB.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pipeline `{ $group: { _id: { kota: "$kota", bulan: { $month: "$tgl" } }, omzet: { $sum: "$total" }, jumlah_order: { $sum: 1 } } }` meringkas 500.000 transaksi harian menjadi 120 baris ringkasan kota-per-bulan.</p>
  <p>Latihan: Tuliskan tahap `$group` untuk menghitung total omzet, rata-rata nilai transaksi, dan daftar unik `metode_bayar` per `merchant_id`.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>`$group` memadatkan aliran data besar menjadi statistik ringkas, dengan catatan kardinalitas kunci kelompok harus terkendali.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

  <details>
  <summary><h3>D. Pemecahan larik $unwind dan rekonstruksi dokumen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu meratakan larik subdokumen dengan `$unwind` dan merakitnya kembali bila diperlukan tanpa kehilangan dokumen berlarik kosong.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perilaku default `$unwind` yang membuang dokumen berlarik kosong atau `null`</li>
    <li>Opsi `preserveNullAndEmptyArrays: true` dan `includeArrayIndex`</li>
    <li>Pola umum: `$unwind` -> `$match`/`$group` untuk analitik item transaksi</li>
    <li>Penggabungan kembali larik memakai `$push` setelah pemrosesan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>`$unwind` menduplikasi dokumen induk sebanyak jumlah elemen dalam field larik target, menghasilkan satu dokumen terpisah untuk masing-masing elemen larik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika $N$ dokumen rata-rata memiliki $k$ elemen larik, `$unwind` memperbesar aliran dokumen menjadi $N \times k$ dokumen; melakukan `$unwind` pada dua larik bertingkat berukuran $k_1$ dan $k_2$ menghasilkan ekspansi $N \times k_1 \times k_2$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk menghitung 10 SKU terlaris dari 100.000 pesanan yang rata-rata berisi 4 item, `$unwind: "$items"` menghasilkan 400.000 dokumen item sementara sebelum diringkas oleh `$group: { _id: "$items.sku", terjual: { $sum: "$items.qty" } }`.</p>
  <p>Latihan: Bagaimana cara memastikan pesanan yang larik `kupon`-nya kosong tetap ikut terhitung dalam laporan setelah `$unwind: "$kupon"`?</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Selalu saring dokumen induk dengan `$match` sebelum `$unwind` agar tidak menggandakan dokumen yang sebenarnya tidak relevan.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

  <details>
  <summary><h3>E. Pengurutan, pembatasan, dan efisiensi memori $sort + $limit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggabungkan `$sort` dan `$limit` agar MongoDB memakai algoritma top-k tanpa menyortir seluruh aliran di memori.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Optimasi coalescing `$sort` + `$limit` menjadi top-$k$ heap</li>
    <li>Kompleksitas memori $O(k)$ vs $O(N)$ saat disortir penuh</li>
    <li>Posisi `$skip` di antara `$sort` dan `$limit` (`$sort` -> `$skip` -> `$limit`)</li>
    <li>Stabilitas pengurutan dan keharusan menyertakan field unik `_id` sebagai tie-breaker</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika `$sort` diikuti langsung oleh `$limit: k` (atau `$sort` -> `$skip: s` -> `$limit: k`), MongoDB menggabungkan keduanya menjadi satu operasi top-$k$ yang hanya menahan maksimal $k$ (atau $s + k$) dokumen di memori.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kebutuhan memori pengurutan top-$k$ turun dari $O(N)$ menjadi $O(s + k)$ dengan waktu $O(N \log(s + k))$; jika $k = 10$ dari $N = 1.000.000$, memori yang ditahan hanya 10 dokumen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menampilkan 10 produk terlaris dari 500.000 SKU: `{ $sort: { terjual: -1, _id: 1 } }, { $limit: 10 }`. Penyertaan `_id: 1` menjamin urutan tetap deterministik saat dua produk memiliki angka `terjual` yang sama persis.</p>
  <p>Latihan: Jelaskan perbedaan konsumsi memori antara `{ $sort: { skor: -1 } }, { $project: ... }, { $limit: 20 }` dengan meletakkan `{ $limit: 20 }` tepat setelah `$sort`.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan `$sort` dan `$limit` serta menyertakan tie-breaker unik menjaga konsistensi halaman dan efisiensi RAM.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

  <details>
  <summary><h3>F. Batas memori 100 MB per tahap dan penggunaan allowDiskUse</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendiagnosis error batas memori 100 MB pada stage pemblokir dan mengatasinya lewat optimasi atau `allowDiskUse: true`.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Stage pemblokir (blocking stages): `$group`, `$sort` tanpa indeks, `$setWindowFields`</li>
    <li>Batas 100 MB RAM per stage di MongoDB dan perilaku spill-to-disk</li>
    <li>Dampak I/O disk sementara ketika `allowDiskUse: true` aktif</li>
    <li>Strategi mengurangi ukuran dokumen sebelum stage pemblokir</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Stage pemblokir harus mengumpulkan seluruh atau sebagian besar aliran dokumen sebelum dapat mengeluarkan hasil pertama. MongoDB membatasi pemakaian RAM per stage sebesar 100 MiB untuk mencegah satu kueri menghabiskan RAM seluruh server.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika ukuran rata-rata dokumen yang masuk ke `$sort` tanpa indeks adalah $S_{doc}$ byte, jumlah dokumen maksimal sebelum menyentuh 100 MiB adalah $N_{max} = \lfloor 104.857.600 / S_{doc} \rfloor$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dokumen berpayload penuh berukuran 4 KB hanya muat $\lfloor 104.857.600 / 4.096 \rfloor = 25.600$ dokumen sebelum melampaui 100 MiB. Dengan menyisipkan `$project` untuk menyisakan hanya 3 field (128 byte) sebelum `$sort`/`$group`, kapasitas naik 32 kali lipat menjadi 819.200 dokumen di RAM.</p>
  <p>Latihan: Sebuah pipeline mengurutkan 120.000 dokumen berukuran 2 KB tanpa indeks pendukung. Hitung total memorinya dan jelaskan dua cara menghindari error 100 MB.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>`allowDiskUse: true` menyelamatkan kueri analitik berat dari kegagalan, namun membuang field tak perlu sebelum stage pemblokir jauh lebih cepat daripada menulis ke disk sementara.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Aggregation Lanjutan: Join, Facet, dan Window Functions</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas penggabungan koleksi (`$lookup`, `$graphLookup`), analitik multi-dimensi (`$facet`, `$bucket`), fungsi jendela (`$setWindowFields`), dan materialisasi hasil.</p>

  <details>
  <summary><h3>A. Penggabungan koleksi dengan $lookup dan sub-pipeline</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggabungkan data antar-koleksi menggunakan `$lookup` bentuk sederhana dan bentuk `pipeline` disertai indeks yang tepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sintaks dasar `$lookup` (`from`, `localField`, `foreignField`, `as`)</li>
    <li>Bentuk lanjutan `$lookup` dengan `let` dan `pipeline` untuk filter & proyeksi</li>
    <li>Keharusan adanya indeks pada `foreignField` di koleksi tujuan</li>
    <li>Dampak ukuran dokumen hasil penggabungan terhadap batas 16 MB</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>`$lookup` melakukan operasi left outer join dari koleksi utama ke koleksi lain di basis data yang sama, menyematkan dokumen yang cocok ke dalam sebuah field larik baru (Bradshaw, Brazil, & Chodorow, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tanpa indeks pada `foreignField` di koleksi `from` berukuran $M$, memproses $N$ dokumen asal memakan $O(N \cdot M)$ perbandingan; dengan indeks B-tree di `foreignField`, biayanya turun menjadi $O(N \log M)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menggabungkan 500 dokumen `pesanan` dengan koleksi `pelanggan` (2 juta dokumen). Dengan indeks `{ _id: 1 }` atau `{ kode_pelanggan: 1 }` pada `pelanggan`, `$lookup` menyelesaikan 500 pencarian dalam hitungan milidetik; memakai sub-pipeline dengan `$project` mencegah field sensitif ikut tertarik.</p>
  <p>Latihan: Tuliskan tahap `$lookup` menggunakan `let` dan `pipeline` untuk mengambil maksimal 3 ulasan terbaru (hanya field `rating` dan `komentar`) untuk setiap produk.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>`$lookup` sangat berguna untuk penggabungan analitik atau pelaporan yang jarang, namun tetap membutuhkan indeks pada koleksi tujuan.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

  <details>
  <summary><h3>B. Pencarian berjenjang dengan $graphLookup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan penelusuran struktur hierarki atau graf terbatas (seperti bagan organisasi atau kategori bertingkat) dengan `$graphLookup`.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameter `from`, `startWith`, `connectFromField`, `connectToField`, `as`</li>
    <li>Pembatasan kedalaman dengan `maxDepth` dan pencatatan level lewat `depthField`</li>
    <li>Penyaringan selama penelusuran menggunakan `restrictSearchWithMatch`</li>
    <li>Batas kapasitas graf MongoDB vs Neo4j (Buku 10)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>`$graphLookup` melakukan pencarian rekursif di dalam satu koleksi (atau ke koleksi lain) untuk menemukan seluruh node yang terhubung dalam rentang kedalaman tertentu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Penelusuran dibatasi oleh `maxDepth: d` (kedalaman 0 berarti satu lompatan langsung) serta batas memori 100 MB; jika setiap node rata-rata bercabang $b$, jumlah kandidat pada kedalaman $d$ dapat tumbuh hingga $O(b^{d+1})$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sistem multi-level kategori e-commerce sedalam 4 tingkat, `$graphLookup` dengan `maxDepth: 3` dan `depthField: "tingkat"` mengumpulkan seluruh subkategori dari kategori induk `Elektronik` dalam satu panggilan agregasi.</p>
  <p>Latihan: Tuliskan tahap `$graphLookup` untuk menelusuri rantai atasan-bawahan pada koleksi `karyawan` (`_id` dan `atasan_id`) maksimal 3 tingkat ke bawah.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>`$graphLookup` memadai untuk hierarki pohon atau graf dangkal, sementara penelusuran graf kompleks lintas jutaan relasi tetap menjadi ranah Neo4j (Buku 10).</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

  <details>
  <summary><h3>C. Analisis multi-dimensi dalam satu lintasan lewat $facet dan $bucket</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun halaman pencarian ber-filter (faceted search) dan histogram distribusi menggunakan `$facet`, `$bucket`, dan `$bucketAuto`.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Eksekusi beberapa sub-pipeline paralel pada dokumen masukan yang sama via `$facet`</li>
    <li>Pengelompokan rentang eksplisit (`boundaries`) dengan `$bucket`</li>
    <li>Pengelompokan kuantil otomatis dengan `$bucketAuto`</li>
    <li>Pencegahan batas 16 MB pada dokumen keluaran `$facet`</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>`$facet` menjalankan beberapa sub-pipeline independen terhadap kumpulan dokumen masukan yang sama dalam satu lintasan, mengembalikan satu dokumen tunggal yang tiap field-nya berisi larik hasil masing-masing sub-pipeline.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Karena hasil seluruh sub-pipeline `$facet` dikemas ke dalam satu dokumen BSON tunggal, total ukuran keluaran semua faset wajib di bawah $16$ MiB.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada halaman hasil pencarian produk yang sudah disaring (`$match`), `$facet` menghasilkan sekaligus: (1) `data`: 20 produk halaman aktif (`$skip` + `$limit`), (2) `rentang_harga`: histogram 4 kategori harga (`$bucket`), dan (3) `merek`: jumlah produk per merek (`$sortByCount`).</p>
  <p>Latihan: Rancang tahap `$facet` untuk dasbor transaksi yang sekaligus mengembalikan 10 transaksi terbesar dan distribusi nominal menggunakan `$bucket` dengan batas `[0, 100000, 500000, 1000000]`.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>`$facet` menghilangkan kebutuhan mengirim 3–4 kueri terpisah ke basis data untuk merender daftar produk beserta panel filter samping.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

  <details>
  <summary><h3>D. Komputasi deret waktu dan peringkat via $setWindowFields</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung moving average, total kumulatif, dan peringkat per partisi langsung di MongoDB menggunakan `$setWindowFields`.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep `partitionBy`, `sortBy`, dan definisi jendela (`documents` vs `range`)</li>
    <li>Perhitungan moving average (rata-rata bergerak) 7 hari</li>
    <li>Fungsi peringkat `$rank`, `$denseRank`, dan `$documentNumber`</li>
    <li>Perbandingan efisiensi vs penarikan data ke Python/Pandas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diperkenalkan pada MongoDB 5.0, `$setWindowFields` melakukan perhitungan di atas sekumpulan dokumen berdekatan (sliding window) relatif terhadap dokumen saat ini, tanpa menggabungkan dokumen seperti `$group`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk jendela bergerak berbasis $k$ dokumen sebelumnya hingga saat ini, definisi `window: { documents: [-(k-1), 0] }` membutuhkan $O(N)$ lintasan terurut per partisi dengan memori sebanding dengan ukuran jendela $k$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada data penjualan harian per cabang (`partitionBy: "$cabang_id"`, `sortBy: { tanggal: 1 }`), `$setWindowFields` menghitung `omzet_kumulatif` memakai `documents: ["unbounded", "current"]` dan `rata_7_hari` memakai `documents: [-6, 0]` dalam satu kueri.</p>
  <p>Latihan: Tuliskan tahap `$setWindowFields` untuk memberi peringkat (`$denseRank`) produk berdasarkan `pendapatan` tertinggi di dalam setiap `kategori`.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>`$setWindowFields` membawa kapabilitas analitik deret waktu dan pemeringkatan langsung ke dekat data di server.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

  <details>
  <summary><h3>E. Materialisasi hasil dengan $merge dan $out</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyimpan hasil agregasi ke koleksi baru atau memperbarui tabel ringkasan secara inkremental memakai `$out` dan `$merge`.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan `$out` (menimpa total koleksi secara atomik) vs `$merge` (upsert inkremental)</li>
    <li>Mode `whenMatched` (`merge`, `replace`, `keepExisting`, `fail`) dan `whenNotMatched` pada `$merge`</li>
    <li>Penggunaan `$merge` untuk membuat materialized view terjadwal</li>
    <li>Larangan pemakaian `$out`/`$merge` di dalam transaksi multi-dokumen</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>`$out` menulis ulang seluruh hasil pipeline ke koleksi target dengan mengganti koleksi lama secara atomik saat selesai. `$merge` (MongoDB 4.2+) memperbarui koleksi target secara inkremental berdasarkan kunci pencocokan `on` (MongoDB Database Manual).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menjaga materialized view tetap mutakhir dari $N_{new}$ transaksi baru saja, `$merge` hanya memproses $N_{new}$ dokumen dengan kompleksitas penulisan $O(N_{new} \log M)$, jauh lebih hemat dibanding `$out` yang menulis ulang seluruh $M$ dokumen ringkasan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Setiap tengah malam, job agregasi mengambil transaksi hari kemarin (`$match`), meringkas per merchant (`$group`), lalu menjalankan `{ $merge: { into: "ringkasan_harian_merchant", on: ["merchant_id", "tanggal"], whenMatched: "replace", whenNotMatched: "insert" } }`.</p>
  <p>Latihan: Jelaskan mengapa `$merge` membutuhkan unique index pada field kunci `on` di koleksi tujuan jika kunci tersebut bukan `_id`.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>`$merge` adalah mekanisme inti untuk membangun on-demand materialized views tanpa menghentikan pembacaan aplikasi pada koleksi laporan.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Optimasi Kinerja Aggregation Pipeline</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas cara kerja optimizer pipeline internal MongoDB, teknik penyusunan tahap agar memakai indeks, serta pola pra-agregasi real-time.</p>

  <details>
  <summary><h3>A. Mekanisme optimizer pipeline: stage coalescing dan predicate pushdown</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami transformasi otomatis yang dilakukan query optimizer MongoDB sebelum pipeline dieksekusi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan ulang otomatis (predicate pushdown) `$match` melewati `$project`/`$addFields`</li>
    <li>Penggabungan `$sort` + `$limit` dan dua `$match` berurutan</li>
    <li>Penggabungan `$lookup` + `$unwind` pada kasus tertentu</li>
    <li>Kondisi yang menghambat predicate pushdown (misal setelah `$group` atau `$unwind` dengan nama baru)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebelum mengeksekusi pipeline, optimizer MongoDB menganalisis ketergantungan field antar-tahap untuk menggeser `$match` sedini mungkin ke awal pipeline dan menggabungkan tahap yang berdekatan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika `$match` hanya bergantung pada field yang tidak dimodifikasi oleh `$addFields` atau `$project` di depannya, optimizer dapat memindahkan `$match` ke posisi 0 agar dapat memicu `IXSCAN`.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pipeline `{ $set: { total_idr: { $multiply: ["$qty", "$harga"] } } }, { $match: { status: "sukses" } }` otomatis dioptimalkan oleh MongoDB dengan menggeser `{ $match: { status: "sukses" } }` ke depan sebelum `$set` dijalankan.</p>
  <p>Latihan: Periksa keluaran konseptual dua pipeline: (1) `$group` lalu `$match` pada kunci `_id` kelompok, vs (2) `$match` awal sebelum `$group`. Mana yang bisa memakai indeks B-tree?</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Meskipun optimizer cerdas, menuliskan `$match` dan `$sort` secara eksplisit di awal pipeline tetap merupakan praktik terbaik yang menjamin keterbacaan dan penggunaan indeks.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

  <details>
  <summary><h3>B. Pemanfaatan indeks di awal pipeline ($match dan $sort)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tahap awal pipeline agar bekerja sepenuhnya di atas indeks B-tree dan mendukung eksekusi streaming.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat indeks dipakai pipeline: hanya di tahap paling awal (`$match`, `$sort`, `$geoNear`)</li>
    <li>Penerapan aturan ESR pada kombinasi `$match` dan `$sort` di awal pipeline</li>
    <li>Penghentian kerja indeks begitu dokumen melewati stage transformasi seperti `$group`</li>
    <li>Covered pipeline ketika semua field ada di indeks</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aggregation pipeline hanya dapat memanfaatkan indeks koleksi pada tahap-tahap awal sebelum struktur dokumen diubah oleh tahap pengelompokan, pemecahan larik, atau komputasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kombinasi `{ $match: { tenant_id: T } }, { $sort: { created_at: -1 } }, { $limit: 50 }` dengan indeks `{ tenant_id: 1, created_at: -1 }` menyelesaikan tahap awal dalam waktu $O(\log N + 50)$ tanpa membaca seluruh dokumen tenant.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada dasbor log aktivitas yang memiliki 20 juta baris, memindahkan `$sort: { waktu: -1 }` ke posisi tepat setelah `$match: { user_id: U }` dengan indeks `{ user_id: 1, waktu: -1 }` menurunkan waktu respons dari 2.100 ms menjadi 4 ms.</p>
  <p>Latihan: Rancang indeks dan urutan 3 tahap awal pipeline untuk mengambil 25 pesanan terbaru milik `toko_id: 88` dengan `status: "dikirim"`.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Menempatkan `$match` dan `$sort` yang selaras indeks di awal pipeline adalah pengungkit performa terbesar dalam agregasi.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

  <details>
  <summary><h3>C. Reduksi dokumen lebih dini dengan $project dan $limit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memangkas ukuran dokumen dan jumlah kandidat sedini mungkin untuk menghemat RAM dan CPU di tahap berikutnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membuang field teks panjang atau larik besar sebelum `$group` atau `$sort`</li>
    <li>Menerapkan `$limit` lebih awal sebelum `$lookup` pada daftar halaman</li>
    <li>Menghindari penyalinan seluruh dokumen dengan `$$ROOT` jika tidak diperlukan</li>
    <li>Mengukur pengurangan jejak memori per dokumen</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap dokumen yang mengalir melewati tahap pipeline menyita memori heap dan biaya penyalinan BSON. Membuang field yang tidak dipakai melalui `$project` atau `$unset` tepat setelah `$match` awal mempercepat tahap hilir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika ukuran awal dokumen adalah $S_0 = 8$ KB dan setelah proyeksi menjadi $S_1 = 200$ byte, kapasitas dokumen di buffer RAM meningkat $S_0 / S_1 = 40$ kali lipat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam pipeline laporan penjualan yang hanya butuh `kategori` dan `total`, menambahkan `{ $project: { kategori: 1, total: 1 } }` sebelum `$group` memangkas konsumsi memori eksekusi dari 95 MB menjadi 3 MB dan mempercepat eksekusi 3,5 kali lipat.</p>
  <p>Latihan: Urutkan tahap berikut untuk efisiensi optimal pada halaman 1 daftar 20 produk beserta ulasan: `$match`, `$lookup` (ulasan), `$sort`, `$limit: 20`, `$project`.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Proyeksi dini dan `$limit` sebelum `$lookup` menjaga pipeline tetap ringan meski ukuran dokumen mentah di koleksi besar.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

  <details>
  <summary><h3>D. Diagnosis bottleneck menggunakan explain pada agregasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan `explain("executionStats")` pada pipeline agregasi dan mengidentifikasi tahap yang memicu `COLLSCAN` atau spill-to-disk.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cara membaca struktur `stages` pada `collection.explain("executionStats").aggregate(...)`</li>
    <li>Memeriksa `totalDocsExamined` di stage `$cursor`</li>
    <li>Mendeteksi waktu eksekusi per stage (`executionTimeMillisEstimate`)</li>
    <li>Memeriksa penggunaan disk sementara (`usedDisk: true`)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Berbeda dengan `find()`, hasil `explain` pada `aggregate()` menampilkan array `stages`, di mana tahap pertama `$cursor` merepresentasikan rencana akses koleksi/indeks awal, diikuti metrik waktu dan dokumen per tahap.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap bottleneck ditandai oleh selisih `executionTimeMillisEstimate` yang melonjak tajam antara tahap $i-1$ dan tahap $i$, atau munculnya `COLLSCAN` di dalam `$cursor`.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat mengaudit pipeline analitik lambat (4.800 ms), `explain("executionStats")` menunjukkan `$cursor` memakan 20 ms (`IXSCAN`), namun tahap `$lookup` memakan 4.750 ms karena `foreignField` belum diindeks. Penambahan 1 indeks langsung memangkas total waktu menjadi 35 ms.</p>
  <p>Latihan: Pada keluaran `explain` agregasi, Anda melihat `nReturned: 500` di `$cursor` lalu `executionTimeMillisEstimate` melonjak 3 detik pada tahap `$unwind` dan `$group`. Jelaskan apa yang menyebabkan lonjakan tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Membaca `executionTimeMillisEstimate` per stage mengarahkan upaya optimasi tepat pada tahap yang paling lambat.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

  <details>
  <summary><h3>E. Pola pra-agregasi inkremental untuk dasbor real-time</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggabungkan pembaruan inkremental (`$inc`) dan `$merge` terjadwal untuk menyajikan dasbor analitik real-time berlatensi rendah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keterbatasan menjalankan agregasi penuh jutaan baris di setiap muat halaman dasbor</li>
    <li>Pola Computed / Counter real-time dengan `$inc` pada dokumen ringkasan per jam/hari</li>
    <li>Rekonsiliasi periodik memakai `$merge` untuk menjamin akurasi</li>
    <li>Pemilihan interval agregasi (menit, jam, harian)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pra-agregasi inkremental menghitung metrik ringkasan saat peristiwa terjadi (atau dalam jendela waktu pendek) dan menyimpannya di koleksi ringkasan khusus sehingga dasbor cukup melakukan kueri `find()` sederhana.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika dasbor dibaca $R = 1.000$ kali/menit sementara transaksi masuk $W = 100$ kali/menit, menghitung agregat 1 juta baris saat baca memakan biaya $1.000 \times C_{agg}$, sedangkan membaca koleksi ringkasan hasil `$inc` / `$merge` memakan biaya $O(1)$ per muat halaman.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah aplikasi kasir UMKM menampilkan total omzet hari ini secara real-time kepada 50.000 pemilik toko. Alih-alih mengagregasi koleksi `struk` setiap buka aplikasi, setiap pembayaran sukses meng-`$inc` dokumen `ringkasan_harian` kunci `{ toko_id, tanggal }`, menjaga latensi baca dasbor di bawah 5 ms.</p>
  <p>Latihan: Rancang struktur dokumen `ringkasan_jam_produk` dan jelaskan bagaimana pembaruan `$inc` saat checkout dikombinasikan dengan rekonsiliasi `$merge` setiap malam.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Memisahkan jalur baca dasbor dari koleksi transaksi mentah lewat pra-agregasi inkremental menjamin skalabilitas dasbor analitik.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Mesin Penyimpanan WiredTiger dan Manajemen Memori</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah cara kerja mesin penyimpanan WiredTiger, mekanisme MVCC, pengelolaan cache RAM, jurnal WAL, dan estimasi kapasitas memori produksi.</p>

  <details>
  <summary><h3>A. Arsitektur WiredTiger: B-tree, halaman memori, dan kompresi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan cara WiredTiger mengelola halaman memori B-tree dan menerapkan kompresi blok pada disk.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Organisasi halaman (page): internal page, leaf page, dan overflow page</li>
    <li>Perbedaan format halaman di RAM (siap akses) vs di disk (terkompresi)</li>
    <li>Pilihan algoritma kompresi: Snappy (default), Zstd (rasio tinggi), dan none</li>
    <li>Kompresi prefix pada indeks B-tree (`prefixCompression`)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>WiredTiger adalah mesin penyimpanan default MongoDB (sejak versi 3.2) yang menyimpan data dalam struktur B-tree berbasis halaman berukuran tetap (umumnya 4 KB–32 KB) dan mengompresi blok sebelum ditulis ke disk (Bradshaw, Brazil, & Chodorow, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dengan kompresi prefix pada indeks, kunci indeks yang berbagi awalan sama hanya menyimpan awalan tersebut sekali per halaman, menghemat rata-rata $30\%$–$60\%$ ukuran indeks di RAM dan disk.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk koleksi log telemetri berukuran mentah 200 GB, pemakaian kompresi `snappy` menghasilkan berkas disk ~75 GB dengan beban CPU rendah, sedangkan `zstd` menyusutkannya ke ~42 GB dengan tambahan konsumsi CPU sekitar 10%–15% saat tulis.</p>
  <p>Latihan: Kapan sebuah tim sebaiknya mengganti kompresi blok koleksi dari default `snappy` menjadi `zstd` pada cluster arsip data?</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>WiredTiger menyeimbangkan kecepatan akses halaman di memori dengan efisiensi ruang penyimpanan terkompresi di disk.</p>
  <p>Sumber: Bradshaw et al. (2019); MongoDB Docs.</p>
  </details>

  <details>
  <summary><h3>B. Kontrol konkurensi MVCC tingkat dokumen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan cara Multi-Version Concurrency Control (MVCC) pada WiredTiger memungkinkan baca dan tulis berjalan serentak tanpa saling blokir.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip MVCC dan snapshot titik waktu (point-in-time snapshot)</li>
    <li>Konkurensi tingkat dokumen (document-level locking) menggantikan kunci tingkat koleksi lama</li>
    <li>Penanganan konflik tulis (WriteConflictException) dan mekanisme retry internal</li>
    <li>Dampak transaksi berdurasi panjang terhadap penumpukan versi di cache</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>WiredTiger memakai MVCC sehingga pembaca membaca snapshot konsisten dari halaman pada titik waktu tertentu tanpa diblokir oleh penulis, sementara penulis hanya mengunci secara logis pada tingkat dokumen tunggal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika dua operasi mencoba memodifikasi dokumen yang sama secara bersamaan, satu operasi menang dan yang lain menerima `WriteConflict` yang otomatis diulang (retry) secara internal oleh driver/server hingga berhasil atau melewati batas waktu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ketika 500 pengguna secara bersamaan memperbarui profil masing-masing, tidak ada antrean penguncian koleksi. Namun, jika 500 request bersamaan mengubah dokumen penghitung stok tunggal (`_id: "flash_sale_1"`), terjadi konflik tulis tinggi yang memicu antrean retry pada dokumen panas tersebut.</p>
  <p>Latihan: Jelaskan bagaimana cara mengatasi bottleneck `WriteConflict` jika 1.000 request per detik meng-`$inc` satu dokumen penghitung kunjungan tunggal.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>MVCC tingkat dokumen memberi throughput paralel sangat tinggi selama beban tulis tidak terkonsentrasi pada satu dokumen panas (hot document).</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

  <details>
  <summary><h3>C. Peran cache WiredTiger dan working set dalam RAM</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung ukuran default cache WiredTiger dan membandingkannya dengan working set aplikasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus alokasi default cache WiredTiger pada MongoDB</li>
    <li>Definisi working set: data aktif + indeks aktif yang sering diakses</li>
    <li>Sisa RAM untuk OS filesystem cache, koneksi, dan buffer agregasi</li>
    <li>Gejala cache pressure dan thrashing saat working set melampaui RAM</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cache WiredTiger menyimpan halaman data dan indeks yang sedang aktif tidak terkompresi di RAM. Secara default, MongoDB mengalokasikan sekitar 50% dari `(RAM_total - 1 GB)` atau minimal 256 MB untuk cache WiredTiger, menyisakan separuh RAM bagi OS filesystem cache dan proses lain.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ukuran cache default adalah $C_{WT} = \max(256\text{ MB},\; 0{,}5 \times (R_{total} - 1\text{ GB}))$. Untuk performa optimal, seluruh working set aktif harus memenuhi $W_{data} + W_{idx} \le 0{,}8 \cdot C_{WT}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada server ber-RAM 32 GB, $C_{WT} = 0{,}5 \times (32 - 1) = 15{,}5\text{ GB}$. Jika total indeks aktif berukuran 10 GB dan dokumen panas 8 GB ($W = 18$ GB), cache akan penuh terus-menerus dan memaksa baca disk acak.</p>
  <p>Latihan: Hitung ukuran cache default WiredTiger pada server dengan RAM 64 GB, lalu tentukan batas aman working set maksimalnya.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga working set indeks dan dokumen aktif muat di dalam 80% cache WiredTiger adalah syarat utama latensi konsisten di bawah 10 ms.</p>
  <p>Sumber: Bradshaw et al. (2019); MongoDB Docs.</p>
  </details>

  <details>
  <summary><h3>D. Journal write-ahead log (WAL) dan checkpoint 60 detik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan hubungan antara cache RAM, journal (WAL), dan proses checkpoint berkala dalam menjamin durabilitas data.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi WiredTiger journal sebagai Write-Ahead Log (WAL)</li>
    <li>Siklus sync journal (default tiap 100 ms atau segera saat `j:true`)</li>
    <li>Checkpoint berkala setiap 60 detik ke berkas data utama</li>
    <li>Proses pemulihan cepat pasca-crash dengan memutar ulang journal sejak checkpoint terakhir</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat penulisan terjadi, WiredTiger memperbarui halaman di cache RAM (menandai dirty) dan mencatat perubahan ke berkas journal (WAL) secara berurutan. Setiap 60 detik, checkpoint menyinkronkan seluruh halaman dirty dari cache ke berkas `.wt` di disk.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dalam skenario crash mendadak tanpa korupsi disk, data maksimal yang hilang bila menulis tanpa `j: true` hanya berasal dari jendela buffer journal ($\le 100$ ms) atau nol jika menulis dengan `writeConcern: { w: "majority", j: true }`.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika server padam pada detik ke-45 setelah checkpoint terakhir, saat `mongod` menyala kembali ia memuat snapshot checkpoint yang konsisten lalu memutar ulang entri journal selama 45 detik terakhir hingga keadaan data pulih utuh.</p>
  <p>Latihan: Jelaskan apa yang terjadi pada durasi pemulihan saat restart jika journal sengaja dimatikan dan server mati mendadak di tengah penulisan berat.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Kombinasi checkpoint 60 detik dan journal WAL memadukan kecepatan tulis sekuensial di memori dengan pemulihan crash yang cepat dan aman.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

  <details>
  <summary><h3>E. Pemantauan metrik cache hit ratio, dirty bytes, dan eviction</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca metrik WiredTiger dari `db.serverStatus().wiredTiger.cache` untuk mendeteksi tekanan memori sebelum aplikasi melambat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ambang batas persentase cache kotor (`dirty_fill_ratio` 5% dan 20%)</li>
    <li>Perbedaan background eviction vs aplikasi terjebak melakukan eviction sendiri</li>
    <li>Menghitung cache hit ratio dari `pages read into cache` vs `pages requested`</li>
    <li>Tindakan mitigasi ketika eviction queue menumpuk</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>WiredTiger mempekerjakan thread latar belakang untuk membersihkan halaman dirty agar pemakaian cache tetap di bawah 80% dan halaman kotor di bawah 5%. Jika halaman kotor menyentuh 20% atau cache menyentuh 95%, thread aplikasi klien dipaksa ikut melakukan eviction sehingga latensi melonjak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cache hit ratio dihitung sebagai $H = 1 - (P_{read\_from\_disk} / P_{requested})$; pada beban OLTP sehat, nilai $H$ idealnya berada di atas $98\%$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada `serverStatus`, terlihat `bytes dirty in the cache` mencapai 19% dari `maximum bytes configured` dan `pages evicted by application threads` naik tajam. Ini menandakan IOPS disk terlalu lambat menampung laju checkpoint/eviction, atau RAM kurang.</p>
  <p>Latihan: Hitung cache hit ratio jika dalam 1 menit tercatat $2{.}500{.}000$ `pages requested from the cache` dan $125{.}000$ `pages read into cache`. Apakah ini sehat untuk beban OLTP?</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Memantau `dirty_fill_ratio` dan eviction oleh thread aplikasi memberikan peringatan dini jauh sebelum terjadi timeout kueri.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

  <details>
  <summary><h3>F. Estimasi kebutuhan RAM produksi berbasis ukuran working set</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun perhitungan kapasitas RAM server MongoDB berdasarkan ukuran indeks, data aktif, dan overhead operasional.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung ukuran total indeks melalui `db.collection.stats().totalIndexSize`</li>
    <li>Menaksir porsi dokumen aktif harian/mingguan (working set data)</li>
    <li>Menghitung RAM total yang dibutuhkan: $R_{req} \approx 2 \times (W_{idx} + W_{data}) / 0{,}8 + 1\text{ GB}$</li>
    <li>Perbandingan biaya upgrade RAM vs pemangkasan indeks dan arsip data</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitas RAM produksi ditentukan oleh ukuran seluruh indeks yang sering diakses ditambah porsi dokumen panas (working set), dibagi faktor 0,5 agar sesuai dengan alokasi default cache WiredTiger.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika ukuran indeks aktif $W_{idx}$ dan dokumen aktif $W_{data}$ harus masuk ke 80% dari $C_{WT} = 0{,}5(R_{total} - 1)$, maka kebutuhan RAM minimum adalah $R_{total} \ge 2{,}5 (W_{idx} + W_{data}) + 1\text{ GB}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah layanan fintech memiliki total indeks aktif 6 GB dan working set dokumen transaksi 30 hari terakhir sebesar 4 GB ($W = 10$ GB). Maka $R_{total} \ge 2{,}5(10) + 1 = 26$ GB, sehingga pilihan instance server yang aman adalah RAM 32 GB.</p>
  <p>Latihan: Hitung kebutuhan RAM server minimum jika koleksi memiliki indeks aktif 12 GB dan working set dokumen aktif 8 GB.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Perhitungan RAM berbasis working set menghindari pemborosan biaya cloud sekaligus mencegah degradasi performa akibat disk thrashing.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Transaksi Multi-Dokumen dan Jaminan ACID</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas kapan transaksi multi-dokumen diperlukan, siklus hidup dan jaminan isolasinya, batas operasional, serta alternatif desain skema.</p>

  <details>
  <summary><h3>A. Atomisitas dokumen tunggal vs kebutuhan transaksi lintas dokumen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan kasus yang cukup diselesaikan dengan atomisitas dokumen tunggal dengan kasus yang mutlak membutuhkan transaksi multi-dokumen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kekuatan atomisitas dokumen tunggal untuk >80% beban kerja OLTP</li>
    <li>Kasus wajib transaksi ACID lintas dokumen: transfer saldo antar-akun, pemotongan kuota lintas koleksi</li>
    <li>Dukungan transaksi multi-dokumen sejak MongoDB 4.0 (replica set) dan 4.2 (sharded cluster)</li>
    <li>Prinsip: rancang skema dulu untuk atomisitas tunggal, baru pakai transaksi bila perlu</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sejak MongoDB 4.0, MongoDB mendukung transaksi ACID multi-dokumen lintas koleksi pada replica set, dan sejak 4.2 pada sharded cluster. Meski demikian, transaksi membawa overhead koordinasi sehingga hanya dipakai saat mutasi harus atomik di banyak dokumen berbeda (Bradshaw, Brazil, & Chodorow, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Overhead latensi transaksi multi-dokumen meliputi 1 kali penulisan entri `startTransaction` + operasi mutasi + `commitTransaction`, dengan batas durasi transaksi default `transactionLifetimeLimitSeconds = 60` detik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada transfer saldo dompet digital dari Akun A ke Akun B (dua dokumen terpisah), pengurangan saldo A dan penambahan saldo B wajib dibungkus dalam satu transaksi ACID agar tidak mungkin salah satu berhasil sementara yang lain gagal.</p>
  <p>Latihan: Evaluasi 2 kasus berikut mana yang butuh transaksi multi-dokumen dan mana yang cukup atomisitas tunggal: (1) menambah item ke keranjang belanja pengguna, (2) memindahkan stok antar 2 gudang berbeda.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Transaksi multi-dokumen melengkapi jaminan ACID MongoDB untuk kasus finansial dan inventori lintas entitas tanpa menggantikan peran pemodelan agregat.</p>
  <p>Sumber: Bradshaw et al. (2019); MongoDB Docs.</p>
  </details>

  <details>
  <summary><h3>B. Siklus hidup transaksi pada replica set dan sharded cluster</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengimplementasikan alur `startSession()`, `withTransaction()`, dan mekanisme retry otomatis untuk error sementara.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Alur: `session = client.startSession()` -> `session.withTransaction(...)` -> `endSession()`</li>
    <li>Perbedaan API inti (`startTransaction`/`commitTransaction`) vs callback `withTransaction`</li>
    <li>Penanganan `TransientTransactionError` dan `UnknownTransactionCommitResult`</li>
    <li>Koordinasi Two-Phase Commit (2PC) internal pada sharded cluster</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Callback API `withTransaction()` pada driver resmi MongoDB otomatis menjalankan logika retry ketika terjadi `TransientTransactionError` (misalnya konflik tulis atau pergantian Primary) maupun `UnknownTransactionCommitResult`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada sharded cluster yang melibatkan $S \ge 2$ shard, `mongos` bertindak sebagai koordinator Two-Phase Commit (2PC), menambah komunikasi jaringan antar-shard proporsional terhadap $S$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam implementasi Node.js atau Python, membungkus transfer saldo di dalam `session.withTransaction(async () => { ... })` memastikan bahwa jika terjadi konflik tulis sesaat atau failover Primary selama 2 detik, transaksi diulang dengan aman hingga komit.</p>
  <p>Latihan: Jelaskan perbedaan makna `TransientTransactionError` dan `UnknownTransactionCommitResult` serta bagaimana aplikasi harus menanggapinya.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Selalu gunakan API `withTransaction` agar retry error sementara terkelola sesuai spesifikasi driver MongoDB.</p>
  <p>Sumber: Bradshaw et al. (2019); MongoDB Docs.</p>
  </details>

  <details>
  <summary><h3>C. Isolasi snapshot, read concern, dan write concern dalam transaksi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonfigurasi tingkat `readConcern` dan `writeConcern` yang tepat untuk transaksi multi-dokumen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jaminan `snapshot` isolation: membaca kondisi data konsisten saat transaksi dimulai</li>
    <li>Kombinasi wajib `readConcern: "snapshot"` dengan `writeConcern: "majority"`</li>
    <li>Mengapa pembacaan luar tetap memakai `readConcern` masing-masing (tidak dirty read)</li>
    <li>Larangan mengubah `writeConcern` menjadi `w:0` di dalam transaksi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Transaksi multi-dokumen di MongoDB menggunakan isolasi `snapshot` (berbasis MVCC WiredTiger): seluruh operasi baca di dalam transaksi melihat keadaan konsisten yang sama dan tidak melihat perubahan transaksi lain yang belum komit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menjamin hasil transaksi bertahan dari failover, kombinasi yang disyaratkan adalah `readConcern: "snapshot"` (atau `"majority"`) dan `writeConcern: { w: "majority" }`.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika transaksi membaca saldo akun A (`Rp500.000`) dan akun B (`Rp100.000`), lalu di tengah transaksi ada proses luar yang mengubah saldo B menjadi `Rp200.000` dan komit, transaksi tersebut tetap melihat saldo B `Rp100.000` atau langsung membatalkan diri (`WriteConflict`) jika mencoba menulis ke B.</p>
  <p>Latihan: Apa risiko jika sebuah transaksi multi-dokumen dijalankan dengan `writeConcern: { w: 1 }` lalu Primary mendadak mati sebelum Secondary menyalin komitnya?</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Isolasi snapshot mencegah anomali dirty read, non-repeatable read, dan write skew pada dokumen yang dimodifikasi bersama.</p>
  <p>Sumber: Bradshaw et al. (2019); MongoDB Docs.</p>
  </details>

  <details>
  <summary><h3>D. Batas waktu eksekusi, ukuran oplog, dan konflik tulis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghindari kegagalan transaksi akibat timeout 60 detik, pembengkakan cache MVCC, dan ukuran entri oplog.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas waktu hidup transaksi `transactionLifetimeLimitSeconds` (default 60 detik)</li>
    <li>Pencegahan transaksi menggantung akibat jaringan atau panggilan API eksternal di dalam blok transaksi</li>
    <li>Batas ukuran entri oplog 16 MB untuk komit transaksi (MongoDB 4.2+ memecah ke beberapa entri `applyOps`)</li>
    <li>Penumpukan history store WiredTiger bila transaksi terbuka lama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Transaksi yang berjalan terlalu lama menahan snapshot MVCC di WiredTiger sehingga mencegah pembersihan versi lama dokumen dan memperbesar history store di cache/disk.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Semua operasi di dalam blok `withTransaction` harus murni operasi basis data berdurasi milidetik; total waktu eksekusi $T_{tx}$ harus jauh di bawah batas $60$ detik ($T_{tx} < 1$ detik idealnya).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah layanan checkout memanggil gateway pembayaran HTTP (latensi 3–15 detik) di dalam blok transaksi MongoDB. Saat gateway melambat, ratusan transaksi mengunci dokumen inventori hingga melewati batas 60 detik dan gagal serentak. Memindahkan panggilan HTTP keluar transaksi langsung menyembuhkan sistem.</p>
  <p>Latihan: Mengapa memperbarui 100.000 dokumen sekaligus dalam satu transaksi multi-dokumen merupakan anti-pola, dan bagaimana cara memecahnya menjadi batch?</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Jangan pernah meletakkan panggilan I/O eksternal, antrean, atau komputasi lambat di dalam blok transaksi basis data.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

  <details>
  <summary><h3>E. Kapan menghindari transaksi lewat pemodelan ulang dokumen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyederhanakan arsitektur dengan menggabungkan data yang selalu berubah bersamaan ke dalam satu dokumen atau memakai pola saga.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Refactoring skema agar mutasi terkait berada dalam satu dokumen atomik</li>
    <li>Pola Outbox / Saga untuk konsistensi eventual antar layanan mikro</li>
    <li>Perbandingan throughput atomik tunggal vs transaksi multi-dokumen</li>
    <li>Studi kasus pengurangan penggunaan transaksi pada sistem poin loyalitas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebelum mengandalkan transaksi multi-dokumen, pengembang perlu memeriksa apakah dua entitas yang selalu diubah bersama sebenarnya dapat disatukan ke dalam satu dokumen atau ditangani lewat pola idempotensi/outbox.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika refactoring skema menyatukan $k$ operasi tulis lintas koleksi menjadi 1 pembaruan dokumen tunggal, biaya koordinasi turun dan throughput maksimal dapat meningkat $2\times$ hingga $4\times$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah aplikasi loyalitas awalnya memisahkan koleksi `saldo_poin` dan `kupon_aktif` sehingga setiap penukaran poin memakai transaksi multi-dokumen. Dengan menyematkan `kupon_aktif` (rata-rata 3–8 kupon) ke dalam dokumen `dompet_poin` pengguna, penukaran poin menjadi satu operasi `findOneAndUpdate` atomik.</p>
  <p>Latihan: Usulkan perubahan skema agar proses pemesanan tiket bioskop (mengubah status kursi di dokumen `jadwal_tayang` dan membuat dokumen `tiket`) tetap aman atau meminimalkan lingkup transaksi.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Pemodelan dokumen yang tepat sering kali menghilangkan kebutuhan transaksi multi-dokumen sekaligus meningkatkan skalabilitas.</p>
  <p>Sumber: Bradshaw et al. (2019); MongoDB Docs.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Arsitektur Replica Set dan Ketersediaan Tinggi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas topologi replica set, protokol pemilihan Primary, mekanisme oplog, perhitungan jendela retensi, serta penanganan rollback dan failover.</p>

  <details>
  <summary><h3>A. Topologi replica set: Primary, Secondary, dan Arbiter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang topologi replica set berjumlah ganjil dengan penempatan Primary, Secondary, dan pertimbangan Arbiter.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran Primary (penerima tulis), Secondary (replikasi & opsi baca), dan Arbiter (hanya hak suara)</li>
    <li>Mengapa jumlah anggota pemilih harus ganjil (3, 5, atau 7)</li>
    <li>Risiko memakai konfigurasi 1 Primary + 1 Secondary + 1 Arbiter (PSA)</li>
    <li>Opsi simpul khusus: Hidden, Delayed, dan Priority 0 untuk analitik atau backup</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Replica set adalah sekelompok proses `mongod` yang memelihara himpunan data yang sama untuk menyediakan redundansi dan ketersediaan tinggi. Hanya satu simpul yang menjadi Primary, sedangkan simpul lainnya menjadi Secondary yang menyalin data secara asinkron (MongoDB Database Manual).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Batas maksimum anggota dalam satu replica set MongoDB adalah $50$ simpul, dengan maksimal $7$ simpul pemilih (voting members). Topologi minimal produksi yang aman adalah $3$ simpul penyimpan data (PSS).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada arsitektur PSA (Primary-Secondary-Arbiter), jika Secondary mati dan Primary mengalami crash, tinggal Arbiter yang hidup sehingga tidak ada data tersisa untuk dipilih. Lebih buruk lagi, penulisan `w: "majority"` tertahan jika Secondary mati. Oleh karena itu produksi disarankan memakai 3 simpul data penuh (PSS).</p>
  <p>Latihan: Jelaskan fungsi simpul `Hidden` dengan `priority: 0` dan `hidden: true` pada replica set 5 anggota untuk menjalankan kueri laporan analitik berat.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Topologi minimal 3 simpul penyimpan data di zona ketersediaan berbeda menjamin ketersediaan tinggi dan toleransi kegagalan tanpa titik tunggal.</p>
  <p>Sumber: Bradshaw et al. (2019); MongoDB Docs.</p>
  </details>

  <details>
  <summary><h3>B. Protokol pemilihan Raft-varian dan syarat kuorum mayoritas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mekanisme deteksi kegagalan (heartbeat) dan proses pemilihan Primary berbasis kuorum.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Heartbeat antar-anggota setiap 2 detik dan `electionTimeoutMillis` (default 10 detik)</li>
    <li>Syarat sebuah Secondary menjadi kandidat Primary (oplog paling mutakhir, priority tertinggi)</li>
    <li>Pembuktian tidak mungkin ada dua Primary aktif (split-brain) karena syarat kuorum</li>
    <li>Jeda waktu pemulihan saat failover (~10–12 detik)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>MongoDB menggunakan protokol pemilihan konsensus turunan Raft. Anggota saling mengirim heartbeat setiap 2 detik; jika Primary tidak merespons melampaui `electionTimeoutMillis` (default 10 detik), Secondary yang memenuhi syarat menginisiasi pemilihan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk memenangkan pemilihan, kandidat harus meraih suara dari mayoritas ketat $Q = \lfloor N_{voting} / 2 \rfloor + 1$. Karena dua himpunan bagian dengan ukuran $\ge Q$ dari total $N_{voting}$ selalu beririsan minimal 1 simpul, mustahil dua kandidat menang bersamaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada cluster 3 simpul (P, S1, S2), jika P terputus dari jaringan, S1 dan S2 saling berkomunikasi dan membentuk mayoritas 2 dari 3 suara. S1 dengan oplog paling baru terpilih menjadi Primary baru dalam ~10–12 detik, sementara P lama otomatis turun takhta (stepDown) karena gagal melihat mayoritas.</p>
  <p>Latihan: Pada replica set 5 pemilih (A, B, C, D, E), apakah pemilihan Primary baru berhasil jika terjadi partisi yang memisahkan {A, B} dari {C, D, E}, sementara E dalam keadaan mati? Jelaskan hitungannya.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Protokol pemilihan berbasis kuorum mayoritas menjamin failover otomatis sekaligus mencegah kondisi split-brain.</p>
  <p>Sumber: Kleppmann (2017); Sadalage &amp; Fowler (2012).</p>
  </details>

  <details>
  <summary><h3>C. Oplog (operations log) dan mekanisme replikasi asinkron</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan isi oplog (`local.oplog.rs`), sifat idempoten operasinya, dan alur replikasi ke Secondary.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur koleksi capped `local.oplog.rs`</li>
    <li>Mengapa setiap entri oplog bersifat idempoten (aman dieksekusi berulang)</li>
    <li>Alur Secondary menarik (pull) entri oplog dari Primary atau Secondary lain (chaining)</li>
    <li>Penyebab dan pemantauan replication lag</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Oplog (`local.oplog.rs`) adalah koleksi berukuran tetap (capped collection) khusus yang mencatat semua operasi yang memodifikasi data di Primary dalam bentuk terurut waktu dan idempoten.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sifat idempoten berarti menerapkan operasi `$inc` sebesar $+10$ dicatat di oplog sebagai operasi `$set` ke nilai hasil akhir (misal `saldo: 110`), sehingga jika diputar ulang dua kali hasilnya tetap sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika aplikasi menjalankan `updateMany({ status: "aktif" }, { $set: { diskon: 0.1 } })` yang mengubah 50.000 dokumen, Primary menulis 50.000 entri terpisah ke dalam oplog (satu entri per dokumen yang dimodifikasi), yang kemudian disalin dan diterapkan secara paralel di Secondary.</p>
  <p>Latihan: Mengapa perintah `updateMany` pada 1 juta dokumen berpotensi memicu lonjakan replication lag pada Secondary meskipun di Primary hanya terasa seperti satu perintah?</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Oplog idempoten menjadi tulang punggung sinkronisasi replica set, Change Streams, dan Point-in-Time Recovery.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

  <details>
  <summary><h3>D. Perhitungan kapasitas dan jendela retensi oplog</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung ukuran oplog yang aman agar Secondary yang mati sementara untuk pemeliharaan tetap dapat mengejar ketertinggalan tanpa initial sync ulang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi replication oplog window (rentang waktu dari entri tertua hingga terbaru)</li>
    <li>Memeriksa jendela oplog saat ini lewat `rs.printReplicationInfo()`</li>
    <li>Rumus penentuan ukuran oplog berdasarkan laju tulis puncak (MB/jam)</li>
    <li>Konsekuensi jika oplog melingkar sebelum Secondary pulih (stale secondary -> resync)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena oplog adalah capped collection, entri lama otomatis tertimpa ketika ruang penuh. Jendela oplog (oplog window) adalah selisih waktu antara entri terbaru dan tertua yang masih tersimpan di oplog.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika laju pertumbuhan oplog puncak adalah $R_{oplog}$ (GB/jam) dan target jendela ketahanan pemeliharaan/gangguan adalah $T_{win}$ (jam), maka ukuran minimum oplog harus memenuhi $U_{oplog} \ge R_{oplog} \times T_{win}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah sistem menghasilkan rata-rata 2 GB entri oplog per jam, namun saat flash sale melonjak menjadi 8 GB/jam selama 3 jam. Jika `oplogSizeMB` disetel 10 GB, jendela oplog saat puncak menyusut menjadi $10 / 8 = 1{,}25$ jam. Untuk menjamin jendela aman minimal 24 jam, ukuran oplog dinaikkan ke 64–96 GB.</p>
  <p>Latihan: Hitung ukuran minimum `oplogSizeMB` jika laju penulisan oplog rata-rata 3,5 GB/jam dan tim infrastruktur membutuhkan jendela aman minimal 48 jam.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga jendela oplog di atas durasi pemulihan atau pemeliharaan terlama mencegah kebutuhan initial sync ulang yang memakan waktu berjam-jam.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

  <details>
  <summary><h3>E. Rollback saat partisi jaringan dan pemulihan otomatis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan kondisi terjadinya rollback pasca-partisi serta cara `writeConcern: "majority"` mencegahnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Skenario terjadinya rollback: Primary lama menerima tulis `w:1` saat terisolasi sebelum stepDown</li>
    <li>Pembuatan berkas BSON rollback di folder `/rollback` saat bergabung kembali</li>
    <li>Mengapa penulisan `w: "majority"` tidak pernah mengalami rollback</li>
    <li>Batas rollback WiredTiger dan cara inspeksi data rollback</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rollback terjadi apabila sebuah Primary lama menerima operasi tulis dengan `writeConcern: { w: 1 }` setelah terputus dari mayoritas anggota, lalu ketika jaringan pulih ia bergabung kembali ke cluster yang telah memilih Primary baru dengan riwayat berbeda.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Operasi tulis hanya kebal terhadap rollback apabila telah diakui oleh mayoritas pemilih $Q = \lfloor N / 2 \rfloor + 1$ (yaitu `writeConcern: "majority"`) sebelum Primary baru terpilih.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika Primary P1 menerima 15 transaksi `w: 1` dalam jeda 4 detik sebelum menyadari dirinya terisolasi dari S1 dan S2, lalu S1 terpilih menjadi Primary baru, maka saat P1 pulih ia akan membatalkan 15 transaksi tersebut dan menyimpannya ke file BSON di direktori rollback.</p>
  <p>Latihan: Jelaskan urutan peristiwa yang dapat menyebabkan rollback pada replica set 3 simpul, dan sebutkan satu parameter yang menutup celah tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai `writeConcern: "majority"` untuk data bisnis penting menghilangkan risiko hilangnya data akibat rollback pasca-failover.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

  <details>
  <summary><h3>F. Strategi pemilihan read preference untuk beban baca</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih mode `readPreference` (`primary`, `primaryPreferred`, `secondary`, `secondaryPreferred`, `nearest`) secara aman.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lima mode `readPreference` dan implikasi konsistensinya</li>
    <li>Risiko membaca data usang (stale read) akibat replication lag pada `secondary`</li>
    <li>Bahaya memindahkan seluruh beban baca ke Secondary terhadap kapasitas failover</li>
    <li>Penggunaan `nearest` untuk aplikasi terdistribusi geografis dan analitik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>`readPreference` menentukan ke simpul mana driver mengarahkan operasi baca. Nilai defaultnya adalah `primary`, yang menjamin pembacaan selalu melihat penulisan terbaru yang sudah komit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika beban baca $R$ pada cluster 3 simpul dipindah seluruhnya ke 2 Secondary dan kapasitas tiap simpul adalah $C$, saat 1 Secondary mati, Secondary tersisa harus menanggung $100\%$ beban $R$; jika $R > C$, cluster akan tumbang berantai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk halaman analitik laporan bulanan yang toleran keterlambatan beberapa detik, mengarahkan kueri agregasi berat ke `secondaryPreferred` dengan `maxStalenessSeconds: 120` melindungi CPU Primary dari beban laporan.</p>
  <p>Latihan: Seorang pengembang menyetel `readPreference: "secondary"` secara global untuk mempercepat API checkout. Apa bug konsistensi yang muncul tepat setelah pengguna menekan tombol bayar?</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Pertahankan `primary` untuk bacaan operasional normal, dan arahkan hanya bacaan analitik atau geografis yang toleran keterlambatan ke `secondaryPreferred` atau `nearest`.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Konsistensi Tunable: Write Concern, Read Concern, dan Read Preference</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas spektrum konsistensi yang dapat disetel per operasi pada MongoDB, hubungan kuorum $W+R>N$, dan konsistensi kausal.</p>

  <details>
  <summary><h3>A. Spektrum writeConcern: w:1, w:"majority", dan j:true</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih tingkat `writeConcern` sesuai tingkat kekritisan data terhadap kehilangan dan toleransi latensi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Makna `w: 0` (unacknowledged), `w: 1` (Primary saja), `w: "majority"` (kuorum)</li>
    <li>Peran parameter `j: true` (ditulis ke journal on-disk) dan `wtimeout`</li>
    <li>Perubahan default MongoDB 5.0+ menjadi `w: "majority"`</li>
    <li>Dampak jaringan lintas zona terhadap latensi `w: "majority"`</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>`writeConcern` mendefinisikan tingkat pengakuan (acknowledgment) yang diminta aplikasi dari replica set sebelum operasi tulis dinyatakan berhasil (MongoDB Database Manual).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk $N$ simpul pemilih data, `w: "majority"` menunggu minimal $W = \lfloor N / 2 \rfloor + 1$ simpul menerapkan operasi ke memori (dan ke journal jika `j: true`), sehingga latensi tulis dibatasi oleh simpul ke-$W$ tercepat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada cluster 3 simpul lintas zona ketersediaan dengan RTT 1,5 ms, tulis `w: 1` selesai dalam ~0,5 ms, sedangkan `w: "majority", j: true` memakan ~2–4 ms untuk menunggu replikasi dan sync journal di minimal 2 simpul, namun menjamin data tak hilang meski 1 simpul terbakar.</p>
  <p>Latihan: Tentukan `writeConcern` yang tepat untuk: (1) pencatatan transaksi top-up saldo dompet digital, dan (2) pencatatan metrik klik tombol UI yang boleh hilang jika server crash.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Menyetel `writeConcern` per operasi memungkinkan penghematan latensi pada log non-kritis sambil menjaga ketahanan penuh pada transaksi inti.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

  <details>
  <summary><h3>B. Spektrum readConcern: local, majority, linearizable, dan snapshot</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan jaminan masing-masing tingkat `readConcern` dan biaya performanya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>`local`: membaca data terbaru di simpul (bisa di-rollback jika belum majority)</li>
    <li>`majority`: hanya membaca data yang sudah diakui mayoritas simpul (bebas rollback)</li>
    <li>`linearizable`: membaca data paling mutakhir global (real-time recency) di Primary</li>
    <li>`snapshot`: membaca titik waktu konsisten untuk transaksi atau kueri multi-baca</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>`readConcern` mengontrol tingkat konsistensi dan isolasi data yang dikembalikan oleh operasi baca pada replica set maupun sharded cluster.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>`readConcern: "linearizable"` hanya dapat dijalankan pada `primary` untuk pembacaan dokumen tunggal yang disaring unik; Primary wajib melakukan putaran komunikasi ke mayoritas Secondary sebelum mengembalikan hasil sehingga menambah latensi minimal $1 \times \text{RTT}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah layanan otorisasi membaca status kunci akun: dengan `readConcern: "local"`, ada peluang sangat kecil membaca status yang baru saja diubah Primary namun belum direplikasi dan nanti ter-rollback. Memakai `readConcern: "majority"` menjamin data yang dibaca tidak akan pernah hilang.</p>
  <p>Latihan: Jelaskan perbedaan mendasar antara `readConcern: "majority"` dan `readConcern: "linearizable"` ketika dibaca dari Primary yang baru saja terisolasi sementara oleh partisi jaringan.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Kombinasi `writeConcern: "majority"` dan `readConcern: "majority"` membentuk standar emas bebas rollback bagi sistem produksi.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

  <details>
  <summary><h3>C. Hubungan kuorum W + R > N dalam menjamin pembacaan terbaru</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan secara matematis bagaimana komposisi $W$ dan $R$ memengaruhi keterbacaan data terbaru dan membandingkannya dengan arsitektur Primary-Secondary.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip umum sistem kuorum terdistribusi: $W + R > N$ (Sadalage & Fowler, 2012)</li>
    <li>Penerapan di MongoDB: Primary sebagai titik tulis tunggal ($W = \text{majority}$, $R_{primary}$)</li>
    <li>Mengapa membaca Secondary tidak memenuhi $W + R > N$ jika replikasi asinkron tertinggal</li>
    <li>Perbandingan dengan model kuorum tanpa pemimpin di Cassandra (Buku 09)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam sistem terdistribusi berbasis kuorum umum dengan $N$ replika, syarat irisan antara himpunan tulis berukuran $W$ dan himpunan baca berukuran $R$ adalah $W + R > N$ agar pembacaan dijamin menyentuh minimal satu simpul yang menyimpan versi terbaru.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada MongoDB ($N = 3$), jika penulis memakai `w: "majority"` ($W = 2$) dan pembacaan memakai `readPreference: "primary"` dengan `readConcern: "linearizable"` (memastikan Primary masih diakui $R = 2$ simpul), maka $W + R = 2 + 2 = 4 > 3$, sehingga konsistensi linear terjamin penuh.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebaliknya, jika aplikasi menulis ke Primary dengan `w: 2` (di 3 simpul: P dan S1 sudah menerima, S2 belum) lalu membaca langsung dari S2 (`readPreference: "secondary"`), maka $W + R$ efektif di jalur S2 belum beririsan sehingga S2 mengembalikan data lama.</p>
  <p>Latihan: Pada replica set $N = 5$, hitung nilai $W$ untuk `majority` dan jelaskan mengapa bacaan `readPreference: "secondary"` tetap bisa mengembalikan data usang meski $W = 3$.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Jaminan konsistensi ketat di MongoDB bertumpu pada peran Primary sebagai koordinator tunggal plus validasi mayoritas, bukan sekadar hitung-hitungan replika pasif.</p>
  <p>Sumber: Kleppmann (2017); Sadalage &amp; Fowler (2012).</p>
  </details>

  <details>
  <summary><h3>D. Causal consistency dan session token pada aplikasi terdistribusi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan Client Session untuk menjamin konsistensi kausal (read-your-own-writes) meski membaca dari Secondary.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Empat jaminan konsistensi kausal: read your writes, monotonic reads, monotonic writes, writes follow reads</li>
    <li>Mekanisme `clusterTime` dan `operationTime` di balik layar Client Session</li>
    <li>Penerusan `afterClusterTime` ke Secondary oleh driver MongoDB</li>
    <li>Keterbatasan ketika Secondary mengalami lag melampaui timeout baca</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konsistensi kausal menjamin bahwa operasi yang secara sebab-akibat bergantung pada operasi sebelumnya selalu melihat efek operasi sebelumnya tersebut, bahkan ketika operasi baca diarahkan ke `secondaryPreferred` (Kleppmann, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Saat sesi klien mencatat waktu operasi tulis `operationTime = T`, setiap kueri baca berikutnya dalam sesi yang sama menyertakan `readConcern: { level: "majority", afterClusterTime: T }`, memaksa simpul Secondary menunggu hingga oplog-nya mencapai waktu $\ge T$ sebelum merespons.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengguna aplikasi media sosial mengubah bio profilnya (tulis ke Primary pada waktu logis $T = 105$), lalu halaman langsung me-refresh profil ke Secondary terdekat yang baru berada di $T = 104$. Dengan Client Session kausal, Secondary menunggu ~15 ms hingga menerapkan $T = 105$ lalu mengembalikan bio baru.</p>
  <p>Latihan: Tuliskan alur kode konseptual pemakaian `client.startSession({ causalConsistency: true })` untuk skenario membuat posting baru lalu langsung membaca daftar posting milik pengguna tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Client Session kausal memungkinkan pemanfaatan skalabilitas baca Secondary tanpa mengorbankan pengalaman pengguna melihat perubahannya sendiri.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

  <details>
  <summary><h3>E. Trade-off latensi vs durabilitas pada sistem pembayaran digital</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih profil konfigurasi `writeConcern` dan `readConcern` yang seimbang untuk layanan keuangan dan non-keuangan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Profil Finansial Ketat: `w: "majority", j: true`, `readConcern: "majority"`, `primary`</li>
    <li>Profil Aplikasi Web Umum: `w: "majority"`, `readConcern: "local"`, `primaryPreferred`</li>
    <li>Profil Telemetri/Log Cepat: `w: 1, j: false`</li>
    <li>Pengukuran latensi p95 dan p99 untuk setiap profil</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan profil konsistensi selalu merupakan kompromi antara latensi p99, ketersediaan saat gangguan simpul, dan jaminan ketahanan data terhadap kehilangan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika rata-rata RTT replikasi ke Secondary adalah $2$ ms dan fsync journal $1$ ms, maka kenaikan latensi per operasi dari `(w:1, j:false)` ke `(w:"majority", j:true)` adalah sekitar $3$ ms, yang sangat layak untuk transaksi pembayaran bernilai rupiah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah platform pembayaran QRIS memisahkan dua jalur: tabel `mutasi_saldo` memakai transaksi dengan `w: "majority", j: true` dan `readConcern: "snapshot"` (latensi p95 = 12 ms), sementara tabel `jejak_klik_banner` memakai `w: 1, j: false` (latensi p95 = 1,5 ms).</p>
  <p>Latihan: Bandingkan dampak bisnis dan teknis jika jalur `mutasi_saldo` diturunkan ke `w: 1, j: false` hanya demi menurunkan latensi p95 dari 12 ms menjadi 4 ms.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Segmentasi profil konsistensi per jenis data menjaga sistem finansial tetap kebal kehilangan data tanpa membebani fitur non-kritis.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Sharding: Skalabilitas Horizontal pada MongoDB</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas arsitektur sharded cluster, pemilihan shard key, perbedaan ranged vs hashed sharding, manajemen chunk, dan pola kueri terarah.</p>

  <details>
  <summary><h3>A. Komponen sharded cluster: mongos, config server, dan shard</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan fungsi ketiga komponen utama sharded cluster dan alur perutean kueri oleh `mongos`.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran `mongos` sebagai query router stateless</li>
    <li>Config Server Replica Set (CSRS) sebagai penyimpan metadata partisi dan chunk</li>
    <li>Setiap shard berupa replica set independen demi ketersediaan tinggi</li>
    <li>Kapan sharding benar-benar dibutuhkan dibanding vertical scaling atau read replica</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sharding mempartisi koleksi besar secara horizontal ke beberapa replica set terpisah (shard). Klaster sharded terdiri dari minimal satu `mongos` (router), satu Config Server Replica Set (CSRS beranggotakan 3 simpul), dan dua atau lebih shard (masing-masing berupa replica set).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kapasitas total penyimpanan dan throughput tulis meningkat secara mendekati linear dengan jumlah shard $K$: $T_{cluster} \approx K \times T_{shard}$, asalkan beban tersebar merata dan `mongos` tidak kekurangan CPU.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ketika koleksi transaksi mencapai 2,4 TB dan tidak lagi muat pada satu server NVMe 2 TB dengan working set 180 GB, membagi koleksi ke 4 shard (masing-masing menanggung ~600 GB data dan ~45 GB working set) memungkinkan tiap shard berjalan nyaman di instance ber-RAM 64 GB.</p>
  <p>Latihan: Gambarkan alur permintaan `find()` dari aplikasi web melalui `mongos` hingga ke shard target ketika cache metadata routing di `mongos` sudah terisi.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Sharding hanya diperlukan ketika kapasitas tulis, penyimpanan, atau working set melampaui batas wajar satu replica set.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

  <details>
  <summary><h3>B. Pemilihan shard key: kardinalitas, frekuensi, dan monotonisitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi kandidat shard key berdasarkan tiga dimensi utama: kardinalitas, distribusi frekuensi, dan pola kenaikan nilai.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kardinalitas tinggi agar chunk dapat dipecah merata</li>
    <li>Frekuensi rendah (menghindari satu nilai mendominasi >10% data)</li>
    <li>Bahaya nilai monotonik naik (`_id` ObjectId, `created_at`) pada ranged sharding</li>
    <li>Penggunaan compound shard key (misal `{ tenant_id: 1, order_id: 1 }`)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Shard key adalah satu atau beberapa field (immutable pada versi lama, dapat diubah terbatas via `reshardCollection` pada MongoDB 5.0+) yang menentukan ke shard mana setiap dokumen diarahkan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika sebuah nilai kunci memiliki frekuensi relatif $f_{max}$, maka pada ranged sharding satu chunk tak terpecah minimal menampung fraksi $f_{max}$ dari koleksi; syarat distribusi sehat adalah $f_{max} \ll 1 / K$ untuk $K$ shard.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Memilih `kota` sebagai shard key di Indonesia berisiko fatal karena ~55% trafik berasal dari Jabodetabek, memaksa Shard Jakarta menanggung lebih dari separuh beban. Menggantinya dengan compound shard key `{ kota: 1, pelanggan_id: 1 }` memecah Jabodetabek menjadi ribuan sub-rentang merata.</p>
  <p>Latihan: Evaluasi kandidat shard key berikut untuk koleksi `pesanan` e-commerce: (1) `status_pesanan`, (2) `created_at`, (3) `{ merchant_id: 1, _id: 1 }`.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Shard key yang buruk menciptakan ketimpangan permanen (hot shard) yang melumpuhkan manfaat penskalaan horizontal.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

  <details>
  <summary><h3>C. Ranged sharding vs hashed sharding</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih antara ranged sharding (berbasis rentang berurutan) dan hashed sharding (berbasis hash MD5 kunci).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mekanisme ranged sharding dan keunggulannya untuk kueri rentang (`$gte`, `$lte`)</li>
    <li>Mekanisme hashed sharding untuk menyebar tulis nilai monotonik seperti `_id`</li>
    <li>Compound hashed shard key (MongoDB 4.4+): `{ tenant_id: 1, _id: "hashed" }`</li>
    <li>Kelemahan hashed sharding terhadap kueri rentang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ranged sharding membagi nilai shard key ke dalam rentang berurutan `[min, max)` sehingga dokumen berdekatan berada di shard yang sama. Hashed sharding menghitung hash dari nilai shard key untuk mendistribusikan penyisipan secara acak merata ke seluruh shard.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada hashed sharding dengan $K$ shard, operasi penyisipan berurutan terdistribusi seragam dengan probabilitas $1/K$ per shard, namun kueri rentang `{ key: { $gte: A, $lte: B } }` tetap harus menghubungi semua $K$ shard (scatter-gather).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk koleksi log berbasis `ObjectId` yang hanya dicari menurut `_id` persis (`findOne({ _id })`), `{ _id: "hashed" }` menyebar 10.000 insert/detik secara merata ke 4 shard. Untuk koleksi multi-tenant yang sering mencari rentang tanggal per tenant, `{ tenant_id: "hashed", tanggal: 1 }` menyebar tenant sekaligus menjaga kueri per tenant tetap terarah.</p>
  <p>Latihan: Tentukan strategi sharding (ranged, hashed, atau compound) untuk koleksi `telemetri_perangkat` yang selalu di-insert berurutan waktu dan selalu di-query berdasarkan `device_id` beserta rentang `timestamp`.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Ranged sharding unggul pada kueri rentang lokal, sementara hashed sharding mencegah hotspot tulis pada kunci monotonik.</p>
  <p>Sumber: Bradshaw et al. (2019); MongoDB Docs.</p>
  </details>

  <details>
  <summary><h3>D. Mekanisme chunk, pemecahan (splitting), dan balancer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan cara MongoDB membagi rentang data menjadi chunk (default 128 MB) dan memindahkannya lewat balancer.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi chunk dan perubahan ukuran default dari 64 MB ke 128 MB (MongoDB 6.0+)</li>
    <li>Pemecahan chunk logis (split) vs migrasi fisik antar-shard oleh balancer</li>
    <li>Jendela aktif balancer (`activeWindow`) untuk menghindari migrasi saat jam sibuk</li>
    <li>Dampak migrasi chunk terhadap I/O disk dan bandwidth jaringan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>MongoDB mengelompokkan rentang shard key menjadi unit logis bernama chunk (default 128 MB pada MongoDB 6.0+; 64 MB pada versi sebelumnya). Balancer berjalan di latar belakang pada config server primary untuk memindahkan chunk agar jumlah/ukuran data antar-shard seimbang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk koleksi berukuran total $D$ GB dengan ukuran chunk $C = 128$ MB, perkiraan jumlah chunk adalah $N_{chunk} \approx (D \times 1024) / 128 = 8D$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada koleksi 1 TB ($1.024$ GB) dengan chunk 128 MB, terdapat sekitar 8.192 chunk. Saat shard ke-5 baru ditambahkan, balancer memindahkan ~1.638 chunk secara bertahap. Menyetel `activeWindow: { start: "01:00", stop: "05:00" }` WIB menjaga migrasi tidak mengganggu trafik transaksi siang hari.</p>
  <p>Latihan: Hitung perkiraan jumlah chunk untuk koleksi 640 GB dengan ukuran chunk 128 MB, dan berapa banyak chunk per shard jika tersebar rata di 4 shard.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadwalkan jendela balancer di luar jam puncak melindungi latensi aplikasi dari beban penyalinan chunk.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

  <details>
  <summary><h3>E. Bahaya jumbo chunk dan hot shard pada kunci berurutan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi jumbo chunk yang gagal dipecah serta mengatasi hot shard pada beban tulis monotonik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyebab jumbo chunk: ribuan dokumen berbagi nilai shard key identik melebihi 128 MB</li>
    <li>Mengapa balancer menolak memindahkan jumbo chunk</li>
    <li>Fenomena hot shard ketika `ObjectId` atau `timestamp` di-range-shard</li>
    <li>Cara mengaktifkan `refineCollectionShardKey` atau `reshardCollection`</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jumbo chunk terjadi apabila satu chunk melampaui batas ukuran 128 MB namun seluruh dokumen di dalamnya memiliki nilai shard key yang persis sama sehingga tidak dapat dipecah menjadi dua rentang berbeda.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika sebuah nilai kunci tunggal menumpuk $> 128$ MB data, fraksi chunk tak terpecah tumbuh tak terbatas; sementara pada kunci monotonik di ranged sharding, 100% operasi `insert` selalu masuk ke chunk terakhir (`MaxKey`) pada 1 shard saja.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah aplikasi IoT memakai `customer_id` sebagai shard key. Satu pelanggan korporasi besar mengirim 400 GB data sendirian, menciptakan jumbo chunk raksasa yang membuat Shard 2 penuh 95% sementara Shard 1 dan 3 kosong 20%. Menjalankan `refineCollectionShardKey` menambahkan `device_id` ke shard key untuk memecah chunk tersebut.</p>
  <p>Latihan: Jelaskan mengapa pada MongoDB 5.0+, `reshardCollection` menjadi penyelamat ketika shard key awal terbukti memicu hot shard, dan apa syarat ruang disk sebelum menjalankannya.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Kardinalitas tinggi dan peninjauan distribusi ukuran per kunci mencegah terjadinya jumbo chunk yang tak bisa diseimbangkan.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

  <details>
  <summary><h3>F. Kueri terarah (targeted) vs scatter-gather</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang pola kueri aplikasi agar mayoritas permintaan menuju 1 shard saja (targeted query) dan menghindari scatter-gather.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat targeted query: filter menyertakan shard key (atau prefix-nya pada ranged)</li>
    <li>Perilaku scatter-gather: `mongos` mengirim kueri ke semua shard lalu menggabungkan hasil</li>
    <li>Dampak scatter-gather pada latensi p99 (dibatasi oleh shard terlambat)</li>
    <li>Pemeriksaan `shards` pada keluaran `explain()` di sharded cluster</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kueri terarah (targeted query) terjadi ketika filter kueri memuat shard key sehingga `mongos` langsung mengirim permintaan ke 1 shard saja. Jika shard key absen, `mongos` terpaksa melakukan scatter-gather ke seluruh $K$ shard.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada scatter-gather di $K$ shard, probabilitas setidaknya satu shard mengalami lonjakan latensi (tail latency) meningkat drastis: jika satu shard punya peluang lambat $p$, peluang minimal satu dari $K$ shard lambat adalah $1 - (1 - p)^K$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada cluster 10 shard, kueri `find({ email: "andi@mail.id" })` tanpa shard key `tenant_id` memicu 10 kali pekerjaan indeks di 10 shard (scatter-gather). Menyertakan `tenant_id` dalam filter mengubahnya menjadi 1 targeted query dengan beban CPU cluster turun 90%.</p>
  <p>Latihan: Pada koleksi bershard-key `{ wilayah: 1, user_id: 1 }`, kelompokkan kueri berikut ke targeted atau scatter-gather: (1) `{ wilayah: "Jabar", user_id: 10 }`, (2) `{ user_id: 10 }`, (3) `{ wilayah: "Jabar" }`.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Desain shard key dan desain kueri aplikasi harus selaras agar hampir semua jalur baca kritis berstatus targeted.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Change Streams dan Arsitektur Event-Driven Real-Time</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas pemanfaatan Change Streams di atas oplog untuk membangun arsitektur reaktif, sinkronisasi cache, dan penanganannya pada sharded cluster.</p>

  <details>
  <summary><h3>A. Anatomi Change Streams di atas oplog</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan cara kerja Change Streams, jenis event mutasi yang dipancarkan, dan keunggulannya dibanding polling koleksi atau membaca oplog mentah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan polling periodik vs reading `local.oplog.rs` langsung vs `collection.watch()`</li>
    <li>Tipe operasi event: `insert`, `update`, `replace`, `delete`, `invalidate`</li>
    <li>Syarat wajib: replica set atau sharded cluster dengan WiredTiger</li>
    <li>Jaminan pengurutan global berbasis cluster time pada sharded cluster</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Change Streams memungkinkan aplikasi berlangganan aliran perubahan data secara real-time melalui metode `watch()` di atas koleksi, basis data, atau seluruh deployment tanpa menyentuh format internal oplog (MongoDB Database Manual).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Berbeda dari membaca `local.oplog.rs` secara manual, Change Streams hanya memancarkan event yang telah mencapai `readConcern: "majority"`, sehingga aplikasi hilir tidak pernah memproses mutasi yang kelak ter-rollback.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah layanan notifikasi tidak lagi melakukan polling `find({ updated_at: { $gt: lastCheck } })` tiap detik (yang membebani indeks). Dengan `db.pesanan.watch()`, server langsung mendorong event setiap kali status pesanan berubah menjadi `dikirim` dalam hitungan milidetik.</p>
  <p>Latihan: Jelaskan mengapa Change Streams tidak tersedia pada server MongoDB standalone (tunggal tanpa replica set).</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Change Streams menyederhanakan arsitektur event-driven yang aman dari rollback tanpa memerlukan broker pesan tambahan untuk pemicu dasar.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

  <details>
  <summary><h3>B. Filtering event dengan pipeline agregasi dan fullDocument</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyaring event Change Streams di sisi server serta memilih opsi `fullDocument` dan `fullDocumentBeforeChange`.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyaring event lewat pipeline `[ { $match: { operationType: "update", ... } } ]`</li>
    <li>Opsi `fullDocument: "updateLookup"` vs `"whenAvailable"` (MongoDB 6.0+)</li>
    <li>Pre-image dan post-image dokumen (`changeStreamPreAndPostImages`) di MongoDB 6.0+</li>
    <li>Pengurangan bandwidth jaringan dengan `$project` di pipeline `watch()`</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Parameter pertama `watch(pipeline, options)` menerima tahap agregasi seperti `$match` dan `$project` yang dievaluasi di server sebelum event dikirim ke klien. Opsi `fullDocument: "updateLookup"` mengambil kondisi dokumen penuh terbaru saat event diproses.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catatan penting `updateLookup`: dokumen yang dikembalikan adalah kondisi *terkini* saat lookup dijalankan, bukan kondisi tepat saat mutasi terjadi; untuk kondisi persis saat/sebelum mutasi, aktifkan `changeStreamPreAndPostImages: { enabled: true }` (MongoDB 6.0+).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada layanan audit perubahan harga, mengaktifkan `preAndPostImages` memungkinkan `watch()` dengan `fullDocumentBeforeChange: "required"` mencatat harga lama dan harga baru secara akurat meskipun harga diubah lagi 5 milidetik kemudian.</p>
  <p>Latihan: Tuliskan panggilan `watch()` untuk hanya menangkap operasi `insert` atau `update` pada field `status` di koleksi `pembayaran`, serta menyertakan dokumen penuh.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Penyaringan di sisi server dan pre/post-image MongoDB 6.0+ membuat pemrosesan event lebih hemat bandwidth dan akurat secara historis.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

  <details>
  <summary><h3>C. Resume token dan ketahanan terhadap pemutusan koneksi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyimpan `_id` resume token dan menyambung ulang Change Stream tanpa kehilangan atau menggandakan event.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur field `_id` pada setiap event Change Stream sebagai resume token</li>
    <li>Menyimpan resume token secara persisten setelah event selesai diproses</li>
    <li>Menyambung ulang dengan opsi `resumeAfter` atau `startAfter`</li>
    <li>Penanganan kasus ketika resume token sudah terhapus dari oplog (oplog window terlampaui)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap dokumen event Change Stream memiliki field `_id` berisi resume token. Jika koneksi jaringan terputus atau worker restart, aplikasi dapat memanggil `watch([], { resumeAfter: savedToken })` untuk melanjutkan tepat dari event berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat keberhasilan resume adalah entri oplog yang bersesuaian dengan `savedToken` masih berada dalam jendela retensi oplog ($T_{downtime} < T_{oplog\_window}$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah worker sinkronisasi memproses event ke-10.000, menulis hasil ke Elasticsearch, lalu menyimpan `_id` resume token ke koleksi `checkpoints`. Saat pod Kubernetes ter-restart 3 menit kemudian, ia membaca token terakhir dan melanjutkan dari event ke-10.001 tanpa kehilangan satu pembaruan pun.</p>
  <p>Latihan: Apa perbedaan antara `resumeAfter` dan `startAfter` ketika stream menerima event `invalidate` (misalnya koleksi di-drop atau di-rename)?</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Persistensi resume token dan idempotensi handler hilir menjamin pengiriman at-least-once yang andal.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

  <details>
  <summary><h3>D. Pola sinkronisasi ke layanan hilir dan cache eksternal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang pola Change Data Capture (CDC) menggunakan Change Streams untuk menjaga konsistensi cache dan indeks pencarian.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola CDC untuk invalidasi cache Redis (Buku 08) dan sinkronisasi Elasticsearch (Buku 11)</li>
    <li>Pola Outbox di MongoDB yang dibaca oleh worker Change Streams</li>
    <li>Menghindari dual-write bug antara basis data dan broker pesan</li>
    <li>Skalabilitas konsumen memakai partisi logis atau Kafka Connect MongoDB</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam arsitektur layanan mikro, melakukan dua penulisan terpisah (dual-write) ke MongoDB dan ke Redis/Kafka dari kode aplikasi berisiko tidak konsisten jika salah satunya gagal di tengah jalan. Memakai pola Outbox atau CDC lewat Change Streams menjadikan MongoDB satu-satunya sumber kebenaran.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dengan pola Outbox, dokumen bisnis dan entri koleksi `outbox` ditulis dalam satu transaksi ACID (atau langsung pada dokumen yang sama), lalu worker Change Streams meneruskannya ke layanan hilir secara asinkron dengan jaminan `w: "majority"`.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat penjual mengubah harga produk di MongoDB, layanan produk tidak langsung memanggil API Elasticsearch secara sinkron. Worker Change Streams menangkap event perubahan harga dan memperbarui indeks pencarian di Elasticsearch (Buku 11) dalam latensi ~50–150 ms.</p>
  <p>Latihan: Gambarkan langkah demi langkah bagaimana Change Streams menjaga cache katalog produk di Redis tetap sinkron tanpa mengubah kode layanan pembuat produk.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>CDC berbasis Change Streams memutus ketergantungan sinkron antar layanan dan mencegah inkonsistensi akibat dual-write.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

  <details>
  <summary><h3>E. Batasan Change Streams pada sharded cluster dan cold shard</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengelola dampak performa Change Streams pada sharded cluster, termasuk fenomena cold shard dan batas ukuran event 16 MB.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kebutuhan `mongos` memeriksa semua shard untuk menjamin total ordering event</li>
    <li>Dampak cold shard (shard menganggur) terhadap latensi pengiriman notifikasi</li>
    <li>Penyetelan `periodicNoopIntervalSecs` pada shard bertrafik rendah</li>
    <li>Tahap `$changeStreamSplitLargeEvent` (MongoDB 6.0.9+/7.0) untuk event >16 MB</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada sharded cluster, `mongos` menjamin pengurutan total (total ordering) event lintas shard memakai jam logis global. Untuk memastikan tidak ada shard lain yang memiliki perubahan lebih awal, `mongos` harus memeriksa kemajuan waktu dari setiap shard (MongoDB Database Manual).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika salah satu dari $K$ shard hampir tidak pernah menerima tulis (cold shard), `mongos` menunggu entri no-op periodik (default `periodicNoopIntervalSecs = 10` detik) sebelum dapat memastikan urutan, sehingga latensi Change Stream bisa tertahan hingga beberapa detik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada cluster 4 shard di mana Shard 4 berisi arsip lama tanpa tulis baru, Change Stream mengalami jeda aneh 5–10 detik. Menurunkan `periodicNoopIntervalSecs` dari 10 detik menjadi 1 detik (atau menulis heartbeat berkala) langsung mengembalikan latensi notifikasi di bawah 1 detik.</p>
  <p>Latihan: Mengapa Change Streams tidak dapat memanfaatkan indeks pada oplog, dan mengapa membuka 100 Change Stream yang berbeda secara bersamaan pada satu cluster harus dihindari?</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Memahami koordinasi jam logis antar-shard dan pemecahan event besar mencegah jebakan latensi tersembunyi pada skala besar.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Time Series Collection dan Analitik Real-Time</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas arsitektur internal Time Series Collection sejak MongoDB 5.0+, efisiensi kompresi kolumnar, strategi indeks, dan studi kasus telemetri.</p>

  <details>
  <summary><h3>A. Arsitektur internal Time Series Collection dan pengelompokan bucket</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuat Time Series Collection dengan `timeField`, `metaField`, dan `granularity` yang sesuai.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi `timeseries: { timeField, metaField, granularity }` pada `createCollection`</li>
    <li>Cara MongoDB menyimpan dokumen ke dalam bucket tersembunyi `system.buckets.*`</li>
    <li>Pemilihan `granularity`: `seconds`, `minutes`, atau `hours` (atau `bucketMaxSpanSeconds`)</li>
    <li>Perbedaan dengan pola Bucket manual di Bab 3</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diperkenalkan di MongoDB 5.0, Time Series Collection adalah jenis koleksi khusus yang secara otomatis mengelompokkan pengukuran berurutan waktu dengan `metaField` yang sama ke dalam dokumen bucket internal terkompresi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pengaturan `granularity` menentukan rentang waktu maksimum per bucket: `seconds` (1 jam), `minutes` (24 jam), dan `hours` (30 hari); pilih berdasarkan frekuensi rata-rata kedatangan data per `metaField` unik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk aplikasi pelacak kurir yang mengirim koordinat GPS setiap 15 detik (`metaField: "kurir_id"`, `timeField: "waktu"`), penyetelan `granularity: "seconds"` membuat tiap bucket menampung data 1 jam per kurir (~240 titik) secara otomatis tanpa kode bucketing manual.</p>
  <p>Latihan: Tuliskan perintah `db.createCollection` untuk data suhu ruang pendingin gudang yang dikirim tiap 5 menit sekali dari 200 sensor (`sensor_id`).</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Time Series Collection menyederhanakan pemodelan deret waktu dengan antarmuka kueri dokumen biasa namun penyimpanan dioptimalkan seperti bucket.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

  <details>
  <summary><h3>B. Kompresi kolumnar dan efisiensi penyimpanan telemetri IoT</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan cara MongoDB mengompresi data di dalam bucket Time Series dan menghitung penghematan ruang dibanding koleksi standar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyimpanan format kolumnar internal di dalam setiap bucket (MongoDB 5.2+)</li>
    <li>Delta encoding untuk timestamp dan nilai numerik berurutan yang berubah perlahan</li>
    <li>Penghematan ukuran disk dan ukuran indeks hingga 70%–90%</li>
    <li>Dampak ukuran `metaField` yang idealnya statis dan ringkas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Di dalam setiap bucket Time Series, MongoDB menyimpan nilai dari field yang sama secara berdekatan (kolumnar) sehingga kompresi Zstd/Snappy dan pengkodean selisih (delta encoding) dapat memadatkan nilai yang berulang atau berubah halus dengan rasio sangat tinggi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika koleksi reguler membutuhkan indeks untuk setiap dari $N$ titik pengukuran, Time Series Collection hanya mengindeks setiap bucket berisi rata-rata $B$ pengukuran, sehingga jumlah entri indeks menyusut sekitar faktor $B$ ($N_{idx} \approx N / B$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah sistem pemantauan server menyimpan 100 juta metrik CPU/RAM per hari. Di koleksi reguler, data memakan 42 GB dan indeks 12 GB. Setelah dipindah ke Time Series Collection, ukuran data turun menjadi 6,5 GB dan indeks menyusut menjadi 450 MB (~87% lebih hemat).</p>
  <p>Latihan: Hitung perkiraan jumlah entri indeks jika 10 juta titik data dikelompokkan otomatis menjadi rata-rata 250 pengukuran per bucket.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Kompresi kolumnar per bucket membuat Time Series Collection sangat hemat biaya penyimpanan dan RAM cache untuk data telemetri.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

  <details>
  <summary><h3>C. Pengindeksan sekunder dan kueri jendela waktu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang indeks sekunder pada `metaField` dan `timeField` serta menulis kueri agregasi deret waktu yang cepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Indeks otomatis pada `timeField` dan `metaField` (MongoDB 6.0+ membuat compound index default)</li>
    <li>Compound index `{ "metadata.wilayah": 1, waktu: 1 }` untuk filter multi-atribut</li>
    <li>Kombinasi `$match` rentang waktu + `$dateTrunc` + `$group` untuk downsampling</li>
    <li>Integrasi dengan `$setWindowFields` untuk deteksi anomali</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kueri pada Time Series Collection menargetkan nama koleksi logis biasa, lalu MongoDB menerjemahkannya secara transparan ke pemindaian bucket dan pembongkaran (unpacking) pengukuran yang cocok.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk melakukan downsampling grafik per 15 menit pada rentang 24 jam, tahap `{ $group: { _id: { $dateTrunc: { date: "$waktu", unit: "minute", binSize: 15 } }, rata: { $avg: "$nilai" } } }` langsung memadatkan ribuan titik menjadi 96 titik grafik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menampilkan grafik latensi API 24 jam terakhir pada dasbor devops: filter `{ "meta.service": "payment", waktu: { $gte: kemarin } }` memakai indeks bucket untuk hanya membongkar bucket 24 jam terakhir, lalu `$dateTrunc` menghasilkan 288 titik per 5 menit dalam waktu kurang dari 30 ms.</p>
  <p>Latihan: Tuliskan pipeline agregasi pada koleksi Time Series `metrik_api` untuk menghitung rata-rata dan persentil 95 (`$percentile`) `latensi_ms` per jam selama 7 hari terakhir untuk `meta.endpoint: "/checkout"`.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Kombinasi indeks `metaField` + `timeField` dan operator `$dateTrunc` menghadirkan analitik deret waktu cepat di atas MongoDB.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

  <details>
  <summary><h3>D. Retensi otomatis berbasis expireAfterSeconds</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonfigurasi kedaluwarsa otomatis pada Time Series Collection dan memahami efisiensi penghapusannya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameter `expireAfterSeconds` saat `createCollection` atau diubah lewat `collMod`</li>
    <li>Penghapusan seluruh bucket kadaluwarsa sekaligus (bukan dokumen per dokumen)</li>
    <li>Perbandingan beban oplog dengan TTL pada koleksi biasa</li>
    <li>Kebijakan retensi bertingkat (simpan mentah 30 hari, agregat harian 2 tahun)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada Time Series Collection, TTL bekerja di level bucket: seluruh bucket dihapus sekaligus hanya ketika *seluruh* pengukuran di dalam bucket tersebut sudah melampaui batas `expireAfterSeconds`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Menghapus 1 bucket berisi $B = 500$ pengukuran hanya menghasilkan 1 penghapusan bucket dibanding 500 entri hapus di TTL koleksi biasa, memangkas lalu lintas oplog hingga faktor $B$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Aplikasi log klik menyimpan data mentah di Time Series Collection dengan `expireAfterSeconds: 2592000` (30 hari), sementara ringkasan per jam di-materialisasi memakai `$merge` ke koleksi permanen untuk tren tahunan.</p>
  <p>Latihan: Berapa nilai `expireAfterSeconds` untuk retensi 90 hari, dan mengapa sebuah pengukuran berumur 91 hari mungkin belum langsung terhapus jika berada satu bucket dengan pengukuran berumur 85 hari?</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>TTL berbasis bucket meminimalkan amplifikasi hapus pada oplog saat membersihkan data deret waktu bervolume tinggi.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

  <details>
  <summary><h3>E. Studi kasus analitik metrik aplikasi mobile real-time</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang alur end-to-end pengumpulan hingga visualisasi metrik aplikasi mobile menggunakan Time Series Collection.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Skema dokumen telemetri mobile (`meta`: `app_version`, `os`, `wilayah`; `measurement`: `fps`, `crash`, `latensi`)</li>
    <li>Penanganan data terlambat datang (late-arriving data) saat ponsel offline lalu online</li>
    <li>Batch insert dari API gateway ke MongoDB</li>
    <li>Kueri pemantauan rilis versi aplikasi baru secara real-time</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aplikasi mobile di wilayah dengan konektivitas beragam di Indonesia sering mengirim telemetri secara tertunda (offline buffering). Time Series Collection tetap mengelompokkan data terlambat ke bucket jendela waktu yang sesuai berdasarkan `timeField`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika 500.000 pengguna aktif mengirim telemetri dalam batch berisi 20 event per request setiap 5 menit, laju penulisan hanya sekitar $500.000 / 300 \approx 1.667$ batch `insertMany` per detik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat startup merilis aplikasi versi `4.12.0`, tim engineering menjalankan agregasi `$match` pada `waktu >= waktu_rilis` dengan `meta.app_version: "4.12.0"` untuk membandingkan latensi API p95 tiap 5 menit antar-operator seluler di Indonesia.</p>
  <p>Latihan: Rancang `metaField` yang tepat (hindari kardinalitas tak terbatas seperti `session_uuid` di `metaField`) untuk melacak latensi jaringan aplikasi mobile berdasarkan versi aplikasi, OS, dan kota.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Time Series Collection memungkinkan tim produk memantau kesehatan rilis aplikasi mobile secara real-time dalam satu platform basis data yang sama.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Keamanan, Otorisasi, dan Kepatuhan Data</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas pengamanan cluster MongoDB produksi meliputi autentikasi, otorisasi RBAC, enkripsi di transit/diam/sisi klien, dan kepatuhan regulasi.</p>

  <details>
  <summary><h3>A. Autentikasi SCRAM-SHA-256, x.509, dan manajemen kredensial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaktifkan autentikasi wajib, memilih mekanisme SCRAM-SHA-256 atau sertifikat x.509, dan mengamankan komunikasi antar-anggota cluster.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa mengaktifkan `security.authorization: enabled` wajib sejak hari pertama</li>
    <li>Mekanisme `SCRAM-SHA-256` untuk klien dan keyfile/x.509 untuk komunikasi internal replica set</li>
    <li>Isolasi jaringan: `bindIp`, VPC private subnet, dan larangan membuka port 27017 ke publik</li>
    <li>Rotasi kredensial dan pemisahan akun per layanan mikro</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Autentikasi memverifikasi identitas klien maupun anggota cluster sebelum izin akses dievaluasi. MongoDB mendukung `SCRAM-SHA-256` (standar berbasis kata sandi terenkripsi) dan sertifikat X.509 berbasis TLS (MongoDB Database Manual).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap node dalam replica set atau sharded cluster wajib berbagi `keyFile` (minimal 6–1.024 karakter acak berizin akses `400`/`600`) atau memakai autentikasi sertifikat X.509 internal agar node asing tidak bisa bergabung ke cluster.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam insiden kebocoran data klasik, server `mongod` dijalankan tanpa `authorization: enabled` dan di-bind ke `0.0.0.0` di IP publik, sehingga peretas langsung menghapus data. Mengunci `bindIp` ke IP privat VPC, menyalakan `SCRAM-SHA-256`, dan memakai firewall menutup celah tersebut 100%.</p>
  <p>Latihan: Jelaskan mengapa setiap layanan mikro (misal `order-service` dan `auth-service`) harus memiliki user MongoDB terpisah, bukan berbagi satu akun `admin`.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Pertahanan berlapis antara isolasi jaringan, autentikasi internal cluster, dan kredensial per layanan adalah garis pertahanan dasar MongoDB.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

  <details>
  <summary><h3>B. Role-Based Access Control (RBAC) dan prinsip least privilege</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang peran (role) khusus berbasis prinsip hak istimewa minimal (least privilege) per basis data dan koleksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Built-in roles: `read`, `readWrite`, `dbAdmin`, `userAdminAnyDatabase`, `root`</li>
    <li>Membuat custom role dengan cakupan tepat ke satu koleksi dan aksi spesifik</li>
    <li>Pemisahan akun baca-saja untuk tim analitik/BI</li>
    <li>Larangan memberikan peran `readWriteAnyDatabase` atau `root` ke kode aplikasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>RBAC di MongoDB mengatur tindakan (`find`, `insert`, `update`, `remove`, `createIndex`, dll.) apa saja yang boleh dilakukan suatu user terhadap sumber daya tertentu (basis data atau koleksi spesifik).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prinsip least privilege mensyaratkan himpunan izin $I_{app}$ yang diberikan kepada akun aplikasi hanya berisi irisan minimum tindakan yang diperlukan di koleksi miliknya ($I_{app} = I_{required}$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk worker pembaca Change Streams, buat custom role yang hanya memiliki aksi `find` dan `changeStream` pada koleksi `pesanan` saja, tanpa izin `insert`, `update`, atau `remove` maupun akses ke koleksi `pengguna`.</p>
  <p>Latihan: Tuliskan perintah `db.createRole` dan `db.createUser` untuk akun `reporting_svc` yang hanya boleh melakukan `find` pada koleksi `ringkasan_harian` di basis data `analitik`.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Pembatasan RBAC hingga tingkat koleksi membatasi dampak kerusakan apabila kredensial satu layanan bocor.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

  <details>
  <summary><h3>C. Enkripsi saat transit (TLS) dan saat diam (Encryption at Rest)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonfigurasi enkripsi TLS 1.2/1.3 untuk lalu lintas jaringan dan memahami cara kerja Encryption at Rest pada WiredTiger.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konfigurasi `net.tls.mode: requireTLS` untuk mencegah penyadapan lalu lintas</li>
    <li>Perbedaan enkripsi level volume disk (EBS/LUKS) vs native WiredTiger Encryption at Rest</li>
    <li>Manajemen kunci KMS (AWS KMS, GCP KMS, KMIP, atau keyfile lokal)</li>
    <li>Overhead CPU enkripsi modern dengan akselerasi AES-NI</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>TLS mengenkripsi komunikasi antara driver aplikasi dan `mongod`/`mongos` serta antar-simpul cluster. Encryption at Rest mengamankan berkas data, indeks, dan journal di disk menggunakan kunci enkripsi AES-256 yang dikelola lewat KMS eksternal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dengan instruksi perangkat keras AES-NI pada CPU server modern, overhead enkripsi AES-256-CBC/GCM umumnya berada di bawah $3\%$–$5\%$ throughput CPU.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah fintech mewajibkan `tls.mode: requireTLS` di seluruh koneksi internal maupun aplikasi agar token sesi tidak pernah lewat plaintext, serta mengaktifkan enkripsi disk + KMS untuk melindungi snapshot backup dari pencurian fisik media.</p>
  <p>Latihan: Mengapa Encryption at Rest di disk saja tidak cukup melindungi data dari administrator basis data (DBA) yang memiliki akses shell ke database aktif?</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>TLS dan Encryption at Rest menutup kerentanan penyadapan jaringan dan kebocoran berkas disk maupun snapshot backup.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

  <details>
  <summary><h3>D. Client-Side Field Level Encryption (CSFLE) dan Queryable Encryption</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan enkripsi tingkat field di sisi klien (CSFLE) dan memahami Queryable Encryption untuk data sensitif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan enkripsi di server vs enkripsi sebelum data meninggalkan aplikasi (CSFLE)</li>
    <li>Algoritma deterministik (bisa dicari persamaan `=`) vs acak (keamanan tertinggi, tak bisa di-query)</li>
    <li>Kelebihan Queryable Encryption (MongoDB 7.0+) untuk kueri rentang dan kesamaan terenkripsi</li>
    <li>Dampak ukuran BSON dan manajemen Data Encryption Key (DEK)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>CSFLE mengenkripsi field sensitif tertentu (seperti NIK KTP, nomor rekening, nomor kartu) di dalam driver aplikasi *sebelum* dokumen BSON dikirim ke server MongoDB, sehingga DBA maupun administrator cloud tidak dapat membaca nilai aslinya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dalam CSFLE, field terenkripsi dengan algoritma deterministik menghasilkan ciphertext yang sama untuk plaintext yang sama (memungkinkan pencarian `$eq` dan indeks unik), sedangkan algoritma acak menghasilkan ciphertext berbeda tiap waktu sehingga tidak bisa dicari langsung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Aplikasi pinjaman daring mengenkripsi `nik_ktp` secara deterministik (agar tetap bisa mencari duplikat pendaftar via indeks) dan `foto_ktp_base64` secara acak memakai CSFLE. Dengan Queryable Encryption pada MongoDB 7.0+, pencarian kesamaan tetap menjaga kerahasiaan pola akses lebih kuat di server.</p>
  <p>Latihan: Pilih jenis enkripsi CSFLE (deterministik vs acak) untuk field `nomor_telepon` (dipakai untuk login) dan `catatan_medis` (hanya dibaca setelah dokumen diambil via `_id`), lalu jelaskan alasannya.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>CSFLE dan Queryable Encryption memberikan perlindungan kriptografis end-to-end bagi data pribadi paling sensitif tanpa mengorbankan seluruh kemampuan kueri.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

  <details>
  <summary><h3>E. Audit logging dan kepatuhan perlindungan data pribadi di Indonesia</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang pencatatan jejak audit dan retensi data yang selaras dengan UU Pelindungan Data Pribadi (UU PDP) di Indonesia.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencatatan event autentikasi, perubahan RBAC, dan akses koleksi sensitif di audit log</li>
    <li>Prinsip UU No. 27 Tahun 2022 tentang Pelindungan Data Pribadi (UU PDP): hak penghapusan & minimalisasi data</li>
    <li>Implementasi penghapusan/anonimisasi data pengguna pada dokumen dan arsip backup</li>
    <li>Pemisahan data identitas pribadi (PII) dari data analitik untuk mempermudah kepatuhan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>UU No. 27 Tahun 2022 (UU PDP) di Indonesia mewajibkan pengendali data melindungi keamanan data pribadi, mencatat aktivitas pemrosesan, serta memenuhi hak subjek data untuk meminta penghapusan atau pembaruan data.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Strategi arsitektur yang bersih memisahkan data PII ke koleksi `identitas_pengguna` (ber-CSFLE & TTL/penghapusan terpusat) dan hanya merujuk `user_uuid` pseudonim pada koleksi log/analitik berumur panjang, sehingga penghapusan 1 dokumen PII langsung memutus keterkaitan jutaan baris log.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat pengguna meminta penghapusan akun sesuai hak UU PDP, layanan menghapus atau menganonimkan dokumen di `identitas_pengguna` dan menghancurkan DEK CSFLE milik pengguna tersebut (crypto-shredding), membuat seluruh jejak terenkripsinya di snapshot backup lama otomatis tidak terbaca selamanya.</p>
  <p>Latihan: Jelaskan konsep crypto-shredding menggunakan CSFLE dan mengapa teknik ini sangat efektif mengatasi masalah data pengguna yang masih tertinggal di backup snapshot lama.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan pemisahan koleksi PII, crypto-shredding CSFLE, dan jejak audit menjadikan kepatuhan UU PDP praktis secara teknis.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

</details>

<details>
<summary><h2>Bab 19: Operasi Produksi, Pencadangan, dan Pemulihan Bencana</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas strategi backup dan Point-in-Time Recovery, pemantauan kesehatan cluster, perawatan kapasitas, rolling upgrade, dan uji failover.</p>

  <details>
  <summary><h3>A. Strategi backup: mongodump, snapshot filesystem, dan Point-in-Time Recovery</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih metode pencadangan sesuai ukuran dataset dan mengimplementasikan Point-in-Time Recovery (PITR) berbasis oplog.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kapan `mongodump` / `mongorestore` memadai (<50–100 GB) vs snapshot LVM/EBS untuk skala besar</li>
    <li>Syarat konsistensi snapshot filesystem: WiredTiger journal dan data pada volume yang sama (atau `fsyncLock`)</li>
    <li>Mekanisme PITR: snapshot periodik + pengarsipan kontinu oplog</li>
    <li>Koordinasi backup konsisten pada sharded cluster</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>`mongodump` membaca dokumen melalui `mongod` dan membuang cache aktif sehingga lambat untuk dataset ratusan gigabyte. Snapshot tingkat blok/filesystem menyalin blok disk secara instan dan memulihkan dataset terabyte dalam hitungan menit (Bradshaw, Brazil, & Chodorow, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dengan PITR, Recovery Point Objective (RPO) mendekati beberapa detik ($\le$ interval unggah arsip oplog), jauh lebih baik daripada backup harian dengan RPO $24$ jam.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sistem 1,5 TB, tim mengambil snapshot EBS setiap 6 jam dari node Secondary Hidden dan mengarsipkan oplog tiap menit ke object storage. Ketika terjadi bug penghapusan tak sengaja pada pukul 14:22, tim memulihkan snapshot pukul 12:00 ke cluster staging lalu memutar oplog hingga pukul 14:21:55.</p>
  <p>Latihan: Jelaskan mengapa menjalankan `mongodump` pada cluster 2 TB di node Primary dapat merusak performa aplikasi yang sedang berjalan.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Snapshot volume ditambah arsip oplog menghadirkan pemulihan ke titik waktu tertentu (PITR) dengan RPO dan RTO minimal.</p>
  <p>Sumber: Bradshaw et al. (2019); MongoDB Docs.</p>
  </details>

  <details>
  <summary><h3>B. Pemantauan kesehatan cluster dengan mongostat, mongotop, dan profiler</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan alat pemantauan bawaan dan Database Profiler untuk menemukan kueri lambat dan kemacetan sumber daya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membaca metrik real-time `mongostat`: `insert/query/update/delete`, `dirty%`, `used%`, `qr|qw` (antrean)</li>
    <li>Mengidentifikasi koleksi tersibuk dengan `mongotop`</li>
    <li>Mengonfigurasi Database Profiler (`level: 1` dengan `slowms: 100`) untuk menangkap kueri lambat</li>
    <li>Mengenali pola `COLLSCAN` dan antrean kunci/tiket WiredTiger</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>`mongostat` menampilkan ringkasan laju operasi per detik, pemakaian cache WiredTiger, dan panjang antrean baca/tulis (`qr|qw`). Database Profiler merekam kueri yang melampaui ambang `slowms` (default 100 ms) ke koleksi capped `system.profile`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada `mongostat`, nilai `qr|qw` yang konsisten di atas `0|0` (misal `45|12`) bersamaan dengan `dirty%` mendekati `20%` menandakan server kewalahan melayani I/O tulis atau terjebak kueri tanpa indeks.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat latensi API melonjak pukul 10:00, tim memeriksa `db.system.profile.find({ millis: { $gt: 200 } }).sort({ ts: -1 }).limit(5)` dan menemukan sebuah endpoint baru mengirim filter tanpa indeks (`planSummary: "COLLSCAN"`) pada koleksi 8 juta dokumen.</p>
  <p>Latihan: Apa perbedaan antara profiler `level: 0`, `level: 1`, dan `level: 2`, serta mengapa `level: 2` berbahaya diaktifkan permanen pada cluster sibuk?</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Kombinasi `mongostat` untuk gambaran makro dan `system.profile` untuk detail mikro mempercepat diagnosis insiden produksi.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

  <details>
  <summary><h3>C. Manajemen kapasitas, indeks tak terpakai, dan defragmentasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengelola ruang disk yang tertahan pasca-penghapusan massal melalui `compact` atau resync bergilir.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa WiredTiger tidak otomatis mengecilkan ukuran file `.wt` di OS setelah `deleteMany`</li>
    <li>Penggunaan ulang ruang kosong (freelist) untuk dokumen baru</li>
    <li>Menjalankan `db.runCommand({ compact: "koleksi" })` secara bergilir (Secondary dulu)</li>
    <li>Pembersihan indeks duplikat atau redundan (misal `{ a: 1 }` saat sudah ada `{ a: 1, b: 1 }`)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika banyak dokumen dihapus, WiredTiger menandai halaman kosong di dalam berkas `.wt` untuk dipakai ulang oleh penyisipan baru, namun tidak serta-menerus mengembalikan ruang disk tersebut ke sistem operasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika ukuran logis data ($S_{data}$) jauh lebih kecil dari ukuran alokasi berkas di disk ($S_{file}$, misalnya $S_{file} > 2 \cdot S_{data}$ setelah penghapusan massal arsip), pemadatan (`compact`) atau initial sync ulang pada Secondary dapat merebut kembali ruang disk.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Setelah mengarsipkan dan menghapus 600 GB data lama, ukuran disk tetap 900 GB. Tim menjalankan `compact` pada masing-masing Secondary terlebih dahulu, lalu men-stepDown Primary dan menjalankan `compact` pada mantan Primary, berhasil menghemat 550 GB ruang disk tanpa downtime.</p>
  <p>Latihan: Mengapa indeks `{ user_id: 1 }` dianggap redundan dan aman dihapus jika koleksi sudah memiliki indeks `{ user_id: 1, created_at: -1 }`?</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Pemeliharaan bergilir dari Secondary ke Primary menjaga ketersediaan layanan sambil merapikan ruang penyimpanan dan indeks.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

  <details>
  <summary><h3>D. Prosedur upgrade versi mayor tanpa downtime (rolling upgrade)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merencanakan dan mengeksekusi peningkatan versi mayor MongoDB secara bergilir pada replica set maupun sharded cluster.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan wajib upgrade berurutan satu versi mayor per langkah (misal 5.0 -> 6.0 -> 7.0)</li>
    <li>Peran `featureCompatibilityVersion` (fCV) untuk memungkinkan downgrade aman</li>
    <li>Urutan rolling upgrade: Secondary terlebih dahulu -> `rs.stepDown()` -> mantan Primary</li>
    <li>Urutan pada sharded cluster: matikan balancer -> CSRS -> shard -> `mongos`</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>MongoDB tidak mendukung lompatan upgrade lintas beberapa versi mayor sekaligus; peningkatan harus dilakukan bertahap satu versi mayor per siklus. Parameter `featureCompatibilityVersion` (fCV) mengontrol aktivasi fitur penyimpanan versi baru.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selama masa uji kestabilan pasca-upgrade biner ke versi $V+1$, pertahankan `fCV` pada versi $V$ terlebih dahulu; hanya naikkan `setFeatureCompatibilityVersion` ke $V+1$ setelah yakin tidak perlu rollback.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat upgrade replica set 3 simpul dari MongoDB 6.0 ke 7.0, tim memperbarui biner Secondary 1 dan 2 terlebih dahulu. Setelah keduanya kembali `SECONDARY`, tim menjalankan `rs.stepDown(60)` pada Primary, memperbarui mantan Primary, lalu memantau selama 48 jam sebelum menyetel `fCV = "7.0"`.</p>
  <p>Latihan: Susun urutan komponen yang benar saat melakukan rolling upgrade pada sebuah sharded cluster agar tidak terjadi ketidakcocokan protokol.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Rolling upgrade berbasis Secondary-pertama dan penahanan `fCV` menjaga layanan tetap online 100% selama pembaruan mesin basis data.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

  <details>
  <summary><h3>E. Pengujian failover dan simulasi pemulihan bencana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang latihan chaos engineering sederhana (`rs.stepDown()`, simulasi putus node) untuk memverifikasi kesiapan aplikasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menguji perilaku connection pool driver saat `rs.stepDown()` terjadi</li>
    <li>Memastikan opsi `retryWrites=true` dan `retryReads=true` aktif pada URI koneksi</li>
    <li>Mengukur waktu pemulihan aktual (RTO) aplikasi di staging</li>
    <li>Checklist kesiapan produksi sebelum peluncuran</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketahanan replica set di atas kertas tidak menjamin aplikasi tahan failover jika kode driver tidak dikonfigurasi dengan `retryWrites=true` dan `retryReads=true` atau tidak menangani error transien.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Target waktu pemulihan otomatis (RTO) failover replica set standar berada di kisaran $10$–$15$ detik (sesuai `electionTimeoutMillis = 10` detik plus waktu reconnect driver).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam uji failover terjadwal di staging dengan menjalankan `rs.stepDown(60)`, tim mendapati aplikasi sempat mengembalikan HTTP 500 selama 25 detik karena `serverSelectionTimeoutMS` disetel default 30 detik dan `retryWrites` belum aktif. Mengaktifkan `retryWrites=true` menurunkan error pengguna ke hampir nol.</p>
  <p>Latihan: Jelaskan fungsi parameter URI `retryWrites=true` dan `serverSelectionTimeoutMS` saat Primary mendadak mati di tengah lonjakan trafik.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Latihan failover berkala membuktikan ketahanan seluruh tumpukan, dari driver aplikasi hingga topologi MongoDB, sebelum gangguan nyata terjadi.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

</details>

<details>
<summary><h2>Bab 20: Studi Kasus Terpadu: Arsitektur MongoDB di Startup Indonesia</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini menyatukan seluruh konsep buku ke dalam studi kasus end-to-end startup e-commerce, logistik, dan analitik real-time di Indonesia.</p>

  <details>
  <summary><h3>A. Perancangan skema dan sharding platform e-commerce multi-tenant</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang skema koleksi inti marketplace multi-tenant beserta pemilihan shard key yang skalabel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemodelan koleksi `toko`, `produk` (Attribute Pattern), dan `pesanan` (snapshot item)</li>
    <li>Pemilihan shard key `{ toko_id: "hashed", created_at: 1 }` untuk beban multi-tenant</li>
    <li>Isolasi kueri per toko agar selalu berstatus targeted query</li>
    <li>Validasi `$jsonSchema` untuk konsistensi mata uang IDR dan status pesanan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Platform e-commerce multi-tenant di Indonesia melayani ratusan ribu toko UMKM sekaligus beberapa merek besar dengan ribuan transaksi per menit, menuntut keseimbangan antara isolasi tenant dan pencegahan hot shard.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dengan compound shard key `{ toko_id: "hashed", created_at: 1 }`, seluruh toko tersebar seragam ke $K$ shard, sementara toko raksasa masih dapat dipecah lebih lanjut berdasarkan rentang `created_at` agar tidak membentuk jumbo chunk.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Koleksi `produk` menerapkan Attribute Pattern (`atribut: [{k, v}]`) dengan indeks `{ toko_id: 1, "atribut.k": 1, "atribut.v": 1 }`, sedangkan `pesanan` menyematkan snapshot harga dan nama item saat checkout dalam satu dokumen ber-`_id` dan `kode_invoice` unik.</p>
  <p>Latihan: Jelaskan mengapa `toko_id` saja tanpa `created_at` berisiko menciptakan jumbo chunk jika ada satu toko raksasa yang memiliki 20 juta transaksi.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Integrasi pola skema dokumen dan compound hashed shard key menopang pertumbuhan marketplace dari ribuan hingga ratusan juta dokumen.</p>
  <p>Sumber: Bradshaw et al. (2019); MongoDB Docs.</p>
  </details>

  <details>
  <summary><h3>B. Katalog produk, inventori atomik, dan checkout konsisten</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengimplementasikan alur pengurangan stok dan pembuatan pesanan yang bebas overselling saat flash sale.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola kondisional atomik `findOneAndUpdate({ _id, stok: { $gte: qty } }, { $inc: { stok: -qty } })`</li>
    <li>Kombinasi transaksi multi-dokumen untuk checkout banyak toko sekaligus</li>
    <li>Pemilihan `writeConcern: "majority", j: true` pada mutasi saldo & stok</li>
    <li>Menghindari hot document pada SKU flash sale dengan pola split-counter atau antrean</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat kampanye flash sale (misal Harbolnas 12.12), ribuan pembeli menyerbu satu SKU terbatas secara serentak, menguji ketahanan kontrol konkurensi atomik dan MVCC.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika transaksi multi-item membutuhkan penyesuaian stok lintas $m$ dokumen produk ditambah 1 dokumen pesanan, bungkus dalam `withTransaction` dengan `readConcern: "snapshot"` dan `writeConcern: "majority"` berbatas durasi $< 500$ ms.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 100 unit ponsel promo yang diperebutkan 20.000 request/detik, aplikasi terlebih dahulu menyaring dengan rate-limiter/Redis (Buku 08) sebelum mengeksekusi update stok atomik bersyarat `$gte` di MongoDB, menjaga stok tidak pernah bernilai negatif.</p>
  <p>Latihan: Tuliskan logika kompensasi (rollback stok) jika pembayaran via gateway eksternal gagal setelah reservasi stok atomik dilakukan sebelum panggilan HTTP.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan atomisitas kondisional atau transaksi singkat dengan perlindungan trafik awal mencegah overselling tanpa mengorbankan integritas data.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

  <details>
  <summary><h3>C. Pelacakan armada dan kueri geospasial layanan logistik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggabungkan indeks `2dsphere` untuk pencarian kurir terdekat dan Time Series Collection untuk jejak historis rute.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Koleksi `kurir_aktif` berindeks `{ status: 1, kota: 1, lokasi: "2dsphere" }` untuk lokasi terkini</li>
    <li>Koleksi Time Series `riwayat_lokasi_kurir` untuk jejak GPS historis</li>
    <li>Kueri `$geoNear` mencari 10 kurir terdekat dalam radius 3 km</li>
    <li>Retensi otomatis riwayat GPS 90 hari memakai `expireAfterSeconds`</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Layanan logistik memisahkan state terkini (1 dokumen per kurir yang selalu di-update posisi GeoJSON-nya) dari riwayat pergerakan (Time Series Collection yang hanya di-insert).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk 50.000 kurir aktif, koleksi `kurir_aktif` hanya berukuran ~25 MB dan seluruh indeks `2dsphere`-nya muat di RAM, sedangkan `riwayat_lokasi_kurir` menampung miliaran titik GPS historis secara terkompresi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ketika pelanggan memesan pengiriman instan di Surabaya, sistem menjalankan `$geoNear` pada `kurir_aktif` dengan `query: { status: "tersedia", kota: "Surabaya" }` dan `maxDistance: 3000`, menemukan kandidat terdekat dalam ~2 ms, sementara koordinat baru dikirim tiap 10 detik ke koleksi Time Series.</p>
  <p>Latihan: Hitung jumlah dokumen di `kurir_aktif` vs perkiraan jumlah titik di `riwayat_lokasi_kurir` per hari untuk 20.000 kurir yang aktif 8 jam/hari dengan interval kirim GPS 15 detik.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Pemisahan koleksi state terkini (`2dsphere`) dan koleksi historis (Time Series) memberi latensi dispatch milidetik sekaligus arsip rute berbiaya rendah.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

  <details>
  <summary><h3>D. Pipeline analitik transaksi real-time untuk deteksi anomali</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkai Change Streams, Aggregation Pipeline, dan `$merge` untuk memantau transaksi mencurigakan dan metrik bisnis secara real-time.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Change Streams menangkap event transaksi baru berstatus `lunas`</li>
    <li>Agregasi `$setWindowFields` atau jendela waktu 1 jam menghitung frekuensi transaksi per akun</li>
    <li>Materialisasi metrik dasbor per jam lewat `$merge` ke koleksi ringkasan</li>
    <li>Sinergi dengan layanan pencarian atau graf (Buku 10 & 11) bila diperlukan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Deteksi anomali dan pemantauan metrik operasional menggabungkan aliran event Change Streams dengan komputasi agregasi bertahap tanpa mengganggu jalur transaksi utama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Menjalankan pipeline deteksi anomali pada Secondary dengan `readPreference: "secondaryPreferred"` memastikan lonjakan kueri analitik tidak bersaing memperebutkan CPU Primary.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Setiap kali pembayaran sukses masuk via Change Streams, worker mengecek jumlah transaksi akun tersebut dalam 10 menit terakhir memakai indeks `{ akun_id: 1, waktu: -1 }`. Di sisi lain, job terjadwal tiap 15 menit menjalankan `$match` + `$group` + `$merge` untuk memperbarui grafik omzet real-time seluruh merchant.</p>
  <p>Latihan: Rancang tahap pipeline agregasi yang menghitung total nilai transaksi dan jumlah transaksi unik per `akun_id` dalam jendela 1 jam terakhir untuk menandai akun dengan $\ge 10$ transaksi bernilai total $> \text{Rp}20.000.000$.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Arsitektur analitik bertingkat di atas replica set memisahkan beban OLTP dari beban pelaporan.</p>
  <p>Sumber: Bradshaw et al. (2019); MongoDB Docs.</p>
  </details>

  <details>
  <summary><h3>E. Evaluasi biaya infrastruktur, migrasi bertahap, dan daftar periksa produksi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun rencana kapasitas biaya infrastruktur, langkah migrasi bertahap dari sistem lama, dan daftar periksa kesiapan produksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Estimasi ukuran instance RAM/IOPS berbasis working set dan jendela oplog</li>
    <li>Strategi migrasi bertahap: dual-write terkendali / CDC -> verifikasi paritas -> cutover baca</li>
    <li>Daftar periksa produksi: ESR index, `w:"majority"`, `retryWrites=true`, RBAC, TLS, PITR, alert cache</li>
    <li>Peta lanjutan ke Buku 08 (Redis), Buku 09 (Cassandra), Buku 10 (Neo4j), Buku 11 (Elasticsearch), dan Buku 12 (Vector DB)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keberhasilan implementasi MongoDB di produksi tidak hanya ditentukan oleh kebenaran kode kueri, melainkan oleh disiplin kapasitas, kejelasan jalur migrasi, dan pengujian operasional sebelum trafik penuh masuk.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Anggaran infrastruktur sehat mengalokasikan kapasitas RAM minimal $2{,}5(W_{idx} + W_{data}) + 1\text{ GB}$, jendela oplog $\ge 24$ jam pada laju tulis puncak, dan ruang disk kosong minimal $30\%$ untuk pertumbuhan serta operasi `compact`/indeks.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah startup migrasi dari basis data lama menerapkan 4 fase: (1) ekspor historis + sinkronisasi CDC awal, (2) validasi kecocokan jumlah dokumen dan checksum nominal selama 7 hari, (3) pengalihan trafik baca secara bertahap (canary 10% -> 50% -> 100%), dan (4) cutover tulis penuh dengan rencana rollback siap pakai.</p>
  <p>Latihan: Susun daftar periksa (checklist) 8 poin verifikasi wajib sebelum tim Anda mengalihkan 100% trafik produksi ke cluster MongoDB baru.</p>

  <h4>Batas Cakupan</h4>
  <p>MongoDB (Buku 07); di luar Buku 01-06 &amp; 08-12.</p>

  <h4>Keterkaitan</h4>
  <p>Dengan fondasi BSON, pemodelan agregat, indeks ESR, WiredTiger, replica set, sharding, dan keamanan terpadu, sistem MongoDB siap menopang pertumbuhan skala startup hingga enterprise.</p>
  <p>Sumber: MongoDB Docs; Bradshaw et al. (2019).</p>
  </details>

</details>

<h2>Daftar Pustaka Utama</h2>

<ul>
  <li>Bradshaw, S., Brazil, E., &amp; Chodorow, K. (2019). <em>MongoDB: The Definitive Guide</em> (3rd ed.). O'Reilly Media.</li>
  <li>Kleppmann, M. (2017). <em>Designing Data-Intensive Applications: The Big Ideas Behind Reliable, Scalable, and Maintainable Systems</em>. O'Reilly Media.</li>
  <li>Sadalage, P. J., &amp; Fowler, M. (2012). <em>NoSQL Distilled: A Brief Guide to the Emerging World of Polyglot Persistence</em>. Addison-Wesley.</li>
  <li>MongoDB, Inc. (2024). <em>MongoDB Database Manual</em> (Aggregation Pipeline, Indexes, Replication, Sharding, WiredTiger, Security). <a href="https://www.mongodb.com/docs/manual/">https://www.mongodb.com/docs/manual/</a></li>
</ul>
