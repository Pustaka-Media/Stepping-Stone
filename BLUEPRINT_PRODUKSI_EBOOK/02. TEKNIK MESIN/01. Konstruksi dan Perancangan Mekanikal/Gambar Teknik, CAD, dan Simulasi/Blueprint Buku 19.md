<h1>Gambar Detail, Gambar Perakitan, dan Daftar Bahan (BOM)</h1>

<h2>Daftar Bab Buku 19</h2>

<p><strong>Batas Cakupan:</strong> Gambar detail komponen tunggal siap produksi; tata letak lembar dan blok judul; hubungan paket gambar detail dan perakitan; penampang perakitan dan arsiran material; penomoran item balon (balloon); daftar bahan (BOM) manual dan catatan umum; sub-rakitan, gambar ledakan, kesesuaian antarmuka, dan pemeriksaan interferensi manual; perakitan las, komponen beli jadi versus buatan sendiri, pengendalian revisi kertas, tata letak fondasi, serta paket rilis lengkap. TIDAK membahas manajemen revisi digital dan sistem PDM (milik Buku 24) dan tidak membahas ekstraksi BOM otomatis dari model CAD 3D (milik Buku 22).</p>

<details>
<summary><h2>Bab 1: Anatomi Gambar Detail Satu Komponen Siap Produksi</h2></summary>
<p><strong>Catatan:</strong> Bab membahas gambar detail satu komponen untuk pembuatan, pemeriksaan, dan perakitan: pandangan, garis, dimensi, kekasaran, dan toleransi. Assembly hanya dirujuk; BOM, proses produksi, dan perhitungan kekuatan dibahas terpisah.</p>

<details>
<summary><h3>A. Fungsi, Batas, dan Identitas Gambar Detail</h3></summary>
<p><strong>Catatan:</strong> Menetapkan fungsi gambar detail dan informasi minimum agar dokumen terlacak serta dapat digunakan di produksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan gambar detail dari assembly dan menetapkan identitas komponen serta dokumen.</p>
<h4>Poin bahasan</h4><p>Monodetail berfokus pada satu komponen. Gambar detail, assembly, exploded, installation, weldment, dan source control berbeda tujuan. Cantumkan identitas, nomor komponen, revisi, bahan, dan rujukan.</p>
<h4>Definisi &amp; notasi</h4><p>Gambar detail mendefinisikan geometri dan persyaratan teknis satu komponen; assembly menjelaskan susunan beberapa komponen. Gunakan nomor tak ambigu, dimensi linear mm, sudut derajat, dan satuan SI konsisten.</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih lembar menurut ISO 5457 (1999), blok judul menurut ISO 7200 (2004), lalu catat revisi dan perubahan. Jadikan satu komponen objek produksi; assembly atau daftar komponen hanya rujukan. ASME Y14.24 (2020) membedakan jenis gambar tersebut.</p>
<h4>Contoh &amp; latihan</h4><p>Poros bertingkat P-204: lembar A3, bahan C45, nomor DR-P-204, revisi B, rujukan ASM-12. Spacer P-205 bukan objek kedua. Latihan: susun blok judul, nomor dokumen, revisi awal, dan informasi rujukan assembly.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas konfigurasi perusahaan, persetujuan, pemilihan bahan, BOM lengkap, atau kendali revisi lintas dokumen.</p>
<h4>Keterkaitan</h4><p>Identitas mendasari pandangan (B), dimensi (D), dan nomor komponen pada daftar bahan ISO 7573 (2008).</p>
<h4>Kesalahan umum</h4><p>Mencampur detail dan assembly mengaburkan tanggung jawab; tetapkan satu objek produksi. Perubahan geometri harus disertai revisi dan catatan perubahan.</p>
<p><strong>Sumber:</strong> ASME Y14.24 (2020); ISO 7200 (2004); ISO 5457 (1999); ISO 7573 (2008); ISO 10209 (2022).</p>
</details>

<details>
<summary><h3>B. Pemilihan Pandangan Utama dan Pandangan Bantu</h3></summary>
<p><strong>Catatan:</strong> Memilih pandangan yang menjelaskan komponen tanpa pengulangan geometri berlebihan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih pandangan utama, tambahan, dan potongan agar fitur terbaca jelas.</p>
<h4>Poin bahasan</h4><p>Pilih pandangan menurut bentuk dan fungsi; gunakan proyeksi ortogonal, pandangan bantu untuk permukaan miring, serta potongan atau detail pembesaran untuk fitur internal dan kecil.</p>
<h4>Definisi &amp; notasi</h4><p>Pandangan utama menjelaskan bentuk dominan; pandangan bantu menunjukkan bentuk sebenarnya pada permukaan yang tidak sejajar bidang utama. Tetapkan sistem proyeksi, mm, derajat, dan skala bila bukan skala penuh.</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih orientasi informatif, lalu tambahkan pandangan untuk fitur tersembunyi atau beda arah. Gunakan potongan jika garis tersembunyi bertumpuk; pandangan bantu tegak lurus permukaan miring. Tata letak mengikuti ISO 5457 (1999); garis dan arsiran ISO 128-20 (1996) dan ISO 128-50 (2001). Periksa konsistensi proyeksi.</p>
<h4>Contoh &amp; latihan</h4><p>Braket tebal 8 mm, alas 80 mm x 50 mm, bidang miring 30 derajat, dan dua lubang: pandangan depan, atas, samping, serta bantu tegak lurus bidang menjelaskan lubang tanpa distorsi. Latihan: sketsa tata letak dan tandai fitur untuk potongan atau pembesaran.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas CAD, perspektif ilustratif, akses pahat, geometri ulir, atau simbol khusus.</p>
<h4>Keterkaitan</h4><p>Pandangan mendasari dimensi (D), garis dan arsiran (C). Assembly dirujuk, bukan pengganti gambar detail.</p>
<h4>Kesalahan umum</h4><p>Orientasi utama dapat menyembunyikan fitur; pilih yang paling jelas. Hapus pandangan berulang yang tidak menambah definisi geometri.</p>
<p><strong>Sumber:</strong> ISO 5457 (1999); ISO 128-20 (1996); ISO 128-50 (2001); ISO 10209 (2022); Sato &amp; Hartanto (2003).</p>
</details>

<details>
<summary><h3>C. Jenis Garis, Arsiran, dan Keterbacaan Gambar</h3></summary>
<p><strong>Catatan:</strong> Membedakan kontur, sumbu, fitur tersembunyi, dan bidang potong dengan garis serta arsiran konsisten.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan garis agar kontur, sumbu, batas tersembunyi, dan potongan tidak rancu.</p>
<h4>Poin bahasan</h4><p>Kontur tampak: kontinu tebal; tersembunyi: putus-putus; sumbu: garis rantai; dimensi, ekstensi, leader, dan arsiran: tipis. Jaga ketebalan, jarak, dan pertemuan garis pada cetakan.</p>
<h4>Definisi &amp; notasi</h4><p>Kontur tampak memakai garis kontinu tebal; dimensi dan arsiran kontinu tipis; tepi tersembunyi putus-putus; sumbu atau simetri lazimnya garis rantai tipis. Ikuti ISO 128-20 (1996) dan ISO 128-50 (2001).</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan fungsi serta hierarki garis; tampilkan garis tersembunyi bila membantu, letakkan sumbu di pusat, dan arsir bidang potong tipis dengan jarak seragam. Pisahkan dimensi dari kontur. Periksa celah, ujung, dan perpotongan pada skala cetak. Istilah mengikuti ISO 10209 (2022).</p>
<h4>Contoh &amp; latihan</h4><p>Poros berongga, diameter luar 40 mm dan dalam 20 mm: kontur tebal, sumbu garis rantai tipis, arsiran tipis pada material terpotong. Latihan: lengkapi rumah bantalan dengan garis tampak, tersembunyi, sumbu, dimensi, dan arsiran; temukan dua garis yang mengaburkan gambar.</p>
<h4>Batas Cakupan</h4><p>Tidak merinci semua variasi garis atau simbol pengelasan. Gunakan standar khusus; warna layar tidak mengganti konvensi cetak.</p>
<h4>Keterkaitan</h4><p>Garis mendukung pandangan (B), pemisahan dimensi dari kontur (D), dan potongan fitur internal.</p>
<h4>Kesalahan umum</h4><p>Sumbu setebal kontur merancukan bentuk; terapkan hierarki. Terlalu banyak tepi tersembunyi mengotori gambar; pilih potongan atau pandangan tambahan.</p>
<p><strong>Sumber:</strong> ISO 128-20 (1996); ISO 128-50 (2001); ISO 10209 (2022); Sato &amp; Hartanto (2003).</p>
</details>

<details>
<summary><h3>D. Dimensi Fungsional dan Pencegahan Duplikasi</h3></summary>
<p><strong>Catatan:</strong> Menata dimensi menurut fungsi, datum, dan kebutuhan pembuatan tanpa menggandakan dimensi assembly.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun dimensi yang dapat dibuat dan diperiksa, dengan datum serta rujukan assembly yang jelas.</p>
<h4>Poin bahasan</h4><p>Ukuran dan lokasi fitur; datum fungsional atau proses; cegah ukuran berulang dan rantai tertutup; pisahkan ukuran komponen dari jarak antarkomponen.</p>
<h4>Definisi &amp; notasi</h4><p>Dimensi fungsional menyatakan ukuran atau posisi untuk fungsi dan perakitan. Datum ialah acuan geometris. Gunakan mm, derajat, ⌀, dan R sesuai kebutuhan. Istilah mengacu ISO 10209 (2022).</p>
<h4>Rumus &amp; prosedur</h4><p>Identifikasi antarmuka dan datum stabil; beri ukuran tiap fitur yang dibuat atau diperiksa. Ukur dari datum atau koordinat, tanpa pengulangan antarpandangan. Jangan mengendalikan ukuran pada detail dan assembly sekaligus; bila perlu tandai salah satunya referensi. Rantai sederhana: L = a + b; toleransi rantai ditinjau terpisah. ASME Y14.24 (2020) membedakan fungsi kedua gambar.</p>
<h4>Contoh &amp; latihan</h4><p>Plat dudukan: dua lubang ⌀10 mm, berjarak 60 mm dari datum kiri dan 25 mm dari datum bawah. Garis tengah pertama 20 mm dari tepi kiri; kedua 20 + 60 = 80 mm dari datum kiri. Latihan: sketsa dimensi dan tandai ukuran antarkomponen assembly.</p>
<h4>Batas Cakupan</h4><p>Tidak menetapkan toleransi geometrik, analisis rantai toleransi sistem, atau strategi inspeksi. Toleransi ukuran pada F; antarmuka assembly dirujuk pada gambar perakitan.</p>
<h4>Keterkaitan</h4><p>Pandangan (B) menentukan lokasi dimensi, garis (C) memisahkannya dari kontur, dan F melengkapi toleransi ukuran.</p>
<h4>Kesalahan umum</h4><p>Ukuran antarmuka berbeda antara detail dan assembly; tetapkan dokumen pengendali. Rantai tertutup menimbulkan ketidakpastian; pilih datum dan hapus ukuran terhitung.</p>
<p><strong>Sumber:</strong> ASME Y14.24 (2020); ISO 10209 (2022); ISO 2768-1 (1989); Sato &amp; Hartanto (2003).</p>
</details>

<details>
<summary><h3>E. Kekasaran Permukaan dan Persyaratan Siap Mesin</h3></summary>
<p><strong>Catatan:</strong> Mengaitkan tekstur permukaan dengan fitur yang dikendalikan saat pembuatan dan pemeriksaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menempatkan kekasaran pada fitur relevan dan membedakannya dari ukuran geometris.</p>
<h4>Poin bahasan</h4><p>Tekstur bidang dudukan, geser, dan sambungan; simbol pada permukaan atau leader; persyaratan umum dan lokal; kaitan kekasaran, proses, dan pemeriksaan.</p>
<h4>Definisi &amp; notasi</h4><p>Kekasaran menyatakan ketidakteraturan tekstur yang dievaluasi dengan parameter. Ra ialah rata-rata aritmetika profil kekasaran dalam µm. Nama proses frais atau gerinda bukan nilai terukur.</p>
<h4>Rumus &amp; prosedur</h4><p>Identifikasi bidang kontak, gerak, seal, atau datum. Tetapkan parameter dan batas menurut fungsi; letakkan simbol jelas. Bedakan catatan umum dan lokal, lalu pastikan proses serta metode ukur mampu memenuhinya. Ra tidak dapat diturunkan hanya dari nama proses.</p>
<h4>Contoh &amp; latihan</h4><p>Dudukan seal poros berdiameter 25 mm dapat ditetapkan Ra 1,6 µm; permukaan nonfungsional mengikuti persyaratan umum yang lebih longgar sesuai spesifikasi. Latihan: pilih tiga permukaan rumah bantalan, tentukan fungsi, lokasi simbol, dan pemeriksaan tanpa mengubah ukuran nominal.</p>
<h4>Batas Cakupan</h4><p>Tidak memberi katalog Ra universal atau semua simbol tekstur. Nilai final memerlukan standar, fungsi, dan kesepakatan desain.</p>
<h4>Keterkaitan</h4><p>Baca bersama dimensi fungsional (D) dan toleransi (F). Tekstur memengaruhi proses serta biaya manufaktur.</p>
<h4>Kesalahan umum</h4><p>Jangan memberi simbol seragam tanpa alasan fungsi. Cantumkan parameter, nilai, dan lokasi agar sasaran jelas.</p>
<p><strong>Sumber:</strong> Sato &amp; Hartanto (2003); Budynas &amp; Nisbett (2020); ISO 10209 (2022).</p>
</details>

<details>
<summary><h3>F. Toleransi Ukuran, Kesesuaian, dan Pemeriksaan Akhir</h3></summary>
<p><strong>Catatan:</strong> Menyatakan batas ukuran dan kesesuaian agar penerimaan pemesinan berdasar fungsi, bukan ukuran nominal saja.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung batas ukuran dan memilih toleransi umum, individual, atau kelas kesesuaian.</p>
<h4>Poin bahasan</h4><p>Toleransi sebagai rentang ukuran; ISO 2768-1 untuk toleransi umum; ISO 286-1 untuk sistem toleransi dan kesesuaian; pemeriksaan satuan, kelas, tanda, dan konsistensi.</p>
<h4>Definisi &amp; notasi</h4><p>Ukuran nominal ialah ukuran dasar; toleransi ialah selisih batas atas dan bawah: T = U - L, dengan U batas atas dan L batas bawah. ISO 2768-1 (1989) mencakup toleransi umum dimensi linear dan sudut; ISO 286-1 (2010) menjelaskan toleransi dan kesesuaian batas. Panjang dalam mm.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan fungsi pasangan dan ukuran nominal. Beri toleransi individual pada fitur kritis atau cantumkan kelas umum. Untuk kesesuaian, pilih sistem lubang atau poros menurut ISO 286-1 (2010). Hitung U = N + deviasi atas dan L = N + deviasi bawah; periksa kemampuan produksi dan ukur. Toleransi umum perlu catatan gambar.</p>
<h4>Contoh &amp; latihan</h4><p>Poros nominal 20 mm, +0,000/-0,021 mm: batas atas 20,000 mm, bawah 19,979 mm, lebar 0,021 mm. Latihan: hitung batas lubang nominal 30 mm, +0,025/-0,000 mm, dan tentukan alat ukur.</p>
<h4>Batas Cakupan</h4><p>Tidak memilih kesesuaian semua pasangan poros-lubang atau membahas toleransi geometrik menyeluruh. Pertimbangkan fungsi, bahan, suhu kerja, produksi, dan inspeksi.</p>
<h4>Keterkaitan</h4><p>Toleransi melengkapi dimensi (D) dan permukaan (E); kesesuaian harus cocok dengan pasangan assembly serta identitas (A).</p>
<h4>Kesalahan umum</h4><p>Cantumkan kelas toleransi umum secara lengkap. Hindari toleransi terlalu ketat tanpa kebutuhan; tinjau proses dan alat ukur sebelum persetujuan.</p>
<p><strong>Sumber:</strong> ISO 2768-1 (1989); ISO 286-1 (2010); Budynas &amp; Nisbett (2020); Sato &amp; Hartanto (2003).</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Tata Letak Lembar, Blok Judul, dan Zona Referensi Paket Gambar</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemilihan lembar seri A, area gambar dan margin pengarsipan, blok judul, serta zona koordinat paket gambar teknik mesin. Cakupan berfokus pada tata letak dan identifikasi dokumen; komponen, balon, daftar bahan, toleransi, dan jenis gambar hanya dirujuk untuk menjelaskan keterkaitan.</p>

<details>
<summary><h3>A. Ukuran Lembar Seri A dan Orientasi Gambar</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membantu memilih ukuran lembar seri A sesuai kebutuhan tampilan dan pengelolaan paket gambar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih format seri A untuk gambar komponen mesin dan memeriksa dimensi lembar dalam mm; hasilnya mencantumkan ukuran dan orientasi secara konsisten pada daftar dokumen.</p>
<h4>Poin bahasan</h4><p>Ukuran seri A, hubungan luas, orientasi, skala, dan kepadatan informasi.</p>
<h4>Definisi &amp; notasi</h4><p>Ukuran ditulis lebar × tinggi dalam mm. A0 memiliki luas nominal 1 m² dan rasio sisi 1:√2; tingkat berikutnya membagi dua sisi panjang. Ukuran potong: A0 841 × 1189 mm, A1 594 × 841 mm, A2 420 × 594 mm, A3 297 × 420 mm, A4 210 × 297 mm. Lanskap menempatkan sisi panjang mendatar, potret menempatkannya tegak.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa r = sisi panjang/sisi pendek ≈ √2 dan A = p × l. Pilih format menurut jumlah tampilan, keterbacaan dimensi, ruang catatan, dan reproduksi; tentukan orientasi, lalu verifikasi ISO 5457 (1999). Jika gambar tidak terbaca pada skala rencana, naikkan format atau tata ulang tampilan, bukan sembarang mengecilkan tulisan.</p>
<h4>Contoh &amp; latihan</h4><p>Pelat dudukan 180 × 120 mm memerlukan tampak depan, samping, dan atas pada skala 1:1 beserta ruang dimensi. Area tampilan terkecil sekitar 180 × 120 mm; A4 lanskap 297 × 210 mm memberi ruang nominal, tetapi area tersisa perlu diperiksa setelah tata letak. Latihan: pilih format dan orientasi rumah bantalan bertiga tampilan serta catat alasannya dan ukuran lembar.</p>
<h4>Batas Cakupan</h4><p>Subbab membahas ukuran dan orientasi, bukan penentuan skala rinci, proyeksi, atau kelengkapan pandangan; hal tersebut dibahas pada materi representasi geometri dan penyajian gambar.</p>
<h4>Keterkaitan</h4><p>Format menjadi prasyarat margin pada Subbab B dan posisi blok judul pada Subbab C. Kenali jenis gambar, seperti komponen tunggal atau rakitan, menurut ASME Y14.24 (2020).</p>
<h4>Kesalahan umum</h4><p>Kesalahan: menyebut ukuran tanpa orientasi atau memakai ukuran kertas kantor yang bukan seri A. Cantumkan kode ukuran, periksa dimensi, dan tinjau cetakan skala 100%.</p>
<p><strong>Sumber:</strong> ISO 5457 (1999); ISO 10209 (2022); Sato &amp; Hartanto (2003).</p>
</details>

<details>
<summary><h3>B. Margin, Bingkai, dan Area Gambar</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas bingkai dan margin pengarsipan agar gambar terlindungi saat dicetak, dilipat, dan disimpan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggambar bingkai, menentukan margin pengarsipan, serta membedakan tepi lembar dari batas area gambar agar informasi tidak terpotong saat pemotongan atau pelipatan.</p>
<h4>Poin bahasan</h4><p>Tepi lembar, garis bingkai, ruang pengarsipan, area gambar, blok judul, dan pelipatan.</p>
<h4>Definisi &amp; notasi</h4><p>Margin ialah jarak tepi lembar ke bingkai atau area gambar dalam mm. Bingkai membatasi bidang gambar; margin pengarsipan menyediakan ruang pada sisi jilid atau perforasi, bukan bagian ukuran bidang gambar. Bedakan garis tepi dan garis gambar menurut fungsi serta jenis garis ISO 128-20 (1996).</p>
<h4>Rumus &amp; prosedur</h4><p>Bidang tersedia: Wg = W - ml - mr dan Hg = H - mt - mb; W, H ialah lebar dan tinggi lembar, m margin kiri, kanan, atas, dan bawah. Terapkan nilai minimum ISO 5457 (1999), termasuk margin pengarsipan 20 mm pada sisi sesuai; tentukan margin lain menurut format dan aturan organisasi. Tetapkan sisi arsip, ukur dari tepi potong, gambar bingkai, sisakan blok judul, lalu pastikan tampilan, dimensi, dan catatan berada di dalam bingkai.</p>
<h4>Contoh &amp; latihan</h4><p>Pada A3 lanskap, W = 420 mm dan H = 297 mm. Dengan margin kiri pengarsipan 20 mm dan kanan 10 mm, lebar bidang sebelum margin atas-bawah: 420 - 20 - 10 = 390 mm. Margin lain mengikuti tata letak, bukan asumsi hitungan ini. Latihan: sketsakan A4 potret, tandai tepi arsip, bingkai, dan ruang blok judul; hitung luas bidang setelah semua margin ditentukan.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pelipatan seluruh format ke ukuran arsip tertentu atau reproduksi digital. Garis, arsiran, dan keterbacaan tampilan dibahas pada materi penyajian gambar, mengacu ISO 128-20 (1996) dan ISO 128-50 (2001).</p>
<h4>Keterkaitan</h4><p>Margin bergantung pada format Subbab A dan membatasi blok judul Subbab C serta kisi Subbab D. Informasi gambar terkait kosakata dokumentasi ISO 10209 (2022).</p>
<h4>Kesalahan umum</h4><p>Kesalahan: mengukur margin dari bingkai, bukan tepi lembar, atau menaruh dimensi di daerah potong. Gunakan datum tepi kertas, tandai sisi arsip, dan periksa cetakan setelah dilipat.</p>
<p><strong>Sumber:</strong> ISO 5457 (1999); ISO 128-20 (1996); ISO 128-50 (2001).</p>
</details>

<details>
<summary><h3>C. Blok Judul dan Data Identifikasi Dokumen</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan fungsi bidang identifikasi blok judul serta membedakan data wajib dari data sesuai kebutuhan organisasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun blok judul agar lembar dikenali, dikendalikan, dan ditelusuri ke dokumen terkait; isi bidang atau nyatakan tidak berlaku menurut sistem dokumentasi organisasi.</p>
<h4>Poin bahasan</h4><p>Identitas, judul, pemilik, nomor dokumen dan lembar, status, tanggal, pembuat, pemeriksa, pengesah, serta bidang kendali opsional.</p>
<h4>Definisi &amp; notasi</h4><p>Blok judul ialah kelompok bidang identifikasi; indeks revisi menunjukkan tingkat perubahan tercatat. ISO 7200 (2004) membedakan bidang esensial dan tambahan. Bidang esensial: pemilik legal, nomor identifikasi, tanggal penerbitan, nomor segmen atau lembar, kode bahasa, dan judul. Tambahan dapat mencakup status, nomor lembar, jumlah lembar, revisi, pembuat, pemeriksa, atau penyetuju sesuai sistem kendali.</p>
<h4>Rumus &amp; prosedur</h4><p>Tidak ada rumus dimensi. Tetapkan pemilik; berikan nomor unik; isi judul, tanggal, bahasa, nomor dan jumlah lembar; catat status dan persetujuan jika diwajibkan; cocokkan revisi dengan daftar perubahan. Jika indeks revisi memakai huruf, hindari I dan O agar tidak tertukar dengan 1 dan 0, sesuai praktik sistem ISO 7200 (2004).</p>
<h4>Contoh &amp; latihan</h4><p>Gambar poros keluaran gearbox: nomor GM-204-017, judul “Poros keluaran”, lembar 1 dari 1, tanggal 2025-03-12, bahasa ID, status “Untuk pemeriksaan”, revisi B. Riwayat harus menjelaskan perubahan A ke B dan pengesahnya. Latihan: lengkapi blok judul rumah bantalan dua lembar; tandai data esensial dan tambahan yang diwajibkan prosedur mutu.</p>
<h4>Batas Cakupan</h4><p>Tidak menetapkan manajemen konfigurasi lengkap, persetujuan lintas organisasi, atau isi teknis daftar bahan. Kolom daftar bahan, seperti kuantitas dan nomor komponen, mengikuti ISO 7573 (2008), bukan seluruhnya dimasukkan ke blok judul.</p>
<h4>Keterkaitan</h4><p>Blok judul menempati area bingkai Subbab B dan dapat memuat format Subbab A. Selaraskan revisi dengan daftar perubahan serta identitas gambar rakitan atau komponen tunggal dalam paket.</p>
<h4>Kesalahan umum</h4><p>Kesalahan: nomor tidak unik atau revisi blok judul berubah tanpa pembaruan riwayat. Periksa silang daftar dokumen, aturan penomoran, dan persetujuan sebelum penerbitan.</p>
<p><strong>Sumber:</strong> ISO 7200 (2004); ISO 7573 (2008); ISO 10209 (2022); ASME Y14.24 (2020).</p>
</details>

<details>
<summary><h3>D. Kisi Zona Koordinat dan Penelusuran Detail</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menerangkan kisi huruf-angka untuk menemukan tampilan, catatan, dan detail pada lembar atau paket gambar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuat kisi zona teratur dan menyatakan lokasi detail dengan kode koordinat agar rujukan tidak bergantung pada perkiraan posisi.</p>
<h4>Poin bahasan</h4><p>Pembagian tepi lembar, kode huruf dan angka, urutan penandaan, rujukan antarlembar, dan batas penggunaan kisi.</p>
<h4>Definisi &amp; notasi</h4><p>Zona ialah bagian bidang gambar yang ditentukan kisi koordinat. Kode lokasi memakai huruf pada satu arah dan angka pada arah tegak lurus, misalnya C4. Arah awal harus konsisten pada semua lembar. Zona bukan ukuran komponen dan tidak menggantikan nomor dokumen, lembar, atau item.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan ISO 5457 (1999) sebagai acuan tata letak dan pembagian zona. Tetapkan bingkai, bagi sisinya seragam, tandai batas pada tepi, beri huruf dan angka dengan arah sama pada setiap lembar, lalu cantumkan kode pada rujukan silang. Jika sisi efektif L dibagi n bagian, lebar rata-rata Δ = L/n. Sesuaikan pembagian dengan format dan prosedur organisasi; pastikan label tidak menutupi bingkai atau blok judul.</p>
<h4>Contoh &amp; latihan</h4><p>Pada gambar braket, lubang pelumas berada di zona C4. Catatan “detail lubang pelumas, C4” membantu pencarian, tetapi dimensi lubang tetap dicantumkan pada tampilan atau detail. Jika sisi efektif 360 mm dibagi 6 zona, lebar rata-rata 360/6 = 60 mm. Latihan: buat kisi pada sketsa A3, tempatkan tampilan rumah pompa, lalu rujuk detail ulir dan lubang baut dengan kode zona.</p>
<h4>Batas Cakupan</h4><p>Kisi hanya membantu pencarian lokasi; tidak menetapkan kendali revisi, nomor item, leader line, atau isi daftar bahan. Balon dan rujukan komponen mengacu ISO 6433 (2012); kolom daftar bahan ISO 7573 (2008).</p>
<h4>Keterkaitan</h4><p>Pasang kisi setelah format dan bingkai Subbab A dan B ditetapkan. Kode zona mempercepat pemeriksaan blok judul dan pencarian detail gambar komponen, perakitan, instalasi, atau las menurut ASME Y14.24 (2020).</p>
<h4>Kesalahan umum</h4><p>Kesalahan: arah huruf atau angka terbalik pada lembar lanjutan. Gunakan pola kisi baku pada templat dan periksa orientasi sebelum menerbitkan paket.</p>
<p><strong>Sumber:</strong> ISO 5457 (1999); ISO 10209 (2022); ISO 6433 (2012); ASME Y14.24 (2020).</p>
</details>

<details>
<summary><h3>E. Pemeriksaan Konsistensi Paket Gambar dan Penerapan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menggabungkan pemeriksaan format, blok judul, dan zona agar paket gambar mudah diidentifikasi dan digunakan lintas lembar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Melakukan pemeriksaan akhir tata letak gambar komponen dan rakitan melalui daftar periksa yang menemukan ketidaksesuaian format, identitas, dan rujukan sebelum penerbitan.</p>
<h4>Poin bahasan</h4><p>Konsistensi ukuran lembar, keterbacaan bingkai dan blok judul, identitas dan revisi, kisi zona, serta hubungan gambar, balon, dan daftar bahan.</p>
<h4>Definisi &amp; notasi</h4><p>Paket gambar ialah dokumen terkait untuk menyampaikan definisi dan informasi pembuatan atau penggunaan produk. Nomor dokumen mengidentifikasi dokumen; nomor lembar mengidentifikasi bagian; revisi tingkat perubahan; kode zona lokasi pada lembar. Simbol toleransi, satuan SI, dan istilah dokumentasi harus konsisten. Toleransi umum dan batas suaian dirujuk terpisah pada ISO 2768-1 (1989) dan ISO 286-1 (2010).</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa format dan margin menurut ISO 5457 (1999); bidang blok judul menurut ISO 7200 (2004); keseragaman zona; kecocokan nomor gambar, lembar, dan revisi dengan daftar dokumen; lalu telusuri balon ke daftar bahan. Periksa kolom acuan bagian, kuantitas, satuan, nama dan nomor bagian, data teknis, serta keterangan sesuai ISO 7573 (2008). Pastikan balon dan garis rujukan mengikuti ISO 6433 (2012), serta garis dan arsiran tetap terbaca.</p>
<h4>Contoh &amp; latihan</h4><p>Paket rumah bantalan memuat gambar rakitan lembar 1 dari 2 dan dua gambar komponen. Lembar kedua masih revisi A, sedangkan lembar pertama dan daftar dokumen sudah revisi B. Tahan penerbitan untuk koreksi; nomor gambar yang sama tidak membuktikan konsistensi. Latihan: audit satu gambar rakitan, dua gambar komponen, dan satu daftar bahan; catat temuan format, identitas, zona, balon, serta kolom BOM.</p>
<h4>Batas Cakupan</h4><p>Daftar periksa mencakup tata letak dan identitas, bukan validasi desain, perhitungan kekuatan, toleransi fungsional, atau pelepasan produksi. Pilih monodetail, assembly, exploded, installation, weldment, dan source control menurut kebutuhan proyek serta ASME Y14.24 (2020).</p>
<h4>Keterkaitan</h4><p>Daftar periksa menerapkan Subbab A sampai D dan mendahului materi balon, gambar perakitan, serta BOM. Toleransi dan rancangan mekanis dibahas terpisah dengan ISO 2768-1 (1989), ISO 286-1 (2010), dan Budynas &amp; Nisbett (2020).</p>
<h4>Kesalahan umum</h4><p>Kesalahan: menganggap nama komponen sama membuktikan paket sesuai, atau membiarkan zona dan revisi berbeda. Audit silang nomor dokumen, nomor bagian, revisi, dan zona; simpan catatan pemeriksaan.</p>
<p><strong>Sumber:</strong> ISO 5457 (1999); ISO 7200 (2004); ISO 7573 (2008); ISO 6433 (2012); ISO 2768-1 (1989); ISO 286-1 (2010); ISO 128-20 (1996); ISO 128-50 (2001); ASME Y14.24 (2020); Sato &amp; Hartanto (2003); Budynas &amp; Nisbett (2020).</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Hubungan Fungsional Gambar Detail dan Gambar Perakitan dalam Paket Rilis</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan gambar detail, gambar perakitan, dan daftar bahan dalam paket rilis yang konsisten. Cakupan meliputi hierarki dokumen, identitas komponen, pembagian informasi manufaktur dan perakitan, serta pemeriksaan revisi dan toleransi; bukan perancangan geometri produk lengkap.</p>

