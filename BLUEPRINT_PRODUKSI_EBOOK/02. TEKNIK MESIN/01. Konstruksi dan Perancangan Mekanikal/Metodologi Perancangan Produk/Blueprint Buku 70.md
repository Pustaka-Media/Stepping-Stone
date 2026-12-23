<h1>Rekayasa Serentak: Concurrent Engineering dan Tim Produk</h1>

<h2>Identitas &amp; Ruang Lingkup Buku</h2>

<p><strong>Bidang:</strong> 02. TEKNIK MESIN | <strong>Cabang:</strong> 01. Konstruksi dan Perancangan Mekanikal | <strong>Rumpun:</strong> Metodologi Perancangan Produk | <strong>Nomor Buku:</strong> 70</p>

<p><strong>Batas Cakupan:</strong> Batasan pendekatan sekuensial versus concurrent (simultaneous) engineering; organisasi tim produk multidisiplin (desain, manufaktur, kualitas, pengadaan, purnajual); keterlibatan dini pemasok (early supplier involvement / ESI); DFMA dan QFD sebagai penggerak concurrent engineering; siklus hidup produk sebagai kerangka kerja tim; pengantar manajemen proyek produk (milestone bersama, pemetaan paralelisasi dasar DSM ringkas, long-lead items); keputusan paralel dengan informasi belum lengkap; prototipe dini sebagai bahasa bersama; konflik biaya vs kinerja; peran pemimpin tim dan eskalasi; umpan balik produksi awal; indikator keberhasilan; batas tim kecil skala bengkel (sekilas); serta dokumentasi keputusan bersama. TIDAK membahas manajemen proyek dengan CPM/PERT penuh (Matematika Terapan, rumpun Jaringan, Proyek, dan Pemrograman Dinamis), metodologi agile/scrum detail (di luar cakupan seri ini), organisasi manufaktur penuh (milik rumpun Manajemen Operasi Manufaktur), analisis DFMA rinci (milik <strong>Buku 64</strong>), statistik pengujian keandalan (milik <strong>Buku 67</strong>), maupun prosedur formal Design Review dan RFC/ECN (milik <strong>Buku 69</strong>).</p>

<p><strong>Pembaca Sasaran &amp; Prasyarat:</strong> Pemimpin proyek produk, perancang mekanikal, insinyur manufaktur, penjaminan mutu, staf pengadaan teknis, dan pemilik usaha bengkel yang ingin memangkas waktu pengembangan produk sekaligus mencegah revisi terlambat. Pembaca diasumsikan memahami dasar siklus pengembangan produk.</p>

<h2>Daftar Bab Buku 70</h2>


