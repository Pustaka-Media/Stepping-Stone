<h1>Membaca Kode: Simbol ISO 1219 dan Diagram Rangkaian Daya Fluida</h1>

<h2>Daftar Bab Buku 02</h2>

<p><strong>Batas Cakupan:</strong> Visualisasi rangkaian daya fluida menurut ISO 1219-1:2012 (+Amd 1:2016) untuk simbol grafis komponen dan ISO 1219-2:2012 untuk aturan penyusunan diagram rangkaian; identifikasi port pneumatik (ISO 5599-1:2001 dan ISO 11727: angka 1, 2, 3, 4, 5, 12, 14) serta konvensi port hidrolik (ISO 9461: huruf P, T, A, B, X, Y, L, S, M) dan penandaan operator katup; simbol pompa, kompresor, motor, silinder, katup arah (rasio n/m dan posisi tengah 4/3), katup tekanan, katup satu arah/logika, katup aliran, pengkondisi fluida (filter, pemisah air, cooler/heater, unit FRL), reservoir, akumulator, dan alat ukur; tata letak skema multi-halaman, referensi silang, serta latihan pembacaan dan rekonstruksi skema pneumatik dan hidrolik pabrik aktual. Buku ini TIDAK membahas perancangan rangkaian spesifik (milik Buku 08 dan Buku 10 pada rumpun yang sama), tidak membahas simbol kelistrikan IEC 60617 dan diagram tangga PLC (milik rumpun Teori Sistem Kendali serta rumpun PLC, SCADA, dan Otomasi Pabrik), dan tidak membahas gambar kerja mekanik serta toleransi dimensi (milik rumpun Gambar Teknik, CAD, dan Simulasi).</p>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li><strong>ISO 1219-1:2012 (+Amd 1:2016).</strong> <em>Fluid power systems and components — Graphical symbols and circuit diagrams — Part 1: Graphical symbols for conventional use and data-processing applications.</em> Geneva: International Organization for Standardization.</li>
  <li><strong>ISO 1219-2:2012.</strong> <em>Fluid power systems and components — Graphical symbols and circuit diagrams — Part 2: Circuit diagrams.</em> Geneva: International Organization for Standardization.</li>
  <li><strong>ISO 5599-1:2001 &amp; ISO 11727.</strong> <em>Pneumatic fluid power — Five-port directional control valves / Identification of ports and control mechanisms.</em> Geneva: International Organization for Standardization.</li>
  <li><strong>ISO 9461.</strong> <em>Hydraulic fluid power — Identification of valve ports, subplates, control devices and solenoids.</em> Geneva: International Organization for Standardization.</li>
  <li><strong>ISO 4413:2010.</strong> <em>Hydraulic fluid power — General rules and safety requirements for systems and their components.</em> Geneva: International Organization for Standardization.</li>
  <li><strong>Esposito, A. (2014).</strong> <em>Fluid Power with Applications</em> (Edisi ke-7). Harlow: Pearson Education.</li>
</ul>