<details>
<summary><h3>A. Hierarki Dokumen dan Fungsi Setiap Jenis Gambar</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan fungsi dan hubungan dokumen sebelum paket rilis disusun.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun peta dokumen produk dan menunjukkan sumber setiap informasi: gambar perakitan, gambar detail, daftar bahan, dan dokumen pendukung.</p>
<h4>Poin bahasan</h4><p>Terminologi dokumentasi teknik ISO 10209; fungsi gambar perakitan dan detail; aplikasi gambar menurut ASME Y14.24, termasuk exploded, installation, weldment, dan source control.</p>
<h4>Definisi &amp; notasi</h4><p>Gambar perakitan menunjukkan hubungan komponen; gambar detail mendefinisikan komponen untuk pembuatan atau pemeriksaan; daftar bahan atau BOM mengidentifikasi komponen. ID ialah nomor gambar, PN nomor bagian, Rev indeks revisi. Dimensi memakai mm atau satuan SI pada lembar.</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan rakitan induk; buat gambar perakitan dan BOM yang merujuk PN; siapkan gambar detail untuk komponen yang memerlukannya; hubungkan dokumen dengan referensi dan revisi; periksa konsistensi sebelum rilis. ISO 10209 (2022) memberi terminologi; ASME Y14.24 (2020) menjelaskan jenis dan penggunaan gambar.</p>
<h4>Contoh &amp; latihan</h4><p>Rakitan penjepit: ASM-210 menunjukkan satu poros PN-211 dan dua rahang PN-212, masing-masing dengan gambar detail. Petakan hubungan ASM-210, BOM-210, dan kedua gambar detail. Tentukan apakah komponen las perlu gambar weldment terpisah atau cukup didefinisikan pada gambar perakitan.</p>
<h4>Batas Cakupan</h4><p>Bahasan menetapkan arsitektur dokumen, bukan pemodelan CAD, pemilihan material, perhitungan kekuatan, proses produksi, atau desain sambungan.</p>
<h4>Keterkaitan</h4><p>Peta dokumen menjadi dasar penomoran dan BOM pada B, pembagian informasi geometrik pada C, serta pemeriksaan paket rilis pada E.</p>
<h4>Kesalahan umum</h4><p>Menganggap gambar perakitan selalu cukup untuk produksi dapat menghilangkan detail manufaktur; tandai komponen yang perlu gambar detail. Hindari dua dokumen dengan fungsi sama tanpa sumber informasi yang ditetapkan.</p>
<p><strong>Sumber:</strong> ISO 10209 (2022); ASME Y14.24 (2020); Sato &amp; Hartanto (2003).</p>
</details>

<details>
<summary><h3>B. Identitas Dokumen, Nomor Bagian, dan Keterlacakan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menghubungkan balon, daftar bahan, nomor bagian, dan gambar sumber agar dapat ditelusuri.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membangun hubungan jelas antara identitas komponen dan dokumen pengendalinya, sehingga gambar detail dapat ditemukan dari balon pada gambar perakitan.</p>
<h4>Poin bahasan</h4><p>Nomor bagian dan nomor gambar; part reference atau nomor balon; kolom BOM untuk jumlah, satuan, nama, data teknis, dan remarks; blok judul dan revisi.</p>
<h4>Definisi &amp; notasi</h4><p>PN mengidentifikasi bagian; ID gambar mengidentifikasi dokumen definisinya. Satu PN dapat dirujuk gambar detail ber-ID berbeda, tetapi hubungannya harus dicatat. Balon merujuk entri BOM; Q ialah jumlah, U satuan, Rev indeks revisi. Gunakan format konsisten dan satuan SI, misalnya 2 pcs atau 1,5 kg sesuai konteks.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat referensi bagian, jumlah, satuan, nama, PN, data teknis, dan keterangan sesuai ISO 7573 (2008). Alokasikan PN unik; tetapkan ID gambar pengendali; masukkan PN dan jumlah ke BOM; pasang balon; cocokkan revisi blok judul dengan daftar rilis. ISO 7200 (2004) menjadi acuan data blok judul. Hindari huruf I dan O pada indeks revisi agar tidak tertukar dengan angka.</p>
<h4>Contoh &amp; latihan</h4><p>Kopling memakai satu hub PN-H31, didefinisikan gambar D-H31 revisi B. BOM: referensi 4, Q = 1, U = pcs, nama “Hub”, PN-H31, data teknis “Al 6061-T6”; balon 4 merujuk entri itu. Buat tabel silang empat komponen pompa kecil, termasuk satu komponen beli, dengan dokumen pengendali dan revisi.</p>
<h4>Batas Cakupan</h4><p>Bahasan mengatur identifikasi dan penelusuran, bukan skema penomoran perusahaan, basis data, atau PLM. Terapkan aturan internal secara konsisten.</p>
<h4>Keterkaitan</h4><p>A memetakan jenis dokumen; C membahas balon; E memeriksa nomor dan revisi paket rilis.</p>
<h4>Kesalahan umum</h4><p>Jangan memakai nomor balon sebagai PN karena balon bergantung posisi; gunakan PN stabil. Cocokkan revisi lembar dengan daftar rilis yang disetujui agar keterlacakan tidak terputus.</p>
<p><strong>Sumber:</strong> ISO 7573 (2008); ISO 7200 (2004); ISO 6433 (2012); ISO 10209 (2022).</p>
</details>

<details>
<summary><h3>C. Balon, Leader Line, dan Penyajian Referensi Komponen</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengatur referensi komponen yang terbaca dan tidak ambigu pada gambar perakitan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menempatkan balon dan garis penunjuk pada komponen yang benar, sehingga semua nomor dapat dicocokkan dengan BOM tanpa menebak.</p>
<h4>Poin bahasan</h4><p>Part reference; balon dan leader line menurut ISO 6433; keterbacaan dan persilangan garis; penyajian komponen terlihat, tersembunyi, dan arsiran pada tampilan potongan.</p>
<h4>Definisi &amp; notasi</h4><p>Part reference menghubungkan komponen dengan daftar bagian; leader line mengarahkan penanda ke komponen atau kontur. Garis tebal kontinu, garis putus-putus, dan arsiran mengikuti konvensi terkait. Dimensi memakai mm; nomor balon mengikuti format proyek secara konsisten.</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih tampilan komponen paling jelas; arahkan ujung leader ke kontur, bukan dimensi atau garis sumbu; tempatkan balon dengan ruang dan arah baca konsisten; hindari persilangan serta geometri tertutup; cocokkan nomor dengan part reference pada BOM. Terapkan ISO 6433 (2012), ISO 128-20 (1996) untuk garis, dan ISO 128-50 (2001) untuk arsiran.</p>
<h4>Contoh &amp; latihan</h4><p>Pada perakitan bantalan, balon 1 menunjuk rumah, 2 cincin penahan, dan 3 bantalan. Jika bantalan dipasang dua buah, BOM mencatat Q = 2 pada satu entri PN yang sama. Koreksi gambar dengan enam balon yang menutup dimensi dan dua leader silang; susun daftar pemeriksaan.</p>
<h4>Batas Cakupan</h4><p>Bahasan tidak mencakup toleransi, metode pengencangan, atau urutan kerja. Instruksi proses rinci ditempatkan pada dokumen proses atau spesifikasi kerja.</p>
<h4>Keterkaitan</h4><p>Tetapkan PN dan BOM pada B sebelum memberi nomor balon. Penyajian yang jelas mendukung pembagian isi gambar pada D.</p>
<h4>Kesalahan umum</h4><p>Leader yang berakhir di ruang kosong dapat menunjuk beberapa komponen; arahkan ujungnya ke kontur sasaran. Ikuti konvensi proyek untuk komponen identik dan pastikan kuantitas BOM tepat.</p>
<p><strong>Sumber:</strong> ISO 6433 (2012); ISO 128-20 (1996); ISO 128-50 (2001); ISO 5457 (1999).</p>
</details>

<details>
<summary><h3>D. Pembagian Informasi Geometrik dan Pencegahan Kontradiksi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memisahkan definisi manufaktur komponen dari informasi hubungan dan pemasangan pada gambar perakitan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan dimensi milik gambar detail atau gambar perakitan melalui matriks kepemilikan dimensi, agar dokumen tidak memberi instruksi manufaktur bertentangan.</p>
<h4>Poin bahasan</h4><p>Dimensi ukuran dan fitur manufaktur; posisi, antarmuka, dan batas rakitan; toleransi umum, limits and fits, datum, serta konsistensi revisi.</p>
<h4>Definisi &amp; notasi</h4><p>Dimensi manufaktur mendefinisikan ukuran atau geometri komponen; dimensi rakitan menjelaskan hubungan atau envelope unit. Toleransi ialah batas variasi yang diizinkan. Gunakan mm, simbol diameter Ø, serta deviasi atau kelas suaian. ISO 2768-1 mengatur toleransi umum linear dan sudut; ISO 286-1 menjadi dasar sistem toleransi dan suaian ISO.</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan datum dan antarmuka; letakkan ukuran pembuatan pada gambar detail pengendali; beri gambar perakitan ukuran posisi atau batas pemasangan dan verifikasi; hindari pengulangan ukuran manufaktur kecuali sebagai referensi; evaluasi tumpukan toleransi kritis. Celah: C = D lubang - d poros. Untuk lubang 20,000 sampai 20,021 mm dan poros 19,980 sampai 19,993 mm, celah minimum 0,007 mm dan maksimum 0,041 mm. Tetapkan kelas menurut ISO 286-1, bukan dari contoh hitung saja.</p>
<h4>Contoh &amp; latihan</h4><p>Poros nominal 20 mm dipasang pada lubang hub. Gambar detail poros mengendalikan diameter dan panjang bahu; gambar perakitan menunjukkan posisi bahu terhadap muka hub. Buat matriks poros, hub, dan bantalan, tandai dimensi manufaktur, antarmuka, referensi, atau inspeksi, lalu hitung rentang celah dari batas yang diberikan.</p>
<h4>Batas Cakupan</h4><p>Bahasan tidak mencakup analisis toleransi kompleks, GD&amp;T menyeluruh, atau optimasi desain. Toleransi akhir mengikuti fungsi, proses, kemampuan pemasok, dan standar produk.</p>
<h4>Keterkaitan</h4><p>A menentukan jenis gambar; B menetapkan identitas lembar pengendali. Pemisahan dimensi menjadi masukan pemeriksaan rilis E.</p>
<h4>Kesalahan umum</h4><p>Pengulangan ukuran manufaktur tanpa status referensi dapat menciptakan dua nilai pengendali; tetapkan satu sumber resmi. Toleransi umum yang terlalu longgar dapat menggagalkan antarmuka; tinjau fungsi dan suaian sebelum rilis.</p>
<p><strong>Sumber:</strong> ISO 2768-1 (1989); ISO 286-1 (2010); ISO 10209 (2022); Budynas &amp; Nisbett (2020).</p>
</details>

<details>
<summary><h3>E. Pemeriksaan Konsistensi dan Pelepasan Paket Dokumen</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menggabungkan pemeriksaan teknis dan administratif sebelum dokumen diterbitkan untuk produksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjalankan pemeriksaan paket rilis terdokumentasi dan menemukan ketidakcocokan sebelum dokumen digunakan. Hasilnya daftar periksa berstatus lulus, ditahan, atau perlu revisi.</p>
<h4>Poin bahasan</h4><p>Kelengkapan lembar dan tata letak; kecocokan balon, BOM, dan PN; konsistensi revisi; dimensi, satuan, toleransi, serta dokumen pengendali.</p>
<h4>Definisi &amp; notasi</h4><p>Paket rilis ialah kumpulan dokumen untuk pembuatan, pembelian, perakitan, atau inspeksi. Status rilis menunjukkan kewenangan penggunaan; Rev menandai revisi. Lembar dan ukuran kertas mengikuti tata letak. Gunakan mm dan satuan SI konsisten; telusurkan identitas ke daftar dokumen proyek.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa format dan tata letak menurut ISO 5457 (1999); blok judul dan revisi menurut ISO 7200 (2004); telusuri tiap balon ke BOM dan gambar pengendali; bandingkan jumlah, nama, PN, data teknis, serta catatan BOM dengan ISO 7573 (2008); pastikan dimensi tidak bertentangan; catat temuan, penanggung jawab, dan keputusan. Tahan paket jika PN, revisi, atau instruksi kritis tidak dapat dipastikan.</p>
<h4>Contoh &amp; latihan</h4><p>BOM rumah bantalan mencatat PN-R52 revisi C, tetapi gambar detail revisi B mengubah diameter dudukan. Tahan paket karena pemasangan dapat terdampak. Audit tiga lembar: satu gambar perakitan dan dua gambar detail. Catat ketidakcocokan balon, kuantitas, revisi, satuan, serta dimensi, lalu putuskan kelayakan rilis.</p>
<h4>Batas Cakupan</h4><p>Pemeriksaan tidak menggantikan persetujuan desain, verifikasi keselamatan, kualifikasi pemasok, atau validasi produk. Persetujuan, distribusi terkendali, dan retensi rekaman mengikuti prosedur mutu organisasi.</p>
<h4>Keterkaitan</h4><p>E menggunakan peta A, identitas dan BOM B, balon C, serta pembagian dimensi D. Hasil audit menjadi masukan revisi sebelum penerbitan ulang.</p>
<h4>Kesalahan umum</h4><p>Nomor produk sama tidak menjamin revisi semua lembar selaras; audit revisi tiap dokumen. Catat perubahan dan lembar terdampak agar pengguna memahami dampaknya sebelum rilis.</p>
<p><strong>Sumber:</strong> ISO 5457 (1999); ISO 7200 (2004); ISO 7573 (2008); Sato &amp; Hartanto (2003); ASME Y14.24 (2020).</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Penampang Perakitan (Assembly Section) dan Konvensi Arsiran Material</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemilihan penampang perakitan, arsiran komponen bersebelahan, pengecualian komponen standar, potongan lokal dan setengah, keterbacaan, serta keterkaitan gambar dengan daftar bahan.</p>

<details>
<summary><h3>A. Tujuan, Jenis, dan Pemilihan Penampang Perakitan</h3></summary>
<p><strong>Catatan:</strong> Memilih jenis potongan yang informatif untuk memperlihatkan fitur rakitan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pilih potongan penuh, setengah, atau lokal; tandai bidang potong, arah pandang, dan fitur sasaran.</p>
<h4>Poin bahasan</h4><p>Penampang memperlihatkan rongga dan hubungan komponen. Potongan penuh menunjukkan bagian internal sepanjang bidang potong; potongan setengah memadukan tampak luar dan dalam pada benda simetris; potongan lokal membuka area terbatas.</p>
<h4>Definisi &amp; notasi</h4><p>Penampang mewakili permukaan yang dilalui bidang imajiner. Garis potong dan anak panah menunjukkan bidang serta arah pandang; A-A menandai potongan; Ø menyatakan diameter dalam mm. Ikuti kosakata gambar teknik.</p>
<h4>Rumus &amp; prosedur</h4><p>Tidak ada rumus dimensi. Identifikasi informasi internal, pilih bidang melalui fitur utama, tentukan arah pandang, proyeksikan kontur, arsir material terpotong, lalu periksa kontur, garis tersembunyi, dan penunjuk. Terapkan ISO 128-20 dan ISO 10209.</p>
<h4>Contoh &amp; latihan</h4><p>Rumah bantalan Ø80 mm dengan lubang poros Ø30 mm dapat dipotong penuh melalui sumbu untuk menunjukkan lubang dan posisi cincin. Sketsakan potongan penuh dan setengah rumah simetris; jelaskan informasi yang hilang pada tiap pilihan.</p>
<h4>Batas Cakupan</h4><p>Mencakup pemilihan dan penandaan penampang, bukan perhitungan kekuatan, ukuran komponen, atau toleransi.</p>
<h4>Keterkaitan</h4><p>Memerlukan proyeksi ortogonal dan gambar perakitan. Hasilnya mendukung arsiran, pengecualian komponen, serta potongan lokal dan setengah pada subbab B-D.</p>
<h4>Kesalahan umum</h4><p>Jangan memilih bidang hanya karena mudah digambar; utamakan fitur penting. Cocokkan label A-A, garis potong, dan anak panah.</p>
<p><strong>Sumber:</strong> ISO 128-20 (1996); ISO 10209 (2022); ASME Y14.24 (2020); Sato &amp; Hartanto (2003)</p>
</details>

<details>
<summary><h3>B. Arsiran Komponen Bersebelahan Menurut Konvensi ISO</h3></summary>
<p><strong>Catatan:</strong> Atur sudut dan jarak arsiran agar komponen berdampingan terbaca tanpa warna.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Bedakan sedikitnya dua komponen bersebelahan dengan arah atau jarak arsiran; jaga konsistensi, kontur, dan keterbacaan cetak hitam putih.</p>
<h4>Poin bahasan</h4><p>Arsiran menandai material yang dilalui bidang potong, bukan ruang kosong. Gunakan garis tipis berjarak seragam; bedakan komponen tetangga dengan sudut 45° dan 135° atau jarak berbeda. Hindari garis sejajar kontur dominan dan arsiran rapat.</p>
<h4>Definisi &amp; notasi</h4><p>Arsiran ialah garis tipis sejajar pada permukaan terpotong. Sudut θ diukur terhadap acuan, lazimnya horizontal; jarak tegak lurus p dinyatakan dalam mm. ISO 128-50 memberi konvensi dasar; pola harus jelas pada skala cetak.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan θ1 = 45° dan θ2 = 135°, atau sudut sama dengan p1 ≠ p2. Tentukan batas material, pilih pola sederhana, hentikan garis pada kontur, bedakan komponen tetangga, lalu periksa skala akhir. Pola tidak menggantikan batas komponen.</p>
<h4>Contoh &amp; latihan</h4><p>Arsir flensa baja 45° dengan p = 2 mm dan gasket 135° dengan p = 2 mm. Gambar sambungan tiga bagian, ubah jarak arsiran komponen kedua, lalu bandingkan cetakan skala 1:2.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas identifikasi metalurgi atau kode arsiran khusus material; catat komposisi dan spesifikasi pada dokumen atau daftar bahan.</p>
<h4>Keterkaitan</h4><p>Bidang potong mengikuti subbab A. Aturan berlaku untuk komponen biasa; pengecualian komponen standar dan potongan sebagian dibahas pada C-D.</p>
<h4>Kesalahan umum</h4><p>Arsiran tanpa pemisahan menghilangkan antarmuka; hentikan pada batas komponen. Jarak rapat dapat menjadi bidang hitam setelah diperkecil; uji skala cetak.</p>
<p><strong>Sumber:</strong> ISO 128-50 (2001); ISO 128-20 (1996); ISO 5457 (1999); Sato &amp; Hartanto (2003)</p>
</details>

<details>
<summary><h3>C. Komponen Standar yang Tidak Dipotong Memanjang</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan pengecualian arsiran komponen standar saat bidang potong sejajar sumbu atau panjangnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Kenali komponen yang lazim tidak diarsir pada potongan memanjang; pertahankan kontur dan hindari kesan bentuk internal keliru. Tampilkan bagian lain yang terpotong.</p>
<h4>Poin bahasan</h4><p>Poros pejal, baut, mur, pasak, dan bola bantalan lazimnya tidak dipotong memanjang dan digambar tanpa arsiran. Potongan melintang dapat menunjukkan penampang aktual bila diperlukan; tampilkan batas, posisi, dan identitas.</p>
<h4>Definisi &amp; notasi</h4><p>Potongan memanjang memiliki bidang sejajar sumbu utama; potongan melintang tegak lurus sumbu. Poros pejal, baut, mur, pasak, dan bola bantalan lazim tidak diarsir pada potongan memanjang. Panjang L dan diameter Ø dinyatakan dalam mm.</p>
<h4>Rumus &amp; prosedur</h4><p>Tidak ada rumus arsiran khusus. Identifikasi komponen dari gambar dan daftar bahan; tentukan orientasi bidang terhadap sumbu; biarkan komponen standar tanpa arsiran jika terpotong memanjang, lalu arsir bagian lain yang terpotong. Pertahankan kontur; gunakan tampak atau detail terpisah untuk bentuk internal.</p>
<h4>Contoh &amp; latihan</h4><p>Sambungan poros Ø20 mm, pasak 6 mm x 6 mm, dan baut pengikat: pada potongan sepanjang sumbu, poros, pasak, dan baut tanpa arsiran, sedangkan hub diarsir. Sketsakan dan tandai arsiran beserta alasannya.</p>
<h4>Batas Cakupan</h4><p>Mengatur representasi grafis, bukan kapasitas poros, pemilihan baut, ukuran pasak, atau kekuatan elemen mesin.</p>
<h4>Keterkaitan</h4><p>Subbab B mengatur arsiran material terpotong. Cocokkan identitas dengan balon dan daftar bahan pada E; fungsi mekanis terkait desain elemen mesin.</p>
<h4>Kesalahan umum</h4><p>Mengarsir baut atau poros pada potongan memanjang memberi kesan bagian terbelah. Periksa orientasi bidang; tampilkan kontur dan antarmuka agar komponen tanpa arsiran tidak disangka rongga.</p>
<p><strong>Sumber:</strong> ISO 128-50 (2001); ISO 10209 (2022); Budynas &amp; Nisbett (2020); Sato &amp; Hartanto (2003)</p>
</details>

<details>
<summary><h3>D. Potongan Lokal dan Potongan Setengah</h3></summary>
<p><strong>Catatan:</strong> Membahas potongan terbatas untuk menyingkap fitur tanpa mengurangi kejelasan bentuk luar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Buat potongan lokal dengan batas sesuai atau potongan setengah pada benda simetris; tunjukkan fitur sasaran, batas terpotong, dan hubungan dengan tampak luar.</p>
<h4>Poin bahasan</h4><p>Potongan lokal membuka area kecil dengan garis tipis kontinu bebas yang tidak disangka kontur benda. Potongan setengah memadukan tampak luar dan potongan pada benda simetris; garis sumbu menjadi pemisah dan arsiran berhenti di sana.</p>
<h4>Definisi &amp; notasi</h4><p>Potongan lokal terbatas pada daerah tertentu; potongan setengah memperlihatkan bagian dalam dan luar bersamaan. Garis sumbu menunjukkan simetri; batas lokal memakai garis tipis kontinu bebas. Ø menyatakan diameter, L panjang, dan ukuran gambar dalam mm.</p>
<h4>Rumus &amp; prosedur</h4><p>Tidak ada rumus dimensi. Lokal: pilih fitur, batasi dengan garis bebas tipis, tampilkan detail dan arsir material terbuka. Setengah: pastikan simetri, bagi tampak melalui sumbu, gambar satu sisi sebagai potongan dan sisi lain sebagai tampak luar, lalu hentikan arsiran pada sumbu. Periksa ISO 128-20 dan ISO 128-50.</p>
<h4>Contoh &amp; latihan</h4><p>Rumah bantalan simetris Ø100 mm dengan lubang pelumasan dapat memakai potongan lokal sekitar saluran Ø6 mm; potongan setengah menunjukkan ruang bantalan dan kontur luar. Pilih metode untuk alur pasak internal, sketsakan, dan jelaskan batas potong.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas potongan bertingkat atau beberapa bidang potong. Rujuk materi penampang lanjutan dan standar gambar yang berlaku.</p>
<h4>Keterkaitan</h4><p>Subbab A membahas pemilihan potongan; B-C mengatur arsiran dan pengecualian. Identifikasi komponen dapat mengikuti E.</p>
<h4>Kesalahan umum</h4><p>Batas lokal yang menyerupai kontur terbaca sebagai retak; gunakan garis bebas tipis. Jangan gunakan potongan setengah pada benda tidak simetris atau bila pembagian membingungkan.</p>
<p><strong>Sumber:</strong> ISO 128-20 (1996); ISO 128-50 (2001); ISO 10209 (2022); Sato &amp; Hartanto (2003)</p>
</details>

<details>
<summary><h3>E. Identifikasi Komponen, Balon, dan Daftar Bahan</h3></summary>
<p><strong>Catatan:</strong> Hubungkan penampang, balon, dan daftar bahan agar komponen dapat ditelusuri tanpa memenuhi tampak dengan keterangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Beri referensi komponen pada gambar dan cocokkan dengan baris daftar bahan melalui nomor balon konsisten, identifikasi, dan jumlah yang sesuai.</p>
<h4>Poin bahasan</h4><p>Balon tidak menutup kontur penting; leader line berakhir jelas. Nomor referensi cocok satu banding satu dengan part reference. Kolom daftar bahan: part reference, quantity, unit, part name, part number, technical data, dan remarks.</p>
<h4>Definisi &amp; notasi</h4><p>Part reference menghubungkan komponen dengan baris daftar bahan. Quantity menyatakan jumlah per rakitan; unit menyatakan satuan hitung. ISO 6433 mengatur referensi komponen; ISO 7573 menetapkan kolom daftar bahan relevan.</p>
<h4>Rumus &amp; prosedur</h4><p>Jumlah total komponen jenis i: Qᵢ = nᵢ, dengan nᵢ jumlah unit per rakitan. Tetapkan nomor unik, letakkan balon dan leader line jelas, hitung jumlah, isi tujuh kolom, cocokkan nama, nomor, data teknis, dan catatan, lalu periksa silang gambar dan tabel. Tata letak lembar mengikuti ISO 5457.</p>
<h4>Contoh &amp; latihan</h4><p>Dua baut identik pada kopling memakai satu part reference, misalnya 4, dan quantity 2 pcs; nama dan nomor part sama. Buat empat balon untuk poros, pasak, hub, dan dua baut; isi daftar bahan serta periksa jumlah tiap baris.</p>
<h4>Batas Cakupan</h4><p>Tidak menetapkan pengadaan, kode perusahaan, atau basis data komponen. Isi kolom teknis sesuai spesifikasi rancangan dan sistem dokumentasi organisasi.</p>
<h4>Keterkaitan</h4><p>Identifikasi mendukung pembacaan penampang A-D. Blok judul dan indeks revisi harus konsisten dengan tabel dan lembar; tipe gambar mengikuti tujuan dokumentasi perakitan.</p>
<h4>Kesalahan umum</h4><p>Nomor balon yang tidak tercantum pada daftar bahan memutus keterlacakan; validasi semua referensi sebelum rilis. Arahkan leader line ke kontur atau area komponen, bukan garis arsir.</p>
<p><strong>Sumber:</strong> ISO 6433 (2012); ISO 7573 (2008); ISO 5457 (1999); ASME Y14.24 (2020)</p>
</details>

<details>
<summary><h3>F. Pemeriksaan Gambar, Revisi, dan Penerapan Konvensi</h3></summary>
<p><strong>Catatan:</strong> Merangkum pemeriksaan teknis dan administratif sebelum gambar penampang perakitan diterbitkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Periksa penampang, arsiran, referensi komponen, dan informasi lembar agar gambar terbaca dan dapat ditelusuri, tanpa menyiratkan toleransi atau konfigurasi yang tidak dimaksudkan.</p>
<h4>Poin bahasan</h4><p>Periksa garis, bidang potong, arsiran, dan kontur; cocokkan balon, daftar bahan, serta revisi; pastikan ukuran dan tata letak lembar terbaca; bedakan toleransi umum, ukuran nominal, dan batas pas.</p>
<h4>Definisi &amp; notasi</h4><p>Blok judul memuat identitas dokumen dan medan data; indeks revisi mencatat perubahan terkendali. ISO 7200 memberi pedoman keduanya, termasuk menghindari huruf I dan O pada penandaan revisi. Toleransi tidak disimpulkan dari arsiran.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk ukuran nominal D dengan toleransi simetris ±t, Dmin = D - t dan Dmaks = D + t. Periksa ukuran dan tata letak lembar, arah potong dan arsiran, balon dan daftar bahan, blok judul, nomor dokumen, revisi, toleransi sesuai fungsi, serta cetak pada skala terbit. Gunakan ISO 2768-1 untuk toleransi umum dan ISO 286-1 untuk sistem batas dan suaian bila relevan.</p>
<h4>Contoh &amp; latihan</h4><p>Poros nominal 20 mm dengan toleransi umum yang dinyatakan ±0,2 mm memiliki batas ilustratif 19,8 mm hingga 20,2 mm; berlaku hanya jika kelas toleransi tercantum. Audit gambar rakitan, catat tiga ketidaksesuaian potensial, dan usulkan koreksi.</p>
<h4>Batas Cakupan</h4><p>Bukan validasi desain, analisis tegangan, atau penetapan kelas suaian. Exploded, installation, weldment, dan source control ditentukan menurut kebutuhan proyek.</p>
<h4>Keterkaitan</h4><p>Pemeriksaan menutup A-E. Tipe dan aplikasi gambar mengikuti ASME Y14.24; keputusan desain terkait desain mesin dan pemilihan elemen standar.</p>
<h4>Kesalahan umum</h4><p>Cegah perubahan revisi tanpa pembaruan daftar bahan dengan memeriksa nomor dokumen dan indeks revisi. Jangan anggap toleransi umum berlaku pada semua fitur; nyatakan pengecualian dan persyaratan khusus.</p>
<p><strong>Sumber:</strong> ISO 7200 (2004); ISO 5457 (1999); ISO 2768-1 (1989); ISO 286-1 (2010); ASME Y14.24 (2020); Budynas &amp; Nisbett (2020)</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Penomoran Item Balon (Balloon) menurut ISO 6433:2012</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perencanaan dan pemeriksaan balon referensi komponen pada gambar perakitan, termasuk lingkaran, garis penunjuk, urutan nomor, dan balon majemuk untuk pengikat berpasangan. Ketentuan standar dibedakan dari pilihan tata letak organisasi. Penyusunan BOM lengkap dan pemilihan ukuran komponen di luar cakupan.</p>

<details>
<summary><h3>A. Fungsi Balon dan Hubungannya dengan Daftar Bahan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan hubungan balon pada gambar perakitan dengan baris komponen yang tepat pada daftar bahan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Tempatkan nomor referensi pada komponen yang perlu diidentifikasi dan cocokkan dengan kolom part reference pada BOM tanpa ambiguitas. Hasilnya berupa daftar balon unik dan dapat ditelusuri.</p>
<h4>Poin bahasan</h4><p>Balon adalah referensi grafis, bukan ukuran atau spesifikasi. Setiap nomor mengacu pada entri part reference; identitas gambar dan revisi harus selaras dengan BOM. Tangani komponen tersembunyi atau berulang secara konsisten.</p>
<h4>Definisi &amp; notasi</h4><p>Balon, atau part reference, menghubungkan komponen tergambar dengan daftar bahan. BOM dapat memuat part reference, quantity, unit, part name, part number, technical data, dan remarks. Quantity menyatakan jumlah, misalnya 2 pcs, bukan jumlah balon. Ukuran panjang umumnya dalam mm; nomor balon tidak memiliki satuan.</p>
<h4>Rumus &amp; prosedur</h4><p>Cocokkan satu nomor balon dengan satu nilai part reference, bukan dengan jumlah komponen. Tetapkan struktur rakitan dan part reference unik bagi setiap item BOM; tempatkan balon pada tampilan paling jelas; cocokkan nomor, nama, nomor bagian, dan kuantitas; periksa lagi setelah revisi. ISO 6433 mengatur referensi komponen, sedangkan ISO 7573 mengatur informasi daftar bagian terkait.</p>
<h4>Contoh &amp; latihan</h4><p>Rumah bantalan memakai dua baut identik. BOM mencatat part reference 4, quantity 2 pcs. Satu balon 4 dapat merujuk kedua baut jika penunjuk jelas atau memakai balon majemuk. Latihan: untuk rakitan pompa dengan 8 item, buat tabel silang nomor balon, part name, part number, dan quantity.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemilihan nomor bagian, pengendalian konfigurasi produk, atau desain BOM lengkap. Data teknis item dan aturan penulisan BOM terperinci dibahas pada materi daftar bahan.</p>
<h4>Keterkaitan</h4><p>Menjadi prasyarat bagi bentuk balon, penempatan leader line, dan urutan nomor pada subbab berikutnya. Keterbacaan juga dipengaruhi ukuran lembar dan susunan tampilan.</p>
<h4>Kesalahan umum</h4><p>Jangan menganggap nomor balon sebagai jumlah komponen, misalnya memberi quantity 1 untuk dua baut bernomor sama. Bandingkan jumlah fisik dengan quantity BOM dan pastikan part reference menunjuk identitas item yang tepat.</p>
<p><strong>Sumber:</strong> ISO 6433 (2012); ISO 7573 (2008); ISO 10209 (2022); Sato &amp; Hartanto (2003).</p>
</details>