<details>
<summary><h2>Bab 1: Batasan Pendekatan Sekuensial Tembok-Lempar (Over-the-Wall)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah kelemahan struktural alur pengembangan produk sekuensial klasik dan memperlihatkan mengapa perancangan produk serta proses harus dijalankan secara terpadu sejak dini.</p>
  <details>
  <summary><h3>A. Anatomi Alur Sekuensial dan Biaya Pengulangan Lintas Departemen</h3></summary>
  <p><strong>Catatan:</strong> Menggambarkan bagaimana penyerahan dokumen satu arah dari desain ke manufaktur memicu revisi berulang yang mahal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengidentifikasi titik macet dan pemborosan utama pada alur pengembangan produk sekuensial.</p>
  <h4>Poin bahasan</h4>
  <p>Ciri alur tembok-lempar (<em>over-the-wall</em>); putaran bolak-balik revisi antara R&amp;D, manufaktur, dan mutu; keterlambatan deteksi kendala produksi hingga tahap akhir.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Sequential engineering</em>; <em>over-the-wall syndrome</em>; iterasi tak terencana (<em>rework loop</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan waktu siklus total sekuensial $T_{seq} = \sum_{i=1}^{n} t_i$ terhadap waktu siklus tumpang tindih $T_{CE} = \sum_{i=1}^{n} t_i - \sum_{j=1}^{m} o_j$, dengan $o_j$ durasi tumpang tindih terkelola antar-tahap [S1][S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada proyek produk mekanikal lima tahap $[4, 6, 4, 3, 5]$ minggu diperoleh $T_{seq} = 22$ minggu; dengan tumpang tindih terkelola $[2, 1, 2]$ minggu, durasi turun menjadi $T_{CE} = 17$ minggu (penghematan $22.7\%$, terverifikasi Python). Latihan: Petakan tiga momen di proyek terakhir Anda ketika tim produksi baru melihat gambar saat desain sudah dikunci.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik penjadwalan jaringan kritis CPM/PERT penuh (ranah Matematika Terapan).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan pembanding bagi struktur tim lintas fungsi pada Bab 2 dan pemetaan tugas paralel pada Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira percepatan waktu cukup dilakukan dengan memaksa tiap departemen bekerja lembur sambil tetap memisahkan mereka.</p>
  </details>
  <details>
  <summary><h3>B. Definisi dan Manfaat Terukur Rekayasa Serentak</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan definisi klasik concurrent engineering dan rentang manfaat empiris yang dilaporkan dalam studi perintis IDA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjelaskan konsep dasar rekayasa serentak beserta manfaat terukur dan batas penerapannya.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi Winner dkk. (1988): pendekatan sistematis untuk perancangan produk dan proses terkait secara terintegrasi dan serentak; laporan rentang manfaat (reduksi waktu siklus 40–60%, pengurangan ECO &gt;50%, penurunan biaya manufaktur 30–40%, penurunan scrap/rework hingga 75%) [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Concurrent Engineering</em> (CE); <em>Integrated Product and Process Development</em> (IPPD); <em>Engineering Change Order</em> (ECO).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan definisi operasional tiga pilar dalam mengevaluasi kesiapan CE perusahaan: (1) keterlibatan lintas fungsi sejak tahap konsep; (2) aliran informasi dua arah secara paralel; (3) fokus bersama pada siklus hidup produk sejak awal [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Alih-alih menunggu gambar rumah kipas rampung baru bertanya ke bengkel cetak injeksi, tim membahas sudut tarik dan posisi garis pemisah cetakan bersamaan saat sketsa arsitektur dibuat. Latihan: Pilih dua dari empat metrik manfaat laporan IDA (1988) dan tentukan data dasar apa yang harus dicatat di organisasi Anda sebelum memulai.</p>
  <h4>Batas Cakupan</h4>
  <p>Angka persentase manfaat IDA Report R-338 merupakan rentang historis dari studi kasus industri besar, bukan jaminan otomatis untuk setiap proyek skala kecil.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori awal rekayasa serentak ke indikator keberhasilan pada Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengartikan rekayasa serentak sebagai 'mengerjakan semua hal secara tergesa-gesa tanpa rencana'.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa Asumsi Informasi Lengkap Terlalu Mahal untuk Ditunggu</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan trade-off antara kepastian informasi dan kecepatan menuju pasar pada lingkungan kompetisi nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membedakan informasi yang benar-benar wajib beku sebelum paralelisasi dari informasi awal yang cukup berupa estimasi.</p>
  <h4>Poin bahasan</h4>
  <p>Biaya penundaan peluncuran (<em>cost of delay</em>); tingkat kestabilan informasi awal (<em>upstream evolution</em>); sensitivitas tugas hilir terhadap perubahan (<em>downstream sensitivity</em>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Information evolution</em>; <em>downstream sensitivity</em>; <em>preliminary release</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan matriks 2×2 kestabilan–sensitivitas: tugas hilir dengan sensitivitas rendah boleh langsung berjalan saat informasi hulu masih berevolusi; tugas dengan sensitivitas tinggi wajib menunggu informasi hulu cukup stabil atau memakai margin desain aman [S2][S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pemesanan bahan baku baja lembaran umum dapat dimulai lebih awal karena sensitivitas perubahan bentuk rendah, sedangkan pembuatan cetakan baja akhir harus menunggu ukuran lubang baut stabil. Latihan: Kelompokkan 4 aktivitas pengembangan pompa ke dalam kategori 'aman diparalelkan dini' atau 'wajib tunggu kepastian'.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan stokastik keputusan di bawah ketidakpastian tingkat lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar teori bagi Bab 7 (keputusan paralel dengan informasi belum lengkap).</p>
  <h4>Kesalahan umum</h4>
  <p>Menahan seluruh aktivitas pemasok sampai 100% detail kecil termasuk warna label selesai diputuskan.</p>
  </details>
  <details>
  <summary><h3>D. Gejala Kultur Terisolasi (Silo) yang Menghambat Kolaborasi</h3></summary>
  <p><strong>Catatan:</strong> Mengenali sinyal komunikasi yang menandakan departemen masih bekerja dengan target lokal yang saling bertabrakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengenali empat gejala silo fungsional yang merusak pelaksanaan rekayasa serentak.</p>
  <h4>Poin bahasan</h4>
  <p>Optimasi lokal (R&amp;D hanya kejar performa, pembelian hanya kejar harga termurah); saling menyalahkan saat revisi terlambat; bahasa teknis berbeda antara desainer dan operator bengkel; kepemilikan data terpisah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Functional silo</em>; <em>local sub-optimization</em>; tujuan bersama produk (<em>shared product objective</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan pemeriksaan cepat dengan tiga pertanyaan: (1) apakah tiap fungsi diukur berdasarkan keberhasilan produk utuh atau hanya metrik departemen sendiri? (2) seberapa sering rapat lintas fungsi dilakukan sebelum CDR? (3) apakah keluhan bengkel langsung masuk ke revisi konsep? [S1][S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bagian pembelian mengganti bahan paking demi hemat Rp3.000/unit tanpa memberi tahu R&amp;D sehingga pompa bocor saat uji pelanggan dan menimbulkan biaya garansi berlipat. Latihan: Identifikasi satu konflik metrik antar-departemen yang paling sering terjadi di tempat kerja atau proyek Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada interaksi kerja teknis pengembangan produk, bukan restrukturisasi HR perusahaan.</p>
  <h4>Keterkaitan</h4>
  <p>Mendorong pembaca memasuki Bab 2 mengenai pembentukan tim produk multidisiplin.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalahkan karakter pribadi anggota tim padahal akar masalahnya adalah sasaran kerja departemen yang saling berlawanan.</p>
  </details>
  <details>
  <summary><h3>E. Kapan Pendekatan Sekuensial Tetap Cukup dan Masuk Akal</h3></summary>
  <p><strong>Catatan:</strong> Menjaga objektivitas bahwa rekayasa serentak bukan solusi wajib untuk proyek sangat sederhana atau satu kali pakai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memutuskan kapan alur sekuensial sederhana lebih efisien daripada membentuk tim serentak penuh.</p>
  <h4>Poin bahasan</h4>
  <p>Proyek modifikasi sangat kecil (&lt;2 minggu); tidak ada perkakas khusus atau pemasok baru; dikerjakan oleh satu insinyur tunggal; biaya koordinasi melampaui penghematan waktu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Coordination overhead</em>; ambang kompleksitas proyek.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan aturan praktis: jalankan pendekatan CE penuh bila proyek melibatkan $\ge 2$ disiplin teknis berbeda, perkakas khusus/biaya NRE berarti, atau tekanan tenggat waktu melampaui kapasitas pengerjaan berurutan [S3][S6].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengubah panjang braket standar sederhana di bengkel sendiri untuk satu pesanan pelanggan tidak memerlukan rapat tim lintas fungsi 6 orang; cukup tinjauan cepat satu desainer dan teknisi las. Latihan: Bandingkan dua proyek—revisi warna kotak vs pengembangan kipas industri baru—dan tentukan pendekatan yang tepat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merendahkan disiplin ketelitian gambar; proyek kecil pun tetap wajib memenuhi verifikasi mutu dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan batas penerapan skala kecil yang akan diperdalam kembali di Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan birokrasi tim rekayasa serentak penuh pada modifikasi satu baut standar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Tim Produk Multidisiplin dalam Satu Forum Bersama</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan cara merancang dan mengoperasikan tim produk inti (Integrated Product Team) yang menyatukan desain, manufaktur, kualitas, pengadaan, dan purnajual.</p>
  <details>
  <summary><h3>A. Komposisi Inti Tim Produk Lintas Fungsi</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan peran wajib dalam satu forum agar setiap tahap siklus hidup produk terwakili sejak hari pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyusun struktur tim produk inti yang ringkas dan proporsional untuk produk mekanikal.</p>
  <h4>Poin bahasan</h4>
  <p>Peran wajib: pemimpin proyek/produk, perancang mekanikal, insinyur manufaktur/proses, penjaminan mutu, pembelian/rantai pasok, dan perwakilan layanan purnajual; pembedaan anggota inti vs spesialis pendukung.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>IPT (<em>Integrated Product Team</em>); anggota inti (<em>core team</em>); spesialis konsultatif (<em>extended team</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Batasi ukuran anggota inti sebanyak $5\text{–}8$ orang agar komunikasi tetap cepat dan keputusan tidak macet. Untuk keahlian khusus (mis. analisis termal lanjut atau regulasi hukum), libatkan sebagai anggota pendukung pada sesi yang relevan saja [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tim inti proyek mesin pengering biji kopi berisi 6 peran: Ketua Produk, Desainer Mekanikal, Teknisi Fabrikasi, Insinyur Mutu, Pembeli Komponen, dan Koordinator Servis. Latihan: Susun daftar anggota inti dan 2 spesialis pendukung untuk proyek kursi roda mekanik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas skema kompensasi atau jenjang karier karyawan.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat komposisi tinjauan konsep yang dibahas pada Buku 69.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan 18 orang dari seluruh divisi ke rapat inti mingguan sehingga diskusi melenceng dan keputusan selalu tertunda.</p>
  </details>
  <details>
  <summary><h3>B. Menetapkan Sasaran Bersama (Shared Charter) Tim Produk</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan ekspektasi biaya, mutu, waktu, dan keselamatan agar seluruh fungsi bergerak ke satu arah yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu merumuskan piagam tim produk satu halaman yang mengikat seluruh fungsi lintas disiplin.</p>
  <h4>Poin bahasan</h4>
  <p>Isi piagam ringkas: sasaran kinerja utama, target biaya unit, tanggal peluncuran, batas keselamatan wajib, cakupan keputusan tim, dan aturan main rapat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Team Charter</em>; <em>triple constraint + safety</em>; keselarasan prioritas (<em>trade-off hierarchy</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan urutan prioritas resmi sejak awal (mis. 1. Keselamatan, 2. Kinerja inti, 3. Biaya unit, 4. Jadwal). Urutan ini menjadi penunjuk objektif ketika konflik target muncul di tengah proyek [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Piagam tim kipas industri menetapkan keselamatan pelindung jari sebagai syarat mutlak tidak dapat ditawar, target biaya pokok maksimal Rp210.000/unit, dan jadwal rilis 17 minggu. Latihan: Tulis tiga kalimat prioritas produk yang jelas untuk proyek alat pemotong kertas kantor.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan pengganti kontrak bisnis perusahaan dengan pelanggan eksternal.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi acuan langsung saat memecahkan konflik biaya vs kinerja pada Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Memulai proyek lintas fungsi tanpa kesepakatan prioritas tertulis sehingga setiap fungsi merasa targetnya adalah yang paling utama.</p>
  </details>
  <details>
  <summary><h3>C. Irama Komunikasi dan Efisiensi Forum Bersama</h3></summary>
  <p><strong>Catatan:</strong> Mengganti banyak rapat bilateral yang membingungkan dengan satu forum sinkronisasi teratur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu merancang jadwal komunikasi tim lintas fungsi yang hemat waktu namun berdaya tangkap tinggi.</p>
  <h4>Poin bahasan</h4>
  <p>Rapat koordinasi singkat mingguan (stand-up teknis); forum tinjauan isu mingguan 60–90 menit; papan visual isu terbuka dan status milestone.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Co-location</em> fisik/virtual; efisiensi waktu koordinasi $\eta_{kom} = \frac{T_{bilateral} - T_{joint}}{T_{bilateral}} \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan satu forum terpadu untuk membahas ketergantungan lintas fungsi agar semua anggota mendengar fakta dan keputusan yang sama pada saat yang sama [S1][S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menggantikan $4$ rapat bilateral terpisah (total $4.0$ jam/minggu) dengan $1$ forum lintas fungsi bersama ($1.5$ jam/minggu) menghemat $62.5\%$ waktu koordinasi sekaligus mencegah informasi berbeda antar-bagian (terverifikasi Python). Latihan: Susun agenda rutin 60 menit mingguan untuk tim produk mekanikal beranggotakan 5 orang.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metodologi Scrum harian terperinci untuk pengembangan perangkat lunak.</p>
  <h4>Keterkaitan</h4>
  <p>Selaras dengan disiplin notulen dan daftar tindakan pada Buku 69.</p>
  <h4>Kesalahan umum</h4>
  <p>Membahas perubahan penting hanya lewat obrolan pribadi berdua lalu lupa mengabarkan anggota manufaktur dan mutu.</p>
  </details>
  <details>
  <summary><h3>D. Menyatukan Bahasa Teknis Desain, Bengkel, dan Purnajual</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan salah tafsir istilah antar-spesialisasi saat meninjau desain awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menggunakan alat bantu visual sederhana agar seluruh fungsi memahami implikasi desain yang sama.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan cara membaca informasi (desainer fokus CAD 3D, operator fokus jig/alat, mutu fokus cara ukur, servis fokus akses bongkar); peran sketsa penampang, model cetak 3D, dan daftar bagian terstruktur.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Boundary object</em> (artefak penghubung lintas disiplin); <em>shared technical vocabulary</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat membahas isu kritis, wajib tampilkan objek visual konkret (sketsa diberi dimensi utama, foto sampel lama, atau maket fisik) daripada deskripsi kalimat abstrak semata [S3][S6].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Alih-alih berkata 'jarak ruang baut sudah cukup', desainer menampilkan tampilan penampang 1:1 dengan gambar siluet kunci pas standar sehingga teknisi perakitan langsung melihat adanya hambatan dinding samping. Latihan: Sebutkan satu artefak visual yang paling membantu menjelaskan urutan perakitan kepada tim bengkel.</p>
  <h4>Batas Cakupan</h4>
  <p>Penggunaan prototipe dini sebagai bahasa bersama dibahas lebih mendalam pada Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan praktis menuju Bab 3 (komunikasi dengan pemasok eksternal).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyajikan analisis tegangan warna-warni rumit kepada teknisi bengkel tanpa menerjemahkannya ke ukuran dan risiko nyata di mesin.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Kesehatan Kolaborasi Tim Lintas Fungsi</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan indikator sederhana untuk mengecek apakah forum bersama benar-benar bekerja atau sekadar formalitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menilai keterlibatan nyata tiap fungsi dalam forum produk melalui tanda-tanda terukur.</p>
  <h4>Poin bahasan</h4>
  <p>Rasio kehadiran penentu keputusan; kecepatan penyelesaian isu lintas fungsi; keseimbangan suara dalam diskusi (bukan didominasi satu fungsi).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Cross-functional engagement</em>; waktu tunggu keputusan (<em>decision latency</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan tinjauan singkat 10 menit setiap akhir fase: tanyakan dua hal—(1) isu apa yang berhasil dicegah berkat forum bersama? (2) fungsi mana yang masukannya masih terlalu terlambat diterima? [S1][S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Evaluasi akhir fase konsep menemukan masukan pengadaan selalu masuk terlambat karena wakilnya tidak diberi paket baca sebelum rapat; perbaikan langsung dilakukan dengan jadwal kirim H-2. Latihan: Rancang 3 pertanyaan refleksi singkat untuk memeriksa kesehatan forum tim Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan instrumen survei psikologi kepuasan kerja SDM.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kualitas tim dengan indikator pengurangan perubahan terlambat pada Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan fungsi mutu dan purnajual hanya hadir sebagai pendengar diam di ruang rapat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Keterlibatan Dini Pemasok (Early Supplier Involvement / ESI)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan manfaat, metode seleksi, dan batasan risiko dalam mengajak pemasok komponen kritis ikut berdiskusi sejak tahap konsep.</p>
  <details>
  <summary><h3>A. Nilai Strategis Mengajak Pemasok Sebelum Gambar Dikunci</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa keahlian proses pemasok sering kali menjadi sumber penghematan biaya dan perbaikan mutu terbesar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengenali komponen mana yang paling diuntungkan oleh keterlibatan dini pemasok (ESI).</p>
  <h4>Poin bahasan</h4>
  <p>Tiga kontribusi utama pemasok: kelayakan proses/toleransi realistis, usulan material atau komponen standar pengganti, dan penekanan waktu tunggu perkakas; rujukan temuan Ragatz dkk. (1997) [S5].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ESI (<em>Early Supplier Involvement</em>); komponen kotak abu-abu (<em>gray-box design</em>) vs kotak hitam (<em>black-box</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prioritaskan ESI pada komponen yang menyumbang biaya besar (kelas A), membutuhkan perkakas khusus (cetakan/die), atau memiliki risiko waktu tunggu panjang. Hindari melibatkan pemasok untuk komponen standar murah yang sudah tersedia bebas di pasaran [S5].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengajak pembuat cetakan injeksi sejak tahap konsep penutup pompa memungkinkan penggabungan dua dinding pengaku sehingga menurunkan biaya cetakan sekitar 12% dan memangkas siklus pendinginan. Latihan: Pilih dua dari enam komponen rakitan bor tangan yang paling layak menerapkan ESI.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas negosiasi kontrak harga akhir atau strategi pembelian strategis tingkat korporasi.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi kesiapan pemasok yang diperiksa pada gerbang CDR dan PRR di Buku 69.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengirim gambar final jadi ke pemasok dengan status 'tawar harga saja' lalu menyesal karena desain ternyata mahal dibuat di mesin mereka.</p>
  </details>
  <details>
  <summary><h3>B. Memilih Pemasok yang Tepat untuk Kolaborasi Teknis Dini</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kriteria kesiapan pemasok agar keterlibatan dini menghasilkan nilai teknis, bukan kebocoran waktu atau desain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menilai kelayakan teknis dan kepercayaan pemasok sebelum diundang ke sesi desain.</p>
  <h4>Poin bahasan</h4>
  <p>Kriteria seleksi: kapabilitas teknis rekayasa, rekam jejak mutu & ketepatan waktu, kesediaan berbagi umpan balik DFM secara terbuka, serta kejelasan perlindungan kerahasiaan (NDA).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Supplier engineering capability</em>; NDA (<em>Non-Disclosure Agreement</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan penyaringan 4 kriteria berbobot sederhana sebelum mengundang pemasok: (1) kemampuan proses relevan, (2) dukungan insinyur aplikasi, (3) riwayat mutu stabil, dan (4) kesiapan menandatangani NDA [S5].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk poros baja paduan dengan pengerasan induksi, tim memilih pemasok lokal yang memiliki insinyur proses dan mesin uji kekerasan internal meski harga per unitnya 3% lebih tinggi dari bengkel umum tanpa layanan teknis. Latihan: Sebutkan dua pertanyaan teknis yang wajib diajukan saat menyeleksi pemasok pengecoran aluminium untuk ESI.</p>
  <h4>Batas Cakupan</h4>
  <p>Aspek hukum penyusunan pasal NDA berada di luar cakupan buku teknik ini.</p>
  <h4>Keterkaitan</h4>
  <p>Berperan sebagai prasyarat penting sebelum memulai paralelisasi pemesanan perkakas pada Subbab 3.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih mitra ESI semata-mata berdasarkan penawaran harga paling rendah tanpa mengecek kapabilitas teknik mereka.</p>
  </details>
  <details>
  <summary><h3>C. Paralelisasi Waktu Tunggu Perkakas dan Material Khusus</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara memangkas waktu tunggu peluncuran dengan memulai aktivitas persiapan pemasok lebih awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung potensi penghematan waktu dari tumpang tindih aktivitas desain akhir dan persiapan perkakas pemasok.</p>
  <h4>Poin bahasan</h4>
  <p>Aktivitas yang dapat didorong maju: pemesanan blok baja cetakan awal (<em>rough block</em>), validasi alur pemesinan, serta uji coba sampel material; batas risiko perubahan ukuran akhir.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Tooling lead-time compression</em>; $\Delta T_{ESI} = T_{tanpa\ ESI} - T_{dengan\ ESI}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan tahap persiapan pemasok yang tahan perubahan kecil (seperti pengadaan blok material kasar dan desain dasar dudukan cetakan) agar berjalan paralel saat detail kosmetik akhir masih disempurnakan [S1][S5].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan ESI, pemasok memesan blok baja cetakan dan menyiapkan program mesin dasar 3 minggu sebelum gambar detail akhir dirilis, memangkas waktu tunggu total dari $10$ minggu menjadi $7$ minggu (hemat $3$ minggu, terverifikasi Python). Latihan: Sebutkan satu risiko yang timbul jika pemasok sudah memotong rongga inti cetakan sebelum ukuran akhir disepakati.</p>
  <h4>Batas Cakupan</h4>
  <p>Penghematan waktu tetap wajib menjaga kendali persetujuan sampel pertama (FAI).</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung dengan keputusan paralel berbasis risiko pada Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memerintahkan pemasok mulai memotong baja cetakan permanen ketika desain produk masih sering berubah-ubah.</p>
  </details>
  <details>
  <summary><h3>D. Mengelola Risiko Ketergantungan Tunggal dan Hak Kekayaan Intelektual</h3></summary>
  <p><strong>Catatan:</strong> Menjaga keseimbangan antara kedekatan kolaborasi dengan perlindungan kebebasan pasokan perusahaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu merumuskan langkah mitigasi agar ESI tidak menciptakan ketergantungan penuh pada satu pemasok.</p>
  <h4>Poin bahasan</h4>
  <p>Risiko <em>single-source lock-in</em>; kepemilikan gambar/cetakan (<em>tooling ownership</em>); spesifikasi berbasis fungsi/antarmuka agar tetap ada peluang pemasok alternatif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Lock-in risk</em>; kepemilikan IP (<em>Intellectual Property</em>); dokumentasi antarmuka terbuka.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan kesepakatan tertulis sebelum desain bersama dimulai: siapa pemilik fisik cetakan/jig, siapa pemilik gambar kerja final, serta syarat minimal dua pemasok terkualifikasi untuk komponen kritis jangka panjang [S5].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Perusahaan membiayai penuh cetakan rumah kipas dan memegang kontrak kepemilikan cetakan serta gambar 2D/3D final, sehingga bila pemasok pertama bermasalah kapasitas, cetakan dapat dipindahkan. Latihan: Identifikasi satu bahaya bisnis bila perusahaan membiarkan pemasok memegang seluruh gambar detail komponen utama tanpa salinan internal.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan panduan hukum sengketa paten atau arbitrase pengadaan.</p>
  <h4>Keterkaitan</h4>
  <p>Sejalan dengan aturan pembekuan antarmuka pemasok pada Buku 69.</p>
  <h4>Kesalahan umum</h4>
  <p>Berbagi seluruh rahasia desain produk kepada pemasok baru sebelum adanya kesepakatan kerahasiaan dan kepemilikan cetakan.</p>
  </details>
  <details>
  <summary><h3>E. Protokol Pertemuan Tinjauan DFM Bersama Pemasok</h3></summary>
  <p><strong>Catatan:</strong> Mengatur format diskusi teknis singkat bersama pemasok agar menghasilkan masukan yang langsung dapat dieksekusi desainer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memfasilitasi sesi tinjauan manufakturabilitas bersama pemasok secara terstruktur.</p>
  <h4>Poin bahasan</h4>
  <p>Paket input minimum (model 3D kasar, perkiraan volume tahunan, target harga kasar, toleransi kritis); pencatatan usulan pemasok dalam daftar perubahan terverifikasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Joint DFM Review</em>; lembar usulan perbaikan proses pemasok.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan sesi 60 menit dengan fokus tiga pertanyaan: (1) fitur mana yang paling menaikkan biaya atau risiko cacat? (2) toleransi mana yang bisa dilonggarkan tanpa merusak fungsi? (3) material/ukuran standar apa yang lebih mudah didapat? [S4][S5].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada sesi 60 menit bersama pemasok potong laser dan tekuk, desainer mengubah sudut tekuk dalam dan menyatukan 3 ukuran lubang berbeda menjadi 1 ukuran standar sehingga memangkas waktu setel mesin. Latihan: Tulis tiga informasi awal yang wajib Anda lampirkan saat mengundang pemasok ke tinjauan DFM awal.</p>
  <h4>Batas Cakupan</h4>
  <p>Metode perhitungan DFM/DFA terperinci merujuk pada Buku 64 (Dirancang Agar Mudah Dibuat).</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani pembahasan ESI menuju Bab 4 (DFMA dan QFD sebagai penggerak CE).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengadakan rapat dengan pemasok tanpa memberi tahu perkiraan volume produksi tahunan sehingga rekomendasi proses pemasok meleset.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: DFMA dan QFD sebagai Penggerak Rekayasa Serentak</h2></summary>
<p><strong>Catatan:</strong> Bab ini menunjukkan bagaimana metode DFMA dan QFD bekerja sebagai alat penghubung nyata agar tim lintas fungsi dapat menerjemahkan suara pelanggan sekaligus kemudahan manufaktur dalam satu meja.</p>
  <details>
  <summary><h3>A. Peran DFMA sebagai Jembatan Antara Tim Desain dan Produksi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana analisis kemudahan pembuatan dan perakitan menyatukan pandangan perancang dan operator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjelaskan kontribusi praktis DFMA dalam menurunkan biaya serta mempercepat alur kerja rekayasa serentak.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga prinsip inti Boothroyd-Dewhurst: minimalkan jumlah komponen melalui uji 3 pertanyaan, rancang fitur swa-selaras untuk kemudahan rakit, dan selaraskan bentuk dengan proses manufaktur nyata [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>DFMA (<em>Design for Manufacture and Assembly</em>); efisiensi perakitan; pengurangan komponen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan prinsip DFMA bersama tim lintas fungsi tepat sebelum desain detail dibekukan: setiap penggabungan dua komponen menjadi satu mengurangi sekaligus gambar, nomor part, pemasok, dan waktu perakitan [S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan menggabungkan braket dudukan dan klip kabel menjadi satu bagian pelat tekuk, tim menghilangkan 2 sekrup, 2 mur, dan mengurangi waktu rakit di lini sebanyak 18 detik per unit. Latihan: Ambil satu rakitan sederhana (mis. penjepit meja) dan identifikasi 1 komponen yang berpotensi digabung tanpa mengganggu fungsi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang tabel waktu perakitan Boothroyd-Dewhurst lengkap (dibahas penuh di Buku 64).</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan disiplin tim lintas fungsi (Bab 2) dengan target biaya pada Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan DFMA sendirian setelah gambar detail rampung sehingga usulan penyederhanaan ditolak karena jadwal sudah mepet.</p>
  </details>
  <details>
  <summary><h3>B. Peran QFD sebagai Jembatan Antara Suara Pelanggan dan Rekayasa</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana matriks House of Quality menjaga agar perubahan demi manufaktur tidak mengorbankan hal yang paling penting bagi pelanggan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memanfaatkan matriks QFD ringkas untuk menguji dampak kompromi desain di forum tim serentak.</p>
  <h4>Poin bahasan</h4>
  <p>Hubungan antara kebutuhan pelanggan (<em>Voice of Customer</em> / VoC), spesifikasi teknis terukur, dan bobot kepentingan; pembacaan matriks korelasi antar-parameter (<em>roof matrix</em>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>QFD (<em>Quality Function Deployment</em>); <em>House of Quality</em> (HoQ); korelasi positif/negatif antar-spesifikasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum tim menyetujui penghematan biaya atau penyederhanaan produksi, cek baris kebutuhan pelanggan bernilai bobot tertinggi di QFD: pastikan spesifikasi teknis yang menopang bobot tersebut tidak turun di bawah batas penerimaan [S3][S6].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kipas industri, bobot tertinggi pelanggan adalah 'aliran udara kencang' dan 'suara tidak berisik'; tim menolak usulan mengurangi jumlah bilah yang membuat suara mendengung di atas batas meski biaya cetakan turun sedikit. Latihan: Sebutkan satu konflik korelasi negatif klasik antara kebutuhan pelanggan dan kemudahan manufaktur pada produk vakum rumah tangga.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang tutorial lengkap pembuatan House of Quality 10-langkah (merujuk pada buku penjabaran kebutuhan pelanggan sebelumnya).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan objektif dalam rapat konflik target biaya vs kinerja pada Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat matriks QFD sangat besar sekali di awal proyek lalu tidak pernah membukanya lagi saat pengambilan keputusan teknis.</p>
  </details>
  <details>
  <summary><h3>C. Menggabungkan QFD dan DFMA dalam Satu Alur Keputusan</h3></summary>
  <p><strong>Catatan:</strong> Menyusun urutan penggunaan QFD terlebih dulu (menentukan apa yang penting) diikuti DFMA (menentukan cara paling sederhana mewujudkannya).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu merancang alur keputusan gabungan QFD–DFMA untuk satu proyek produk baru.</p>
  <h4>Poin bahasan</h4>
  <p>Siklus ringkas: QFD mengunci target kinerja & prioritas $\rightarrow$ konsep awal dipilih $\rightarrow$ DFMA menyederhanakan rakitan & komponen $\rightarrow$ cek ulang terhadap target QFD.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Value-preserving simplification</em>; gerbang sinkronisasi VoC–DFM.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan pemeriksaan bolak-balik dua langkah: setiap kali DFMA mengusulkan pengurangan fitur atau penggabungan komponen, verifikasi di baris QFD apakah ada kebutuhan bernilai bobot tinggi (skor 4–5) yang ikut terpengaruh [S3][S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penggabungan dua bagian gagang plastik lulus uji DFMA (hemat 1 sekrup dan 12 detik rakit) dan tetap lulus uji QFD (kenyamanan genggaman serta kekuatan beban tidak berkurang). Latihan: Susun satu contoh di mana penghematan DFMA harus ditolak karena menurunkan nilai QFD pelanggan.</p>
  <h4>Batas Cakupan</h4>
  <p>Disajikan pada tingkat integrasi tim serentak, bukan perhitungan indeks biaya rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan metodologi perancangan konsep dengan tinjauan desain detail di Buku 69.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap DFMA hanya soal memotong biaya dengan cara menghapus fitur yang justru menjadi keunggulan utama produk.</p>
  </details>
  <details>
  <summary><h3>D. Menghindari Penggunaan DFMA dan QFD Secara Terpisah</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kerugian bila pemasaran memakai QFD sendiri dan manufaktur memakai DFMA sendiri tanpa forum bersama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengidentifikasi dan memperbaiki pemisahan pemakaian alat bantu antar-departemen.</p>
  <h4>Poin bahasan</h4>
  <p>Kasus QFD terisolasi (target sangat tinggi namun mustahil diproduksi murah); kasus DFMA terisolasi (murah dibuat namun tidak laku di pasar); integrasi data dalam satu lembar ringkas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Tool isolation</em>; penyelarasan lintas fungsi berbasis data.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Wajibkan satu halaman ringkasan bersama yang memuat 5 kebutuhan pelanggan teratas (dari QFD) berdampingan dengan 5 pemicu biaya/rakit terbesar (dari DFMA) pada setiap rapat tim produk [S3][S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam satu halaman ringkasan kipas industri, tim langsung melihat bahwa kebisingan rendah (prioritas #1 pelanggan) dan pemasangan pelindung kawat (biaya rakit #1 pabrik) keduanya terpengaruh oleh desain bingkai depan sehingga diselesaikan sekaligus. Latihan: Gabungkan 3 kebutuhan pelanggan dan 2 isu manufaktur ke dalam satu ringkasan konflik desain.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memaksakan penggunaan perangkat lunak QFD/DFMA komersial khusus.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi contoh praktis pengurangan silo fungsional yang dibahas pada Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghabiskan berminggu-minggu memperindah tampilan matriks tanpa pernah memakainya untuk mengambil keputusan nyata di rapat.</p>
  </details>
  <details>
  <summary><h3>E. Alat Bantu Pelengkap Ringan: Daftar Periksa X (DfX) Terpilih</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan secara ringkas cara tim memilih sudut pandang DfX lain yang paling relevan tanpa membebani jadwal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memilih 1–2 sudut pandang DfX tambahan sesuai jenis produk di luar DFMA.</p>
  <h4>Poin bahasan</h4>
  <p>Contoh DfX terpilih: DfS (<em>Design for Serviceability</em> untuk produk aus tinggi), DfR (<em>Design for Reliability</em> untuk tugas berat), dan DfE (<em>Design for Environment</em>/daur ulang).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>DfX prioritization</em>; aturan maksimal 2 fokus DfX tambahan per proyek.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih DfX tambahan berdasarkan pemicu risiko terbesar produk selama masa hidupnya (maksimal 2 fokus tambahan agar diskusi tim tidak melebar) [S4][S6].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk mesin cuci, selain DFMA, tim memilih DfS (kemudahan ganti pompa pembuangan) dan DfE (pengurangan bahan berbahaya serta pemisahan plastik). Latihan: Pilih 2 fokus DfX paling penting untuk produk alat cukur listrik bertenaga baterai.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang uraian rinci seluruh varian DfX yang dibahas pada Buku 65.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kerangka DFMA ke pandangan siklus hidup produk penuh pada Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mengoptimalkan sepuluh tujuan DfX sekaligus secara agresif pada satu produk sederhana sehingga jadwal tidak pernah selesai.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Siklus Hidup Produk sebagai Kerangka Kerja Bersama</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan sudut pandang seluruh fungsi ke dalam satu peta siklus hidup produk dari perencanaan hingga akhir pakai agar keputusan desain selalu mempertimbangkan akibat jangka panjang.</p>
  <details>
  <summary><h3>A. Enam Fase Siklus Hidup Produk dalam Forum Tim</h3></summary>
  <p><strong>Catatan:</strong> Memetakan perjalanan lengkap produk sehingga tidak ada departemen yang hanya peduli pada fasenya sendiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjelaskan kontribusi masing-masing fungsi pada enam fase utama siklus hidup produk.</p>
  <h4>Poin bahasan</h4>
  <p>Fase: (1) Perencanaan & Konsep, (2) Perancangan Detail, (3) Pengadaan & Perkakas, (4) Produksi & Perakitan, (5) Pemakaian & Servis Pelanggan, dan (6) Akhir Pakai/Daur Ulang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Product Life Cycle</em> (PLC) rekayasa; <em>life-cycle ownership</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat tabel 6 baris (fase) $\times$ 3 kolom (tujuan utama, risiko terbesar, fungsi penanggung jawab utama) sebagai peta orientasi bersama pada rapat perdana proyek [S1][S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di fase 5 (Pemakaian & Servis), keputusan baut tersembunyi yang tampak rapi di fase 2 ternyata menaikkan biaya teknisi servis 2 kali lipat. Latihan: Identifikasi satu keputusan di fase perancangan yang paling sering menyusahkan fase produksi dan satu yang menyusahkan fase servis.</p>
  <h4>Batas Cakupan</h4>
  <p>Berbeda dari siklus hidup pemasaran (perkenalan, tumbuh, matang, turun); bab ini berfokus pada siklus rekayasa fisik produk.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kerangka payung bagi gerbang desain (Buku 69) dan penghentian produk EOL.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap tanggung jawab tim desain otomatis selesai begitu produk lolos uji pabrik pertama.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung Biaya Kepemilikan dan Keputusan Trade-off Awal</h3></summary>
  <p><strong>Catatan:</strong> Mengingatkan tim bahwa biaya desain yang kecil di awal mengunci sebagian besar biaya selama seluruh masa hidup produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menerapkan perspektif biaya siklus hidup sederhana dalam diskusi pilihan konsep.</p>
  <h4>Poin bahasan</h4>
  <p>Biaya akuisisi/produksi vs biaya operasi (energi/bahan habis), perawatan/suku cadang, dan pembuangan akhir; konsep <em>locked-in cost</em> (sekitar 70–80% biaya terikat di tahap konsep menurut literatur perancangan).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>LCC (<em>Life-Cycle Cost</em>) konseptual; <em>cost commitment curve</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan dua konsep desain tidak hanya dari harga jual/biaya buat unit awal, melainkan perkiraan kasar $LCC = C_{buat} + C_{energi} + C_{servis} + C_{akhir}$ selama umur rencana produk [S3][S6].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memilih motor efisiensi sedikit lebih tinggi pada kipas industri menaikkan biaya produksi Rp40.000/unit namun menghemat listrik pelanggan lebih dari Rp150.000 selama 3 tahun pemakaian. Latihan: Sebutkan dua contoh komponen di mana memilih bahan termurah justru menaikkan total biaya selama umur pakai produk.</p>
  <h4>Batas Cakupan</h4>
  <p>Estimasi LCC di sini bersifat kualitatif/konseptual untuk mendukung keputusan tim serentak, bukan model akuntansi finansial rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar pengambilan keputusan saat terjadi konflik biaya pada Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengejar biaya material paling murah tanpa menghitung dampak kenaikan klaim garansi atau konsumsi listrik.</p>
  </details>
  <details>
  <summary><h3>C. Umpan Balik Fase Pemakaian ke Perencanaan Produk Baru</h3></summary>
  <p><strong>Catatan:</strong> Menutup lingkaran informasi agar data nyata dari pelanggan dan bengkel servis menjadi input desain generasi berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu merancang saluran umpan balik sederhana dari layanan purnajual ke tim desain baru.</p>
  <h4>Poin bahasan</h4>
  <p>Sumber data: keluhan pelanggan, komponen paling sering dipesan sebagai suku cadang, laporan gagal lapangan, dan catatan teknisi servis; penyaringan 3 masalah teratas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Closed-loop life-cycle feedback</em>; <em>field failure Pareto</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap memulai proyek pengembangan generasi baru, wajib buka rapat dengan tinjauan 15 menit berisi 3 kegagalan lapangan teratas dan 3 keluhan perawatan terbesar dari produk sebelumnya [S1][S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Data penjualan suku cadang menunjukkan sakelar putar kipas dipesan 4 kali lebih sering dibanding komponen lain; pada model generasi baru, tim langsung beralih ke sakelar bertingkat yang teruji siklus lebih panjang. Latihan: Daftarkan tiga sumber informasi lapangan internal yang paling cepat dapat diakses tanpa riset pasar mahal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengolahan statistik besar-besaran (big data) keluhan media sosial.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan pelajaran lapangan dengan umpan balik produksi awal pada Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Merancang produk generasi ke-2 dari nol hanya berdasarkan ide kreatif di ruang rapat tanpa pernah melihat data kerusakan generasi ke-1.</p>
  </details>
  <details>
  <summary><h3>D. Menyiapkan Kemudahan Servis dan Disassembly Sejak Tahap Konsep</h3></summary>
  <p><strong>Catatan:</strong> Mencegah jebakan desain tertutup mati yang memaksa pelanggan membuang seluruh produk hanya karena satu bagian kecil rusak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengevaluasi kemudahan bongkar-pasang komponen aus menggunakan aturan praktis sederhana.</p>
  <h4>Poin bahasan</h4>
  <p>Akses alat standar tanpa perlu membuka bagian tidak terkait; pemisahan komponen aus (bantalan, segel, sikat, sekring); penggunaan sambungan lepas (baut/klip) dibanding lem/las mati pada area servis (Boothroyd, Dewhurst, &amp; Knight, 2011 [S4]; Pahl et al., 2007 [S6]).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Design for Disassembly</em> (DfD); akses komponen cepat aus (<em>wear-item access</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kemudahan servis di atas gambar konsep: hitung berapa langkah bongkar (dan jenis alat) yang diperlukan untuk mengganti komponen paling cepat aus. Targetkan akses cepat (&lt;5 langkah bila memungkinkan) [S4][S6].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengubah penutup filter udara dari pengikatan 6 sekrup tersembunyi menjadi kait jepit tanpa alat memangkas waktu pembersihan pelanggan dari 10 menit menjadi 30 detik. Latihan: Sebutkan dua sambungan permanen yang sebaiknya dihindari pada produk pompa air rumah tangga.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk alasan keselamatan listrik tegangan tinggi tertentu, penutup justru wajib memerlukan alat khusus agar tidak mudah dibuka sembarangan.</p>
  <h4>Keterkaitan</h4>
  <p>Sejalan dengan tinjauan fungsi purnajual pada Buku 69.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan lem permanen atau pengelasan penuh pada komponen yang harus diganti berkala setiap tahun.</p>
  </details>
  <details>
  <summary><h3>E. Merencanakan Akhir Pakai dan Kepatuhan Material Berkelanjutan</h3></summary>
  <p><strong>Catatan:</strong> Memberikan kesadaran dasar tentang kemudahan pemisahan material dan penghindaran zat terlarang pada akhir masa pakai produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memasukkan pertimbangan dasar akhir pakai ke dalam diskusi siklus hidup tim.</p>
  <h4>Poin bahasan</h4>
  <p>Tanda jenis plastik (simbol daur ulang ISO); kemudahan pemisahan logam dari plastik; penghindaran pelapis atau zat berbahaya yang membatasi daur ulang dan ekspor.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Material identification marking</em>; <em>end-of-life recyclability</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan daftar periksa 3 butir akhir pakai pada tinjauan konsep: (1) apakah komponen plastik besar diberi kode resin? (2) apakah logam dan plastik mudah dipisahkan? (3) apakah baterai atau komponen elektronik mudah dilepas terpisah? [S3][S6].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menempelkan stiker kertas permanen dengan lem kuat pada rangka plastik menyulitkan daur ulang, sedangkan mencetak embos simbol langsung di cetakan memudahkan pemilahan tanpa biaya tambahan per unit. Latihan: Sebutkan satu contoh komponen yang dapat dibuat lebih mudah didaur ulang dengan mengubah jenis sambungannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya sebagai pengantar kesadaran tim; tidak membahas analisis jejak karbon LCA penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup kerangka siklus hidup produk sebelum masuk ke pengelolaan proyek dan milestone pada Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur berbagai jenis plastik berbeda dengan lem kuat pada satu bagian tunggal sehingga tidak ekonomis didaur ulang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Pengantar Manajemen Proyek Produk: Milestone dan Gerbang Bersama</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan cara mengatur irama jadwal tim lintas fungsi melalui milestone bersama, gerbang keputusan, dan identifikasi jalur tugas paralel—tanpa masuk ke CPM/PERT penuh atau scrum detail.</p>
  <details>
  <summary><h3>A. Menyusun Peta Milestone Utama Lintas Fungsi</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan seluruh departemen pada satu linimasa tunggal yang memuat tonggak keputusan bersama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyusun peta milestone 5–6 titik utama untuk proyek pengembangan produk mekanikal.</p>
  <h4>Poin bahasan</h4>
  <p>Tonggak standar: Kick-off &amp; Piagam, Gerbang Konsep, Gerbang PDR, Gerbang CDR/Pembekuan Desain, Uji Batch Awal (<em>Pilot Run</em>), dan Rilis Produksi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Cross-functional milestone</em>; linimasa induk satu halaman (<em>master schedule snapshot</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ikat setiap milestone pada keluaran nyata (<em>deliverable</em>) yang dapat diverifikasi lintas fungsi, bukan sekadar tanggal rapat atau persentase selesai subjektif [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Milestone 'Minggu 8: Gerbang CDR' ditandai keluaran nyata berupa paket gambar detail lengkap, EBOM final, dan status risiko DFMEA, bukan kalimat 'desain 80% selesai'. Latihan: Susun 5 milestone utama beserta satu bukti keluaran untuk proyek kipas meja berdurasi 16 minggu.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik perhitungan lintasan kritis CPM/PERT matematis (milik Matematika Terapan).</p>
  <h4>Keterkaitan</h4>
  <p>Selaras dengan sistem gerbang tinjauan yang diuraikan rinci pada Buku 69.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat jadwal terpisah di mana tim desain punya tanggal selesai sendiri tanpa terhubung dengan jadwal pembelian cetakan pemasok.</p>
  </details>
  <details>
  <summary><h3>B. Membedakan Tugas Berurutan, Paralel, dan Saling Bergantung (DSM Ringkas)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan Design Structure Matrix (DSM) sederhana untuk memvisualisasikan ketergantungan informasi antar-tugas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membaca matriks DSM sederhana untuk melihat tugas mana yang bisa diparalelkan dan mana yang membentuk putaran umpan balik.</p>
  <h4>Poin bahasan</h4>
  <p>Representasi matriks persegi $N \times N$: baris menerima input, kolom memberi output; tanda di bawah diagonal (<em>feedforward</em> berurutan) vs tanda di atas diagonal (<em>feedback loop</em> yang memicu iterasi) [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>DSM (<em>Design Structure Matrix</em>); kepadatan matriks $D = \frac{N_{maju} + N_{balik}}{N(N-1)} \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Petakan 5–8 tugas utama proyek dalam satu kotak DSM. Tugas yang tidak saling bertanda dapat langsung dijalankan paralel; tanda di atas diagonal wajib dibahas di forum tim untuk diurutkan ulang atau dipantau intensif agar tidak memicu iterasi mahal [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada matriks $n = 5$ tugas ($20$ kemungkinan relasi di luar diagonal) dengan $6$ ketergantungan maju dan $2$ umpan balik, diperoleh kepadatan $D = 40.0\%$ (terverifikasi Python). Dua tanda di atas diagonal menjadi prioritas rapat sinkronisasi mingguan. Latihan: Gambar kotak DSM 4×4 sederhana untuk tugas: ukuran bilah, rumah kipas, motor penggerak, dan uji kebisingan.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memperkenalkan DSM tingkat dasar untuk komunikasi tim; algoritma pengklusteran dan <em>partitioning</em> DSM lanjutan berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alat bantu langsung dalam latihan paralelisasi pompa pada Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Memperlakukan semua tugas proyek sebagai daftar garis lurus yang hanya boleh dimulai setelah baris sebelumnya selesai 100%.</p>
  </details>
  <details>
  <summary><h3>C. Mengenali Tumpuan Waktu Tunggu Panjang (Long-Lead Items)</h3></summary>
  <p><strong>Catatan:</strong> Menjaga jadwal keseluruhan proyek dengan mengidentifikasi komponen atau alat yang membutuhkan waktu pemesanan paling lama sejak awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memisahkan dan memprioritaskan aktivitas berwaktu tunggu panjang dalam jadwal tim serentak.</p>
  <h4>Poin bahasan</h4>
  <p>Contoh item berwaktu tunggu panjang: cetakan injeksi/die casting, motor listrik kustom, pengujian laboratorium sertifikasi eksternal, dan pengiriman bahan baku impor.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Long-lead item</em>; strategi pembekuan dini parsial (<em>early partial freeze</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat daftar khusus 3–5 item berwaktu tunggu terpanjang pada minggu pertama proyek. Prioritaskan pembekuan spesifikasi antarmuka item tersebut lebih awal agar pemesanan bisa dilakukan jauh sebelum desain kosmetik selesai [S3][S5].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Waktu tunggu motor DC khusus mencapai 8 minggu sementara perakitan rangka hanya 2 minggu; tim menetapkan spesifikasi torsi, daya, dan lubang dudukan motor pada minggu ke-3 agar pesanan segera jalan. Latihan: Sebutkan 2 item berwaktu tunggu panjang pada pengembangan mesin pembuat kopi otomatis.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas model matematika safety stock rantai pasok global.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan erat dengan paralelisasi perkakas pemasok pada Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyadari baru pada minggu ke-10 bahwa satu komponen khusus impor butuh waktu kirim 12 minggu sehingga peluncuran proyek mundur.</p>
  </details>
  <details>
  <summary><h3>D. Menjaga Ritme Keputusan pada Gerbang Bersama</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana rapat gerbang berfungsi sebagai titik sinkronisasi resmi untuk menyatukan pekerjaan yang berjalan paralel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menetapkan aturan main rapat gerbang agar keputusan paralel tetap terkendali.</p>
  <h4>Poin bahasan</h4>
  <p>Hubungan antara kerja paralel di antara gerbang dan pemeriksaan konvergensi di gerbang; menghindari kerja paralel tanpa batas yang berjalan ke arah berbeda.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Convergence gate</em>; penyelarasan <em>baseline</em> antar-cabang paralel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan setiap akhir periode paralelisasi ditutup dengan satu pemeriksaan konvergensi singkat untuk memastikan keluaran desain, perkakas, dan pengujian masih mengacu pada ukuran serta spesifikasi yang sama [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Setelah desain rumah dan persiapan alat uji berjalan paralel selama 3 minggu, tim melakukan pemeriksaan konvergensi 30 menit di minggu ke-6 untuk mengunci posisi lubang baut pemasangan sensor. Latihan: Tentukan dua hal yang wajib dicocokkan saat menyatukan kembali kerja paralel antara tim desain dan tim kemasan.</p>
  <h4>Batas Cakupan</h4>
  <p>Kriteria lulus/tahan dan notulen gerbang mengacu penuh pada Buku 69.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat Bab 10 mengenai hubungan rekayasa serentak dengan Design Review Buku 69.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan semua tim berlari paralel berminggu-minggu tanpa pernah mengadakan pertemuan penyelarasan tengah jalan.</p>
  </details>
  <details>
  <summary><h3>E. Batas Cakupan Manajemen Proyek Produk (Bukan Scrum/CPM Penuh)</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan porsi pembahasan manajemen proyek di dalam buku pengantar rekayasa serentak ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengenali kapan tim membutuhkan alat manajemen proyek tingkat lanjut di luar buku ini.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus buku ini: koordinasi teknis lintas fungsi, milestone bersama, pemetaan paralelisasi dasar, dan pengelolaan risiko informasi belum lengkap; hal di luar cakupan: CPM/PERT matematis penuh dan kerangka Agile/Scrum rinci.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Scope boundary</em>; pemilihan alat bantu proporsional.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan peta milestone satu halaman dan matriks DSM ringkas untuk proyek mekanikal hingga skala menengah. Bila proyek tumbuh melibatkan banyak subsistem paralel dengan ratusan tugas, gabungkan dengan disiplin penjadwalan jaringan khusus [S2][S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Proyek kipas industri dengan 6 peran inti cukup dikelola dengan peta 6 milestone dan daftar isu mingguan, belum membutuhkan sistem tiket sprint dua mingguan perangkat lunak. Latihan: Sebutkan satu perbedaan mendasar antara pengembangan perangkat lunak murni dan produk mekanikal yang memakai cetakan baja.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metodologi Agile/Scrum terperinci maupun analisis optimasi CPM/PERT penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca masuk ke inti tantangan CE: membuat keputusan paralel pada Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menyalin ritual perangkat lunak secara membabi buta pada proyek pabrik yang terikat oleh waktu tunggu fisik cetakan dan material.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Keputusan Paralel dengan Informasi Belum Lengkap dan Risiko Terkelola</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas keterampilan terpenting dalam rekayasa serentak: berani memulai pekerjaan hilir lebih awal secara terukur dengan menghitung nilai ekspektasi risiko pengerjaan ulang.</p>
  <details>
  <summary><h3>A. Membedakan Asumsi Kerja Aman dari Tebakan Berbahaya</h3></summary>
  <p><strong>Catatan:</strong> Menentukan syarat kapan sebuah asumsi sementara cukup aman dipakai sebagai dasar memulai pekerjaan hilir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu merumuskan asumsi kerja terkelola (<em>bounded assumption</em>) dengan batas toleransi yang jelas.</p>
  <h4>Poin bahasan</h4>
  <p>Asumsi berbasis rentang (bukan satu angka tebakan kaku); pencatatan status 'SEMENTARA' secara terbuka; kesepakatan batas pembaruan bila nilai akhir bergeser.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Bounded assumption</em>; <em>design margin</em>; pencatatan asumsi terbuka.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis setiap asumsi paralel dalam format 3 unsur: (1) nilai kerja sementara beserta rentang aman; (2) pemilik yang wajib mengonfirmasi; (3) tanggal paling lambat untuk mengunci angka akhir [S2][S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tim mulai merancang ruang dudukan motor memakai asumsi 'panjang motor $120 \pm 10\text{ mm}$' dengan ruang cadangan 15 mm sehingga sedikit perubahan vendor tidak memaksa rombak rangka utama. Latihan: Ubah kalimat kabur 'pakai ukuran baterai kira-kira standar' menjadi asumsi kerja terkelola.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi sementara tidak pernah boleh dipakai untuk melepaskan sertifikasi keselamatan akhir.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan konsep evolusi informasi yang diperkenalkan pada Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyembunyikan fakta bahwa suatu ukuran masih perkiraan sehingga tim hilir langsung menguncinya sebagai angka final.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung Nilai Ekspektasi Risiko Pengerjaan Ulang (Rework Risk)</h3></summary>
  <p><strong>Catatan:</strong> Memberikan perhitungan kuantitatif sederhana untuk memutuskan apakah percepatan jadwal layak dibandingkan risiko revisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membandingkan penghematan biaya keterlambatan terhadap nilai ekspektasi biaya pengerjaan ulang.</p>
  <h4>Poin bahasan</h4>
  <p>Peluang terjadinya revisi ($p_r$), biaya pengerjaan ulang bila asumsi meleset ($C_{rw}$), penghematan waktu ($\Delta t$ minggu), dan nilai biaya keterlambatan per minggu ($c_d$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai ekspektasi risiko $E[C_{rw}] = p_r \cdot C_{rw}$; keuntungan bersih ekspektasi $G_{net} = (\Delta t \cdot c_d) - E[C_{rw}]$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan tugas secara paralel hanya jika $G_{net} &gt; 0$ DAN risiko terburuknya masih dalam toleransi anggaran serta tidak menyangkut bahaya keselamatan [S2][S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memulai desain jig lebih awal menghemat $\Delta t = 2$ minggu (nilai keterlambatan Rp6,000,000/minggu $\rightarrow$ manfaat kotor Rp12,000,000). Jika peluang perubahan lubang sebesar $p_r = 0.20$ dengan biaya revisi jig Rp15,000,000, maka $E[C_{rw}] = \text{Rp}3,000,000$ dan keuntungan bersih ekspektasi $G_{net} = \text{Rp}9,000,000$ (terverifikasi Python). Latihan: Tentukan keputusan bila peluang perubahan melonjak menjadi $p_r = 0{,}85$.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan ekspektasi menggunakan estimasi peluang praktis; jika proyek tidak tahan risiko revisi sekali pun (mis. biaya modal terbatas), prioritaskan nilai kasus terburuk.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi perencanaan percepatan waktu tunggu pada Bab 3 dan Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengejar penghematan jadwal 1 minggu dengan mengabaikan risiko kerugian cetakan ratusan juta rupiah saat posisi antarmuka masih spekulatif.</p>
  </details>
  <details>
  <summary><h3>C. Menggunakan Konsep Desain Berbasis Himpunan (Set-Based Thinking)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan secara ringkas kebiasaan mempertahankan beberapa opsi yang masih mungkin sambil mempersempit ruang solusi berdasarkan bukti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mencegah penguncian prematur pada satu opsi kaku ketika data uji penting belum keluar.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan <em>point-based</em> (langsung pilih satu titik ukuran lalu revisi bolak-balik) vs <em>set-based</em> (bawa 2–3 rentang opsi layak lalu pangkas yang terbukti gagal).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Set-based concurrent engineering</em>; penyempitan ruang solusi bertahap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat data penting belum final, minta tiap fungsi menyatakan daerah batas yang dapat diterima (mis. bengkel sanggup menekuk tebal 2–4 mm, struktur butuh minimal 2,5 mm $\rightarrow$ himpunan irisan aman ialah 2,5–4 mm) [S3][S6].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Alih-alih memilih satu nilai ketebalan langsung di minggu pertama lalu memicu revisi berulang, tim menyepakati rentang 2,5–3,5 mm sambil menunggu uji getaran minggu ke-4. Latihan: Tentukan daerah irisan layak antara batas berat maksimum produk (2,0 kg) dan batas kekakuan minimum rangka.</p>
  <h4>Batas Cakupan</h4>
  <p>Disajikan pada tingkat konseptual pengantar; bukan pemrograman matematika optimasi multi-objektif.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat kemampuan mengambil keputusan saat data belum lengkap di tahap konsep.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa tim menetapkan satu angka final sangat awal hanya agar tampilan presentasi terlihat pasti.</p>
  </details>
  <details>
  <summary><h3>D. Menetapkan Pemicu Berhenti (Stop-Trigger) Bila Asumsi Meleset</h3></summary>
  <p><strong>Catatan:</strong> Memastikan pekerjaan paralel segera dihentikan terkendali bila perubahan hulu keluar dari rentang aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menulis batas pemicu berhenti sehingga kerugian pengerjaan ulang tidak membengkak.</p>
  <h4>Poin bahasan</h4>
  <p>Penetapan ambang perubahan yang memicu tinjauan ulang darurat; komunikasi cepat satu pesan ke semua pihak paralel; pembekuan sementara aktivitas hilir.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Assumption violation trigger</em>; mekanisme <em>freeze-and-realign</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap kali asumsi sementara dibagikan, cantumkan satu kalimat batas pemicu: 'Jika parameter X bergeser lebih dari batas Y, hentikan segera aktivitas Z dan adakan sinkronisasi 15 menit' [S2][S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tim pembuat kemasan diberi tahu 'Mulai buat draf boks untuk tinggi produk 300 mm; hentikan dan hubungi desain bila tinggi berubah lebih dari $\pm 15\text{ mm}$'. Latihan: Rumuskan kalimat pemicu berhenti untuk tim pengadaan motor saat batas daya kipas masih diuji.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan prosedur RFC resmi setelah <em>Hard Freeze</em> (Buku 69).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan aturan paralelisasi dengan pengendalian perubahan formal pada Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Terus melanjutkan pekerjaan paralel berhari-hari setelah mengetahui asumsi awalnya sudah berubah tanpa memberi tahu tim lain.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat Keputusan Sementara agar Mudah Dibersihkan</h3></summary>
  <p><strong>Catatan:</strong> Mencegah asumsi sementara terbawa tanpa sengaja ke dalam dokumen rilis produksi akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memantau dan menutup seluruh keputusan sementara sebelum gerbang rilis gambar.</p>
  <h4>Poin bahasan</h4>
  <p>Daftar pelacakan asumsi sementara (<em>open assumption log</em>); penanda visual jelas pada gambar kerja; aturan wajib nol asumsi terbuka saat gerbang rilis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Temporary marker</em> (penanda sementara); audit kebersihan asumsi pra-rilis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Beri penanda eksplisit (mis. <code>[SEMENTARA — CEK]</code>) pada setiap ukuran atau material yang masih berbasis asumsi paralel. Sebelum gerbang CDR/Rilis diluluskan, lakukan pencarian teks untuk memastikan jumlah penanda sementara sama dengan nol [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di rapat CDR, tim memeriksa daftar 6 asumsi paralel awal; 5 sudah dikonfirmasi angka final dan 1 masih tertandai sementara (torsi pengencangan baut) sehingga ditahan sebagai syarat penutupan. Latihan: Sebutkan bahaya terbesar jika label 'sementara' dihapus dari gambar sebelum nilainya benar-benar terverifikasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Sejalan dengan aturan penandaan draf <em>PRELIMINARY</em> pada Buku 69.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi persiapan langsung menuju Bab 8 (prototipe dini untuk menutup asumsi).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap keputusan sementara otomatis menjadi final hanya karena tidak ada yang memprotes dalam rapat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Prototipe Dini sebagai Bahasa Bersama Desain dan Bengkel</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penggunaan maket fisik cepat dan prototipe bertahap sebagai alat komunikasi nyata antara perancang di depan layar komputer dan teknisi di lantai produksi.</p>
  <details>
  <summary><h3>A. Mengapa Model Fisik Menangkap Masalah yang Luput dari Layar CAD</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan keterbatasan persepsi ruang pada layar 2D/3D ketika mengevaluasi akses tangan, urutan rakit, dan kekakuan rasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memilih jenis prototipe cepat yang paling tepat untuk menjawab pertanyaan lintas fungsi tertentu.</p>
  <h4>Poin bahasan</h4>
  <p>Lima pertanyaan yang cepat dijawab model fisik: keterjangkauan alat rakit, titik jepit jari, keseimbangan berat, rasa kekokohan pegangan, dan kemudahan pemasangan kabel.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Looks-like</em> vs <em>works-like</em> vs <em>assembly-mock-up</em>; pembelajaran cepat berbiaya rendah [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu tentukan SATU pertanyaan kunci sebelum membuat prototipe agar tidak membuang biaya membuat model serba-lengkap untuk menguji hal sederhana [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Cetakan 3D kasar pegangan bor tangan seharga Rp120.000 langsung mengungkap posisi tombol pembalik arah sulit dijangkau jempol teknisi—sesuatu yang tampak nyaman di layar CAD. Latihan: Pilih bahan prototipe termurah untuk menguji ruang gerak kunci pas saat mengencangkan baut di dalam kotak sempit.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengoperasian mesin cetak 3D atau permesinan CNC secara teknis.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat penyatuan bahasa teknis antar-disiplin yang dimulai di Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menunggu produk jadi dari cetakan baja mahal sebagai model fisik pertama yang pernah dipegang oleh teknisi bengkel.</p>
  </details>
  <details>
  <summary><h3>B. Sesi Bongkar-Pasang Bersama (Joint Teardown / Assembly Trial)</h3></summary>
  <p><strong>Catatan:</strong> Mengubah pengujian prototipe dari kegiatan privat satu desainer menjadi forum belajar langsung bagi seluruh tim.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memfasilitasi sesi perakitan prototipe bersama antara desainer, operator, dan tim servis.</p>
  <h4>Poin bahasan</h4>
  <p>Aturan sesi: biarkan operator perakitan (bukan pembuat CAD!) yang merakit pertama kali tanpa dibantu penjelasan lisan; amati titik ragu, alat yang terselip, dan bagian tajam; catat semua temuan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Silent assembly observation</em>; umpan balik ergonomi perakitan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Amati tanpa mengintervensi selama 10 menit pertama: jika seorang operator terampil kebingungan memasang orientasi komponen, artinya desain masih belum swa-jelas (kurang fitur anti-salah) [S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat operator merakit prototipe rangka konveyor, ia dua kali memasang pelat samping secara terbalik; tim langsung menambahkan satu takik pemandu asimetris agar tidak mungkin salah pasang di produksi. Latihan: Susun daftar 4 hal yang wajib diamati diam-diam saat teknisi pertama kali mencoba mengganti filter pada prototipe.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan uji keandalan durasi panjang (ranah Buku 67).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan prinsip anti-salah DFMA (Bab 4) dengan persiapan instruksi kerja (Bab 15).</p>
  <h4>Kesalahan umum</h4>
  <p>Desainer ikut turun tangan merakit sambil menjelaskan 'trik khusus' sehingga masalah sulitnya perakitan tertutup dari pengamatan.</p>
  </details>
  <details>
  <summary><h3>C. Mengukur Efektivitas Prototipe Sebelum Pemesanan Perkakas</h3></summary>
  <p><strong>Catatan:</strong> Memantau apakah prototipe benar-benar dipakai untuk memutus ketidakpastian atau hanya sekadar barang pajangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung rasio penyelesaian pertanyaan teknis berbasis prototipe sebelum pembekuan perkakas.</p>
  <h4>Poin bahasan</h4>
  <p>Jumlah pertanyaan kritis/asumsi yang dirancang untuk dijawab ($N_{uji}$) vs jumlah yang berhasil tuntas disimpulkan sebelum rilis perkakas ($N_{tuntas}$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Prototype Learning Efficiency</em>: $PLE = \frac{N_{tuntas}}{N_{uji}} \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan target keputusan lulus/gagal tertulis sebelum pengujian prototipe dimulai. Dokumentasikan foto singkat hasil pengujian langsung ke catatan keputusan tim [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari $N_{uji} = 8$ asumsi kritis kipas industri (getaran, celah bilah, panas motor, akses rakit, dll.), 7 berhasil terjawab tegas melalui prototipe dini sehingga $PLE = 87.5\%$ (terverifikasi Python), sementara 1 sisanya (umur bantalan penuh) dilanjutkan ke uji ketahanan. Latihan: Tulis 3 pertanyaan uji terukur sebelum mencetak prototipe penutup engsel pintu.</p>
  <h4>Batas Cakupan</h4>
  <p>Efektivitas belajar tidak diukur dari seberapa mulus dan mahal hasil akhir prototipe.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup asumsi terbuka paralel dari Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat prototipe mahal berpenampilan mengilap untuk presentasi manajemen tanpa menjawab satu pun pertanyaan teknis kritis.</p>
  </details>
  <details>
  <summary><h3>D. Menjaga Jarak Jujur Antara Prototipe dan Produk Massal</h3></summary>
  <p><strong>Catatan:</strong> Mengingatkan tim bahwa komponen hasil cetak 3D atau bubut tunggal memiliki sifat berbeda dibanding produk cetakan injeksi massal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengidentifikasi batas validitas hasil pengujian prototipe terhadap kondisi produksi massal.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan kekuatan anisotropik cetak 3D vs injeksi homogen; perbedaan toleransi pemesinan CNC tunggal vs cetakan/penekukan massal; perbedaan kualitas permukaan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Process-gap awareness</em>; kualifikasi representatif produksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap kali menyajikan hasil uji prototipe di rapat tim, wajib sertakan satu kalimat batasan: 'Uji ini memvalidasi geometri dan urutan rakit, namun belum memvalidasi kekuatan las/injeksi produksi massal' [S3][S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Klip pengunci plastik cetak 3D patah setelah 50 kali tekukan bukan berarti desain selalu gagal, karena lapisan cetak 3D jauh lebih getas pada arah vertikal dibanding resin nilon injeksi. Latihan: Sebutkan satu perbedaan penting antara rangka baja yang dipotong laser satuan vs dipotong dengan die press massal.</p>
  <h4>Batas Cakupan</h4>
  <p>Metode uji konfirmasi batch produksi awal (<em>pilot run</em>) dibahas pada Buku 69.</p>
  <h4>Keterkaitan</h4>
  <p>Membantu tim menghindari salah kesimpulan saat mengevaluasi risiko pada Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim produk sudah pasti lolos uji jatuh massal hanya karena maket CNC aluminium padat tidak penyok.</p>
  </details>
  <details>
  <summary><h3>E. Mengubah Temuan Prototipe Menjadi Keputusan Resmi Cepat</h3></summary>
  <p><strong>Catatan:</strong> Memastikan temuan dari meja bengkel langsung mengalir ke pembaruan desain tanpa tertinggal di papan tulis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menetapkan mekanisme singkat untuk memprioritaskan dan menutup temuan hasil uji prototipe.</p>
  <h4>Poin bahasan</h4>
  <p>Foto + nomor bagian + usulan koreksi; pengelompokan temuan (wajib perbaiki sebelum alat cetak, cukup revisi kecil nanti, ditolak); batas waktu umpan balik 2 hari kerja.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Rapid feedback loop</em>; register temuan prototipe.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dokumentasikan sesi prototipe dalam 1 tabel ringkas berisi maksimal 10 temuan terpenting dengan kolom: Foto/Lokasi, Masalah, Dampak (Kritis/Minor), Keputusan Tim, dan Pemilik [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam 48 jam setelah sesi bongkar-pasang, seluruh 3 temuan kritis (kabel tersangkut, sudut tajam, dan akses baut) langsung masuk ke pembaruan model CAD sebelum rapat gerbang berikutnya. Latihan: Rancang format catatan 5 baris untuk merekam hasil uji prototipe di bengkel Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Temuan setelah desain berstatus <em>Hard Freeze</em> wajib dialihkan ke jalur RFC resmi (Buku 69).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan pengujian awal ke umpan balik produksi pada Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil banyak foto bagus saat uji bengkel namun tidak pernah menuliskannya menjadi tugas revisi dengan pemilik yang jelas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Kesalahan Membentuk Tim Lintas Fungsi tanpa Wewenang Keputusan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas kegagalan organisasi paling umum saat menerapkan rekayasa serentak: orang-orang dikumpulkan dalam satu rapat, tetapi tidak diberi wewenang mengambil keputusan nyata.</p>
  <details>
  <summary><h3>A. Gejala Tim 'Tanpa Gigi' yang Selalu Terhambat Persetujuan Atas</h3></summary>
  <p><strong>Catatan:</strong> Mengenali ciri forum lintas fungsi yang berubah menjadi sekadar tempat lapor status tanpa daya eksekusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengidentifikasi tanda-tanda bahwa tim lintas fungsi kekurangan wewenang keputusan.</p>
  <h4>Poin bahasan</h4>
  <p>Semua keputusan kecil harus menunggu tanda tangan manajer yang tidak hadir; wakil departemen tidak berani berkomitmen atas nama fungsinya; agenda berulang tanpa kemajuan antar-minggu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Decision bottleneck</em>; <em>escalation paralysis</em>; wakil berwenang (<em>empowered representative</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rasio keputusan tuntas di dalam rapat tim: jika lebih dari 40% isu teknis tingkat proyek harus ditunda karena menunggu izin pihak di luar ruangan, evaluasi ulang mandat kewenangan tim [S1][S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Wakil manufaktur terus menjawab 'saya harus tanya kepala pabrik dulu' di setiap rapat selama 3 minggu berturut-turut sehingga keputusan jari-jari tekuk pelat tertahan tanpa kepastian. Latihan: Sebutkan dua keputusan teknis harian yang seharusnya boleh diselesaikan langsung oleh tim inti tanpa eskalasi ke direksi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kewenangan persetujuan pengeluaran keuangan perusahaan berskala besar.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi konsep struktur tim pada Bab 2 dan eskalasi pada Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Membentuk tim lintas fungsi di atas kertas tetapi membiarkan setiap manajer departemen tetap memblokir keputusan di luar rapat.</p>
  </details>
  <details>
  <summary><h3>B. Menetapkan Batas Kewenangan yang Jelas Sejak Hari Pertama</h3></summary>
  <p><strong>Catatan:</strong> Menentukan garis pemisah antara keputusan yang boleh diketok langsung oleh tim proyek dan yang wajib dieskalasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyusun daftar tiga lapis kewenangan keputusan untuk tim produk serentak.</p>
  <h4>Poin bahasan</h4>
  <p>Lapis 1 (Otonomi Tim — tidak mengubah keselamatan, biaya target, atau jadwal rilis); Lapis 2 (Persetujuan Ketua Produk/CCB); Lapis 3 (Persetujuan Manajemen Puncak — melampaui anggaran/regulasi).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Decision rights matrix</em>; batas toleransi otonomi (<em>guardrails</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cantumkan batas angka konkret pada piagam tim: misalnya tim inti boleh menyetujui sendiri perubahan biaya per unit $\le \text{Rp}2.500$ dan pergeseran jadwal internal $\le 3$ hari kerja asalkan tidak mengganggu tanggal peluncuran maupun keselamatan [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tim produk langsung memutuskan mengganti jenis sekrup standar dari kepala datar ke kepala bulat tanpa menunggu rapat direksi karena selisih biaya hanya Rp150/unit dan keamanan justru meningkat. Latihan: Tetapkan batas wewenang biaya dan jadwal yang masuk akal untuk tim pengembangan produk berukuran kecil.</p>
  <h4>Batas Cakupan</h4>
  <p>Perubahan keselamatan dan regulasi wajib tetap mematuhi hak veto mutu (Buku 69).</p>
  <h4>Keterkaitan</h4>
  <p>Berperan sebagai fondasi kerja sama lintas departemen di Bab 13 dan Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Memberi slogan 'tim diberi kebebasan penuh' tanpa menuliskan batas risiko dan anggaran yang jelas sehingga tim justru takut bertindak.</p>
  </details>
  <details>
  <summary><h3>C. Tanggung Jawab Ganda (Dual Reporting) dan Konflik Prioritas Staf</h3></summary>
  <p><strong>Catatan:</strong> Memahami ketegangan klasik saat anggota tim proyek tetap dinilai dan diberi tugas harian oleh manajer fungsionalnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu merancang kesepakatan alokasi waktu anggota agar tidak terjebak di antara dua atasan.</p>
  <h4>Poin bahasan</h4>
  <p>Konflik waktu antara tugas operasional pabrik vs proyek produk baru; kejelasan persentase alokasi jam kerja; komunikasi rutin antara pemimpin proyek dan manajer fungsional.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Matrix organization tension</em>; alokasi kapasitas eksplisit (<em>dedicated hours</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan setiap anggota tim inti memiliki alokasi jam kerja tertulis yang disepakati manajer asalnya (mis. 40% waktu kerja per minggu khusus untuk proyek kipas industri pada hari Selasa dan Kamis) [S1][S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Insinyur mutu yang dipinjam ke tim proyek baru kerap absen karena terus dipanggil mengurus keluhan lini produksi lama; setelah dibuat jadwal alokasi 2 hari khusus per minggu, tinjauan risiko proyek kembali lancar. Latihan: Identifikasi satu solusi praktis jika seorang insinyur harus membagi waktu antara 2 proyek dan tugas harian bengkel.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perubahan struktur organisasi matriks tingkat korporasi global.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan erat dengan batas tim kecil merangkap banyak fungsi pada Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menugaskan orang bergabung di tim proyek serentak tanpa pernah mengurangi sedikit pun beban kerja hariannya.</p>
  </details>
  <details>
  <summary><h3>D. Menghindari Budaya 'Setuju di Rapat, Tolak di Belakang'</h3></summary>
  <p><strong>Catatan:</strong> Menangani perilaku penundaan tersembunyi di mana sebuah fungsi diam di rapat namun menolak mengeksekusi setelahnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membangun norma kesepakatan tegas (<em>disagree and commit</em>) yang tetap menghargai bukti teknis.</p>
  <h4>Poin bahasan</h4>
  <p>Kewajiban menyampaikan keberatan langsung di dalam forum saat bukti masih dibahas; pencatatan keberatan yang kalah dalam catatan keputusan; dukungan penuh pada eksekusi setelah keputusan sah diketok.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Disagree and commit</em>; transparansi keberatan teknis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum menutup rapat keputusan penting, lakukan putaran cek cepat satu kalimat per fungsi: 'Apakah ada keberatan teknis yang menghalangi kita mengeksekusi keputusan ini?' Diam dianggap sepakat mendukung eksekusi [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat tim memutuskan memilih proses tekuk dibanding cor, insinyur pembelian mencatat keberatan mengenai harga pelat fluktuatif, namun tetap berkomitmen segera meminta penawaran 3 pemasok setelah keputusan disahkan. Latihan: Tulis aturan singkat 3 poin agar anggota tim merasa aman menyampaikan keberatan teknis secara terbuka.</p>
  <h4>Batas Cakupan</h4>
  <p>Keberatan menyangkut bahaya keselamatan atau pelanggaran hukum tetap memiliki hak veto resmi dan tidak boleh dipaksakan.</p>
  <h4>Keterkaitan</h4>
  <p>Selaras dengan prinsip catatan keberatan teknis pada Buku 69.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan peserta terus mengangguk di rapat padahal masih menyimpan keberatan besar hingga muncul sabotase pasif di tahap produksi.</p>
  </details>
  <details>
  <summary><h3>E. Menggunakan Contoh Keputusan Cepat untuk Membangun Kepercayaan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana keputusan cepat pertama yang mendapat dukungan pimpinan langsung mengubah budaya kerja tim.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu merancang langkah awal agar dukungan manajemen puncak terasa nyata sejak awal proyek.</p>
  <h4>Poin bahasan</h4>
  <p>Dukungan nyata pimpinan (bukan sekadar pidato peluncuran); melindungi batas wewenang tim saat ada intervensi luar; merayakan penghindaran revisi mahal lebih awal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Executive sponsorship</em>; penguatan perilaku kolaboratif [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Mintalah sponsor proyek hadir minimal pada 15 menit pembukaan piagam tim dan gerbang utama untuk menegaskan secara langsung kepada seluruh kepala departemen batas kewenangan tim [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ketika seorang manajer luar mencoba memaksa perubahan warna produk di tengah masa pembekuan desain, pimpinan langsung mengembalikan permintaan tersebut ke jalur RFC tim sehingga anggota tim percaya pada sistem yang ada. Latihan: Sebutkan satu bentuk dukungan nyata pimpinan proyek yang paling dibutuhkan tim di bulan pertama.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori kepemimpinan motivasional umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar bagi Bab 14 (peran pemimpin tim dan eskalasi buntu).</p>
  <h4>Kesalahan umum</h4>
  <p>Pimpinan hanya meluncurkan tim di hari pertama lalu membiarkannya berjuang sendiri saat konflik lintas divisi muncul.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Hubungan Rekayasa Serentak dengan Design Review Buku 69</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengaitkan secara tegas antara kebiasaan kolaborasi harian (Buku 70) dan gerbang keputusan formal (Buku 69) agar keduanya saling menguatkan tanpa saling mengulang.</p>
  <details>
  <summary><h3>A. Kolaborasi Harian vs Gerbang Tinjauan Formal</h3></summary>
  <p><strong>Catatan:</strong> Membedakan peran rekayasa serentak sebagai mesin pencegahan harian dari gerbang Design Review sebagai titik pemeriksaan resmi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjelaskan bagaimana kerja tim serentak mengurangi beban kejutan pada rapat gerbang Design Review.</p>
  <h4>Poin bahasan</h4>
  <p>CE = arus komunikasi dan penyelarasan terus-menerus di sepanjang minggu; Design Review (Buku 69) = titik pemeriksaan formal berbukti pada akhir tiap fase.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Continuous alignment</em> vs <em>formal phase gate</em>; prinsip 'tidak ada kejutan di rapat gerbang'.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur kesehatan integrasi CE dan Design Review dengan satu aturan emas: 'Setiap temuan besar seharusnya sudah pernah dibahas tim serentak sebelumnya; rapat gerbang hanya memverifikasi kelengkapan bukti dan mengesahkan keputusan' [S1][S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada tim tanpa CE, rapat CDR penuh perdebatan panas karena manufaktur baru pertama kali melihat gambar; pada tim dengan CE, rapat CDR berjalan tenang dan selesai tepat waktu karena isu besar sudah dibenahi bertahap selama berminggu-minggu. Latihan: Bandingkan dalam dua kalimat perbedaan fungsi rapat mingguan CE (Buku 70) dan rapat CDR (Buku 69).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang kembali agenda 90 menit, skor $GRI$, atau alur RFC terperinci milik Buku 69.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan eksplisit antara Buku 70 dan Buku 69 di dalam rumpun Metodologi Perancangan Produk.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira karena sudah rapat mingguan CE secara akrab maka gerbang tinjauan formal dan bukti tanda tangan boleh dihapus.</p>
  </details>
  <details>
  <summary><h3>B. Menyiapkan Masukan Bukti Buku 69 dari Aktivitas Tim Buku 70</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana keluaran kerja harian tim otomatis menjadi paket bukti yang dibutuhkan saat gerbang tinjauan tiba.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memetakan artefak harian tim serentak ke daftar bukti wajib gerbang konsep dan CDR.</p>
  <h4>Poin bahasan</h4>
  <p>Pemetaan: catatan DFM bersama pemasok $\rightarrow$ bukti kesiapan manufaktur; hasil sesi prototipe bersama $\rightarrow$ bukti verifikasi awal; daftar asumsi paralel $\rightarrow$ risiko terbuka gerbang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Artifact reuse</em>; pengurangan beban kerja dokumentasi ganda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Simpan artefak kerja mingguan tim langsung di struktur folder arsip gerbang proyek agar tidak perlu mengetik ulang dua kali menjelang rapat PDR/CDR [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabel 10 temuan sesi bongkar-pasang prototipe (Bab 8) langsung dilampirkan sebagai bagian dari bukti kelayakan perakitan pada paket tinjauan desain detail Buku 69. Latihan: Petakan tiga artefak harian CE ke dokumen bukti resmi yang diminta di gerbang CDR.</p>
  <h4>Batas Cakupan</h4>
  <p>Detail penomoran revisi dan register induk tetap mengikuti panduan Buku 69.</p>
  <h4>Keterkaitan</h4>
  <p>Mengurangi kelelahan dokumentasi tim lintas fungsi.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengerjakan laporan presentasi dari nol setiap menjelang rapat gerbang karena hasil diskusi mingguan tidak pernah dirapikan.</p>
  </details>
  <details>
  <summary><h3>C. Mengalihkan Perubahan Pasca-Pembekuan ke Jalur RFC Formal</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan batas tegas kapan diskusi informal tim serentak harus beralih menjadi pengajuan RFC tertulis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengenali batas waktu di mana kolaborasi bebas harus tunduk pada kontrol perubahan formal Buku 69.</p>
  <h4>Poin bahasan</h4>
  <p>Sebelum <em>Hard Freeze</em>: diskusi cepat dan revisi iteratif bebas di dalam ruang tim; setelah <em>Hard Freeze</em>: setiap perubahan geometri/antarmuka/material wajib masuk jalur RFC/CCB.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Informal iteration zone</em> vs <em>controlled change zone</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan garis batas gerbang CDR/Hard Freeze sebagai sakelar: selama di sisi kiri garis, tim bebas bereksperimen cepat; begitu melewati sisi kanan garis, setiap revisi mengikuti prosedur formal RFC, klasifikasi dampak, dan penarikan gambar lama (Buku 69) [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Diskusi memperbesar radius tekuk pelat di minggu ke-3 cukup diputuskan langsung di rapat CE; namun perubahan yang sama di minggu ke-11 setelah cetakan dipesan wajib diajukan lewat RFC formal. Latihan: Tentukan apakah usulan perubahan ketebalan pelat pada dua waktu berbeda tersebut cukup dibahas informal atau wajib RFC.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang rumus skor dampak perubahan ($CIS$) dari Buku 69.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga disiplin agar kelincahan CE tidak berubah menjadi kekacauan versi gambar.</p>
  <h4>Kesalahan umum</h4>
  <p>Terus melakukan revisi desain langsung di obrolan grup setelah desain dibekukan dan pemasok sudah mulai bekerja.</p>
  </details>
  <details>
  <summary><h3>D. Menjaga Independensi Penilai pada Gerbang Formal</h3></summary>
  <p><strong>Catatan:</strong> Mencegah keakraban tim lintas fungsi sehari-hari melemahkan ketajaman pemeriksaan saat gerbang tiba.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghadirkan sudut pandang segar independen saat tim CE menghadapi gerbang formal.</p>
  <h4>Poin bahasan</h4>
  <p>Risiko <em>groupthink</em> pada tim yang terlalu akrab; peran satu peninjau teknis independen dari luar tim inti pada PDR/CDR; menjaga kritik tetap berbasis bukti.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Groupthink mitigation</em>; <em>independent peer check</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Undang minimal satu insinyur berpengalaman yang TIDAK terlibat dalam rapat mingguan tim untuk membaca paket pra-baca gerbang formal secara objektif [S1][S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Setelah 6 minggu bekerja sangat kompak, tim kipas melewatkan jarak aman celah jari pada kisi belakang; peninjau independen yang baru bergabung di rapat CDR langsung menangkap risiko tersebut. Latihan: Sebutkan satu keuntungan mengundang teknisi senior dari lini produk berbeda saat rapat CDR.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan peran wajib penjaminan mutu.</p>
  <h4>Keterkaitan</h4>
  <p>Sejalan dengan aturan independensi peninjau teknis pada Buku 69.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh anggota tim inti sudah pasti melihat semua cacat hanya karena mereka sudah sering bertemu tiap minggu.</p>
  </details>
  <details>
  <summary><h3>E. Peta Tanggung Jawab Lengkap Rumpun Metodologi Perancangan</h3></summary>
  <p><strong>Catatan:</strong> Memberi gambaran menyeluruh bagaimana buku-buku di rumpun ini saling melengkapi dari gagasan hingga peluncuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memposisikan Buku 70 secara tepat dibanding buku pendampingnya (DFMA, Pengujian, dan Design Review).</p>
  <h4>Poin bahasan</h4>
  <p>Kaitan: Buku 64 (DFM/DFA teknis), Buku 67 (Validasi/Verifikasi/Uji), Buku 69 (Design Review &amp; Manajemen Perubahan), dan Buku 70 (Organisasi Tim &amp; Rekayasa Serentak).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Series integration map</em>; penempatan tanpa tumpang tindih.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan prinsip rujukan lintas buku: bila rapat tim CE di Buku 70 menemukan pertanyaan metode teknis khusus, langsung rujuk prosedur rinci di buku pendamping yang sesuai tanpa menulis ulang definisinya [S3][S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rapat tim CE sepakat bahwa waktu rakit terlalu lama $\rightarrow$ merujuk Buku 64 untuk analisis penggabungan komponen; ragu soal bukti uji umur $\rightarrow$ merujuk Buku 67; butuh otorisasi ubah dimensi $\rightarrow$ merujuk Buku 69. Latihan: Petakan tiga isu pengembangan produk ke buku pendamping yang paling tepat.</p>
  <h4>Batas Cakupan</h4>
  <p>Peta merujuk pada susunan rumpun Metodologi Perancangan Produk bidang 02 Teknik Mesin saat penulisan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penegas batas cakupan sebelum masuk ke studi kasus penuh pada Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengulang penjelasan seluruh rumus keandalan atau formulir ECN di dalam buku pengantar tim serentak ini.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Studi Terpadu: Pengembangan Kipas Industri dengan Tim Lintas Fungsi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan simulasi menyeluruh pengembangan satu kipas industri oleh tim lintas fungsi dari penetapan piagam, paralelisasi tugas, penyelesaian konflik, hingga mencapai target biaya.</p>
  <details>
  <summary><h3>A. Profil Proyek, Piagam Tim, dan Target Awal Kipas Industri</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan kondisi awal kipas industri yang harus dikembangkan dalam waktu singkat dengan target biaya ketat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memahami konteks kebutuhan, batas waktu, dan sasaran biaya pada studi kasus kipas industri.</p>
  <h4>Poin bahasan</h4>
  <p>Spesifikasi ringkas (aliran udara, batas kebisingan, pelindung jari aman); target waktu 17 minggu (dibanding alur sekuensial lama 22 minggu); target biaya produksi Rp210.000/unit (estimasi awal Rp245.000/unit).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Studi kasus <code>KIP-180</code>; kesenjangan biaya awal $\Delta C = \text{Rp}35.000$/unit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat urutan prioritas piagam proyek: (1) keselamatan pelindung jari &amp; listrik; (2) aliran udara &amp; kebisingan sesuai spesifikasi; (3) biaya pokok $\le \text{Rp}210.000$/unit; (4) peluncuran 17 minggu [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tim inti terdiri atas 6 peran (Ketua Produk, Desainer Mekanikal, Manufaktur, Mutu, Pengadaan, Purnajual) dengan jadwal pertemuan sinkronisasi tetap 1,5 jam setiap Selasa pagi. Latihan: Tentukan risiko terbesar bila tim langsung memotong biaya dari bahan pelindung jari tanpa mengecek standar keselamatan.</p>
  <h4>Batas Cakupan</h4>
  <p>Angka biaya dan ukuran proyek bersifat ilustratif edukatif untuk latihan penerapan rekayasa serentak.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan piagam tim (Bab 2) dan target efisiensi waktu (Bab 1).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menyuruh desainer menggambar ulang bilah tanpa terlebih dulu menyepakati berapa selisih biaya yang harus ditutup.</p>
  </details>
  <details>
  <summary><h3>B. Penemuan Masalah Dini Melalui ESI dan Sesi Prototipe Bersama</h3></summary>
  <p><strong>Catatan:</strong> Menceritakan bagaimana pelibatan pemasok cetak dan bengkel perakitan di minggu ke-3 langsung menangkap dua sumber pemborosan besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menelusuri bagaimana umpan balik manufaktur dini memangkas biaya sekaligus mencegah revisi terlambat.</p>
  <h4>Poin bahasan</h4>
  <p>Temuan pemasok injeksi (dinding bingkai terlalu tebal memperlama waktu pendinginan cetakan); temuan bengkel rakit (kisi pelindung memakai 8 sekrup kecil yang memakan waktu rakit lama).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Early cost-saving intervention</em>; penyederhanaan pengikat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi perubahan gabungan dengan cek QFD–DFMA: ganti 8 sekrup dengan 4 klip kait terintegrasi + 2 sekrup pengaman (tetap aman dibuka dengan alat untuk akses listrik) dan kurangi tebal dinding non-struktural dari 3,5 mm menjadi 2,5 mm disertai rusuk pengaku [S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Perubahan dini di tahap konsep ini menurunkan estimasi biaya pokok sebesar Rp26.000/unit (material hemat Rp11.000 + waktu rakit/cetakan hemat Rp15.000) tanpa merusak aliran udara maupun keamanan. Latihan: Identifikasi satu potensi risiko dari penggantian sekrup ke klip kait pada kondisi getaran motor.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan biaya unit rinci merujuk pada pendekatan estimasi biaya dan DFMA.</p>
  <h4>Keterkaitan</h4>
  <p>Memperlihatkan kerja nyata ESI (Bab 3), DFMA (Bab 4), dan prototipe dini (Bab 8).</p>
  <h4>Kesalahan umum</h4>
  <p>Baru menyadari bahwa 8 sekrup kecil memakan waktu perakitan sangat lama saat batch 500 unit pertama sudah berada di lini produksi.</p>
  </details>
  <details>
  <summary><h3>C. Mengelola Paralelisasi Motor Khusus dan Pengujian Awal</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana tim memangkas waktu siklus dari 22 minggu menjadi 17 minggu melalui tumpang tindih aktivitas terkendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjelaskan titik penguncian awal yang memungkinkan pemesanan motor dan persiapan perkakas berjalan paralel.</p>
  <h4>Poin bahasan</h4>
  <p>Motor penggerak sebagai item berwaktu tunggu panjang dipesan setelah antarmuka lubang dan torsi dikunci pada minggu ke-4; cetakan dasar bingkai mulai dipesan menggunakan asumsi terbatas tinggi kotak kapasitor.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Overlapped execution</em>; pemantauan pemicu berhenti (<em>stop-trigger</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lacak tiga jalur paralel (desain detail &amp; DFM bingkai, pengadaan motor/perkakas, penyiapan alat uji angin &amp; kebisingan) dalam satu papan status mingguan dengan pertemuan konvergensi setiap akhir fase [S2][S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengadaan motor berjalan 7 minggu paralel dengan penyelesaian gambar pelindung dan uji getaran maket sehingga saat prototipe bingkai keluar, motor asli sudah tersedia di meja uji. Latihan: Sebutkan satu dampak jika antarmuka lubang baut motor berubah 3 mm setelah pesanan masuk di minggu ke-4.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kontrak logistik impor motor listrik.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 6 (long-lead item) dan Bab 7 (asumsi kerja terkendali).</p>
  <h4>Kesalahan umum</h4>
  <p>Menunggu sampai gambar penutup belakang serta stiker merek selesai total baru memesan motor listrik.</p>
  </details>
  <details>
  <summary><h3>D. Menutup Selisih Biaya Akhir Melalui Forum Konflik Konstruktif</h3></summary>
  <p><strong>Catatan:</strong> Menampilkan cara tim menutup sisa selisih Rp9.000/unit tanpa mengorbankan suara kipas atau kekuatan pelindung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menganalisis negosiasi teknis berbasis data antara sasaran biaya dan sasaran kinerja di dalam forum tim.</p>
  <h4>Poin bahasan</h4>
  <p>Usulan pengadaan (turunkan ukuran kawat pelindung $\rightarrow$ ditolak mutu karena defleksi gagal uji jari); usulan bersama tim (standardisasi diameter lubang dudukan motor dengan seri kipas lain sehingga volume pembelian naik dan dapat diskon bahan + optimasi panjang kabel).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Cross-functional value trade-off</em>; pemanfaatan komponen bersama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung pencapaian target biaya akhir: $\text{Persen celah biaya tertutup} = \frac{C_{awal} - C_{akhir}}{C_{awal} - C_{target}} \times 100\%$ dan periksa apakah seluruh target QFD wajib tetap terpenuhi [S3][S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari estimasi awal Rp245,000 menuju target Rp210,000, kombinasi perbaikan ESI/DFMA (hemat Rp26.000) dan standardisasi komponen/kabel (hemat Rp13.000) menghasilkan biaya akhir Rp206,000/unit (menutup $111.4\%$ kesenjangan biaya dan melampaui target Rp4.000/unit, terverifikasi Python). Latihan: Sebutkan satu contoh penghematan yang wajib ditolak karena melanggar prioritas #1 piagam tim.</p>
  <h4>Batas Cakupan</h4>
  <p>Diskon volume pembelian aktual bergantung pada negosiasi dan jumlah pesanan tahunan nyata.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar langsung menuju pembahasan konflik biaya vs kinerja pada Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Memotong biaya secara membabi buta pada komponen keselamatan demi sekadar mencapai angka target di atas kertas.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Akhir Proyek dan Pelajaran yang Dibawa ke Seri Berikutnya</h3></summary>
  <p><strong>Catatan:</strong> Merangkum hasil perbandingan proyek kipas industri sebelum dan sesudah menerapkan rekayasa serentak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyusun ringkasan <em>lessons learned</em> yang konkret dan terukur di akhir proyek.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan metrik akhir: waktu siklus (22 $\rightarrow$ 17 minggu), biaya pokok (Rp245.000 $\rightarrow$ Rp206.000), dan perubahan terlambat pasca-rilis (turun drastis dibanding seri lama).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Post-project retrospective</em>; arsip pembelajaran tim.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat tiga keberhasilan yang akan diulang (ESI di minggu ke-3, pemesanan motor dini, dan sesi bongkar-pasang buta) serta satu kesalahan kecil yang diperbaiki (pendaftaran awal perubahan panjang kabel) [S1][S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Laporan penutup 1 halaman langsung menjadi bahan pembuka ketika tim memulai pengembangan kipas generasi berikutnya 6 bulan kemudian. Latihan: Tulis 2 hal yang paling berperan memangkas waktu pengembangan pada studi kasus <code>KIP-180</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Pencapaian nyata di industri bervariasi bergantung pada kedisiplinan tim dan stabilitas pemasok.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca untuk mengerjakan latihan mandiri pada Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung membubarkan tim pada hari peluncuran tanpa pernah merekam apa yang berhasil dan apa yang hampir gagal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Latihan Memetakan Keputusan Paralel pada Satu Produk Pompa</h2></summary>
<p><strong>Catatan:</strong> Bab ini dirancang sebagai lokakarya terpandu agar pembaca dapat berlatih sendiri memecah satu proyek pompa sentrifugal kecil menjadi tugas berurutan, paralel aman, dan paralel berisiko terkelola.</p>
  <details>
  <summary><h3>A. Daftar Aktivitas Proyek Pompa Sentrifugal Kecil</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan kumpulan 8 tugas utama pengembangan pompa kecil sebagai bahan dasar latihan pemetaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membaca ruang lingkup tiap tugas dan mengidentifikasi input informasi yang dibutuhkannya.</p>
  <h4>Poin bahasan</h4>
  <p>Delapan tugas: (T1) spesifikasi head/debit, (T2) desain hidrolik impeler, (T3) desain rumah pompa, (T4) pemilihan motor &amp; segel mekanis, (T5) persiapan cetakan rumah, (T6) rancangan dudukan uji, (T7) instruksi perakitan awal, (T8) pemilihan kemasan karton.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Task breakdown</em>; daftar ketergantungan masukan–keluaran (<em>input–output mapping</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk setiap tugas T1–T8, tuliskan dua pertanyaan: 'Data apa yang WAJIB ada sebelum saya mulai?' dan 'Data apa yang cukup memakai angka perkiraan sementara?' [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: T6 (dudukan uji) hanya butuh debit/head puncak dan ukuran flensa pipa kasar sehingga bisa mulai paralel dengan T3; T5 (cetakan rumah) butuh geometri dinding dan ukuran ulir stabil sebelum pemotongan baja. Latihan: Tuliskan minimal satu input wajib untuk T4 (pemilihan motor dan segel mekanis).</p>
  <h4>Batas Cakupan</h4>
  <p>Latihan fokus pada logika pemetaan ketergantungan informasi, bukan perhitungan hidrolik impeler pompa.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan metode DSM ringkas dari Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memulai pemetaan dengan langsung menggambar jadwal balok Gantt tanpa memahami informasi apa yang sebenarnya dibutuhkan tiap tugas.</p>
  </details>
  <details>
  <summary><h3>B. Menyusun Matriks Ketergantungan (DSM) Sederhana 8×8</h3></summary>
  <p><strong>Catatan:</strong> Memandu pembaca menuangkan hubungan input–output kedelapan tugas pompa ke dalam satu matriks visual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyusun dan membaca tanda hubungan di bawah dan di atas diagonal matriks DSM pompa.</p>
  <h4>Poin bahasan</h4>
  <p>Pengisian baris (menerima) dan kolom (memberi); identifikasi pasangan tugas yang tidak saling bergantung; deteksi lingkaran umpan balik antara T2 (impeler), T3 (rumah), dan T4 (motor).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Task-based DSM</em>; pengurutan ulang tugas (<em>sequencing</em>) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandakan angka '1' atau 'X' di perpotongan baris penerima dan kolom pemberi informasi. Kelompokkan tugas yang saling tarik-menarik erat (seperti T2–T3) sebagai satu blok iterasi inti yang harus sering bertemu tiap minggu [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: T2 (impeler) dan T3 (rumah) memiliki tanda dua arah karena perubahan diameter luar impeler langsung mengubah ruang dalam rumah pompa—keduanya tidak boleh dipisahkan dalam departemen berbeda. Latihan: Identifikasi dua pasangan tugas dari daftar T1–T8 yang sama sekali tidak saling memengaruhi secara langsung.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengurutan matriks dilakukan manual untuk ukuran kecil (8×8) tanpa software optimasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemilahan jalur paralel aman pada Subbab 12.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan hubungan balik (<em>feedback</em>) dari pemilihan segel mekanis ke ukuran poros impeler.</p>
  </details>
  <details>
  <summary><h3>C. Mengelompokkan Tugas ke Jalur Sekuensial, Paralel Aman, dan Berisiko</h3></summary>
  <p><strong>Catatan:</strong> Mengubah hasil matriks DSM menjadi keputusan rencana kerja tim yang konkret.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membagi 8 tugas pompa ke dalam tiga tingkat kesiapan paralelisasi.</p>
  <h4>Poin bahasan</h4>
  <p>Kelompok A (Wajib sekuensial/kritis), Kelompok B (Paralel aman sejak dini), Kelompok C (Paralel dengan asumsi sementara &amp; batas pemicu berhenti).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Parallelization tiering</em>; pemantauan batas toleransi asumsi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan tugas dengan dampak revisi tinggi dan ketergantungan kuat ke Kelompok A atau C (dengan syarat <em>stop-trigger</em>); dorong tugas berisiko rendah seperti rancangan dudukan uji (T6) dan kerangka SOP awal (T7) ke Kelompok B [S2][S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: T8 (kemasan karton) dapat disiapkan konsepnya di Kelompok C dengan asumsi selubung luar pompa, sambil menunggu ukuran final kaki dudukan sebelum memesan pisau potong karton. Latihan: Masukkan T1 sampai T8 ke dalam tabel 3 kelompok dan tulis satu alasan singkat per baris.</p>
  <h4>Batas Cakupan</h4>
  <p>Hasil pengelompokan bisa berbeda sedikit antar-perusahaan tergantung ketersediaan pemasok dan jenis alat uji.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji pemahaman Bab 7 tentang asumsi kerja aman dan risiko pengerjaan ulang.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan pemotongan baja cetakan final ke dalam kelompok paralel bebas tanpa syarat pemicu berhenti.</p>
  </details>
  <details>
  <summary><h3>D. Menentukan Titik Konvergensi dan Pemilik Asumsi</h3></summary>
  <p><strong>Catatan:</strong> Menjaga agar tiga kelompok tugas paralel yang berjalan bersamaan tetap bertemu kembali secara teratur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menempatkan minimal 2 titik rapat konvergensi di tengah jadwal pompa beserta daftar hal yang disinkronkan.</p>
  <h4>Poin bahasan</h4>
  <p>Penempatan titik konvergensi sebelum pemesanan perkakas; penetapan pemilik tunggal tiap asumsi sementara; pemeriksaan ulang antarmuka flensa dan poros.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Synchronization point</em>; daftar pemilik asumsi terbuka.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan sederhana: tidak boleh ada tugas paralel Kelompok C yang berjalan melampaui 3 minggu tanpa satu pertemuan sinkronisasi verifikasi dengan pemilik data hulunya [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di akhir minggu ke-4, desainer impeler (T2), desainer rumah (T3), dan pembeli motor (T4) melakukan sinkronisasi 30 menit untuk mengunci diameter poros dan jarak baut flensa sebelum T5 (persiapan cetakan) dimulai. Latihan: Tentukan siapa pemilik tunggal asumsi berat total pompa untuk tim kemasan (T8).</p>
  <h4>Batas Cakupan</h4>
  <p>Kriteria gerbang formal akhir mengacu pada Buku 69.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan pemetaan tugas pompa ke disiplin rapat konvergensi pada Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis daftar asumsi di papan rapat namun lupa menetapkan siapa yang bertanggung jawab mengonfirmasi nilainya.</p>
  </details>
  <details>
  <summary><h3>E. Rubrik Evaluasi Mandiri Hasil Latihan Pemetaan Pompa</h3></summary>
  <p><strong>Catatan:</strong> Membantu pembaca memeriksa sendiri apakah rencana paralelisasi yang disusun sudah realistis dan aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menilai kelengkapan dan keamanan rencana paralelisasi menggunakan 5 kriteria periksa.</p>
  <h4>Poin bahasan</h4>
  <p>Kriteria evaluasi: (1) item berwaktu tunggu panjang teridentifikasi; (2) pasangan iterasi inti digabung dalam satu forum; (3) asumsi sementara punya rentang aman; (4) ada pemicu berhenti jelas; (5) waktu total terpangkas secara masuk akal tanpa melompati keselamatan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Self-assessment rubric</em>; kalibrasi realisme jadwal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Beri skor Ya/Belum pada kelima kriteria di atas. Jika masih ada satu 'Belum' pada butir 3 atau 4, perbaiki bagian asumsi dan pemicu berhenti sebelum rencana dijalankan [S2][S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rencana yang memangkas jadwal 10 minggu dengan langsung memotong cetakan di minggu ke-2 tanpa asumsi terkelola jelas gagal di kriteria 4 dan 5. Latihan: Tukarkan hasil latihan pemetaan pompa Anda dengan rekan satu tim dan minta ia menilai berdasarkan 5 kriteria rubrik.</p>
  <h4>Batas Cakupan</h4>
  <p>Merupakan latihan mandiri konseptual untuk membangun kepekaan koordinasi lintas fungsi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup blok latihan inti sebelum masuk ke topik manajemen konflik dan peran pemimpin pada Bab 13–14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai keberhasilan pemetaan hanya dari seberapa pendek total minggu yang didapat tanpa memeriksa kelayakan risiko revisinya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Konflik Target Biaya Manufaktur dan Kinerja Desain di Forum Tim</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah ketegangan paling sering terjadi dalam tim rekayasa serentak: desainer ingin margin performa tertinggi, sementara manufaktur dan pengadaan menekan biaya serendah mungkin.</p>
  <details>
  <summary><h3>A. Memahami Akar Konflik: Fungsi, Margin, dan Biaya Satuan</h3></summary>
  <p><strong>Catatan:</strong> Melihat konflik bukan sebagai pertengkaran pribadi, melainkan benturan sehat antar-batasan produk nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memetakan dua sisi argumen (performa vs biaya) secara objektif tanpa menghakimi fungsi lain.</p>
  <h4>Poin bahasan</h4>
  <p>Pendorong biaya oleh perancang (toleransi terlalu ketat, material eksotis, margin berlebih); dorongan penghematan pabrik (proses lebih cepat, toleransi lebih longgar, bahan murah); dampak tersembunyi bila salah satu sisi menang mutlak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Cost–performance trade-off</em>; <em>over-engineering</em> vs <em>under-design</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Visualisasikan setiap konflik di atas satu lembar kerja bersama dengan tiga kolom: Pilihan Awal Desain, Alternatif Hemat Manufaktur, dan Risiko Terukur terhadap Kebutuhan Pelanggan/Keselamatan [S3][S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Desainer memasang toleransi $\pm 0{,}02\text{ mm}$ pada celah tutup kosmetik sehingga biaya pemesinan naik 40%; setelah ditanya, ternyata celah $\pm 0{,}20\text{ mm}$ sudah sangat rapat dan tidak terlihat mata. Latihan: Identifikasi satu contoh <em>over-engineering</em> umum yang sering ditemukan pada produk sehari-hari.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rumus estimasi akuntansi biaya rinci (dibahas dalam buku Value Engineering).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan prinsip QFD–DFMA (Bab 4) dengan resolusi konflik nyata seperti studi kasus Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyelesaikan perdebatan biaya vs kinerja dengan siapa yang suaranya paling keras atau jabatannya paling tinggi di ruangan.</p>
  </details>
  <details>
  <summary><h3>B. Menetapkan Ambang 'Cukup Baik' (Good Enough to Meet Spec)</h3></summary>
  <p><strong>Catatan:</strong> Menghentikan pemborosan akibat mengejar kesempurnaan melampaui nilai yang mau dibayar pelanggan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membedakan spesifikasi wajib yang harus dipenuhi dari kelebihan fitur yang tidak dihargai pasar.</p>
  <h4>Poin bahasan</h4>
  <p>Konsep <em>margin keamanan terhitung</em> vs <em>margin ketakutan tak terukur</em>; rujukan balik ke bobot QFD dan syarat keselamatan minimum; penghentian penyempurnaan saat target sudah tercapai.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Spec-driven boundary</em>; <em>value threshold</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan pertanyaan penyaring: 'Jika performa naik di atas target spesifikasi ini, apakah pelanggan merasakan manfaat nyata atau mau membayar lebih? Jika tidak, gunakan opsi biaya lebih rendah yang tetap aman' [S3][S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika standar beban rak adalah 50 kg dan desain sekarang sanggup menahan 180 kg dengan biaya bahan sangat mahal, tim mengevaluasi opsi profil lebih ringan yang tetap aman menahan 100 kg (faktor keamanan 2,0). Latihan: Tentukan batas 'cukup baik' untuk tingkat kehalusan permukaan bagian dalam penutup mesin yang tidak pernah dilihat pelanggan.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas keselamatan dan standar regulasi tetap wajib memiliki faktor keamanan sesuai disiplin rekayasa masing-masing.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjang pencapaian target biaya terpadu pada Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan banyak 'faktor aman tersembunyi' berlapis-lapis oleh desainer tanpa memberi tahu manufaktur sehingga biaya produk melambung.</p>
  </details>
  <details>
  <summary><h3>C. Mencari Opsi Ketiga (Solusi Desain Baru) Sebelum Memilih Kompromi</h3></summary>
  <p><strong>Catatan:</strong> Mendorong tim melampaui pilihan biner 'mahal &amp; kuat' vs 'murah &amp; lemah' melalui modifikasi arsitektur cerdas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menggunakan sesi curah pendapat singkat 20 menit untuk menemukan alternatif ketiga yang menjaga performa sekaligus menekan biaya.</p>
  <h4>Poin bahasan</h4>
  <p>Mengubah bentuk geometri (rusuk pengaku daripada penebalan penuh); mengganti proses (tekuk/stamping daripada las); menyatukan fungsi dua komponen; memindahkan toleransi ketat hanya ke area yang benar-benar bersinggungan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Design-to-Cost innovation</em>; solusi <em>win–win</em> teknis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Berlakukan aturan rapat: sebelum memaksa pemungutan suara antara dua pilihan yang sama-sama tidak memuaskan, luangkan 15 menit mencari minimal satu opsi ketiga yang berbeda geometri atau proses [S4][S6].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Alih-alih memilih antara pelat aluminium 4 mm (mahal) atau 2 mm (lentur), tim mengusulkan pelat 2 mm dengan tambahan dua tekukan rusuk pinggir yang kekakuannya setara 4 mm namun jauh lebih ringan dan murah. Latihan: Usulkan satu opsi ketiga saat menghadapi dilema 'dudukan baja tebal mahal' vs 'dudukan plastik lentur'.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik kreativitas TRIZ lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan prinsip sinergi lintas disiplin Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menyerah pada kompromi kualitas hanya karena belum mencoba memikirkan perubahan kecil pada bentuk geometri.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung Biaya Jangka Panjang Bila Penghematan Memicu Masalah</h3></summary>
  <p><strong>Catatan:</strong> Melindungi perusahaan dari 'hemat semu' yang menurunkan biaya produksi Rp5.000 tetapi menaikkan biaya garansi Rp50.000.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengevaluasi dampak total sebuah usulan penghematan biaya menggunakan sudut pandang biaya kualitas buruk.</p>
  <h4>Poin bahasan</h4>
  <p>Biaya kegagalan internal (<em>scrap</em>, <em>rework</em>, berhenti lini) dan kegagalan eksternal (klaim garansi, retur, kerusakan reputasi) akibat pengurangan mutu material atau proses.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>False economy</em>; biaya kualitas buruk (COPQ: <em>Cost of Poor Quality</em>) konseptual.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap usulan penghematan biaya satuan wajib menyertakan satu baris cek risiko: 'Berapa persen tambahan potensi gagal lapangan/scrap jika opsi murah ini dipilih, dan apakah penghematan bersih masih positif?' [S1][S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengganti gemuk pelumas bantalan ke tipe murah menghemat Rp4.000/unit pada 1.000 unit (hemat Rp4 juta), tetapi memicu 5% klaim macet (50 unit × Rp250.000 = Rp12,5 juta)—sebuah rugi bersih Rp8,5 juta. Latihan: Hitung kerugian bersih bila penghematan baut Rp1.000/unit memicu 2% retur pengiriman dengan biaya perbaikan Rp120.000/retur.</p>
  <h4>Batas Cakupan</h4>
  <p>Evaluasi angka kegagalan awal memakai data historis produk serupa atau uji keandalan terbatas.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan keputusan biaya ke kerangka biaya siklus hidup pada Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memberi penghargaan pada pembeli atau insinyur yang menurunkan harga BOM tanpa memantau angka klaim garansi setahun berikutnya.</p>
  </details>
  <details>
  <summary><h3>E. Mendokumentasikan Keputusan Trade-off agar Bebas Perdebatan Ulang</h3></summary>
  <p><strong>Catatan:</strong> Menjaga agar keputusan kompromi yang sudah diputuskan bersama berdasarkan bukti tidak terus digugat di rapat berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menuliskan ringkasan keputusan trade-off biaya–kinerja yang jelas dan adil.</p>
  <h4>Poin bahasan</h4>
  <p>Catatan: opsi yang dibandingkan, angka biaya &amp; performa keduanya, alasan keputusan final, dan syarat pemicu peninjauan ulang (mis. bila harga bahan baku naik &gt;20%).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Trade-off record</em>; syarat pembukaan kembali keputusan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan templat 1 kalimat tegas: 'Tim memilih [Opsi X] seharga [Rp...] dengan kinerja [...] karena memenuhi prioritas piagam #1–#3 dibanding [Opsi Y]; keputusan hanya dibuka ulang jika [pemicu terukur].' [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Tim memilih pelat 2 mm berusuk tekuk (Rp18.500, lendutan 0,8 mm) dibanding pelat 4 mm datar (Rp29.000, lendutan 0,7 mm) karena sama-sama di bawah batas 1,5 mm dan menghemat Rp10.500/unit.' Latihan: Tulis satu kalimat keputusan trade-off untuk pemilihan kabel standar vs kabel fleksibel tahan panas.</p>
  <h4>Batas Cakupan</h4>
  <p>Prinsip arsip panjang dan audit 3 tahun mengacu pada Buku 69.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan langsung bagi Bab 18 (dokumentasi keputusan bersama).</p>
  <h4>Kesalahan umum</h4>
  <p>Menutup perdebatan dengan sepakat lisan saja sehingga tiga minggu kemudian masalah yang sama kembali memakan waktu rapat 1 jam.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Peran Pemimpin Tim Produk dan Eskalasi Keputusan Buntu</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas peran unik pemimpin tim produk serentak (heavyweight project leader) sebagai penjaga ritme, penerjemah antar-fungsi, dan pengelola eskalasi saat rapat menemui jalan buntu.</p>
  <details>
  <summary><h3>A. Pemimpin Tim sebagai Integrator, Bukan Bos Teknis Tunggal</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa pemimpin tim produk modern bekerja mengoordinasikan keahlian bersama, bukan mendikte setiap detail gambar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membedakan gaya kepemimpinan integrator lintas fungsi dari peran kepala departemen teknis tradisional.</p>
  <h4>Poin bahasan</h4>
  <p>Empat fungsi inti pemimpin: menyelaraskan target produk, memastikan arus informasi tepat waktu, mengelola prioritas konflik, dan menghilangkan hambatan di luar tim; rujukan peran <em>heavyweight leader</em> [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Product team leader</em>; <em>cross-functional integrator</em>; penghapusan hambatan (<em>unblocking</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan pemimpin tim menghabiskan sebagian besar waktunya untuk mengelola antarmuka antar-fungsi dan risiko jadwal, sambil menyerahkan pilihan detail perhitungan teknis kepada spesialis berwenang [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat desainer dan teknisi las berbeda pendapat tentang urutan pengelasan, pemimpin tim tidak menggambar sendiri solusi lasnya, melainkan meminta kedua pihak menguji satu sampel kecil dan memfasilitasi kesepakatan biaya/waktu. Latihan: Sebutkan 2 tugas harian pemimpin tim produk yang paling sering terabaikan saat ia terlalu sibuk mengerjakan CAD sendiri.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori manajemen SDM perusahaan secara luas.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi konsep struktur tim produk pada Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menunjuk insinyur paling jago gambar sebagai pemimpin proyek tanpa memberinya waktu maupun pelatihan koordinasi lintas fungsi.</p>
  </details>
  <details>
  <summary><h3>B. Protokol Memecah Jalan Buntu (Deadlock) di Ruang Rapat</h3></summary>
  <p><strong>Catatan:</strong> Memberikan langkah praktis ketika dua fungsi memiliki argumen sama kuat dan diskusi mulai berputar di tempat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghentikan perdebatan berulang dan mengubahnya menjadi langkah verifikasi yang menghasilkan keputusan.</p>
  <h4>Poin bahasan</h4>
  <p>Deteksi rapat buntu (argumen yang sama diulang &gt;2 kali tanpa data baru); teknik 'uji data penentu' (<em>deciding evidence</em>); penetapan batas waktu jeda sebelum eskalasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Technical deadlock</em>; <em>deciding experiment</em>; aturan dua kali ulang argumen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat argumen yang sama terulang ketiga kalinya: (1) hentikan debat; (2) tulis kedua opsi di papan beserta asumsi yang diperselisihkan; (3) tanyakan 'Data atau uji kecil apa yang dapat membuktikan asumsi ini benar dalam 48 jam?'; (4) jadwalkan keputusan ulang segera setelah data keluar [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rapat buntu 30 menit mengenai apakah tutup plastik tipis akan melengkung saat dijemur; pemimpin menghentikan debat dan menugaskan uji pemanasan ruang oven sederhana selama 24 jam keesokan paginya. Latihan: Rumuskan satu pertanyaan 'data penentu' untuk memecahkan kebuntuan antara dua pendapat mengenai kekuatan klip pengunci.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk konflik etika atau keselamatan mutlak, aturan jeda diganti dengan penahanan langsung hingga standar aman terbukti.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjang efisiensi rapat mingguan yang ditetapkan pada Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan dua kepala bagian berdebat panas hingga 1 jam di hadapan anggota tim lain tanpa pernah mencari jalan keluar berbasis data.</p>
  </details>
  <details>
  <summary><h3>C. Mekanisme Eskalasi Berjenjang yang Cepat dan Tanpa Drama</h3></summary>
  <p><strong>Catatan:</strong> Memastikan eskalasi dipandang sebagai alat kerja profesional untuk menyelesaikan hambatan, bukan tindakan 'mengadu' yang merusak hubungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyiapkan paket eskalasi ringkas satu halaman sehingga pimpinan dapat memutuskan dengan cepat.</p>
  <h4>Poin bahasan</h4>
  <p>Kapan wajib eskalasi (melewati batas otoritas piagam, risiko keselamatan, atau buntu melewati tenggat 2–3 hari kerja); isi paket eskalasi (konteks, 2–3 opsi, konsekuensi tiap opsi, dan rekomendasi tim).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Constructive escalation</em>; batas waktu keputusan pimpinan (<em>escalation SLA</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu ajukan eskalasi SECARA BERSAMA oleh kedua pihak yang berbeda pandangan dengan menyertakan satu halaman ringkasan objektif berisi opsi A, opsi B, dampak biaya/waktu/risiko, dan permintaan keputusan spesifik [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat anggaran proyek tidak cukup untuk menambah kapasitas cetakan baru, pemimpin proyek dan kepala pengadaan naik bersama membawa ringkasan dua opsi (tunda 3 minggu untuk revisi desain atau tambah biaya Rp25 juta untuk cetakan dua rongga) sehingga direksi langsung memilih dalam 10 menit. Latihan: Tulis kerangka 4 baris untuk eskalasi keterlambatan pengujian laboratorium eksternal.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan prosedur pelaporan hukum atau pengaduan pelanggaran disiplin kerja.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi batas tiga lapis kewenangan pada Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengeskalasi masalah ke pimpinan puncak secara sepihak di belakang rekan tim lain atau membawa keluhan panjang tanpa pilihan solusi.</p>
  </details>
  <details>
  <summary><h3>D. Menjaga Fokus dan Energi Tim di Fase Tekanan Jadwal Akhir</h3></summary>
  <p><strong>Catatan:</strong> Mengenali pola penurunan komunikasi menjelang peluncuran saat setiap fungsi cenderung kembali menutup diri ke silo masing-masing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mencegah kambuhnya perilaku tembok-lempar di minggu-minggu kritis menjelang produksi.</p>
  <h4>Poin bahasan</h4>
  <p>Gejala tekanan akhir (rapat bersama mulai dibatalkan karena 'sibuk', jalan pintas tanpa uji mulai digoda); langkah menjaga disiplin singkat 15 menit harian dan fokus prioritas keselamatan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Crunch-time discipline</em>; risiko kembalinya perilaku silo (<em>silo relapse</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat tekanan jadwal meningkat, perpendek durasi rapat namun JANGAN batalkan forum koordinasi lintas fungsi—justru di fase akhir inilah risiko miskomunikasi paling mahal [S1][S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di 3 minggu terakhir sebelum peluncuran kipas, tim mengganti rapat 90 menit mingguan menjadi rapat berdiri (<em>stand-up</em>) 15 menit tiga kali seminggu hanya untuk membahas isu penghambat langsung. Latihan: Sebutkan satu kebiasaan buruk yang paling sering muncul di tim Anda ketika tenggat waktu tinggal 2 minggu.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas manajemen stres psikologis atau kebijakan lembur perusahaan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan stabilitas tim ke kesiapan produksi awal pada Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Membatalkan rapat lintas fungsi tepat di saat jadwal mulai mepet dengan alasan 'biar semua orang fokus bekerja sendiri'.</p>
  </details>
  <details>
  <summary><h3>E. Transisi Pemimpin dari Fase Desain ke Fase Produksi Stabil</h3></summary>
  <p><strong>Catatan:</strong> Mengatur serah terima tanggung jawab yang mulus ketika produk selesai diluncurkan dan memasuki operasi rutin pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu merancang periode transisi kepemimpinan setelah produksi massal awal berjalan stabil.</p>
  <h4>Poin bahasan</h4>
  <p>Syarat serah terima: seluruh temuan kritis <em>pilot run</em> tuntas, stok dan pemasok stabil, panduan kerja &amp; layanan purnajual aktif; durasi masa kawal (30–90 hari pertama).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Launch-to-operations handoff</em>; masa pendampingan awal (<em>hypercare</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan tanggal serah terima formal dari Pemimpin Proyek Produk ke Manajer Produksi/Operasi setelah minimal 1–2 batch awal lulus tanpa cacat kritis dan umpan balik pelanggan awal terpantau stabil [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Setelah 30 hari produksi rutin dengan hasil lulus pertama (FPY) di atas 95%, pemimpin proyek resmi menyerahkan kendali harian kepada kepala lini sambil tetap terbuka untuk tinjauan perubahan RFC melalui CCB. Latihan: Sebutkan 2 dokumen wajib yang harus diserahkan saat serah terima proyek ke tim operasi pabrik.</p>
  <h4>Batas Cakupan</h4>
  <p>Prosedur PRR formal dirujuk kembali ke Buku 69.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar bagi Bab 15 (umpan balik produksi awal sebagai masukan putaran desain).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilang begitu pengiriman pertama keluar dari pabrik tanpa masa kawal sehingga masalah kecil pertama langsung berubah menjadi krisis lini.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Umpan Balik Produksi Awal ke Putaran Desain Berikutnya</h2></summary>
<p><strong>Catatan:</strong> Bab ini menutup lingkaran rekayasa serentak dengan menunjukkan cara menangkap pengalaman nyata dari batch produksi awal menjadi perbaikan langsung maupun pelajaran generasi berikutnya.</p>
  <details>
  <summary><h3>A. Mencatat Gangguan Perakitan dan Mutu Selama Batch Awal</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan minggu-minggu pertama produksi sebagai sumber data paling jujur untuk menguji kualitas keputusan desain tim.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyusun log gangguan produksi awal yang terstruktur untuk ditinjau bersama tim desain.</p>
  <h4>Poin bahasan</h4>
  <p>Jenis gangguan yang direkam: baut sulit masuk/miring, kabel terjepit, waktu siklus jauh melebihi rencana, cacat kosmetik berulang, dan keluhan alat bantu operator.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Early production defect log</em>; selisih waktu siklus aktual vs target.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Minta perancang utama hadir langsung di lini perakitan pada hari pertama produksi batch awal untuk melihat dan mencatat gangguan dengan mata sendiri (bukan hanya membaca laporan angka mingguan) [S1][S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Desainer melihat langsung operator memukul pelan rumah kipas dengan palu karet agar tutup bisa masuk akibat toleransi terlalu ketat di sudut tekuk; masalah langsung dicatat untuk penyetelan ulang cetakan. Latihan: Tentukan tiga informasi penting yang harus direkam operator selama merakit 20 unit pertama.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik analisis statistik pengendalian proses (SPC) jangka panjang.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan fase akhir pilot run (Buku 69) kembali ke awal siklus perancangan (Bab 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh masalah kecil di lini produksi awal sebagai 'kebiasaan operator baru' tanpa mengecek apakah desainnya memang sulit dirakit.</p>
  </details>
  <details>
  <summary><h3>B. Memilah Perbaikan Cepat Produksi vs Perubahan Desain Generasi Baru</h3></summary>
  <p><strong>Catatan:</strong> Menjaga fokus agar gangguan kecil tidak memicu perombakan besar yang mengganggu pengiriman pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengelompokkan temuan produksi awal ke dalam tiga jalur tindak lanjut yang proporsional.</p>
  <h4>Poin bahasan</h4>
  <p>Jalur 1 (Segera — risiko keselamatan atau menghambat perakitan total); Jalur 2 (Optimasi bertahap/<em>running change</em> saat jadwal revisi aman); Jalur 3 (Catatan arsip untuk desain generasi ke-2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Triage produksi awal</em>; <em>running change</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Nilai setiap gangguan dengan dua sumbu cepat: Dampak (Keselamatan/Berhenti Lini vs Ketidaknyamanan Kecil) dan Biaya Perbaikan (Tanpa Ubah Cetakan vs Ubah Cetakan Besar) [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kabel yang mudah terjepit masuk Jalur 1 (langsung diperbaiki dengan klip pengarah kabel tambahan); sudut boks dalam yang kurang rapi namun aman dan tertutup masuk Jalur 3 untuk diperbaiki pada cetakan generasi ke-2. Latihan: Kelompokkan 3 temuan hipotetis (suara decit ringan, baut kendor, label miring) ke Jalur 1, 2, atau 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Setiap perubahan yang memengaruhi gambar rilis tetap wajib mengikuti prosedur RFC Buku 69.</p>
  <h4>Keterkaitan</h4>
  <p>Sejalan dengan konsep perubahan terjadwal dan rencana stok pada Buku 69.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung merombak cetakan utama di hari ke-3 produksi untuk keluhan kosmetik minor yang tidak mengganggu fungsi maupun pelanggan.</p>
  </details>
  <details>
  <summary><h3>C. Rapat Tinjauan Pasca-Peluncuran (Post-Launch Review)</h3></summary>
  <p><strong>Catatan:</strong> Menjadwalkan satu pertemuan evaluasi menyeluruh ketika produk sudah melewati masa awal produksi dan pemakaian pelanggan pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memfasilitasi rapat evaluasi 60 menit pasca-peluncuran yang jujur dan bebas saling menyalahkan.</p>
  <h4>Poin bahasan</h4>
  <p>Waktu pelaksanaan (30–90 hari setelah rilis produksi); perbandingan target awal piagam vs hasil nyata (biaya, jadwal, mutu, waktu rakit); penyusunan daftar pelajaran utama.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Post-Launch Review</em> (PLR); <em>blameless retrospective</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Fokus pada 3 pertanyaan sederhana: (1) keputusan CE mana yang terbukti paling menghemat waktu/biaya? (2) masalah apa yang lolos dan seharusnya bisa tertangkap di tahap konsep? (3) satu perubahan aturan kerja apa yang akan diterapkan di proyek berikutnya? [S1][S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari PLR kipas industri, tim mencatat ESI pemasok injeksi berhasil hemat Rp15.000/unit, namun tinjauan pengemasan dimulai 2 minggu terlalu lambat sehingga pengiriman pertama sempat tertahan menunggu karton dalam. Latihan: Susun agenda 60 menit untuk rapat evaluasi pasca-peluncuran produk Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan sesi penilaian kinerja individu untuk kenaikan gaji.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan evaluasi proyek dengan indikator keberhasilan pada Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyusun laporan evaluasi pasca-peluncuran yang penuh basa-basi positif namun menyembunyikan masalah besar yang terjadi.</p>
  </details>
  <details>
  <summary><h3>D. Menyalurkan Pelajaran ke Daftar Periksa dan Standar Desain Internal</h3></summary>
  <p><strong>Catatan:</strong> Menjamin bahwa pelajaran mahal dari satu proyek tidak hilang menguap begitu anggota tim berpindah proyek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengubah pelajaran produksi awal menjadi pembaruan singkat yang langsung bisa dipakai tim desain berikutnya.</p>
  <h4>Poin bahasan</h4>
  <p>Pembaruan aturan desain internal (<em>design guideline</em>), daftar periksa gerbang, dan templat estimasi waktu tunggu komponen.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Institutional learning</em>; <em>design rule update</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Batasi keluaran PLR menjadi maksimal 3 aturan perbaikan praktis yang langsung dimasukkan ke daftar periksa tim—jangan menulis laporan panjang 40 halaman yang tidak akan pernah dibuka lagi [S1][S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Karena kotak karton sempat terlambat datang, tim menambahkan satu baris permanen di daftar periksa minggu ke-6: 'Konfirmasi waktu tunggu cetakan karton &amp; busa pelindung kepada pemasok kemasan'. Latihan: Tulis satu aturan praktis 1 kalimat untuk mencegah masalah paling menyebalkan di proyek terakhir Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem repositori pengetahuan berbasis AI perusahaan besar.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung erat dengan konsep daftar periksa hidup pada Buku 69.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan dokumen pelajaran proyek di sudut folder arsip lama yang tidak pernah dibaca saat proyek baru dimulai.</p>
  </details>
  <details>
  <summary><h3>E. Menjaga Hubungan Umpan Balik Berkelanjutan ke Tim Servis</h3></summary>
  <p><strong>Catatan:</strong> Memastikan sinyal dari lini produksi awal digabungkan dengan laporan pemakaian nyata pelanggan selama 6–12 bulan pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyiapkan jalur pemantauan bersama antara produksi, mutu, dan layanan purnajual setelah peluncuran.</p>
  <h4>Poin bahasan</h4>
  <p>Tinjauan bulanan klaim garansi awal; pencocokan masalah lapangan dengan catatan penyimpangan saat produksi awal; penentuan prioritas penyempurnaan produk.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Early field monitoring</em>; korelasi cacat produksi–lapangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan 3 keluhan pelanggan teratas dalam 90 hari pertama terhadap daftar gangguan produksi awal: bila penyebabnya sama, segera lakukan tindakan korektif permanen melalui CCB [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Laporan pelanggan tentang bunyi bergetar setelah 2 minggu pakai ternyata cocok dengan catatan produksi awal mengenai klip pengunci penutup belakang yang terlalu longgar di satu pemasok. Latihan: Tentukan dua metrik layanan purnajual awal yang perlu dipantau selama 3 bulan pertama peluncuran.</p>
  <h4>Batas Cakupan</h4>
  <p>Prosedur pengaduan pelanggan dan klaim garansi detail di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup umpan balik siklus hidup yang dikenalkan pada Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memutuskan komunikasi total antara R&amp;D dan layanan purnajual segera setelah masa peluncuran selesai.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Indikator Keberhasilan Rekayasa Serentak</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan sekumpulan indikator sederhana untuk membuktikan secara objektif apakah penerapan rekayasa serentak benar-benar memangkas revisi terlambat, mempercepat peluncuran, dan menjaga biaya.</p>
  <details>
  <summary><h3>A. Indikator Utama: Reduksi Perubahan Desain Terlambat (ECO)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur apakah masalah memang tertangkap di awal alih-alih meledak sebagai perintah perubahan setelah cetakan dipesan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung persentase penurunan perubahan desain terlambat dibanding proyek historis sekuensial.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi perubahan terlambat (revisi yang terjadi setelah CDR/pembekuan desain atau selama produksi awal); perbandingan jumlah perubahan proyek lama vs proyek baru berpendekatan CE.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Late ECO reduction</em>: $R_{ECO} = \frac{ECO_{lama} - ECO_{baru}}{ECO_{lama}} \times 100\%$; rujukan manfaat IDA [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan proyek yang memiliki kompleksitas setara (jumlah komponen atau skala perkakas serupa). Pantau tidak hanya jumlah total ECO, tetapi juga proporsi ECO Kelas I/Besar yang memakan biaya cetakan [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika produk generasi lama menghasilkan 18 ECO dalam 6 bulan pertama pasca-rilis dan produk baru berbasis tim serentak hanya menghasilkan 7 ECO, maka terjadi reduksi sebesar $R_{ECO} = 61.1\%$ (terverifikasi Python). Latihan: Mengapa membandingkan proyek 10 komponen terhadap proyek 100 komponen secara mentah bisa menyesatkan?</p>
  <h4>Batas Cakupan</h4>
  <p>Klaim keberhasilan tetap harus memastikan tidak ada masalah yang sengaja disembunyikan agar jumlah ECO tampak rendah.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori awal laporan IDA (Bab 1) dengan fakta evaluasi pasca-peluncuran (Bab 15).</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai keberhasilan tim dari nol ECO sama sekali padahal justru mengindikasikan perubahan darurat disembunyikan di luar catatan resmi.</p>
  </details>
  <details>
  <summary><h3>B. Waktu Siklus Pengembangan (Time-to-Market) Aktual vs Rencana</h3></summary>
  <p><strong>Catatan:</strong> Mengukur efisiensi jadwal sejak pengesahan piagam konsep hingga kesiapan produksi batch awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu melacak ketepatan dan pemendekan waktu pengembangan produk secara konsisten.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi titik awal (<em>kick-off charter</em>) dan titik akhir (<em>release to mass production</em>) yang tetap sama antar-proyek; perbandingan durasi sekuensial lama vs aktual CE.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Time-to-Market</em> (TTM); ketepatan jadwal milestone (<em>on-time gate rate</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan definisi titik ukur yang sama persis di setiap proyek agar perbandingan adil. Pantau keterlambatan per fase agar terlihat jelas di titik mana waktu paling sering bocor [S1][S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Proyek sejenis sebelumnya memakan rata-rata 22 minggu dari konsep ke produksi awal; proyek kipas industri selesai dalam 17 minggu (lebih cepat 5 minggu atau 22,7%). Latihan: Tentukan apakah waktu pengujian laboratorium eksternal seharusnya dimasukkan dalam hitungan TTM.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemendekan TTM tidak boleh mengorbankan kelengkapan bukti keselamatan.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi perbandingan matematis jadwal pada Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggeser titik akhir pengukuran menjadi 'gambar selesai' padahal produksi sebenarnya masih molor berminggu-minggu.</p>
  </details>
  <details>
  <summary><h3>C. Kepatuhan Biaya Produk dan Biaya Pengerjaan Ulang (Scrap/Rework)</h3></summary>
  <p><strong>Catatan:</strong> Menilai apakah penghematan jadwal tidak dibayar mahal oleh pembengkakan biaya produksi atau cacat awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menggunakan dua metrik biaya sederhana untuk menjaga keseimbangan mutu dan kecepatan tim serentak.</p>
  <h4>Poin bahasan</h4>
  <p>Selisih biaya pokok aktual terhadap target piagam ($C_{aktual} - C_{target}$); biaya <em>scrap/rework</em> dan perkakas selama produksi batch awal dibandingkan proyek sebelumnya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Unit Cost Variance</em>; <em>Early Launch Rework Cost</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa kedua metrik secara berpasangan: proyek dianggap berhasil secara utuh bila waktu siklus memendek TANPA menaikkan biaya pokok di atas target maupun melampaui batas wajar scrap produksi awal [S1][S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika proyek selesai 3 minggu lebih cepat tetapi biaya per unit meleset Rp15.000 di atas target atau scrap batch awal melonjak 20%, maka tim telah mengorbankan disiplin DFM demi kecepatan semu. Latihan: Sebutkan 2 metrik yang perlu dipantau bersamaan agar tim tidak melakukan jalan pintas berbahaya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan laporan laba-rugi akuntansi penuh perusahaan.</p>
  <h4>Keterkaitan</h4>
  <p>Sejalan dengan tinjauan biaya siklus hidup Bab 5 dan target biaya Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Merayakan peluncuran lebih cepat tanpa pernah memeriksa berapa banyak komponen terbuang akibat revisi cetakan mendadak.</p>
  </details>
  <details>
  <summary><h3>D. Tingkat Lulus Pertama (First-Pass Yield) Batch Produksi Awal</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan kualitas perakitan unit-unit pertama sebagai cermin nyata keberhasilan koordinasi desain dan manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menafsirkan tren <em>First-Pass Yield</em> (FPY) batch awal sebagai indikator kesiapan desain untuk diproduksi.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi FPY: persentase unit yang lolos seluruh inspeksi dan uji fungsi di percobaan pertama tanpa perlu perbaikan ulang; perbandingan FPY batch 1 proyek lama vs baru.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>First-Pass Yield</em>: $FPY = \frac{U_{lulus\ pertama}}{U_{total\ dirakit}} \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur FPY pada batch <em>pilot run</em> atau 100 unit pertama. Kenaikan FPY dibanding proyek terdahulu menunjukkan keberhasilan kolaborasi DFM, pemasok, dan pengujian awal [S1][S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila proyek lama hanya mencapai FPY 72% di minggu pertama produksi karena banyak salah rakit dan kabel terjepit, proyek berbasis CE yang mencapai FPY 92% jelas mengurangi biaya perbaikan dan stres operator secara drastis. Latihan: Hitung FPY bila dari 50 unit yang dirakit, 44 langsung lulus dan 6 perlu perbaikan ulang.</p>
  <h4>Batas Cakupan</h4>
  <p>FPY tidak menggantikan uji keandalan umur pakai jangka panjang di lapangan.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung langsung dengan evaluasi pilot run pada Buku 69 dan Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung unit yang berhasil diperbaiki setelah bongkar ulang sebagai unit 'lulus pertama' sehingga masalah desain tersembunyi.</p>
  </details>
  <details>
  <summary><h3>E. Menyajikan Papan Indikator Ringkas (Maksimal 4–5 Metrik)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kelelahan pelaporan dengan membatasi jumlah indikator pada angka yang benar-benar menggerakkan tindakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyusun kartu skor ringkas 1 halaman untuk memantau perkembangan penerapan rekayasa serentak.</p>
  <h4>Poin bahasan</h4>
  <p>Lima metrik inti: TTM, reduksi ECO terlambat, kepatuhan biaya unit, FPY batch awal, dan ketepatan waktu gerbang; frekuensi tinjauan tiap akhir proyek atau triwulan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Balanced CE Scorecard</em>; menghindari <em>metric overload</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tampilkan tren minimal 3 proyek berurutan (bukan satu titik angka tunggal) agar arah perbaikan budaya kerja tim terlihat jelas dan adil [S1][S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kartu skor 5 baris satu halaman memudahkan pimpinan melihat bahwa meski proyek pertama masih membutuhkan adaptasi, jumlah ECO terlambat dan waktu tunggu mulai membaik tajam di proyek ke-2 dan ke-3. Latihan: Pilih 3 indikator paling relevan bagi kondisi tim Anda saat ini sebagai langkah awal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memaksakan sistem dashboard otomatis BI untuk perusahaan kecil.</p>
  <h4>Keterkaitan</h4>
  <p>Mengingatkan bahwa manfaat CE sering membutuhkan waktu adaptasi (laporan IDA menyebut 2–4 tahun untuk transformasi organisasi besar).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengumpulkan 25 indikator rumit yang akhirnya memakan lebih banyak waktu untuk diisi daripada waktu untuk memperbaiki desain.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Batas Tim Kecil Merangkap Banyak Fungsi di Usaha Bengkel (Sekilas)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas secara realistis bagaimana menerapkan inti prinsip rekayasa serentak ketika organisasi hanya terdiri atas 2–6 orang di usaha bengkel atau rintisan skala mikro.</p>
  <details>
  <summary><h3>A. Realitas Usaha Kecil: Satu Orang Memegang Banyak Peran</h3></summary>
  <p><strong>Catatan:</strong> Mengakui bahwa usaha bengkel kecil tidak mungkin meniru struktur 6 kepala departemen milik perusahaan besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyederhanakan konsep tim lintas fungsi agar tetap berjalan tanpa menambah jumlah staf.</p>
  <h4>Poin bahasan</h4>
  <p>Pemisahan antara 'topi peran' (sudut pandang fungsi) dan 'jumlah kepala manusia'; contoh satu pemilik merangkap produk/pengadaan, satu insinyur merangkap desain/uji, satu kepala bengkel merangkap produksi/servis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Role-hat separation</em>; tim serentak ramping (<em>lean CE</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan teknik 'pergantian topi': dalam satu sesi tinjauan 45 menit, alokasikan 15 menit khusus memakai sudut pandang perancang, 15 menit murni sebagai operator perakitan bengkel, dan 15 menit sebagai pembeli/penjual layanan servis [S3][S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Usaha pembuat alat kopi lokal beranggotakan 4 orang tetap menjalankan prinsip CE dengan mewajibkan teknisi las dan perakitan ikut memberi masukan sejak sketsa pertama dibuat di papan tulis. Latihan: Petakan 5 fungsi inti (desain, manufaktur, mutu, pengadaan, servis) ke jumlah orang yang benar-benar ada di tim kecil Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya sebagai panduan adaptasi skala mikro secara sekilas; bukan buku manajemen UMKM lengkap.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi batasan proyek sederhana pada Bab 1 dan konflik peran ganda pada Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menolak prinsip rekayasa serentak sama sekali hanya karena perusahaan tidak memiliki departemen mutu dan pengadaan terpisah.</p>
  </details>
  <details>
  <summary><h3>B. Menjaga Objektivitas Saat Perancang Sekaligus Pemilik Bengkel</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi bias titik buta ketika orang yang merancang gambar sekaligus menjadi pengambil keputusan akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memanfaatkan pihak luar ringan sebagai peninjau kedua berbiaya rendah.</p>
  <h4>Poin bahasan</h4>
  <p>Blind spot pemilik–desainer; peran pemasok material, bengkel rekanan, atau teknisi senior sebagai penguji pendapat independen; uji pengguna nyata di lingkungan kerja sebenarnya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>External sanity check</em>; pengurangan bias konfirmasi tim mikro.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum mengeluarkan modal besar untuk cetakan atau bahan baku batch pertama, selalu minta pendapat tertulis atau lisan dari minimal 1 pihak di luar pembuat gambar (mis. pemasok pemotong laser atau calon pengguna) [S4][S5].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pemilik bengkel pemotong rumput kecil meminjamkan prototipe awal ke 2 tukang kebun selama akhir pekan; masukan sederhana mereka mengungkap pegangan terlalu pendek sebelum 50 rangka dipotong. Latihan: Sebutkan 2 sumber peninjau luar berbiaya rendah yang paling mudah diakses tim mikro.</p>
  <h4>Batas Cakupan</h4>
  <p>Jangan lupa menjaga kerahasiaan ide utama sebelum berbagi detail penuh ke pihak luar.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga semangat peninjau independen yang dibahas pada Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Terlalu yakin pada intuisi sendiri lalu langsung memproduksi batch pertama tanpa pernah dicoba oleh orang lain.</p>
  </details>
  <details>
  <summary><h3>C. Alat Kerja Minimum yang Cukup Efektif (Tanpa Perangkat Mahal)</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan paket alat paling sederhana agar prinsip dokumentasi dan paralelisasi tetap hidup di bengkel kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyusun perangkat kerja ringan satu map atau satu folder bersama untuk menjalankan proyek kecil.</p>
  <h4>Poin bahasan</h4>
  <p>Paket minimum 4 lembar: (1) satu halaman target spesifikasi &amp; biaya; (2) sketsa/daftar gambar bertanggal &amp; revisi; (3) daftar bahan &amp; waktu tunggu pemasok; (4) buku catatan keputusan serta temuan uji bengkel.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Minimum viable CE kit</em>; disiplin konsisten lebih penting daripada kecanggihan alat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dari 4 dokumen sederhana di atas yang selalu diperbarui tiap akhir minggu. Disiplin 15 menit merapikan catatan setiap Jumat jauh lebih efektif daripada perangkat lunak mahal yang tidak dipakai [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah tim 3 orang berhasil memangkas salah beli bahan hingga nol hanya dengan memakai satu papan tulis jadwal dan satu tabel Excel BOM yang memiliki kolom tanggal revisi jelas. Latihan: Evaluasi apakah keempat lembar minimum di atas sudah tersedia di proyek Anda saat ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Jika skala tumbuh melewati batas manual, pertimbangkan peningkatan bertahap sesuai bahasan pada Buku 69.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan realitas usaha kecil ke dokumentasi keputusan bersama pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghabiskan anggaran terbatas tim kecil untuk membeli lisensi sistem mahal sebelum kebiasaan dasar pencatatan berjalan.</p>
  </details>
  <details>
  <summary><h3>D. Prioritas Investasi Waktu: Kapan Harus Rapi dan Kapan Harus Cepat</h3></summary>
  <p><strong>Catatan:</strong> Membantu pemilik usaha kecil menempatkan ketelitian ekstra pada titik yang risikonya paling mahal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memfokuskan disiplin tinjauan pada tiga titik kritis tanpa membekukan kelincahan usaha kecil.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga titik wajib rapi: (1) keselamatan pengguna, (2) ukuran antarmuka &amp; pesanan bahan baku mahal/cetakan, dan (3) instruksi untuk pemasok luar; area fleksibel: detail estetika awal dan sketsa internal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Risk-based rigor</em>; kelincahan terkendali.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan aturan 80/20: terapkan daftar periksa ketat hanya pada 3 titik kritis berbiaya/berisiko tinggi; izinkan iterasi sangat cepat di atas sketsa kertas atau maket kayu untuk ide awal [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebelum membayar uang muka cetakan plastik, usaha kecil tetap mengadakan pengecekan teliti ukuran dan uji maket 3D; sedangkan pemilihan variasi warna stiker akhir cukup diputuskan dalam 5 menit. Latihan: Tentukan 2 keputusan di usaha/proyek Anda yang tidak boleh diambil terburu-buru.</p>
  <h4>Batas Cakupan</h4>
  <p>Standar keselamatan hukum tidak pernah boleh dilonggarkan hanya karena skala usaha kecil.</p>
  <h4>Keterkaitan</h4>
  <p>Sejalan dengan konsep pembekuan desain bertahap pada Buku 69.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan kelincahan usaha kecil dengan bekerja tanpa catatan sama sekali sampai uang modal habis oleh revisi berulang.</p>
  </details>
  <details>
  <summary><h3>E. Tanda Kapan Tim Kecil Perlu Beralih ke Struktur Tim Produk Formal</h3></summary>
  <p><strong>Catatan:</strong> Mengenali momentum pertumbuhan ketika cara kerja informal 3 orang sudah mulai keteteran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengidentifikasi tiga sinyal bahwa organisasi perlu menaikkan tingkat formalitas koordinasi.</p>
  <h4>Poin bahasan</h4>
  <p>Sinyal: jumlah staf teknis melampaui 8–10 orang, menangani &gt;2 proyek produk secara bersamaan, atau mulai muncul kesalahan berulang akibat komunikasi lisan yang terputus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Growth transition trigger</em>; adopsi bertahap struktur IPT.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ketika dua dari tiga sinyal di atas muncul konsisten selama satu kuartal, mulailah menerapkan rapat forum mingguan terjadwal, piagam tim satu halaman, dan aturan batas wewenang tertulis sesuai Bab 2 dan Bab 9 [S1][S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat jumlah teknisi tumbuh dari 4 menjadi 11 orang untuk mengelola 3 varian produk berbeda, pemilik mulai menunjuk satu koordinator produk khusus dan menjalankan rapat lintas fungsi tetap setiap minggu. Latihan: Tandai posisi skala tim Anda saat ini berdasarkan ketiga sinyal pertumbuhan tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan singkat sekilas; bukan panduan manajemen ekspansi korporasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan realitas usaha kecil kembali ke kerangka tim formal di awal buku.</p>
  <h4>Kesalahan umum</h4>
  <p>Tetap mengandalkan instruksi lisan dari mulut ke mulut saat perusahaan sudah tumbuh menjadi dua belas orang dan tiga lini produk.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Dokumentasi Keputusan Bersama agar Tidak Dibuka Ulang Tanpa Data Baru</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini mengunci hasil kerja keras tim rekayasa serentak melalui disiplin perekaman keputusan bersama yang ringkas, tahan terhadap pergantian personel, dan mencegah debat melingkar.</p>
  <details>
  <summary><h3>A. Bahaya 'Debat Zombie' yang Terus Hidup Kembali di Proyek</h3></summary>
  <p><strong>Catatan:</strong> Menggambarkan bagaimana keputusan penting yang sudah disepakati terus dibuka ulang dan menguras energi tim hanya karena tidak dicatat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengenali penyebab utama munculnya perdebatan ulang dan biaya waktu yang ditimbulkannya.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga pemicu debat ulang: anggota baru tidak tahu sejarah keputusan, ingatan anggota lama mulai kabur, dan pihak yang kalah argumen mencoba mengajukan ulang tanpa bukti baru.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Decision churn</em> (debat melingkar); hilangnya memori kolektif proyek.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan aturan disiplin sederhana: setiap kali sebuah isu lama diangkat ulang di rapat, tanyakan satu kalimat sebelum berdiskusi—'Data atau kondisi baru apa yang berubah sejak keputusan sebelumnya dicatat?' Jika tidak ada data baru, tetap jalankan keputusan lama [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pemilihan penggerak sabuk vs rantai pada mesin penggiling dibahas ulang tiga kali dalam sebulan menghabiskan total 3 jam rapat hanya karena alasan penolakan rantai tidak pernah ditulis. Latihan: Hitung perkiraan jam kerja terbuang dalam sebulan bila 1 topik sama diperdebatkan ulang selama 30 menit oleh 6 orang tiap minggu.</p>
  <h4>Batas Cakupan</h4>
  <p>Bila data keselamatan atau fakta lapangan baru benar-benar muncul, keputusan tentu wajib dibuka kembali secara bertanggung jawab.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat konsep <em>decision log</em> dan audit jejak keputusan pada Buku 69.</p>
  <h4>Kesalahan umum</h4>
  <p>Menolak mencatat hasil rapat dengan alasan 'kita semua masih ingat kok' lalu kaget saat muncul dua versi ingatan berbeda bulan depan.</p>
  </details>
  <details>
  <summary><h3>B. Templat Satu Baris Log Keputusan Tim Rekayasa Serentak</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan format catatan sangat ringan agar tim mau mengisinya secara rutin tepat saat rapat berakhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengisi entri log keputusan lintas fungsi yang lengkap, ringkas, dan dapat dipertanggungjawabkan.</p>
  <h4>Poin bahasan</h4>
  <p>Enam kolom ringkas: ID &amp; Tanggal, Topik/Opsi Dipilih, Alternatif Ditolak, Alasan Teknis/Data Kunci, Fungsi yang Sepakat, dan Syarat Pembukaan Ulang (<em>revisit trigger</em>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Team Decision Log</em>; syarat pembukaan kembali berbasis bukti.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Batasi panjang setiap baris maksimal 2–3 kalimat padat. Tulis entri langsung di layar bersama selama 2 menit terakhir rapat sebelum peserta meninggalkan ruangan [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>DEC-014 | 2026-12-20 | Tebal bilah baja 2,5 mm (bukan 3,0 mm) | Alasan: uji defleksi &amp; beban aman 2,1x lulus, hemat Rp7.000/unit | Sepakat: R&amp;D, Mfg, Mutu, Beli | Buka ulang jika: beban puncak naik &gt;15%</code>. Latihan: Tulis satu baris log keputusan lengkap untuk pemilihan jenis mur pengunci pada rangka mesin.</p>
  <h4>Batas Cakupan</h4>
  <p>Format arsip resmi tingkat perubahan pasca-rilis (RFC/ECN) tetap mengikuti standar Buku 69.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penutup operasional untuk diskusi trade-off pada Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis notulen naratif panjang 5 halaman di mana keputusan akhirnya justru terkubur di tengah paragraf.</p>
  </details>
  <details>
  <summary><h3>C. Menjaga Satu Sumber Kebenaran (Single Source of Truth) Tim</h3></summary>
  <p><strong>Catatan:</strong> Mencegah perpecahan informasi akibat catatan keputusan tersebar di berbagai obrolan pesan, email pribadi, dan catatan kertas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyusun aturan penyimpanan tunggal agar setiap anggota selalu membaca keputusan terbaru yang sama.</p>
  <h4>Poin bahasan</h4>
  <p>Satu lokasi indeks keputusan bersama; larangan menyimpan keputusan mengikat hanya di pesan pribadi; tautan ringkas dari ringkasan mingguan ke log induk.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>SSOT (<em>Single Source of Truth</em>); keterbukaan akses lintas fungsi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan aturan: 'Jika sebuah keputusan tidak tercatat di Log Keputusan Bersama, ia belum dianggap resmi mengikat kerja fungsi lain.' Setiap perubahan penting dari pesan singkat wajib disalin ke log induk di hari yang sama [S1][S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ketika seorang teknisi baru bergabung di minggu ke-6, ia cukup membaca satu halaman Log Keputusan Bersama untuk langsung memahami 15 kesepakatan arsitektur utama proyek tanpa mengganggu seniornya seharian. Latihan: Sebutkan 2 tempat penyimpanan informal yang paling sering memecah informasi di proyek Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mempromosikan merek aplikasi kolaborasi atau basis data tertentu.</p>
  <h4>Keterkaitan</h4>
  <p>Sejalan dengan disiplin register induk tunggal pada Buku 69.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan tim desain mencatat di satu file, tim pembelian mencatat di email masing-masing, dan tim bengkel mengandalkan ingatan lisan.</p>
  </details>
  <details>
  <summary><h3>D. Menyiapkan Ringkasan Serah Terima untuk Anggota Baru</h3></summary>
  <p><strong>Catatan:</strong> Memastikan kepergian atau rotasi satu anggota tim tidak menghentikan proyek maupun menghapus sejarah kesepakatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memakai dokumentasi keputusan bersama sebagai alat orientasi cepat bagi anggota pengganti.</p>
  <h4>Poin bahasan</h4>
  <p>Paket orientasi 30 menit: piagam tim satu halaman, peta milestone &amp; status asumsi terbuka, serta 10 baris terpenting Log Keputusan Bersama.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Onboarding brief</em>; ketahanan tim terhadap pergantian personel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kecukupan dokumentasi dengan satu pertanyaan: 'Seandainya pemimpin proyek harus cuti mendadak dua minggu besok, apakah seluruh anggota tahu prioritas, keputusan terkunci, dan risiko terbesar proyek?' [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat seorang pembeli kunci mutasi kerja di tengah proyek pompa, penggantinya mampu langsung meneruskan negosiasi motor dengan pemasok dalam 1 hari berkat catatan spesifikasi antarmuka dan alasan pemilihan vendor di log keputusan. Latihan: Susun daftar 3 dokumen paling penting yang harus diserahkan bila seorang insinyur proyek berpindah tugas.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas administrasi kepegawaian atau serah terima aset fisik kantor.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan stabilitas tim serentak dengan uji ketelusuran jangka panjang Buku 69.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan seluruh alasan pemilihan pemasok dan desain kritis hanya di kepala satu orang kunci.</p>
  </details>
  <details>
  <summary><h3>E. Kapan Keputusan Lama Justru Wajib Dibuka Kembali dengan Cepat</h3></summary>
  <p><strong>Catatan:</strong> Menjaga keseimbangan agar aturan anti-debat ulang tidak berubah menjadi sikap keras kepala menolak fakta baru yang sah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membedakan pembukaan ulang liar dari peninjauan ulang profesional berbasis bukti baru.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga bukti baru sah: hasil uji gagal tak terduga, perubahan regulasi/keselamatan wajib, atau lonjakan biaya/kelangkaan pasokan melewati ambang pemicu tercatat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Evidence-based reopening</em>; fleksibilitas bertanggung jawab.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika syarat <em>revisit trigger</em> terpenuhi, pemimpin tim membuka kembali topik secara resmi, menandai keputusan lama sebagai <em>Superseded</em> (digantikan), dan mencatat entri keputusan baru yang merujuk ID keputusan lama [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Harga baja tahan karat melonjak 32% melampaui batas pemicu 20% yang tertulis pada <code>DEC-009</code>; tim secara sah membuka kembali keputusan material dengan evaluasi ulang biaya dan uji ketahanan korosi. Latihan: Sebutkan 1 situasi nyata di mana tetap bersikeras menjalankan keputusan lama justru berbahaya bagi produk.</p>
  <h4>Batas Cakupan</h4>
  <p>Setelah <em>Hard Freeze</em>, pembukaan kembali keputusan wajib melalui prosedur RFC Buku 69.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga keadilan antara disiplin dan adaptasi dalam siklus hidup produk.</p>
  <h4>Kesalahan umum</h4>
  <p>Menutup telinga terhadap hasil uji gagal hanya dengan alasan 'kan kemarin sudah diputuskan lanjut'.</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan Enam Pilar Praktik Rekayasa Serentak</h3></summary>
  <p><strong>Catatan:</strong> Menutup blueprint dengan sintesis enam pilar praktis agar pembaca dapat langsung memulai langkah pertama di timnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengevaluasi kesiapan tim dan memilih satu kebiasaan pertama rekayasa serentak untuk segera diterapkan.</p>
  <h4>Poin bahasan</h4>
  <p>Enam pilar: (1) satu tim inti berwewenang &amp; berpiagam jelas; (2) libatkan pemasok &amp; bengkel sejak konsep; (3) pakai QFD–DFMA bersama dalam satu meja; (4) paralelkan tugas dengan asumsi terbatas &amp; pemicu berhenti; (5) gunakan prototipe cepat untuk menguji bersama; (6) rekam alasan keputusan agar tidak berdebat ulang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Concurrent engineering maturity check</em>; langkah awal terukur.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Beri nilai 1–5 pada masing-masing pilar di akhir proyek. Pilih SATU pilar dengan skor terendah untuk diperbaiki secara nyata pada proyek berikutnya agar perubahan terasa ringan namun berdampak besar [S1][S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah tim pemula memilih pilar #2 (mengajak operator bengkel &amp; pemasok utama saat konsep) sebagai langkah tunggal pertama; hasilnya pada proyek berikutnya waktu revisi gambar turun tajam tanpa biaya software tambahan. Latihan: Tentukan satu pilar dari daftar di atas yang akan Anda terapkan minggu ini pada proyek nyata.</p>
  <h4>Batas Cakupan</h4>
  <p>Merupakan sintesis penutup utuh; seluruh prosedur teknis pendukung merujuk pada subbab terkait dan buku pendamping rumpun.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup keseluruhan 18 bab dan 91 subbab Blueprint Buku 70 sekaligus menuntaskan rumpun Metodologi Perancangan Produk.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba merombak seluruh enam pilar sekaligus dalam satu minggu sehingga tim kelelahan dan kembali ke kebiasaan lama.</p>
  </details>
</details>

<h2>Daftar Pustaka &amp; Sumber Primer</h2>
<ul>
<li><strong>[S1]</strong> Winner, R. I., Pennell, J. P., Bertrand, H. E., &amp; Slusarczuk, M. M. G. (1988). <em>The Role of Concurrent Engineering in Weapons System Acquisition</em>, IDA Report R-338. Institute for Defense Analyses, Alexandria, VA.</li>
<li><strong>[S2]</strong> Eppinger, S. D., &amp; Browning, T. R. (2012). <em>Design Structure Matrix Methods and Applications</em>. MIT Press. DOI: <code>10.7551/mitpress/8896.001.0001</code>.</li>
<li><strong>[S3]</strong> Ulrich, K. T., Eppinger, S. D., &amp; Yang, M. C. (2020). <em>Product Design and Development</em> (ed. 7). McGraw-Hill Education.</li>
<li><strong>[S4]</strong> Boothroyd, G., Dewhurst, P., &amp; Knight, W. A. (2011). <em>Product Design for Manufacture and Assembly</em> (ed. 3). CRC Press.</li>
<li><strong>[S5]</strong> Ragatz, G. L., Handfield, R. B., &amp; Scannell, T. V. (1997). <em>Success factors for integrating suppliers into new product development</em>. Journal of Product Innovation Management, 14(3), 190–202 (dirujuk melalui literatur sekunder ESI).</li>
<li><strong>[S6]</strong> Pahl, G., Beitz, W., Feldhusen, J., &amp; Grote, K.-H. (2007). <em>Engineering Design: A Systematic Approach</em> (ed. 3). Springer.</li>
</ul>