<details>
<summary><h2>Bab 1: Kedudukan Simbol Daya Fluida dan Arsitektur Standar ISO 1219</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka memetakan fungsi bahasa grafis daya fluida, perbedaan ISO 1219-1 dan ISO 1219-2, serta batas buku terhadap gambar mekanik dan diagram listrik.</p>
  <details>
  <summary><h3>A. Bahasa grafis universal pada sistem hidrolik dan pneumatik</h3></summary>
  <p><strong>Catatan:</strong> Mengapa insinyur menggambar simbol fungsional, bukan bentuk fisik komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan alasan penggunaan simbol grafis abstrak pada diagram rangkaian daya fluida dibanding gambar potongan mekanik.</p>
  <h4>Poin bahasan</h4><p>Simbol mewakili fungsi bukan ukuran fisik atau posisi pemasangan; komunikasi lintas negara tanpa hambatan bahasa; hubungan antara diagram skematik dan daftar komponen (BOM).</p>
  <h4>Definisi &amp; notasi</h4><p>Simbol grafis daya fluida adalah representasi visual abstrak yang menyatakan fungsi aliran, tekanan, atau konversi energi sebuah komponen tanpa menyatakan dimensi luar maupun konstruksi internal detailnya. (Rujukan: ISO 1219-1:2012, Bagian 1.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur identifikasi awal diagram: (1) periksa blok judul untuk nomor standar rujukan; (2) pisahkan blok sumber energi, katup pengendali, dan aktuator; (3) cocokkan kode item terhadap daftar komponen.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah silinder berdiameter lubang 40 mm dan silinder 160 mm sama-sama digambar dengan simbol persegi panjang berpiston identik; ukuran sebenarnya hanya ditulis pada kode komponen seperti 1A1 di daftar material. Latihan: Standar ISO mana yang mengatur aturan kode identifikasi komponen dan referensi silang halaman pada skema pabrik? (Jawaban: ISO 1219-2:2012.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tata letak kabel listrik, diagram tangga PLC, maupun toleransi ukuran permesinan pada gambar kerja.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan pembacaan simbol dasar pada Bab 2 dan terhubung ke prinsip hukum Pascal pada Buku 01.</p>
  <h4>Kesalahan umum</h4><p>Mengira ukuran simbol di kertas sebanding dengan diameter fisik komponen atau menganggap letak simbol mencerminkan lokasi pemasangan nyata di mesin.</p>
  </details>
  <details>
  <summary><h3>B. Struktur ISO 1219-1:2012 dan amandemen 2016</h3></summary>
  <p><strong>Catatan:</strong> Cakupan bagian pertama standar yang mengatur kamus simbol grafis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan struktur pembagian simbol komponen dan aturan warna/arsir dasar pada ISO 1219-1:2012 beserta amandemen 2016.</p>
  <h4>Poin bahasan</h4><p>Evolusi dari edisi 2006 ke edisi 2012 (+Amd 1:2016); pengelompokan simbol pompa, motor, silinder, katup, dan aksesori; simbol konvensional versus penggunaan pemrosesan data (CAD).</p>
  <h4>Definisi &amp; notasi</h4><p>ISO 1219-1:2012 (+Amd 1:2016) adalah standar internasional yang menetapkan simbol grafis untuk komponen dan elemen fungsional dalam sistem daya fluida hidrolik maupun pneumatik. (Rujukan: ISO 1219-1:2012+Amd 1:2016.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah memeriksa kepatuhan simbol: (1) pastikan garis batas simbol seragam; (2) cek orientasi panah dan segitiga energi; (3) verifikasi apakah notasi mengikuti revisi 2012+Amd 1 atau edisi lama 2006.</p>
  <h4>Contoh &amp; latihan</h4><p>Diagram pabrik buatan 2008 masih memakai simbol filter sederhana persegi belah ketupat tanpa kode panah drainase tambahan, sedangkan revisi ISO 1219-1:2012 memperjelas penandaan elemen pemisah air dan indikator penyumbatan. Latihan: Standar ISO mana yang mengatur aturan kode identifikasi komponen dan referensi silang halaman pada skema pabrik? (Jawaban: ISO 1219-2:2012.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membandingkan setiap klausul hak cipta ISO ataupun membahas standar nasional non-ISO secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Mendukung Bab 2.B tentang konvensi garis serta Bab 15–16 tentang penomoran dan tata letak dokumen ISO 1219-2.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa perbedaan kecil garis pada edisi lama berarti kerusakan komponen, padahal hanya perbedaan revisi standar.</p>
  </details>
  <details>
  <summary><h3>C. Struktur ISO 1219-2:2012 untuk diagram rangkaian</h3></summary>
  <p><strong>Catatan:</strong> Aturan menyusun simbol-simbol tunggal menjadi satu skema terbaca.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan peran ISO 1219-1 sebagai kamus kata dan ISO 1219-2 sebagai tata bahasa penyusunan diagram rangkaian daya fluida.</p>
  <h4>Poin bahasan</h4><p>Tata letak kiri-ke-kanan atau bawah-ke-atas; aturan penomoran sirkuit dan kode identifikasi komponen; blok judul, referensi silang antarlembar, dan tabel keadaan.</p>
  <h4>Definisi &amp; notasi</h4><p>ISO 1219-2:2012 menetapkan aturan penyusunan diagram rangkaian daya fluida lengkap, termasuk penataan elemen, kode identifikasi komponen, dan penulisan informasi pendukung. (Rujukan: ISO 1219-2:2012.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemeriksaan kualitas skema ISO 1219-2: (1) cek aliran energi utama dari bawah (unit daya) ke atas (aktuator); (2) pastikan setiap komponen punya kode unik; (3) cek blok referensi silang bila jalur melompat halaman.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mesin press dua silinder, unit pompa diberi kode 0Z1 di bagian kiri bawah, katup arah utama 1V1 berada di tengah, dan silinder kerja 1A1 ditempatkan paling atas dengan garis kerja lurus memanjang. Latihan: Standar ISO mana yang mengatur aturan kode identifikasi komponen dan referensi silang halaman pada skema pabrik? (Jawaban: ISO 1219-2:2012.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan urutan kendali atau pemilihan komponen (ranah Buku 08 dan Buku 10).</p>
  <h4>Keterkaitan</h4><p>Diterapkan secara rinci pada Bab 16 tentang aturan tata letak skema pabrik dan Bab 17 tentang referensi silang.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan kamus simbol (Bagian 1) dengan aturan tata letak dan kode identifikasi rangkaian (Bagian 2).</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan sistem simbol hidrolik versus pneumatik</h3></summary>
  <p><strong>Catatan:</strong> Tanda visual pembeda tercepat antara cairan bertekanan dan udara bertekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi secara cepat apakah sebuah skema menggambarkan sirkuit hidrolik atau pneumatik dari simbol energi dan jalur pembuangan.</p>
  <h4>Poin bahasan</h4><p>Segitiga hitam terisi penuh (hidrolik) melawan segitiga putih kosong (pneumatik); jalur balik ke tangki/reservoir tertutup versus pembuangan ke atmosfer terbuka.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam ISO 1219-1, segitiga terisi penuh (solid) menandakan energi fluida cair (hidrolik), sedangkan segitiga kosong (outline) menandakan energi fluida gas/udara bertekanan (pneumatik). (Rujukan: ISO 1219-1:2012; Esposito, 2014, Bab 3.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan identifikasi cepat 3 langkah: (1) lihat segitiga pada pompa/kompresor dan operator katup; (2) periksa ujung port pembuangan (T ke tangki atau segitiga ke udara bebas); (3) periksa satuan tekanan khas pada tabel data.</p>
  <h4>Contoh &amp; latihan</h4><p>Skema penjepit benda kerja pneumatik menampilkan segitiga putih di suplai 6 bar dan port 3 serta 5 bermuara ke simbol segitiga terbalik terbuka (atmosfer), sementara dongkrak hidrolik memakai segitiga hitam 160 bar dengan garis balik ke simbol tangki huruf U. Latihan: Standar ISO mana yang mengatur aturan kode identifikasi komponen dan referensi silang halaman pada skema pabrik? (Jawaban: ISO 1219-2:2012.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sifat fisis kompresibilitas udara maupun viskositas oli (ranah Buku 01 dan Buku 07).</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat wajib sebelum membaca simbol pompa/kompresor (Bab 3) dan penomoran port (Bab 13–14).</p>
  <h4>Kesalahan umum</h4><p>Membaca segitiga putih kosong sebagai komponen yang rusak atau tidak terhubung padahal menandakan fluida gas.</p>
  </details>
  <details>
  <summary><h3>E. Batas cakupan terhadap gambar mekanik dan diagram listrik</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan tugas diagram daya fluida dari dokumen teknik lain di pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan dokumen teknik yang tepat ketika informasi ukuran fisik, pemasangan baut, atau logika PLC dibutuhkan.</p>
  <h4>Poin bahasan</h4><p>Gambar kerja CAD/ISO 128 untuk dimensi dan toleransi; diagram kelistrikan IEC 60617 dan diagram tangga PLC untuk kontrol elektrik; batas integrasi kode solenoid pada batas antar-dokumen.</p>
  <h4>Definisi &amp; notasi</h4><p>Antarmuka elektro-fluida pada diagram daya fluida dibatasi hanya sampai simbol aktuasi solenoid dan penandaan kode koil (misalnya 1Y1) yang merujuk ke diagram kelistrikan terpisah. (Rujukan: ISO 1219-2:2012; IEC 60617.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur lintas dokumen: (1) catat kode koil solenoid dari diagram ISO 1219 (contoh: 1Y2); (2) buka diagram rangkaian listrik IEC; (3) lacak relay atau keluaran PLC yang memberi tegangan ke 1Y2.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat silinder penjepit 2A1 gagal maju, teknisi membaca koil 2Y1 pada skema hidrolik, lalu berpindah ke diagram kelistrikan IEC untuk mengecek apakah modul keluaran Q0.3 mengirim 24 V DC ke 2Y1. Latihan: Standar ISO mana yang mengatur aturan kode identifikasi komponen dan referensi silang halaman pada skema pabrik? (Jawaban: ISO 1219-2:2012.)</p>
  <h4>Batas Cakupan</h4><p>Tidak mengajarkan pembacaan simbol kelistrikan IEC 60617, pemrograman PLC, maupun gambar teknik CAD.</p>
  <h4>Keterkaitan</h4><p>Mengikat batas disiplin terhadap rumpun Teori Sistem Kendali, PLC/SCADA, dan Gambar Teknik CAD.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan informasi tegangan listrik, nomor kabel terminal, atau ulir baut dudukan tercantum di dalam simbol katup ISO 1219.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Geometri Dasar, Garis, dan Kotak Fungsional pada ISO 1219-1</h2></summary>
<p><strong>Catatan:</strong> Membahas elemen pembentuk terkecil simbol—garis, lingkaran, persegi, segitiga, dan panah—sebagai fondasi membaca simbol majemuk.</p>
  <details>
  <summary><h3>A. Arti bentuk geometris primer: lingkaran, persegi, belah ketupat, dan setengah lingkaran</h3></summary>
  <p><strong>Catatan:</strong> Empat bentuk inti pembentuk hampir seluruh komponen daya fluida.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan fungsi utama suatu komponen hanya dari bentuk dasar luarnya sebelum melihat detail panah di dalamnya.</p>
  <h4>Poin bahasan</h4><p>Lingkaran penuh (energi putar: pompa/motor/manometer); persegi panjang (silinder/katup/penutup); belah ketupat (pengkondisi fluida: filter/pendingin/pemanas); setengah lingkaran (penggerak semi-rotari).</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk geometris dasar ISO 1219-1 memetakan kelas energi komponen: lingkaran untuk mesin putar atau alat ukur, persegi untuk elemen linier atau posisi katup, dan belah ketupat diputar 45 derajat untuk unit pengkondisian fluida. (Rujukan: ISO 1219-1:2012.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah dekode bentuk luar: (1) identifikasi kontur utama; (2) periksa proporsi diameter lingkaran (besar = pompa/motor, kecil = alat ukur/poros); (3) periksa keberadaan garis pembagi internal.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu lembar diagram berisi 1 lingkaran besar dengan dua garis poros (motor hidrolik), 1 lingkaran kecil bertanda garis miring (pengukur tekanan/manometer), dan 1 belah ketupat bergaris putus-putus vertikal (filter oli). Latihan: Pada persimpangan dua garis tegak lurus bertanda X tanpa titik hitam, apakah kedua jalur fluida terhubung secara fisik? (Jawaban: tidak terhubung, hanya melintas berpotongan.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aturan pembuatan blok CAD maupun ketebalan pena gambar mekanik.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung untuk menyusun simbol pompa/motor (Bab 3), silinder (Bab 4), dan pengkondisi fluida (Bab 11).</p>
  <h4>Kesalahan umum</h4><p>Mengira belah ketupat adalah katup pengatur tekanan atau menyamakan ukuran lingkaran pompa dengan lingkaran manometer.</p>
  </details>
  <details>
  <summary><h3>B. Jenis garis: garis utuh, garis putus-putus, dan garis sumbu titik-strip</h3></summary>
  <p><strong>Catatan:</strong> Membedakan jalur daya utama, jalur sinyal kendali, dan batas kotak rakitan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan fungsi setiap saluran fluida dan batas mekanis berdasarkan pola garis yang digunakan.</p>
  <h4>Poin bahasan</h4><p>Garis utuh kontinu (saluran kerja, hisap, balik); garis putus-putus pendek (saluran pilot/kendali, drainase internal/eksternal); garis titik-strip panjang (batas unit/enclosure atau manifold terpadu).</p>
  <h4>Definisi &amp; notasi</h4><p>Pola garis ISO 1219-1 menetapkan peran fungsional saluran: garis utuh untuk aliran daya utama dan pembuangan penuh, garis putus-putus untuk sinyal pilot atau drainase bocoran, dan garis titik-strip untuk batas fisik rakitan atau blok manifold. (Rujukan: ISO 1219-1:2012.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi jalur: (1) telusuri semua garis utuh untuk menentukan lintasan daya bertekanan tinggi; (2) tandai garis putus-putus sebagai jalur pilot/drain; (3) periksa batas titik-strip untuk mengetahui komponen mana yang tergabung dalam satu blok manifold.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah katup pelepas pilot-operated memiliki satu jalur utuh P ke T untuk buangan utama, satu garis putus-putus dari hulu P sebagai sinyal penggerak, dan seluruh blok dikelilingi garis titik-strip yang menunjukkan satu kartrid terpadu. Latihan: Pada persimpangan dua garis tegak lurus bertanda X tanpa titik hitam, apakah kedua jalur fluida terhubung secara fisik? (Jawaban: tidak terhubung, hanya melintas berpotongan.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas spesifikasi tebal dinding pipa baja maupun tekanan pecah selang.</p>
  <h4>Keterkaitan</h4><p>Sangat krusial saat membaca katup pilot (Bab 8), drainase eksternal (Bab 8 dan Bab 14), dan blok manifold (Bab 13.E dan Bab 16.C).</p>
  <h4>Kesalahan umum</h4><p>Menarik atau membaca jalur pilot putus-putus sebagai pipa suplai utama berdebit besar.</p>
  </details>
  <details>
  <summary><h3>C. Konvensi panah dan garis diagonal variabilitas</h3></summary>
  <p><strong>Catatan:</strong> Cara standar menandai arah aliran, sumbu gerak, dan kemampuan penyetelan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan apakah komponen bersifat tetap (fixed) atau dapat disetel (variable) serta arah aliran yang diperbolehkan.</p>
  <h4>Poin bahasan</h4><p>Panah lurus di dalam kotak (arah aliran internal); panah diagonal menembus simbol pada sudut 45 derajat (variabel/dapat disetel); garis lengkung ganda untuk aliran bolak-balik; panah panjang putus-putus untuk gerakan mekanis.</p>
  <h4>Definisi &amp; notasi</h4><p>Penambahan panah diagonal lurus menembus sebuah simbol pada sudut sekitar 45 derajat menyatakan bahwa besaran operasi komponen tersebut (seperti kapasitas pompa, tekanan bukaan, atau luas cekikan) dapat diatur atau bersifat variabel. (Rujukan: ISO 1219-1:2012.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan pembacaan panah: (1) periksa ujung segitiga terisi/kosong untuk jenis fluida; (2) cek apakah panah berada di dalam kontur (arah aliran) atau menembus melintang (variabilitas); (3) hitung jumlah kepala panah untuk mengetahui kerja searah atau dua arah.</p>
  <h4>Contoh &amp; latihan</h4><p>Lingkaran pompa dengan segitiga hitam menghadap keluar tanpa garis miring menunjukkan pompa fixed-displacement; begitu garis panah diagonal ditambahkan menembusnya, simbol berubah menjadi pompa variable-displacement. Latihan: Pada persimpangan dua garis tegak lurus bertanda X tanpa titik hitam, apakah kedua jalur fluida terhubung secara fisik? (Jawaban: tidak terhubung, hanya melintas berpotongan.)</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung sudut pelat swash-plate atau kurva kapasitas pompa (ranah Buku 03).</p>
  <h4>Keterkaitan</h4><p>Menjadi kunci pembeda pada Bab 3 (pompa tetap vs variabel) dan Bab 10 (katup cekik tetap vs variabel).</p>
  <h4>Kesalahan umum</h4><p>Mengira panah diagonal menandakan aliran fluida yang menyilang keluar dari bodi komponen.</p>
  </details>
  <details>
  <summary><h3>D. Aturan persimpangan garis: titik sambung versus garis melompat</h3></summary>
  <p><strong>Catatan:</strong> Menghindari salah baca hubungan saluran pada diagram yang padat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan secara pasti apakah dua garis yang bersilangan pada skema benar-benar terhubung secara fluida atau hanya lewat berpotongan.</p>
  <h4>Poin bahasan</h4><p>Persimpangan berbentuk T (selalu terhubung tanpa titik wajib); persimpangan silang X bertitik tebal (terhubung); persimpangan silang X polos tanpa titik (tidak terhubung/melewati).</p>
  <h4>Definisi &amp; notasi</h4><p>Sesuai ISO 1219-2:2012, sambungan tiga jalur atau persimpangan bertitik tebal hitam menunjukkan koneksi fluida fisik, sedangkan dua garis yang bersilangan tegak lurus tanpa titik hitam (atau dengan jembatan lengkung pada gaya lama) tidak terhubung. (Rujukan: ISO 1219-2:2012.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur audit titik silang: (1) beri sorotan pada setiap persimpangan X; (2) pastikan apakah ada titik sambung berdiameter jelas (sekitar 2 hingga 3 kali tebal garis); (3) bila ragu pada skema tua, periksa konsistensi gaya jembatan lengkung di seluruh lembar.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada skema dengan 4 persimpangan di bawah manifold 4/3, dua persimpangan diberi titik hitam karena membagi oli dari jalur P ke katup pengukur tekanan, sementara dua garis silang tanpa titik hanya merupakan lintasan menuju silinder sebelah. Latihan: Pada persimpangan dua garis tegak lurus bertanda X tanpa titik hitam, apakah kedua jalur fluida terhubung secara fisik? (Jawaban: tidak terhubung, hanya melintas berpotongan.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tata letak pipa fisik 3D agar tidak berbenturan di lapangan.</p>
  <h4>Keterkaitan</h4><p>Menentukan akurasi penelusuran rangkaian pada Bab 16 hingga Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua garis yang bersilangan pada skema otomatis terhubung ke saluran yang sama.</p>
  </details>
  <details>
  <summary><h3>E. Penempatan standar posisi awal (normal/istirahat)</h3></summary>
  <p><strong>Catatan:</strong> Aturan fundamental: diagram selalu digambar dalam kondisi tidak aktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kondisi aliran saat mesin mati, tidak berenergi listrik, dan belum mendapat sinyal udara/tekanan pilot.</p>
  <h4>Poin bahasan</h4><p>Posisi pegas default pada katup arah; posisi batang piston silinder saat istirahat; pengecualian untuk katup yang ditekan oleh cam mekanis pada posisi awal siklus (ditandai tanda cam aktif).</p>
  <h4>Definisi &amp; notasi</h4><p>Diagram rangkaian daya fluida wajib digambarkan dalam kondisi diam/awal siklus (de-energized), di mana setiap katup terhubung ke port pipa pada kotak posisi istirahatnya (biasanya ditentukan oleh pegas pengembali). (Rujukan: ISO 1219-2:2012; Esposito, 2014, Bab 4.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Cara mengonfirmasi posisi awal: (1) cari simbol pegas atau penanda posisi nol; (2) telusuri jalur pipa yang menempel tepat pada kotak tersebut; (3) abaikan kotak lain kecuali ketika operator aktuasi dinyatakan aktif.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada katup 3/2 normally closed (NC) berpegas, pipa masuk 1 berada pada kotak kanan yang tertutup tanda T dan port kerja 2 terhubung ke pembuangan 3; posisi terbuka 1 ke 2 baru tercapai ketika solenoid di sisi kiri aktif menggeser kotak kiri ke posisi pipa. Latihan: Pada persimpangan dua garis tegak lurus bertanda X tanpa titik hitam, apakah kedua jalur fluida terhubung secara fisik? (Jawaban: tidak terhubung, hanya melintas berpotongan.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrograman status awal relay di dalam ladder logic PLC.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat mutlak sebelum menganalisis katup arah 2/2 sampai 5/3 pada Bab 8 dan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Membaca kedua kotak katup arah seolah-olah aktif mengalir secara bersamaan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Sistem Konversi Energi Putar: Simbol Pompa dan Motor</h2></summary>
<p><strong>Catatan:</strong> Membedakan secara tegas simbol pompa hidrolik, kompresor pneumatik, dan motor penggerak searah maupun dua arah beserta variabilitasnya.</p>
  <details>
  <summary><h3>A. Orientasi segitiga energi: pompa versus motor</h3></summary>
  <p><strong>Catatan:</strong> Satu aturan arah segitiga yang memisahkan penghasil aliran dan pengguna aliran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan simbol pompa/kompresor dari simbol motor hanya dengan memeriksa arah ujung segitiga terhadap lingkaran.</p>
  <h4>Poin bahasan</h4><p>Segitiga mengarah ke luar (mengirim energi fluida = pompa/kompresor); segitiga mengarah ke dalam (menerima energi fluida = motor); posisi segitiga di tepi dalam lingkaran.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada simbol mesin putar ISO 1219-1, segitiga energi di tepi dalam lingkaran yang menunjuk ke arah luar menyatakan pompa atau kompresor, sedangkan segitiga yang menunjuk ke arah dalam menyatakan motor hidrolik atau pneumatik. (Rujukan: ISO 1219-1:2012.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek orientasi 2 detik: (1) lihat apakah ada satu atau dua segitiga; (2) amati ujung lancip segitiga (keluar = mendorong fluida ke pipa, dalam = didorong fluida dari pipa); (3) periksa warna isi segitiga (hitam = cairan, putih = gas).</p>
  <h4>Contoh &amp; latihan</h4><p>Pompa roda gigi eksternal memiliki lingkaran dengan satu segitiga hitam di bagian atas mengarah ke luar ke jalur tekanan P, sedangkan motor roda gigi searah memiliki segitiga hitam menghadap ke dalam dari jalur masuk bertekanan. Latihan: Lingkaran bersegitiga putih menunjuk ke luar dengan sisi masuk ke ruang bertekanan negatif adalah simbol apa? (Jawaban: pompa vakum, segitiga menunjuk keluar ke atmosfer.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kurva torsi, efisiensi volumetrik, maupun konstruksi gigi pompa (ranah Buku 03).</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung ke komponen unit tenaga hidrolik pada Buku 04 dan motor fluida pada Buku 06.</p>
  <h4>Kesalahan umum</h4><p>Tertukar membaca pompa sebagai motor ketika diagram diputar 90 derajat atau 180 derajat.</p>
  </details>
  <details>
  <summary><h3>B. Pompa fixed displacement versus variable displacement</h3></summary>
  <p><strong>Catatan:</strong> Penandaan simbol untuk pompa berkapasitas tetap dan berkapasitas variabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi pompa yang laju alirnya hanya bergantung putaran poros versus pompa yang volumenya per putaran dapat diubah.</p>
  <h4>Poin bahasan</h4><p>Simbol tetap tanpa garis miring; simbol variabel dengan panah diagonal menembus lingkaran; kompensator tekanan (pressure-compensated) dengan simbol kotak kontrol di samping lingkaran.</p>
  <h4>Definisi &amp; notasi</h4><p>Pompa perpindahan variabel (variable displacement) ditandai dengan panah diagonal menembus lingkaran pada sudut 45 derajat; bila disertai kotak pegas dan jalur pilot internal, simbol menyatakan pompa berkompensasi tekanan. (Rujukan: ISO 1219-1:2012.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah membaca unit pompa kompleks: (1) kenali lingkaran utama + segitiga keluar; (2) cek keberadaan panah diagonal; (3) periksa apakah ada simbol kotak pengatur tekanan/aliran (load sensing atau pressure compensator) yang menempel.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada HPU mesin injeksi plastik, pompa piston aksial variabel digambar dengan panah diagonal melintang, ditambah saluran pilot putus-putus ke katup kompensator yang mengecilkan kemiringan swash plate saat tekanan sistem menyentuh 180 bar. Latihan: Lingkaran bersegitiga putih menunjuk ke luar dengan sisi masuk ke ruang bertekanan negatif adalah simbol apa? (Jawaban: pompa vakum, segitiga menunjuk keluar ke atmosfer.)</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung sudut swash plate atau daya penggerak motor listrik.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep variabilitas dari Bab 2 dan terhubung ke kontrol energi pada Buku 03 dan 08.</p>
  <h4>Kesalahan umum</h4><p>Menganggap panah diagonal pada pompa berarti arah putaran poros pompa dapat dibalik.</p>
  </details>
  <details>
  <summary><h3>C. Mesin putar searah (unidirectional) versus dua arah (bidirectional)</h3></summary>
  <p><strong>Catatan:</strong> Cara standar menandai motor atau pompa reversibel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan simbol pompa/motor yang hanya boleh berputar satu arah dari yang mampu berputar searah maupun berlawanan jarum jam.</p>
  <h4>Poin bahasan</h4><p>Satu segitiga = searah; dua segitiga berlawanan di tepi dalam lingkaran = dua arah (reversibel); panah lengkung di atas garis poros sebagai petunjuk arah putaran poros.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua segitiga yang ditempatkan berseberangan di tepi dalam lingkaran (keduanya menghadap keluar untuk pompa atau keduanya ke dalam untuk motor) menyatakan operasi dua arah (reversibel) pada sistem sirkuit terbuka maupun tertutup. (Rujukan: ISO 1219-1:2012.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan membaca mesin dua arah: (1) hitung jumlah segitiga (1 atau 2); (2) pastikan arah kedua segitiga sama-sama ke luar atau ke dalam; (3) periksa jalur drainase kasus (case drain) putus-putus yang sering muncul pada motor dua arah.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor penggerak winch derek menggunakan simbol dua segitiga hitam menghadap ke dalam dengan saluran pembuangan bocoran (drain) putus-putus terhubung langsung ke tangki agar sil poros tidak jebol saat berbalik arah. Latihan: Lingkaran bersegitiga putih menunjuk ke luar dengan sisi masuk ke ruang bertekanan negatif adalah simbol apa? (Jawaban: pompa vakum, segitiga menunjuk keluar ke atmosfer.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas jenis katup pembalik arah yang mengendalikan motor.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat untuk membaca rangkaian transmisi hidrostatik tertutup pada Buku 08.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan pompa dua segitiga tanpa memperhatikan apakah salah satu saluran dilengkapi jalur drainase kasus.</p>
  </details>
  <details>
  <summary><h3>D. Simbol unit pompa-motor (pump/motor unit) dan drainase kasus</h3></summary>
  <p><strong>Catatan:</strong> Simbol untuk komponen yang bisa bekerja sebagai pompa sekaligus motor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali unit hidrostatik gabungan (misalnya pada pengereman regeneratif) dan saluran drainase internal/eksternal.</p>
  <h4>Poin bahasan</h4><p>Satu segitiga menghadap luar dan satu menghadap dalam (pump/motor); garis putus-putus dari tepi lingkaran menuju tangki (external case drain) untuk mencegah penumpukan tekanan bocoran.</p>
  <h4>Definisi &amp; notasi</h4><p>Unit yang memiliki satu segitiga menghadap ke luar dan satu menghadap ke dalam menyatakan mesin yang dapat berganti peran menjadi pompa atau motor dalam dua mode kerja, sedangkan garis putus-putus keluar dari bodi melambangkan drainase kasus eksternal. (Rujukan: ISO 1219-1:2012.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah verifikasi unit pompa-motor: (1) pastikan kedua segitiga memiliki arah berlawanan (satu keluar, satu masuk); (2) periksa apakah garis putus-putus kasus bermuara ke simbol tangki tanpa melewati filter balik bertekanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem pengereman regeneratif truk sampah hidrolik, unit di roda bekerja sebagai motor (segitiga masuk) saat melaju dan beralih menjadi pompa (segitiga keluar) mengisi akumulator saat mengerem. Latihan: Lingkaran bersegitiga putih menunjuk ke luar dengan sisi masuk ke ruang bertekanan negatif adalah simbol apa? (Jawaban: pompa vakum, segitiga menunjuk keluar ke atmosfer.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain bodi bantalan maupun kalkulasi kebocoran volumetrik.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembacaan simbol akumulator (Bab 13) dan skema sirkuit tertutup (Bab 19).</p>
  <h4>Kesalahan umum</h4><p>Menyalahartikan dua segitiga berlawanan arah sebagai kesalahan gambar atau simbol motor dua arah biasa.</p>
  </details>
  <details>
  <summary><h3>E. Simbol kompresor udara, pompa vakum, dan motor pneumatik</h3></summary>
  <p><strong>Catatan:</strong> Versi segitiga putih untuk komponen sumber dan pengguna udara bertekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kompresor udara, pompa vakum, dan motor udara pada skema pneumatik industri.</p>
  <h4>Poin bahasan</h4><p>Lingkaran dengan segitiga putih menghadap keluar (kompresor); segitiga putih menghadap keluar menuju atmosfer (sisi masuk terhubung ke ruang vakum); motor pneumatik searah/dua arah dengan segitiga putih.</p>
  <h4>Definisi &amp; notasi</h4><p>Kompresor udara digambar memakai lingkaran bersegitiga putih menunjuk keluar menuju tangki penerima udara, sedangkan pompa vakum menarik udara dari sisi proses sehingga segitiga putih menunjuk keluar menuju pembuangan atmosfer. (Rujukan: ISO 1219-1:2012; ISO 1219-2:2012.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pembeda sumber pneumatik: (1) cari isi segitiga (wajib putih kosong); (2) lihat arah aliran terhadap sisi proses vs atmosfer; (3) cek notasi satuan tekanan kerja (bar g untuk kompresor, mbar abs atau kPa vakum untuk pompa vakum).</p>
  <h4>Contoh &amp; latihan</h4><p>Stasiun pick-and-place memakai kompresor simbol segitiga putih bertekanan 6 bar serta ejector vakum bergambar nozzle Venturi untuk menyedot lembaran kaca tipis dengan tekanan negatif minus 0,6 bar. Latihan: Lingkaran bersegitiga putih menunjuk ke luar dengan sisi masuk ke ruang bertekanan negatif adalah simbol apa? (Jawaban: pompa vakum, segitiga menunjuk keluar ke atmosfer.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas termodinamika kompresi isotermal/adiabatik atau perawatan pengering udara.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sistem pembangkitan udara ke simbol unit FRL (Bab 11) dan aktuator pneumatik (Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan segitiga hitam terisi saat menggambar atau membaca sistem udara bertekanan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Simbol Aktuator Linier: Silinder Tunggal, Ganda, dan Khusus</h2></summary>
<p><strong>Catatan:</strong> Mempelajari seluruh variasi simbol silinder hidrolik dan pneumatik beserta fitur peredam (cushioning), magnet sensor, dan batang ganda.</p>
  <details>
  <summary><h3>A. Silinder kerja tunggal (single-acting) dengan pegas dan beban</h3></summary>
  <p><strong>Catatan:</strong> Aktuator paling sederhana yang digerakkan fluida hanya pada satu arah langkah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan jenis pengembalian silinder kerja tunggal (pegas internal, gaya luar, atau gravitasi) melalui simbol.</p>
  <h4>Poin bahasan</h4><p>Persegi panjang dengan satu port kerja; garis zig-zag pegas di sisi belakang piston (spring return) atau tanpa pegas (pengembalian gaya luar/beban); lubang ventilasi pernapasan sisi udara.</p>
  <h4>Definisi &amp; notasi</h4><p>Silinder kerja tunggal memiliki tepat satu saluran masuk bertekanan untuk menghasilkan langkah dorong atau tarik, sementara langkah kembali digerakkan oleh pegas internal (digambar zig-zag) atau beban eksternal. (Rujukan: ISO 1219-1:2012.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek fitur silinder tunggal: (1) hitung jumlah port pipa kerja (harus 1); (2) periksa sisi berlawanan apakah ada pegas zig-zag; (3) bedakan push-type (pegas di sisi batang) dari pull-type (pegas di sisi pangkal/cap).</p>
  <h4>Contoh &amp; latihan</h4><p>Silinder pendorong penutup botol pneumatik 32 mm memakai 1 port udara di sisi cap dan garis zig-zag pegas di sisi batang sehingga otomatis memendek saat katup 3/2 membuang udara ke atmosfer. Latihan: Jika sebuah silinder memiliki dua port kerja, dua batang menembus kedua ujung, dan dua kotak kecil berpanah diagonal di sisi piston, sebutkan spesifikasinya. (Jawaban: silinder kerja ganda batang ganda dengan peredam dapat disetel di kedua sisi.)</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung gaya dorong pegas atau konstanta k pegas (ranah Buku 06).</p>
  <h4>Keterkaitan</h4><p>Membutuhkan pasangan katup arah 3/2 pada Bab 5 agar dapat beroperasi penuh.</p>
  <h4>Kesalahan umum</h4><p>Memasang atau mengasumsikan silinder kerja tunggal memiliki dua saluran pipa bertekanan.</p>
  </details>
  <details>
  <summary><h3>B. Silinder kerja ganda (double-acting) batang tunggal dan batang ganda</h3></summary>
  <p><strong>Catatan:</strong> Aktuator standar industri yang menghasilkan gaya dorong dan tarik terkendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan silinder batang tunggal (beda luas efektif) dari silinder batang ganda (luas efektif simetris).</p>
  <h4>Poin bahasan</h4><p>Dua port kerja (cap end dan rod end); satu batang keluar satu sisi versus dua batang keluar kedua sisi (double-rod / through-rod); garis tebal batas piston.</p>
  <h4>Definisi &amp; notasi</h4><p>Silinder kerja ganda memiliki dua saluran fluida aktif untuk mendorong maupun menarik piston; variasi batang ganda (double-rod) memiliki luas penampang efektif sama pada kedua sisi sehingga kecepatan maju dan mundur simetris untuk debit identik. (Rujukan: ISO 1219-1:2012; Esposito, 2014, Bab 7.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pembacaan rasio area: (1) cek jumlah batang piston yang menembus tutup silinder; (2) bila satu batang, ingat kecepatan balik lebih cepat namun gaya tarik lebih kecil dibanding langkah maju pada tekanan sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mesin gerinda datar, meja digerakkan silinder hidrolik batang ganda agar kecepatan makan ke kiri dan ke kanan persis sama, sedangkan lengan penekan press menggunakan silinder batang tunggal untuk gaya tekan maksimum. Latihan: Jika sebuah silinder memiliki dua port kerja, dua batang menembus kedua ujung, dan dua kotak kecil berpanah diagonal di sisi piston, sebutkan spesifikasinya. (Jawaban: silinder kerja ganda batang ganda dengan peredam dapat disetel di kedua sisi.)</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung diameter batang anti-tekuk Euler (ranah Buku 06).</p>
  <h4>Keterkaitan</h4><p>Dipasangkan dengan katup arah 4/2, 4/3, atau 5/2 pada Bab 5 dan Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengira kecepatan maju dan mundur silinder batang tunggal identik bila diberi debit pompa tetap.</p>
  </details>
  <details>
  <summary><h3>C. Silinder dengan peredam akhir langkah (cushioning)</h3></summary>
  <p><strong>Catatan:</strong> Penandaan simbol blok peredam tetap dan peredam dapat disetel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali keberadaan bantal peredam hidrolik/pneumatik pada ujung langkah silinder dari kotak kecil di kedua sisi piston.</p>
  <h4>Poin bahasan</h4><p>Persegi kecil di kanan/kiri piston (cushion tetap); persegi kecil ditambah panah diagonal 45 derajat (cushion dapat disetel / adjustable cushioning); peredam di satu sisi atau kedua sisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Persegi kecil tambahan yang menempel pada badan piston melambangkan mekanisme peredam akhir langkah (cushion) yang memperlambat gerak menjelang batas ujung silinder; panah diagonal menyatakan baut jarum peredam dapat disetel. (Rujukan: ISO 1219-1:2012.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah verifikasi cushion: (1) periksa sisi kiri dan kanan garis piston; (2) hitung berapa sisi yang memiliki kotak peredam; (3) periksa keberadaan panah diagonal untuk penyetelan lapangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Silinder pintu otomatis pneumatik berlangkah 800 mm digambar dengan dua kotak kecil berpanah diagonal di kedua sisi piston sehingga teknisi tahu terdapat dua sekrup jarum penyetel kelembutan tutup di ujung silinder. Latihan: Jika sebuah silinder memiliki dua port kerja, dua batang menembus kedua ujung, dan dua kotak kecil berpanah diagonal di sisi piston, sebutkan spesifikasinya. (Jawaban: silinder kerja ganda batang ganda dengan peredam dapat disetel di kedua sisi.)</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung energi kinetik pengereman peredam (ranah Buku 06).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembacaan spesifikasi katup jarum aliran satu arah pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kotak kecil pada piston sehingga tidak menyetel peredam dan menyebabkan benturan keras saat komisioning.</p>
  </details>
  <details>
  <summary><h3>D. Silinder teleskopik, tandem, dan rodless (tanpa batang)</h3></summary>
  <p><strong>Catatan:</strong> Simbol untuk aplikasi langkah panjang atau ruang pemasangan sempit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi simbol silinder bertingkat (teleskopik), penguat gaya segaris (tandem), dan silinder tanpa batang (rodless).</p>
  <h4>Poin bahasan</h4><p>Beberapa segmen batang bersarang dalam satu rumah (teleskopik); dua piston terpisah pada satu batang (tandem); simbol kereta magnet/slot mekanis sejajar tabung (rodless cylinder).</p>
  <h4>Definisi &amp; notasi</h4><p>Silinder teleskopik digambarkan dengan segmen-segmen tabung bertingkat yang memanjang berurutan untuk langkah besar dengan panjang tertutup pendek, sedangkan silinder tandem menggabungkan dua ruang tekan untuk melipatgandakan gaya dorong. (Rujukan: ISO 1219-1:2012.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Cara membedakan tipe khusus: (1) cari garis segmen bertingkat (teleskopik); (2) cari dua ruang berport ganda terpisah pada satu sumbu (tandem); (3) cari blok geser di luar tabung tanpa batang memanjang keluar (rodless).</p>
  <h4>Contoh &amp; latihan</h4><p>Bak truk jungkit memakai silinder teleskopik 3 tingkat kerja tunggal bertekanan 190 bar sehingga panjang awal hanya sekitar 1,2 m tetapi mampu menjulur melebihi 3,2 m. Latihan: Jika sebuah silinder memiliki dua port kerja, dua batang menembus kedua ujung, dan dua kotak kecil berpanah diagonal di sisi piston, sebutkan spesifikasinya. (Jawaban: silinder kerja ganda batang ganda dengan peredam dapat disetel di kedua sisi.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain seal pita baja atau kapasitas beban momen kereta rodless.</p>
  <h4>Keterkaitan</h4><p>Memperkaya kosakata aktuator khusus sebelum masuk ke penandaan sensor posisi (Subbab E).</p>
  <h4>Kesalahan umum</h4><p>Mengira dua port pada setiap sisi silinder teleskopik adalah kesalahan duplikasi gambar.</p>
  </details>
  <details>
  <summary><h3>E. Penandaan magnet piston dan aktuator semi-rotari (oscillating)</h3></summary>
  <p><strong>Catatan:</strong> Cara standar menandai silinder berpemicu sensor reed dan penggerak sudut terbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi keberadaan gelang magnet internal untuk sensor posisi dan membedakan silinder linier dari aktuator putar sudut terbatas.</p>
  <h4>Poin bahasan</h4><p>Kotak berisi dua garis magnet / simbol S-N pada piston (piston bermagnet untuk reed/proximity switch); setengah lingkaran berpanah ganda (aktuator semi-rotari/rack-pinion).</p>
  <h4>Definisi &amp; notasi</h4><p>Simbol batang magnet tipis pada tengah piston menandakan silinder dilengkapi cincin magnet permanen guna memicu sakelar sensor luar tanpa kontak, sementara busur setengah lingkaran melambangkan aktuator putar sudut terbatas (misalnya 90 atau 180 derajat). (Rujukan: ISO 1219-1:2012.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pengecekan aktuator sensor: (1) cari tanda magnet di blok piston; (2) periksa simbol sakelar kedekatan (proximity/reed) yang diberi kode 1B1 dan 1B2 tepat di sepanjang lintasan; (3) pada penggerak katup bola, pastikan simbol berbentuk setengah lingkaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Aktuator penjepit meja indeks menggunakan dua sensor 1B1 (posisi masuk) dan 1B2 (posisi keluar) yang mendeteksi magnet piston, lalu memicu aktuator putar 180 derajat (setengah lingkaran) untuk membalik komponen. Latihan: Jika sebuah silinder memiliki dua port kerja, dua batang menembus kedua ujung, dan dua kotak kecil berpanah diagonal di sisi piston, sebutkan spesifikasinya. (Jawaban: silinder kerja ganda batang ganda dengan peredam dapat disetel di kedua sisi.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengkabelan sensor PNP/NPN atau diagram listrik sensor.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan aturan penomoran komponen sensor 1B1/1B2 pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memasang sensor magnet pada silinder lapangan yang pada skema tidak mencantumkan simbol cincin magnet piston.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Konvensi Katup Arah: Konsep Kotak, Port, dan Rasio n/m</h2></summary>
<p><strong>Catatan:</strong> Kunci terpenting membaca skema daya fluida: memahami notasi n/m, jumlah kotak posisi, serta jalur internal di dalam kotak katup.</p>
  <details>
  <summary><h3>A. Pengertian rasio n/m (jumlah port versus jumlah posisi)</h3></summary>
  <p><strong>Catatan:</strong> Mengetahui identitas dasar katup arah dari dua angka yang dipisahkan garis miring.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan secara tepat penulisan 2/2, 3/2, 4/2, 4/3, 5/2, dan 5/3 pada skema maupun label katalog.</p>
  <h4>Poin bahasan</h4><p>Angka pertama n = jumlah port sambungan fluida eksternal pada satu kotak; angka kedua m = jumlah kotak posisi switching; garis miring sebagai pemisah konvensional.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi katup arah n/m menyatakan bahwa katup mempunyai n port sambungan fluida pada setiap posisi kerjanya dan m posisi switching yang digambar sebagai m kotak persegi berdampingan. (Rujukan: ISO 1219-1:2012; Esposito, 2014, Bab 8.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur hitung cepat: (1) hitung total kotak persegi berdampingan = nilai m; (2) pilih SATU kotak saja (biasanya posisi istirahat) lalu hitung seluruh titik temu pipa di tepi atas dan bawah kotak itu = nilai n; (3) tulis sebagai n/m.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah katup mempunyai 3 kotak berjajar (m = 3). Di kotak tengah terdapat 2 sambungan di atas (A, B) dan 2 sambungan di bawah (P, T) sehingga n = 4. Katup tersebut adalah katup 4/3 (4-way, 3-position). Latihan: Sebuah katup memiliki 3 kotak posisi; kotak tengah memuat 2 port di atas (A, B) dan 2 port di bawah (P, T). Tuliskan rasio n/m katup tersebut. (Jawaban: 4/3.)</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan struktur spul geser internal maupun toleransi celah radial (ranah Buku 05).</p>
  <h4>Keterkaitan</h4><p>Dipakai di seluruh Bab 6 hingga Bab 9 saat mengklasifikasikan katup hidrolik dan pneumatik.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan seluruh titik sambungan dari semua kotak sehingga menulis katup 4/3 sebagai katup 12/3.</p>
  </details>
  <details>
  <summary><h3>B. Simbol internal kotak: panah lurus, panah silang, dan port tertutup (T)</h3></summary>
  <p><strong>Catatan:</strong> Tiga karakter internal yang menggambarkan jalannya fluida pada tiap posisi katup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca jalur koneksi port internal di dalam satu kotak katup tanpa keliru memahami arah aliran.</p>
  <h4>Poin bahasan</h4><p>Panah lurus vertikal/diagonal (saluran terbuka searah panah); garis berbentuk huruf T kecil (saluran tertutup/diblokir); garis lurus tanpa panah (sambungan terbuka dua arah pada simbol lama).</p>
  <h4>Definisi &amp; notasi</h4><p>Di dalam setiap kotak posisi katup arah, garis berpanah menyatakan lintasan aliran fluida internal yang terbuka, sedangkan simbol berbentuk huruf T kecil menyatakan port yang terblokir rapat pada posisi tersebut. (Rujukan: ISO 1219-1:2012.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah melacak aliran: (1) tempatkan diri pada kotak yang sedang aktif; (2) cocokkan nomor port luar ke titik tepat di tepi kotak aktif; (3) ikuti garis berpanah untuk melihat ke port mana fluida mengalir, dan tandai port bertanda T sebagai buntu.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada katup 4/2, kotak kanan memiliki dua panah lurus sejajar (P ke A, B ke T) untuk memajukan silinder, sedangkan kotak kiri memiliki dua panah silang (P ke B, A ke T) untuk memundurkan silinder. Latihan: Sebuah katup memiliki 3 kotak posisi; kotak tengah memuat 2 port di atas (A, B) dan 2 port di bawah (P, T). Tuliskan rasio n/m katup tersebut. (Jawaban: 4/3.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kebocoran internal kecil (internal leakage) melintasi spul katup.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat sebelum membaca variasi posisi tengah katup 4/3 pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Membaca arah panah di kotak katup 2/2 atau 4/2 sebagai batas absolut searah layaknya katup cek (check valve).</p>
  </details>
  <details>
  <summary><h3>C. Membaca perpindahan posisi kotak secara mental</h3></summary>
  <p><strong>Catatan:</strong> Teknik memvisualisasikan kotak yang bergeser lurus terhadap pipa yang diam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih keterampilan utama membaca skema: menggeser kotak katup secara imajiner saat operator kiri atau kanan bekerja.</p>
  <h4>Poin bahasan</h4><p>Pipa eksternal selalu tetap diam pada kotak istirahat; ketika aktuator kiri aktif, kotak kiri bergeser ke kanan menimpa titik pipa; ketika aktuator kanan aktif, kotak kanan bergeser ke kiri menimpa titik pipa.</p>
  <h4>Definisi &amp; notasi</h4><p>Sesuai prinsip grafis ISO 1219-1, garis pipa eksternal hanya digambar menyambung pada satu kotak posisi awal; aktivasi operator di sisi kiri memindahkan kotak kiri masuk ke posisi pipa tersebut, dan demikian pula sebaliknya. (Rujukan: ISO 1219-1:2012.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur simulasi 3 langkah: (1) beri nomor/nama pada setiap pipa eksternal yang diam; (2) identifikasi operator mana yang diberi sinyal (kiri atau kanan); (3) geser seluruh isi kotak di sisi operator itu sejajar tepat ke pipa diam.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada katup 5/2 bisatabel tanpa pegas, pipa 1, 3, dan 5 menempel di bawah kotak kanan. Saat koil kiri 1Y1 diberi tegangan sesaat, kotak kiri bergeser ke kanan sehingga pipa 1 kini bertemu panah menuju port 4, sedangkan port 2 terhubung ke pembuangan 3. Latihan: Sebuah katup memiliki 3 kotak posisi; kotak tengah memuat 2 port di atas (A, B) dan 2 port di bawah (P, T). Tuliskan rasio n/m katup tersebut. (Jawaban: 4/3.)</p>
  <h4>Batas Cakupan</h4><p>Tidak menganalisis waktu perpindahan spul dalam milidetik atau lonjakan tekanan transien.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pembacaan urutan gerak mesin pabrik pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menggeser gambar pipa eksternal ke kotak sebelah alih-alih menggeser kotak ke titik pipa.</p>
  </details>
  <details>
  <summary><h3>D. Katup diskrit versus katup transisi (continuous/proportional)</h3></summary>
  <p><strong>Catatan:</strong> Garis paralel ganda di sepanjang atas dan bawah kotak sebagai tanda transisi halus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan katup arah on-off sederhana dari katup proporsional atau katup servo melalui garis tepi kotak.</p>
  <h4>Poin bahasan</h4><p>Kotak tunggal tanpa garis luar ganda (katup diskrit on-off); dua garis lurus sejajar memanjang di atas dan bawah seluruh kotak (posisi transisi kontinu / proporsional/servo).</p>
  <h4>Definisi &amp; notasi</h4><p>Dua garis lurus paralel yang membingkai sisi atas dan bawah kumpulan kotak katup arah menandakan bahwa spul memiliki posisi antara yang tak terhingga (proporsional/servo), bukan hanya berpindah melompat antar posisi ujung. (Rujukan: ISO 1219-1:2012.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah identifikasi cepat: (1) cek sisi atas dan bawah deretan kotak; (2) adanya garis sejajar ganda berarti laju aliran dapat diatur sebanding dengan arus sinyal listrik; (3) periksa kotak solenoid dengan panah diagonal (koil proporsional).</p>
  <h4>Contoh &amp; latihan</h4><p>Katup pengendali kecepatan cetakan press injeksi menampilkan tiga kotak katup 4/3 yang diapit dua garis sejajar atas-bawah serta simbol solenoid berpanah diagonal di kiri dan kanan, menandakan katup proporsional 4/3. Latihan: Sebuah katup memiliki 3 kotak posisi; kotak tengah memuat 2 port di atas (A, B) dan 2 port di bawah (P, T). Tuliskan rasio n/m katup tersebut. (Jawaban: 4/3.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kontroler PID, amplifier proporsional, atau respons frekuensi katup servo.</p>
  <h4>Keterkaitan</h4><p>Terhubung ke pengantar katup proporsional dan servo pada Buku 05.</p>
  <h4>Kesalahan umum</h4><p>Mengira dua garis sejajar di atas dan bawah kotak adalah kesalahan ganda (double stroke) saat mencetak PDF.</p>
  </details>
  <details>
  <summary><h3>E. Simbol posisi transisi di antara kotak utama (crossover)</h3></summary>
  <p><strong>Catatan:</strong> Membaca kotak berbingkai putus-putus di sela antara kotak posisi tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami perilaku sementara (open atau closed transition) saat spul melintas dari satu posisi ke posisi lain.</p>
  <h4>Poin bahasan</h4><p>Kotak kecil bergaris putus-putus di antara kotak utama; open transition (port sempat terhubung ke T sebentar agar bebas lonjakan); closed transition (port sempat terblokir sesaat agar beban tidak jatuh).</p>
  <h4>Definisi &amp; notasi</h4><p>Kotak antara bergaris putus-putus yang disisipkan di antara kotak posisi utama menunjukkan kondisi aliran sementara (transition state) ketika elemen geser spul bergerak melewati daerah tengah. (Rujukan: ISO 1219-1:2012.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi transisi: (1) cek apakah ada kotak putus-putus tipis di antara kotak utama; (2) perhatikan apakah panah sementara menghubungkan P ke T (menghindari hentakan tekanan) atau menutup semua port (menjaga beban menggantung).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada derek beban berat, katup 4/3 dengan transisi tertutup (closed crossover) mencegah silinder penahan merosot turun sepersekian detik saat operator beralih dari posisi tahan tengah ke posisi angkat. Latihan: Sebuah katup memiliki 3 kotak posisi; kotak tengah memuat 2 port di atas (A, B) dan 2 port di bawah (P, T). Tuliskan rasio n/m katup tersebut. (Jawaban: 4/3.)</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang panjang overlap atau underlap mekanis pada spul logam.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan analisis posisi tengah katup 4/3 pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menghitung kotak transisi putus-putus sebagai posisi kerja permanen m sehingga salah menulis katup 4/3 menjadi katup 4/5.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Simbol Metode Aktuasi dan Pengembalian Katup (Operators)</h2></summary>
<p><strong>Catatan:</strong> Daftar lengkap simbol penggerak di sisi kiri dan kanan kotak katup: manual, mekanis, pegas, hidrolik, pneumatik, dan elektrik.</p>
  <details>
  <summary><h3>A. Aktuasi manual: tombol, tuas, pedal, dan tanda umum</h3></summary>
  <p><strong>Catatan:</strong> Simbol penggerak katup oleh tenaga manusia langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi jenis tuas, tombol tekan, tombol jamur darurat, dan pedal kaki dari simbol di sisi kotak katup.</p>
  <h4>Poin bahasan</h4><p>Garis berujung blok persegi terbuka (manual umum); tombol tekan rata (push button); tuas lurus dengan pegangan bola (lever); simbol pijakan kaki (pedal); penandaan pengunci posisi (detent).</p>
  <h4>Definisi &amp; notasi</h4><p>Aktuator manual ISO 1219-1 digambar menempel di sisi luar kotak posisi ujung dan dibedakan oleh bentuk ujung gagangnya: persegi cekung (umum), lengkung cembung (tombol), batang panjang berbola (tuas), serta siku bertangga (pedal). (Rujukan: ISO 1219-1:2012.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah identifikasi operator manual: (1) periksa ujung paling kiri/kanan luar kotak katup; (2) bedakan tombol tekan dari tombol tarik/putar; (3) periksa keberadaan takik V kecil (detent) yang berarti posisi bertahan tanpa perlu ditahan tangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Stasiun darurat pemotong kertas memakai katup 3/2 dengan tombol jamur bertakik detent di sisi kiri dan pegas di sisi kanan; sekali ditekan, katup terkunci membuang tekanan hingga ditarik atau diputar kembali. Latihan: Simbol apa yang membedakan katup solenoid monostabil dari bistabil? (Jawaban: monostabil memiliki 1 koil + pegas pengembali, bistabil memiliki 2 koil tanpa pegas pemusat.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar ergonomi gaya tekan tombol atau prosedur keselamatan ISO 13849.</p>
  <h4>Keterkaitan</h4><p>Dipakai saat membaca katup pengaman dan konsol operator pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan simbol takik detent sehingga mengira tuas otomatis kembali saat dilepas operator.</p>
  </details>
  <details>
  <summary><h3>B. Aktuasi mekanis: plunger, roller lever, idle-return, dan pegas</h3></summary>
  <p><strong>Catatan:</strong> Penggerak berbasis kontak fisik mesin dan pengembalian otomatis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan sakelar pembatas mekanis satu arah (idle return/one-way trip) dari roller dua arah biasa serta pegas pengembali.</p>
  <h4>Poin bahasan</h4><p>Plunger (batang pendek); roller (lingkaran kecil di ujung batang); roller satu arah/idle return (engsel miring yang hanya aktif satu arah gerak); garis zig-zag (pegas pemulih); segitiga dengan garis pemisah (penghenti mekanis).</p>
  <h4>Definisi &amp; notasi</h4><p>Simbol roller satu arah (idle-return roller) memakai garis engsel miring yang menyatakan katup hanya terpicu bila cam bergerak dari satu arah yang ditentukan dan melipat bebas saat cam kembali dari arah berlawanan. (Rujukan: ISO 1219-1:2012; Esposito, 2014, Bab 8.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur memeriksa katup batas (limit valve): (1) pastikan kode komponen seperti 1S2; (2) cek panah arah pemicu tepat di dekat roller satu arah; (3) pastikan pegas pengembali tergambar di sisi seberang kotak.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada urutan gerak bolak-balik silinder penanda A+ B+ B- A-, katup batas pneumatik 1S2 dipasang memakai roller idle-return agar hanya mengirim sinyal ke silinder B saat batang A maju, dan tidak terpicu ulang ketika A mundur. Latihan: Simbol apa yang membedakan katup solenoid monostabil dari bistabil? (Jawaban: monostabil memiliki 1 koil + pegas pengembali, bistabil memiliki 2 koil tanpa pegas pemusat.)</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung momen tumbukan cam atau kecepatan maksimum tumbukan mekanis.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan analisis skema sekuensial pneumatik pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengganti roller satu arah dengan roller biasa sehingga memicu sinyal palsu pada langkah balik silinder.</p>
  </details>
  <details>
  <summary><h3>C. Aktuasi fluida: pilot pneumatik dan pilot hidrolik</h3></summary>
  <p><strong>Catatan:</strong> Membedakan sinyal penggerak udara bertekanan dari sinyal oli bertekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi katup yang digerakkan oleh sinyal tekanan fluida (langsung atau dari port pilot terpisah).</p>
  <h4>Poin bahasan</h4><p>Segitiga putih menunjuk ke kotak (pilot pneumatik langsung); segitiga hitam menunjuk ke kotak (pilot hidrolik langsung); garis putus-putus sebagai jalur suplai tekanan pilot ke simbol operator.</p>
  <h4>Definisi &amp; notasi</h4><p>Penggerak pilot langsung ditandai dengan segitiga tepat di sisi kotak katup: segitiga kosong untuk sinyal udara bertekanan (pneumatik) dan segitiga terisi penuh untuk sinyal cairan bertekanan (hidrolik). (Rujukan: ISO 1219-1:2012.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah memverifikasi sumber pilot: (1) periksa warna segitiga di sisi operator; (2) telusuri garis putus-putus di belakang segitiga itu ke arah sumbernya (12 atau 14 pada pneumatik, X atau P internal pada hidrolik).</p>
  <h4>Contoh &amp; latihan</h4><p>Katup utama 4/3 pada mesin cetak baja berdebit 300 L/menit tidak cukup kuat digeser solenoid kecil langsung, sehingga memakai pilot hidrolik (segitiga hitam di kedua sisi) yang dipasok dari katup pilot listrik berukuran kecil di atasnya. Latihan: Simbol apa yang membedakan katup solenoid monostabil dari bistabil? (Jawaban: monostabil memiliki 1 koil + pegas pengembali, bistabil memiliki 2 koil tanpa pegas pemusat.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kalkulasi tekanan pilot minimum pembukaan spul.</p>
  <h4>Keterkaitan</h4><p>Mengikat erat Bab 2 (garis putus-putus) dengan Bab 14–15 (kode port 12, 14, X, Y).</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara panah arah aliran fluida utama dengan segitiga simbol operator pilot.</p>
  </details>
  <details>
  <summary><h3>D. Aktuasi listrik: solenoid tetap, proporsional, dan ganda</h3></summary>
  <p><strong>Catatan:</strong> Mengenal kotak kumparan listrik beserta variasi sinyal kontrol kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan solenoid on-off, solenoid ganda (bistabil), dan solenoid proporsional dari garis di dalam kotak operator.</p>
  <h4>Poin bahasan</h4><p>Persegi panjang dengan garis diagonal tunggal miring (solenoid tunggal); dua garis diagonal/kotak ganda (dua kumparan); kotak solenoid ditambah panah diagonal menembus (kumparan proporsional).</p>
  <h4>Definisi &amp; notasi</h4><p>Simbol solenoid listrik berupa persegi panjang yang dibelah satu garis miring di dalamnya; penambahan panah diagonal lurus menembus kotak menyatakan kumparan proporsional yang gaya tariknya dikendalikan besaran arus listrik. (Rujukan: ISO 1219-1:2012.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek konfigurasi listrik: (1) hitung jumlah kotak solenoid (1 = monostabil dengan pegas balik, 2 = bistabil dengan memori posisi); (2) pastikan kode kumparan unik (1Y1, 1Y2) sesuai daftar referensi silang listrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Katup 4/2 pembalik meja menggunakan satu solenoid 1Y1 di kiri dan pegas di kanan (kembali otomatis bila daya listrik putus), sedangkan katup penahan posisi menggunakan dua solenoid 2Y1 dan 2Y2 agar tetap pada posisi terakhir saat listrik padam. Latihan: Simbol apa yang membedakan katup solenoid monostabil dari bistabil? (Jawaban: monostabil memiliki 1 koil + pegas pengembali, bistabil memiliki 2 koil tanpa pegas pemusat.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tegangan kerja kumparan (24 V DC vs 230 V AC) di dalam simbol.</p>
  <h4>Keterkaitan</h4><p>Dihubungkan ke aturan antarmuka elektro-fluida pada Bab 1.E.</p>
  <h4>Kesalahan umum</h4><p>Mengira kotak bergaris miring tunggal adalah katup pengatur kecepatan mekanis atau hambatan listrik biasa.</p>
  </details>
  <details>
  <summary><h3>E. Aktuasi gabungan (solenoid-pilot) dan pengunci mekanis (detent)</h3></summary>
  <p><strong>Catatan:</strong> Operator majemuk paling sering dijumpai pada katup industri berdebit besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca simbol kombinasi solenoid + pilot tekanan + tombol uji manual (manual override) secara lengkap.</p>
  <h4>Poin bahasan</h4><p>Gabungan kotak solenoid, segitiga pilot internal, dan simbol tombol uji manual (push-button kecil); pengunci takik V (detent) untuk menahan posisi terakhir katup bistabil.</p>
  <h4>Definisi &amp; notasi</h4><p>Aktuator gabungan (electro-hydraulic/electro-pneumatic pilot operated) menyusun simbol solenoid, saluran pilot segitiga, dan tombol uji manual (manual override) secara berurutan pada satu sisi kotak katup. (Rujukan: ISO 1219-1:2012.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan membaca rangkaian operator: (1) baca dari tepi terluar menuju dinding kotak; (2) perhatikan tanda cabang 'dan' (berurutan satu garis = solenoid membuka jalan bagi pilot); (3) bedakan tanda 'atau' (paralel = manual override dapat menekan langsung tanpa listrik).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada katup 5/2 industri modern, sisi kiri memiliki urutan: kotak solenoid 1Y1 ditambah tombol uji manual terpisah paralel, lalu segitiga putih pilot internal menuju kotak kiri katup utama. Latihan: Simbol apa yang membedakan katup solenoid monostabil dari bistabil? (Jawaban: monostabil memiliki 1 koil + pegas pengembali, bistabil memiliki 2 koil tanpa pegas pemusat.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rangkaian listrik interlock atau relay pengaman eksternal.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembacaan katalog katup arah industri aktual pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengira keberadaan dua simbol di sisi kiri berarti katup membutuhkan dua tegangan listrik berbeda sekaligus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Konfigurasi Posisi Tengah Katup 4/3 Hidrolik</h2></summary>
<p><strong>Catatan:</strong> Empat pusat paling populer (closed, open/tandem, float) dan implikasinya terhadap tekanan pompa serta penguncian beban saat posisi netral.</p>
  <details>
  <summary><h3>A. Posisi tengah tertutup (all ports blocked / closed center)</h3></summary>
  <p><strong>Catatan:</strong> Mengunci kedua sisi silinder sekaligus memblokir saluran P dan T.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali simbol pusat tertutup dan memahami alasan penggunaannya pada sistem pompa bertekanan konstan atau akumulator.</p>
  <h4>Poin bahasan</h4><p>Keempat port P, T, A, B masing-masing berakhir pada tanda T tertutup; silinder terkunci secara hidrolik (dikurangi bocoran internal kecil); pompa tetap harus dibebani katup relief atau pressure compensator bila fixed.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada katup 4/3 pusat tertutup (closed center), keempat port P, T, A, dan B diblokir pada kotak posisi tengah sehingga aktuator tertahan di tempat dan fluida tidak dapat mengalir bebas ke tangki. (Rujukan: ISO 1219-1:2012; Esposito, 2014, Bab 8.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek kesesuaian sirkuit: (1) identifikasi empat huruf T terpisah di kotak tengah; (2) periksa jenis pompa: ideal untuk pompa variabel berkompensasi tekanan atau sistem akumulator, berisiko panas bila dipakai dengan pompa tetap tanpa unloading.</p>
  <h4>Contoh &amp; latihan</h4><p>Sistem penjepit hidraulik multi-stasiun memakai satu pompa variabel 120 bar dan tiga katup 4/3 closed center sehingga saat semua penjepit berhenti, pompa otomatis turun ke aliran nol (standby) tanpa membuang daya lewat relief. Latihan: Pada katup 4/3 dengan P dan T terhubung lurus sementara A dan B tertutup tanda T, jenis pusat apakah itu? (Jawaban: tandem center.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas hitungan kerugian panas jika dipakai terus-menerus pada pompa tetap.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan katup unloading dan relief pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memasang katup 4/3 closed center pada pompa tetap tanpa katup pelepas atau unloading sehingga memicu panas berlebih.</p>
  </details>
  <details>
  <summary><h3>B. Posisi tengah terbuka penuh (open center)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan keempat port P, T, A, dan B sekaligus ke jalur tangki.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami konsekuensi pembukaan penuh seluruh port saat posisi netral terhadap panas dan gaya tahan beban.</p>
  <h4>Poin bahasan</h4><p>Keempat port terhubung langsung menjadi satu simpul ke T; pompa tetap berputar tanpa tekanan (unloading); aktuator bebas digerakkan gaya luar (tidak terkunci).</p>
  <h4>Definisi &amp; notasi</h4><p>Katup 4/3 pusat terbuka (open center) menyambungkan port P, T, A, dan B secara bersamaan di kotak tengah sehingga aliran pompa kembali ke tangki bertekanan rendah dan silinder dapat bergerak bebas mengikuti beban eksternal. (Rujukan: ISO 1219-1:2012; Esposito, 2014, Bab 8.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi open center: (1) pastikan garis koneksi internal menyatukan keempat ujung port di kotak tengah; (2) cek bahaya beban vertikal (silinder akan jatuh bebas tanpa katup penahan terpisah).</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin kemudi atau peralatan penggerak horizontal ringan memakai katup open center dengan pompa roda gigi tetap agar energi motor listrik terhemat saat operator tidak menggeser tuas. Latihan: Pada katup 4/3 dengan P dan T terhubung lurus sementara A dan B tertutup tanda T, jenis pusat apakah itu? (Jawaban: tandem center.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas dimensi drop tekanan melalui spul netral.</p>
  <h4>Keterkaitan</h4><p>Membedakan karakter beban vertikal pada Bab 9 (counterbalance dan check valve terpilot).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan open center untuk menahan lengan derek vertikal tanpa katup pengunci beban.</p>
  </details>
  <details>
  <summary><h3>C. Posisi tengah tandem (tandem center: P ke T, A dan B tertutup)</h3></summary>
  <p><strong>Catatan:</strong> Kombinasi terbaik untuk pompa tetap: pompa terbebas beban sementara silinder terkunci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan secara visual simbol tandem center dari open center dan menjelaskan kegunaannya pada beberapa katup seri.</p>
  <h4>Poin bahasan</h4><p>P dan T terhubung lurus di kotak tengah; port kerja A dan B diblokir tanda T; banyak dipakai pada unit mobil (truk derek, excavator) secara paralel/seri.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada konfigurasi tandem center, port pompa P dihubungkan langsung ke port tangki T untuk melepaskan tekanan pompa, sedangkan port kerja A dan B diblokir guna menahan posisi silinder. (Rujukan: ISO 1219-1:2012; Esposito, 2014, Bab 8.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek visual cepat: (1) cari jalur P ke T yang tersambung bebas; (2) pastikan port A dan B masing-masing memiliki tutup huruf T terpisah; (3) perhatikan bila dua katup tandem dirangkai seri untuk menghemat katup unloading.</p>
  <h4>Contoh &amp; latihan</h4><p>Unit hidrolik mesin press kecil menggunakan pompa roda gigi tetap 15 L/menit dan katup 4/3 tandem center: saat netral, oli berputar ke tangki hanya pada tekanan sekitar 3 bar sementara piston atas tetap terkunci menahan cetakan. Latihan: Pada katup 4/3 dengan P dan T terhubung lurus sementara A dan B tertutup tanda T, jenis pusat apakah itu? (Jawaban: tandem center.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kehilangan tekanan seri pada blok multi-spool mobil.</p>
  <h4>Keterkaitan</h4><p>Terhubung ke perbandingan energi terhadap pusat tertutup pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara simbol tandem center (A/B diblokir) dengan float center (P diblokir).</p>
  </details>
  <details>
  <summary><h3>D. Posisi tengah mengambang (float center: P tertutup, A dan B ke T)</h3></summary>
  <p><strong>Catatan:</strong> Menahan pompa tetap bertekanan sambil membiarkan silinder/motor meluncur bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi simbol float center dan contoh penerapannya pada mesin bajak, salju, atau pengereman motor.</p>
  <h4>Poin bahasan</h4><p>Port P diblokir tanda T; port A, B, dan T saling terhubung ke tangki; aktuator tidak menerima tekanan baru namun tidak terkunci sehingga bebas mengikuti kontur permukaan atau berhenti perlahan.</p>
  <h4>Definisi &amp; notasi</h4><p>Konfigurasi float center memblokir saluran suplai P sambil menghubungkan kedua saluran kerja A dan B ke tangki T sehingga aktuator kehilangan gaya kunci dan bebas mengambang. (Rujukan: ISO 1219-1:2012; Esposito, 2014, Bab 8.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur mengenali float center: (1) lihat sisi bawah kiri (port P) apakah bertanda T tertutup; (2) lihat port A, B, dan T apakah terhubung bersama dalam satu percabangan; (3) cocokkan dengan kebutuhan bebas-inersia motor.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor hidrolik pemutar roda gilas yang berat memakai katup 4/3 float center agar ketika diperintahkan berhenti, motor tetap dapat berputar melambat (coast-down) mengikuti inersia tanpa memecahkan pipa akibat hentakan tekanan balik. Latihan: Pada katup 4/3 dengan P dan T terhubung lurus sementara A dan B tertutup tanda T, jenis pusat apakah itu? (Jawaban: tandem center.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ukuran akumulator kejut untuk pengereman dinamis.</p>
  <h4>Keterkaitan</h4><p>Menyelesaikan pemetaan empat pusat klasik sebelum masuk ke pusat regeneratif (Subbab E).</p>
  <h4>Kesalahan umum</h4><p>Memakai closed center pada motor berinersia tinggi sehingga memicu lonjakan tekanan destruktif saat katup tiba-tiba kembali ke tengah.</p>
  </details>
  <details>
  <summary><h3>E. Posisi tengah regeneratif dan kriteria memilih pusat katup</h3></summary>
  <p><strong>Catatan:</strong> Mengenal simbol khusus untuk pemulihan aliran dan ringkasan matriks pembacaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali variasi pusat regeneratif (P, A, dan B tersambung; T tertutup) serta menyimpulkan sifat setiap simbol pusat secara cepat.</p>
  <h4>Poin bahasan</h4><p>Regenerative center (A dan B terhubung ke P untuk gerak cepat batang tunggal); matriks perbandingan 4 posisi pusat terhadap status pompa dan status silinder.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada pusat regeneratif, port suplai P dihubungkan ke kedua sisi kerja A dan B sementara jalur tangki T tertutup, memanfaatkan selisih luas efektif piston silinder batang tunggal untuk mempercepat langkah maju. (Rujukan: ISO 1219-1:2012.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan audit 4 pertanyaan untuk kotak tengah mana pun: (1) Apakah P ke T? (pompa bebas beban); (2) Apakah P tertutup? (pompa tetap bertekanan); (3) Apakah A dan B tertutup? (beban terkunci); (4) Apakah A dan B ke T? (beban mengambang).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah skema memperlihatkan port P tertutup, A dan B tertutup pada katup lain di paralelnya, maka pembaca segera tahu sistem itu mengandalkan pompa variabel atau akumulator, bukan pompa fixed tanpa unloading. Latihan: Pada katup 4/3 dengan P dan T terhubung lurus sementara A dan B tertutup tanda T, jenis pusat apakah itu? (Jawaban: tandem center.)</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung rasio kecepatan regeneratif atau gaya dorong neto (ranah Buku 08).</p>
  <h4>Keterkaitan</h4><p>Melengkapi pengetahuan katup arah sebelum masuk ke kelompok katup pengendali tekanan pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menghafal nama pusat (tandem, float) tanpa mampu melacak garis P, T, A, dan B langsung di dalam kotak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Simbol Katup Pengendali Tekanan</h2></summary>
<p><strong>Catatan:</strong> Mengenali lima keluarga katup tekanan ISO 1219-1 hanya dari letak saluran pilot, arah panah normal, dan saluran pembuangan (drain).</p>
  <details>
  <summary><h3>A. Katup pelepas tekanan (pressure relief valve) langsung dan pilot-operated</h3></summary>
  <p><strong>Catatan:</strong> Pelindung keselamatan utama sistem agar tekanan tidak melampaui batas rancang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan simbol katup relief (normal tertutup, pilot dari hulu/inlet) dari katup penurun tekanan.</p>
  <h4>Poin bahasan</h4><p>Satu kotak tunggal normal tertutup (panah menyimpang dari garis lurus); jalur pilot putus-putus ditarik dari hulu (P); pegas dapat disetel (panah diagonal pada pegas); arah aliran buangan menuju tangki (T).</p>
  <h4>Definisi &amp; notasi</h4><p>Katup pelepas tekanan (relief valve) pada kondisi normal tertutup, memperoleh sinyal pilot dari sisi hulu (masuk), dan membuka jalur aliran menuju tangki apabila tekanan hulu melampaui gaya pegas setelan. (Rujukan: ISO 1219-1:2012; Esposito, 2014, Bab 9.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Tiga ciri penentu relief valve: (1) kotak posisi normal = jalur tertutup (panah meleset dari titik pipa); (2) sinyal pilot diambil dari saluran MASUK; (3) keluaran bermuara ke simbol tangki (T).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada HPU mesin press, katup relief utama digambar tepat di cabang pompa sebelum katup 4/3 dengan pegas berpanah diagonal bertuliskan 160 bar sehingga seluruh tekanan berlebih langsung dibuang kembali ke reservoir. Latihan: Katup tekanan normal terbuka, pilot dari sisi hilir, dan memiliki drainase eksternal—katup apakah itu? (Jawaban: pressure reducing valve.)</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung ukuran orifis pegas atau overshoot tekanan transien (ranah Buku 05).</p>
  <h4>Keterkaitan</h4><p>Terhubung ke fungsi keselamatan sistem bertekanan sesuai standar ISO 4413:2010.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan panah katup relief lurus sejajar pipa seperti katup normal terbuka (reducing valve).</p>
  </details>
  <details>
  <summary><h3>B. Katup penurun tekanan (pressure reducing valve)</h3></summary>
  <p><strong>Catatan:</strong> Menjaga tekanan cabang sekunder lebih rendah dari tekanan saluran utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan simbol pressure reducing valve (normal terbuka, pilot dari hilir/outlet, drain eksternal wajib).</p>
  <h4>Poin bahasan</h4><p>Satu kotak normal terbuka (panah sejajar tepat dengan saluran masuk-keluar); sinyal pilot ditarik dari sisi HILIR (keluar); garis drainase putus-putus eksternal menuju tangki (T).</p>
  <h4>Definisi &amp; notasi</h4><p>Berlawanan dengan relief valve, katup penurun tekanan (pressure reducing valve) bersifat normal terbuka, mengambil sinyal pilot dari sisi hilir (keluar), dan memerlukan jalur drainase eksternal menuju tangki agar pegas tidak terkunci oleh tekanan balik. (Rujukan: ISO 1219-1:2012.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Tiga ciri penentu reducing valve: (1) kotak normal = panah lurus menghubungkan pipa masuk ke keluar; (2) pilot ditarik dari sisi KELUAR; (3) terdapat garis putus-putus drainase ketiga menuju tangki.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah jalur pompa 180 bar memberi daya silinder utama, sementara cabang pencekam halus membutuhkan 40 bar saja. Cabang tersebut dipasang katup reducing normal terbuka berlabel 40 bar dengan pilot dari sisi pencekam dan drain ke tangki. Latihan: Katup tekanan normal terbuka, pilot dari sisi hilir, dan memiliki drainase eksternal—katup apakah itu? (Jawaban: pressure reducing valve.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perbedaan stabilitas jenis 2-way versus 3-way reducing (ranah Buku 05).</p>
  <h4>Keterkaitan</h4><p>Membutuhkan garis drainase putus-putus yang telah dikenalkan pada Bab 2.B.</p>
  <h4>Kesalahan umum</h4><p>Tertukar membaca katup reducing sebagai katup relief karena keduanya memakai kotak tunggal dengan pegas berpanah diagonal.</p>
  </details>
  <details>
  <summary><h3>C. Katup urutan (sequence valve) dan drainase eksternal</h3></summary>
  <p><strong>Catatan:</strong> Mengatur urutan kerja dua silinder berdasarkan tercapainya tekanan tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi simbol sequence valve dari jalur keluaran menuju aktuator kedua (bukan ke tangki) dan adanya drainase eksternal.</p>
  <h4>Poin bahasan</h4><p>Normal tertutup; pilot ditarik dari sisi hulu (masuk); jalur keluaran menuju aktuator kedua (bukan tangki); drainase eksternal wajib karena keluaran bertekanan tinggi; sering dilengkapi bypass check valve internal.</p>
  <h4>Definisi &amp; notasi</h4><p>Katup urutan (sequence valve) menyerupai katup relief normal tertutup berpilot hulu, tetapi keluarannya diarahkan ke cabang aktuator kedua yang bertekanan sehingga ruang pegasnya wajib memakai saluran drainase eksternal terpisah ke tangki. (Rujukan: ISO 1219-1:2012; Esposito, 2014, Bab 9.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Cara membedakan dari relief valve: (1) lihat ke mana saluran keluar mengarah (jika ke silinder B, bukan ke tangki, maka ini sequence valve); (2) pastikan ada garis putus-putus drainase eksternal menuju simbol tangki.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mesin bor meja otomatis, silinder penjepit A dijepit dulu hingga mencapai 70 bar; tekanan itu membuka pilot sequence valve sehingga oli baru mengalir ke silinder bor B untuk turun mengebor. Latihan: Katup tekanan normal terbuka, pilot dari sisi hilir, dan memiliki drainase eksternal—katup apakah itu? (Jawaban: pressure reducing valve.)</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang sekuens tekanan ganda atau jeda waktu.</p>
  <h4>Keterkaitan</h4><p>Diperluas dengan penggunaan check valve paralel pada Bab 9 agar gerak balik bebas.</p>
  <h4>Kesalahan umum</h4><p>Melupakan jalur drainase eksternal pada sequence valve sehingga tekanan balik keluaran menjumlah dengan gaya pegas dan mengganggu ambang bukaan.</p>
  </details>
  <details>
  <summary><h3>D. Katup pelepas beban (unloading valve)</h3></summary>
  <p><strong>Catatan:</strong> Membuka aliran pompa ke tangki menggunakan sinyal pilot dari lokasi jauh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan unloading valve dari relief valve berdasarkan asal garis pilot jarak jauh (remote pilot).</p>
  <h4>Poin bahasan</h4><p>Normal tertutup; keluaran ke tangki; sinyal pilot putus-putus ditarik dari cabang/sirkuit lain (bukan langsung dari hulu katup itu sendiri); lazim pada sistem dua pompa (hi-lo circuit).</p>
  <h4>Definisi &amp; notasi</h4><p>Katup unloading bekerja normal tertutup dengan keluaran menuju tangki, namun sinyal pilotnya berasal dari saluran terpisah di tempat lain (remote pilot) sehingga mampu membongkar beban pompa berdebit besar pada tekanan hampir nol. (Rujukan: ISO 1219-1:2012.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Pengecekan asal pilot: (1) jika pilot kembali ke sisi masuk katup sendiri = relief valve; (2) jika pilot melompat panjang ke sisi pompa tekanan tinggi atau akumulator = unloading valve.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem pompa ganda (hi-lo) mesin press kayu, pompa debit besar 40 L/menit dibuang bebas ke tangki oleh unloading valve begitu sinyal pilot dari cabang pompa tekanan tinggi melampaui setelan 35 bar. Latihan: Katup tekanan normal terbuka, pilot dari sisi hilir, dan memiliki drainase eksternal—katup apakah itu? (Jawaban: pressure reducing valve.)</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung penghematan daya kW dari unloading (ranah Buku 08).</p>
  <h4>Keterkaitan</h4><p>Berpasangan erat dengan check valve pemisah sirkuit pompa ganda pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menyambungkan garis pilot unloading ke sisi masuknya sendiri sehingga salah mengidentifikasinya sebagai relief biasa.</p>
  </details>
  <details>
  <summary><h3>E. Katup penyeimbang beban (counterbalance valve)</h3></summary>
  <p><strong>Catatan:</strong> Menahan beban gravitasi vertikal agar tidak turun meluncur liar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali simbol counterbalance valve yang dilengkapi internal bypass check valve untuk mengangkat beban dengan lancar.</p>
  <h4>Poin bahasan</h4><p>Normal tertutup; keluaran ke arah tangki/katup 4/3; pilot dapat berupa internal, eksternal, atau kombinasi; dilengkapi check valve paralel berlawanan arah di dalam satu batas garis titik-strip.</p>
  <h4>Definisi &amp; notasi</h4><p>Katup counterbalance bersifat normal tertutup untuk memberikan tekanan lawan terkendali yang menahan beban jatuh, serta dibungkus garis titik-strip bersama sebuah check valve paralel agar aliran angkat bebas melewati katup saat naik. (Rujukan: ISO 1219-1:2012; Esposito, 2014, Bab 9.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek cepat simbol counterbalance: (1) cari batas titik-strip yang membungkus katup tekanan normal tertutup + check valve bypass; (2) pastikan arah check valve membuka saat fluida masuk mengangkat beban dan menutup saat beban hendak turun.</p>
  <h4>Contoh &amp; latihan</h4><p>Silinder boom crane dipasangi katup counterbalance di port cap end yang disetel 20 persen di atas tekanan akibat beban penuh sehingga boom tidak jatuh bebas meskipun selang utama menuju katup 4/3 pecah. Latihan: Katup tekanan normal terbuka, pilot dari sisi hilir, dan memiliki drainase eksternal—katup apakah itu? (Jawaban: pressure reducing valve.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rasio pilot (3:1 vs 4:1) dan instabilitas osilasi beban (ranah Buku 05).</p>
  <h4>Keterkaitan</h4><p>Menyelesaikan keluarga lima katup tekanan sebelum masuk ke katup satu arah dan katup logika pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memasang relief valve biasa di saluran balik beban tanpa check valve bypass paralel.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Simbol Katup Satu Arah (Check Valve) dan Katup Logika Dasar</h2></summary>
<p><strong>Catatan:</strong> Mempelajari bola duduk, check valve terpilot buka/tutup, shuttle valve (logika OR), dan two-pressure valve (logika AND).</p>
  <details>
  <summary><h3>A. Check valve sederhana dan check valve berpegas</h3></summary>
  <p><strong>Catatan:</strong> Dioda aliran fluida: mengalirkan bebas satu arah dan memblokir rapat arah sebaliknya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca arah aliran bebas dan arah blokir check valve melalui posisi bola terhadap dudukan kerucut V.</p>
  <h4>Poin bahasan</h4><p>Bola bulat (atau kerucut) menekan pada sudut huruf V (dudukan); aliran mendorong bola menjauhi V = terbuka bebas; aliran mendorong bola ke dalam V = tertutup rapat; simbol zig-zag pegas menandakan tekanan retak (cracking pressure).</p>
  <h4>Definisi &amp; notasi</h4><p>Check valve ISO 1219-1 digambarkan dengan lingkaran bola yang duduk pada dudukan berbentuk V; aliran dari sisi V mendorong bola menjauh (terbuka), sedangkan aliran dari sisi belakang bola menekannya erat ke dudukan V (tertutup). (Rujukan: ISO 1219-1:2012.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan 1 detik membaca arah bola: (1) bayangkan fluida sebagai dorongan panah; (2) bila dorongan masuk ke mulut corong V mendorong bola keluar, aliran LEWAT; (3) bila mendorong bola ke dalam corong V, aliran BLOKIR.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada keluaran dua pompa paralel, masing-masing jalur dilengkapi check valve berpegas 0,5 bar agar saat pompa satu berhenti untuk servis, tekanan pompa dua tidak mengalir balik memutar pompa satu ke arah berlawanan. Latihan: Pada gerbang logika pneumatik dua masukan, bila satu port saja bertekanan sudah menghasilkan keluaran ke port 2, komponen apakah itu? (Jawaban: shuttle valve / logika OR.)</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung kerugian tekanan aliran pada pegas cracking tinggi.</p>
  <h4>Keterkaitan</h4><p>Menjadi blok penyusun utama untuk katup throttle satu arah (Bab 10) dan bypassing katup tekanan (Bab 8).</p>
  <h4>Kesalahan umum</h4><p>Salah mengartikan bentuk huruf V sebagai anak panah arah aliran sehingga menggambar atau membaca aliran terbalik.</p>
  </details>
  <details>
  <summary><h3>B. Pilot-operated check valve (PO check valve)</h3></summary>
  <p><strong>Catatan:</strong> Katup satu arah yang dapat dibuka paksa menggunakan sinyal tekanan pilot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali simbol PO check valve (garis putus-putus pilot menuju bola) dan kegunaannya untuk penguncian silinder tanpa bocor.</p>
  <h4>Poin bahasan</h4><p>Check valve berpegas normal ditambah garis putus-putus yang menempel di sisi dudukan/bola; dapat berupa tipe pilot-to-open (umum) atau pilot-to-close.</p>
  <h4>Definisi &amp; notasi</h4><p>Pilot-operated check valve menambahkan saluran sinyal pilot putus-putus yang mampu menekan bola/poppet menjauhi dudukannya untuk mengizinkan aliran balik terkendali apabila sinyal tekanan pilot tercapai. (Rujukan: ISO 1219-1:2012; Esposito, 2014, Bab 9.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur memeriksa PO check valve: (1) tentukan arah blokir normal bola; (2) ikuti garis putus-putus pilot ke pipa seberang; (3) pahami bahwa saat tekanan dikirim ke sisi seberang, katup kunci otomatis terbuka melepaskan aliran balik.</p>
  <h4>Contoh &amp; latihan</h4><p>Sepasang PO check valve dipasang di depan silinder penopang mobil hidrolik agar saat katup 4/3 berada di tengah, tidak ada kebocoran mikro spul yang membuat mobil perlahan turun semalaman. Latihan: Pada gerbang logika pneumatik dua masukan, bila satu port saja bertekanan sudah menghasilkan keluaran ke port 2, komponen apakah itu? (Jawaban: shuttle valve / logika OR.)</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung rasio luas pilot terhadap luas dudukan poppet.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan katup pusat tertutup/tandem pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menganggap garis putus-putus pilot di PO check valve sebagai saluran drainase eksternal menuju tangki.</p>
  </details>
  <details>
  <summary><h3>C. Shuttle valve (fungsi logika OR)</h3></summary>
  <p><strong>Catatan:</strong> Memilih sinyal tekanan tertinggi dari dua sumber masukan terpisah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca simbol shuttle valve sebagai gerbang logika OR pada rangkaian kontrol pneumatik maupun hidrolik.</p>
  <h4>Poin bahasan</h4><p>Dua port masukan berhadapan kiri-kanan (1 dan 1), satu port keluaran tengah atas (2), bola bergeser di tengah dua dudukan V; port bertekanan lebih tinggi mendorong bola menutup port bertekanan rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>Shuttle valve (katup bolak-balik) merealisasikan fungsi logika OR fluida: sinyal tekanan masuk di port kiri ATAU port kanan akan menggeser bola untuk menutup saluran bertekanan lebih rendah dan mengalirkan fluida menuju port keluaran. (Rujukan: ISO 1219-1:2012.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Cara melacak kondisi logika: (1) periksa tekanan masukan kiri X dan kanan Y; (2) bila X aktif dan Y nol, bola bergeser ke kanan menutup Y sehingga X keluar ke atas; (3) bila keduanya aktif, tekanan tertinggi yang menang.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pintu pengaman bus pneumatik, sopir dapat membuka pintu dari tombol dasbor ATAU penumpang dari tombol darurat dekat pintu; kedua sinyal masuk ke shuttle valve sebelum menggerakkan katup utama pintu. Latihan: Pada gerbang logika pneumatik dua masukan, bila satu port saja bertekanan sudah menghasilkan keluaran ke port 2, komponen apakah itu? (Jawaban: shuttle valve / logika OR.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rangkaian gerbang logika listrik atau PLC.</p>
  <h4>Keterkaitan</h4><p>Menjadi inti logika dasar pada pembacaan skema pneumatik Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menyambungkan dua pipa masukan langsung dengan konektor T tanpa shuttle valve sehingga udara terbuang lewat port buangan katup yang tidak aktif.</p>
  </details>
  <details>
  <summary><h3>D. Two-pressure valve (fungsi logika AND)</h3></summary>
  <p><strong>Catatan:</strong> Hanya menghasilkan keluaran bila kedua masukan bertekanan hadir bersamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca simbol two-pressure valve (spul H ganda) dan membedakannya secara tegas dari shuttle valve.</p>
  <h4>Poin bahasan</h4><p>Dua port masukan berhadapan kiri-kanan, satu port keluaran atas, silinder kecil berpenghalang ganda di dalam kotak; bila hanya satu sisi aktif, tekanan itu sendiri menutup akses ke keluaran.</p>
  <h4>Definisi &amp; notasi</h4><p>Two-pressure valve (katup dua tekanan) merealisasikan fungsi logika AND pneumatik: sinyal keluaran hanya dihasilkan ketika tekanan hadir secara serentak pada port masukan kiri DAN kanan. (Rujukan: ISO 1219-1:2012.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek cepat AND vs OR: (1) bola bulat yang bergeser di antara dua corong = shuttle valve (OR); (2) blok spul persegi pendek berbentuk huruf H yang mengunci bila hanya satu sisi ditekan = two-pressure valve (AND).</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin pres potong kertas mengharuskan operator menekan dua tombol secara bersamaan dengan tangan kiri dan kanan (two-hand control); keduanya menuju two-pressure valve sehingga menekan satu tombol saja tidak dapat memicu pisau turun. Latihan: Pada gerbang logika pneumatik dua masukan, bila satu port saja bertekanan sudah menghasilkan keluaran ke port 2, komponen apakah itu? (Jawaban: shuttle valve / logika OR.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas modul keselamatan waktu serempak (0,5 detik) ISO 13851.</p>
  <h4>Keterkaitan</h4><p>Berpasangan dengan shuttle valve (Subbab C) dalam diagram kontrol pneumatik.</p>
  <h4>Kesalahan umum</h4><p>Tertukar membaca blok spul H sebagai katup pengurang tekanan atau shuttle valve OR.</p>
  </details>
  <details>
  <summary><h3>E. Quick exhaust valve (katup buang cepat)</h3></summary>
  <p><strong>Catatan:</strong> Membuang udara silinder langsung di dekat aktuator guna mempercepat langkah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali simbol quick exhaust valve yang terpasang langsung di port silinder pneumatik.</p>
  <h4>Poin bahasan</h4><p>Tiga port: masukan suplai (1), keluaran menuju silinder (2), pembuangan langsung besar ke atmosfer (3); di dalam batas titik-strip terdapat elemen penutup yang membuka jalur 2 ke 3 begitu tekanan 1 hilang.</p>
  <h4>Definisi &amp; notasi</h4><p>Quick exhaust valve adalah katup pembuangan lokal yang memotong lintasan balik panjang menuju katup arah dengan membuang udara langsung ke atmosfer tepat dari port silinder begitu tekanan suplai turun. (Rujukan: ISO 1219-1:2012.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah verifikasi lokasi: (1) cari simbol tiga port terpasang menempel pada ujung silinder pneumatik; (2) perhatikan tanda segitiga pembuangan atmosfer tepat pada port 3 katup tersebut; (3) pastikan jalur masuk dari katup 3/2 atau 5/2 menuju port 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mesin penanda cepat (stamping), silinder kerja tunggal harus melesat pulang cepat; quick exhaust valve di port cap langsung membuang udara keluar sehingga waktu siklus turun dari 1,2 detik menjadi 0,7 detik. Latihan: Pada gerbang logika pneumatik dua masukan, bila satu port saja bertekanan sudah menghasilkan keluaran ke port 2, komponen apakah itu? (Jawaban: shuttle valve / logika OR.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kebisingan suara buangan (silencer) dalam satuan desibel.</p>
  <h4>Keterkaitan</h4><p>Terhubung ke pembacaan kecepatan aktuator pneumatik dan peredam suara (silencer) pada Bab 11.D.</p>
  <h4>Kesalahan umum</h4><p>Memasang quick exhaust valve di panel kontrol jauh dari silinder sehingga tujuan memotong panjang pipa balik tidak tercapai.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Simbol Katup Pengendali Aliran (Flow Control dan Divider)</h2></summary>
<p><strong>Catatan:</strong> Membedakan cekikan tetap, throttle dapat disetel, flow control berkompensasi tekanan/suhu, dan pembagi aliran (flow divider).</p>
  <details>
  <summary><h3>A. Orifis tetap (fixed restrictor) dan katup jarum (adjustable throttle)</h3></summary>
  <p><strong>Catatan:</strong> Dua simbol dasar penyempitan aliran dengan dan tanpa panah diagonal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan hambatan aliran tetap (orifis/nozzle) dari katup cekik yang luas bukaannya dapat diputar.</p>
  <h4>Poin bahasan</h4><p>Dua garis lengkung cekung saling membelakangi (penampang menyempit); tanpa panah diagonal = orifis tetap; dengan panah diagonal 45 derajat = throttle/needle valve dapat disetel.</p>
  <h4>Definisi &amp; notasi</h4><p>Penyempitan aliran (throttle) digambar dengan sepasang busur cekung berhadapan menyerupai pinggang saluran; ketiadaan panah diagonal menyatakan orifis tetap, sementara adanya panah diagonal menyatakan bukaan dapat disetel. (Rujukan: ISO 1219-1:2012.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Pengecekan dasar: (1) periksa bentuk busur menyempit pada jalur lurus; (2) bedakan apakah efek pembatasan bergantung viskositas (busur panjang halus) atau tak bergantung viskositas/orifis tajam (dua garis segitiga lancip).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada jalur pembuangan silinder penyalur, sebuah katup jarum disetel setengah putaran sehingga laju keluar udara melambat dan pintu tidak membanting keras. Latihan: Aliran masuk ke cap end bebas melewati check valve tetapi aliran keluar dari rod end dicekik throttle—konfigurasi apakah itu? (Jawaban: meter-out.)</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung koefisien aliran Cv atau angka Reynolds pada orifis (ranah Buku 05).</p>
  <h4>Keterkaitan</h4><p>Menjadi komponen inti untuk membangun flow control satu arah pada Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Mengira katup cekik sederhana mampu menjaga kecepatan silinder konstan walaupun beban naik turun drastis.</p>
  </details>
  <details>
  <summary><h3>B. One-way flow control (meter-in versus meter-out)</h3></summary>
  <p><strong>Catatan:</strong> Kombinasi paling populer: throttle paralel dengan check valve di dalam batas titik-strip.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan secara tepat arah gerak silinder yang diperlambat (meter-in atau meter-out) dari arah duduk bola check valve.</p>
  <h4>Poin bahasan</h4><p>Throttle variabel paralel dengan check valve terbungkus garis titik-strip; aliran lewat bebas membuka bola pada satu arah, namun dipaksa melewati cekikan throttle pada arah sebaliknya.</p>
  <h4>Definisi &amp; notasi</h4><p>Katup pengatur aliran satu arah (one-way flow control) menyatukan throttle dapat disetel dan check valve dalam satu bodi titik-strip sehingga laju aliran hanya dicekik pada satu arah aliran saja. (Rujukan: ISO 1219-1:2012; Esposito, 2014, Bab 10.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur 3 detik membaca meter-in vs meter-out: (1) ikuti aliran MASUK ke ruang silinder (bila terblokir bola dan dipaksa lewat cekikan = meter-in); (2) ikuti aliran KELUAR dari ruang silinder (bila terblokir bola dan dipaksa lewat cekikan = meter-out).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada silinder pneumatik dorong horizontal, hampir selalu dipakai konfigurasi meter-out: bola check valve membuka saat udara masuk mengisi cap end, tetapi menutup saat udara keluar dari rod end sehingga gerakan silinder halus tanpa loncatan (stick-slip). Latihan: Aliran masuk ke cap end bebas melewati check valve tetapi aliran keluar dari rod end dicekik throttle—konfigurasi apakah itu? (Jawaban: meter-out.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kalkulasi penurunan tekanan atau efek pemanasan akibat cekikan (ranah Buku 08).</p>
  <h4>Keterkaitan</h4><p>Sangat sering diuji dalam latihan pembacaan skema pabrik pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Membaca arah panah bola terbalik sehingga keliru memprediksi apakah silinder melambat saat maju atau saat mundur.</p>
  </details>
  <details>
  <summary><h3>C. Flow control berkompensasi tekanan dan temperatur</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan simbol anak panah di dalam kotak pengatur untuk menjaga debit tetap stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi simbol pressure-compensated dan temperature-compensated flow control dari tanda panah vertikal dan termometer.</p>
  <h4>Poin bahasan</h4><p>Panah lurus vertikal/melintang di sebelah busur cekik (kompensasi tekanan: menjaga beda tekanan ΔP konstan); simbol termometer atau garis berlekuk (kompensasi temperatur untuk menjaga kestabilan terhadap viskositas oli).</p>
  <h4>Definisi &amp; notasi</h4><p>Penambahan panah penanda kompensasi tekanan tepat pada simbol flow control menyatakan adanya katup perata tekanan internal (compensator spool) yang menjaga debit keluaran tetap konstan meskipun tekanan beban berubah-ubah. (Rujukan: ISO 1219-1:2012.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek fitur kompensasi: (1) lihat batas kotak titik-strip; (2) adanya simbol panah vertikal di sisi orifis menyatakan kompensasi tekanan; (3) adanya tanda batang termometer kecil menyatakan kompensasi suhu.</p>
  <h4>Contoh &amp; latihan</h4><p>Meja mesin frais hidrolik yang menerima gaya potong bervariasi memakai pressure-compensated flow control agar kecepatan pemakanan tetap tepat 120 mm/menit tanpa terpengaruh fluktuasi kekerasan baja. Latihan: Aliran masuk ke cap end bebas melewati check valve tetapi aliran keluar dari rod end dicekik throttle—konfigurasi apakah itu? (Jawaban: meter-out.)</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung kurva penurunan tekanan kompensator atau efek pemuaian bodi logam.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan analisis rangkaian kontrol kecepatan hidrolik di Buku 08.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan throttle jarum biasa pada rangkaian beban berubah lalu heran melihat kecepatan maju silinder melambat saat beban naik.</p>
  </details>
  <details>
  <summary><h3>D. Pembagi dan penggabung aliran (flow divider / combiner)</h3></summary>
  <p><strong>Catatan:</strong> Menjaga sinkronisasi kecepatan dua silinder atau dua motor secara bersamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca simbol kotak flow divider dari dua jalur cabang berorifis simetris dan tautan garis putus-putus mekanis/hidrolik.</p>
  <h4>Poin bahasan</h4><p>Satu port masuk dipecah menjadi dua port keluar berlabel rasio (misalnya 50:50); dapat bertipe spul (spool divider) atau roda gigi terhubung poros bersama (gear-type rotary divider).</p>
  <h4>Definisi &amp; notasi</h4><p>Flow divider membagi satu aliran masuk menjadi dua atau lebih aliran keluar dengan perbandingan tetap (lazimnya 50:50) tanpa bergantung besar beban masing-masing cabang; tipe rotari ditandai beberapa lingkaran pompa/motor pada satu poros garis ganda. (Rujukan: ISO 1219-1:2012.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Cara mengenali tipe divider: (1) dua lingkaran terhubung satu garis poros lurus = rotary gear flow divider; (2) kotak persegi titik-strip berisi dua orifis dan panah penghubung spul = spool-type flow divider.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua silinder pengangkat pintu gerbang baja paralel disuplai lewat flow divider 50:50 sehingga kedua sisi pintu naik sejajar meskipun salah satu sisi mendapat beban angin lebih besar. Latihan: Aliran masuk ke cap end bebas melewati check valve tetapi aliran keluar dari rod end dicekik throttle—konfigurasi apakah itu? (Jawaban: meter-out.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas akumulasi galat sinkronisasi saat ujung langkah tidak di-reset.</p>
  <h4>Keterkaitan</h4><p>Dihubungkan ke pembahasan rangkaian sinkronisasi aktuator pada Buku 08.</p>
  <h4>Kesalahan umum</h4><p>Mengira sambungan pipa T biasa dapat membagi aliran 50:50 ke dua silinder yang bebannya berbeda.</p>
  </details>
  <details>
  <summary><h3>E. Katup penutup (shut-off valve / ball valve) dan bleed valve</h3></summary>
  <p><strong>Catatan:</strong> Simbol sederhana untuk isolasi perawatan dan pembuangan udara terjebak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi katup isolasi manual untuk perawatan (LOTO) dan katup buang udara (air bleed).</p>
  <h4>Poin bahasan</h4><p>Dua segitiga bertemu ujung puncak (bowtie symbol) untuk shut-off valve manual; katup 2/2 mini di titik tertinggi pipa menuju garis buang putus-putus/wadah untuk pembuangan udara.</p>
  <h4>Definisi &amp; notasi</h4><p>Simbol dua segitiga yang ujung lancipnya saling bertemu (bentuk dasi kupu-kupu) menyatakan katup penutup/isolasi (shut-off valve) yang umumnya dipakai memutus aliran saat perawatan atau isolasi energi. (Rujukan: ISO 1219-1:2012; ISO 4413:2010.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek keselamatan pemeliharaan: (1) cari simbol shut-off di hulu akumulator dan di antara pompa-tangki (saluran isap); (2) pastikan penandaan posisi penguncian (padlock/lockable) untuk prosedur LOTO.</p>
  <h4>Contoh &amp; latihan</h4><p>Di saluran isap tangki hidrolik terdapat ball valve terbuka penuh (diberi penandaan dikunci terbuka) agar pompa tidak kavitasi akibat katup tertutup tanpa sengaja saat mesin dinyalakan. Latihan: Aliran masuk ke cap end bebas melewati check valve tetapi aliran keluar dari rod end dicekik throttle—konfigurasi apakah itu? (Jawaban: meter-out.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur kerja penguncian LOTO secara administratif.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat keselamatan pembacaan unit akumulator dan HPU pada Bab 13 dan Buku 04.</p>
  <h4>Kesalahan umum</h4><p>Memasang katup penutup biasa tanpa proteksi pengunci pada jalur tekanan pompa atau melewatkan drainase tekanan akumulator.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Simbol Pengkondisian Fluida: Filter, Penukar Panas, dan Unit FRL</h2></summary>
<p><strong>Catatan:</strong> Keluarga simbol belah ketupat (diamond) ISO 1219-1 untuk menjaga kebersihan, suhu, dan pelumasan fluida hidrolik maupun pneumatik.</p>
  <details>
  <summary><h3>A. Filter hidrolik dan indikator penyumbatan (clogging indicator)</h3></summary>
  <p><strong>Catatan:</strong> Simbol belah ketupat bergaris putus-putus vertikal beserta indikator bypass dan peringatan kotor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali jenis filter hisap, filter tekan, filter balik, dan katup bypass paralel di dalam rumah filter.</p>
  <h4>Poin bahasan</h4><p>Belah ketupat diputar 45 derajat dengan satu garis vertikal putus-putus di tengah (media saring); tambahan check valve bypass berpegas paralel; simbol sakelar diferensial tekanan atau lampu/manometer penyumbatan (clogging indicator).</p>
  <h4>Definisi &amp; notasi</h4><p>Filter pada ISO 1219-1 digambar sebagai persegi belah ketupat yang dibelah garis vertikal putus-putus (elemen penyaring); bila disertai garis bypass paralel dengan check valve berpegas, elemen dilengkapi katup pengaman terhadap kebuntuan. (Rujukan: ISO 1219-1:2012; ISO 16889:2022.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pembacaan unit filter: (1) periksa lokasi filter (saluran isap, saluran tekan setelah pompa, atau saluran balik ke tangki); (2) cek keberadaan bypass valve (menghindari ledakan elemen atau kavitasi); (3) baca notasi peringkat misalnya 10 µm(c) β10 lebih dari atau sama dengan 200.</p>
  <h4>Contoh &amp; latihan</h4><p>Filter saluran balik mesin injeksi memiliki simbol belah ketupat bergaris putus-putus dengan bypass check valve 3 bar serta tanda indikator tekanan diferensial yang mengirim sinyal listrik peringatan ketika kotor sebelum bypass terbuka penuh. Latihan: Belah ketupat penukar panas dengan sepasang segitiga kecil menunjuk keluar menyatakan pendingin atau pemanas? (Jawaban: pendingin/cooler, membuang kalor.)</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung rasio beta filtrasi ISO 16889 maupun kode kebersihan oli ISO 4406 (ranah Buku 04 dan Buku 07).</p>
  <h4>Keterkaitan</h4><p>Ditempatkan dalam blok HPU lengkap pada Buku 04.</p>
  <h4>Kesalahan umum</h4><p>Mengira filter tanpa simbol bypass otomatis aman, padahal bila kotor dapat menyebabkan elemen pecah atau kavitasi pompa.</p>
  </details>
  <details>
  <summary><h3>B. Pemisah air (water separator) dan pengering udara (air dryer)</h3></summary>
  <p><strong>Catatan:</strong> Simbol pengondisi udara bertekanan untuk menghilangkan kondensat dan uap air.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan simbol filter partikel udara dari pemisah air dengan saluran drainase manual maupun otomatis.</p>
  <h4>Poin bahasan</h4><p>Belah ketupat bergaris putus-putus ditambah kantong penampung cairan di sudut bawah (garis pendek horizontal + tanda tetesan); garis keluar bawah ke panah buang (drain manual atau otomatis).</p>
  <h4>Definisi &amp; notasi</h4><p>Penambahan garis pembatas mendatar di sudut bawah belah ketupat filter menandakan pemisah air (water separator), sementara adanya segitiga pembuangan di bagian paling bawah menyatakan mekanisme drainase kondensat. (Rujukan: ISO 1219-1:2012.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek cepat drainase: (1) periksa ada tidaknya garis batas mangkuk bawah; (2) perhatikan apakah drainase dilengkapi simbol tombol manual atau pelampung otomatis (garis putus-putus ke katup kecil).</p>
  <h4>Contoh &amp; latihan</h4><p>Unit pengolahan udara utama pabrik memiliki air dryer (belah ketupat dengan simbol termal/pendingin) diikuti pemisah air otomatis (mangkuk bawah berpelampung) sebelum pipa distribusi menjangkau lini perakitan. Latihan: Belah ketupat penukar panas dengan sepasang segitiga kecil menunjuk keluar menyatakan pendingin atau pemanas? (Jawaban: pendingin/cooler, membuang kalor.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kalkulasi titik embun (dew point) atau jenis pengering refrigerasi vs adsorpsi.</p>
  <h4>Keterkaitan</h4><p>Menjadi bagian dari rangkaian penyederhanaan unit FRL pada Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menyalahartikan simbol pengering udara (air dryer) sebagai penukar panas pendingin oli hidrolik.</p>
  </details>
  <details>
  <summary><h3>C. Penukar panas: pendingin (cooler), pemanas (heater), dan pengontrol suhu</h3></summary>
  <p><strong>Catatan:</strong> Simbol belah ketupat berpanah ganda yang membedakan pelepasan dan pemasukan kalor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan simbol pendingin oli (cooler), pemanas oli (heater), dan pengontrol temperatur dua arah dari arah segitiga kecil di dalam belah ketupat.</p>
  <h4>Poin bahasan</h4><p>Belah ketupat dengan sepasang segitiga kecil mengarah KE LUAR (cooler/pendingin membuang panas); segitiga mengarah KE DALAM (heater/pemanas memasukkan panas); dua pasang segitiga keluar-masuk (pengatur suhu); garis pendingin tambahan untuk air atau kipas udara.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada ISO 1219-1, belah ketupat penukar panas dengan sepasang segitiga menunjuk keluar menyatakan pendingin (heat exchanger/cooler) yang membuang panas dari fluida, sedangkan segitiga menunjuk ke dalam menyatakan pemanas (heater). (Rujukan: ISO 1219-1:2012.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan 2 detik cooler vs heater: (1) perhatikan ujung lancip segitiga termal di dalam belah ketupat; (2) menunjuk keluar = panas keluar dari fluida = pendingin; (3) menunjuk masuk = panas masuk ke fluida = pemanas.</p>
  <h4>Contoh &amp; latihan</h4><p>Di jalur balik tangki HPU terdapat cooler udara-oli yang digambar belah ketupat bersegitiga keluar disertai simbol kipas motor listrik di luar kotak dan sakelar suhu yang menyalakan kipas saat suhu oli melampaui 55 derajat Celsius. Latihan: Belah ketupat penukar panas dengan sepasang segitiga kecil menunjuk keluar menyatakan pendingin atau pemanas? (Jawaban: pendingin/cooler, membuang kalor.)</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung kapasitas beban panas dalam kW atau koefisien perpindahan kalor (ranah Buku 04).</p>
  <h4>Keterkaitan</h4><p>Terhubung ke sistem penstabil temperatur reservoir pada Buku 04.</p>
  <h4>Kesalahan umum</h4><p>Membaca segitiga kecil di belah ketupat cooler sebagai tanda pompa atau sumber tekanan udara.</p>
  </details>
  <details>
  <summary><h3>D. Pelumas udara (lubricator) dan silencer/muffler</h3></summary>
  <p><strong>Catatan:</strong> Komponen akhir pengkondisian pneumatik sebelum dan sesudah katup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali simbol lubricator kabut oli pada jalur suplai pneumatik dan simbol peredam bising (silencer) di port buangan katup.</p>
  <h4>Poin bahasan</h4><p>Belah ketupat dengan garis tegak lurus pendek masuk dari sudut atas (lubricator kabut oli); segitiga memanjang berujung datar/kotak kecil di port buangan 3 dan 5 (silencer/muffler).</p>
  <h4>Definisi &amp; notasi</h4><p>Lubricator udara digambar dengan simbol belah ketupat yang dilengkapi garis tegak pendek di bagian atas sebagai penanda penyuntikan kabut pelumas, sedangkan peredam bising (silencer) digambar pada ujung port pembuangan atmosfer. (Rujukan: ISO 1219-1:2012.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Pengecekan pemeliharaan pneumatik: (1) pastikan apakah unit FRL memakai simbol lubricator (banyak katup modern tipe pre-lubricated justru melarang penambahan kabut oli); (2) pastikan setiap port buangan 3 dan 5 katup terpasang simbol silencer.</p>
  <h4>Contoh &amp; latihan</h4><p>Stasiun pengencang mur pneumatik memakai unit FRL dengan simbol lubricator di hilir regulator agar motor udara terus terlumasi, sementara silinder ruang bersih (cleanroom) meniadakan lubricator dan memakai silencer khusus berfilter. Latihan: Belah ketupat penukar panas dengan sepasang segitiga kecil menunjuk keluar menyatakan pendingin atau pemanas? (Jawaban: pendingin/cooler, membuang kalor.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas viskositas oli pelumas pneumatik atau spesifikasi tingkat kebisingan dB(A).</p>
  <h4>Keterkaitan</h4><p>Melengkapi daftar komponen unit layanan udara pada Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Memasang lubricator secara membabi buta pada lini pneumatik bebas-oli (oil-free) sehingga merusak gemuk pabrik asli di dalam katup.</p>
  </details>
  <details>
  <summary><h3>E. Unit FRL lengkap versus simbol ringkas (simplified symbol)</h3></summary>
  <p><strong>Catatan:</strong> Cara standar meringkas Filter, Regulator, dan Lubricator dalam satu bingkai diagram.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca baik simbol detail maupun simbol ringkas unit pelayanan udara (air service unit / FRL).</p>
  <h4>Poin bahasan</h4><p>Simbol lengkap di dalam bingkai garis titik-strip: filter + pemisah air + regulator bertekanan dengan manometer + lubricator; simbol ringkas berupa satu kotak persegi panjang panjang terbagi tiga ruang sederhana.</p>
  <h4>Definisi &amp; notasi</h4><p>ISO 1219-1 mengizinkan penggunaan simbol ringkas (simplified symbol) berbentuk persegi panjang terbagi segmen untuk unit FRL agar diagram utama yang memiliki banyak mesin tetap bersih dan mudah dibaca. (Rujukan: ISO 1219-1:2012; ISO 1219-2:2012.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah mencocokkan simbol ringkas: (1) identifikasi kode blok (lazimnya 0Z1); (2) periksa bagian detail atau lembar daftar komponen untuk mengetahui setelan tekanan regulator, mikron filter, dan keberadaan lubricator.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada skema utama mesin pengemasan, suplai udara hanya diwakili satu blok ringkas FRL bertuliskan 0Z1 (6 bar, 40 µm), sedangkan rincian jenis drain otomatis dan pelumas tercatat lengkap di lembar daftar komponen BOM. Latihan: Belah ketupat penukar panas dengan sepasang segitiga kecil menunjuk keluar menyatakan pendingin atau pemanas? (Jawaban: pendingin/cooler, membuang kalor.)</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang tata letak perpipaan distribusi udara pabrik.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembacaan blok rakitan terpadu pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengira simbol ringkas FRL tidak memiliki manometer atau relief internal regulator hanya karena tidak digambar penuh.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Simbol Penyimpan Energi: Reservoir, Akumulator, dan Tangki Udara</h2></summary>
<p><strong>Catatan:</strong> Membedakan tangki terbuka atmosfer, tangki bertekanan, serta tiga keluarga akumulator hidrolik beserta aturan keselamatannya.</p>
  <details>
  <summary><h3>A. Reservoir hidrolik (vented vs pressurized) dan penandaan level pipa</h3></summary>
  <p><strong>Catatan:</strong> Mengapa posisi ujung pipa terhadap garis atas tangki menentukan cara kerja tangki.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca simbol tangki huruf U terbuka versus tangki tertutup bertekanan serta arti pipa berakhir di atas atau di bawah permukaan cairan.</p>
  <h4>Poin bahasan</h4><p>Huruf U persegi terbuka di atas (tangki atmosfer / vented); persegi tertutup penuh (tangki bertekanan); ujung pipa menyentuh dasar atau berhenti dekat permukaan (pipa tercelup vs di atas permukaan minyak); satu tangki fisik dapat digambar ulang di banyak tempat.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada ISO 1219-1, reservoir hidrolik atmosfer digambar sebagai kotak persegi terbuka di sisi atas (seperti huruf U), dan semua simbol tangki di satu lembar diagram dengan kode sama merujuk pada satu tangki fisik tunggal. (Rujukan: ISO 1219-1:2012; ISO 1219-2:2012.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek instalasi jalur balik: (1) periksa apakah pipa balik berakhir di bawah garis permukaan minyak (mencegah busa dan aerasi); (2) periksa apakah saluran drainase kasus motor/katup masuk terpisah tanpa melewati tekanan balik filter.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah diagram memperlihatkan empat simbol huruf U (di bawah pompa, di bawah katup 4/3, di bawah katup relief, dan di jalur drainase). Keempatnya bermuara pada satu tangki fisik 150 liter yang sama dengan kode 0Z1. Latihan: Media apa yang dilambangkan oleh segitiga putih di ruang atas kapsul akumulator sistem hidrolik? (Jawaban: gas nitrogen kering bertekanan.)</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung volume tangki (3 sampai 5 kali debit pompa per menit) yang dibahas di Buku 04.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan simbol tangki ke sistem pendinginan dan filtrasi pada Buku 04.</p>
  <h4>Kesalahan umum</h4><p>Menyalahartikan lima simbol huruf U di berbagai sudut kertas sebagai lima tangki terpisah di pabrik.</p>
  </details>
  <details>
  <summary><h3>B. Akumulator hidrolik: tipe gas (bladder, piston, diaphragm), pegas, dan beban</h3></summary>
  <p><strong>Catatan:</strong> Kapsul penyimpan energi bertekanan yang membedakan media penekan fluida.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali jenis akumulator hidrolik berdasarkan simbol kecil di ruang atas kapsul lonjong (oval).</p>
  <h4>Poin bahasan</h4><p>Kontur lonjong vertikal (kapsul); garis horizontal pemisah dengan segitiga putih di atas (gas bertekanan / nitrogen); garis zig-zag (pegas); blok kotak tebal bertanda berat (beban gravitasi/weight-loaded).</p>
  <h4>Definisi &amp; notasi</h4><p>Akumulator digambar sebagai kapsul lonjong vertikal dengan satu saluran fluida di bagian bawah; media penyimpan energi ditandai di bagian atasnya memakai segitiga kosong (gas bertekanan), pegas zig-zag, atau blok pemberat. (Rujukan: ISO 1219-1:2012.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah membaca spesifikasi akumulator: (1) periksa simbol media atas (gas/pegas/beban); (2) baca label di sebelah simbol seperti V0 = 4 L dan P0 = 90 bar (nitrogen pratekanan); (3) periksa keberadaan blok pengaman isolasi dan buang tekanan di bawahnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Unit penyeimbang press hidrolik menggunakan akumulator gas 10 L bertekanan isi awal nitrogen 100 bar yang digambar dengan kapsul oval bersegitiga putih atas dan catatan jelas: isi hanya dengan nitrogen kering, dilarang memakai oksigen. Latihan: Media apa yang dilambangkan oleh segitiga putih di ruang atas kapsul akumulator sistem hidrolik? (Jawaban: gas nitrogen kering bertekanan.)</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung hukum gas politropik pengisian dan pengosongan akumulator (ranah Buku 04).</p>
  <h4>Keterkaitan</h4><p>Wajib dibaca bersama katup pengaman dan isolasi akumulator pada Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Mengira simbol segitiga putih di dalam akumulator berarti ada udara pabrik atau oksigen yang dimasukkan ke dalamnya.</p>
  </details>
  <details>
  <summary><h3>C. Blok pengaman akumulator (isolation, relief, dan manual/auto bleed)</h3></summary>
  <p><strong>Catatan:</strong> Rangkaian wajib di bawah simbol akumulator sesuai aturan keselamatan ISO 4413:2010.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi katup isolasi manual, katup pelepas tekanan, dan katup pembuangan darurat yang melindungi akumulator.</p>
  <h4>Poin bahasan</h4><p>Katup isolasi (shut-off); katup pelepas tekanan (safety relief) terkalibrasi batas atas bejana tekan; katup buang manual (dan/atau solenoid auto-bleed) menuju tangki; manometer pembaca tekanan gas/oli.</p>
  <h4>Definisi &amp; notasi</h4><p>Sesuai standar keselamatan ISO 4413, setiap akumulator hidrolik wajib memiliki sarana isolasi, pembatasan tekanan lebih, serta pembuangan energi tersimpan (discharge) menuju tangki yang aman sebelum pemeliharaan dilakukan. (Rujukan: ISO 4413:2010; ISO 1219-1:2012.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur audit keselamatan diagram akumulator: (1) pastikan ada katup relief langsung di antara akumulator dan katup isolasi; (2) pastikan ada katup pembuangan (bleed-down) ke tangki; (3) periksa adanya peringatan energi tersimpan pada skema.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebelum teknisi melepas selang di sirkuit akumulator, skema menuntun mereka memutar katup isolasi 0S1 ke posisi tutup dan membuka katup buang manual 0S2 hingga manometer 0P1 turun membaca tepat 0 bar. Latihan: Media apa yang dilambangkan oleh segitiga putih di ruang atas kapsul akumulator sistem hidrolik? (Jawaban: gas nitrogen kering bertekanan.)</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang dimensi bejana tekan atau sertifikasi inspeksi bejana (PED/ASME).</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat wajib kepatuhan terhadap keselamatan energi tersimpan pada Buku 04.</p>
  <h4>Kesalahan umum</h4><p>Mengira mematikan motor listrik pompa otomatis menghilangkan tekanan berbahaya di dalam akumulator.</p>
  </details>
  <details>
  <summary><h3>D. Tangki penerima udara pneumatik (air receiver) dan pengamanannya</h3></summary>
  <p><strong>Catatan:</strong> Simbol kapsul horizontal penerima udara bertekanan beserta perlengkapan wajib.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi tangki udara bertekanan dan tiga kelengkapan keselamatan utamanya pada skema pneumatik.</p>
  <h4>Poin bahasan</h4><p>Kontur kapsul lonjong horizontal (air receiver); katup pengaman (safety relief valve); pengukur tekanan (pressure gauge); katup pembuangan kondensat bawah (manual/auto condensate drain).</p>
  <h4>Definisi &amp; notasi</h4><p>Tangki penerima udara (air receiver) digambar sebagai kapsul lonjong mendatar bertekanan udara yang lazimnya dilengkapi simbol katup pengaman di atas, manometer di sisi, serta pembuangan kondensat air di titik terendah. (Rujukan: ISO 1219-1:2012; ISO 1219-2:2012.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pengecekan tangki penerima udara: (1) pastikan lokasi simbol tepat setelah kompresor dan pendingin awal; (2) cek keberadaan saluran pembuangan kondensat di dasar tangki; (3) cek kode tekanan desain maksimal bejana.</p>
  <h4>Contoh &amp; latihan</h4><p>Di ruang kompresor pabrik, skema menampilkan tangki penerima udara vertikal 500 L bertekanan kerja maksimum 10 bar lengkap dengan katup pelepas 10,5 bar, manometer, dan katup kuras kondensat otomatis. Latihan: Media apa yang dilambangkan oleh segitiga putih di ruang atas kapsul akumulator sistem hidrolik? (Jawaban: gas nitrogen kering bertekanan.)</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung kapasitas penyimpanan tangki udara atau laju kondensasi.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembacaan unit layanan udara (Bab 11) dan suplai cabang pneumatik (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Menggambar tangki udara bertekanan dengan simbol huruf U terbuka layaknya reservoir hidrolik atmosfer.</p>
  </details>
  <details>
  <summary><h3>E. Alat ukur dasar: manometer, termometer, flowmeter, dan sakelar tekanan</h3></summary>
  <p><strong>Catatan:</strong> Lingkaran kecil instrumen pembacaan kondisi operasi di lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan simbol alat ukur visual (analog) dari sakelar sinyal listrik (pressure/temperature switch).</p>
  <h4>Poin bahasan</h4><p>Lingkaran kecil berpanah miring (manometer/pressure gauge); lingkaran dengan simbol termometer (pengukur suhu); lingkaran dengan dua busur cekung (flowmeter); kotak kecil berpegas dengan kontak listrik (pressure switch).</p>
  <h4>Definisi &amp; notasi</h4><p>Instrumen ukur digambar sebagai lingkaran kecil: garis panah miring menyatakan penunjuk tekanan (manometer), sedangkan sakelar tekanan (pressure switch) memadukan simbol pilot tekanan berpegas dengan kontak listrik referensi silang. (Rujukan: ISO 1219-1:2012.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan membaca titik ukur: (1) cari simbol lingkaran kecil beserta titik hubung cepatnya (test point); (2) baca rentang ukur maksimum (misalnya 0 hingga 250 bar); (3) bila berupa pressure switch, catat kodenya (misalnya 1S3) untuk melacak kontaknya di diagram listrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada jalur pompa 160 bar, dipasang test point M1 di hulu katup relief, manometer 0 hingga 250 bar berperedam gliserin, serta sakelar tekanan 0B1 yang menyalakan lampu hijau jika tekanan kerja stabil di atas 120 bar. Latihan: Media apa yang dilambangkan oleh segitiga putih di ruang atas kapsul akumulator sistem hidrolik? (Jawaban: gas nitrogen kering bertekanan.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar kalibrasi instrumentasi atau transmiter sinyal 4–20 mA.</p>
  <h4>Keterkaitan</h4><p>Dipakai dalam latihan pelacakan gangguan pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengira kotak simbol sakelar tekanan hanya membaca tekanan lokal tanpa terhubung ke rangkaian listrik/PLC.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Sistem Penomoran Port Pneumatik: ISO 5599-1 dan ISO 11727</h2></summary>
<p><strong>Catatan:</strong> Menguasai aturan angka internasional pada bodi katup pneumatik agar penyambungan selang tidak pernah tertukar antara suplai, kerja, dan buang.</p>
  <details>
  <summary><h3>A. Aturan angka port utama: 1 (suplai), 2/4 (kerja), dan 3/5 (buangan)</h3></summary>
  <p><strong>Catatan:</strong> Kamus angka baku ISO 5599-1 yang menggantikan sistem huruf lama P, A, B, R, S.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan setiap angka port utama pada katup 3/2, 5/2, dan 5/3 secara otomatis tanpa melihat manual.</p>
  <h4>Poin bahasan</h4><p>1 = saluran masuk tekanan suplai (sebelumnya P); 2 dan 4 = saluran kerja keluar menuju aktuator (sebelumnya A dan B); 3 dan 5 = saluran buangan ke atmosfer (sebelumnya R dan S).</p>
  <h4>Definisi &amp; notasi</h4><p>Standar ISO 5599-1 dan ISO 11727 menetapkan kode angka untuk port katup pneumatik: angka 1 untuk suplai udara bertekanan, angka genap (2, 4) untuk port kerja ke aktuator, dan angka ganjil selain 1 (3, 5) untuk port pembuangan atmosfer. (Rujukan: ISO 5599-1:2001; ISO 11727.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Jembatan konversi cepat huruf ke angka: (1) P menjadi 1; (2) A menjadi 2 (umumnya pada sisi aktif normal) atau 4; (3) B menjadi 4 (atau 2 pada 5/2); (4) R menjadi 3; (5) S menjadi 5. Selalu cek alur panah kotak istirahat.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada katup 5/2 istirahat, tekanan masuk dari FRL ke port 1, mengalir menuju port 2 (ujung batang silinder sehingga silinder mundur), sementara sisi pangkal silinder membuang udara melalui port 4 keluar ke silencer di port 5. Latihan: Pada katup 5/2 ISO 5599-1, pulsa udara ke port pilot 14 menghubungkan suplai 1 ke port kerja mana? (Jawaban: port 4, sesuai kode dua digit 1→4.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas dimensi ulir BSP/NPT atau standar antarmuka pelat dasar manifold ISO 5599-1.</p>
  <h4>Keterkaitan</h4><p>Dipasangkan secara kontras dengan penomoran port hidrolik (ISO 9461) pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memasang suplai udara bertekanan 6 bar ke port 3 atau 5 karena mengira urutan angka selalu berurutan dari kiri ke kanan.</p>
  </details>
  <details>
  <summary><h3>B. Arti dua digit sinyal pilot: 12 dan 14 pada katup pneumatik</h3></summary>
  <p><strong>Catatan:</strong> Rahasia membaca kode dua digit: angka pertama adalah sumber, angka kedua adalah tujuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan persis jalur mana yang terbuka saat pilot 12 atau pilot 14 diberi tekanan udara.</p>
  <h4>Poin bahasan</h4><p>Pilot 12 = menghubungkan suplai 1 menuju keluaran 2; Pilot 14 = menghubungkan suplai 1 menuju keluaran 4; Pilot 10 = menutup saluran suplai 1 (tidak terhubung ke kerja).</p>
  <h4>Definisi &amp; notasi</h4><p>Sesuai ISO 5599-1 dan ISO 11727, kode pilot dua digit menyatakan perpindahan fluida yang dihasilkan: sinyal di port 12 menggeser katup sehingga suplai 1 mengalir ke port kerja 2, sedangkan sinyal di port 14 mengalirkan suplai 1 ke port kerja 4. (Rujukan: ISO 5599-1:2001; ISO 11727.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Cara membaca cepat kode dua digit: (1) pisahkan dua angkanya (12 = 1 dan 2); (2) baca kalimat logisnya: 'sinyal ini membuat port 1 terhubung ke port 2'; (3) terapkan hal sama pada 14 ('1 ke 4') dan 10 ('1 diblokir').</p>
  <h4>Contoh &amp; latihan</h4><p>Pada katup 5/2 bistabil di stasiun bor, memberi pulsa udara ke sisi 14 langsung menggeser kotak kiri sehingga udara dari 1 masuk ke 4 dan mendorong silinder bor maju. Memberi pulsa ke 12 mengembalikan aliran 1 ke 2 sehingga bor mundur. Latihan: Pada katup 5/2 ISO 5599-1, pulsa udara ke port pilot 14 menghubungkan suplai 1 ke port kerja mana? (Jawaban: port 4, sesuai kode dua digit 1→4.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perbedaan sinyal pilot internal vs suplai pilot eksternal bertekanan berbeda.</p>
  <h4>Keterkaitan</h4><p>Diterapkan saat membaca urutan diagram perpindahan langkah pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengira angka 12 dan 14 adalah nomor urutan pemasangan selang ke-12 dan ke-14 di dalam mesin.</p>
  </details>
  <details>
  <summary><h3>C. Konversi notasi lama (DIN 24300 huruf) versus ISO 5599-1 angka</h3></summary>
  <p><strong>Catatan:</strong> Penting saat merawat mesin pabrik tua buatan sebelum tahun 1990-an.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi secara aman diagram pneumatik tua berlabel huruf ke penomoran angka modern tanpa salah sambung.</p>
  <h4>Poin bahasan</h4><p>Tabel padanan: P ↔ 1; A ↔ 2 atau 4; B ↔ 4 atau 2; R ↔ 3; S ↔ 5; Z ↔ 12; Y ↔ 14; X ↔ 12 (pada katup 3/2 tunggal).</p>
  <h4>Definisi &amp; notasi</h4><p>Mesin pneumatik generasi lama banyak mengikuti penandaan huruf DIN 24300 (P, A, B, R, S, X, Y, Z) yang kemudian diselaraskan ke penomoran numerik oleh ISO 5599 dan ISO 11727 agar bebas hambatan bahasa. (Rujukan: ISO 5599-1:2001; ISO 11727.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah retrofit katup lama ke baru: (1) jangan hanya menyalin huruf-ke-angka secara mekanis; (2) selalu periksa simbol grafis kotak istirahat dan panah aktif di bodi katup baru; (3) cocokkan fungsi dorong/tarik silinder.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah mesin pengemasan Jerman 1988 menggunakan katup 5/2 berlabel P, A, B, R, S, Z, Y. Saat diganti katup ISO modern, P dipasangkan ke 1, A ke 4, B ke 2, R ke 5, S ke 3, Z ke 12, dan Y ke 14 setelah mengonfirmasi kesamaan kotak aktif. Latihan: Pada katup 5/2 ISO 5599-1, pulsa udara ke port pilot 14 menghubungkan suplai 1 ke port kerja mana? (Jawaban: port 4, sesuai kode dua digit 1→4.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas adaptor mekanis pelat dasar katup lama.</p>
  <h4>Keterkaitan</h4><p>Memastikan konsistensi saat membandingkan dengan huruf hidrolik pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan port A pada katup lama selalu sama dengan port 2 di semua merek katup 5/2 modern.</p>
  </details>
  <details>
  <summary><h3>D. Penandaan port pada katup bantu pneumatik (shuttle, AND, quick exhaust)</h3></summary>
  <p><strong>Catatan:</strong> Aturan angka seragam untuk elemen logika dan katup satu arah pneumatik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca penomoran port 1, 2, dan 3 pada katup dua tekanan, shuttle valve, dan quick exhaust valve.</p>
  <h4>Poin bahasan</h4><p>Shuttle valve (1, 1 masukan; 2 keluaran); two-pressure valve (1, 1 masukan; 2 keluaran); quick exhaust (1 suplai, 2 kerja silinder, 3 buang cepat); one-way flow control (1 masuk, 2 keluar).</p>
  <h4>Definisi &amp; notasi</h4><p>Standar penomoran pneumatik memperluas prinsip yang sama ke seluruh katup bantu: port masukan selalu berlabel 1 (terkadang 1(a) atau 1(b) untuk masukan ganda), keluaran kerja berlabel 2, dan pembuangan atmosfer berlabel 3. (Rujukan: ISO 5599-1:2001; ISO 11727.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah memverifikasi katup kecil di lapangan: (1) temukan cetakan timbul angka 1, 2, 3 di bodi logam/plastik katup; (2) arahkan port 2 tepat ke aktuator atau tahap berikutnya; (3) jangan pernah menutup port 3 kecuali dipasangi silencer.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada bodi aluminium shuttle valve terukir angka 1 di kiri, 1 di kanan, dan 2 di tengah atas; dua selang tombol tekan masuk ke kedua port 1, sedangkan keluaran ke katup pilot utama ditarik dari port 2. Latihan: Pada katup 5/2 ISO 5599-1, pulsa udara ke port pilot 14 menghubungkan suplai 1 ke port kerja mana? (Jawaban: port 4, sesuai kode dua digit 1→4.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ukuran diameter tubing (4, 6, 8, 10 mm) atau fitting push-in.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman simbol katup logika dari Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memasang selang suplai ke port 2 shuttle valve dan berharap sinyal keluar dari port 1.</p>
  </details>
  <details>
  <summary><h3>E. Studi kasus pelabelan manifold katup pneumatik multi-stasiun</h3></summary>
  <p><strong>Catatan:</strong> Membaca terminal katup modern dengan suplai bersama (common gallery) dan pembuangan terpadu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menelusuri aliran suplai bersama (1) dan buangan bersama (3, 5) pada blok manifold 4 hingga 8 katup.</p>
  <h4>Poin bahasan</h4><p>Saluran suplai bersama 1 menembus seluruh bodi manifold; port buangan bersama 3 dan 5 bermuara ke silencer besar di ujung blok; port kerja individu 2 dan 4 keluar terpisah menuju masing-masing silinder.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada blok manifold pneumatik ISO 5599-1, garis suplai 1 dan pembuangan 3/5 dihubungkan secara paralel internal melintasi seluruh stasiun katup dalam satu batas garis titik-strip, sementara port 2 dan 4 melayani masing-masing aktuator. (Rujukan: ISO 1219-2:2012; ISO 5599-1:2001.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur memeriksa manifold: (1) pastikan apakah ada pelat penutup buntu (blanking plate) untuk stasiun cadangan; (2) cek apakah ada suplai tekanan ganda (dual pressure) yang memutus galeri 1 memakai sumbat internal.</p>
  <h4>Contoh &amp; latihan</h4><p>Blok manifold 6 stasiun menggerakkan 6 silinder dengan satu pipa suplai utama 12 mm masuk ke port 1 ujung kiri, sementara port 3 dan 5 keluar menuju dua silencer sinter besar di kedua ujung blok. Latihan: Pada katup 5/2 ISO 5599-1, pulsa udara ke port pilot 14 menghubungkan suplai 1 ke port kerja mana? (Jawaban: port 4, sesuai kode dua digit 1→4.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas protokol fieldbus (IO-Link, Profinet) pada pulau katup elektronik.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan pembacaan diagram pabrik penuh pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengira udara buangan dari satu stasiun tidak akan pernah mengganggu stasiun sebelahnya saat ukuran silencer terlalu kecil atau tersumbat.</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan pola port 3/2, 4/2, 5/2, dan 5/3 dalam satu tabel baca cepat</h3></summary>
  <p><strong>Catatan:</strong> Acuan kilat mencocokkan jumlah kotak, nomor port kerja, dan jalur buangan pneumatik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali pola standar penomoran port untuk empat konfigurasi katup pneumatik paling populer tanpa menebak.</p>
  <h4>Poin bahasan</h4><p>3/2 (1 suplai, 2 kerja, 3 buang); 4/2 (1 suplai, 2 dan 4 kerja, 3 buang bersama); 5/2 (1 suplai, 2 dan 4 kerja, 3 dan 5 buang terpisah); 5/3 (sama dengan 5/2 ditambah kotak tengah tertutup, buang, atau bertekanan).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada katup 5/2 dan 5/3 ISO 5599-1, dua port pembuangan terpisah (3 dan 5) memungkinkan pengaturan kecepatan maju dan mundur secara independen memakai silencer bercekik pada masing-masing port buangan. (Rujukan: ISO 5599-1:2001; ISO 11727.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah cek cepat bodi katup: (1) hitung total lubang port utama; (2) bila 3 lubang = 3/2; (3) bila 5 lubang dan 1 koil + pegas = 5/2 monostabil; (4) bila 5 lubang dan 2 koil + 2 pegas pemusat = 5/3.</p>
  <h4>Contoh &amp; latihan</h4><p>Katup 5/3 posisi tengah exhaust (all ports exhausted) membuang udara dari port 2 ke 3 dan dari port 4 ke 5 saat kedua solenoid mati sehingga silinder penjepit dapat digeser tangan secara aman ketika mode perawatan diaktifkan. Latihan: Pada katup 5/2 ISO 5599-1, pulsa udara ke port pilot 14 menghubungkan suplai 1 ke port kerja mana? (Jawaban: port 4, sesuai kode dua digit 1→4.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ukuran debit nominal standar Qn dalam NL/menit tiap port katup.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan pneumatik ISO 5599-1 sebelum beralih ke sistem huruf hidrolik ISO 9461 pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menganggap katup 4/2 dan 5/2 selalu dapat dipertukarkan pada sistem pengatur kecepatan buangan independen.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Sistem Penomoran Port Hidrolik: ISO 9461 dan Praktik Pabrik</h2></summary>
<p><strong>Catatan:</strong> Memahami penandaan huruf klasik hidrolik (P, T, A, B, X, Y, L) beserta variasi penandaan pada pompa dan blok kartrid.</p>
  <details>
  <summary><h3>A. Arti huruf port kerja utama: P, T, A, dan B</h3></summary>
  <p><strong>Catatan:</strong> Empat huruf utama yang muncul pada hampir setiap pelat nama dan blok katup hidrolik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan secara pasti peran saluran P, T, A, dan B pada katup arah hidrolik standar industri.</p>
  <h4>Poin bahasan</h4><p>P = saluran masuk tekanan dari pompa (pressure); T = saluran balik ke tangki (tank/return); A dan B = saluran kerja menuju silinder atau motor hidrolik.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam sistem hidrolik industri (ISO 9461 dan konvensi grafis ISO 1219), port katup arah diberi tanda huruf: P untuk tekanan masuk pompa, T untuk jalur balik tangki, serta A dan B untuk port kerja menuju aktuator. (Rujukan: ISO 9461; ISO 1219-1:2012.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Pengecekan sambungan di blok subplate: (1) cari kode huruf terukir pada sisi pelat bawah (subplate); (2) pastikan P menghadap jalur tekanan dari pompa; (3) pastikan T menuju jalur balik filter tangki yang tidak bertekanan tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah katup hidrolik Cetop 3 (ISO 4401 ukuran 03) terpasang pada subplate dengan lubang berukir P (bawah), T (atas), A (kiri), dan B (kanan); tertukar memasang P dan T dapat merusak seal ruang spul katup. Latihan: Pada motor hidrolik dua arah, ke mana jalur bocoran berlabel L wajib bermuara? (Jawaban: langsung ke tangki reservoir tanpa tekanan balik jalur T.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas dimensi pola baut dudukan Cetop/ISO 4401.</p>
  <h4>Keterkaitan</h4><p>Menjadi pasangan pembanding langsung bagi sistem angka pneumatik (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Menukar saluran A dan B dengan mengira tidak berdampak; pada silinder vertikal atau sirkuit ber-PO check valve, penukaran dapat membalik logika keselamatan.</p>
  </details>
  <details>
  <summary><h3>B. Saluran pilot eksternal (X) dan drainase eksternal (Y / L)</h3></summary>
  <p><strong>Catatan:</strong> Tiga huruf penting untuk katup pilot-operated, katup tekanan, dan motor hidrolik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi secara tepat peran port X, Y, dan L serta konsekuensi fatal bila tersumbat.</p>
  <h4>Poin bahasan</h4><p>X = sinyal pilot masuk eksternal (external pilot); Y = drainase eksternal dari ruang pegas katup (external drain); L = jalur bocoran kasus pompa atau motor (case drain / leakage).</p>
  <h4>Definisi &amp; notasi</h4><p>Huruf tambahan X, Y, dan L pada diagram hidrolik memisahkan jalur kendali berdebit kecil dari saluran daya: X memasok tekanan pilot eksternal, Y mengalirkan drainase pegas katup tanpa tekanan balik, dan L mengembalikan bocoran bodi pompa/motor langsung ke tangki. (Rujukan: ISO 9461; ISO 1219-1:2012.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan emas drainase Y dan L: (1) ikuti garis putus-putus dari port Y atau L; (2) pastikan jalur bermuara LANGSUNG ke tangki di bawah permukaan oli; (3) hindari menyatukannya dengan jalur balik T bertekanan agar seal poros tidak meletus.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mesin press 250 bar, katup arah utama ukuran NG16 memiliki port X yang dipasok tekanan pilot terpisah 50 bar dan port Y yang ditarik langsung melalui pipa baja tersendiri menuju bagian atas tangki reservoir. Latihan: Pada motor hidrolik dua arah, ke mana jalur bocoran berlabel L wajib bermuara? (Jawaban: langsung ke tangki reservoir tanpa tekanan balik jalur T.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan ukuran pipa drainase terhadap viskositas dingin.</p>
  <h4>Keterkaitan</h4><p>Menegaskan kembali pentingnya garis putus-putus dari Bab 2.B.</p>
  <h4>Kesalahan umum</h4><p>Menyambungkan saluran drainase kasus L motor hidrolik ke saluran balik T sehingga tekanan balik T merusak sil poros motor.</p>
  </details>
  <details>
  <summary><h3>C. Penandaan port pada pompa dan motor: S, P/A/B, dan D/L</h3></summary>
  <p><strong>Catatan:</strong> Huruf khusus yang tercetak di rumah aluminium atau besi cor mesin putar hidrolik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca port isap (S), port tekan (P atau A/B), dan drainase (D atau L) pada pompa maupun motor.</p>
  <h4>Poin bahasan</h4><p>S (suction / inlet dari tangki ke pompa); P atau B (tekanan keluar pompa); A dan B (kedua port kerja bolak-balik pada motor/pompa dua arah); D atau L (drainase kasus).</p>
  <h4>Definisi &amp; notasi</h4><p>Penandaan port pada mesin putar hidrolik umumnya memakai S untuk saluran isap pompa bertekanan rendah (berukuran lebih besar), P untuk keluaran tekan pompa, serta L atau D untuk port drainase kasus di titik tertinggi rumah mesin. (Rujukan: ISO 9461; ISO 1219-1:2012.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah verifikasi arah pemasangan pompa/motor: (1) pastikan port isap S berukuran diameter lebih besar dan menghadap ke tangki; (2) pastikan port drainase L berada di sisi paling atas bodi agar rumah selalu penuh oli pelumas; (3) cocokkan panah putaran poros di rumah.</p>
  <h4>Contoh &amp; latihan</h4><p>Pompa piston aksial 45 cc/rev dipasang dengan port S berdiameter 1,5 inci terhubung ke tangki melalui katup bola terbuka, port P berflensa SAE keluar menuju manifold utama, dan port L teratas mengalir bebas kembali ke reservoir. Latihan: Pada motor hidrolik dua arah, ke mana jalur bocoran berlabel L wajib bermuara? (Jawaban: langsung ke tangki reservoir tanpa tekanan balik jalur T.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemasangan kopling fleksibel atau toleransi keselarasan poros.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembacaan simbol mesin putar dari Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Memasang pompa piston dengan port drainase L menghadap ke bawah sehingga rumah bantalan kering terisi udara dan aus prematur.</p>
  </details>
  <details>
  <summary><h3>D. Port ukur uji (M / test point) dan kode port pada katup kartrid</h3></summary>
  <p><strong>Catatan:</strong> Mengenali titik ukur cepat di blok manifold dan angka pada katup sisipan (slip-in cartridge).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca port ukur tekanan M/G dan memahami mengapa katup kartrid memakai angka port 1, 2, 3, dan 4.</p>
  <h4>Poin bahasan</h4><p>M atau MP = titik sambung manometer/uji tekanan (measuring port); pada katup kartrid ulir (screw-in cartridge), port dihitung dari ujung hidung (1) naik ke samping bodi (2, 3, 4).</p>
  <h4>Definisi &amp; notasi</h4><p>Port berlabel M atau MP pada blok hidrolik menandakan titik uji tekanan (test point), sedangkan katup kartrid ulir mengikuti penomoran geometri dari ujung bawah (port 1) menuju port samping berikutnya (2, 3) sesuai konfigurasi pabrikan. (Rujukan: ISO 1219-1:2012; Esposito, 2014, Bab 9.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pengecekan titik uji: (1) cari kode M1, M2 pada skema sebelum memasang selang pengukur tekanan; (2) cocokkan dengan batas tekanan kerja komponen di cabang itu; (3) pastikan menggunakan kopling uji cepat bertekanan sesuai rating.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk memeriksa apakah pompa atau katup relief yang bermasalah pada mesin injeksi, teknisi membaca titik ukur M1 (keluaran pompa) dan membandingkannya dengan M2 (tekanan setelah katup reducing). Latihan: Pada motor hidrolik dua arah, ke mana jalur bocoran berlabel L wajib bermuara? (Jawaban: langsung ke tangki reservoir tanpa tekanan balik jalur T.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain rongga mesin (cavity tooling) katup kartrid.</p>
  <h4>Keterkaitan</h4><p>Mendukung prosedur pelacakan gangguan di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengira angka port 1 dan 2 pada katup kartrid hidrolik selalu identik artinya dengan kode port pneumatik ISO 5599.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan ringkas ISO 5599-1 (pneumatik) vs ISO 9461 (hidrolik)</h3></summary>
  <p><strong>Catatan:</strong> Tabel pembeda cepat dua bahasa penomoran agar tidak tertukar di lapangan mekatronika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyandingkan kode port udara bertekanan dan oli bertekanan pada satu layar referensi kerja.</p>
  <h4>Poin bahasan</h4><p>Suplai (1 vs P); kerja (2, 4 vs A, B); buangan (3, 5 vs T); pilot (12, 14 vs X); drainase (tidak lazim vs Y, L); uji tekanan (jarang/port 1 vs M).</p>
  <h4>Definisi &amp; notasi</h4><p>Meskipun standar simbol grafis ISO 1219 menyatukan bentuk kotak dan panah, penandaan port fisik memisahkan dunia pneumatik (sistem angka ISO 5599-1/11727) dari hidrolik (sistem huruf P, T, A, B, X, Y, L menurut ISO 9461). (Rujukan: ISO 5599-1:2001; ISO 9461; ISO 1219-1:2012.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan praktis insinyur mekatronika: (1) jika melihat angka 1–5 dan 12/14, langsung rujuk peta pneumatik; (2) jika melihat huruf P, T, A, B, X, Y, L, langsung rujuk peta hidrolik; (3) selalu periksa warna segitiga energi sebagai konfirmasi ganda.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mesin perakitan otomatis hibrida (pneumatik untuk penjepit cepat, hidrolik untuk pres berat), dua blok diagram berdampingan dengan tegas memisahkan kode 1–5 di sisi kiri dan kode P, T, A, B di sisi kanan. Latihan: Pada motor hidrolik dua arah, ke mana jalur bocoran berlabel L wajib bermuara? (Jawaban: langsung ke tangki reservoir tanpa tekanan balik jalur T.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penomoran jalur listrik atau kabel solenoid PLC.</p>
  <h4>Keterkaitan</h4><p>Mengikat Bab 13 dan Bab 14 sebelum melangkah ke kode identifikasi komponen ISO 1219-2 di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan label A/B dengan 2/4 pada gambar diagram hibrida yang sama tanpa legenda yang jelas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Kode Identifikasi Komponen dan Hierarki Sirkuit (ISO 1219-2)</h2></summary>
<p><strong>Catatan:</strong> Memahami kode seperti 1A1, 1V2, 1S1, 0Z1, serta pembagian nomor grup sirkuit agar satu komponen di kertas cepat ditemukan di mesin.</p>
  <details>
  <summary><h3>A. Anatomi kode identifikasi ISO 1219-2 (Grup – Kode – Urutan)</h3></summary>
  <p><strong>Catatan:</strong> Format baku identifikasi unik setiap elemen dalam diagram multi-aktuator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan setiap bagian kode seperti 2V1 atau 0P2 ke nomor sirkuit, kelas fungsi, dan urutan komponen.</p>
  <h4>Poin bahasan</h4><p>Format klasik: [Nomor Grup].[Huruf Kelas][Nomor Urut] (misalnya 0Z1, 1A1, 1V1, 1S2); pemisahan instalasi atau nomor rangkaian opsional untuk mesin besar.</p>
  <h4>Definisi &amp; notasi</h4><p>ISO 1219-2:2012 menetapkan kode identifikasi komponen untuk menautkan setiap simbol di diagram secara unik ke daftar komponen dan label fisik di mesin, lazimnya menggunakan kombinasi nomor sirkuit, kode huruf fungsi, dan nomor urut. (Rujukan: ISO 1219-2:2012.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah dekode instan: (1) angka pertama = sirkuit/grup kerja (0 = suplai daya bersama; 1, 2, 3 = grup silinder/aktuator masing-masing); (2) huruf tengah = jenis komponen; (3) angka belakang = nomor urut elemen dalam grup itu.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mesin bor tiga stasiun, kode 2V3 berarti elemen katup (V) nomor urut 3 yang mengendalikan grup aktuator kedua (2), sedangkan 0Z1 adalah unit daya bersama (0) penyiapan fluida (Z). Latihan: Terjemahkan kode ISO 1219-2 berikut: 2A1 dan 0Z1. (Jawaban: 2A1 = aktuator silinder ke-1 pada grup 2; 0Z1 = unit suplai/pengkondisian bersama grup 0.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar penandaan tag pabrik penuh IEC 81346 secara menyeluruh.</p>
  <h4>Keterkaitan</h4><p>Menjadi bahasa universal saat membaca daftar material (BOM) dan referensi silang pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nomor urut acak (1, 2, 3, ... 45) di seluruh skema tanpa mengelompokkannya per grup aktuator.</p>
  </details>
  <details>
  <summary><h3>B. Arti huruf kelas komponen: P, A, M, V, S, B, dan Z</h3></summary>
  <p><strong>Catatan:</strong> Tabel huruf standar untuk langsung menebak fungsi komponen dari kodenya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi fungsi umum sebuah komponen hanya dari huruf kode ISO 1219-2 dalam daftar suku cadang.</p>
  <h4>Poin bahasan</h4><p>P = pompa/kompresor (juga alat ukur pada konvensi lama); A = aktuator linier/silinder; M = motor penggerak; V = katup (arah/tekanan/aliran); S = sakelar/sinyal kontrol/tombol manual; B = sensor/transduser; Z = perlengkapan tambahan/FRL/filter/akumulator.</p>
  <h4>Definisi &amp; notasi</h4><p>Kode huruf fungsi ISO 1219-2 mengelompokkan elemen utama daya fluida agar seragam antar-proyek: contoh lazim industri meliputi P (pompa), M (motor), V (katup), A (aktuator), S (elemen sinyal/tombol), B (sensor), dan Z (unit bantu/pengkondisian). (Rujukan: ISO 1219-2:2012.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur memeriksa konsistensi kode: (1) pastikan semua silinder memakai huruf konsisten; (2) periksa blok legenda kode huruf di lembar awal diagram karena sebagian pabrikan Jerman/Eropa memodifikasi huruf tertentu (seperti V untuk katup atau Y untuk koil listrik).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada daftar pesanan suku cadang tertulis 1A1 (silinder 63×200), 1V1 (katup 5/2), 1V2 (one-way flow control), 1S1 (limit valve pangkal), 1S2 (limit valve ujung), dan 0Z1 (unit FRL). Latihan: Terjemahkan kode ISO 1219-2 berikut: 2A1 dan 0Z1. (Jawaban: 2A1 = aktuator silinder ke-1 pada grup 2; 0Z1 = unit suplai/pengkondisian bersama grup 0.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membandingkan setiap variasi huruf pabrikan lokal di luar pedoman ISO 1219-2.</p>
  <h4>Keterkaitan</h4><p>Dihubungkan ke konvensi koil listrik Y dan sensor B pada Bab 1.E.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tabel legenda huruf di halaman 1 dokumen pabrik lalu menebak arti huruf P atau S secara keliru.</p>
  </details>
  <details>
  <summary><h3>C. Penomoran grup 0 (suplai) dan penomoran sub-grup aktuator 1, 2, 3</h3></summary>
  <p><strong>Catatan:</strong> Cara logis memecah mesin berpuluh-puluh silinder menjadi klaster kecil yang rapi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan komponen suplai bersama (grup 0) dari komponen milik stasiun kerja tertentu (grup 1, 2, 3).</p>
  <h4>Poin bahasan</h4><p>Grup 0 = HPU, tangki, kompresor, FRL, pendingin, akumulator utama; Grup 1 = silinder A beserta seluruh katup dan sensornya; Grup 2 = silinder B beserta kontrolnya; dan seterusnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam tata letak ISO 1219-2, elemen pembangkitan dan pengkondisian energi bersama dikumpulkan pada grup 0 di bagian kiri/bawah, sementara setiap unit aktuator kerja membentuk kolom vertikal bernomor grup 1, 2, 3, dan seterusnya. (Rujukan: ISO 1219-2:2012.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan penomoran kolom: (1) mulai dari kiri ke kanan mengikuti urutan kerja mesin; (2) beri semua komponen di kolom 1 awalan 1 (1A1, 1V1, 1S1); (3) jika sebuah tombol darurat melayani semua kolom, masukkan ke grup 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin pemotong pipa otomatis memiliki 1 unit FRL (0Z1), katup pembuang darurat (0V1), penjepit (grup 1), pendorong (grup 2), dan gergaji (grup 3); saat gergaji macet, teknisi langsung menuju lembar atau kolom berawalan angka 3. Latihan: Terjemahkan kode ISO 1219-2 berikut: 2A1 dan 0Z1. (Jawaban: 2A1 = aktuator silinder ke-1 pada grup 2; 0Z1 = unit suplai/pengkondisian bersama grup 0.)</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang alur urutan kerja mesin (ranah Buku 08 dan Buku 10).</p>
  <h4>Keterkaitan</h4><p>Membantu penyusunan tata letak diagram vertikal pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan sensor atau katup milik silinder kedua ke dalam nomor grup pertama karena letaknya secara fisik berdekatan di mesin.</p>
  </details>
  <details>
  <summary><h3>D. Menghubungkan kode di diagram ke label fisik (tagging) di lapangan</h3></summary>
  <p><strong>Catatan:</strong> Fungsi akhir sistem penomoran: pemeliharaan cepat dan aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan tanda kode di diagram menjadi pelat label fisik yang terpasang di samping komponen mesin.</p>
  <h4>Poin bahasan</h4><p>Setiap komponen fisik (katup, sensor, silinder, selang) wajib diberi tag identifikasi tahan oli yang persis sama dengan kode ISO 1219-2 di skema; kode selang membantu perakitan ulang.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesesuaian 1-ke-1 antara kode identifikasi pada diagram rangkaian ISO 1219-2 dan pelat penanda fisik (nameplate/tag) di mesin adalah syarat dasar keselamatan operasi dan efisiensi pemeliharaan. (Rujukan: ISO 1219-2:2012; ISO 4413:2010.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur audit lapangan (as-built verification): (1) bawa diagram terbaru; (2) periksa satu per satu komponen utama dan pastikan tag fisiknya terbaca jelas; (3) tandai bila ada perubahan komponen tanpa pembaruan diagram (redline).</p>
  <h4>Contoh &amp; latihan</h4><p>Saat katup 2V2 bocor, operator menyebut kode 2V2 via radio ke gudang; teknisi mencari pelat logam bertuliskan 2V2 di manifold belakang dan membandingkannya dengan daftar BOM untuk membawa segel pengganti yang tepat. Latihan: Terjemahkan kode ISO 1219-2 berikut: 2A1 dan 0Z1. (Jawaban: 2A1 = aktuator silinder ke-1 pada grup 2; 0Z1 = unit suplai/pengkondisian bersama grup 0.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas bahan stiker tahan kimia atau sistem pencetakan label termal.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan aturan pembaruan dokumen as-built di Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Menempelkan label hanya pada bodi katup yang bisa dilepas (bukan pada dudukan tetap), sehingga saat katup ditukar kode komponen menjadi hilang atau tertukar.</p>
  </details>
  <details>
  <summary><h3>E. Daftar komponen (BOM) dan tabel informasi teknis pendamping</h3></summary>
  <p><strong>Catatan:</strong> Membaca tabel pasangan skema yang memuat ukuran silinder, setelan tekanan, dan nomor suku cadang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan daftar komponen untuk mendapatkan data spesifikasi fisik yang sengaja tidak digambar di dalam simbol.</p>
  <h4>Poin bahasan</h4><p>Kolom wajib BOM: Kode Item, Jumlah (Qty), Nama/Deskripsi Fungsi, Data Teknis Kunci (diameter, langkah, tekanan setel), Pabrikan &amp; Nomor Suku Cadang (Part No.).</p>
  <h4>Definisi &amp; notasi</h4><p>Sesuai ISO 1219-2:2012, setiap diagram wajib disertai daftar komponen (parts list) yang mencantumkan kode item, deskripsi, pabrikan, dan spesifikasi teknis yang tidak dapat diekspresikan oleh simbol grafis semata. (Rujukan: ISO 1219-2:2012.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur membaca pasangan skema-BOM: (1) temukan simbol pada skema (misalnya 1V4, katup relief); (2) catat kodenya; (3) buka tabel BOM untuk melihat tekanan bukaan (120 bar), ukuran ulir (G 3/8), dan merek/tipe.</p>
  <h4>Contoh &amp; latihan</h4><p>Simbol 1A1 di diagram hanya berupa persegi panjang ganda. Saat membuka BOM, teknisi langsung mengetahui spesifikasinya: silinder ganda Ø50 × 250 mm, batang Ø28 mm, peredam ganda dapat disetel, magnet piston terpasang. Latihan: Terjemahkan kode ISO 1219-2 berikut: 2A1 dan 0Z1. (Jawaban: 2A1 = aktuator silinder ke-1 pada grup 2; 0Z1 = unit suplai/pengkondisian bersama grup 0.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem pengadaan ERP atau harga komponen.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan latihan rekonstruksi penuh pada Bab 19 dan Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Menggambar spesifikasi panjang dan merek secara berdesakan di samping setiap simbol hingga membuat skema penuh sesak dan tidak terbaca.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Aturan Tata Letak Diagram Rangkaian Pabrik (ISO 1219-2)</h2></summary>
<p><strong>Catatan:</strong> Cara profesional menyusun aliran daya dari bawah ke atas, penataan blok manifold, dan penempatan legenda serta blok judul.</p>
  <details>
  <summary><h3>A. Hierarki aliran energi vertikal: suplai bawah, kontrol tengah, aktuator atas</h3></summary>
  <p><strong>Catatan:</strong> Standar emas tata letak yang membuat skema dapat dipindai dalam hitungan detik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun ulang dan membaca tingkat fungsional diagram daya fluida dari bawah menuju atas.</p>
  <h4>Poin bahasan</h4><p>Lapisan 1 (paling bawah): unit suplai energi (pompa, tangki, kompresor, FRL); Lapisan 2 (tengah bawah): pemrosesan sinyal/logika; Lapisan 3 (tengah atas): katup kendali daya akhir (4/3, 5/2); Lapisan 4 (paling atas): aktuator (silinder/motor).</p>
  <h4>Definisi &amp; notasi</h4><p>Tata letak baku ISO 1219-2 menempatkan aliran energi dari bawah ke atas: unit pembangkit daya berada di bagian terbawah, elemen pemroses sinyal dan katup utama di tengah, serta seluruh aktuator kerja berjajar horizontal di bagian paling atas. (Rujukan: ISO 1219-2:2012.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur cepat memindai lembar baru: (1) arahkan mata ke kiri bawah untuk mengetahui tekanan kerja dan jenis sumber energi; (2) sapu ke atas untuk menghitung jumlah aktuator; (3) telusuri kolom tengah dari atas ke bawah untuk memahami pengendali setiap aktuator.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada satu lembar A3 mesin press pneumatik, tiga silinder berjajar rapi di baris teratas, tiga katup 5/2 tepat di bawahnya, katup logika OR/AND di baris menengah, tombol start dan FRL berada di baris bawah. Latihan: Pada tata letak vertikal ISO 1219-2, di lapisan mana unit FRL dan aktuator silinder ditempatkan? (Jawaban: suplai/FRL paling bawah, aktuator paling atas.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tata letak fisik 3D pemasangan mesin di lantai produksi.</p>
  <h4>Keterkaitan</h4><p>Memudahkan pembacaan skema multi-halaman pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menggambar aktuator tersebar acak di kiri dan kanan bawah sehingga jalur pipa saling melompat kusut.</p>
  </details>
  <details>
  <summary><h3>B. Penempatan jalur suplai P/1 dan jalur balik T/3/5 secara rapi</h3></summary>
  <p><strong>Catatan:</strong> Menghindari jalur silang berlebihan dengan rel tekanan dan rel tangki horizontal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca dan menata rel distribusi tekanan horizontal yang melayani banyak katup paralel.</p>
  <h4>Poin bahasan</h4><p>Rel suplai tekanan horizontal digambar utuh di bawah barisan katup daya; rel balik tangki horizontal sedikit di bawah rel suplai; simbol tangki ulang dapat dipakai di titik balik lokal agar garis tidak terlalu panjang.</p>
  <h4>Definisi &amp; notasi</h4><p>Penggunaan saluran distribusi bersama (header/gallery) horizontal dan pengulangan simbol reservoir atau sumber suplai lokal mengurangi persimpangan garis sehingga keterbacaan skema meningkat tajam. (Rujukan: ISO 1219-2:2012.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah memeriksa rel distribusi: (1) pastikan setiap katup mengambil suplai dari rel tekanan utama yang jelas titik sambungnya (titik hitam); (2) pastikan saluran balik bermuara ke rel tangki bertekanan rendah yang tidak tercampur jalur drainase kasus.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu unit HPU 160 bar memasok 5 blok katup 4/3 melalui satu garis tebal horizontal berlabel P dan menampung oli balik pada garis paralel berlabel T yang bermuara ke filter balik tangki. Latihan: Pada tata letak vertikal ISO 1219-2, di lapisan mana unit FRL dan aktuator silinder ditempatkan? (Jawaban: suplai/FRL paling bawah, aktuator paling atas.)</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung diameter pipa header terhadap kecepatan aliran fluida.</p>
  <h4>Keterkaitan</h4><p>Menguatkan disiplin titik silang garis pada Bab 2.D.</p>
  <h4>Kesalahan umum</h4><p>Menarik satu garis tipis panjang melingkari tepi kertas berkali-kali padahal pengulangan simbol tangki atau label referensi diizinkan standar.</p>
  </details>
  <details>
  <summary><h3>C. Menggambar batas rakitan dan blok manifold (garis titik-strip)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan komponen mana saja yang berada di dalam satu blok baja bor atau kotak panel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi batas fisik manifold hidrolik, kotak panel operator, dan blok katup terpadu dari bingkai garis titik-strip.</p>
  <h4>Poin bahasan</h4><p>Garis tipis titik-strip mengelilingi sekelompok simbol (enclosure boundary); saluran yang menembus garis batas diberi kode port eksternal (P, T, A1, B1, X, Y) tepat di titik tembusnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Garis batas titik-strip (chain-thin line) ISO 1219-1/2 menandakan batas fisik sebuah unit rakitan, manifold bor terpadu, atau kabinet kontrol; setiap port yang keluar dari batas tersebut diberi label sambungan fisik. (Rujukan: ISO 1219-2:2012.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek batasan manifold: (1) telusuri kontur garis titik-strip tertutup; (2) catat semua simbol internal yang tidak memiliki pipa luar; (3) perhatikan label port tepat di batas garis karena di situlah pipa/selang eksternal dipasang teknisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Blok manifold pemotong baja membungkus 1 katup relief, 1 katup 4/3, dan 2 PO check valve dalam satu bingkai titik-strip berlabel 1Z1. Hanya 4 sambungan luar (P, T, A1, B1) yang menembus batas untuk dihubungkan ke selang. Latihan: Pada tata letak vertikal ISO 1219-2, di lapisan mana unit FRL dan aktuator silinder ditempatkan? (Jawaban: suplai/FRL paling bawah, aktuator paling atas.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas gambar pemesinan saluran internal 3D manifold.</p>
  <h4>Keterkaitan</h4><p>Sangat membantu saat membedakan kebocoran dalam blok versus kebocoran sambungan luar di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mencari sambungan pipa eksternal untuk jalur internal di antara dua katup yang sama-sama berada di dalam satu batas manifold.</p>
  </details>
  <details>
  <summary><h3>D. Blok judul (title block), zona grid, dan tabel revisi dokumen</h3></summary>
  <p><strong>Catatan:</strong> Informasi metadata penting yang wajib dibaca sebelum mulai menganalisis simbol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa keabsahan versi dokumen, skala sistem, tekanan kerja maksimum, dan zona koordinat lembar.</p>
  <h4>Poin bahasan</h4><p>Blok judul: judul mesin, nomor dokumen, nama perancang, tanggal, versi revisi (Rev. A/B/C); tepi lembar dibagi grid kolom (1, 2, 3...) dan baris (A, B, C...) untuk lokasi cepat.</p>
  <h4>Definisi &amp; notasi</h4><p>Sesuai aturan dokumentasi ISO 1219-2:2012, setiap lembar diagram wajib memiliki blok judul identitas, catatan revisi terkini, serta bingkai koordinat zona (huruf baris dan angka kolom) guna mempermudah referensi silang. (Rujukan: ISO 1219-2:2012.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar cek wajib 15 detik sebelum menyentuh mesin: (1) pastikan edisi revisi paling akhir di blok judul; (2) baca catatan tekanan kerja nominal dan jenis fluida (misalnya ISO VG 46); (3) periksa jumlah total halaman (misal Lembar 2 dari 5).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebelum menukar selang mesin press, teknisi memeriksa blok judul dan menemukan dokumen sudah berada di Revisi D dengan catatan perubahan: penambahan katup relief sekunder 1V5 di zona 3B. Latihan: Pada tata letak vertikal ISO 1219-2, di lapisan mana unit FRL dan aktuator silinder ditempatkan? (Jawaban: suplai/FRL paling bawah, aktuator paling atas.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur pengendalian dokumen ISO 9001 secara administratif.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat mutlak penggunaan referensi silang antarlembar pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengerjakan perbaikan lapangan memakai cetakan skema Revisi A yang sudah usang sementara mesin telah dimodifikasi ke Revisi D.</p>
  </details>
  <details>
  <summary><h3>E. Penandaan kondisi operasi dan diagram urutan langkah pendamping</h3></summary>
  <p><strong>Catatan:</strong> Membaca tabel status dan diagram perpindahan langkah (displacement-step diagram).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan pembacaan simbol skematik dengan diagram langkah posisi aktuator (A+, B+, B-, A-).</p>
  <h4>Poin bahasan</h4><p>Diagram perpindahan langkah menampilkan sumbu waktu/langkah di sumbu mendatar dan posisi silinder (0 = masuk, 1 = keluar) di sumbu tegak; garis sinyal menghubungkan pemicu sensor ke gerakan berikutnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Diagram perpindahan langkah (displacement-step diagram) melengkapi skema ISO 1219-2 dengan memperlihatkan urutan waktu gerak setiap aktuator dan titik pemicu sinyal sensor secara grafis. (Rujukan: ISO 1219-2:2012; Esposito, 2014, Bab 10.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Cara membaca diagram langkah: (1) ikuti nomor langkah 1, 2, 3, 4 dari kiri ke kanan; (2) lihat garis miring naik (maju/extend), garis datar atas (diam di luar), garis miring turun (mundur/retract); (3) ikuti garis sinyal dari sudut titik ujung ke gerakan selanjutnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Siklus mesin pengebor: Langkah 1–2 silinder penjepit 1A1 maju (A+), menyentuh sensor 1S2 yang memicu silinder bor 2A1 turun (B+), lalu kembali (B-) menyentuh 2S1 yang melepas penjepit (A-). Latihan: Pada tata letak vertikal ISO 1219-2, di lapisan mana unit FRL dan aktuator silinder ditempatkan? (Jawaban: suplai/FRL paling bawah, aktuator paling atas.)</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang metode kaskade atau pemrograman PLC sekuensial (ranah Buku 08 dan Buku 10).</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan utama menuju studi kasus pembacaan diagram sekuensial di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengira kemiringan garis pada diagram langkah selalu menyatakan kecepatan fisik eksak dalam mm/detik padahal umumnya hanya penanda urutan relatif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Membaca Skema Multi-Halaman dan Referensi Silang</h2></summary>
<p><strong>Catatan:</strong> Teknik melacak aliran sinyal dan saluran hidrolik yang melompat dari satu lembar ke lembar lainnya tanpa tersesat.</p>
  <details>
  <summary><h3>A. Arti panah sambungan halaman (off-sheet cross-reference)</h3></summary>
  <p><strong>Catatan:</strong> Format baku simbol panah berujung nomor lembar dan koordinat grid.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengikuti kelanjutan satu saluran fluida atau pilot yang berpindah halaman secara akurat.</p>
  <h4>Poin bahasan</h4><p>Panah garis keluar di tepi kanan lembar dengan format [Nomor Lembar].[Kolom/Baris] (misalnya /3.A2 = menuju lembar 3 zona A2); nama saluran atau kode sinyal ditulis di samping garis (P, T, 12 Bar Pilot).</p>
  <h4>Definisi &amp; notasi</h4><p>Referensi silang antarlembar (off-sheet reference) ISO 1219-2 menandai terputusnya sebuah jalur di tepi gambar menggunakan tanda panah bertuliskan tujuan halaman dan koordinat grid pasangan sambungannya. (Rujukan: ISO 1219-2:2012.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur melompat halaman tanpa salah jalur: (1) catat nama garis (misal P-HPU) dan kode tujuan (misal 2.B1); (2) buka lembar 2, cari grid B1; (3) pastikan tanda panah datangnya mencantumkan balik asal (1.D8) dan nama garis yang identik.</p>
  <h4>Contoh &amp; latihan</h4><p>Di lembar 1 (Unit HPU), saluran tekanan keluar berlabel P berakhir di panah kanan bertuliskan /2.A1. Saat lembar 2 dibuka di sudut kiri atas (A1), panah masuk berlabel P bertuliskan asal /1.E7 dan langsung menyuplai manifold 1. Latihan: Jalur P di lembar 1 berakhir pada panah /3.B2. Di mana panah pasangan datangnya? (Jawaban: lembar 3, kolom 2 baris B.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fitur hyperlinking otomatis pada perangkat lunak CAD tertentu.</p>
  <h4>Keterkaitan</h4><p>Menerapkan struktur grid zona yang diperkenalkan pada Bab 16.D.</p>
  <h4>Kesalahan umum</h4><p>Hanya mencocokkan nama saluran 'P' tanpa memeriksa apakah kode lembar asal-tujuan cocok (pada mesin besar bisa ada beberapa sirkuit P bertekanan berbeda).</p>
  </details>
  <details>
  <summary><h3>B. Referensi silang antara komponen mekanis terpisah (cam/roller/limit valve)</h3></summary>
  <p><strong>Catatan:</strong> Mengetahui titik kontak fisik yang memicu sebuah katup yang digambar jauh dari silinder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca garis pendek dan penanda nama pemicu (misalnya 1S2) tepat di atas lintasan batang piston.</p>
  <h4>Poin bahasan</h4><p>Pada ujung langkah batang piston silinder digambar garis miring kecil bertuliskan nama sensor/katup batas (1S1, 1S2); simbol katup mekanis 1S2 digambar terpisah di baris bawah dengan label nama sama persis.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk menghindari garis mekanis panjang yang memotong skema, ISO 1219-2 menempatkan penanda posisi sensor (misalnya garis pendek 1S1, 1S2) di lintasan batang piston dan mengulang kode identik itu tepat pada operator mekanis katup terkait di baris sinyal bawah. (Rujukan: ISO 1219-2:2012.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Cara memastikan pemicu aktif: (1) periksa posisi awal batang piston (menutup atau membuka penanda 1S1); (2) bila tepat di atas tanda 1S1 saat istirahat, tandai kotak kiri katup mekanis 1S1 di bawah sebagai posisi tertekan (aktif) pada awal siklus.</p>
  <h4>Contoh &amp; latihan</h4><p>Silinder 1A1 saat mundur penuh menekan tanda 1S1. Di bawah skema, katup 3/2 ber-roller 1S1 yang digambar tidak tertekan pada kotak pegas harus dibaca dalam kondisi sedang ditekan sehingga suplai 1 mengalir ke port 2 sebagai izin mulai siklus. Latihan: Jalur P di lembar 1 berakhir pada panah /3.B2. Di mana panah pasangan datangnya? (Jawaban: lembar 3, kolom 2 baris B.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas jarak toleransi pemasangan fisik sakelar pembatas di meja mesin.</p>
  <h4>Keterkaitan</h4><p>Sangat sering muncul pada skema otomatis pneumatik murni di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa bahwa katup pembatas 1S1 sudah ditekan saat posisi awal sehingga keliru menyimpulkan rangkaian tidak memiliki sinyal mulai.</p>
  </details>
  <details>
  <summary><h3>C. Referensi silang elektro-fluida: koil solenoid ke diagram listrik</h3></summary>
  <p><strong>Catatan:</strong> Titik temu insinyur mesin dan insinyur listrik saat melacak katup elektrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan kode koil solenoid (1Y1) pada skema ISO 1219 ke halaman kontrol listrik IEC.</p>
  <h4>Poin bahasan</h4><p>Label koil solenoid (misalnya 1Y1) ditempatkan pada kotak operator katup di skema fluida; catatan kecil seperti /E4.3 merujuk lembar diagram kelistrikan 4 kolom 3 tempat koil itu digerakkan relay atau keluaran PLC.</p>
  <h4>Definisi &amp; notasi</h4><p>Antarmuka dokumentasi elektro-fluida memakai kode identifikasi koil unik (seperti 1Y1) yang muncul di kedua set gambar (fluida dan kelistrikan) beserta referensi silang halaman untuk melacak sumber tegangan aktuasi. (Rujukan: ISO 1219-2:2012; IEC 60617.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur investigasi gangguan elektro-fluida: (1) pastikan lampu indikator LED pada konektor solenoid 1Y1 di mesin menyala atau tidak; (2) bila mati, buka referensi silang listrik; (3) bila menyala tetapi silinder diam, fokuskan pemeriksaan ke spul macet atau tekanan hidrolik kurang.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat silinder 3A1 tidak maju, teknisi membaca koil 3Y1 (referensi /E7.2) di skema hidrolik. Di lembar listrik E7.2 tampak keluaran PLC Q1.4 tidak aktif karena syarat sensor pengaman pintu belum tertutup. Latihan: Jalur P di lembar 1 berakhir pada panah /3.B2. Di mana panah pasangan datangnya? (Jawaban: lembar 3, kolom 2 baris B.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembacaan diagram kelistrikan daya 3 fasa atau ladder logic PLC.</p>
  <h4>Keterkaitan</h4><p>Memperjelas batas disiplin dari Bab 1.E.</p>
  <h4>Kesalahan umum</h4><p>Langsung membongkar katup hidrolik sebelum mengecek apakah koil solenoid benar-benar mendapat tegangan dari sisi listrik.</p>
  </details>
  <details>
  <summary><h3>D. Menelusuri sistem bercabang besar dengan kode warna alur sementara</h3></summary>
  <p><strong>Catatan:</strong> Teknik penelusuran manual (highlighting) untuk menganalisis skema cetak atau PDF kompleks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan jalur tekanan tinggi, jalur balik, jalur pilot, dan jalur drainase agar tidak saling membingungkan.</p>
  <h4>Poin bahasan</h4><p>Standar warna penelusuran latihan populer (non-wajib ISO): merah = tekanan kerja penuh; biru = balik/isap tanpa tekanan; hijau = jalur terperangkap/diam; oranye/kuning = sinyal pilot/drain; ungu = udara buangan/vakum.</p>
  <h4>Definisi &amp; notasi</h4><p>Metode pewarnaan alur sementara (circuit tracing highlight) bukan bagian wajib ISO 1219, namun sangat efektif memisahkan status tekanan di setiap garis ketika membaca atau mendiagnosis rangkaian padat. (Rujukan: Esposito, 2014, Bab 4.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan pewarnaan 4 langkah: (1) warnai merah seluruh garis dari keluaran pompa hingga hambatan/katup pertama; (2) warnai biru semua garis terhubung langsung ke tangki; (3) warnai oranye garis putus-putus pilot; (4) geser mental satu katup lalu tinjau ulang warna berubah.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada skema hidrolik 3 silinder yang padat, memberi warna merah pada jalur P bertekanan 160 bar dan biru pada seluruh jalur T langsung memperlihatkan bahwa katup penyeimbang di silinder kedua terisolasi oleh check valve. Latihan: Jalur P di lembar 1 berakhir pada panah /3.B2. Di mana panah pasangan datangnya? (Jawaban: lembar 3, kolom 2 baris B.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar warna cat pipa fisik di lantai pabrik (ISO 14726/DIN 2403).</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung pada studi kasus pelacakan skema hidrolik dan pneumatik di Bab 18 dan Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menandai jalur yang melewati katup tertutup (simbol T) dengan warna merah bertekanan penuh padahal bagian hilirnya terputus dari suplai.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa keterhubungan referensi silang multi-lembar</h3></summary>
  <p><strong>Catatan:</strong> Memastikan tidak ada saluran menggantung atau kode ganda sebelum skema disahkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kelengkapan dan konsistensi sebuah paket diagram multi-lembar saat serah terima mesin baru.</p>
  <h4>Poin bahasan</h4><p>Tidak ada panah referensi silang yatim (tanpa pasangan); semua komponen memiliki kode unik; setiap grup punya referensi BOM lengkap; catatan tekanan uji dan jenis fluida tercantum di lembar 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Audit kelengkapan paket diagram ISO 1219-2 memastikan setiap tautan antarhalaman berpasangan lengkap, setiap simbol terhubung ke satu baris daftar material, dan batas operasi tercatat pada blok catatan umum. (Rujukan: ISO 1219-2:2012.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah verifikasi cepat 5 poin: (1) cocokkan daftar isi halaman; (2) uji acak 3 referensi silang halaman; (3) cocokkan acak 3 kode komponen skema ke BOM; (4) cek adanya legenda revisi terbaru; (5) cek apakah instruksi pembuangan energi tersimpan tercantum.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat komisioning mesin baru, audit menemukan satu garis pilot X di lembar 4 mengarah ke panah /2.D9 yang kosong di lembar 2. Cacat gambar segera diperbaiki oleh vendor sebelum berita acara serah terima ditandatangani. Latihan: Jalur P di lembar 1 berakhir pada panah /3.B2. Di mana panah pasangan datangnya? (Jawaban: lembar 3, kolom 2 baris B.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar manajemen mutu ISO 9001 di luar dokumentasi teknik fluida.</p>
  <h4>Keterkaitan</h4><p>Menjadi pedoman peninjauan skema pada Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Menyetujui dokumen mesin baru hanya berdasarkan tampilan luar yang rapi tanpa menguji pasangan referensi silang antarlembar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Membaca Skema Pneumatik Industri Aktual</h2></summary>
<p><strong>Catatan:</strong> Latihan terpandu membaca diagram pneumatik nyata dari suplai FRL hingga rangkaian kendali otomatis dua silinder.</p>
  <details>
  <summary><h3>A. Studi skema 1: pengendalian silinder kerja tunggal dan ganda dasar</h3></summary>
  <p><strong>Catatan:</strong> Membaca skema pneumatik dasar langkah demi langkah dari FRL ke aktuator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan jalannya udara pada keadaan diam dan aktif untuk silinder tunggal (katup 3/2) dan ganda (katup 5/2).</p>
  <h4>Poin bahasan</h4><p>Rantai suplai: kompresor → FRL (0Z1) → katup tombol 3/2 NC (1S1) → silinder tunggal pegas (1A1); variasi silinder ganda memakai katup 5/2 (1V1) dan dua one-way flow control (1V2, 1V3).</p>
  <h4>Definisi &amp; notasi</h4><p>Rangkaian pneumatik dasar ISO 1219 memasangkan unit pengolah udara 0Z1 di sisi bawah dengan katup kontrol arah (3/2 untuk silinder tunggal, 5/2 untuk silinder ganda) guna mengatur suplai dan pembuangan atmosfer secara bergantian. (Rujukan: ISO 1219-2:2012; ISO 5599-1:2001.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pelacakan: (1) posisi diam: port 1 menuju 2 menahan silinder mundur, ruang depan membuang lewat 4 ke 5; (2) tombol ditekan: 1 berpindah ke 4 mendorong silinder maju melewati bola bebas flow control; (3) kecepatan dibatasi oleh cekikan meter-out di sisi buang.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada alat penjepit benda kerja bengkel, tombol 1S1 ditekan menggeser katup 5/2 ke posisi aktif. Udara 6 bar mengalir ke cap end, sedangkan udara keluar dari rod end dicekik 1V2 sehingga rahang menjepit lembut tanpa memecahkan benda plastik. Latihan: Pada urutan A+ B+ B- A-, katup batas mana yang memicu B mundur (B-)? (Jawaban: 2S2 di ujung langkah silinder B menuju pilot 12 katup 2V1.)</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung konsumsi udara bebas dalam NL/menit atau ukuran diameter selang.</p>
  <h4>Keterkaitan</h4><p>Menerapkan pengetahuan Bab 4, 5, 10, dan 13 secara terpadu.</p>
  <h4>Kesalahan umum</h4><p>Memasang cekikan meter-in alih-alih meter-out pada silinder pneumatik horizontal sehingga gerak piston tersendat (stick-slip).</p>
  </details>
  <details>
  <summary><h3>B. Studi skema 2: kontrol dua tangan (AND) dan kendali dari dua lokasi (OR)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan penerapan katup two-pressure dan shuttle valve dalam satu diagram keselamatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca kombinasi gerbang logika fluida untuk keselamatan operator dan fleksibilitas pengoperasian.</p>
  <h4>Poin bahasan</h4><p>Two-pressure valve (logika AND) untuk keselamatan dua tangan; shuttle valve (logika OR) untuk menyalakan dari tombol kiri ATAU tombol kanan; pengembalian katup utama 5/2 memakai pilot 12 atau 14.</p>
  <h4>Definisi &amp; notasi</h4><p>Gerbang logika fluida pada diagram pneumatik dieksekusi langsung menggunakan simbol two-pressure valve (AND) dan shuttle valve (OR) untuk menggabungkan beberapa sinyal katup 3/2 sebelum memasuki port pilot 14 katup utama. (Rujukan: ISO 1219-1:2012; ISO 5599-1:2001.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi kebenaran logika: (1) uji skenario hanya tombol A ditekan; (2) uji hanya tombol B ditekan; (3) uji A dan B ditekan bersamaan; (4) pastikan katup utama 5/2 hanya bergeser saat kondisi syarat terpenuhi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mesin pengepres label, operator memakai dua tombol 1S1 dan 1S2 yang masuk ke katup AND 1V2 (keduanya wajib ditekan serentak). Di sisi pengembalian, tombol reset darurat 1S3 atau sakelar batas 1S4 masuk lewat shuttle valve OR 1V3 ke port 12. Latihan: Pada urutan A+ B+ B- A-, katup batas mana yang memicu B mundur (B-)? (Jawaban: 2S2 di ujung langkah silinder B menuju pilot 12 katup 2V1.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sertifikasi sirkuit dua tangan elektronik sesuai ISO 13849.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung simbol Bab 9.C dan 9.D pada kasus nyata.</p>
  <h4>Kesalahan umum</h4><p>Menyambungkan dua tombol pelepasan ke konektor T langsung sehingga udara keluar melalui port 3 tombol yang tidak ditekan.</p>
  </details>
  <details>
  <summary><h3>C. Studi skema 3: urutan otomatis dua silinder (A+ B+ B- A-)</h3></summary>
  <p><strong>Catatan:</strong> Menelusuri rangkaian sekuensial murni pneumatik berbasis sakelar batas mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca bagaimana setiap ujung langkah silinder mengaktifkan katup 3/2 pembatas yang memicu gerakan berikutnya.</p>
  <h4>Poin bahasan</h4><p>Silinder 1A1 (A) dan 2A1 (B); empat sensor batas mekanis (1S1, 1S2, 2S1, 2S2); katup utama bistabil 1V1 dan 2V1; perhatikan roller satu arah (idle return) bila terjadi risiko sinyal bentrok.</p>
  <h4>Definisi &amp; notasi</h4><p>Skema sekuensial pneumatik menghubungkan sinyal katup pembatas mekanis akhir langkah satu silinder langsung ke port pilot katup memori (5/2 bistabil) silinder berikutnya membentuk siklus tertutup. (Rujukan: ISO 1219-2:2012; Esposito, 2014, Bab 10.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan pembacaan siklus 4 langkah: (1) posisi awal 1S1 dan 2S1 tertekan; (2) tekan Start → 1S1 mengalir ke 14 pada 1V1 → A maju (A+); (3) ujung A menekan 1S2 → mengalir ke 14 pada 2V1 → B maju (B+); (4) ujung B menekan 2S2 → mengalir ke 12 pada 2V1 → B mundur (B-); (5) pangkal B menekan 2S1 → mengalir ke 12 pada 1V1 → A mundur (A-).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem penanda produk otomatis, silinder A menjepit kotak lalu silinder B turun mencap tanggal kedaluwarsa. Begitu cap selesai naik, B menekan 2S1 yang memerintahkan penjepit A terbuka kembali. Latihan: Pada urutan A+ B+ B- A-, katup batas mana yang memicu B mundur (B-)? (Jawaban: 2S2 di ujung langkah silinder B menuju pilot 12 katup 2V1.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode desain kaskade atau pembatalan sinyal permanen (ranah Buku 08).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan diagram langkah Bab 16.E dan roller satu arah Bab 6.B.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa apakah 1S1 dan 2S1 tetap tertekan sehingga menimbulkan sinyal bentrok (overlapping signal) di kedua sisi pilot katup bistabil.</p>
  </details>
  <details>
  <summary><h3>D. Studi skema 4: penambahan katup tunda waktu (time-delay valve)</h3></summary>
  <p><strong>Catatan:</strong> Membaca kombinasi throttle, reservoir kecil, dan katup 3/2 sebagai pewaktu pneumatik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi simbol time-delay valve (normal tertutup vs normal terbuka) dalam satu kotak titik-strip.</p>
  <h4>Poin bahasan</h4><p>One-way flow control mengisi tangki udara mini (volume accumulator) sebelum tekanan mencukupi untuk mendorong pilot katup 3/2; arah cekikan menentukan tunda saat sinyal masuk (ON-delay) atau tunda saat sinyal hilang (OFF-delay).</p>
  <h4>Definisi &amp; notasi</h4><p>Time-delay valve pneumatik merupakan gabungan tiga simbol di dalam batas garis titik-strip: one-way flow control, tangki akumulator udara mini, dan katup 3/2 pilot-pegas yang baru aktif setelah tekanan tangki mencapai ambang bukaan. (Rujukan: ISO 1219-1:2012.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Cara mengenali waktu tunda: (1) cari batas titik-strip berisi cekikan satu arah + kapsul mini + katup 3/2; (2) perhatikan arah bola check valve (bila udara mengisi tangki lewat cekikan = ON-delay; bila terbuang lewat cekikan = OFF-delay).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mesin penyegel kantong plastik panas, begitu rahang penjepit menekan penuh dan menyentuh 1S2, udara mengalir ke katup tunda waktu 1V5 yang disetel 3 detik sebelum mengirim sinyal mundur ke port 12 agar segel matang sempurna. Latihan: Pada urutan A+ B+ B- A-, katup batas mana yang memicu B mundur (B-)? (Jawaban: 2S2 di ujung langkah silinder B menuju pilot 12 katup 2V1.)</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung volume tangki mini terhadap waktu tunda eksak.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan pembacaan flow control (Bab 10) dan tangki (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Mengira simbol tangki kecil di dalam kotak tunda waktu adalah filter udara atau separator air.</p>
  </details>
  <details>
  <summary><h3>E. Rekonstruksi lapangan: memetakan komponen fisik dari skema pneumatik</h3></summary>
  <p><strong>Catatan:</strong> Latihan mengubah peta abstrak kertas menjadi daftar pemasangan di panel mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan verifikasi silang antara skema pneumatik, panjang tubing, dan urutan sambungan fisik port 1–5.</p>
  <h4>Poin bahasan</h4><p>Checklist rekonstruksi: identifikasi FRL 0Z1 → cabang ke manifold 1V1/2V1 → lacak selang kerja 2 dan 4 ke pangkal/ujung silinder → cek arah flow control dan keberadaan silencer pada port 3/5.</p>
  <h4>Definisi &amp; notasi</h4><p>Rekonstruksi skema ke fisik membutuhkan pencocokan sistematis kode komponen ISO 1219-2, angka port ISO 5599-1 pada bodi katup, serta verifikasi posisi awal setiap silinder dan sensor sebelum udara suplai dibuka. (Rujukan: ISO 1219-2:2012; ISO 5599-1:2001.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur uji komisioning aman: (1) putar regulator FRL ke 0 bar; (2) periksa semua sambungan port 1, 2, 4, 3, 5; (3) naikkan tekanan perlahan ke 2 bar dulu untuk mengamati apakah gerak awal sesuai posisi diam skema; (4) baru naikkan ke tekanan kerja 6 bar.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat menguji meja pemilah baru, pada tekanan 2 bar silinder 1A1 langsung bergerak maju padahal seharusnya diam di belakang; pemeriksaan menunjukkan selang pada port 2 dan 4 katup 5/2 tertukar pasang. Latihan: Pada urutan A+ B+ B- A-, katup batas mana yang memicu B mundur (B-)? (Jawaban: 2S2 di ujung langkah silinder B menuju pilot 12 katup 2V1.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar kebersihan udara ISO 8573-1.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan latihan setara untuk dunia hidrolik pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Langsung membuka penuh keran suplai 8 bar saat uji coba perdana tanpa memverifikasi kesesuaian sambungan port di tekanan rendah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Membaca Skema Hidrolik Industri Aktual</h2></summary>
<p><strong>Catatan:</strong> Membedah diagram hidrolik nyata bertekanan tinggi: HPU lengkap, sirkuit beban vertikal, pompa ganda hi-lo, dan pelacakan gangguan.</p>
  <details>
  <summary><h3>A. Studi skema 1: unit tenaga hidrolik (HPU) dan pengamanan dasarnya</h3></summary>
  <p><strong>Catatan:</strong> Membaca blok daya hidrolik dari tangki hingga titik keluar P dan masuk T.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi pompa, motor listrik, kopling, filter isap/tekan/balik, katup relief utama, pendingin, dan manometer.</p>
  <h4>Poin bahasan</h4><p>Tangki ber-breather → katup isolasi isap terbuka → filter kasar/strainer → pompa (segitiga hitam keluar) → kopling poros ke motor listrik M → check valve pemisah → katup relief utama (bercabang ke T) → filter tekan → keluaran P; jalur balik T melewati cooler dan filter balik ber-bypass ke tangki.</p>
  <h4>Definisi &amp; notasi</h4><p>Diagram HPU standar ISO 1219-2 merangkai seluruh elemen pembangkitan, perlindungan tekanan maksimum, penyaringan, dan pendinginan dalam grup 0 dengan satu batas garis titik-strip apabila terpasang pada satu rangka skid tunggal. (Rujukan: ISO 1219-2:2012; ISO 4413:2010.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemeriksaan HPU dari skema: (1) pastikan katup relief terhubung langsung di sisi keluar pompa tanpa dihalangi katup isolasi di antaranya; (2) periksa rasio bypass filter balik; (3) lacak jalur pendingin agar tidak menahan tekanan tinggi berlebihan.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah HPU mesin injeksi 180 bar memakai pompa piston variabel, relief keselamatan 210 bar sebagai pengaman akhir, cooler udara-oli pada jalur balik T, dan sakelar level oli minimum yang mematikan motor jika tangki bocor parah. Latihan: Titik uji M1 menunjukkan 0 bar saat motor berputar normal. Apa dua pemeriksaan awal tercepat? (Jawaban: periksa katup relief macet terbuka dan kopling/saluran isap pompa.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ukuran daya kW motor listrik atau perhitungan kapasitas pendingin (ranah Buku 03 dan Buku 04).</p>
  <h4>Keterkaitan</h4><p>Menjadi penghubung langsung dengan seluruh pembahasan komponen HPU pada Buku 04.</p>
  <h4>Kesalahan umum</h4><p>Memasang katup isolasi di antara pompa dan katup relief sehingga bila tertutup pompa dapat menghancurkan dirinya sendiri atau memecahkan pipa.</p>
  </details>
  <details>
  <summary><h3>B. Studi skema 2: sirkuit beban vertikal (counterbalance &amp; PO check valve)</h3></summary>
  <p><strong>Catatan:</strong> Membaca pengaman ganda yang mencegah beban berat jatuh bebas saat listrik padam atau selang pecah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerangkan fungsi check valve terpilot dan counterbalance valve pada lengan angkat vertikal.</p>
  <h4>Poin bahasan</h4><p>Katup 4/3 tandem/float center di sisi bawah; sepasang atau satu PO check valve tepat di port silinder untuk penguncian anti-bocor; counterbalance valve ber-check valve bypass untuk pengereman halus saat beban turun.</p>
  <h4>Definisi &amp; notasi</h4><p>Rangkaian penahan beban vertikal menggabungkan katup pengunci (PO check valve) atau katup penyeimbang (counterbalance valve) sedekat mungkin dengan port silinder agar selang menuju katup utama yang pecah tidak menjatuhkan beban. (Rujukan: ISO 1219-2:2012; Esposito, 2014, Bab 9.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah melacak langkah turun aman: (1) periksa tekanan pilot yang diambil dari sisi seberang (rod end atau cap end); (2) pastikan beban tidak turun bebas karena harus melewati cekikan counterbalance yang dikontrol tekanan lawan; (3) periksa jalur drainase internal/eksternal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada dongkrak gunting (scissor lift) meja kerja 5 ton, port bawah silinder terpasang counterbalance valve 150 bar yang dibaut langsung ke blok silinder; bila selang pecah di lantai, katup tetap menutup rapat menahan meja di udara. Latihan: Titik uji M1 menunjukkan 0 bar saat motor berputar normal. Apa dua pemeriksaan awal tercepat? (Jawaban: periksa katup relief macet terbuka dan kopling/saluran isap pompa.)</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung perbandingan area pilot terhadap beban maksimum.</p>
  <h4>Keterkaitan</h4><p>Menerapkan pengetahuan Bab 7, 8.E, dan 9.B secara simultan.</p>
  <h4>Kesalahan umum</h4><p>Menaruh katup counterbalance atau PO check valve di dekat panel HPU bukan menempel langsung pada silinder, sehingga pecahnya selang tetap menjatuhkan beban.</p>
  </details>
  <details>
  <summary><h3>C. Studi skema 3: sirkuit pompa ganda (hi-lo) untuk mesin press</h3></summary>
  <p><strong>Catatan:</strong> Membaca cara menghemat daya listrik dengan menggabungkan pompa debit besar dan pompa tekanan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi katup unloading, check valve pemisah, dan katup relief pada sistem press dua tahap.</p>
  <h4>Poin bahasan</h4><p>Dua pompa pada satu poros motor listrik: pompa debit besar (tekanan rendah, misalnya 40 L/menit) + pompa debit kecil (tekanan tinggi, misalnya 10 L/menit); unloading valve membuang pompa besar ke tangki saat tekanan kerja naik melewati batas rendah; check valve mencegah aliran balik tekanan tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Rangkaian pompa ganda (high-low circuit) menggunakan satu check valve pemisah dan satu katup unloading berpilot jarak jauh sehingga kedua pompa bergabung saat langkah cepat tanpa beban, lalu hanya pompa kecil yang bekerja saat fase pengepresan tekanan tinggi. (Rujukan: ISO 1219-2:2012; Esposito, 2014, Bab 9.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek transisi hi-lo: (1) fase gerak cepat: tekanan masih di bawah setelan unloading (misal 35 bar) → debit total = 40 + 10 = 50 L/menit; (2) fase tekan: beban naik di atas 35 bar → pilot membuka unloading → pompa besar bebas ke tangki → pompa kecil menekan sampai 180 bar.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin pemecah batu hidrolik memakai sistem hi-lo dengan motor listrik hanya 5,5 kW. Saat pisau turun mendekati kayu, gerakan sangat cepat (50 L/menit), dan saat membelah keras, tekanan melonjak ke 180 bar dengan daya motor tetap aman. Latihan: Titik uji M1 menunjukkan 0 bar saat motor berputar normal. Apa dua pemeriksaan awal tercepat? (Jawaban: periksa katup relief macet terbuka dan kopling/saluran isap pompa.)</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung kebutuhan daya puncak per fasa (ranah Buku 08).</p>
  <h4>Keterkaitan</h4><p>Menggabungkan simbol Bab 8.D (unloading), Bab 9.A (check valve), dan Bab 3 (pompa ganda).</p>
  <h4>Kesalahan umum</h4><p>Melupakan check valve di antara jalur pompa besar dan pompa kecil sehingga saat unloading terbuka, kedua pompa langsung membuang ke tangki.</p>
  </details>
  <details>
  <summary><h3>D. Studi skema 4: pelacakan gangguan (troubleshooting) menggunakan diagram</h3></summary>
  <p><strong>Catatan:</strong> Mengubah skema menjadi peta pencarian kerusakan paling logis tanpa membongkar acak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan isolasi masalah tekanan nol, gerakan lambat, atau kebocoran internal hanya dengan mengikuti skema dan test point.</p>
  <h4>Poin bahasan</h4><p>Alur diagnosis: cek tekanan pompa di M1 → bandingkan dengan tekanan beban M2 → periksa suhu saluran balik/drainase (saluran panas menandakan oli bocor melintasi relief atau spul) → uji sinyal pilot X/solenoid.</p>
  <h4>Definisi &amp; notasi</h4><p>Diagram rangkaian hidrolik yang akurat adalah alat diagnosis utama untuk mengisolasi gangguan tekanan, aliran, maupun kebocoran internal dengan membandingkan nilai pembacaan titik uji M1, M2 terhadap jalur aliran aktif di skema. (Rujukan: ISO 1219-2:2012; Esposito, 2014, Bab 4.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur 4 langkah melacak silinder tidak bertenaga: (1) baca manometer pompa saat perintah maju (jika 0 bar, periksa motor, kopling, isap, atau relief macet terbuka); (2) bila tekanan penuh tetapi silinder diam, cek apakah ada saluran balik panas (indikasi bocoran piston seal); (3) periksa apakah pilot membuka katup penahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Silinder tekan utama hanya mampu mencapai 60 bar padahal relief disetel 160 bar. Dengan membaca skema, teknisi menyentuh jalur buang katup unloading dan menemukannya panas membara—menunjukkan katup unloading macet sebagian terbuka. Latihan: Titik uji M1 menunjukkan 0 bar saat motor berputar normal. Apa dua pemeriksaan awal tercepat? (Jawaban: periksa katup relief macet terbuka dan kopling/saluran isap pompa.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis spektrometri oli atau partikel aus (ranah Buku 07).</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan seluruh konvensi penomoran titik uji M (Bab 14.D) dan pewarnaan alur (Bab 17.D).</p>
  <h4>Kesalahan umum</h4><p>Langsung menaikkan sekrup setelan katup relief saat tekanan turun tanpa melacak titik kebocoran di skema, berisiko memecahkan komponen saat hambatan hilang.</p>
  </details>
  <details>
  <summary><h3>E. Rekonstruksi penuh: menyusun daftar komponen dari skema hidrolik pabrik</h3></summary>
  <p><strong>Catatan:</strong> Langkah terakhir memastikan semua simbol dapat diwujudkan menjadi instalasi aman dan lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merekapitulasi seluruh kebutuhan komponen, port sambungan, dan catatan keselamatan dari satu lembar skema hidrolik.</p>
  <h4>Poin bahasan</h4><p>Pisahkan komponen per grup (0, 1, 2); verifikasi tekanan kerja maksimal setiap cabang; pastikan seluruh port drainase Y/L memiliki pipa balik tersendiri; tandai kelengkapan isolasi energi tersimpan (akumulator).</p>
  <h4>Definisi &amp; notasi</h4><p>Rekonstruksi lengkap skema hidrolik ke instalasi fisik menuntut pemeriksaan silang antara daftar simbol grafis, nomor port ISO 9461, tabel spesifikasi BOM, serta aturan keselamatan tekanan dan energi tersimpan ISO 4413:2010. (Rujukan: ISO 1219-2:2012; ISO 4413:2010.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit pra-perakitan 4 cek: (1) cek semua pompa punya proteksi relief langsung; (2) cek rating tekanan pipa/selang melebihi setelan relief; (3) cek setiap katup draining Y/L terpisah ke tangki; (4) cek adanya titik uji M di titik kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebelum memesan material untuk proyek press kecil, insinyur merekonstruksi 18 item dari skema menjadi daftar pembelian BOM lengkap beserta panjang selang berflensa SAE, ukuran subplate Cetop 3, dan setelan relief 160 bar. Latihan: Titik uji M1 menunjukkan 0 bar saat motor berputar normal. Apa dua pemeriksaan awal tercepat? (Jawaban: periksa katup relief macet terbuka dan kopling/saluran isap pompa.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kalkulasi penurunan tekanan friksi Darcy-Weisbach di pipa.</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup aplikasi praktis sebelum masuk ke standar mutu dan pembaruan dokumen di Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Memesan pipa hidrolik hanya berdasarkan ukuran diameter nominal port katup tanpa memeriksa rating tekanan kerja maksimumnya.</p>
  </details>
  <details>
  <summary><h3>F. Studi skema 5: katup relief berventilasi (vented relief) dan kontrol start-unloaded</h3></summary>
  <p><strong>Catatan:</strong> Mencegah motor listrik pompa berbeban penuh saat dinyalakan di pagi hari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca fungsi port vent pada katup relief pilot-operated yang dihubungkan ke katup 2/2 kecil menuju tangki.</p>
  <h4>Poin bahasan</h4><p>Katup relief utama pilot-operated mempunyai port vent (V); ketika katup solenoid 2/2 NO (bypass start) terbuka menuju tangki, tekanan di ruang pegas relief jatuh menjadi hampir nol sehingga pompa berputar tanpa beban pada tekanan sekitar 2 hingga 5 bar.</p>
  <h4>Definisi &amp; notasi</h4><p>Fitur venting pada katup relief pilot-operated mengizinkan pembuangan beban pompa secara elektrik menggunakan katup arah mini 2/2 atau 3/2 berdebit sangat kecil karena hanya mengalirkan arus pilot dari ruang pegas katup utama. (Rujukan: ISO 1219-1:2012; Esposito, 2014, Bab 9.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pembacaan start-unloaded: (1) pastikan apakah pompa fixed-displacement terhubung ke relief berport vent; (2) saat motor listrik baru menyala (koil 2/2 mati/NO), oli utama mengalir bebas melewati relief utama ke tangki; (3) setelah motor mencapai putaran penuh, koil 2/2 aktif menutup port vent sehingga tekanan sistem naik ke setelan kerja.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada unit HPU 37 kW pompa tetap 120 L/menit, katup 2/2 NG06 mini pada port vent membongkar beban pompa saat start delta-star sehingga arus lonjakan awal motor listrik turun drastis dan keausan kopling berkurang. Latihan: Titik uji M1 menunjukkan 0 bar saat motor berputar normal. Apa dua pemeriksaan awal tercepat? (Jawaban: periksa katup relief macet terbuka dan kopling/saluran isap pompa.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rangkaian listrik timer star-delta pada panel motor.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan simbol katup tekanan Bab 8.A dengan praktik proteksi motor pompa pada Buku 03 dan Buku 04.</p>
  <h4>Kesalahan umum</h4><p>Menyumbat port vent relief dengan penutup ulir buntu pada mesin yang seharusnya memakai mode start tanpa beban.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Audit Kualitas Diagram, Kesalahan Umum, dan Pembaruan As-Built</h2></summary>
<p><strong>Catatan:</strong> Bab penutup yang merangkum daftar periksa audit skema profesional, jebakan pembacaan paling sering terjadi, dan tata cara menjaga diagram tetap akurat selama umur mesin.</p>
  <details>
  <summary><h3>A. Sepuluh kesalahan fatal dalam menggambar atau membaca simbol ISO 1219</h3></summary>
  <p><strong>Catatan:</strong> Daftar jebakan paling sering memicu salah rakit, kerusakan komponen, atau kecelakaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi dan menghindari kesalahan interpretasi simbol paling umum di bengkel maupun di meja desain.</p>
  <h4>Poin bahasan</h4><p>Salah arah segitiga pompa/motor; tertukar segitiga hitam vs putih; melupakan titik sambung X; membaca kotak katup tidak di posisi awal; tertukar relief vs reducing; melupakan drainase eksternal Y/L; salah arah check valve; salah arah flow control meter-in/out; menganggap akumulator tanpa energi; mengabaikan revisi dokumen.</p>
  <h4>Definisi &amp; notasi</h4><p>Sepuluh kesalahan pembacaan simbol ISO 1219 mayoritas bersumber dari ketidaktelitian membedakan arah orientasi segitiga/panah, mengabaikan pola garis putus-putus pilot/drainase, dan tidak memeriksa kotak posisi istirahat. (Rujukan: ISO 1219-1:2012; ISO 1219-2:2012.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemeriksaan kilat: (1) periksa semua segitiga energi; (2) periksa semua persimpangan X; (3) periksa semua drainase eksternal pada reducing, sequence, dan motor; (4) konfirmasi ulang simbol akumulator dan penandaan keselamatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sebuah proyek retrofit, teknisi mengganti katup relief dengan katup reducing karena keduanya sama-sama kotak tunggal berpegas miring. Akibatnya seluruh tekanan balik cabang melesat tak terkendali hingga merusak manometer. Latihan: Mengapa skema vektor PDF asli wajib diprioritaskan dibanding foto JPEG saat mengaudit persimpangan garis? (Jawaban: kompresi foto dapat menghilangkan titik sambung X dan menyamarkan garis putus-putus pilot.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kesalahan perhitungan mekanis atau termodinamika fluida.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh kesalahan umum yang tersebar di Bab 1 hingga Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa bentuk luar simbol tanpa memperhatikan isi panah dalam, asal garis pilot, dan warna segitiga.</p>
  </details>
  <details>
  <summary><h3>B. Audit keselamatan bertekanan (ISO 4413) dan kesiapan rilis manufaktur</h3></summary>
  <p><strong>Catatan:</strong> Daftar periksa terstruktur bagi insinyur peninjau sebelum dokumen dirilis ke produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan verifikasi menyeluruh sebuah diagram rangkaian daya fluida sebelum diunduh untuk perakitan atau pembelian.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan blok judul dan revisi; verifikasi pemenuhan batas standar (ISO 1219-1:2012+Amd 1, ISO 1219-2:2012); pencocokan 1-ke-1 kode skema ke BOM; verifikasi referensi silang halaman dan listrik.</p>
  <h4>Definisi &amp; notasi</h4><p>Audit rilis manufaktur berdasarkan ISO 4413:2010 memverifikasi kesiapan produksi secara menyeluruh: perlindungan tekanan lebih tanpa isolasi hulu, blok buang energi tersimpan akumulator, rating tekanan selang, serta kesesuaian label fisik mesin. (Rujukan: ISO 4413:2010; ISO 1219-2:2012.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah audit 5 tahap: (1) cek metadata blok judul; (2) cek konsistensi simbol dan gaya garis; (3) lacak jalur aliran daya utama dari bawah ke atas; (4) verifikasi setiap perlindungan tekanan dan drainase; (5) cocokkan sampel acak ke BOM.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebelum merilis gambar mesin press seri baru, engineer senior menolak cetak biru karena menemukan tiga katup solenoid tidak memiliki kode referensi silang menuju lembar kelistrikan dan tidak ada batas tekanan uji tertulis. Latihan: Mengapa skema vektor PDF asli wajib diprioritaskan dibanding foto JPEG saat mengaudit persimpangan garis? (Jawaban: kompresi foto dapat menghilangkan titik sambung X dan menyamarkan garis putus-putus pilot.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas alur persetujuan manajemen ERP perusahaan.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan pembahasan daftar periksa integritas Bab 17.E.</p>
  <h4>Kesalahan umum</h4><p>Melewati pemeriksaan gambar saat tenggat ketat dengan asumsi teknisi di lapangan akan 'menyesuaikan sendiri' saat merakit.</p>
  </details>
  <details>
  <summary><h3>C. Mengelola perubahan lapangan dan pembaruan dokumen as-built (redlining)</h3></summary>
  <p><strong>Catatan:</strong> Menjaga agar kertas di lemari dokumentasi selalu cocok dengan mesin nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan alur pencatatan modifikasi (redline) dari bengkel kembali ke file induk CAD.</p>
  <h4>Poin bahasan</h4><p>Tanda merah (redline) untuk setiap perubahan fisik di mesin (penambahan katup, perubahan tekanan setel, perubahan nomor selang); pencatatan tanggal, alasan, dan nama teknisi; pembaruan resmi ke revisi berikutnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Dokumentasi as-built adalah versi akhir diagram rangkaian ISO 1219-2 yang mencerminkan kondisi terpasang nyata di lantai pabrik setelah seluruh modifikasi komisioning dan perbaikan disahkan secara tertulis. (Rujukan: ISO 1219-2:2012; ISO 4413:2010.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur redline disiplin: (1) cetak salinan kerja diagram terbaru; (2) bila dilakukan perubahan di mesin, segera coret komponen lama dan gambar perubahan dengan pena merah disertai inisial dan tanggal; (3) serahkan ke bagian teknik untuk diperbarui di CAD dan dicetak ulang sebagai revisi baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah komisioning, setelan relief valve dinaikkan dari 140 bar menjadi 155 bar dan ditambahkan satu katup throttle pada silinder kedua. Keduanya langsung dicatat pena merah di lembar cetak mesin dan diperbarui menjadi Revisi B dua hari kemudian. Latihan: Mengapa skema vektor PDF asli wajib diprioritaskan dibanding foto JPEG saat mengaudit persimpangan garis? (Jawaban: kompresi foto dapat menghilangkan titik sambung X dan menyamarkan garis putus-putus pilot.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perangkat lunak manajemen siklus hidup produk (PLM).</p>
  <h4>Keterkaitan</h4><p>Menutup siklus hidup dokumen teknik yang dimulai sejak Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan modifikasi darurat berjalan bertahun-tahun tanpa dicatat sehingga saat insiden atau pergantian teknisi tidak ada yang tahu keadaan asli rangkaian.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan tampilan skema CAD modern versus skema cetak klasik</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan pembacaan di layar tablet, SVG interaktif, dan PDF berskala tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari kesalahan baca akibat hilangnya ketebalan garis, resolusi rendah, atau pengalihan font simbol.</p>
  <h4>Poin bahasan</h4><p>Penggunaan format vektor (PDF/SVG/DXF) alih-alih foto buram JPEG; pemeriksaan ketebalan garis putus-putus saat diperkecil di layar ponsel; legenda warna khusus untuk antarmuka SCADA/HMI digital.</p>
  <h4>Definisi &amp; notasi</h4><p>Meskipun simbol grafis ISO 1219-1:2012 dirancang kompatibel untuk pemrosesan data dan CAD vektor, kehilangan resolusi pada berkas pindaian bitmap sering menyamarkan titik sambung persimpangan dan celah garis putus-putus. (Rujukan: ISO 1219-1:2012+Amd 1:2016.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pencegahan saat membaca skema digital: (1) selalu perbesar (zoom in) persimpangan X untuk membedakan titik sambung dari bercak debu pindaian; (2) prioritaskan dokumen vektor PDF asli; (3) pastikan kode simbol khusus dari pustaka CAD vendor disertai legenda.</p>
  <h4>Contoh &amp; latihan</h4><p>Teknisi lapangan yang memotret diagram cetak memakai ponsel hampir salah mengira saluran pilot putus-putus sebagai garis lurus utuh akibat buramnya kompresi JPEG; masalah terselesaikan saat file vektor PDF asli dibuka di tablet. Latihan: Mengapa skema vektor PDF asli wajib diprioritaskan dibanding foto JPEG saat mengaudit persimpangan garis? (Jawaban: kompresi foto dapat menghilangkan titik sambung X dan menyamarkan garis putus-putus pilot.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pelatihan penggunaan perangkat lunak CAD hidrolik komersial tertentu.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan aturan grafis konvensional Bab 1 dengan praktik pembacaan digital modern.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan hasil fotokopi ulang berkali-kali yang menghilangkan titik sambung hitam kecil dan mengubah garis putus-putus menjadi terlihat utuh.</p>
  </details>
  <details>
  <summary><h3>E. Peta langkah lanjutan setelah menguasai bahasa ISO 1219</h3></summary>
  <p><strong>Catatan:</strong> Jembatan menuju buku-buku lanjutan di rumpun Hidrolik, Pneumatik, dan Daya Fluida.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan jalur pembelajaran berikutnya sesuai spesialisasi desain komponen, sistem kendali, atau pemeliharaan.</p>
  <h4>Poin bahasan</h4><p>Pemahaman simbol → ke unit pompa (Buku 03) → unit tenaga/HPU (Buku 04) → katup rinci (Buku 05) → aktuator (Buku 06) → fluida &amp; kontaminasi (Buku 07) → desain rangkaian hidrolik (Buku 08) &amp; pneumatik (Buku 10).</p>
  <h4>Definisi &amp; notasi</h4><p>Penguasaan literasi simbol grafis ISO 1219 menjadi prasyarat lintas topik di seluruh rumpun Hidrolik, Pneumatik, dan Daya Fluida agar pembaca dapat mempelajari perhitungan pompa, katup, aktuator, dan perancangan rangkaian secara utuh. (Rujukan: ISO 1219-1:2012; ISO 1219-2:2012.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Rencana belajar praktis: (1) cetak ringkasan simbol utama dan peta port 1–5 vs P–T–A–B; (2) latihan membaca minimal 1 diagram mesin nyata per minggu; (3) lanjutkan ke Buku 03 (Pompa) dan Buku 04 (Unit Tenaga Hidrolik).</p>
  <h4>Contoh &amp; latihan</h4><p>Seorang teknisi baru yang menuntaskan 20 bab buku ini kini mampu membaca cetak biru 5 lembar mesin cetak plastik pabrik, menemukan kode port Y drainase, serta mendiskusikan perubahan rangkaian bersama insinyur perancang dengan bahasa yang sama. Latihan: Mengapa skema vektor PDF asli wajib diprioritaskan dibanding foto JPEG saat mengaudit persimpangan garis? (Jawaban: kompresi foto dapat menghilangkan titik sambung X dan menyamarkan garis putus-putus pilot.)</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan perhitungan numerik desain rangkaian atau analisis fluida mendalam pada buku-buku berikutnya.</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup strategis yang menghubungkan Buku 02 dengan Buku 01, 03, 04, 05, 06, 07, 08, dan 10.</p>
  <h4>Kesalahan umum</h4><p>Berhenti sekadar menghafal bentuk simbol tanpa pernah melatih pembacaan diagram sistem lengkap yang melibatkan koordinasi multi-aktuator.</p>
  </details>
</details>