<details>
<summary><h3>B. Bentuk Lingkaran Balon dan Keterbacaan Nomor</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memandu pembuatan balon yang terbaca dan tidak tertukar dengan garis, simbol, atau anotasi lain.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Tetapkan bentuk dan ukuran balon yang konsisten pada satu lembar serta pastikan nomor terbaca pada cetakan. Terapkan aturan grafis yang sama pada semua tampilan rakitan.</p>
<h4>Poin bahasan</h4><p>Gunakan lingkaran tertutup berisi nomor referensi; seragamkan ukuran dan gaya huruf; hindari tabrakan dengan dimensi, arsiran, dan garis benda; jangan menutupi ciri komponen.</p>
<h4>Definisi &amp; notasi</h4><p>Lingkaran balon membatasi satu atau lebih karakter referensi. Diameter d dinyatakan dalam mm; tinggi huruf h mengikuti standar penulisan gambar dan kebijakan CAD proyek. ISO 6433 menetapkan prinsip referensi dan garis penunjuk, tetapi ukuran grafis rinci perlu disesuaikan dengan skala cetak. Bedakan garis balon dari garis benda, garis ukuran, dan arsiran.</p>
<h4>Rumus &amp; prosedur</h4><p>Tidak ada rumus rekayasa untuk diameter balon. Tetapkan d dan h pada templat CAD berdasarkan digit terpanjang; uji cetak pada skala lembar; pastikan angka tidak menyentuh lingkaran dan balon berjarak dari geometri serta anotasi. Periksa keterbacaan pada keluaran. Prinsip garis mengacu pada ISO 128-20 dan ISO 128-50; ukuran dan tata letak lembar pada ISO 5457.</p>
<h4>Contoh &amp; latihan</h4><p>Gambar kopling dengan 12 item memuat balon 10 yang lebih lebar daripada balon 3. Jika h = 3,5 mm dan lebar dua digit sekitar 4,5 mm, diameter dalam 7 mm dapat dipilih, lalu divalidasi melalui cetak. Latihan: buat templat nomor satu hingga tiga digit dan uji pada lembar A3 serta salinan A4 yang diperkecil.</p>
<h4>Batas Cakupan</h4><p>Tidak menetapkan font CAD, faktor pembesaran, atau aturan grafis internal universal. Simbol pengelasan, kekasaran, dan toleransi geometrik tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Aturan lingkaran mendukung leader line pada subbab C dan tata letak urutan balon pada subbab D. Pertimbangkan ukuran lembar dan bidang gambar sebelum menentukan posisi akhir.</p>
<h4>Kesalahan umum</h4><p>Lingkaran terlalu kecil membuat angka rapat atau bertumpuk, terutama pada nomor dua digit. Gunakan templat yang diuji cetak; jangan mengecilkan balon manual hanya untuk menghindari tabrakan.</p>
<p><strong>Sumber:</strong> ISO 6433 (2012); ISO 128-20 (1996); ISO 128-50 (2001); ISO 5457 (1999); ISO 10209 (2022).</p>
</details>

<details>
<summary><h3>C. Garis Penunjuk, Titik, dan Panah</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membedakan terminasi leader line pada badan komponen dari terminasi pada tepi atau kontur komponen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pilih titik akhir leader line yang menunjukkan sasaran komponen secara tegas. Hindari nomor balon terbaca sebagai penunjuk fitur keliru; setiap garis harus berakhir pada sasaran yang dapat dikenali.</p>
<h4>Poin bahasan</h4><p>Leader line menghubungkan balon dengan komponen. Gunakan titik jika garis berakhir pada badan komponen dan panah jika berakhir pada tepi atau kontur. Jangan mengaburkan detail penting.</p>
<h4>Definisi &amp; notasi</h4><p>Leader line adalah garis tipis kontinu dari balon menuju sasaran. Titik terminasi berada di dalam proyeksi badan; ujung panah menyentuh tepi atau kontur. Titik dan panah bukan ukuran fisik. Garis tipis mengikuti prinsip ISO 128-20 dan konvensi arsiran terkait ISO 128-50.</p>
<h4>Rumus &amp; prosedur</h4><p>Tidak digunakan rumus. Tentukan komponen dan tampilan paling informatif; buat lintasan sederhana tanpa menumpuk garis. Akhiri dengan titik pada badan komponen atau panah pada tepi/kontur. Pastikan garis tidak menunjuk komponen tetangga. Terapkan ISO 6433 secara konsisten dan ubah terminasi hanya bila alasan grafis jelas.</p>
<h4>Contoh &amp; latihan</h4><p>Pada poros bertingkat, balon poros dapat berakhir dengan titik di dalam siluet. Balon cincin penahan tipis dapat memakai panah pada kontur cincin. Latihan: pada penampang rumah bantalan, tandai sasaran poros, cincin, dan tutup; pilih terminasi dan jelaskan cara membedakannya dari arsiran.</p>
<h4>Batas Cakupan</h4><p>Tidak mengatur simbol dimensi, toleransi, datum, atau penunjukan proses produksi. Tampilan proyeksi dan jenis gambar perakitan dibahas pada materi dokumentasi gambar teknik.</p>
<h4>Keterkaitan</h4><p>Terminasi yang benar bergantung pada bentuk dan keterbacaan balon di subbab B. Setelah sasaran jelas, tata balon mengikuti urutan subbab D.</p>
<h4>Kesalahan umum</h4><p>Panah yang berhenti dekat tepi tanpa menyentuhnya membuat sasaran tidak pasti; titik di luar siluet juga keliru. Periksa ujung leader line pada pembesaran cetak dan pastikan mencapai lokasi yang dimaksud.</p>
<p><strong>Sumber:</strong> ISO 6433 (2012); ISO 128-20 (1996); ISO 128-50 (2001); ISO 10209 (2022); Sato &amp; Hartanto (2003).</p>
</details>

<details>
<summary><h3>D. Urutan Penomoran dan Pengendalian Revisi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan metode pengurutan yang mudah ditelusuri, tanpa mewajibkan satu arah penomoran untuk semua gambar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pilih dan dokumentasikan metode penomoran; pastikan nomor pada gambar, daftar bahan, dan revisi dokumen cocok. Periksa nomor unik serta balon yang tertinggal atau ganda.</p>
<h4>Poin bahasan</h4><p>Nomor dapat diurutkan searah jarum jam atau mengikuti urutan rakit. Konsistensi lebih penting daripada arah pilihan. Sesuaikan penomoran dengan struktur BOM dan telusuri perubahan item melalui revisi dokumen.</p>
<h4>Definisi &amp; notasi</h4><p>Urutan searah jarum jam adalah metode tata letak visual; urutan rakit mengikuti logika pemasangan. Keduanya pilihan proyek, bukan rumus universal. Indeks revisi mengidentifikasi keadaan dokumen. ISO 7200 mengatur data bidang blok judul dan header, termasuk konvensi indeks revisi. Huruf I dan O dihindari agar tidak tertukar dengan angka 1 dan 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Tidak ada persamaan numerik. Pilih metode, susun item, beri tiap entri nomor referensi unik, tempatkan balon tanpa melompati item, lalu bandingkan gambar dengan BOM. Catat perubahan dan indeks revisi pada blok judul. Jika nomor baru disisipkan setelah rilis, ikuti pengendalian konfigurasi organisasi. ISO 7200 mengatur bidang dokumen; ISO 7573 mendukung konsistensi daftar bahan.</p>
<h4>Contoh &amp; latihan</h4><p>Rakitan pompa berisi 6 item dapat diberi nomor 1 hingga 6 searah jarum jam, mulai dari atas lalu kanan, bawah, dan kiri. Dengan urutan rakit, poros dapat bernomor awal meski tidak berada di atas. Latihan: buat kedua urutan untuk rakitan tiga komponen, pilih yang paling terbaca, lalu catat revisi setelah satu pengikat ditambahkan.</p>
<h4>Batas Cakupan</h4><p>Tidak menetapkan alur persetujuan revisi, konfigurasi perangkat lunak, atau pelepasan dokumen organisasi. Penomoran PLM dan pengendalian perubahan formal mengikuti prosedur mutu.</p>
<h4>Keterkaitan</h4><p>Nomor menghubungkan balon dengan kolom BOM pada subbab A. Tata letak akhir mempertimbangkan ukuran lembar ISO 5457 dan jenis gambar sesuai tujuan dokumentasi.</p>
<h4>Kesalahan umum</h4><p>Urutan searah jarum jam dapat tidak konsisten antartampilan. Tetapkan tampilan acuan dan lakukan pemeriksaan silang setelah revisi, termasuk indeks revisi pada blok judul.</p>
<p><strong>Sumber:</strong> ISO 6433 (2012); ISO 7573 (2008); ISO 7200 (2004); ISO 5457 (1999); ASME Y14.24 (2020).</p>
</details>

<details>
<summary><h3>E. Balon Majemuk untuk Pengikat Berpasangan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas referensi bagi pengikat identik yang dipasang berpasangan tanpa menggandakan identitas item dalam BOM.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pilih satu balon dengan penunjuk jelas atau balon majemuk sesuai keterbacaan. Tampilkan identitas pengikat dan jumlah total secara konsisten dengan daftar bahan.</p>
<h4>Poin bahasan</h4><p>Pengikat identik dengan nomor bagian sama dicatat sebagai satu item BOM dengan quantity sesuai. Balon majemuk dapat mengarahkan referensi yang sama ke beberapa lokasi. Jangan gabungkan komponen berbeda karena bentuknya mirip; ukuran dan kelas pengikat ditetapkan dalam spesifikasi item.</p>
<h4>Definisi &amp; notasi</h4><p>Balon majemuk menyajikan satu referensi dengan lebih dari satu cabang atau sasaran. Pengikat mencakup baut dan mur; identitasnya bergantung pada nomor bagian, dimensi ulir, panjang, bahan, dan kelas. Panjang dalam mm; ulir memakai notasi spesifikasi, bukan nomor balon. ISO 7573 membedakan referensi dan quantity dalam daftar bahan.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa kesamaan part number dan jumlah fisik. Catat satu part reference dengan quantity total jika semua pengikat identik. Gunakan balon majemuk jika setiap sasaran terbaca; jika cabang bertumpuk atau lokasi berjauhan, gunakan balon terpisah bernomor sama bila aturan proyek mengizinkan. Pastikan callout tidak menyiratkan item berbeda atau mengganggu garis benda. ISO 6433 menjadi acuan part reference; ISO 7573 menjadi acuan daftar bagian.</p>
<h4>Contoh &amp; latihan</h4><p>Penutup memakai dua baut M8 × 25 identik. BOM mencatat part reference 7, quantity 2 pcs, dan satu part number. Satu balon 7 dengan dua cabang dapat menunjuk keduanya jika tidak menutupi geometri; jika berjauhan, dua balon 7 mungkin lebih jelas bila diizinkan proyek. Latihan: evaluasi flensa dengan empat baut identik dan satu baut lebih panjang; tentukan pengelompokan, nomor referensi, dan quantity BOM.</p>
<h4>Batas Cakupan</h4><p>Tidak menentukan kekuatan sambungan, torsi pengencangan, atau pemilihan kelas baut. Perhitungan desain pengikat serta batas ukuran atau suaian dibahas pada materi desain dan toleransi.</p>
<h4>Keterkaitan</h4><p>Balon majemuk bergantung pada lingkaran dan leader line di subbab B dan C, serta kecocokan identitas komponen dengan BOM di subbab A. Jenis gambar perakitan dapat dirujuk pada ASME Y14.24.</p>
<h4>Kesalahan umum</h4><p>Jangan gabungkan pengikat berbeda panjang atau kelas hanya karena tampak serupa. Bandingkan nomor bagian dan data teknis BOM. Untuk suaian dan toleransi umum, rujuk standar yang sesuai, bukan menyimpulkannya dari balon.</p>
<p><strong>Sumber:</strong> ISO 6433 (2012); ISO 7573 (2008); ISO 2768-1 (1989); ISO 286-1 (2010); ASME Y14.24 (2020); Budynas &amp; Nisbett (2020).</p>
</details>
</details>

<details><summary><h2>Bab 6: Daftar Bahan (BOM) Manual dan Struktur Kolom Standar ISO 7573:2008</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penyusunan, pemeriksaan, kolom, jumlah, satuan, dan penempatan BOM manual pada gambar. Tidak membahas perancangan komponen atau BOM dalam perangkat lunak.</p>
<details><summary><h3>A. Fungsi BOM dan Hubungannya dengan Gambar</h3></summary>
<p><strong>Catatan:</strong> Menetapkan fungsi BOM dan batas informasi daftar dengan gambar.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun BOM yang menautkan baris komponen ke gambar rakitan dan menetapkan jumlah.</p>
<h4>Poin bahasan</h4><p>BOM sebagai daftar komponen rakitan; referensi komponen dan balon; perbedaan informasi daftar, gambar, dan blok judul.</p>
<h4>Definisi &amp; notasi</h4><p>BOM (bill of materials) ialah daftar komponen atau bahan produk. Referensi bagian menghubungkan entri dengan komponen pada gambar. Kuantitas ditulis dengan satuan sesuai.</p>
<h4>Rumus &amp; prosedur</h4><p>Cocokkan referensi gambar dengan satu baris BOM. Kebutuhan total = jumlah komponen per rakitan × jumlah rakitan. ISO 7573 (2008) menjadi acuan daftar; ISO 6433 (2012) mengatur referensi bagian pada gambar.</p>
<h4>Contoh &amp; latihan</h4><p>4 baut per rakitan × 3 rakitan = 12 buah. Latihan: hitung mur untuk 2 buah per rakitan dan 5 rakitan.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemilihan bahan, kekuatan, atau pembelian. Fungsi komponen merujuk gambar dan spesifikasi.</p>
<h4>Keterkaitan</h4><p>Prasyarat membaca kolom BOM pada B sampai F; balon dan leader line terkait penyajian gambar rakitan.</p>
<h4>Kesalahan umum</h4><p>Mencatat komponen tanpa mencocokkan balon; periksa silang satu per satu.</p>
<p><strong>Sumber:</strong> ISO 7573 (2008); ISO 6433 (2012)</p></details>
<details><summary><h3>B. Struktur Kolom dan Identifikasi Referensi Bagian</h3></summary>
<p><strong>Catatan:</strong> Membedakan referensi bagian dari nomor urut internal agar daftar dapat ditelusuri.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuat tabel dengan kolom konsisten dan referensi yang cocok dengan gambar.</p>
<h4>Poin bahasan</h4><p>Tujuh kolom cakupan ISO 7573; nomor urut internal tambahan bila perlu; balon dan leader line menurut referensi bagian.</p>
<h4>Definisi &amp; notasi</h4><p>Kolom: part reference, quantity, unit, part name, part number, technical data, remarks. Nomor urut terpisah adalah kolom tambahan organisasi, bukan salah satu dari tujuh kolom.</p>
<h4>Rumus &amp; prosedur</h4><p>Beri tiap komponen referensi unik dan konsisten pada gambar serta daftar; hubungkan balon ke fitur dengan leader line jelas. Judul dan susunan kolom mengikuti ISO 7573 (2008), referensi gambar ISO 6433 (2012).</p>
<h4>Contoh &amp; latihan</h4><p>Balon 3 menunjuk poros, maka referensi barisnya 3. Nomor internal 03 tidak menggantikannya. Latihan: cocokkan tiga balon dengan tiga baris dan tandai ketidakcocokan.</p>
<h4>Batas Cakupan</h4><p>Tidak menetapkan sistem penomoran perusahaan atau tata letak balon semua gambar. Pisahkan aturan internal dari acuan ISO.</p>
<h4>Keterkaitan</h4><p>Menjadi dasar pengisian jumlah dan identitas pada C dan D; tata letak lembar dibahas pada F.</p>
<h4>Kesalahan umum</h4><p>Memakai nomor baris sebagai referensi tanpa menyamakan balon; periksa silang sebelum penerbitan.</p>
<p><strong>Sumber:</strong> ISO 7573 (2008); ISO 6433 (2012)</p></details>
<details><summary><h3>C. Kolom Quantity dan Unit: Jumlah serta Satuan</h3></summary>
<p><strong>Catatan:</strong> Mencatat jumlah terhitung dan satuan yang jelas.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengisi quantity dan unit tanpa mencampur jumlah benda dengan ukuran atau massa.</p>
<h4>Poin bahasan</h4><p>Komponen per rakitan; buah untuk benda terhitung; mm, kg, dan liter untuk besaran sesuai.</p>
<h4>Definisi &amp; notasi</h4><p>Quantity ialah nilai jumlah; unit menerangkan satuannya. Gunakan buah untuk item terhitung, mm untuk panjang, kg untuk massa, dan liter untuk volume cairan, sesuai spesifikasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Kebutuhan total = quantity per rakitan × jumlah rakitan; satuan harus sama. Tulis, misalnya, 8 buah. Bahan ukur atau fluida dicatat dengan nilai dan satuan eksplisit, bukan hitungan benda.</p>
<h4>Contoh &amp; latihan</h4><p>2 m selang per rakitan × 4 rakitan = 8 m atau 8.000 mm. Latihan: hitung pelumas 0,5 liter per unit untuk 6 unit.</p>
<h4>Batas Cakupan</h4><p>Tidak menetapkan proses, susut produksi, atau pembulatan pembelian; nyatakan kebijakan pada dokumen perencanaan.</p>
<h4>Keterkaitan</h4><p>Quantity dan unit bergantung pada identifikasi komponen di B. Material atau ukuran tambahan dapat dicatat pada technical data.</p>
<h4>Kesalahan umum</h4><p>Menulis angka tanpa satuan atau memakai kg untuk jumlah benda; periksa dimensi fisik setiap nilai.</p>
<p><strong>Sumber:</strong> ISO 7573 (2008); ISO 10209 (2022)</p></details>
<details><summary><h3>D. Kolom Nama, Nomor Bagian, Data Teknis, dan Remarks</h3></summary>
<p><strong>Catatan:</strong> Membedakan identitas komponen dari spesifikasi teknis dan catatan tambahan.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengisi empat kolom agar komponen dapat dibedakan tanpa ambiguitas.</p>
<h4>Poin bahasan</h4><p>Nama ringkas dan spesifik; nomor bagian unik; data teknis dan remarks melengkapi, bukan menggantikan identitas.</p>
<h4>Definisi &amp; notasi</h4><p>Part name menyebut komponen, part number mengidentifikasinya, technical data memuat atribut relevan, dan remarks memuat catatan. Cantumkan toleransi atau suaian bila perlu dan rujuk gambar atau spesifikasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan istilah konsisten, nomor sesuai sistem dokumen, dan data teknis yang dapat diverifikasi. Toleransi umum mengacu ISO 2768-1 (1989); batas dan suaian ISO 286-1 (2010), bila relevan.</p>
<h4>Contoh &amp; latihan</h4><p>“Poros”; “SH-014”; “Ø20 mm, ISO 286-1, H7/g6”; “sesuai gambar D-014”. Latihan: lengkapi identitas mur M8 dengan nomor bagian, data tersedia, dan rujukan.</p>
<h4>Batas Cakupan</h4><p>Tidak mengajarkan penentuan toleransi desain atau pemilihan material. Nilai bersumber dari desain, spesifikasi, atau dokumen terkendali.</p>
<h4>Keterkaitan</h4><p>Melengkapi quantity pada C dan memberi konteks gambar detail. Jenis gambar komponen atau rakitan dibedakan menurut tujuan dokumentasi.</p>
<h4>Kesalahan umum</h4><p>Menaruh data teknis penting hanya di remarks; gunakan kolom sesuai fungsi dan rujuk dokumen sumber.</p>
<p><strong>Sumber:</strong> ISO 7573 (2008); ISO 2768-1 (1989)</p></details>
<details><summary><h3>E. Penempatan BOM dan Pengendalian Dokumen</h3></summary>
<p><strong>Catatan:</strong> Memilih penempatan daftar dan menjaga keterkaitannya dengan gambar terkendali.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih penempatan BOM yang terbaca dan memastikan identitas dokumen dapat ditelusuri.</p>
<h4>Poin bahasan</h4><p>BOM di atas blok judul bila cukup ruang; lembar A4 terpisah bila tidak muat; nomor dokumen dan indeks revisi.</p>
<h4>Definisi &amp; notasi</h4><p>Blok judul memuat identitas dokumen; indeks revisi menunjukkan perubahan terkendali. Hindari huruf I dan O pada indeks revisi bila mengikuti ISO 7200 (2004).</p>
<h4>Rumus &amp; prosedur</h4><p>Letakkan tabel di atas blok judul bila keterbacaan gambar terjaga. Jika tidak cukup, gunakan lembar A4 terpisah dan rujuk nomor gambar serta revisi. Tata letak lembar: ISO 5457 (1999); blok judul: ISO 7200 (2004).</p>
<h4>Contoh &amp; latihan</h4><p>BOM 18 baris, ruang 10 baris: pindahkan ke lembar A4 terpisah dan cantumkan referensi gambar yang sama. Latihan: pilih lokasi untuk ruang 12 baris dan daftar 8 baris.</p>
<h4>Batas Cakupan</h4><p>Tidak merinci manajemen revisi organisasi atau arsip elektronik; ikuti prosedur pengendalian dokumen yang berlaku.</p>
<h4>Keterkaitan</h4><p>Penempatan mengikuti kolom B sampai D dan ukuran lembar. Revisi BOM harus konsisten dengan gambar.</p>
<h4>Kesalahan umum</h4><p>Memakai BOM terpisah tanpa nomor atau revisi gambar; cantumkan rujukan dan periksa blok judul.</p>
<p><strong>Sumber:</strong> ISO 7200 (2004); ISO 5457 (1999)</p></details>
<details><summary><h3>F. Pemeriksaan Konsistensi dan Pelepasan BOM</h3></summary>
<p><strong>Catatan:</strong> Pemeriksaan akhir memastikan BOM terbaca, tertelusur, dan selaras dengan jenis gambar.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memeriksa baris BOM terhadap gambar, satuan, data teknis, dan revisi sebelum pelepasan.</p>
<h4>Poin bahasan</h4><p>Kecocokan balon dan daftar; konsistensi garis, arsiran, keterbacaan; kesesuaian daftar dengan jenis dan tujuan gambar.</p>
<h4>Definisi &amp; notasi</h4><p>Gambar detail, rakitan, eksplosi, instalasi, las, dan source control memiliki tujuan berbeda. Konvensi garis dan arsiran mengikuti ISO 128-20 (1996) dan ISO 128-50 (2001), sesuai penerapan.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa tiap balon terhadap entri; kewajaran quantity dan unit; nomor bagian serta data teknis terhadap sumber; dan konsistensi revisi. Istilah: ISO 10209 (2022); jenis dan aplikasi gambar: ASME Y14.24 (2020).</p>
<h4>Contoh &amp; latihan</h4><p>Balon 5 menunjuk roda gigi, tetapi baris 5 menyebut poros: jangan lepas BOM sampai referensi atau entri dikoreksi. Latihan: audit tiga entri dan catat satu potensi ketidaksesuaian.</p>
<h4>Batas Cakupan</h4><p>Tidak menggantikan verifikasi desain, pemeriksaan manufaktur, atau persetujuan mutu. Pelepasan mengikuti otorisasi organisasi.</p>
<h4>Keterkaitan</h4><p>Merangkum A sampai E dan menghubungkan bab ke gambar detail serta perakitan. Pemilihan material dan desain mekanis dibahas khusus.</p>
<h4>Kesalahan umum</h4><p>Memeriksa tabel tanpa gambar dan revisi; audit terpadu pada dokumen dengan status penerbitan sama.</p>
<p><strong>Sumber:</strong> ISO 128-20 (1996); ASME Y14.24 (2020)</p></details></details>

<details>
<summary><h2>Bab 7: Catatan Umum Gambar: Material, Perlakuan Panas, Lapisan, dan Kuantitas</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penyajian material, perlakuan panas, lapisan pelindung, toleransi umum, dan kuantitas pada gambar serta daftar bahan. Bab ini menetapkan informasi yang dicantumkan, bukan memilih material atau proses produksi.</p>

<details>
<summary><h3>A. Penulisan Spesifikasi Material</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas identitas material yang lengkap dan dapat ditelusuri.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencatat standar, nomor atau kelas material, dan kondisi pemasok untuk tiap komponen.</p>
<h4>Poin bahasan</h4><p>Urutan standar dan mutu; penamaan JIS, DIN/EN, ASTM, ISO; bentuk produk, kondisi pengiriman, dan sertifikat.</p>
<h4>Definisi &amp; notasi</h4><p>Mutu material ialah identitas standar, bukan nama dagang. Tulis standar dan edisi/tahun bila perlu, nomor atau kelas, kondisi, serta bentuk produk. Satuan sifat dan ukuran mengikuti standar, misalnya MPa dan mm.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan pola “standar: mutu/kelas; kondisi; bentuk produk” dan verifikasi terhadap standar serta spesifikasi pembelian. Jangan menganggap mutu JIS, DIN/EN, ASTM, atau ISO setara tanpa persetujuan rekayasa terdokumentasi.</p>
<h4>Contoh &amp; latihan</h4><p>“ASTM A36; pelat; kondisi sesuai spesifikasi pembelian” belum menetapkan ketebalan. Latihan: catat standar, mutu, diameter, kondisi, dan dokumen inspeksi untuk batang baja.</p>
<h4>Batas Cakupan</h4><p>Tidak menetapkan komposisi kimia atau tabel kesetaraan. Pemilihan material dan substitusi mengikuti perancangan, pembelian, dan standar berlaku.</p>
<h4>Keterkaitan</h4><p>Catatan menghubungkan gambar detail, daftar bahan, dan pengadaan; identitas komponen mengikuti dokumentasi produk dan gambar teknik.</p>
<h4>Kesalahan umum</h4><p>Menulis “baja tahan karat” tanpa mutu atau standar. Cantumkan identitas standar lengkap dan periksa kesesuaiannya dengan spesifikasi pembelian.</p>
<p><strong>Sumber:</strong> ISO 10209 (2022); G. Takeshi Sato &amp; N. Sugiarto Hartanto (2003)</p>
</details>

<details>
<summary><h3>B. Spesifikasi Perlakuan Panas dan Kekerasan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas pencatatan kekerasan dan kedalaman pengerasan yang dapat diperiksa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencatat proses, rentang kekerasan, lokasi pemeriksaan, dan kedalaman pengerasan bila disyaratkan.</p>
<h4>Poin bahasan</h4><p>Notasi HRC dan HV; rentang dan lokasi ukur; kedalaman pengerasan efektif serta verifikasinya.</p>
<h4>Definisi &amp; notasi</h4><p>HRC ialah skala Rockwell C; HV ialah kekerasan Vickers pada gaya uji tertentu. Keduanya tidak dipertukarkan tanpa konversi disetujui. Nyatakan kedalaman dalam mm beserta kriteria ukur dan penerimaan.</p>
<h4>Rumus &amp; prosedur</h4><p>Nyatakan proses, area, rentang, kedalaman, dan pemeriksaan, misalnya “induksi pada area bertanda, 50-55 HRC, kedalaman efektif 1,0-1,5 mm, verifikasi sesuai prosedur inspeksi”. Tetapkan kriteria efektif dan lokasi uji yang tidak merusak fungsi.</p>
<h4>Contoh &amp; latihan</h4><p>Poros berdiameter 20 mm: 50-55 HRC pada jurnal dan kedalaman efektif 1,0-1,5 mm; penerimaan memerlukan hasil sesuai rentang dan kriteria. Latihan: catat pengerasan hanya pada permukaan gigi roda gigi.</p>
<h4>Batas Cakupan</h4><p>Tidak menetapkan suhu, waktu tahan, media pendingin, atau konversi pasti skala kekerasan. Parameter dan kriteria uji mengikuti spesifikasi proses serta standar pengujian.</p>
<h4>Keterkaitan</h4><p>Selaraskan perlakuan panas dengan material, geometri, toleransi akhir, dan urutan pemesinan; tautkan informasi pada gambar dan daftar bahan.</p>
<h4>Kesalahan umum</h4><p>Mencantumkan HRC tanpa lokasi ukur atau kedalaman. Tandai area perlakuan dan nyatakan kriteria inspeksi.</p>
<p><strong>Sumber:</strong> R. G. Budynas &amp; J. K. Nisbett (2020); G. Takeshi Sato &amp; N. Sugiarto Hartanto (2003)</p>
</details>

<details>
<summary><h3>C. Lapisan Permukaan Pelindung Korosi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas spesifikasi lapisan, perlindungan, dan batas area pelapisan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencatat jenis atau spesifikasi proses, area, ketebalan bila ditentukan, dan penerimaan lapisan.</p>
<h4>Poin bahasan</h4><p>Lingkungan kerja dan tujuan korosi; jenis, ketebalan atau kelas lapisan; area dilapisi, dikecualikan, atau ditutup.</p>
<h4>Definisi &amp; notasi</h4><p>Lapisan ditentukan menurut material dasar, proses, dan kinerja. Nyatakan ketebalan dalam µm atau mm, metode ukur sesuai spesifikasi, serta batas area yang jelas pada gambar.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis “jenis lapisan; standar atau spesifikasi; ketebalan/kelas; area; inspeksi” dan rujuk dokumen terkendali. Nyatakan apakah ukuran berlaku sebelum atau sesudah pelapisan, dengan memperhitungkan dimensi dan pasangan komponen.</p>
<h4>Contoh &amp; latihan</h4><p>Lapisan nominal 10 µm pada diameter luar menambah diameter sekitar 0,020 mm bila merata pada dua sisi: perubahan diameter = 2 × ketebalan. Latihan: tandai dudukan bantalan bebas lapisan dan cara melindunginya.</p>
<h4>Batas Cakupan</h4><p>Tidak memilih proses atau menetapkan ketahanan korosi bagi lingkungan yang belum ditentukan. Kualifikasi, keselamatan, dan pengujian mengikuti spesifikasi teknis.</p>
<h4>Keterkaitan</h4><p>Lapisan terkait material dasar, dimensi akhir, toleransi, dan perakitan. Notasi, garis, dan tata letak menyampaikan area tanpa mengaburkan geometri.</p>
<h4>Kesalahan umum</h4><p>Menetapkan lapisan tanpa mengecualikan permukaan kontak presisi. Tandai area berlapis dan area bebas lapisan.</p>
<p><strong>Sumber:</strong> ISO 128-20 (1996) / ISO 128-50 (2001); G. Takeshi Sato &amp; N. Sugiarto Hartanto (2003)</p>
</details>

<details>
<summary><h3>D. Toleransi Umum dan Toleransi Ukuran</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas toleransi umum tanpa menggantikan toleransi khusus fitur kritis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyatakan kelas, standar, dan dimensi yang dikecualikan dari aturan toleransi gambar.</p>
<h4>Poin bahasan</h4><p>Kelas ISO 2768-1; hubungan toleransi umum dan khusus; batas dan suaian ISO 286-1.</p>
<h4>Definisi &amp; notasi</h4><p>Toleransi ialah selisih yang diizinkan dari ukuran atau geometri nominal; ukuran linear umumnya dalam mm. ISO 2768-1 mencakup dimensi linear dan sudut tanpa toleransi individual; ISO 286-1 menyediakan kode batas dan suaian.</p>
<h4>Rumus &amp; prosedur</h4><p>Nyatakan acuan, misalnya “ISO 2768-1, kelas m”; tentukan nilai tabel menurut rentang nominal dan jenis dimensi. Gunakan kode seperti H7/g6 hanya setelah sistem dasar, ukuran nominal, dan fungsi ditetapkan menurut ISO 286-1.</p>
<h4>Contoh &amp; latihan</h4><p>30 mm ±0,10 mm memberi batas 29,90-30,10 mm; ini contoh toleransi langsung, bukan nilai tabel ISO. Latihan: pilih kelas sesuai kebijakan desain dan identifikasi tiga fitur bertoleransi individual.</p>
<h4>Batas Cakupan</h4><p>Tidak menetapkan kelas terbaik untuk semua proses atau menghitung toleransi geometrik. Nilai tabel, kemampuan proses, dan tumpukan toleransi ditinjau perancang menurut standar.</p>
<h4>Keterkaitan</h4><p>Selaraskan toleransi dengan pasangan, proses, perlakuan panas, dan perubahan akibat lapisan. Letakkan catatan umum pada gambar dan toleransi khusus dekat ukuran fitur kritis.</p>
<h4>Kesalahan umum</h4><p>Mencantumkan kelas ISO 2768 tanpa memeriksa dimensi bertoleransi khusus. Nyatakan cakupan aturan umum dan kecualikan ukuran individual.</p>
<p><strong>Sumber:</strong> ISO 2768-1 (1989); ISO 286-1 (2010)</p>
</details>

<details>
<summary><h3>E. Kuantitas Pembuatan dan Daftar Bahan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membedakan kuantitas per rakitan dari kuantitas produksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyelaraskan kuantitas antara gambar perakitan, balon referensi, dan daftar bahan.</p>
<h4>Poin bahasan</h4><p>Kolom kuantitas dan satuan; hubungan balon dengan baris komponen; pemisahan kebutuhan per rakitan, pesanan, dan produksi.</p>
<h4>Definisi &amp; notasi</h4><p>Kuantitas ialah jumlah komponen per satu rakitan pada struktur produk; satuannya, misalnya buah, ditetapkan. Daftar bahan memuat referensi, kuantitas, satuan, nama dan nomor komponen, data teknis, serta keterangan.</p>
<h4>Rumus &amp; prosedur</h4><p>Kebutuhan produksi = jumlah unit rakitan × kuantitas komponen per rakitan; nyatakan cadangan terpisah bila ada. Isi daftar bahan, tautkan balon, dan kendalikan identitas dokumen serta revisi pada blok judul.</p>
<h4>Contoh &amp; latihan</h4><p>12 rakitan × 4 baut = 48 baut sebelum cadangan. Latihan: periksa daftar bahan dengan dua subrakitan dan tandai kuantitas yang dihitung berjenjang.</p>
<h4>Batas Cakupan</h4><p>Tidak menentukan lot, persediaan, cadangan, atau strategi pengadaan; hal tersebut mengikuti perencanaan manufaktur dan rantai pasok.</p>
<h4>Keterkaitan</h4><p>Selaraskan daftar bahan dengan gambar perakitan, nomor komponen, revisi, dan balon. Format lembar menyampaikan informasi; tinjau dampak perubahan desain pada kuantitas dan daftar bahan.</p>
<h4>Kesalahan umum</h4><p>Mengisi jumlah produksi pada kolom kuantitas per rakitan. Labeli kolom dengan jelas dan hitung kebutuhan produksi terpisah.</p>
<p><strong>Sumber:</strong> ISO 7573 (2008); ISO 6433 (2012)</p>
</details>

</details>

<details>
<summary><h2>Bab 8: Gambar Sub-Rakitan (Sub-Assembly) dan Dekomposisi Modul</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemecahan rakitan kompleks menjadi modul yang dapat dirakit, diperiksa, dan didokumentasikan secara jelas. Cakupan meliputi sub-rakitan mandiri, matched set, BOM bertingkat, serta penghitungan kebutuhan komponen, bukan perancangan rinci setiap komponen.</p>

<details>
<summary><h3>A. Kriteria Dekomposisi Rakitan Kompleks</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan dasar teknis untuk memilih batas modul yang memudahkan pembuatan dan pengendalian rakitan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghasilkan peta modul dengan batas antarmuka, urutan perakitan, dan tanggung jawab pemeriksaan yang terdokumentasi.</p>
<h4>Poin bahasan</h4><p>Fungsi dan antarmuka modul; kemudahan akses, perakitan, serta pengujian; pengaruh proses produksi, pengadaan, dan pemeliharaan.</p>
<h4>Definisi &amp; notasi</h4><p>Modul adalah kelompok komponen yang menjalankan fungsi terbatas dalam rakitan; antarmuka adalah batas sambungan antarmodul. Nyatakan ukuran panjang dalam mm, massa dalam kg, dan torsi dalam N·m.</p>
<h4>Rumus &amp; prosedur</h4><p>Petakan aliran fungsi, sambungan, dan urutan kerja; tempatkan batas modul pada antarmuka yang dapat diidentifikasi dan diperiksa. Untuk sambungan berpasangan, tetapkan dimensi, toleransi, dan kondisi pas sesuai kebutuhan, dengan mengacu pada ISO 2768-1 (1989) dan ISO 286-1 (2010).</p>
<h4>Contoh &amp; latihan</h4><p>Unit pompa berisi motor, kopling, dan rumah pompa: pisahkan motor sebagai modul jika sambungan flens dan kopling dapat dirakit serta diuji tanpa membongkar rumah pompa. Latihan: usulkan dua batas modul untuk unit reduksi dan sebutkan alasan teknisnya.</p>
<h4>Batas Cakupan</h4><p>Penetapan batas modul dibahas di sini; perhitungan kekuatan sambungan, pemilihan material, dan desain komponen diserahkan ke bab desain elemen mesin terkait.</p>
<h4>Keterkaitan</h4><p>Menjadi prasyarat bagi penentuan gambar sub-rakitan pada Subbab B dan struktur BOM pada Subbab D.</p>
<h4>Kesalahan umum</h4><p>Memisahkan komponen hanya berdasarkan bentuk tanpa memeriksa akses perakitan; cegah dengan meninjau urutan kerja dan kebutuhan alat pada setiap antarmuka.</p>
<p><strong>Sumber:</strong> ASME Y14.24 (2020); Budynas &amp; Nisbett (2020)</p>
</details>

<details>
<summary><h3>B. Sub-Rakitan Mandiri dan Gambar Pendukung</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan kapan sub-rakitan dapat dikelola sebagai unit mandiri dan bagaimana informasinya ditampilkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun satu gambar sub-rakitan yang menunjukkan komponen, hubungan rakit, dan informasi identifikasi secara konsisten.</p>
<h4>Poin bahasan</h4><p>Kriteria kemandirian modul; pemilihan gambar rakitan, terurai, instalasi, atau las; balon, garis penunjuk, dan identitas dokumen.</p>
<h4>Definisi &amp; notasi</h4><p>Sub-rakitan mandiri dapat dirakit dan ditangani sebagai unit sebelum dipasang ke rakitan induk. Referensi komponen ditunjukkan dengan balon bernomor dan garis penunjuk yang berakhir pada komponen terkait.</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih jenis gambar sesuai tujuan, lalu cocokkan setiap balon dengan part reference dalam daftar komponen; gunakan ISO 6433 (2012) untuk referensi komponen dan ISO 5457 (1999) untuk ukuran serta tata letak lembar. Isi blok judul dan indeks revisi mengikuti ISO 7200 (2004), serta hindari huruf I dan O pada penandaan revisi.</p>
<h4>Contoh &amp; latihan</h4><p>Sub-rakitan dudukan bantalan terdiri atas 1 rumah, 2 bantalan, dan 4 baut; gambar rakitan menampilkan seluruhnya dengan balon 1 sampai 3 dan jumlah yang sesuai pada daftar komponen. Latihan: tentukan jenis gambar yang tepat untuk menjelaskan urutan pemasangan kopling.</p>
<h4>Batas Cakupan</h4><p>Subbab ini mengatur penyajian dan identifikasi sub-rakitan; detail ukuran manufaktur setiap komponen menjadi isi gambar detail tersendiri.</p>
<h4>Keterkaitan</h4><p>Menggunakan batas modul dari Subbab A dan menyediakan identitas komponen bagi BOM pada Subbab D.</p>
<h4>Kesalahan umum</h4><p>Balon pada gambar tidak cocok dengan daftar komponen; cegah dengan pemeriksaan silang setiap nomor referensi sebelum penerbitan.</p>
<p><strong>Sumber:</strong> ISO 6433 (2012); ISO 7200 (2004)</p>
</details>

<details>
<summary><h3>C. Sub-Rakitan Terikat (Matched Set)</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membedakan kelompok yang harus dipertahankan sebagai pasangan atau set dari sub-rakitan yang dapat dipertukarkan bebas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengidentifikasi matched set pada gambar dan BOM agar pasangan yang telah disesuaikan tidak tertukar saat produksi atau servis.</p>
<h4>Poin bahasan</h4><p>Alasan teknis pengelompokan; penandaan pasangan dan identitas bersama; pengendalian penggantian serta ketertelusuran.</p>
<h4>Definisi &amp; notasi</h4><p>Matched set adalah dua atau lebih komponen yang dipilih, disetel, atau dikerjakan bersama sehingga identitas dan hubungannya perlu dipertahankan. Nyatakan kuantitas dalam buah atau set, dengan tanda pasangan yang konsisten pada gambar dan daftar.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika komponen A dan B disetel bersama, beri identitas pasangan yang sama dan catat sebagai set atau item terkait sesuai kebijakan dokumentasi; jangan menyiratkan bahwa unit terpisah dapat saling dipertukarkan. Tampilkan balon dan keterangan yang dapat ditelusuri menurut ISO 6433 (2012), serta jelaskan istilah teknis secara konsisten dengan ISO 10209 (2022).</p>
<h4>Contoh &amp; latihan</h4><p>Dua roda gigi yang disetel sebagai pasangan diberi tanda M07; jika satu set terdiri atas satu roda gigi penggerak dan satu roda gigi tergerak, kebutuhan 3 set berarti 3 buah masing-masing dan 6 buah total. Latihan: tulis catatan BOM untuk dua komponen yang harus diganti sebagai satu pasangan.</p>
<h4>Batas Cakupan</h4><p>Pengendalian identitas dan dokumentasi pasangan dibahas di sini; metode pengukuran, penyetelan, dan kriteria penerimaan rinci diserahkan ke prosedur inspeksi terkait.</p>
<h4>Keterkaitan</h4><p>Berangkat dari aturan identifikasi pada Subbab B dan memengaruhi kuantitas efektif serta catatan item pada Subbab D.</p>
<h4>Kesalahan umum</h4><p>Mencantumkan komponen pasangan sebagai item bebas tanpa catatan keterikatan; cegah dengan memberi tanda set dan aturan penggantian secara eksplisit.</p>
<p><strong>Sumber:</strong> ISO 7573 (2008); Sato &amp; Hartanto (2003)</p>
</details>

<details>
<summary><h3>D. Penomoran Bertingkat dan Struktur BOM</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengatur hubungan hierarkis antara rakitan induk, sub-rakitan, dan komponen dalam BOM berindeks.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun indented BOM yang menunjukkan tingkat struktur dan menyediakan kolom identifikasi serta kuantitas yang dapat diperiksa.</p>
<h4>Poin bahasan</h4><p>Tingkat induk dan anak; nomor item serta part reference; kolom nama, nomor komponen, satuan, data teknis, dan keterangan.</p>
<h4>Definisi &amp; notasi</h4><p>Indented BOM adalah daftar komponen yang menampilkan hierarki melalui inden; tingkat 0 adalah rakitan induk, tingkat 1 sub-rakitan langsung, dan tingkat berikutnya turunannya. Jumlah dinyatakan per satu unit induk, dengan satuan yang konsisten.</p>
<h4>Rumus &amp; prosedur</h4><p>Susun tiap sub-rakitan di atas komponen turunannya dan cantumkan part reference, quantity, unit, part name, part number, technical data, serta remarks sesuai ISO 7573 (2008). Terapkan nomor item yang unik dalam konteks dokumen, lalu cocokkan dengan balon pada gambar menurut ISO 6433 (2012).</p>
<h4>Contoh &amp; latihan</h4><p>Rakitan R memuat 2 modul M; tiap M memuat 3 baut B. BOM bertingkat mencatat M sebanyak 2 per R dan B sebanyak 3 per M, sehingga kebutuhan B per R adalah 2 × 3 = 6 buah. Latihan: buat struktur bertingkat untuk satu rakitan yang berisi 2 modul, masing-masing dengan 4 pin.</p>
<h4>Batas Cakupan</h4><p>Subbab ini menetapkan struktur daftar dan penomoran; pengelolaan basis data PLM atau aturan nomor komponen perusahaan dibahas dalam prosedur dokumentasi organisasi.</p>
<h4>Keterkaitan</h4><p>Menggabungkan identifikasi gambar pada Subbab B dan penandaan matched set pada Subbab C, lalu menjadi dasar perhitungan Subbab E.</p>
<h4>Kesalahan umum</h4><p>Menganggap kuantitas komponen pada satu sub-rakitan sebagai kuantitas total rakitan induk; cegah dengan mempertahankan tingkat BOM dan menghitung faktor pengali.</p>
<p><strong>Sumber:</strong> ISO 7573 (2008); ISO 10209 (2022)</p>
</details>

<details>
<summary><h3>E. Perhitungan Total Kebutuhan Komponen</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengubah kuantitas pada setiap tingkat BOM menjadi kebutuhan total untuk jumlah produk yang direncanakan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung kebutuhan bruto setiap komponen berdasarkan jumlah produk, kuantitas per induk, dan jumlah modul pada seluruh jalur BOM.</p>
<h4>Poin bahasan</h4><p>Perkalian kuantitas sepanjang hierarki; penjumlahan kebutuhan dari beberapa jalur; pembulatan untuk komponen yang dibeli dalam kemasan atau set.</p>
<h4>Definisi &amp; notasi</h4><p>N adalah jumlah rakitan akhir, qᵢ adalah kuantitas item pada hubungan induk-anak ke-i, dan Q adalah kebutuhan total komponen dalam buah atau satuan BOM. Pisahkan kebutuhan bruto dari stok tersedia dan faktor susut.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk satu jalur BOM, Q = N × ∏qᵢ; jika komponen muncul pada beberapa jalur, jumlahkan seluruh hasil jalur. Hitung dari tingkat induk ke komponen, pertahankan satuan, lalu terapkan kebijakan susut atau pembelian secara terpisah dan nyatakan pembulatan ke atas jika diperlukan.</p>
<h4>Contoh &amp; latihan</h4><p>Pesanan 12 rakitan, masing-masing memuat 2 modul dan tiap modul memakai 3 baut: Q baut = 12 × 2 × 3 = 72 buah; jika stok layak pakai 10 buah, kekurangan pengadaan 62 buah sebelum memperhitungkan susut. Latihan: hitung kebutuhan 20 rakitan yang masing-masing memakai 2 modul dengan 4 pin per modul.</p>
<h4>Batas Cakupan</h4><p>Perhitungan ini mencakup kebutuhan kuantitas teknis; perencanaan kapasitas, waktu pengadaan, biaya, dan optimasi persediaan diserahkan ke bidang produksi atau logistik.</p>
<h4>Keterkaitan</h4><p>Menggunakan kuantitas dan hierarki BOM pada Subbab D, serta catatan set pada Subbab C untuk mencegah pemisahan pasangan.</p>
<h4>Kesalahan umum</h4><p>Mengalikan kuantitas hanya pada tingkat teratas dan mengabaikan pengulangan modul; cegah dengan menelusuri setiap jalur hingga komponen akhir serta memeriksa satuan.</p>
<p><strong>Sumber:</strong> ISO 7573 (2008); Budynas &amp; Nisbett (2020)</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Gambar Ledakan (Exploded View) dan Penanda Urutan Perakitan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas gambar ledakan isometrik atau aksonometrik untuk menjelaskan hubungan komponen dan urutan perakitan manual. Cakupan meliputi lintasan ledakan, panah pemasangan, nomor balon, dan daftar bahan, bukan perhitungan kekuatan atau pemilihan proses produksi.</p>

<details>
<summary><h3>A. Fungsi dan Susunan Informasi Gambar Ledakan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan fungsi gambar ledakan dan informasi minimum bagi perakit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta mampu menyusun gambar yang memperlihatkan komponen, hubungan posisi, dan rujukan daftar bahan secara konsisten.</p>
<h4>Poin bahasan</h4><p>Perbedaan gambar rakitan dan gambar ledakan; pemilihan pandangan; hubungan nomor balon dengan daftar bahan.</p>
<h4>Definisi &amp; notasi</h4><p>Gambar ledakan memisahkan komponen secara grafis mengikuti arah pelepasan atau pemasangan. Jarak pisah bukan ukuran produksi. Nomor balon adalah referensi komponen, bukan ukuran; kuantitas dicatat dalam unit pada daftar bahan.</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih jenis gambar dan orientasi yang memperlihatkan sambungan serta urutan komponen. Susun daftar bahan berisi referensi, kuantitas, unit, nama dan nomor komponen, data teknis, serta keterangan menurut ISO 7573 (2008); istilah gambar merujuk ISO 10209 (2022).</p>
<h4>Contoh &amp; latihan</h4><p>Pompa memiliki rumah 1 unit, poros 1 unit, dua bantalan, dan tutup 1 unit. Daftar bahan memuat empat baris dengan kuantitas 1, 1, 2, dan 1. Latihan: pilih pandangan utama yang memisahkan keempat jenis komponen dengan jelas.</p>
<h4>Batas Cakupan</h4><p>Pemodelan CAD dan toleransi komponen dibahas pada bab pemodelan dan gambar detail.</p>
<h4>Keterkaitan</h4><p>Subbab ini mendasari proyeksi pada Subbab B dan penomoran pada Subbab D, serta menggunakan daftar bahan dari bab BOM.</p>
<h4>Kesalahan umum</h4><p>Jangan menganggap gambar ledakan sebagai gambar berdimensi produksi. Tandai sebagai panduan rakit dan rujuk gambar detail untuk ukuran.</p>
<p><strong>Sumber:</strong> ISO 7573 (2008); ASME Y14.24 (2020)</p>
</details>

<details>
<summary><h3>B. Proyeksi Isometrik dan Aksonometrik untuk Perakitan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas orientasi proyeksi agar bentuk dan hubungan komponen mudah ditafsirkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta mampu memilih satu pandangan aksonometrik yang menampilkan permukaan dan sambungan penting tanpa menutupi komponen utama.</p>
<h4>Poin bahasan</h4><p>Orientasi sumbu dan bidang; jarak pisah; komponen simetris dan tersembunyi.</p>
<h4>Definisi &amp; notasi</h4><p>Proyeksi aksonometrik menyajikan beberapa arah benda dalam satu pandangan. Isometrik ialah susunan aksonometrik dengan skala proyeksi sama pada tiga sumbu. Sudut sumbu mengikuti konvensi proyeksi, bukan sudut nyata komponen.</p>
<h4>Rumus &amp; prosedur</h4><p>Pada isometrik ideal, sumbu benda berjarak 120° pada bidang gambar dan faktor pemendekan ketiganya sama. Nyatakan secara konsisten skala isometrik atau proyeksi isometrik konvensional. Pilih arah pandang yang memperlihatkan bidang pemasangan, gunakan konvensi garis ISO 128-20 (1996), dan tata lembar menurut ISO 5457 (1999).</p>
<h4>Contoh &amp; latihan</h4><p>Balok 60 mm × 40 mm × 30 mm digambar dalam isometrik konvensional dengan panjang tepi pada skala 1:1. Ukuran nyata tetap dicantumkan pada gambar detail, bukan diukur dari tampilan. Latihan: pilih orientasi yang memperlihatkan lubang baut pada dua sisi tanpa menyamarkan tutup.</p>
<h4>Batas Cakupan</h4><p>Proyeksi ortogonal lengkap dan pemodelan permukaan dibahas pada bab gambar teknik dasar dan CAD.</p>
<h4>Keterkaitan</h4><p>Orientasi menjadi dasar lintasan pada Subbab C dan penempatan balon pada Subbab D.</p>
<h4>Kesalahan umum</h4><p>Komponen dapat bertumpuk akibat sudut pandang yang buruk. Buat sketsa susunan dan periksa keterlihatan setiap komponen sebelum finalisasi.</p>
<p><strong>Sumber:</strong> ISO 128-20 (1996); Sato &amp; Hartanto (2003)</p>
</details>

<details>
<summary><h3>C. Garis Sumbu Lintasan Ledakan dan Jarak Pisah</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menunjukkan arah pemisahan komponen agar tidak tertukar dengan garis benda atau ukuran.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta mampu menggambar lintasan yang menghubungkan posisi terpasang dan terpisah secara logis.</p>
<h4>Poin bahasan</h4><p>Arah lintasan sepanjang sumbu rakitan; garis bantu tipis; jarak pisah yang terbaca.</p>
<h4>Definisi &amp; notasi</h4><p>Lintasan ledakan menunjukkan arah komponen dipisahkan atau dipasang. Garis sumbu lintasan mengarahkan pembaca sepanjang jalur. Jarak pisah bukan toleransi atau celah kerja dan tidak diberi satuan, kecuali merupakan dimensi desain.</p>
<h4>Rumus &amp; prosedur</h4><p>Identifikasi sumbu rakitan, urutkan komponen dari posisi terpasang ke arah pelepasan, lalu tarik lintasan tanpa menutupi kontur. Terapkan jenis dan ketebalan garis ISO 128-20 (1996); bedakan jelas dari garis benda dan garis ukuran.</p>
<h4>Contoh &amp; latihan</h4><p>Tutup, gasket, dan rumah berada pada satu sumbu. Tampilkan tutup bergeser 25 mm dan gasket 15 mm sepanjang arah pelepasan sebagai jarak grafis, bukan spesifikasi celah. Latihan: gambar lintasan poros dan dua bantalan dengan arah keluar berlawanan.</p>
<h4>Batas Cakupan</h4><p>Jarak bebas operasional, kelonggaran, dan urutan pelepasan untuk servis bergantung pada desain serta instruksi pemeliharaan.</p>
<h4>Keterkaitan</h4><p>Lintasan mendukung panah pada Subbab E dan harus selaras dengan proyeksi Subbab B.</p>
<h4>Kesalahan umum</h4><p>Garis lintasan dapat disangka sumbu benda atau garis ukuran. Bedakan jenis garis dan tambahkan legenda bila diperlukan.</p>
<p><strong>Sumber:</strong> ISO 128-20 (1996); ISO 10209 (2022)</p>
</details>

<details>
<summary><h3>D. Nomor Balon dan Hubungannya dengan Daftar Bahan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengatur identifikasi komponen melalui balon dan pencocokannya dengan daftar bahan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta mampu memberi balon pada seluruh komponen dan mencocokkannya dengan daftar bahan.</p>
<h4>Poin bahasan</h4><p>Referensi komponen; garis penunjuk dan titik sentuh; konsistensi nomor, kuantitas, serta nama komponen dalam BOM.</p>
<h4>Definisi &amp; notasi</h4><p>Balon berisi referensi komponen dan dihubungkan ke komponen dengan garis penunjuk atau leader line. Satu nomor dapat merujuk sejumlah komponen identik; kuantitas dicatat pada daftar bahan. Nomor referensi bukan nomor komponen.</p>
<h4>Rumus &amp; prosedur</h4><p>Inventarisasi komponen, tetapkan referensi unik sesuai skema dokumen, lalu hubungkan balon ke kontur yang jelas. Terapkan referensi dan leader line ISO 6433 (2012); periksa part reference, quantity, unit, part name, part number, technical data, dan remarks menurut ISO 7573 (2008).</p>
<h4>Contoh &amp; latihan</h4><p>Dua bantalan identik memakai balon referensi 3 dan satu baris BOM dengan kuantitas 2 unit. Tutup memakai referensi 4 dan kuantitas 1 unit. Latihan: audit rakitan lima komponen dan temukan balon tanpa baris BOM.</p>
<h4>Batas Cakupan</h4><p>Strategi pengodean perusahaan dan basis data komponen mengikuti prosedur pengendalian dokumen organisasi.</p>
<h4>Keterkaitan</h4><p>Balon menghubungkan urutan langkah Subbab F dengan daftar bahan Subbab A.</p>
<h4>Kesalahan umum</h4><p>Hindari balon yang menunjuk batas beberapa komponen. Akhiri leader line pada sasaran yang jelas dan periksa silang BOM.</p>
<p><strong>Sumber:</strong> ISO 6433 (2012); ISO 7573 (2008)</p>
</details>

<details>
<summary><h3>E. Panah Arah Pemasangan dan Keterbacaan Grafis</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas panah untuk memperjelas arah gerak dan orientasi komponen saat dirakit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta mampu menambahkan panah pemasangan tanpa konflik dengan balon, lintasan, atau garis ukuran.</p>
<h4>Poin bahasan</h4><p>Arah gerak menuju posisi duduk; orientasi dan permukaan kontak; pembedaan panah instruksi dari simbol ukuran serta garis penunjuk.</p>
<h4>Definisi &amp; notasi</h4><p>Panah pemasangan menunjukkan gerak komponen menuju posisi rakit. Panah tidak menyatakan gaya, kecepatan, atau toleransi. Satuan SI dicantumkan hanya pada ukuran yang ditetapkan, seperti panjang atau diameter dalam milimeter.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan permukaan kontak dan arah gerak; arahkan panah menuju posisi akhir dan pastikan sasaran jelas. Bedakan panah instruksi dari ujung panah garis ukuran menurut ISO 128-20 (1996) dan ISO 128-50 (2001). Tata informasi gambar menurut ISO 7200 (2004).</p>
<h4>Contoh &amp; latihan</h4><p>Poros dimasukkan ke bantalan sepanjang sumbu X; panah mengarah menuju bantalan. Catatan panjang lintasan 40 mm digunakan hanya jika relevan untuk instruksi. Latihan: tandai arah pemasangan gasket dan tutup pompa tanpa melintasi balon.</p>
<h4>Batas Cakupan</h4><p>Gaya tekan, urutan pengencangan, dan nilai torsi memerlukan spesifikasi proses serta perhitungan rekayasa tersendiri.</p>
<h4>Keterkaitan</h4><p>Panah memperjelas lintasan Subbab C dan mengikuti urutan balon serta langkah Subbab F.</p>
<h4>Kesalahan umum</h4><p>Panah yang menjauhi posisi pemasangan menyesatkan. Tinjau gerak dari posisi terpisah menuju posisi akhir.</p>
<p><strong>Sumber:</strong> ISO 128-50 (2001); ISO 7200 (2004)</p>
</details>

<details>
<summary><h3>F. Pengurutan Langkah Perakitan dan Pengendalian Dokumen</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menggabungkan gambar ledakan, panah, dan balon menjadi urutan kerja manual yang dapat diverifikasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta mampu menyusun langkah perakitan bernomor yang cocok dengan balon dan revisi dokumen.</p>
<h4>Poin bahasan</h4><p>Urutan berdasarkan ketergantungan pemasangan; langkah bernomor dan referensi balon; identitas lembar serta revisi.</p>
<h4>Definisi &amp; notasi</h4><p>Langkah perakitan ialah tindakan berurutan untuk memasang komponen. Nomor balon mengidentifikasi komponen pada gambar dan BOM. Indeks revisi menunjukkan perubahan dokumen, bukan urutan perakitan; huruf I dan O dihindari menurut konvensi ISO 7200 (2004).</p>
<h4>Rumus &amp; prosedur</h4><p>Susun urutan dari komponen dasar ke penutup. Periksa referensi balon, akses pemasangan, dan arah panah. Lengkapi identitas serta revisi pada blok judul menurut ISO 7200 (2004), ukuran lembar menurut ISO 5457 (1999), dan jenis gambar menurut ASME Y14.24 (2020).</p>
<h4>Contoh &amp; latihan</h4><p>Urutan pompa: langkah 1 pasang dua bantalan, balon 3; langkah 2 masukkan poros, balon 2; langkah 3 pasang gasket dan tutup, balon 4 dan 5. Latihan: susun ulang langkah jika tutup menghalangi pemasangan poros dan jelaskan perubahan.</p>
<h4>Batas Cakupan</h4><p>Pengelasan, kendali mutu, toleransi pas, dan kelonggaran dirujuk ke gambar proses serta bab toleransi.</p>
<h4>Keterkaitan</h4><p>Subbab ini merangkum Subbab A sampai E dan menjadi masukan bagi instruksi kerja, gambar instalasi, serta pengendalian revisi.</p>
<h4>Kesalahan umum</h4><p>Urutan dapat bertentangan dengan akses fisik. Simulasikan pada model atau prototipe dan cocokkan tiap tindakan dengan balon.</p>
<p><strong>Sumber:</strong> ASME Y14.24 (2020); ISO 7200 (2004)</p>
</details>
</details>

<details><summary><h2>Bab 10: Verifikasi Kesesuaian Ukuran Antarmuka Antar-Komponen Berpasangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemeriksaan manual kesesuaian ukuran pasangan komponen melalui toleransi suaian, tumpukan toleransi satu dimensi, ulir metrik, dan alur pasak. Cakupan terbatas pada verifikasi informasi gambar, bukan perancangan ulang, analisis tegangan, atau pengukuran laboratorium terperinci.</p>

<details><summary><h3>A. Menyiapkan Data Verifikasi dari Gambar Detail dan Gambar Perakitan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan pengumpulan dan penautan data ukuran pasangan komponen sebelum perhitungan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuat lembar data berisi pasangan komponen, ukuran nominal, toleransi, satuan, dan sumber gambar.</p>
<h4>Poin bahasan</h4><p>Identifikasi antarmuka pada gambar perakitan; telusuri nomor komponen ke gambar detail dan daftar bahan; periksa satuan, toleransi, serta revisi.</p>
<h4>Definisi &amp; notasi</h4><p>Antarmuka ialah permukaan atau fitur berpasangan. Gambar detail menjelaskan satu komponen, sedangkan gambar perakitan menunjukkan hubungannya. Catat ukuran dalam milimeter (mm), nomor komponen, dan indeks revisi pada blok judul.</p>
<h4>Rumus &amp; prosedur</h4><p>Cocokkan balon komponen menurut ISO 6433 (2012) dengan daftar bahan menurut ISO 7573 (2008). Periksa identitas dokumen dan revisi menurut ISO 7200 (2004). Catat ukuran antarmuka beserta toleransinya; jangan mengganti toleransi eksplisit dengan toleransi umum ISO 2768-1 (1989).</p>
<h4>Contoh &amp; latihan</h4><p>Balon 12 menunjuk poros PN-104 revisi C; daftar bahan mencatat kuantitas 1 dan gambar detail PN-104 revisi C memberi diameter 20 mm. Latihan: telusuri balon lubang pasangan, lalu catat ukuran dan revisi sumbernya.</p>
<h4>Batas Cakupan</h4><p>Subbab ini menyiapkan data dan keterlacakan dokumen, bukan menilai kelayakan suaian atau kekuatan sambungan.</p>
<h4>Keterkaitan</h4><p>Data menjadi masukan pemeriksaan suaian poros-lubang pada Subbab B dan tumpukan toleransi pada Subbab C.</p>
<h4>Kesalahan umum</h4><p>Memakai ukuran dari revisi lama. Cegah dengan mencocokkan nomor dokumen dan indeks revisi pada blok judul sebelum menghitung.</p>
<p><strong>Sumber:</strong> ISO 6433 (2012); ISO 7573 (2008)</p></details>

<details><summary><h3>B. Memeriksa Suaian Poros-Lubang Menurut ISO 286</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menentukan celah atau interferensi manual dari batas ukuran poros dan lubang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan rentang celah atau interferensi dan mengklasifikasikan suaian sebagai longgar, transisi, atau sesak.</p>
<h4>Poin bahasan</h4><p>Menentukan batas ukuran dari deviasi atas dan bawah; menghitung celah maksimum dan minimum; memilih kelas toleransi menurut fungsi sambungan.</p>
<h4>Definisi &amp; notasi</h4><p>Batas lubang ialah Dmaks dan Dmin, sedangkan batas poros ialah dmaks dan dmin. Celah C = D - d dalam mm; C positif menunjukkan celah, C negatif interferensi.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan sistem kode, prinsip batas, dan suaian ISO 286-1 (2010); baca deviasi limit menurut ukuran nominal dan kelas toleransi. Hitung Cmaks = Dmaks - dmin dan Cmin = Dmin - dmaks. Cmin positif berarti celah minimum; Cmaks negatif berarti interferensi minimum sebesar nilai mutlaknya.</p>
<h4>Contoh &amp; latihan</h4><p>Lubang 20,000-20,021 mm dan poros 19,980-19,993 mm menghasilkan Cmin = 0,007 mm dan Cmaks = 0,041 mm, jadi selalu bercelah. Latihan: hitung kedua batas untuk lubang 30,000-30,025 mm dan poros 30,010-30,026 mm, lalu klasifikasikan.</p>
<h4>Batas Cakupan</h4><p>Perhitungan memakai batas ukuran yang tersedia; pemilihan kelas toleransi terbaik memerlukan fungsi, bahan, proses, dan kondisi operasi.</p>
<h4>Keterkaitan</h4><p>Gunakan data gambar tertelusur dari Subbab A; batas ukuran dapat menjadi masukan tumpukan toleransi pada Subbab C.</p>
<h4>Kesalahan umum</h4><p>Salah memasangkan batas ukuran. Untuk Cmaks gunakan lubang terbesar dan poros terkecil; untuk Cmin gunakan lubang terkecil dan poros terbesar.</p>
<p><strong>Sumber:</strong> ISO 286-1 (2010); Budynas &amp; Nisbett (2020)</p></details>

<details><summary><h3>C. Menghitung Tumpukan Toleransi Satu Dimensi Antar-Gambar Detail</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memeriksa akumulasi variasi ukuran pada rantai dimensi perakitan dengan metode kondisi terburuk.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung rentang dimensi penutup dan memeriksa pemenuhan kebutuhan antarmuka pada gambar.</p>
<h4>Poin bahasan</h4><p>Menyusun rantai fitur berpasangan; menjumlahkan toleransi dengan metode kondisi terburuk; membandingkan dimensi penutup dengan batas penerimaan.</p>
<h4>Definisi &amp; notasi</h4><p>Dimensi penutup Y memiliki ukuran nominal Y0 dan variasi batas T. Ukuran dalam mm; dimensi yang menambah Y bertanda positif, yang mengurangi Y bertanda negatif.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis Y = Σ(si xi), dengan si = +1 atau -1 menurut arah dimensi. Tentukan Ymin dan Ymaks dari batas xi yang menghasilkan ekstrem. Untuk kondisi terburuk, Tmaks = Σ Ti, dengan asumsi semua kombinasi batas mungkin terjadi.</p>
<h4>Contoh &amp; latihan</h4><p>Y = A - B + C, dengan A = 50 ± 0,10 mm, B = 20 ± 0,05 mm, dan C = 10 ± 0,10 mm, menghasilkan Y0 = 40 mm, Tmaks = 0,25 mm, dan Y = 39,75-40,25 mm. Latihan: hitung rentang Y untuk A = 80 ± 0,2 mm, B = 35 ± 0,1 mm, C = 25 ± 0,15 mm, dan Y = A - B - C.</p>
<h4>Batas Cakupan</h4><p>Metode menganggap variasi ekstrem terjadi bersamaan dan hanya mencakup rantai linear satu dimensi, bukan analisis statistik atau rantai geometris tiga dimensi.</p>
<h4>Keterkaitan</h4><p>Gunakan identifikasi fitur dan revisi dari Subbab A. Hasil membantu memeriksa posisi komponen dan celah rakitan sebelum verifikasi ulir atau pasak.</p>
<h4>Kesalahan umum</h4><p>Menjumlahkan semua dimensi dengan tanda sama. Gambar rantai tertutup dan beri tanda arah sebelum menghitung.</p>
<p><strong>Sumber:</strong> Budynas &amp; Nisbett (2020); ISO 10209 (2022)</p></details>

<details><summary><h3>D. Memverifikasi Kesesuaian Ulir Metrik Antar-Komponen</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memeriksa kecocokan penandaan dan ukuran ulir pada pasangan baut-lubang berulir atau baut-mur.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan identitas ulir dan kelas toleransi pada kedua komponen dapat dipasangkan tanpa konflik data gambar.</p>
<h4>Poin bahasan</h4><p>Periksa diameter nominal, jarak puncak, kecocokan ulir luar dan dalam, kelas toleransi, serta panjang keterlibatan yang ditentukan.</p>
<h4>Definisi &amp; notasi</h4><p>M menunjukkan ulir metrik, d diameter nominal ulir luar, dan P jarak puncak dalam mm. Baca kelas toleransi dari gambar; jangan menyimpulkannya dari diameter nominal saja.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan penandaan lengkap kedua gambar: M, d, P, dan kelas toleransi bila dicantumkan. M10 x 1,5 berarti diameter nominal 10 mm dan P = 1,5 mm. Konfirmasi jenis ulir, kedalaman ulir efektif, dan ruang masuk alat; penandaan nominal bukan bukti batas ukuran aktual.</p>
<h4>Contoh &amp; latihan</h4><p>Baut M10 x 1,5-6g dan lubang M10 x 1,5-6H cocok dalam identitas nominal dan jarak puncak, tetapi kelayakan tetap bergantung pada kelas dan persyaratan gambar. Latihan: periksa M12 x 1,75-6g dengan lubang M12 x 1,5-6H dan catat ketidakcocokannya.</p>
<h4>Batas Cakupan</h4><p>Tidak menghitung kapasitas tarik, pengencangan, kelelahan, atau panjang keterlibatan minimum; kekuatan sambungan termasuk desain elemen mesin.</p>
<h4>Keterkaitan</h4><p>Gunakan data gambar dan revisi dari Subbab A. Setelah identitas ulir dipastikan, periksa geometri pada Subbab E.</p>
<h4>Kesalahan umum</h4><p>Menganggap ulir berdiameter sama pasti cocok. Bandingkan jarak puncak, jenis ulir, dan kelas toleransi pada kedua gambar.</p>
<p><strong>Sumber:</strong> Budynas &amp; Nisbett (2020); Sato &amp; Hartanto (2003)</p></details>

<details><summary><h3>E. Memeriksa Kesesuaian Alur Pasak, Pasak, dan Poros</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memverifikasi kecocokan ukuran dasar pasak dan alurnya berdasarkan informasi gambar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengidentifikasi ketidaksesuaian lebar, tinggi, dan kedalaman alur pasak sebelum perakitan.</p>
<h4>Poin bahasan</h4><p>Cocokkan lebar pasak dengan alur poros dan hub; periksa tinggi pasak, kedalaman alur, toleransi, orientasi, dan panjang kontak.</p>
<h4>Definisi &amp; notasi</h4><p>b ialah lebar pasak, h tinggi pasak, t1 kedalaman alur poros, dan t2 kedalaman alur hub, semuanya dalam mm. Selisih lebar sisi Cb = lebar alur - b.</p>
<h4>Rumus &amp; prosedur</h4><p>Ambil ukuran dan toleransi dari setiap gambar. Hitung Cb,min = lebar alur minimum - b maksimum dan Cb,maks = lebar alur maksimum - b minimum. Periksa kombinasi tinggi pasak, t1, dan t2 terhadap keterangan gambar. Toleransi umum berlaku hanya jika toleransi khusus tidak ada, sesuai ISO 2768-1 (1989).</p>
<h4>Contoh &amp; latihan</h4><p>Alur poros 8,000-8,036 mm dan pasak 7,970-7,990 mm menghasilkan Cb,min = 0,010 mm dan Cb,maks = 0,066 mm, sehingga ada celah sisi. Latihan: hitung rentang celah untuk alur 10,000-10,040 mm dan pasak 9,980-10,000 mm.</p>
<h4>Batas Cakupan</h4><p>Pemeriksaan mencakup kecocokan dimensi gambar, bukan kapasitas torsi, tekanan bidang, keausan, atau ketahanan lelah pasak.</p>
<h4>Keterkaitan</h4><p>Gunakan data antarmuka dan revisi dari Subbab A. Bersama pemeriksaan ulir Subbab D, subbab ini melengkapi verifikasi fitur penghubung.</p>
<h4>Kesalahan umum</h4><p>Hanya memeriksa lebar dan mengabaikan kedalaman alur. Verifikasi b, h, t1, t2, dan panjang pasak pada semua gambar terkait.</p>
<p><strong>Sumber:</strong> Sato &amp; Hartanto (2003); ISO 2768-1 (1989)</p></details>

<details><summary><h3>F. Menetapkan Hasil Verifikasi dan Menelusuri Ketidaksesuaian</h3></summary>
<p><strong>Catatan:</strong> Subbab ini merangkum pemeriksaan menjadi keputusan yang tertelusur dan dapat ditindaklanjuti.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerbitkan catatan berstatus lulus, gagal, atau perlu klarifikasi bagi setiap pasangan komponen.</p>
<h4>Poin bahasan</h4><p>Catat batas ukuran dan asumsi; tautkan hasil ke nomor komponen dan revisi; tentukan tindakan jika hasil di luar kriteria.</p>
<h4>Definisi &amp; notasi</h4><p>Lulus berarti semua batas hitung memenuhi kriteria desain; gagal berarti ada batas yang melanggar; perlu klarifikasi berarti data atau kriteria tidak lengkap. Catat satuan mm dan identitas dokumen.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk setiap pasangan, rekam nomor komponen, fitur, revisi, sumber ukuran, rumus, batas hasil, kriteria penerimaan, dan status. Susun daftar komponen dengan kolom nomor referensi, kuantitas, satuan, nama, nomor komponen, data teknis, dan keterangan menurut ISO 7573 (2008). Gunakan lembar dan tata letak gambar sesuai ISO 5457 (1999); perubahan revisi memerlukan otorisasi.</p>
<h4>Contoh &amp; latihan</h4><p>Pasangan poros-lubang Subbab B memiliki C = 0,007-0,041 mm. Jika gambar mensyaratkan celah positif, statusnya lulus; tautkan hasil ke revisi terkait. Latihan: buat baris catatan hasil alur pasak Subbab E, beserta status dan dasar keputusan.</p>
<h4>Batas Cakupan</h4><p>Subbab ini mendokumentasikan keputusan, bukan menyetujui perubahan desain, inspeksi produk, atau pelepasan dokumen produksi.</p>
<h4>Keterkaitan</h4><p>Subbab ini menutup Bab 10 dengan merangkum hasil Subbab B sampai E dan memakai keterlacakan dokumen Subbab A.</p>
<h4>Kesalahan umum</h4><p>Melaporkan status tanpa asumsi atau revisi. Sertakan data sumber, metode, kriteria, dan identitas dokumen pada setiap catatan.</p>
<p><strong>Sumber:</strong> ISO 7573 (2008); ISO 7200 (2004)</p></details>
</details>

<details>
<summary><h2>Bab 11: Pemeriksaan Interferensi Manual dan Ruang Gerak (Clearance) dari Paket Gambar</h2></summary>
<p><strong>Catatan:</strong> Pemeriksaan awal interferensi dan ruang gerak melalui paket gambar bukan pengganti validasi prototipe atau analisis keselamatan mesin. Catat asumsi, toleransi, konfigurasi, dan revisi gambar.</p>

<details>
<summary><h3>A. Menyiapkan Paket Gambar dan Overlay Penampang Transparan</h3></summary>
<p><strong>Catatan:</strong> Periksa kecocokan dokumen dan gunakan overlay untuk menemukan potensi tumpang tindih geometri.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Buat overlay terdaftar pada skala benar dengan sedikitnya tiga konflik yang dapat ditelusuri ke gambar sumber.</p>
<h4>Poin bahasan</h4><p>Pilih tampak dan penampang konflik; cocokkan skala, datum, orientasi, revisi; tandai konflik dan komponen tanpa mengubah sumber.</p>
<h4>Definisi &amp; notasi</h4><p>Overlay ialah salinan transparan sejajar; skala 1:1 menyamakan panjang gambar dan benda. Gunakan SI, biasanya mm; R ialah nomor revisi pada blok judul.</p>
<h4>Rumus &amp; prosedur</h4><p>Faktor skala aktual k = L<sub>ukur</sub>/L<sub>tertulis</sub>. Skala 1:2 membuat 40 mm pada gambar mewakili 80 mm pada benda. Salin tanpa “fit to page”, ukur dimensi kontrol, sejajarkan datum dan sumbu, lalu tumpuk penampang dengan orientasi sama. Periksa lembar, blok judul, revisi, jenis gambar, garis, dan arsiran.</p>
<h4>Contoh &amp; latihan</h4><p>Pada skala 1:2, 18 mm mewakili 36 mm; jarak overlay 1,5 mm setara 3 mm pada benda. Latihan: tentukan jarak benda untuk overlay 7,2 mm pada skala 1:5.</p>
<h4>Batas Cakupan</h4><p>Overlay menyaring konflik geometri tergambar, bukan membuktikan kecocokan tiga dimensi. Pengukuran final, CAD, dan validasi fisik dilakukan saat verifikasi desain.</p>
<h4>Keterkaitan</h4><p>Perlu kemampuan membaca tampak, potongan, skala, dan blok judul; hasil menjadi masukan pemeriksaan perkakas B dan gerak C.</p>
<h4>Kesalahan umum</h4><p>Jangan menumpuk skala atau revisi berbeda. Periksa dimensi kontrol dan catat nomor gambar serta revisi tiap lembar.</p>
<p><strong>Sumber:</strong> ISO 5457 (1999); ISO 7200 (2004)</p>
</details>

<details>
<summary><h3>B. Memeriksa Ruang Bebas Kunci Pas dan Perkakas Perakitan</h3></summary>
<p><strong>Catatan:</strong> Nilai ruang pendekatan dan ayunan perkakas untuk merakit, mengencangkan, atau melepas komponen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Identifikasi konflik perkakas pada setiap pengikat dan catat ruang bebas minimum dalam mm.</p>
<h4>Poin bahasan</h4><p>Tentukan jenis dan ukuran perkakas dari data pengikat; periksa lintasan masuk, kedalaman cengkeram, ayunan, penghalang, akses, dan urutan kerja.</p>
<h4>Definisi &amp; notasi</h4><p>Ruang bebas perkakas ialah jarak selubung gerak perkakas ke penghalang. D<sub>k</sub> ialah lebar kunci, r jari-jari ayunan, c celah tersedia; semua dalam mm.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk pusat putar pada sumbu pengikat, perkiraan ayunan ujung r = L, dengan L panjang kunci. Bandingkan ruang lintasan dengan selubung perkakas dan kelonggaran rancangan. Periksa ukuran pengikat, orientasi kepala, dan arah pemasangan pada gambar rakitan/detail. Sketsakan posisi berskala; catat kebutuhan perkakas khusus atau urutan perakitan.</p>
<h4>Contoh &amp; latihan</h4><p>Kunci 150 mm berayun 30°: perpindahan ujung kira-kira 2L sin(15°) = 77,6 mm. Ruang 65 mm tidak cukup untuk ayunan penuh. Latihan: hitung perpindahan ujung kunci 120 mm untuk 20°.</p>
<h4>Batas Cakupan</h4><p>Pemeriksaan tidak menentukan torsi, kekuatan pengikat, atau ergonomi. Torsi dan keselamatan operasional ditangani dokumen desain atau prosedur perakitan.</p>
<h4>Keterkaitan</h4><p>Daftar bahan menelusuri pengikat; gambar detail memberi ukuran. Hasil melengkapi evaluasi urutan kerja C.</p>
<h4>Kesalahan umum</h4><p>Jangan hanya memeriksa ukuran kepala kunci. Tumpangkan selubung gerak pada seluruh posisi pendekatan untuk memeriksa lintasan ayun.</p>
<p><strong>Sumber:</strong> ISO 7573 (2008); ASME Y14.24 (2020)</p>
</details>

<details>
<summary><h3>C. Memverifikasi Langkah Kerja Komponen Bergerak pada Posisi Ekstrem</h3></summary>
<p><strong>Catatan:</strong> Telusuri ruang gerak dari satu posisi ekstrem ke posisi lain, termasuk konflik di lintasan antarujung.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Catat lintasan dan celah minimum tiap komponen bergerak sepanjang rentang pada gambar.</p>
<h4>Poin bahasan</h4><p>Identifikasi jenis gerak, engsel atau sumbu; periksa posisi awal, akhir, dan antara; bandingkan celah dengan toleransi dan kondisi rakitan.</p>
<h4>Definisi &amp; notasi</h4><p>Langkah ialah rentang perpindahan; θ sudut putar, s perpindahan translasi, c<sub>min</sub> celah minimum lintasan. Sudut dalam derajat atau radian, panjang dalam mm.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk titik berjarak r dari engsel, busur s = rθ (θ dalam radian); tali busur d = 2r sin(θ/2). Tandai sumbu dan batas langkah dari tampak/penampang. Bandingkan selubung komponen tetap pada posisi ekstrem dan lintasan antara. Catat asumsi toleransi serta konfigurasi; gunakan batas ukuran relevan, bukan hanya nominal.</p>
<h4>Contoh &amp; latihan</h4><p>Lengan r = 120 mm berputar 60°: busur 120 × 1,047 = 125,6 mm, tali busur 120 mm. Latihan: hitung busur untuk r = 80 mm dan θ = 45°.</p>
<h4>Batas Cakupan</h4><p>Pemeriksaan manual tidak menghitung deformasi beban, kelonggaran sambungan dinamis, atau tumbukan akibat kecepatan. Analisis gerak dan uji operasional perlu verifikasi lanjutan.</p>
<h4>Keterkaitan</h4><p>Perlu pemahaman simbol dan pandangan gambar; hasil mendasari pemeriksaan pelindung D dan toleransi E.</p>
<h4>Kesalahan umum</h4><p>Jangan hanya memeriksa posisi awal dan akhir. Nilai lintasan antara, terutama sudut terdekat dengan penghalang.</p>
<p><strong>Sumber:</strong> ISO 2768-1 (1989); Budynas &amp; Nisbett (2020)</p>
</details>

<details>
<summary><h3>D. Memeriksa Jarak Aman terhadap Selubung Pelindung</h3></summary>
<p><strong>Catatan:</strong> Periksa geometri komponen bergerak terhadap pelindung dan pastikan jarak aman bersumber dari dasar desain yang sesuai.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Catat jarak minimum terhadap pelindung pada kondisi ekstrem dan tandai hasil yang belum memenuhi persyaratan desain.</p>
<h4>Poin bahasan</h4><p>Bedakan celah fisik dari jarak aman; periksa batas gerak dan toleransi posisi, bukaan, tepi, serta bagian pelindung yang mungkin bersinggungan.</p>
<h4>Definisi &amp; notasi</h4><p>g celah nominal, T variasi dimensi gabungan, g<sub>min</sub> celah terburuk, semuanya dalam mm. Jarak aman ialah persyaratan desain, bukan nilai universal dari gambar.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk pendekatan satu dimensi, estimasi konservatif g<sub>min</sub> = g<sub>nom</sub> - T. Identifikasi permukaan bergerak dan pelindung pada tampak/penampang; periksa posisi ekstrem serta lintasan relevan. Bandingkan dengan persyaratan keselamatan dan toleransi proyek. Jika dasar atau data geometri tiada, catat perlu klarifikasi, bukan lolos.</p>
<h4>Contoh &amp; latihan</h4><p>g<sub>nom</sub> 8 mm dan variasi 1,2 mm menghasilkan g<sub>min</sub> = 6,8 mm. Persyaratan 6 mm memberi margin 0,8 mm. Latihan: hitung g<sub>min</sub> untuk celah 5 mm dan variasi 0,7 mm; bandingkan dengan persyaratan 5 mm.</p>
<h4>Batas Cakupan</h4><p>Tidak menetapkan jarak keselamatan universal atau menggantikan standar keselamatan mesin. Akses ke bahaya, kekuatan pelindung, dan kepatuhan perlu kajian keselamatan berwenang.</p>
<h4>Keterkaitan</h4><p>Gunakan lintasan C dan toleransi dimensi atau pas E; tautkan temuan ke gambar dan revisinya.</p>
<h4>Kesalahan umum</h4><p>Jangan anggap celah nominal sebagai jarak aman terjamin. Kurangi variasi relevan dan minta dasar persyaratan sebelum menyatakan memenuhi.</p>
<p><strong>Sumber:</strong> ISO 286-1 (2010); ISO 10209 (2022)</p>
</details>

<details>
<summary><h3>E. Menilai Toleransi, Mencatat Temuan, dan Menutup Pemeriksaan</h3></summary>
<p><strong>Catatan:</strong> Gabungkan hasil menjadi catatan yang tertelusur ke gambar, komponen, dan revisi yang benar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Buat daftar temuan berisi identitas komponen, lokasi konflik, celah nominal, estimasi minimum, dan tindak lanjut.</p>
<h4>Poin bahasan</h4><p>Terapkan toleransi umum atau khusus; tautkan balon ke daftar bahan; catat status, sumber, asumsi, dan revisi dokumen.</p>
<h4>Definisi &amp; notasi</h4><p>Part reference ialah penunjuk komponen pada rakitan; c<sub>nom</sub> celah nominal, c<sub>min</sub> celah setelah variasi. Gunakan SI, biasanya mm, nomor gambar, dan indeks revisi.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk dua batas yang mendekat, c<sub>min</sub> = c<sub>nom</sub> - T<sub>1</sub> - T<sub>2</sub>, jika variasi mengurangi celah. Telusuri balon dan leader line ke part reference; cocokkan part number, nama, jumlah, dan data teknis pada daftar bahan. Catat temuan, blok judul, dan revisi paket. Jangan simpulkan toleransi pas dari toleransi umum jika gambar menetapkan batas atau pas khusus.</p>
<h4>Contoh &amp; latihan</h4><p>Celah 4 mm dengan variasi 0,5 mm tiap komponen memberi c<sub>min</sub> = 3 mm. Kebutuhan 2,5 mm memberi margin 0,5 mm. Latihan: hitung minimum untuk celah 6 mm dan variasi 0,8 mm serta 0,6 mm.</p>
<h4>Batas Cakupan</h4><p>Catatan bukan perubahan terkendali atau penetapan revisi desain. Koreksi gambar, penerimaan, dan persetujuan mengikuti kendali dokumen serta otorisasi proyek.</p>
<h4>Keterkaitan</h4><p>Menutup A sampai D; temuan dapat menjadi masukan revisi gambar detail, rakitan, instalasi, atau daftar bahan produksi.</p>
<h4>Kesalahan umum</h4><p>Hubungkan tiap temuan ke part reference dan revisi. Catat nomor gambar, indeks revisi, balon, lokasi, dan sumber ukuran.</p>
<p><strong>Sumber:</strong> ISO 6433 (2012); ISO 7573 (2008)</p>
</details>
</details>

<details>
<summary><h2>Bab 12: Gambar Perakitan Las (Weldment Assembly) dan Daftar Sambungan Las</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemisahan dokumen komponen pra-las dan rakitan pasca-las, penunjukan sambungan, pemesinan lanjutan, serta pencatatan bahan las. Perhitungan desain rinci sambungan, prosedur kualifikasi pengelasan, dan instruksi proses produksi berada di luar cakupan.</p>

<details>
<summary><h3>A. Pemisahan Gambar Komponen Pra-las dan Rakitan Pasca-las</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan batas informasi antara gambar komponen sebelum pengelasan dan gambar rakitan setelah pengelasan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghasilkan paket gambar yang membedakan komponen pra-las, konfigurasi rakitan pasca-las, dan operasi lanjutan tanpa pengulangan informasi yang membingungkan.</p>
<h4>Poin bahasan</h4><p>Gambar komponen memuat bentuk dan ukuran sebelum dirakit; gambar rakitan menunjukkan hubungan komponen serta kondisi akhir; jenis gambar mengikuti fungsi dokumen menurut ASME Y14.24 (2020).</p>
<h4>Definisi &amp; notasi</h4><p>Komponen pra-las ialah bagian individual sebelum penyambungan, sedangkan weldment ialah rakitan yang disatukan dengan pengelasan. Gunakan nomor komponen, nomor gambar, satuan SI seperti mm, dan indeks revisi yang terlacak.</p>
<h4>Rumus &amp; prosedur</h4><p>Susun referensi silang: nomor gambar komponen → balon pada rakitan → baris daftar bahan. Pisahkan gambar detail, assembly, exploded, installation, weldment, dan source control sesuai fungsi; isi blok judul dan indeks revisi menurut ISO 7200 (2004), dengan urutan indeks yang menghindari huruf I dan O.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus: rangka terdiri atas 2 pelat ujung dan 2 profil, sehingga paket memuat 3 nomor komponen unik dan satu gambar weldment dengan empat balon. Latihan: tentukan dokumen yang diperlukan untuk rangka yang dibeli sebagai subrakitan lalu dipasang pada mesin.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak menetapkan WPS, urutan lintasan, atau kualifikasi juru las; hal tersebut diserahkan kepada dokumen proses dan standar pengelasan yang berlaku.</p>
<h4>Keterkaitan</h4><p>Menjadi prasyarat subbab B untuk simbol sambungan dan subbab C untuk dimensi akhir, serta menghubungkan gambar dengan daftar bahan pada subbab E.</p>
<h4>Kesalahan umum</h4><p>Mencampur ukuran bahan sebelum las dengan ukuran akhir rakitan dapat memicu salah potong; beri identitas keadaan pra-las atau pasca-las pada setiap ukuran.</p>
<p><strong>Sumber:</strong> ASME Y14.24 (2020); ISO 7200 (2004)</p>
</details>

<details>
<summary><h3>B. Referensi Komponen, Balon, dan Tata Letak Gambar Rakitan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengatur keterbacaan referensi komponen dan tata letak lembar gambar rakitan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghasilkan gambar rakitan yang memungkinkan setiap komponen ditelusuri secara konsisten dari balon ke daftar bahan.</p>
<h4>Poin bahasan</h4><p>Gunakan balon unik untuk setiap referensi komponen; arahkan leader line dengan jelas tanpa menyilang secara tidak perlu; atur tampak, potongan, dan ruang catatan pada lembar.</p>
<h4>Definisi &amp; notasi</h4><p>Part reference adalah penanda yang menghubungkan komponen pada gambar dengan entri daftar bahan. Leader line menghubungkan balon ke fitur atau komponen, sedangkan ukuran lembar dan area gambar mengikuti tata letak yang ditetapkan.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa satu-ke-satu bahwa setiap balon merujuk ke entri daftar bahan yang benar, lalu periksa tidak ada nomor ganda atau entri tanpa referensi. Terapkan aturan referensi komponen ISO 6433 (2012) dan ukuran serta tata letak lembar ISO 5457 (1999); gunakan konvensi garis ISO 128-20 (1996) serta arsiran potongan ISO 128-50 (2001).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: satu rakitan memuat 5 jenis komponen, dengan kuantitas 2 untuk item 1 dan masing-masing 1 untuk item lain, maka diperlukan 5 referensi unik dan jumlah fisik 6 komponen. Latihan: koreksi sketsa yang memiliki dua balon bernomor sama dan leader line yang menutupi garis potong.</p>
<h4>Batas Cakupan</h4><p>Aturan ini mengatur penyajian, bukan pemilihan ukuran kertas berdasarkan kebutuhan kontrak atau pengendalian konfigurasi perusahaan.</p>
<h4>Keterkaitan</h4><p>Daftar balon menjadi masukan langsung bagi tabel bahan pada subbab E dan melengkapi pemisahan dokumen pada subbab A.</p>
<h4>Kesalahan umum</h4><p>Balon ditempatkan pada garis sambungan tanpa menunjuk komponen tertentu; arahkan leader ke komponen yang dimaksud dan verifikasi nomor terhadap daftar bahan.</p>
<p><strong>Sumber:</strong> ISO 6433 (2012); ISO 5457 (1999)</p>
</details>

<details>
<summary><h3>C. Penunjukan Simbol Sambungan Las pada Rakitan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memfokuskan cara membuat informasi sambungan dapat dibaca dan ditelusuri pada gambar rakitan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mendokumentasikan lokasi, jenis, ukuran, dan panjang sambungan las pada rakitan agar dapat diperiksa terhadap spesifikasi pengelasan yang dirujuk.</p>
<h4>Poin bahasan</h4><p>Bedakan sambungan yang dilas di lapangan dan di bengkel; arahkan penunjuk ke lokasi sambungan secara tidak ambigu; cantumkan ukuran dan panjang las jika ditentukan desain.</p>
<h4>Definisi &amp; notasi</h4><p>Sambungan las ialah wilayah penyatuan bagian melalui pengelasan; notasi simbol harus mengikuti standar simbol yang ditetapkan kontrak atau praktik perusahaan. Ukuran panjang dan tebal dinyatakan dalam mm, dan identitas sambungan dapat memakai kode unik, misalnya W01.</p>
<h4>Rumus &amp; prosedur</h4><p>Inventarisasi sambungan pada tampak atau potongan, beri kode unik, lalu hubungkan simbol dan kode tersebut dengan tabel sambungan. Nyatakan secara eksplisit standar simbol yang dipakai; ASME Y14.24 (2020) membantu menetapkan jenis dan aplikasi gambar, sedangkan ISO 10209 (2022) menjadi rujukan istilah teknis gambar.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: rangka memiliki 4 sambungan sudut dengan panjang masing-masing 80 mm, sehingga total panjang terindikasi 4 × 80 = 320 mm, tanpa menyimpulkan kebutuhan logam las dari panjang saja. Latihan: tandai lokasi W01 sampai W03 pada gambar rangka dan pastikan tiap kode hanya merujuk satu detail sambungan.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak menghitung kapasitas sambungan atau menetapkan simbol universal; desain kekuatan, klasifikasi proses, dan standar simbol harus ditentukan pada dokumen desain yang berwenang.</p>
<h4>Keterkaitan</h4><p>Daftar lokasi sambungan menjadi masukan bagi tabel bahan las subbab E, sementara geometri akhir mengacu pada subbab D.</p>
<h4>Kesalahan umum</h4><p>Simbol diletakkan tanpa menyebut standar yang mengaturnya sehingga dapat ditafsirkan berbeda; cantumkan standar simbol dan revisinya pada catatan gambar.</p>
<p><strong>Sumber:</strong> ASME Y14.24 (2020); ISO 10209 (2022)</p>
</details>

<details>
<summary><h3>D. Dimensi Pemesinan Lanjutan dan Toleransi Pasca-las</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membedakan dimensi kondisi setelah pengelasan dari ukuran yang dicapai melalui pemesinan lanjutan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan dimensi akhir dan datum pemesinan secara terukur agar fitur fungsional rakitan memenuhi persyaratan gambar.</p>
<h4>Poin bahasan</h4><p>Tandai permukaan yang dimesin setelah las; tetapkan datum dan toleransi untuk fitur terkait; pisahkan toleransi umum dari batas dan suaian yang dipilih khusus.</p>
<h4>Definisi &amp; notasi</h4><p>Dimensi pasca-las ialah ukuran yang berlaku setelah pengelasan, sedangkan dimensi pascapemesinan berlaku setelah material dibuang. Toleransi dinyatakan dalam mm; gunakan notasi datum serta batas ukuran sesuai sistem gambar yang berlaku.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk ukuran dengan toleransi simetris, batas atas = ukuran nominal + toleransi dan batas bawah = ukuran nominal - toleransi. Tetapkan toleransi umum menurut ISO 2768-1 (1989) hanya bila kelasnya dinyatakan, dan tentukan batas serta suaian lubang-poros menurut ISO 286-1 (2010); rencanakan datum inspeksi pada fitur hasil pemesinan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: ukuran akhir 50 ± 0,2 mm menghasilkan batas 49,8 sampai 50,2 mm; bila ukuran sebelum pemesinan 52 mm, stok nominal yang dibuang total 2 mm. Latihan: tentukan batas ukuran untuk fitur 30 ± 0,1 mm dan tandai datum inspeksinya.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak memprediksi distorsi termal atau menetapkan allowance pemesinan universal; kompensasi harus didasarkan pada proses, bahan, dan validasi produksi.</p>
<h4>Keterkaitan</h4><p>Dimensi akhir melengkapi gambar rakitan subbab A dan harus konsisten dengan lokasi sambungan subbab C serta inspeksi produk.</p>
<h4>Kesalahan umum</h4><p>Toleransi umum diterapkan pada suaian fungsional tanpa penetapan khusus; identifikasi fitur kritis dan beri toleransi batas atau suaian secara eksplisit.</p>
<p><strong>Sumber:</strong> ISO 2768-1 (1989); ISO 286-1 (2010)</p>
</details>

<details>
<summary><h3>E. Daftar Sambungan Las dan Tabel Bahan Las</h3></summary>
<p><strong>Catatan:</strong> Subbab ini merangkum identitas sambungan dan kebutuhan panjang serta jenis bahan las untuk keterlacakan perencanaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghasilkan tabel sambungan dan bahan las yang dapat ditelusuri ke gambar, spesifikasi material, serta kuantitas rakitan.</p>
<h4>Poin bahasan</h4><p>Catat kode sambungan dan lokasi; catat jenis, diameter, dan panjang elektroda atau kawat; susun daftar bahan dengan kolom identifikasi, jumlah, satuan, data teknis, dan catatan.</p>
<h4>Definisi &amp; notasi</h4><p>Elektroda atau kawat las ialah bahan tambah yang ditetapkan sesuai proses dan spesifikasi; panjang dinyatakan dalam m atau mm dan kuantitas massa dalam kg bila diperlukan. Daftar bahan memuat part reference, quantity, unit, part name, part number, technical data, dan remarks.</p>
<h4>Rumus &amp; prosedur</h4><p>Jumlah panjang bahan per jenis dapat dijumlahkan sebagai L_total = ΣL_i; konversi mm ke m dengan membagi 1.000. Catat konsumsi aktual berdasarkan proses dan faktor efisiensi yang disetujui, bukan menyamakan panjang sambungan dengan panjang bahan tambah; susun daftar bahan menurut ISO 7573 (2008).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: tabel memuat 6 sambungan masing-masing 0,25 m kawat jenis A dan 2 sambungan masing-masing 0,40 m elektroda jenis B, sehingga panjang tercatat A = 1,50 m dan B = 0,80 m. Latihan: buat satu baris daftar untuk kawat jenis A, jumlah 1,50 m, sertakan nomor bahan dan data teknis yang tersedia.</p>
<h4>Batas Cakupan</h4><p>Angka panjang pada tabel adalah kebutuhan terdaftar, bukan jaminan konsumsi atau kinerja las; klasifikasi bahan, penyimpanan, dan kelayakan proses mengikuti spesifikasi terpisah.</p>
<h4>Keterkaitan</h4><p>Tabel menggabungkan kode sambungan subbab C, komponen subbab B, serta data teknik desain dan pemilihan bahan dari dokumen terkait.</p>
<h4>Kesalahan umum</h4><p>Jenis bahan las dicatat tanpa diameter atau standar klasifikasi, sehingga pengadaan tidak dapat memastikan kesesuaian; lengkapi data teknis dan cocokkan dengan spesifikasi yang disetujui.</p>
<p><strong>Sumber:</strong> ISO 7573 (2008); Budynas &amp; Nisbett (2020)</p>
</details>
</details>

<details>
<summary><h2>Bab 13: Pengelompokan Komponen Beli Jadi (COTS) versus Komponen Buatan Sendiri</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas klasifikasi komponen beli jadi dan komponen buatan sendiri dalam BOM manual, termasuk pencatatan identitas pemasok dan referensi gambar. Bab ini tidak menetapkan keputusan pengadaan atau merancang komponen, melainkan membantu menyajikan informasi teknis secara konsisten.</p>

<details>
<summary><h3>A. Dasar Klasifikasi Make-versus-Buy dalam BOM</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan cara membedakan komponen yang dibuat sendiri dari komponen yang dibeli untuk dirakit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghasilkan klasifikasi make atau buy yang konsisten untuk seluruh baris komponen dalam BOM manual.</p>
<h4>Poin bahasan</h4><p>Make berarti komponen diproduksi berdasarkan definisi teknis organisasi; buy berarti komponen diperoleh dari pemasok; status klasifikasi dicatat terpisah dari tingkat perakitan dan nomor item.</p>
<h4>Definisi &amp; notasi</h4><p>Gunakan make untuk komponen buatan sendiri dan buy untuk komponen beli; COTS berarti commercial off-the-shelf, yaitu produk komersial yang dipilih dari katalog. Kuantitas dinyatakan dalam unit yang sesuai, misalnya buah (bh), set, atau meter (m).</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk setiap baris, tentukan sumber pemenuhan berdasarkan rencana produksi: buat jika organisasi mengendalikan proses pembuatan dan definisi komponen; beli jika spesifikasi dipenuhi melalui produk pemasok. Catat hasilnya pada kolom remarks atau kolom status tambahan, tanpa mengganti kolom daftar komponen ISO 7573 (2008).</p>
<h4>Contoh &amp; latihan</h4><p>Rakitan memerlukan 1 pelat hasil pemesinan internal dan 4 baut katalog: klasifikasikan pelat sebagai make dan baut sebagai buy. Latihan: klasifikasikan 1 bantalan katalog dan 2 poros yang digambar khusus.</p>
<h4>Batas Cakupan</h4><p>Keputusan biaya, kapasitas, dan strategi pengadaan berada di luar cakupan. Subbab ini hanya membahas representasi klasifikasi pada dokumentasi teknik.</p>
<h4>Keterkaitan</h4><p>Gunakan setelah struktur rakitan dan identitas komponen ditetapkan, sebelum BOM diperiksa dan dilepas. Lihat Subbab B untuk identifikasi kolom dan nomor komponen.</p>
<h4>Kesalahan umum</h4><p>Menganggap setiap komponen yang dibeli pasti COTS dapat menyebabkan produk khusus pemasok salah diklasifikasikan. Periksa apakah produk benar-benar dipilih dari katalog atau dibuat khusus berdasarkan persyaratan organisasi.</p>
<p><strong>Sumber:</strong> ISO 7573 (2008); Sato &amp; Hartanto (2003)</p>
</details>

<details>
<summary><h3>B. Identitas Komponen, Kolom BOM, dan Referensi Balon</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengatur keterlacakan nomor item BOM terhadap balon pada gambar perakitan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun satu baris BOM untuk setiap komponen berbeda dan menghubungkannya secara tepat dengan balon gambar.</p>
<h4>Poin bahasan</h4><p>Kolom daftar meliputi referensi komponen, kuantitas, satuan, nama komponen, nomor komponen, data teknis, dan keterangan; balon merujuk komponen tanpa menutupi geometri; nomor item harus konsisten antara gambar dan BOM.</p>
<h4>Definisi &amp; notasi</h4><p>Part reference adalah identitas item yang ditunjuk pada gambar; part number adalah pengenal komponen terkendali. Kuantitas menyatakan jumlah untuk satu rakitan, dengan satuan SI atau satuan hitung yang dinyatakan jelas.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung kebutuhan tingkat atas dengan Nᵢ = qᵢ × n, dengan Nᵢ jumlah total komponen i, qᵢ jumlah per rakitan, dan n jumlah rakitan. Susun kolom mengikuti ISO 7573 (2008), lalu tempatkan balon dan garis penunjuk sesuai ISO 6433 (2012).</p>
<h4>Contoh &amp; latihan</h4><p>Jika satu rakitan memakai 3 baut dan pesanan mencakup 5 rakitan, kebutuhan total ialah 3 × 5 = 15 baut; BOM tetap mencatat kuantitas 3 per rakitan. Latihan: tentukan kebutuhan per rakitan dan total untuk 2 bantalan pada 4 rakitan.</p>
<h4>Batas Cakupan</h4><p>Penguraian struktur produk bertingkat dan perencanaan material tidak dibahas. Subbab ini mencakup pencatatan serta pencocokan visual BOM dengan gambar.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah daftar komponen dan gambar perakitan yang telah disetujui. Hasilnya menjadi dasar pemeriksaan revisi pada Subbab D.</p>
<h4>Kesalahan umum</h4><p>Balon yang menunjuk dua komponen atau nomor item yang tidak ada pada BOM menghambat interpretasi. Cocokkan satu per satu setiap balon dengan baris BOM sebelum pelepasan dokumen.</p>
<p><strong>Sumber:</strong> ISO 7573 (2008); ISO 6433 (2012)</p>
</details>

<details>
<summary><h3>C. Komponen Standar dan Produk COTS Tanpa Gambar Detail Internal</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan pencatatan komponen standar yang dibeli tanpa membuat gambar detail internal yang tidak diperlukan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencatat baut, bantalan, dan sil dengan identitas serta data pemilihan yang cukup untuk pengadaan dan verifikasi.</p>
<h4>Poin bahasan</h4><p>Gunakan standar, ukuran, tipe, dan nomor katalog yang relevan; nyatakan jumlah serta satuan dengan jelas; buat gambar detail hanya bila diperlukan untuk mendefinisikan antarmuka atau modifikasi.</p>
<h4>Definisi &amp; notasi</h4><p>Komponen standar mengikuti spesifikasi yang dikenali, sedangkan COTS dipilih sebagai produk komersial yang tersedia. Contoh data teknis ialah diameter nominal dalam mm, kelas kekuatan, tipe bantalan, atau ukuran sil dalam mm.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk setiap barang katalog, catat nama, standar atau tipe, ukuran, nomor katalog, dan kuantitas pada BOM; gunakan kolom data teknis dan remarks sesuai ISO 7573 (2008). Pastikan dimensi antarmuka sesuai gambar rakitan dan toleransi yang ditetapkan, bukan dengan membuat secara sembarang nomor gambar detail.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh baris: baut kepala segi enam M8 × 30, kelas 8.8, 4 bh per rakitan, nomor katalog pemasok dicatat pada data teknis atau remarks. Latihan: susun data BOM untuk 2 bantalan tipe katalog dan 1 sil dengan diameter poros 25 mm.</p>
<h4>Batas Cakupan</h4><p>Pemilihan umur bantalan, material sil, dan perhitungan kekuatan sambungan tidak dibahas. Analisis desain dirujuk ke dokumen perhitungan dan spesifikasi produk terkait.</p>
<h4>Keterkaitan</h4><p>Gunakan setelah kebutuhan antarmuka ditentukan pada gambar perakitan. Untuk toleransi dimensi serta suaian, rujuk Subbab E.</p>
<h4>Kesalahan umum</h4><p>Menulis hanya “baut standar” tanpa ukuran atau kelas kekuatan tidak cukup untuk membeli komponen yang benar. Cantumkan identitas standar dan seluruh parameter pemilihan yang relevan.</p>
<p><strong>Sumber:</strong> ISO 7573 (2008); Budynas &amp; Nisbett (2020)</p>
</details>

<details>
<summary><h3>D. Komponen Khusus, Kode Pabrikan, dan Source Control Drawing</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengatur identifikasi komponen khusus yang dibeli dari pabrikan dan pengendalian definisi teknisnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghasilkan catatan BOM yang memungkinkan komponen khusus ditelusuri ke pabrikan, sumber, dan dokumen teknis yang berlaku.</p>
<h4>Poin bahasan</h4><p>Bedakan komponen katalog dari komponen khusus pemasok; catat kode pabrikan dan vendor atau sumber yang disetujui; rujuk source control drawing bila definisi atau sumber komponen dikendalikan melalui gambar.</p>
<h4>Definisi &amp; notasi</h4><p>Source control drawing adalah gambar teknik yang mengendalikan persyaratan komponen dari sumber tertentu atau sumber yang disetujui. Identitas pabrikan, nomor komponen, nama sumber, dan revisi dokumen harus dapat dibedakan dari nomor item rakitan.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat nomor komponen dan kode pabrikan pada kolom part number atau data teknis, lalu cantumkan sumber yang disetujui dan referensi gambar beserta revisinya pada remarks. Terapkan jenis serta penggunaan gambar menurut ASME Y14.24 (2020); kendalikan indeks revisi dan data dokumen pada blok judul menurut ISO 7200 (2004).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: komponen khusus kode P-482 dari vendor V1, 2 bh per rakitan, dikendalikan oleh gambar SC-210 revisi B; catat semua identitas tersebut tanpa menyamakan SC-210 dengan nomor item BOM. Latihan: tentukan kolom yang memuat kode pabrikan, vendor, dan revisi gambar untuk sebuah komponen khusus.</p>
<h4>Batas Cakupan</h4><p>Persetujuan pemasok, inspeksi penerimaan, dan perubahan kontrak tidak dijelaskan. Bab ini membatasi pembahasan pada konsistensi identifikasi dan referensi gambar teknik.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah status buy dan klasifikasi komponen pada Subbab A. Informasi ini melengkapi pencatatan BOM pada Subbab B.</p>
<h4>Kesalahan umum</h4><p>Mencatat nama vendor tanpa kode pabrikan atau revisi dokumen dapat mengaburkan definisi komponen. Verifikasi nomor, sumber yang disetujui, dan revisi terhadap dokumen terkendali sebelum BOM dirilis.</p>
<p><strong>Sumber:</strong> ASME Y14.24 (2020); ISO 7200 (2004)</p>
</details>

<details>
<summary><h3>E. Konsistensi Gambar, Toleransi, dan Pemeriksaan BOM</h3></summary>
<p><strong>Catatan:</strong> Subbab ini merangkum pemeriksaan akhir agar klasifikasi make-buy dan referensi komponen konsisten dengan gambar teknik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memverifikasi bahwa setiap baris BOM, balon, gambar, dan identitas komponen saling cocok sebelum dokumen diterbitkan.</p>
<h4>Poin bahasan</h4><p>Periksa ukuran lembar, tata letak, blok judul, serta revisi; bedakan komponen buatan sendiri dari barang katalog; verifikasi notasi garis, arsiran, dimensi, dan toleransi yang relevan.</p>
<h4>Definisi &amp; notasi</h4><p>Toleransi umum adalah batas penyimpangan yang diterapkan sesuai ketentuan gambar; suaian adalah hubungan dimensi antara komponen yang berpasangan. Dimensi dan toleransi dinyatakan dalam satuan SI, lazimnya mm.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk dimensi nominal D dengan toleransi simetris ±t, batasnya ialah D<sub>min</sub> = D - t dan D<sub>max</sub> = D + t. Periksa lembar menurut ISO 5457 (1999), garis dan arsiran menurut ISO 128-20 (1996) serta ISO 128-50 (2001), toleransi umum menurut ISO 2768-1 (1989), dan batas serta suaian menurut ISO 286-1 (2010); gunakan istilah gambar sesuai ISO 10209 (2022).</p>
<h4>Contoh &amp; latihan</h4><p>Poros berukuran 25,00 ± 0,10 mm memiliki batas 24,90 sampai 25,10 mm; pastikan toleransi itu sesuai fungsi pasangannya sebelum dicantumkan. Latihan: periksa apakah balon, nomor part, revisi, dan status make-buy pada satu rakitan saling konsisten.</p>
<h4>Batas Cakupan</h4><p>Penetapan toleransi desain, analisis tumpukan toleransi, dan pemilihan suaian bukan tujuan subbab ini. Pemeriksaan akhir tidak menggantikan tinjauan desain atau persetujuan mutu.</p>
<h4>Keterkaitan</h4><p>Subbab ini menjadi gerbang pemeriksaan setelah Subbab A sampai D selesai. Terapkan bersama prosedur kendali dokumen dan standar gambar organisasi.</p>
<h4>Kesalahan umum</h4><p>Menganggap toleransi umum otomatis berlaku pada semua fitur dapat menghasilkan interpretasi yang keliru. Tandai pengecualian secara jelas dan periksa standar toleransi yang dirujuk pada gambar.</p>
<p><strong>Sumber:</strong> ISO 2768-1 (1989); ISO 286-1 (2010); ISO 5457 (1999); ISO 128-20 (1996); ISO 128-50 (2001); ISO 10209 (2022)</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Penomoran Gambar, Judul, dan Pengendalian Revisi Kertas</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas identitas gambar, blok judul, dan perubahan dokumen cetak. Alur kerja, hak akses, serta keterlacakan otomatis PDM digital dibahas di Buku 24.</p>

<details>
<summary><h3>A. Skema Penomoran dan Identitas Dokumen</h3></summary>
<p><strong>Catatan:</strong> Skema nomor harus konsisten; ISO tidak menetapkan satu format universal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan aturan tertulis untuk nomor unik setiap dokumen gambar.</p>
<h4>Poin bahasan</h4><p>Kode organisasi dan bidang, nomor urut, jenis dokumen, serta pemisahan nomor dari indeks revisi.</p>
<h4>Definisi &amp; notasi</h4><p>Nomor dokumen ialah pengenal stabil; indeks revisi menandai tingkat perubahan terbitan. Contoh MM-02-00417: MM bidang, 02 kelompok, 00417 nomor urut.</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan pola, kamus kode, pemberi nomor, dan pemeriksaan duplikasi. ISO 7200 (2004) mengatur bidang data blok judul dan kepala dokumen, bukan pola nomor.</p>
<h4>Contoh &amp; latihan</h4><p>Gambar poros urut 417: MM-02-00417, revisi A dicatat terpisah. Latihan: susun pola tiga bagian untuk gambar rakitan dan jelaskan tiap bagian.</p>
<h4>Batas Cakupan</h4><p>Mencakup identitas dan administrasi nomor, bukan geometri atau klasifikasi lengkap. Struktur nomor dalam basis data PDM dibahas di Buku 24.</p>
<h4>Keterkaitan</h4><p>Nomor menjadi acuan blok judul Subbab B dan daftar bahan; bedakan jenis dokumen menurut fungsi gambar.</p>
<h4>Kesalahan umum</h4><p>Jangan ganti nomor saat revisi karena rujukan lama terputus; pertahankan nomor dan naikkan indeks.</p>
<p><strong>Sumber:</strong> ISO 7200 (2004); ISO 10209 (2022)</p>
</details>

<details>
<summary><h3>B. Blok Judul dan Data Identifikasi</h3></summary>
<p><strong>Catatan:</strong> Blok judul menghubungkan nomor, informasi penerbitan, dan identitas lembar gambar kertas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengisi blok judul agar dokumen, status, dan lembar dapat dikenali.</p>
<h4>Poin bahasan</h4><p>Identifikasi, tanggung jawab, revisi, tanggal, ukuran, tata letak, dan nomor lembar.</p>
<h4>Definisi &amp; notasi</h4><p>Blok judul memuat data pengenal; kepala dokumen memuat data administratif terkait. Seri ukuran mencakup A3, yaitu 297 mm × 420 mm.</p>
<h4>Rumus &amp; prosedur</h4><p>Isi nomor, judul, pembuat, pemeriksa, tanggal, revisi, dan jumlah lembar; cek keterbacaan cetak. Tata letak mengacu ISO 5457 (1999), bidang data ISO 7200 (2004).</p>
<h4>Contoh &amp; latihan</h4><p>Gambar A3 dua lembar memakai nomor sama dan penanda “Lembar 1 dari 2”. Latihan: tandai tiga bidang kosong pada blok judul gambar latihan.</p>
<h4>Batas Cakupan</h4><p>Mencakup identifikasi dan tata letak pada kertas, bukan templat atau validasi otomatis perangkat lunak.</p>
<h4>Keterkaitan</h4><p>Data melengkapi nomor Subbab A dan menyediakan tempat revisi Subbab C; uji tata letak pada ukuran lembar terpilih.</p>
<h4>Kesalahan umum</h4><p>Jangan samakan nomor lembar dengan nomor dokumen; gunakan bidang terpisah dan periksa semua lembar.</p>
<p><strong>Sumber:</strong> ISO 7200 (2004); ISO 5457 (1999)</p>
</details>

<details>
<summary><h3>C. Indeks Revisi dan Riwayat Perubahan</h3></summary>
<p><strong>Catatan:</strong> Indeks dan catatan perubahan membantu menelusuri penerbitan ulang pada salinan kertas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencatat indeks, uraian perubahan, tanggal, dan persetujuan tiap penerbitan ulang.</p>
<h4>Poin bahasan</h4><p>Urutan alfabetis, pengecualian I dan O, uraian ringkas, serta otorisasi.</p>
<h4>Definisi &amp; notasi</h4><p>Indeks revisi menandai tingkat perubahan, bukan pengganti nomor dokumen. Huruf I dan O dihindari agar tidak tertukar dengan angka 1 dan 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Mulai dari indeks yang ditetapkan organisasi; gunakan urutan alfabetis tanpa I dan O. Catat indeks, tanggal, perubahan, pembuat, pemeriksa, dan pemberi persetujuan. ISO 7200 (2004) menjadi acuan bidang indeks; aturan rinci ditetapkan organisasi.</p>
<h4>Contoh &amp; latihan</h4><p>Urutan A, B, C, D, E, F, G, H, J; setelah H ialah J. Latihan: buat dua baris untuk perubahan bahan dan koreksi ukuran, dengan tanggal serta persetujuan.</p>
<h4>Batas Cakupan</h4><p>Mencakup catatan tercetak atau manual, bukan persetujuan elektronik, audit otomatis, atau penguncian versi di Buku 24.</p>
<h4>Keterkaitan</h4><p>Indeks tampil di blok judul Subbab B dan penanda grafis Subbab D; uraian perubahan harus jelas.</p>
<h4>Kesalahan umum</h4><p>Hindari I dan O; gunakan urutan yang disahkan dan periksa indeks sebelum mencetak.</p>
<p><strong>Sumber:</strong> ISO 7200 (2004); ISO 10209 (2022)</p>
</details>

<details>
<summary><h3>D. Awan Revisi dan Segitiga Penanda Perubahan</h3></summary>
<p><strong>Catatan:</strong> Praktik grafis ini menunjukkan lokasi perubahan pada salinan gambar kertas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menandai area berubah dan menghubungkannya dengan indeks revisi yang berlaku.</p>
<h4>Poin bahasan</h4><p>Awan mengelilingi area; segitiga memuat indeks; hindari menutup garis atau anotasi penting.</p>
<h4>Definisi &amp; notasi</h4><p>Awan revisi ialah garis bergelombang di sekitar perubahan; segitiga revisi memuat indeks, misalnya △B. Ikuti prosedur grafis organisasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Identifikasi perubahan, awani area terdampak, letakkan segitiga berindeks di dekatnya, lalu cocokkan dengan tabel riwayat. Jangan kaburkan konvensi garis dan arsiran ISO 128-20 (1996) serta ISO 128-50 (2001).</p>
<h4>Contoh &amp; latihan</h4><p>Lubang pelat berpindah 5 mm: awani lokasi baru, beri △B, dan catat “posisi lubang diperbarui” pada baris B. Latihan: tandai perubahan panjang lengan dan tulis riwayatnya.</p>
<h4>Batas Cakupan</h4><p>Penanda membantu menemukan perubahan, tetapi tidak mengganti dimensi, toleransi, atau uraian revisi. Simbol digital dan tinjauan PDM dibahas di Buku 24.</p>
<h4>Keterkaitan</h4><p>Indeks segitiga harus sama dengan tabel Subbab C. Periksa dampak perubahan rakitan pada rujukan komponen dan daftar bahan.</p>
<h4>Kesalahan umum</h4><p>Awan lama dapat menyiratkan perubahan masih baru; tinjau dan perbarui setiap revisi.</p>
<p><strong>Sumber:</strong> ISO 128-20 (1996) dan ISO 128-50 (2001); ISO 7200 (2004)</p>
</details>

<details>
<summary><h3>E. Konsistensi Revisi pada Gambar dan Daftar Bahan</h3></summary>
<p><strong>Catatan:</strong> Cocokkan revisi gambar dengan identitas komponen dan informasi daftar bahan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan perubahan gambar, rujukan komponen, dan daftar bahan selaras sebelum penerbitan.</p>
<h4>Poin bahasan</h4><p>Balon dan leader line, kolom daftar bahan, serta dampak revisi pada komponen.</p>
<h4>Definisi &amp; notasi</h4><p>Rujukan bagian mengaitkan balon dengan entri daftar bahan. Jumlah berupa bilangan komponen; cantumkan satuan bila perlu. Nama, nomor bagian, data teknis, dan keterangan melengkapi identifikasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Telusuri tiap balon ke entri, cocokkan nomor bagian dan jumlah, lalu periksa perubahan nama, bahan, atau karakteristik teknis. ISO 6433 (2012) mengatur rujukan bagian; ISO 7573 (2008) menjadi acuan susunan kolom.</p>
<h4>Contoh &amp; latihan</h4><p>Rakitan berisi 4 baut identik: satu rujukan bagian, jumlah 4, satuan “buah”, nama, dan nomor bagian sesuai balon. Latihan: cocokkan tiga balon dengan tiga baris dan catat satu ketidaksesuaian.</p>
<h4>Batas Cakupan</h4><p>Memeriksa konsistensi dokumen, bukan kebutuhan produksi atau pembelian. Manajemen konfigurasi lintas produk PDM dibahas di Buku 24.</p>
<h4>Keterkaitan</h4><p>Pemeriksaan melengkapi awan revisi Subbab D dan riwayat Subbab C; tipe gambar menentukan informasi komponen.</p>
<h4>Kesalahan umum</h4><p>Jumlah sering tak diperbarui setelah perubahan rakitan; hitung ulang balon dan cocokkan nomor bagian sebelum rilis.</p>
<p><strong>Sumber:</strong> ISO 7573 (2008); ISO 6433 (2012)</p>
</details>

<details>
<summary><h3>F. Pemeriksaan Rilis dan Batas Transisi ke PDM</h3></summary>
<p><strong>Catatan:</strong> Pemeriksaan rilis menutup kendali kertas; proses yang beralih ke Buku 24 dibatasi di sini.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan identitas, revisi, dan informasi teknis konsisten sebelum rilis cetak.</p>
<h4>Poin bahasan</h4><p>Blok judul, riwayat, toleransi, keterbacaan, serta batas kendali manual dan PDM.</p>
<h4>Definisi &amp; notasi</h4><p>Rilis ialah penerbitan dokumen disetujui untuk penggunaan tertentu. Toleransi umum menyatakan penyimpangan yang diizinkan bila tidak dicantumkan khusus. Gunakan satuan SI pada dimensi dan satuan tegas pada daftar bahan.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa nomor, judul, indeks, tanggal, lembar, awan, segitiga, riwayat, balon, dan daftar bahan; verifikasi toleransi umum, batas ukuran, serta suaian bila diterapkan. Acuan: ISO 2768-1 (1989), ISO 286-1 (2010); pilih tipe gambar menurut fungsi dengan ASME Y14.24 (2020).</p>
<h4>Contoh &amp; latihan</h4><p>Poros berdiameter nominal 20 mm dengan batas 19,98 sampai 20,00 mm: catat batas jelas dan pastikan revisi yang diperiksa tercantum. Latihan: nilai gambar rakitan cetak memakai daftar periksa dan tulis dua temuan.</p>
<h4>Batas Cakupan</h4><p>Kendali kertas mencakup penomoran, pencatatan, pemeriksaan, dan distribusi menurut prosedur lokal. Persetujuan elektronik, relasi dokumen, dan versi digital diserahkan ke Buku 24.</p>
<h4>Keterkaitan</h4><p>Pemeriksaan merangkum Subbab A sampai E dan menjadi prasyarat proses digital Buku 24. Pemahaman gambar mesin dan desain komponen membantu menilai dampak teknis.</p>
<h4>Kesalahan umum</h4><p>Indeks cetak yang tak cocok dengan riwayat dapat menyebabkan versi keliru; cocokkan keduanya dan tarik salinan lama.</p>
<p><strong>Sumber:</strong> ASME Y14.24 (2020); G. Takeshi Sato &amp; N. Sugiarto Hartanto (2003); R. G. Budynas &amp; J. K. Nisbett (2020)</p>
</details>
</details>

<details><summary><h2>Bab 15: Gambar Tata Letak (Installation Drawing), Fondasi, dan Titik Angkat</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas gambar untuk memasang, mengangkur, mengangkat, dan merawat mesin dengan aman. Perhitungan angkat dan fondasi adalah dasar perencanaan, bukan pengganti verifikasi struktur, penilaian risiko, atau persetujuan ahli berwenang.</p>
<details><summary><h3>A. Dimensi Selubung Pemasangan dan Tata Letak</h3></summary>
<p><strong>Catatan:</strong> Fokus pada dimensi keseluruhan dan ruang penempatan serta pemasangan mesin.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Gambar selubung mesin, antarmuka pemasangan, dan ruang bebas untuk pemeriksaan sebelum instalasi.</p>
<h4>Poin bahasan</h4><p>Dimensi terpasang dan terangkut; datum, orientasi, utilitas; akses pemasangan dan pelepasan komponen.</p>
<h4>Definisi &amp; notasi</h4><p>Selubung pemasangan ialah ruang yang ditempati atau dibutuhkan. Nyatakan panjang, lebar, tinggi, koordinat x-y-z dalam mm dan sudut dalam derajat; tandai datum (misalnya fondasi z = 0), arah pandang, dan satuan.</p>
<h4>Rumus &amp; prosedur</h4><p>Ukur dimensi terluar pada konfigurasi instalasi dan tambahkan ruang proyek untuk sambungan, gerak, serta akses. Susun proyeksi dan lembar menurut ISO 5457 (1999), garis dan arsiran menurut ISO 128-20 (1996) dan ISO 128-50 (2001), istilah menurut ISO 10209 (2022), serta toleransi umum sesuai ISO 2768-1 (1989).</p>
<h4>Contoh &amp; latihan</h4><p>Mesin 1.800 × 900 × 1.400 mm dengan ruang servis 500 mm memerlukan bidang minimum 2.300 × 900 mm, di luar lintasan pemindahan. Latihan: gambar tampak atas dan samping mesin 2.000 × 1.000 × 1.500 mm; tandai sisi servis dan datum fondasi.</p>
<h4>Batas Cakupan</h4><p>Menetapkan ukuran dan antarmuka, bukan desain jalur utilitas, analisis getaran fondasi, atau tata ruang bangunan.</p>
<h4>Keterkaitan</h4><p>Dimensi dan datum menjadi acuan pola baut Subbab B dan zona servis Subbab E. Jenis serta perincian gambar mengikuti ASME Y14.24 (2020).</p>
<h4>Kesalahan umum</h4><p>Ukuran badan saja mengabaikan ruang servis. Periksa lintasan pemasangan, pembukaan penutup, dan pelepasan komponen.</p>
<p><strong>Sumber:</strong> ISO 5457 (1999); ASME Y14.24 (2020)</p></details>
<details><summary><h3>B. Pola Baut Jangkar dan Antarmuka Fondasi</h3></summary>
<p><strong>Catatan:</strong> Dokumentasikan lokasi baut jangkar dan geometri antarmuka fondasi secara konsisten.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Buat pola berdatum dengan koordinat, ukuran, toleransi, dan catatan pemasangan untuk pemeriksaan sebelum pengecoran.</p>
<h4>Poin bahasan</h4><p>Pusat dan jarak baut; diameter, ulir, tonjolan, kedalaman tanam; elevasi fondasi, selongsong, toleransi posisi.</p>
<h4>Definisi &amp; notasi</h4><p>Pola baut ialah pusat baut terhadap datum mesin. Nyatakan x, y, z dan diameter d dalam mm; tulis ulir standar, misalnya M20. Bedakan lubang baut, selongsong, dan garis sumbu.</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan datum dan orientasi, lalu ukur tiap pusat dari datum sama. Untuk persegi panjang, diagonal d<sub>g</sub> = √(L² + W²). Cantumkan toleransi menurut ISO 2768-1 (1989) dan ISO 286-1 (2010) bila relevan; identifikasi bagian menurut ISO 7573 (2008).</p>
<h4>Contoh &amp; latihan</h4><p>Pola 600 × 400 mm: √(600² + 400²) = 721,1 mm; pusat baut (0,0), (600,0), (0,400), (600,400) mm. Latihan: tabelkan koordinat pola 750 × 500 mm dan hitung diagonal.</p>
<h4>Batas Cakupan</h4><p>Gambar menyatakan geometri dan antarmuka, bukan kapasitas tarik/geser baut, tebal pelat, tulangan, atau desain beton. Verifikasi fondasi dan penjangkaran terpisah sesuai beban serta ketentuan proyek.</p>
<h4>Keterkaitan</h4><p>Datum Subbab A mengacukan koordinat baut; beban dan CG Subbab C menjadi masukan desain fondasi. Selaraskan notasi dimensi dan toleransi pada gambar perakitan.</p>
<h4>Kesalahan umum</h4><p>Jarak berantai mengakumulasi toleransi. Cantumkan koordinat tiap pusat dari datum utama.</p>
<p><strong>Sumber:</strong> ISO 286-1 (2010); Sato &amp; Hartanto (2003)</p></details>
<details><summary><h3>C. Penentuan dan Penandaan Pusat Gravitasi</h3></summary>
<p><strong>Catatan:</strong> Tetapkan CG konfigurasi angkat dan tandai pada gambar serta mesin.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Hitung koordinat CG dari massa komponen dan tandai untuk perencanaan pengangkatan.</p>
<h4>Poin bahasan</h4><p>Daftar massa dan koordinat; rata-rata berbobot massa; tanda CG, datum, konfigurasi, dan ketidakpastian posisi.</p>
<h4>Definisi &amp; notasi</h4><p>CG ialah pusat gravitasi dalam medan seragam. m<sub>i</sub> massa komponen ke-i (kg), x<sub>i</sub>, y<sub>i</sub>, z<sub>i</sub> koordinat (mm), W berat total (N). Nyatakan konfigurasi, termasuk cairan, aksesori, serta komponen terpasang atau dilepas.</p>
<h4>Rumus &amp; prosedur</h4><p>x<sub>CG</sub> = Σ(m<sub>i</sub>x<sub>i</sub>)/Σm<sub>i</sub>; gunakan rumus sepadan untuk y dan z. W = gΣm<sub>i</sub>, g ≈ 9,81 m/s². Gunakan data massa terlacak, tandai simbol dan koordinat CG, lalu konfirmasi dengan penimbangan atau uji angkat terkendali bila perlu.</p>
<h4>Contoh &amp; latihan</h4><p>Massa 80 kg pada x = 0 mm dan 120 kg pada x = 500 mm menghasilkan x<sub>CG</sub> = (80 × 0 + 120 × 500)/200 = 300 mm. Latihan: hitung x<sub>CG</sub> untuk 40, 60, 100 kg pada x = 0, 200, 600 mm.</p>
<h4>Batas Cakupan</h4><p>Berlaku hanya untuk konfigurasi dan data massa yang dinyatakan; tidak menentukan kestabilan kendaraan atau kapasitas alat angkat. Perubahan isi, aksesori, atau posisi komponen memerlukan penilaian ulang.</p>
<h4>Keterkaitan</h4><p>CG menjadi masukan pembagian beban titik angkat Subbab D dan penempatan fondasi Subbab B. Bedakan simbol dan penyajian dari anotasi lain.</p>
<h4>Kesalahan umum</h4><p>CG model kosong tidak mewakili mesin berisi fluida. Catat kondisi massa dan konfigurasi pada gambar angkat.</p>
<p><strong>Sumber:</strong> Budynas &amp; Nisbett (2020); ISO 128-20 (1996)</p></details>
<details><summary><h3>D. Kapasitas Lug Angkat dan Sudut Tali</h3></summary>
<p><strong>Catatan:</strong> Dasar pembagian gaya tali dan pemeriksaan awal lug; desain wajib diverifikasi sebelum pengangkatan.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Hitung tegangan tali simetris dan dokumentasikan parameter pemeriksaan awal lug serta sambungan.</p>
<h4>Poin bahasan</h4><p>Berat dan jumlah kaki tali; sudut dari vertikal atau horizontal; penampang bersih, tumpu lubang, sambungan, faktor desain.</p>
<h4>Definisi &amp; notasi</h4><p>W berat (N), n jumlah kaki berbagi beban simetris, T tegangan tiap kaki (N), θ sudut dari vertikal (derajat). Untuk lug, t tebal, b lebar efektif, d diameter lubang, A<sub>net</sub> = t(b - d), semua ukuran mm.</p>
<h4>Rumus &amp; prosedur</h4><p>T = W/(n cos θ); bila sudut α diukur dari horizontal, T = W/(n sin α). Tegangan tarik awal σ = T/A<sub>net</sub>. Desain akhir periksa tumpu, sobek tepi, geser, lentur, las/baut, eksentrisitas, faktor beban, dan kondisi penggunaan sesuai ketentuan.</p>
<h4>Contoh &amp; latihan</h4><p>W = 12 kN, dua kaki, θ = 30° dari vertikal: T = 12/(2 cos 30°) = 6,93 kN per kaki. Lug t = 10 mm, b = 50 mm, d = 22 mm: A<sub>net</sub> = 280 mm², σ awal ≈ 24,8 MPa. Latihan: hitung T pada 45° dan jelaskan mengapa tegangan awal tak membuktikan kapasitas.</p>
<h4>Batas Cakupan</h4><p>Tegangan contoh hanya penyaringan awal, bukan kapasitas aman atau persetujuan angkat. Perancang kompeten harus memverifikasi faktor desain, material, las, inspeksi, alat, standar, dan kondisi operasi.</p>
<h4>Keterkaitan</h4><p>W berasal dari massa dan konfigurasi CG Subbab C; tata letak menunjukkan akses tali dan ruang angkat. Pilih jenis gambar instalasi, perakitan, atau las sesuai dokumentasi.</p>
<h4>Kesalahan umum</h4><p>Sudut dari horizontal dengan rumus sudut vertikal menghasilkan kesalahan. Tandai acuan sudut dan periksa komponen gaya vertikal.</p>
<p><strong>Sumber:</strong> Budynas &amp; Nisbett (2020); ASME Y14.24 (2020)</p></details>
<details><summary><h3>E. Zona Aman Perawatan dan Pengendalian Dokumen</h3></summary>
<p><strong>Catatan:</strong> Gambarkan ruang perawatan dan kendalikan gambar tata letak agar terlacak serta tidak disalahartikan.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Buat gambar terkendali yang menunjukkan akses perawatan, bahaya diketahui, identitas dokumen, dan revisi.</p>
<h4>Poin bahasan</h4><p>Ruang pelepasan komponen dan akses operator; area bergerak, panas, berenergi; blok judul, revisi, daftar bagian.</p>
<h4>Definisi &amp; notasi</h4><p>Zona perawatan ialah ruang untuk inspeksi, operasi, dan pelepasan komponen sesuai prosedur. Ukur dalam mm; bedakan batas dengan anotasi atau jenis garis. Pastikan CG, titik angkat, datum, revisi, dan identitas gambar terlacak.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan ruang dari lintasan pelepasan, alat, dan akses dalam penilaian risiko; jangan menetapkan jarak aman universal tanpa dasar regulasi dan kondisi mesin. Lengkapi blok judul dan indeks revisi menurut ISO 7200 (2004), hindari I dan O pada revisi, susun daftar bahan menurut ISO 7573 (2008), serta gunakan balon dan garis penunjuk menurut ISO 6433 (2012).</p>
<h4>Contoh &amp; latihan</h4><p>Filter 450 mm dengan ruang tangan 100 mm memerlukan ruang servis sekurang-kurangnya 550 mm pada arah pelepasan; validasi dengan uji akses. Latihan: tandai zona pelepasan motor 600 mm dan buat blok revisi tanpa I atau O.</p>
<h4>Batas Cakupan</h4><p>Gambar menyampaikan akses yang ditentukan, bukan analisis keselamatan lengkap, isolasi energi, atau jarak aman menurut peraturan setempat. Rujuk dokumen keselamatan dan instruksi perawatan.</p>
<h4>Keterkaitan</h4><p>Zona servis harus sesuai selubung Subbab A dan tidak menghalangi fondasi atau jalur angkat Subbab B dan D. Daftar bagian serta balon menghubungkan tata letak dengan gambar perakitan dan dokumentasi komponen.</p>
<h4>Kesalahan umum</h4><p>Ruang servis tanpa arah pelepasan tidak memadai. Tambahkan panah lintasan dan periksa komponen sekitar serta alat kerja.</p>
<p><strong>Sumber:</strong> ISO 7200 (2004); ISO 6433 (2012)</p></details></details>

<details>
<summary><h2>Bab 16: Urutan Pembongkaran Perawatan, Suku Cadang, dan Komponen Pakai Habis</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas identifikasi komponen aus pada gambar perakitan, pencatatan suku cadang dan paket pakai habis dalam BOM, serta urutan pembongkaran untuk mengurangi risiko kerusakan komponen utama. Ikuti manual pabrikan, kondisi mesin, dan ketentuan keselamatan kerja.</p>

<details>
<summary><h3>A. Mengenali Komponen Aus pada Gambar Perakitan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memetakan komponen yang lazim diganti berkala ke tampilan, balon, dan informasi teknis pada gambar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Identifikasi dan catat sedikitnya tiga komponen pakai habis dengan menghubungkan balon ke nomor komponen dan spesifikasinya.</p>
<h4>Poin bahasan</h4><p>Kenali gasket dan O-ring dari bentuk, lokasi sambungan, ukuran, atau material; bantalan gelinding dari nomor komponen dan posisinya pada poros atau rumah. Baca tampilan potongan, garis, arsir, balon, dan leader line sesuai fungsinya.</p>
<h4>Definisi &amp; notasi</h4><p>Komponen aus berubah sifat atau dimensi saat dipakai dan mungkin perlu diganti; balon merujuk komponen pada gambar. Catat ukuran dalam satuan SI, misalnya diameter dalam O-ring \(d_i=20\ \text{mm}\); salin kode pabrikan persis.</p>
<h4>Rumus &amp; prosedur</h4><p>Telusuri balon ke daftar komponen, cocokkan nomor dan nama, lalu verifikasi ukuran, material, serta keterangan teknis. Rujuk ISO 6433 (2012), ISO 128-20 (1996), ISO 128-50 (2001), dan ISO 10209 (2022).</p>
<h4>Contoh &amp; latihan</h4><p>Balon 12 pada potongan rumah pompa menunjuk O-ring berkode 20 × 2 mm; satu sambungan memerlukan satu O-ring. Identifikasi satu gasket dan satu bantalan pada gambar, lalu catat nomor balon dan dasar identifikasinya.</p>
<h4>Batas Cakupan</h4><p>Subbab membahas pembacaan gambar, bukan diagnosis fisik atau interval penggantian. Gunakan manual pabrikan dan prosedur pemeliharaan untuk kondisi serta interval servis.</p>
<h4>Keterkaitan</h4><p>Identifikasi ini menjadi prasyarat pengkodean dan penghitungan BOM pada B serta penyusunan akses komponen pada D.</p>
<h4>Kesalahan umum</h4><p>Jangan menganggap setiap cincin sebagai O-ring; cocokkan balon, bentuk, lokasi, dan spesifikasi daftar komponen.</p>
<p><strong>Sumber:</strong> ISO 6433 (2012); ISO 10209 (2022)</p>
</details>

<details>
<summary><h3>B. Mengodekan Suku Cadang dan Paket Pakai Habis dalam BOM</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menyusun identitas, kuantitas, dan keterangan pengadaan agar komponen pengganti dapat ditelusuri.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Buat baris BOM untuk komponen tunggal dan paket servis dengan nomor komponen unik, kuantitas, satuan, serta keterangan terverifikasi.</p>
<h4>Poin bahasan</h4><p>Kelola kolom rujukan, jumlah, satuan, nama, nomor komponen, data teknis, dan keterangan; bedakan nomor komponen, nomor gambar, dan kode paket. Perhatikan penggabungan kuantitas, revisi, serta ketertelusuran ke gambar.</p>
<h4>Definisi &amp; notasi</h4><p>BOM menyatakan identitas dan kebutuhan komponen produk atau rakitan. Paket pakai habis ialah satu kode pengadaan berisi beberapa komponen pengganti. Gunakan \(Q\) untuk jumlah per unit, \(N\) untuk unit yang dirawat, dan \(Q_T=Q\times N\) untuk kebutuhan total.</p>
<h4>Rumus &amp; prosedur</h4><p>Susun kolom ISO 7573 (2008): part reference, quantity, unit, part name, part number, technical data, dan remarks. Tetapkan kode paket tersendiri dan uraikan isinya. Verifikasi balon menurut ISO 6433 (2012), serta blok judul dan indeks revisi menurut ISO 7200 (2004), yang menghindari huruf I dan O pada indeks revisi.</p>
<h4>Contoh &amp; latihan</h4><p>Satu pompa memakai 2 gasket, 2 O-ring, dan 2 bantalan; untuk 3 pompa, \(Q_T=2\times3=6\) tiap jenis. Buat tiga baris BOM dan satu baris kode paket dengan isi, satuan, serta jumlah untuk 3 pompa.</p>
<h4>Batas Cakupan</h4><p>Subbab membahas struktur informasi dan pengodean, bukan ERP, harga, pemasok, atau stok minimum. Kode resmi mengikuti pengendalian konfigurasi organisasi.</p>
<h4>Keterkaitan</h4><p>Data dari A menjadi masukan BOM; C dan D memakai BOM untuk merencanakan kebutuhan dan pekerjaan.</p>
<h4>Kesalahan umum</h4><p>Jangan mencatat isi paket hanya sebagai “kit servis”; cantumkan kode paket, komponen penyusun, kuantitas tiap komponen, dan revisi dokumen.</p>
<p><strong>Sumber:</strong> ISO 7573 (2008); ISO 7200 (2004)</p>
</details>

<details>
<summary><h3>C. Menentukan Jumlah Penggantian dan Data Teknis Suku Cadang</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menghubungkan kuantitas BOM dengan jumlah unit yang dirawat dan kecocokan komponen pengganti.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Hitung kebutuhan komponen untuk jumlah rakitan tertentu dan catat data teknis untuk pemeriksaan kecocokan.</p>
<h4>Poin bahasan</h4><p>Periksa kuantitas per rakitan dan kebutuhan total, kecocokan ukuran, material, kelas atau nomor komponen, toleransi umum, serta sistem batas dan suaian untuk fitur terkait.</p>
<h4>Definisi &amp; notasi</h4><p>Jumlah per rakitan \(Q\) dinyatakan dalam buah, set, atau satuan pengadaan konsisten; jumlah unit dirawat ialah \(N\). Untuk ukuran nominal \(D\), batas ukuran adalah \(D_{\min}\) dan \(D_{\max}\); penyimpangan ialah selisih dari ukuran nominal.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung \(Q_T=Q\times N\); tambahkan cadangan hanya jika diatur kebijakan pemeliharaan. Catat toleransi umum menurut ISO 2768-1 (1989) bila berlaku. Gunakan sistem batas dan suaian ISO 286-1 (2010) untuk fitur yang ditentukan; toleransi umum saja tidak menetapkan ukuran pengganti.</p>
<h4>Contoh &amp; latihan</h4><p>Tiap unit memakai 2 bantalan; untuk 4 unit, \(2\times4=8\). Jika cadangan 1 bantalan per unit ditetapkan, total \(8+4=12\). Hitung gasket untuk 5 unit jika tiap unit memakai 3 gasket tanpa cadangan.</p>
<h4>Batas Cakupan</h4><p>Jangan memilih merek atau material pengganti tanpa data desain dan persetujuan teknis. Umur bantalan, beban, dan pemilihan ulang elemen mesin termasuk materi desain mesin.</p>
<h4>Keterkaitan</h4><p>Kuantifikasi melengkapi BOM pada B dan menjadi dasar pemeriksaan ketersediaan sebelum pembongkaran pada D.</p>
<h4>Kesalahan umum</h4><p>Toleransi umum tidak menjamin kecocokan bantalan atau seal. Gunakan nomor komponen dan data teknis pabrikan, lalu verifikasi batas ukuran terkait.</p>
<p><strong>Sumber:</strong> ISO 2768-1 (1989); ISO 286-1 (2010)</p>
</details>

<details>
<summary><h3>D. Menyusun Urutan Pembongkaran yang Aman dan Terkendali</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengurutkan akses ke komponen aus, melindungi komponen utama, dan menjaga keterlacakan bagian yang dilepas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Susun langkah pembongkaran bernomor dari persiapan hingga pemeriksaan komponen aus, dengan pengamanan dan perlindungan komponen utama.</p>
<h4>Poin bahasan</h4><p>Isolasi energi dan amankan beban; lepas penutup, pengikat, dan komponen perantara berdasarkan gambar; tandai dan simpan bagian. Hindari gaya paksa pada komponen utama.</p>
<h4>Definisi &amp; notasi</h4><p>Urutan pembongkaran ialah langkah pelepasan komponen untuk mencapai bagian yang dirawat. Komponen utama dipertahankan, bukan diganti. Gunakan nomor \(1,2,\ldots,n\), nomor balon, dan satuan SI untuk ukuran atau torsi yang ditentukan dokumen teknis.</p>
<h4>Rumus &amp; prosedur</h4><p>Ikuti gambar rakitan dan instruksi pabrikan: identifikasi mesin, isolasi energi, pastikan kondisi aman, tandai orientasi, lepas pengikat dengan alat sesuai, simpan berurutan, lalu periksa komponen pakai habis. Gunakan exploded view sesuai ASME Y14.24 (2020); tata letak gambar mengikuti ISO 5457 (1999).</p>
<h4>Contoh &amp; latihan</h4><p>Penggantian gasket penutup: isolasi mesin, kuras fluida sesuai prosedur, lepas penutup merata, ambil gasket tanpa menggores bidang sambungan, lalu periksa permukaan. Susun enam langkah untuk mencapai O-ring pada rakitan hipotetis dan tandai pencegahan kerusakan.</p>
<h4>Batas Cakupan</h4><p>Ini bukan instruksi servis mesin tertentu dan tidak menggantikan isolasi energi, manual pabrikan, atau penilaian risiko. Ambil torsi, alat khusus, dan metode pengujian dari dokumen resmi produk.</p>
<h4>Keterkaitan</h4><p>Gambar dan balon dari A serta data BOM dari B mendukung identifikasi dan pemeriksaan suku cadang sebelum pembongkaran.</p>
<h4>Kesalahan umum</h4><p>Jangan mencongkel gasket dengan alat tajam pada permukaan sambungan; gunakan metode pabrikan dan lindungi bidang kontak.</p>
<p><strong>Sumber:</strong> ASME Y14.24 (2020); ISO 5457 (1999)</p>
</details>

<details>
<summary><h3>E. Mengendalikan Revisi Gambar dan Verifikasi BOM Perawatan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memastikan urutan, identitas komponen, dan dokumen kerja merujuk konfigurasi rakitan yang sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Periksa konsistensi gambar perakitan, indeks revisi, balon, BOM, dan instruksi perawatan sebelum dokumen diterbitkan.</p>
<h4>Poin bahasan</h4><p>Cocokkan nomor dokumen dan indeks revisi; periksa nomor balon terhadap baris BOM, jenis gambar, tampilan, garis, arsir, dan catatan perubahan.</p>
<h4>Definisi &amp; notasi</h4><p>Indeks revisi menunjukkan status perubahan dokumen; nomor komponen mengidentifikasi bagian dalam konfigurasi produk. Gunakan simbol dan notasi secara konsisten. Dimensi memakai satuan SI kecuali dokumen menetapkan sistem lain.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa tiap balon terhadap rujukan BOM, jumlah, dan data teknis; pastikan catatan perubahan menjelaskan bagian terdampak. Periksa blok judul dan revisi menurut ISO 7200 (2004), daftar komponen ISO 7573 (2008), serta penyajian gambar ISO 128-20 (1996) dan ISO 128-50 (2001).</p>
<h4>Contoh &amp; latihan</h4><p>Gambar revisi B menunjukkan balon 12 sebagai O-ring, tetapi BOM revisi A mencatat gasket. Tahan dokumen hingga rujukan dan revisi diverifikasi. Temukan dua ketidaksesuaian pada paket gambar dan BOM, lalu usulkan pemeriksaannya.</p>
<h4>Batas Cakupan</h4><p>Subbab membahas verifikasi dokumen teknis, bukan persetujuan desain, sertifikasi produk, atau seluruh pengendalian perubahan organisasi. Otorisasi mengikuti sistem mutu dan kewenangan perusahaan.</p>
<h4>Keterkaitan</h4><p>Pemeriksaan menutup alur identifikasi A, pengodean dan penghitungan B dan C, serta instruksi pembongkaran D.</p>
<h4>Kesalahan umum</h4><p>Jangan memakai BOM terbaru bersama gambar lama; cocokkan nomor dokumen, indeks revisi, dan catatan perubahan seluruh berkas sebelum pekerjaan.</p>
<p><strong>Sumber:</strong> ISO 7200 (2004); ISO 7573 (2008)</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Diagnosis Kesalahan Umum Gambar Detail, Balon, dan BOM Manual</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas audit silang manual antara gambar detail, gambar perakitan, balon, dan daftar bahan (BOM) untuk menemukan ketidaksesuaian dokumentasi. Bab ini tidak menetapkan desain komponen atau menggantikan pemeriksaan teknis, kendali konfigurasi, dan persetujuan rilis dokumen.</p>

<details>
<summary><h3>A. Mendeteksi Item Yatim dalam Audit Silang</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memeriksa item BOM yang tidak terlacak ke gambar maupun balon, serta komponen tergambar yang tidak tercatat di BOM.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghasilkan daftar item yatim dengan mencocokkan seluruh baris BOM terhadap referensi pada gambar perakitan dan gambar detail.</p>
<h4>Poin bahasan</h4><p>Pencocokan nomor komponen dan referensi balon; pemeriksaan nama, data teknis, dan revisi; pencatatan status item ditemukan atau belum ditemukan.</p>
<h4>Definisi &amp; notasi</h4><p>Item yatim ialah entri yang tidak memiliki pasangan pada dokumen terkait; gunakan part number sebagai kunci pencocokan dan indeks revisi sebagai penanda konfigurasi. BOM memuat part reference, quantity, unit, part name, part number, technical data, dan remarks.</p>
<h4>Rumus &amp; prosedur</h4><p>Susun himpunan B untuk item BOM dan D untuk item yang ditunjukkan gambar, lalu tandai item yatim sebagai B \ D dan D \ B. Cocokkan nomor komponen, jumlah lembar, revisi, dan keterkaitan gambar menggunakan kolom daftar bahan ISO 7573 (2008); tata letak lembar mengikuti ISO 5457 (1999).</p>
<h4>Contoh &amp; latihan</h4><p>BOM mencatat P-104, P-105, dan P-106, sedangkan gambar hanya menunjukkan P-104 dan P-106; maka P-105 menjadi item yatim BOM. Latihan: bandingkan lima entri BOM dengan daftar balon pada gambar latihan dan catat semua pasangan yang hilang.</p>
<h4>Batas Cakupan</h4><p>Audit ini menemukan ketidakcocokan dokumentasi, bukan menentukan apakah komponen secara fungsi perlu ditambahkan atau dihapus. Perubahan konfigurasi dan persetujuan rilis diserahkan kepada prosedur kendali dokumen organisasi.</p>
<h4>Keterkaitan</h4><p>Gunakan hasil subbab ini sebagai masukan pemeriksaan balon pada Subbab B dan kuantitas pada Subbab C. Istilah dokumentasi gambar mengikuti ISO 10209 (2022).</p>
<h4>Kesalahan umum</h4><p>Mencocokkan hanya nama komponen dapat menyamakan item berbeda; cegah dengan memakai part number dan revisi sebagai kunci, lalu verifikasi nama serta data teknis.</p>
<p><strong>Sumber:</strong> ISO 7573 (2008); ISO 5457 (1999)</p>
</details>

<details>
<summary><h3>B. Memeriksa Nomor Balon Ganda dan Terlewat</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memverifikasi bahwa setiap balon mengarah jelas ke satu referensi part dan semua item yang perlu ditunjuk memperoleh balon.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun daftar nomor balon unik yang dapat dicocokkan satu per satu dengan referensi part dalam BOM.</p>
<h4>Poin bahasan</h4><p>Nomor balon berulang atau hilang; keterbacaan dan arah leader line; kesesuaian referensi part dengan BOM.</p>
<h4>Definisi &amp; notasi</h4><p>Balon ialah penanda grafis yang menghubungkan komponen pada gambar dengan part reference; leader line ialah garis penunjuk. Misalkan R adalah himpunan referensi BOM dan L himpunan nomor balon, dengan n(x) menyatakan frekuensi kemunculan x.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa n(x)=1 untuk setiap item yang harus ditunjuk, lalu cari item hilang melalui R \ L dan nomor balon tak terdaftar melalui L \ R. Ikuti aturan part reference dan leader line ISO 6433 (2012); periksa kembali keterbacaan pada lembar gambar sesuai ISO 5457 (1999).</p>
<h4>Contoh &amp; latihan</h4><p>Jika daftar balon adalah 1, 2, 2, 4 dan BOM memiliki referensi 1, 2, 3, 4, maka nomor 2 ganda dan nomor 3 terlewat. Latihan: audit urutan balon pada satu gambar perakitan dan catat penyimpangan beserta lokasi komponennya.</p>
<h4>Batas Cakupan</h4><p>Pemeriksaan dibatasi pada identitas dan penyajian balon, bukan penentuan lokasi komponen yang optimal. Penentuan bentuk atau jenis gambar perakitan dibahas dalam perencanaan dokumentasi produk.</p>
<h4>Keterkaitan</h4><p>Gunakan hasil Subbab A untuk memilih item yang perlu ditelusuri, lalu cocokkan hasilnya dengan BOM pada Subbab C. ISO 10209 (2022) menjadi rujukan istilah teknis gambar.</p>
<h4>Kesalahan umum</h4><p>Balon yang tampak berurutan dapat tetap menunjuk item yang salah; cegah dengan menelusuri setiap leader line sampai komponen dan mencocokkan referensinya dengan BOM.</p>
<p><strong>Sumber:</strong> ISO 6433 (2012); ISO 10209 (2022)</p>
</details>

<details>
<summary><h3>C. Menemukan Ketidaksinkronan Satuan dan Kuantitas BOM</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengaudit kesesuaian unit dan jumlah pada BOM dengan satuan serta konfigurasi komponen yang ditunjukkan gambar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengidentifikasi baris BOM yang satuan atau kuantitasnya tidak dapat ditelusuri secara konsisten ke gambar perakitan.</p>
<h4>Poin bahasan</h4><p>Perbedaan buah, set, panjang, dan massa; konversi satuan SI; pemeriksaan jumlah komponen per rakitan dan catatan teknis.</p>
<h4>Definisi &amp; notasi</h4><p>Quantity, Q, adalah jumlah item dalam unit yang dinyatakan; unit menyebut dasar hitung, misalnya buah atau set. Gunakan kg, m, dan mm sesuai besaran, serta jangan mencampur jumlah benda dengan ukuran panjang atau massa.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk komponen identik, hitung Q total = q per rakitan × N rakitan; pastikan unit di kedua faktor konsisten sebelum mengalikan. Cocokkan quantity dan unit dalam daftar bahan menurut ISO 7573 (2008), kemudian telusuri hasilnya ke referensi gambar sesuai ISO 6433 (2012).</p>
<h4>Contoh &amp; latihan</h4><p>Empat rakitan masing-masing memakai 2 ring, sehingga kebutuhan total 2 × 4 = 8 buah; entri BOM “8 set” tidak cocok jika set berarti satu paket berisi beberapa ring. Latihan: periksa tiga baris BOM dan tandai unit yang tidak cocok dengan cara penghitungan pada gambar.</p>
<h4>Batas Cakupan</h4><p>Konversi satuan hanya dilakukan jika besaran dan definisi unit jelas. Perhitungan kebutuhan pembelian, stok, dan pengadaan berada di luar cakupan audit gambar manual ini.</p>
<h4>Keterkaitan</h4><p>Audit mengandalkan kecocokan referensi hasil Subbab B dan identitas item hasil Subbab A. Kolom part reference, quantity, dan unit perlu dibaca bersama, bukan secara terpisah.</p>
<h4>Kesalahan umum</h4><p>Menganggap “set” selalu sama dengan “buah” menghasilkan jumlah yang keliru; cegah dengan mendefinisikan isi set pada remarks atau dokumen teknis yang dirujuk.</p>
<p><strong>Sumber:</strong> ISO 7573 (2008); ISO 6433 (2012)</p>
</details>

<details>
<summary><h3>D. Mengaudit Arsiran Komponen Standar</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memeriksa arsiran pada tampilan potongan agar komponen standar tidak disalahartikan sebagai bagian material komponen lain.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencatat kesalahan arsiran yang membuat batas komponen atau status komponen standar tidak jelas pada gambar perakitan.</p>
<h4>Poin bahasan</h4><p>Pola garis potong dan batas komponen; konsistensi arsiran bagian bersebelahan; identifikasi komponen standar pada gambar potongan.</p>
<h4>Definisi &amp; notasi</h4><p>Arsiran ialah garis tipis yang menunjukkan permukaan material yang terpotong; jarak dan arah garis membantu membedakan bagian bersebelahan. Komponen standar ialah komponen yang identitasnya ditentukan oleh standar atau spesifikasi rujukan, bukan dibuat sebagai satu bentuk bebas pada gambar rakitan.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan setiap bidang potongan dengan kontur komponen, lalu periksa bahwa pola arsiran tidak melintasi batas komponen dan komponen bersebelahan dapat dibedakan. Terapkan konvensi garis ISO 128-20 (1996) dan aturan arsiran ISO 128-50 (2001); cocokkan identitas komponen standar dengan BOM.</p>
<h4>Contoh &amp; latihan</h4><p>Pada potongan rakitan, baut standar tampak terarsir menyatu dengan pelat; pemeriksaan batas menunjukkan arsiran harus berhenti pada kontur baut dan pelat. Latihan: tandai pada gambar potongan latihan bagian yang pola arsirannya mengaburkan batas komponen.</p>
<h4>Batas Cakupan</h4><p>Subbab ini memeriksa komunikasi visual, bukan pemilihan jenis baut, kekuatan sambungan, atau kelayakan desain. Pemilihan komponen dan analisis desain diserahkan ke materi desain elemen mesin.</p>
<h4>Keterkaitan</h4><p>Identifikasi komponen yang benar membantu audit item dan BOM pada Subbab A serta C. Jenis dan penggunaan gambar teknik dapat dibedakan dengan kerangka ASME Y14.24 (2020).</p>
<h4>Kesalahan umum</h4><p>Arsiran seragam pada dua bagian bersebelahan mengaburkan batas; cegah dengan meninjau kontur terlebih dahulu dan membedakan arah atau jarak arsiran sesuai konvensi gambar.</p>
<p><strong>Sumber:</strong> ISO 128-20 (1996); ISO 128-50 (2001)</p>
</details>

<details>
<summary><h3>E. Menemukan Toleransi Ganda pada Gambar Perakitan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menelusuri dimensi yang menerima toleransi lokal sekaligus toleransi umum sehingga persyaratan manufaktur menjadi ambigu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghasilkan daftar dimensi yang memiliki toleransi bertumpuk atau rujukan toleransi yang tidak jelas pada gambar perakitan.</p>
<h4>Poin bahasan</h4><p>Pembedaan toleransi umum dan toleransi individual; pemeriksaan dimensi batas dan suaian; keterlacakan catatan toleransi terhadap revisi dokumen.</p>
<h4>Definisi &amp; notasi</h4><p>Toleransi ialah rentang variasi ukuran yang diizinkan; untuk ukuran nominal L dengan penyimpangan atas ES dan bawah EI, batasnya Lmaks = L + ES dan Lmin = L + EI. Toleransi umum berlaku pada ukuran yang tidak diberi toleransi individual, sesuai ketentuan gambar.</p>
<h4>Rumus &amp; prosedur</h4><p>Inventarisasi dimensi, catatan toleransi umum, dan spesifikasi suaian; tandai dimensi yang menerima lebih dari satu ketentuan tanpa prioritas yang dinyatakan. Periksa toleransi umum menurut ISO 2768-1 (1989), batas dan suaian menurut ISO 286-1 (2010), lalu cocokkan indeks revisi blok judul berdasarkan ISO 7200 (2004), yang menghindari huruf I dan O pada identifikasi revisi.</p>
<h4>Contoh &amp; latihan</h4><p>Ukuran 20 mm bertoleransi umum ±0,2 mm tetapi diberi toleransi lokal ±0,1 mm; jika gambar tidak menjelaskan penerapannya, tandai sebagai konflik dan minta penegasan, bukan memilih sendiri. Latihan: temukan dimensi yang tumpang tindih pada gambar latihan dan tuliskan acuan yang perlu diklarifikasi.</p>
<h4>Batas Cakupan</h4><p>Audit ini tidak memilih toleransi yang paling sesuai untuk fungsi atau proses manufaktur. Analisis desain, pemilihan suaian, dan verifikasi kekuatan diserahkan ke materi desain dan rekayasa produk.</p>
<h4>Keterkaitan</h4><p>Hasil pemeriksaan harus dicatat sebagai temuan revisi dokumen dan ditinjau bersama jenis gambar yang digunakan, seperti gambar detail atau perakitan. Pertimbangan desain elemen mesin menjadi konteks, bukan pengganti aturan toleransi.</p>
<h4>Kesalahan umum</h4><p>Menganggap toleransi lokal otomatis menghapus catatan umum tanpa aturan yang dinyatakan dapat menimbulkan tafsir berbeda; cegah dengan meminta klarifikasi dan memperbarui catatan atau revisi resmi.</p>
<p><strong>Sumber:</strong> ISO 7200 (2004); ISO 2768-1 (1989)</p>
</details>

</details>

<details>
<summary><h2>Bab 18: Studi Kasus Terpadu: Paket Gambar Detail, Perakitan, dan BOM Kotak Roda Gigi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun paket dokumentasi kotak roda gigi reduksi satu tingkat: gambar detail poros dan rumah, gambar perakitan, balon komponen, dan BOM. Dimensi contoh hanya untuk latihan dokumentasi, bukan spesifikasi manufaktur atau validasi kekuatan.</p>

<details>
<summary><h3>A. Rencana Paket Gambar dan Konfigurasi Kotak Roda Gigi</h3></summary>
<p><strong>Catatan:</strong> Menetapkan konfigurasi, jenis dokumen, dan identifikasi sebelum menggambar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun daftar dokumen terkendali dengan identitas, ukuran lembar, dan revisi konsisten.</p>
<h4>Poin bahasan</h4><p>Konfigurasi satu tingkat dengan roda gigi pada poros masukan dan keluaran; gambar detail, perakitan, dan instalasi; blok judul, skala, satuan, serta revisi.</p>
<h4>Definisi &amp; notasi</h4><p>Dokumen ialah lembar gambar atau daftar komponen terkendali. Skala 1:1 berarti ukuran gambar sama dengan benda. Gunakan SI: panjang mm, torsi N·m, massa kg.</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan daftar, nomor, status, dan keterkaitan dokumen sebelum menggambar. Tata lembar menurut ISO 5457 (1999), blok judul dan revisi menurut ISO 7200 (2004). Hindari I dan O pada kode revisi agar tidak tertukar dengan angka.</p>
<h4>Contoh &amp; latihan</h4><p>Paket: rakitan RG-100, poros RG-110, rumah RG-120, BOM RG-100-BOM; semua dalam mm, revisi awal A. Latihan: usulkan nomor roda gigi dan tutup, lalu hubungkan keduanya ke rakitan dalam daftar dokumen.</p>
<h4>Batas Cakupan</h4><p>Menetapkan dokumentasi, bukan rasio, geometri gigi, umur bantalan, atau kekuatan. Analisis desain dan kapasitas termasuk perancangan elemen mesin.</p>
<h4>Keterkaitan</h4><p>Sistem nomor mendahului gambar detail B dan C serta perakitan dan BOM D-F. Jenis gambar dapat dibandingkan dengan ASME Y14.24 (2020).</p>
<h4>Kesalahan umum</h4><p>Nomor atau revisi berbeda untuk komponen sama pada beberapa lembar. Gunakan satu daftar induk dan periksa silang blok judul sebelum pelepasan.</p>
<p><strong>Sumber:</strong> ISO 5457 (1999); ISO 7200 (2004)</p>
</details>

<details>
<summary><h3>B. Gambar Detail Poros Bertingkat</h3></summary>
<p><strong>Catatan:</strong> Menerapkan pendimensian dan toleransi pada poros pembawa roda gigi serta bantalan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan geometri, ukuran fungsional, material, dan toleransi untuk pembuatan serta pemeriksaan poros.</p>
<h4>Poin bahasan</h4><p>Jurnal bantalan, bahu, dudukan roda gigi, alur pasak; diameter, panjang, chamfer, kekasaran, toleransi umum, dan suaian poros-bantalan.</p>
<h4>Definisi &amp; notasi</h4><p>d ialah diameter (mm), L panjang (mm), Ra kekasaran rata-rata (µm); datum A dapat berupa sumbu poros. Suaian ditentukan dari batas ukuran poros dan lubang, bukan ukuran nominal saja.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan ukuran nominal dan datum dari rantai perakitan; beri toleransi khusus pada permukaan fungsional. Gunakan ISO 2768-1 (1989) untuk toleransi umum bila kelas dinyatakan, dan ISO 286-1 (2010) untuk batas serta suaian. Pastikan dimensi dapat diukur.</p>
<h4>Contoh &amp; latihan</h4><p>Jurnal bantalan nominal 25 mm, kelas k6: batas atas sekitar 25,015 mm dan bawah 25,002 mm menurut tabel suaian ISO. Verifikasi edisi tabel sebelum penerbitan. Latihan: tentukan datum, dimensi aksial dua bahu, dan toleransi dudukan roda gigi.</p>
<h4>Batas Cakupan</h4><p>Membahas dokumentasi, bukan tegangan lelah, defleksi, umur bantalan, kapasitas, atau pemilihan bahan; hal tersebut memerlukan perancangan poros dan elemen mesin.</p>
<h4>Keterkaitan</h4><p>Poros muncul pada perakitan D dan BOM F. Hubungan poros, pasak, dan roda gigi dapat ditinjau dengan prinsip desain Shigley.</p>
<h4>Kesalahan umum</h4><p>Memberi toleransi umum pada jurnal tanpa menyatakan suaian. Tandai permukaan fungsional, tetapkan sistem suaian, dan periksa tabel ISO 286-1.</p>
<p><strong>Sumber:</strong> ISO 286-1 (2010); Budynas &amp; Nisbett (2020)</p>
</details>

<details>
<summary><h3>C. Gambar Detail Rumah Tuang dan Konvensi Penampang</h3></summary>
<p><strong>Catatan:</strong> Menyusun gambar rumah tuang yang memperlihatkan bentuk, bidang sambungan, lubang bantalan, dan penampang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan permukaan cor dan mesin serta menyajikan informasi untuk pembuatan dan inspeksi.</p>
<h4>Poin bahasan</h4><p>Pilih tampak dan penampang rongga internal; tandai bidang sambungan, lubang bantalan, fitur pemasangan, jenis garis, arsiran, dan toleransi umum.</p>
<h4>Definisi &amp; notasi</h4><p>Penampang memperlihatkan benda seolah dipotong bidang imajiner; arsiran menandai material terpotong. Garis sumbu, benda, dan tak tampak berbeda fungsi. Ukuran linear dalam mm.</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih tampak minimum yang menjelaskan bentuk luar dan rongga; nyatakan bidang potong serta arah pandang. Terapkan garis ISO 128-20 (1996), arsiran ISO 128-50 (2001), toleransi khusus pada dudukan bantalan dan bidang sambungan, serta toleransi umum ISO 2768-1 (1989).</p>
<h4>Contoh &amp; latihan</h4><p>Rumah memiliki dua lubang koaksial nominal Ø25 mm untuk bantalan dan bidang sambungan selebar 80 mm. Penampang melalui sumbu memperlihatkan rongga roda gigi serta ketebalan dinding. Latihan: pilih bidang potong yang menunjukkan dudukan, rongga, dan kaki pemasangan tanpa garis tak tampak berlebihan.</p>
<h4>Batas Cakupan</h4><p>Membahas representasi gambar, bukan rancangan pola, penyusutan cor, proses pengecoran, atau kekuatan rumah. Proses dan validasi struktural dibahas dalam materi manufaktur dan desain komponen.</p>
<h4>Keterkaitan</h4><p>Rumah melengkapi poros B dan harus cocok dengan perakitan D. Kosakata gambar teknik mengikuti ISO 10209 (2022).</p>
<h4>Kesalahan umum</h4><p>Arsiran poros dan rumah berdekatan yang identik mengaburkan batas. Bedakan arah atau jarak arsiran dan pertegas garis batas komponen.</p>
<p><strong>Sumber:</strong> ISO 128-20 (1996) dan ISO 128-50 (2001); ISO 10209 (2022)</p>
</details>

<details>
<summary><h3>D. Gambar Penampang Perakitan dengan Bantalan dan Pasak</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan hubungan komponen, urutan pemasangan, dan informasi fungsional dalam gambar perakitan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menunjukkan posisi poros, roda gigi, bantalan, pasak, rumah, dan antarmukanya dalam penampang rakitan.</p>
<h4>Poin bahasan</h4><p>Tetapkan tampak utama dan penampang; gambar bantalan serta pasak pada posisi kerja; cantumkan ukuran antarmuka, arah putaran atau aliran daya bila perlu, dan catatan pemasangan.</p>
<h4>Definisi &amp; notasi</h4><p>Gambar perakitan menyatakan susunan komponen; penampang memperlihatkan bagian internal. n ialah kecepatan putar (putaran per menit), i rasio reduksi tanpa satuan, P daya (kW).</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan posisi dari datum rakitan; pastikan jurnal duduk pada bantalan dan pasak menghubungkan poros dengan hub roda gigi. Tampilkan batas komponen tanpa menyamarkan antarmuka. Untuk reduksi satu tingkat, i = n<sub>masuk</sub>/n<sub>keluar</sub>. Nyatakan nilai dan arah putaran setelah konfigurasi gigi ditetapkan, selaras dengan ASME Y14.24 (2020).</p>
<h4>Contoh &amp; latihan</h4><p>Jika n<sub>masuk</sub> = 1.450 putaran/menit dan i = 3, n<sub>keluar</sub> = 1.450/3 ≈ 483 putaran/menit, sebelum memperhitungkan selip atau kondisi operasi. Latihan: tandai dua bantalan dan satu pasak; sebutkan ukuran antarmuka yang perlu dicantumkan.</p>
<h4>Batas Cakupan</h4><p>Membahas susunan dan antarmuka, bukan perhitungan rasio gigi lengkap, prategang, pelumasan, atau prosedur perakitan rinci. Validasi nilai operasi dan kecocokan komponen tetap diperlukan.</p>
<h4>Keterkaitan</h4><p>Menggunakan geometri B dan C, menjadi acuan balon E, dan harus sesuai dengan BOM F.</p>
<h4>Kesalahan umum</h4><p>Tidak menunjukkan bahu penahan atau posisi pasak. Periksa jalur torsi dan urutan kontak setiap antarmuka pada penampang.</p>
<p><strong>Sumber:</strong> ASME Y14.24 (2020); Budynas &amp; Nisbett (2020)</p>
</details>

<details>
<summary><h3>E. Balon Referensi Komponen dan Kendali Identitas</h3></summary>
<p><strong>Catatan:</strong> Menempatkan balon agar tiap komponen dapat ditelusuri ke baris BOM yang tepat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuat penomoran balon unik, terbaca, dan konsisten dengan nomor referensi pada daftar bahan.</p>
<h4>Poin bahasan</h4><p>Letakkan balon di luar kontur bila memungkinkan; gunakan leader line yang tidak ambigu; periksa urutan nomor dan kecocokan dengan BOM.</p>
<h4>Definisi &amp; notasi</h4><p>Balon ialah penanda berisi nomor referensi; leader line menghubungkannya ke komponen. Nomor referensi bukan nomor gambar dan tidak memiliki satuan.</p>
<h4>Rumus &amp; prosedur</h4><p>Beri satu nomor unik per jenis komponen. Arahkan leader line ke fitur jelas tanpa menutupi ukuran atau garis penting; susun teratur dan hindari persilangan membingungkan. Terapkan ISO 6433 (2012), lalu cocokkan nomor dengan daftar bahan ISO 7573 (2008).</p>
<h4>Contoh &amp; latihan</h4><p>Balon 1: rumah; 2: poros; 3: bantalan, kuantitas dua; 4: pasak. Dua bantalan dapat memakai satu nomor referensi karena jenisnya sama. Latihan: buat daftar balon roda gigi, tutup, pengikat, dan gasket; hubungkan setiap nomor ke satu baris BOM.</p>
<h4>Batas Cakupan</h4><p>Membahas identifikasi grafis. Kode pemasok, varian, dan pengendalian perubahan ditetapkan sistem dokumentasi organisasi.</p>
<h4>Keterkaitan</h4><p>Balon merujuk nomor part dan jumlah pada BOM F serta memakai konfigurasi perakitan D. Perubahan detail B atau C perlu ditinjau dampaknya.</p>
<h4>Kesalahan umum</h4><p>Leader line berhenti pada garis yang dapat menunjuk dua komponen. Arahkan ujungnya jelas ke sasaran, lalu periksa tiap balon terhadap rakitan dan BOM.</p>
<p><strong>Sumber:</strong> ISO 6433 (2012); ISO 7573 (2008)</p>
</details>

<details>
<summary><h3>F. Penyusunan BOM dan Pemeriksaan Paket Akhir</h3></summary>
<p><strong>Catatan:</strong> Menyusun BOM yang terlacak ke gambar perakitan dan memeriksa konsistensi paket sebelum diterbitkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuat BOM lengkap dengan kolom standar dan kuantitas sesuai satu rakitan kotak roda gigi.</p>
<h4>Poin bahasan</h4><p>Isi referensi part, kuantitas, unit, nama dan nomor part, data teknis, serta remarks. Bedakan komponen buatan, standar, dan dibeli; cocokkan BOM, balon, gambar detail, dan revisi.</p>
<h4>Definisi &amp; notasi</h4><p>BOM ialah daftar komponen produk atau rakitan. Quantity menyatakan jumlah; unit menyatakan satuan hitung, misalnya pcs. Part reference menghubungkan baris dengan balon; part number mengidentifikasi komponen terkendali.</p>
<h4>Rumus &amp; prosedur</h4><p>Buat satu baris per jenis komponen dan isi part reference, quantity, unit, part name, part number, technical data, serta remarks menurut ISO 7573 (2008). Jumlahkan kuantitas tiap jenis per rakitan; cocokkan nomor referensi dan revisi dengan gambar terkendali menurut ISO 7200 (2004).</p>
<h4>Contoh &amp; latihan</h4><p>BOM: rumah 1 pcs; poros 1 pcs; roda gigi 2 pcs; bantalan 2 pcs; pasak 2 pcs; gasket 1 pcs. Total 9 pcs untuk konfigurasi tersebut. Latihan: lengkapi nomor part, data teknis, remarks, lalu bandingkan jumlah dengan balon.</p>
<h4>Batas Cakupan</h4><p>Membahas isi BOM, bukan pembelian, biaya, stok, atau ERP. Sesuaikan kuantitas contoh dengan konfigurasi produk yang dirilis.</p>
<h4>Keterkaitan</h4><p>BOM menutup alur gambar detail B dan C, perakitan D, serta balon E. Penyajian gambar mesin dapat ditinjau dengan Sato &amp; Hartanto (2003); kelayakan elemen mekanis memerlukan verifikasi desain terpisah.</p>
<h4>Kesalahan umum</h4><p>Jumlah BOM tidak cocok dengan balon atau revisi gambar. Periksa baris demi baris nomor referensi, nomor part, kuantitas, unit, dan revisi sebelum persetujuan.</p>
<p><strong>Sumber:</strong> ISO 7573 (2008); Sato &amp; Hartanto (2003)</p>
</details>
</details>

<details>
<summary><h2>Bab 19: Studi Penutup: Paket Rilis Pompa Sentrifugal Kecil dan Arsip Daftar Isi</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum penyusunan dan pemeriksaan paket rilis produksi pompa sentrifugal kecil, dari gambar detail hingga arsip lembar cetak. Cakupan berfokus pada dokumentasi dan keterlacakan, bukan perancangan hidraulik lengkap, pemilihan material final, atau validasi keselamatan produk.</p>

<details>
<summary><h3>A. Menetapkan Struktur Paket Rilis dan Jenis Gambar</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan susunan dokumen dan hubungan gambar agar paket rilis dapat dibaca dan ditelusuri.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun paket rilis dengan gambar dan dokumen teridentifikasi, berstatus, serta tertaut sebelum diterbitkan ke produksi.</p>
<h4>Poin bahasan</h4><p>Gambar detail impeler, poros, dan rumah; rakitan utama dan sub-rakitan seal mekanis; gambar eksplosi, instalasi, dan daftar dokumen sesuai kebutuhan.</p>
<h4>Definisi &amp; notasi</h4><p>Paket rilis ialah dokumen terkendali untuk membuat, merakit, memeriksa, dan mengidentifikasi produk. Nomor, revisi, status, dan satuan SI seperti mm harus konsisten.</p>
<h4>Rumus &amp; prosedur</h4><p>Susun hierarki pompa lengkap, sub-rakitan, lalu komponen. Beri tiap dokumen nomor unik, identifikasi jenis gambar menurut fungsi, dan tautkan komponen ke gambar induk. ISO 10209 (2022) memberi istilah dokumentasi; ASME Y14.24 (2020) menguraikan jenis dan penerapan gambar rekayasa.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: 1 rakitan utama, 1 sub-rakitan seal, dan 3 komponen khusus memerlukan sedikitnya 5 dokumen gambar. Latihan: susun hierarki dokumen pompa dengan kopling dan alas terpisah.</p>
<h4>Batas Cakupan</h4><p>Tidak menetapkan kapasitas, kurva kinerja, atau desain hidraulik; hal tersebut memerlukan analisis dan validasi perancangan pompa.</p>
<h4>Keterkaitan</h4><p>Struktur dokumen mendasari balon pada subbab B dan C, BOM pada D, serta daftar isi dan arsip pada E dan F.</p>
<h4>Kesalahan umum</h4><p>Jangan gunakan satu nomor untuk beberapa gambar. Gunakan register yang memetakan tiap nomor ke satu judul dan revisi.</p>
<p><strong>Sumber:</strong> ISO 10209 (2022); ASME Y14.24 (2020)</p>
</details>

<details>
<summary><h3>B. Menyusun Gambar Detail Impeler, Poros, dan Rumah</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas kelengkapan gambar detail dan pemeriksaan dimensi komponen utama sebelum rilis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuat tiga gambar detail yang memuat geometri, dimensi fungsional, toleransi, bahan, dan informasi manufaktur untuk pemeriksaan komponen.</p>
<h4>Poin bahasan</h4><p>Pandangan dan potongan; dimensi serta toleransi umum dan pasangan; balon komponen dengan garis penunjuk yang jelas.</p>
<h4>Definisi &amp; notasi</h4><p>Impeler memindahkan energi ke fluida, poros meneruskan torsi, dan rumah membatasi aliran. Gunakan diameter d dalam mm, toleransi dalam mm, serta datum dan kekasaran sesuai rancangan.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan dimensi dari antarmuka; beri toleransi khusus pada fitur kritis dan toleransi umum pada lainnya menurut ISO 2768-1 (1989). Tetapkan pasangan poros-lubang menurut ISO 286-1 (2010), garis menurut ISO 128-20 (1996), arsiran ISO 128-50 (2001), dan balon ISO 6433 (2012). Jangan tetapkan suaian tanpa kebutuhan fungsi dan material yang disahkan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: poros 20 mm dengan toleransi bilateral ±0,02 mm memiliki batas 19,98 sampai 20,02 mm. Latihan: tandai fitur impeler bertoleransi khusus dan jelaskan alasannya.</p>
<h4>Batas Cakupan</h4><p>Tidak menghitung kekuatan poros, keseimbangan impeler, atau proses pengecoran rumah secara tuntas; rujuk dokumen desain dan manufaktur terkait.</p>
<h4>Keterkaitan</h4><p>Dimensi antarmuka menjadi masukan gambar rakitan seal, jumlah komponen BOM, dan pemeriksaan gambar pada daftar rilis.</p>
<h4>Kesalahan umum</h4><p>Jangan beri toleransi ketat pada semua dimensi. Kaitkan toleransi khusus dengan fungsi, kemampuan proses, dan metode inspeksi yang disepakati.</p>
<p><strong>Sumber:</strong> ISO 2768-1 (1989); ISO 286-1 (2010)</p>
</details>

<details>
<summary><h3>C. Mendokumentasikan Sub-rakitan Seal Mekanis</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas keterbacaan susunan, antarmuka, dan identifikasi komponen seal mekanis pada gambar rakitan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuat gambar sub-rakitan seal yang menunjukkan komponen, orientasi, urutan pemasangan, serta antarmuka poros dan rumah.</p>
<h4>Poin bahasan</h4><p>Potongan rakitan untuk memperjelas pasangan permukaan; balon dan garis penunjuk; catatan pemasangan dan antarmuka terkontrol.</p>
<h4>Definisi &amp; notasi</h4><p>Seal mekanis membatasi kebocoran melalui pasangan permukaan yang bergerak relatif. d menyatakan diameter dalam mm, n jumlah komponen; tunjukkan arah pemasangan dengan pandangan atau catatan jelas.</p>
<h4>Rumus &amp; prosedur</h4><p>Gambarkan posisi kerja, tunjukkan komponen tersembunyi melalui potongan, lalu beri balon unik dengan leader line tepat pada komponen menurut ISO 6433 (2012). Cocokkan antarmuka dengan gambar poros dan rumah; bedakan garis tampak, tersembunyi, sumbu, dan arsiran menurut ISO 128-20 (1996) dan ISO 128-50 (2001).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: 1 dudukan, 1 pegas, 1 elemen putar, dan 1 elemen diam memerlukan 4 balon unik; kuantitas pegas ditulis 1. Latihan: susun urutan pemasangan dan tandai bidang kontak yang perlu diperiksa.</p>
<h4>Batas Cakupan</h4><p>Tidak menetapkan elastomer, batas kebocoran, atau uji kinerja seal; tetapkan dalam spesifikasi produk dan prosedur pengujian terpisah.</p>
<h4>Keterkaitan</h4><p>Gambar menjadi induk BOM level seal dan referensi silang pada gambar rakitan pompa lengkap.</p>
<h4>Kesalahan umum</h4><p>Jangan arahkan leader line ke ruang kosong atau beberapa komponen. Gunakan satu balon per item dan cocokkan balon dengan BOM.</p>
<p><strong>Sumber:</strong> ISO 6433 (2012); ISO 128-50 (2001)</p>
</details>

<details>
<summary><h3>D. Menyusun BOM Multi-level dan Memeriksa Konsistensinya</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menyusun BOM bertingkat agar kuantitas dapat ditelusuri dari pompa lengkap ke sub-rakitan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuat BOM multi-level berisi item, kuantitas per induk, satuan, identitas, dan informasi teknis yang konsisten dengan gambar rilis.</p>
<h4>Poin bahasan</h4><p>Level produk, sub-rakitan, dan komponen; kolom referensi, kuantitas, satuan, nama, nomor komponen, data teknis, keterangan; pemeriksaan balon dan kebutuhan.</p>
<h4>Definisi &amp; notasi</h4><p>BOM ialah daftar terstruktur komponen dan bahan produk. q menyatakan kuantitas per rakitan induk dalam satuan tercantum; level menunjukkan hubungan induk-anak.</p>
<h4>Rumus &amp; prosedur</h4><p>Susun kolom menurut ISO 7573 (2008): part reference, quantity, unit, part name, part number, technical data, dan remarks. Hitung kebutuhan total dengan Q = q₁ × q₂ × ... × qₙ sepanjang jalur hierarki. Cocokkan part reference dengan balon ISO 6433 (2012), satuan, dan nomor komponen.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: 1 seal memerlukan 2 cincin, sehingga kebutuhan per pompa 1 × 2 = 2 buah. Latihan: hitung baut untuk 3 pompa jika tiap rakitan utama memakai 4 baut.</p>
<h4>Batas Cakupan</h4><p>BOM gambar tidak menggantikan perencanaan material, biaya, atau persediaan; ERP dan kebijakan stok ditangani proses produksi tersendiri.</p>
<h4>Keterkaitan</h4><p>BOM memakai struktur gambar subbab A sampai C, lalu mendukung daftar dokumen rilis dan pemeriksaan revisi.</p>
<h4>Kesalahan umum</h4><p>Jangan campur kuantitas per sub-rakitan dengan kuantitas per pompa. Nyatakan level induk dan uji perkalian untuk satu produk.</p>
<p><strong>Sumber:</strong> ISO 7573 (2008); ISO 6433 (2012)</p>
</details>

<details>
<summary><h3>E. Membuat Daftar Isi Paket Rilis dan Indeks Revisi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menyusun daftar isi agar penerima dapat memastikan kelengkapan dan status paket rilis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuat drawing list berisi seluruh dokumen rilis, nomor, judul, revisi, ukuran lembar, status, dan keterkaitan produk.</p>
<h4>Poin bahasan</h4><p>Daftar gambar detail dan rakitan; identitas blok judul serta revisi; pencocokan daftar isi dengan BOM dan berkas aktual.</p>
<h4>Definisi &amp; notasi</h4><p>Drawing list ialah register lembar gambar dan dokumen paket. Revisi mengidentifikasi perubahan terkendali; gunakan format nomor dan kode status yang disepakati organisasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Buat satu baris per dokumen; cocokkan nomor, judul, revisi, status, dan ukuran dengan lembar terbit. Terapkan bidang blok judul dan header menurut ISO 7200 (2004), termasuk indeks revisi. Hindari huruf I dan O pada urutan revisi bila aturan sistem mengharuskannya. Pastikan berkas lengkap dan revisinya cocok.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: daftar 5 lembar berisi 3 detail, 1 sub-rakitan seal, dan 1 rakitan utama. Jika daftar menyatakan revisi B tetapi berkas revisi A, tahan paket. Latihan: buat daftar isi berdasarkan struktur subbab A.</p>
<h4>Batas Cakupan</h4><p>Tidak menetapkan alur persetujuan, tanda tangan elektronik, atau manajemen perubahan; ikuti aturan otorisasi internal.</p>
<h4>Keterkaitan</h4><p>Drawing list merangkum subbab A sampai D dan mengindeks pengemasan, pencetakan, serta pengarsipan pada F.</p>
<h4>Kesalahan umum</h4><p>Jangan perbarui gambar tanpa drawing list. Cocokkan register dengan berkas final dalam pemeriksaan rilis yang sama.</p>
<p><strong>Sumber:</strong> ISO 7200 (2004); ISO 5457 (1999)</p>
</details>

<details>
<summary><h3>F. Memeriksa Lembar Cetak dan Mengarsipkan Paket</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memeriksa hasil cetak dan pengarsipan agar salinan rilis terbaca serta dapat ditelusuri.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghasilkan cetakan dan arsip digital yang cocok dengan daftar isi, terbaca pada ukuran lembar yang ditetapkan, dan memiliki revisi benar.</p>
<h4>Poin bahasan</h4><p>Ukuran dan tata letak lembar; skala, garis, teks, dan keterbacaan; penamaan berkas serta rekaman arsip.</p>
<h4>Definisi &amp; notasi</h4><p>Lembar cetak ialah representasi fisik dokumen teknik; arsip rilis ialah salinan terkendali untuk penelusuran. Catat ukuran kertas menurut seri lembar; skala adalah rasio tanpa satuan.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa ukuran, bingkai, zona, dan tata letak menurut ISO 5457 (1999). Cetak pada skala dinyatakan dan ukur dimensi uji dengan penggaris. Cocokkan halaman dan revisi dengan drawing list; simpan PDF final, daftar isi, tanggal rilis, dan identitas paket di lokasi arsip terkendali.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: garis 100 mm pada skala 1:2 seharusnya tercetak 50 mm. Hasil 48 mm menunjukkan penyusutan 4 persen dan tidak layak untuk pengukuran. Latihan: buat daftar pemeriksaan cetak untuk lembar rakitan A3.</p>
<h4>Batas Cakupan</h4><p>Tidak menetapkan retensi arsip menurut hukum atau keamanan penyimpanan; masa simpan, akses, dan pencadangan mengikuti kebijakan organisasi serta ketentuan berlaku.</p>
<h4>Keterkaitan</h4><p>Pemeriksaan cetak menutup alur drawing list subbab E dan mengamankan gambar detail, rakitan, serta BOM sebelumnya.</p>
<h4>Kesalahan umum</h4><p>Opsi penyesuaian halaman dapat mengubah skala. Pilih ukuran lembar benar dan verifikasi dimensi uji sebelum distribusi.</p>
<p><strong>Sumber:</strong> ISO 5457 (1999); Sato &amp; Hartanto (2003)</p>
</details>
</details>
