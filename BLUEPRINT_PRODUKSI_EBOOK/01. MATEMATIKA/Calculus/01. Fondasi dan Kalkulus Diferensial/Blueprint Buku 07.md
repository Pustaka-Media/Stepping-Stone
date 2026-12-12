<h1>Diferensiasi Implisit dan Fungsi Invers: Notasi, Cabang, dan Turunan Invers</h1>
<p><strong>Catatan:</strong> Batas: buku ini menuntaskan teknik diferensiasi lanjutan satu peubah, yaitu penurunan persamaan yang mengikat dua peubah dan penurunan fungsi invers beserta pemilihan cabangnya. Aturan diferensiasi dasar beserta notasinya menjadi milik Buku 04, analisis bentuk kurva dan kemonotonan menjadi milik Buku 06, hampiran linear serta teorema nilai rata-rata menjadi milik Buku 08, dan turunan parsial beserta pembuktian penuh rumus Fx dan Fy menjadi milik Buku 16 serta Buku 17.</p>
<h2>Daftar Bab Buku 07</h2>
<p><strong>Batas Cakupan:</strong> Buku “Diferensiasi Implisit dan Fungsi Invers” menguraikan 21 bab berikut: Bab 1 Diferensiasi Implisit: Dasar Aturan dan Notasi dy/dx; Bab 2 Restriksi Domain, Syarat Kebalikan Fungsi, dan Pengantar Invers; Bab 3 Garis Singgung Tegak dan Uji Garis Vertikal; Bab 4 Turunan Orde Tinggi secara Implisit; Bab 5 Turunan Implisit pada Ekspresi Majemuk dan Campuran; Bab 6 Titik Singular dan Geometri Kurva Implisit; Bab 7 Audit Cabang Implisit: Titik Uji, Singularitas, dan Keluaran Baru; Bab 8 Cabang Utama Invers Trigonometri dan Pemilihannya; Bab 9 Turunan Fungsi Invers melalui Aturan Rantai; Bab 10 Turunan Invers Trigonometri Dasar; Bab 11 Turunan arccot, arcsec, dan arccsc; Bab 12 Komposisi Berlapis dengan Fungsi Invers; Bab 13 Aplikasi Turunan Invers dalam Persamaan Transenden; Bab 14 Aplikasi Implisit dalam Model Fisika dan Ekonomi; Bab 15 Kekonkavan dan Titik Belok pada Kurva Implisit; Bab 16 Turunan Implisit melalui Turunan Parsial; Bab 17 Identitas Implisit dan Pembuktian Sifat Fungsi Invers; Bab 18 Kesalahan Umum Diferensiasi Implisit dan Turunan Invers; Bab 19 Kasus Batas pada Fungsi Invers: Titik Ujung dan Asimtot; Bab 20 Aplikasi Terpadu: Persamaan Implisit dalam Geometri dan Fisika; Bab 21 Studi Kasus: Memverifikasi Hasil Implisit dan Invers dengan Grafik. Kedua puluh satu bab itu seluruhnya menjadi cakupan buku ini. Buku lain dalam rumpun 01. Fondasi dan Kalkulus Diferensial — Buku 04 Turunan dan Aturan Diferensiasi, Buku 05 Aplikasi Turunan dalam Optimasi, Buku 06 Analisis Kualitatif Fungsi, Buku 08 Aproksimasi Linear dan Teorema Nilai Rata-Rata — membahas pokoknya masing-masing dan tidak diulang di sini. Buku 01 sampai Buku 03 pada rumpun yang sama memuat prasyarat yang dipakai, yaitu grafik, limit, dan kekontinuan.</p>
<details>
<summary><h2>Bab 1: Diferensiasi Implisit: Dasar Aturan dan Notasi dy/dx</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan cara menurunkan persamaan yang mengikat x dan y tanpa memisalkan y lebih dahulu, beserta notasi turunan hasil implisit. Aturan turunan yang dipakai sudah dibangun pada Buku 04, sehingga bab ini memusatkan perhatian pada penandaan peubah terikat dan pembacaan hasil.</p>
<details>
<summary><h3>A. Membedakan peubah bebas dan peubah terikat pada persamaan</h3></summary>
<p><strong>Catatan:</strong> Tekankan bahwa peubah terikat harus diturunkan dengan aturan rantai.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menandai peubah bebas dan terikat serta menjelaskan pengaruhnya pada bentuk turunan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pengertian peubah terikat sebagai peubah yang nilainya ditentukan persamaan</li>
<li>Penulisan y = y(x) sebagai penanda bahwa y bergantung pada x</li>
<li>Contoh x² + y² = 25 yang menetapkan y secara tersirat</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah bebas adalah peubah yang nilainya dipilih, biasanya x. Peubah terikat adalah peubah yang nilainya ditentukan oleh persamaan, biasanya y. Diferensiasi implisit adalah penurunan kedua ruas persamaan terhadap peubah bebas dengan memperlakukan peubah terikat sebagai fungsi dari peubah itu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama tandai peubah bebas dan terikat, lalu turunkan kedua ruas terhadap peubah bebas dengan aturan rantai pada setiap suku yang memuat peubah terikat, kemudian kumpulkan suku ber-dy/dx, misalnya x² + y² = 25 memberi 2x + 2y·dy/dx = 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: dari x² + y² = 25 diperoleh dy/dx = −x/y, sehingga di titik (3, 4) kemiringannya −3/4 = −0,75. Latihan: tentukan dy/dx dari x² + xy = 6.</p>
<h4>Batas Cakupan</h4>
<p>Memakai aturan turunan yang ada; aturan rantai dirujuk ke Buku 04 Bab 3, turunan parsial ke Bab 16.</p>
<h4>Keterkaitan</h4>
<p>Memakai notasi fungsi Buku 01 Bab 15 dan aturan rantai Buku 04 Bab 3, lalu menjadi dasar Subbab B–E. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §3.5; Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §3.8.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap y tetapan, padahal y bergantung pada x dan harus diturunkan dengan aturan rantai.</p>
</details>
<details>
<summary><h3>B. Menerapkan aturan rantai pada suku yang memuat y</h3></summary>
<p><strong>Catatan:</strong> Pastikan setiap turunan suku yang memuat y menyertakan faktor dy/dx.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menurunkan yⁿ, sin y, dan eʸ terhadap x dengan menyertakan faktor dy/dx.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Hasil turunan y^n terhadap x sebesar n y^{n−1} dy/dx</li>
<li>Hasil turunan sin y sebesar cos y · dy/dx dan e^y sebesar e^y · dy/dx</li>
<li>Contoh x³ + y³ = 9 yang memberi 3x² + 3y² dy/dx = 0</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Faktor dy/dx adalah penanda bahwa peubah terikat diturunkan terhadap peubah bebas. Setiap turunan fungsi yang memuat y menghasilkan faktor itu sebagai akibat aturan rantai.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama turunkan bagian luarnya terhadap y, lalu kalikan hasilnya dengan dy/dx, kemudian kumpulkan semua suku yang memuat faktor itu, misalnya y³ menjadi 3y² dy/dx dan sin y menjadi cos y dy/dx.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: x³ + y³ = 9 memberi dy/dx = −x²/y², sehingga di titik (2, 1) kemiringannya −4. Latihan: tentukan dy/dx dari x² + sin y = 4.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada fungsi elementer yang turunannya telah dikenal; pola yang sama berlaku untuk fungsi lebih rumit.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab A dan menjadi bahan Subbab C serta D. Sumber: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §3.8; Pembanding: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), 2e (2025), §2.7.</p>
<h4>Kesalahan umum</h4>
<p>Menurunkan y³ sebagai 3y² tanpa faktor dy/dx.</p>
</details>
<details>
<summary><h3>C. Notasi dan pembacaan hasil turunan implisit</h3></summary>
<p><strong>Catatan:</strong> Jaga konsistensi notasi dan pastikan titik evaluasi terletak pada kurva.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menulis turunan implisit dengan notasi dy/dx atau y′ serta menjelaskan kemunculan kedua peubah.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Dua notasi yang setara: dy/dx dan y′(x)</li>
<li>Hasil implisit yang memuat x dan y sekaligus, berbeda dari hasil eksplisit</li>
<li>Contoh dy/dx = −x/y yang memerlukan nilai x dan y untuk menghitung kemiringan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Notasi dy/dx menandakan turunan y terhadap x, sedangkan y′ menandakan hal yang sama dengan penulisan lebih ringkas. Hasil turunan implisit disebut bentuk campuran karena masih memuat kedua peubah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama tuliskan hasil dengan satu notasi secara konsisten, sederhanakan pecahannya, lalu evaluasi pada pasangan (x, y) di kurva; misalnya dy/dx = −x/y di (3, 4) bernilai −0,75.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari x² + xy = 6 diperoleh dy/dx = −(2x + y)/x. Di titik (2, 1), yang terletak pada kurva, kemiringannya −5/2. Latihan: hitung kemiringan x² + y² = 25 di titik (4, 3).</p>
<h4>Batas Cakupan</h4>
<p>Notasi turunan orde tinggi tidak dibahas rinci; pembahasannya terdapat pada Bab 4.</p>
<h4>Keterkaitan</h4>
<p>Memakai notasi turunan Buku 04 Bab 1 dan menjadi bahan pemeriksaan Subbab D. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §3.5; Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §3.8.</p>
<h4>Kesalahan umum</h4>
<p>Mencampur notasi dy/dx dan y′ dalam satu persamaan tanpa alasan.</p>
</details>
<details>
<summary><h3>D. Memeriksa hasil dengan penurunan eksplisit</h3></summary>
<p><strong>Catatan:</strong> Saat membandingkan turunan, gunakan cabang dan titik yang sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memeriksa turunan implisit dengan menyelesaikan y secara eksplisit bila memungkinkan, lalu membandingkan hasilnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penyelesaian y secara eksplisit pada persamaan yang dapat diselesaikan</li>
<li>Perbandingan hasil implisit dan hasil eksplisit pada titik yang sama</li>
<li>Contoh x² + y² = 25 yang dapat diselesaikan menjadi dua cabang</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pemeriksaan eksplisit adalah cara memastikan hasil implisit dengan menyelesaikan peubah terikat lebih dahulu. Cara ini hanya dapat dipakai bila persamaannya memang dapat diselesaikan, dan hasilnya harus sama pada cabang yang sesuai.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama selesaikan y sebagai fungsi x, lalu turunkan hasilnya dengan aturan biasa, kemudian bandingkan nilainya di satu titik dengan hasil implisit, misalnya y = √(25 − x²) memberi y′ = −x/√(25 − x²) yang sama dengan −x/y.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada x² + y² = 25 cabang atas memberi y′ = −x/√(25 − x²); di titik (3, 4) hasilnya −0,75, sama dengan hasil implisit. Latihan: periksa hasil implisit x² + xy = 6 dengan cara eksplisit.</p>
<h4>Batas Cakupan</h4>
<p>Berlaku bila peubah terikat dapat dinyatakan eksplisit; pada x³ + y³ = 9 gunakan titik uji, bukan penyelesaian penuh.</p>
<h4>Keterkaitan</h4>
<p>Memakai penyelesaian persamaan Buku 01 Bab 9 dan menjadi bahan pemeriksaan Bab 21. Sumber: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), 2e (2025), §2.7; Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §3.5.</p>
<h4>Kesalahan umum</h4>
<p>Membandingkan hasil implisit dengan cabang yang salah sehingga perbedaan tanda dianggap kesalahan hitung.</p>
</details>
<details>
<summary><h3>E. Kasus batas: persamaan yang tidak dapat diselesaikan secara eksplisit</h3></summary>
<p><strong>Catatan:</strong> Bedakan kegunaan diferensiasi implisit dari klaim bahwa persamaan mustahil diselesaikan eksplisit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan penggunaan diferensiasi implisit ketika y tidak mudah dinyatakan sebagai fungsi eksplisit x.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Contoh x³ + y³ = 6xy yang tidak memberi satu rumus y tunggal</li>
<li>Contoh sin(xy) = x yang mengikat kedua peubah secara campuran</li>
<li>Alasan diferensiasi implisit tidak memerlukan bentuk eksplisit</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Persamaan tak terselesaikan adalah persamaan yang tidak dapat diubah menjadi satu rumus y = f(x) yang tunggal. Diferensiasi implisit tidak memerlukan bentuk itu, karena hanya memakai kenyataan bahwa y bergantung pada x.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Turunkan kedua ruas dan kumpulkan suku yang memuat y′; misalnya sin(xy) = x memberi cos(xy)(y + xy′) = 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: dari x³ + y³ = 6xy diperoleh y′ = (6y − 3x²)/(3y² − 6x), selama 3y² − 6x ≠ 0; pada titik (3, 3) yang memenuhi 3³ + 3³ = 6(3)(3), nilainya y′ = (18 − 27)/(27 − 18) = −1. Latihan: tentukan y′ dari sin(xy) = x di (0, 1) (hasilnya 1).</p>
<h4>Batas Cakupan</h4>
<p>Keberadaan cabang tidak dibahas formal; pemilihan cabang melalui titik uji ada di Bab 7 dan geometri kurva di Bab 6.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 1 dan menyiapkan pembahasan cabang pada Bab 2 serta Bab 7. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §3.5; Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §3.8.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap diferensiasi implisit tidak sah hanya karena y tidak mudah dinyatakan eksplisit.</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Restriksi Domain, Syarat Kebalikan Fungsi, dan Pengantar Invers</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyiapkan jalan menuju turunan fungsi invers dengan menetapkan lebih dahulu kapan sebuah fungsi memiliki invers. Pemeriksaan itu bertumpu pada satu sifat, yaitu tidak ada dua nilai masukan yang menghasilkan keluaran sama, dan pada penyesuaian domain yang membuat sifat tersebut terpenuhi.</p>
<details>
<summary><h3>A. Syarat fungsi memiliki invers</h3></summary>
<p><strong>Catatan:</strong> Tekankan sifat satu-satu sebagai syarat fungsi memiliki invers pada domainnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memeriksa keberadaan invers dengan membuktikan bahwa keluaran sama mengharuskan masukan sama.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Syarat satu-satu sebagai syarat perlu dan cukup adanya invers</li>
<li>Pemeriksaan melalui grafik: setiap garis mendatar memotong paling banyak sekali</li>
<li>Contoh y = x² yang gagal dan y = x³ yang berhasil</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Fungsi satu-satu adalah fungsi yang memenuhi: bila f(a) = f(b) maka a = b. Hanya fungsi satu-satu yang memiliki invers pada seluruh domainnya, karena invers harus memberi satu jawaban untuk setiap keluaran.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama ambil sebarang dua masukan a dan b dengan f(a) = f(b), lalu buktikan a = b, kemudian periksa hasilnya pada grafik dengan uji garis mendatar, misalnya y = x² gagal karena f(−2) = f(2) = 4.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: f(x) = x³ satu-satu sehingga mempunyai invers, sedangkan g(x) = x² tidak satu-satu pada seluruh garis bilangan. Latihan: periksa apakah h(x) = 2x + 5 satu-satu.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulang pengertian fungsi dan komposisi dari Buku 01; fokus pada syarat satu-satu sebagai dasar invers.</p>
<h4>Keterkaitan</h4>
<p>Memakai pengertian fungsi Buku 01 Bab 15 dan menjadi dasar Subbab B–E. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §1.5; Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §1.4.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan fungsi memiliki invers hanya dari perilakunya pada satu bagian grafik, tanpa memeriksa seluruh domain.</p>
</details>
<details>
<summary><h3>B. Restriksi domain agar fungsi memiliki invers</h3></summary>
<p><strong>Catatan:</strong> Tekankan bahwa restriksi harus menghasilkan fungsi satu-satu dan inversnya memiliki domain serta daerah hasil yang tepat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memilih restriksi domain agar fungsi tidak satu-satu menjadi satu-satu, lalu menentukan domain dan daerah hasilnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Restriksi y = x² pada [0, ∞) atau pada (−∞, 0]</li>
<li>Restriksi fungsi trigonometri pada satu periode atau setengah periode</li>
<li>Penulisan domain dan rentang hasil restriksi secara berpasangan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Restriksi domain adalah pembatasan daerah asal agar fungsi menjadi satu-satu. Setelah dibatasi, fungsi itu memiliki invers pada daerah hasil yang bersesuaian.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama tentukan selang tempat fungsi monoton, lalu pilih satu selang sebagai domain baru, kemudian hitung daerah hasilnya, misalnya y = x² pada [0, ∞) mempunyai invers y = √x dengan daerah hasil [0, ∞).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: y = x² pada [0, ∞) memberi invers √x, sedangkan pada (−∞, 0] memberi invers −√x. Latihan: tentukan restriksi domain y = x² − 4x + 3 agar memiliki invers.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada pemilihan restriksi; grafik dirujuk ke Buku 02, sedangkan cabang invers trigonometri dibahas pada Bab 8.</p>
<h4>Keterkaitan</h4>
<p>Kemonotonan Buku 06 Bab 3 membantu menentukan selang restriksi yang layak. Sumber: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §1.4; Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §1.5.</p>
<h4>Kesalahan umum</h4>
<p>Memilih selang yang masih memuat dua nilai dengan keluaran sama, sehingga restriksi tetap tidak satu-satu.</p>
</details>
<details>
<summary><h3>C. Sifat cermin grafik fungsi dan inversnya</h3></summary>
<p><strong>Catatan:</strong> Jelaskan pencerminan terhadap garis y = x melalui pertukaran koordinat titik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan pencerminan grafik fungsi dan inversnya terhadap garis y = x serta menggunakannya untuk memeriksa hasil.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Hubungan titik (a, b) pada grafik f dan titik (b, a) pada grafik inversnya</li>
<li>Pencerminan terhadap garis y = x sebagai akibat pertukaran peran peubah</li>
<li>Contoh grafik y = x² pada [0, ∞) dan y = √x</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Sifat cermin adalah sifat grafik invers yang diperoleh dengan menukar koordinat setiap titik. Pencerminannya terhadap garis y = x karena peran masukan dan keluaran bertukar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama ambil beberapa titik pada grafik asal, lalu tukar koordinatnya, kemudian gambar titik-titik hasilnya, misalnya (2, 4) pada y = x² berpadanan dengan (4, 2) pada y = √x.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: grafik y = √x adalah cermin y = x² pada [0, ∞) terhadap garis y = x, dan keduanya berpotongan di titik (0, 0) serta (1, 1). Latihan: gambar grafik invers y = x³ beserta cerminnya.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulang transformasi grafik Buku 02; sifat cermin digunakan untuk memeriksa hasil.</p>
<h4>Keterkaitan</h4>
<p>Pencerminan merujuk pada Buku 02 Bab 8 dan menjadi alat pemeriksaan pada Bab 21. Sumber: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), 2e (2025), §2.6; Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §1.5.</p>
<h4>Kesalahan umum</h4>
<p>Mencerminkan grafik terhadap sumbu x atau sumbu y, bukan garis y = x.</p>
</details>
<details>
<summary><h3>D. Domain dan daerah hasil invers</h3></summary>
<p><strong>Catatan:</strong> Pastikan domain dan daerah hasil invers ditukar, termasuk batas yang membatasi rumus invers.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan domain dan daerah hasil invers dengan menukar keduanya dari fungsi asal serta memeriksa batasnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pertukaran domain dan daerah hasil antara f dan f⁻¹</li>
<li>Pemeriksaan batas yang muncul, misalnya akar yang menuntut masukan tak negatif</li>
<li>Contoh f(x) = √(x − 3) dengan domain [3, ∞) dan daerah hasil [0, ∞)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Domain invers adalah daerah hasil fungsi asal, dan daerah hasil invers adalah domain fungsi asal. Karena itu batas yang tadinya membatasi keluaran berubah menjadi batas masukan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama tentukan domain dan daerah hasil f, lalu tukar keduanya untuk f⁻¹, kemudian periksa apakah rumus inversnya memang hanya terdefinisi pada daerah hasil itu, misalnya f(x) = √(x − 3) berdomain [3, ∞) dan berdaerah hasil [0, ∞) sehingga f⁻¹(x) = x² + 3 berdomain [0, ∞).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: f(x) = √(x − 3) mempunyai invers x² + 3 yang hanya sah untuk x ≥ 0, bukan untuk seluruh garis bilangan. Latihan: tentukan domain dan daerah hasil invers f(x) = 1/(x − 2).</p>
<h4>Batas Cakupan</h4>
<p>Notasi f⁻¹ dan 1/f tidak dibahas panjang; pembedaan dirujuk ke Buku 01 Bab 16.</p>
<h4>Keterkaitan</h4>
<p>Penetapan domain merujuk pada Buku 01 Bab 12 dan mendukung pemeriksaan pada Bab 19. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §1.5; Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §1.4.</p>
<h4>Kesalahan umum</h4>
<p>Menuliskan invers √(x − 3) sebagai x² + 3 tanpa membatasi domainnya pada x ≥ 0.</p>
</details>
<details>
<summary><h3>E. Kasus batas: fungsi yang tidak memiliki invers pada domain manapun yang wajar</h3></summary>
<p><strong>Catatan:</strong> Bedakan kegagalan memiliki invers pada domain asal dari keberadaan invers setelah pembatasan ke cabang monoton.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menunjukkan bahwa fungsi tidak satu-satu pada domain asal, menjelaskan pembatasan ke cabang, dan menyebutkan cabang yang digunakan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Contoh fungsi periodik yang selalu berulang pada setiap selang cukup lebar</li>
<li>Contoh fungsi dengan dua puncak berdekatan yang sulit dipisahkan</li>
<li>Kesimpulan bahwa inversnya hanya dapat didefinisikan per cabang</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Fungsi tanpa invers global adalah fungsi yang tidak satu-satu pada domain alaminya karena nilainya berulang atau berbalik arah. Pada fungsi semacam itu, invers hanya dapat didefinisikan secara lokal per cabang pada selang tempat fungsi bersifat monoton, dengan menyebut cabangnya secara tegas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama periksa apakah ada selang tempat fungsi monoton, lalu bila tidak ada tetapkan bahwa inversnya hanya berlaku per cabang, kemudian sebut cabangnya pada setiap pemakaian, misalnya sin x hanya terbalikkan pada selang selebar setengah periode.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: sin x tidak mempunyai invers pada seluruh garis bilangan dan hanya dapat dibalik pada selang seperti [−π/2, π/2]; fungsi dengan dua puncak berdekatan hanya terbalikkan pada salah satu lengkungnya. Latihan: tentukan dua cabang yang mungkin untuk invers cos x.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada keberadaan cabang; pemilihan cabang utama invers trigonometri dibahas pada Bab 8.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menutup Bab 2 dan menyiapkan Bab 8 serta Bab 9. Sumber: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §1.4; Pembanding: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), 2e (2025), §2.6.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap fungsi periodik memiliki invers pada satu periode penuh, padahal keluaran yang sama dapat berasal dari beberapa masukan.</p>
</details>
</details>
<details>
<summary><h2>Bab 3: Garis Singgung Tegak dan Uji Garis Vertikal</h2></summary>
<p><strong>Catatan:</strong> Bab ini menangani dua keadaan yang mudah tertukar: garis singgung tegak pada kurva implisit dan kegagalan uji garis vertikal. Keduanya membuat rumus dy/dx tidak dapat dipakai, tetapi sebabnya berbeda, sehingga cara memeriksanya pun berbeda.</p>
<details>
<summary><h3>A. Garis singgung tegak dari penyebut nol pada dy/dx</h3></summary>
<p><strong>Catatan:</strong> Bedakan penyebut nol dengan pembilang tak nol—yang dapat menandai garis singgung tegak—dari titik singular.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengenali garis singgung tegak dari turunan implisit dan membedakannya dari titik yang tidak terturunkan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penyebut dy/dx yang nol sebagai penanda garis singgung tegak</li>
<li>Contoh x² + y² = 25 di titik (±5, 0) yang bergaris singgung tegak</li>
<li>Pembedaan garis singgung tegak dari titik singular</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Garis singgung tegak adalah garis singgung yang sejajar sumbu y, sehingga kemiringannya tidak berhingga. Pada kurva implisit keadaan itu muncul ketika penyebut hasil dy/dx bernilai nol sementara pembilangnya tidak.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama hitung dy/dx, lalu periksa titik tempat penyebutnya nol, kemudian periksa apakah pembilangnya juga nol di titik itu, misalnya x² + y² = 25 memberi dy/dx = −x/y yang penyebutnya nol di y = 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada x² + y² = 25 titik (5, 0) dan (−5, 0) bergaris singgung tegak x = 5 dan x = −5, sedangkan di (3, 4) garis singgungnya miring dengan kemiringan −0,75. Latihan: tentukan titik bergaris singgung tegak pada x² + 4y² = 16.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada garis singgung tegak di titik reguler; kasus pembilang dan penyebut sama-sama nol dibahas pada Bab 6.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai dy/dx dari Bab 1 Subbab A dan mendukung Subbab B serta C. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §3.5; Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §3.8.</p>
<h4>Kesalahan umum</h4>
<p>Menyebut garis singgung tegak sebagai kemiringan nol, padahal kemiringan nol menghasilkan garis mendatar.</p>
</details>
<details>
<summary><h3>B. Uji garis vertikal dan maknanya</h3></summary>
<p><strong>Catatan:</strong> Terapkan uji garis vertikal berdasarkan banyaknya perpotongan untuk setiap nilai x.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menggunakan uji garis vertikal untuk menentukan apakah kurva merupakan grafik fungsi dan menjelaskan implikasinya bagi dy/dx.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Aturan uji garis vertikal: setiap garis tegak memotong kurva paling banyak sekali</li>
<li>Contoh lingkaran yang gagal uji garis vertikal sehingga bukan grafik fungsi</li>
<li>Akibatnya: kurva semacam itu hanya dapat ditangani per cabang atau secara implisit</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Uji garis vertikal adalah pemeriksaan apakah setiap garis tegak memotong kurva paling banyak sekali. Kurva yang gagal uji itu bukan grafik fungsi, sehingga tidak dapat ditulis sebagai y = f(x) tunggal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama gambar beberapa garis tegak pada kurva, lalu hitung jumlah perpotongannya, kemudian simpulkan apakah kurva itu grafik fungsi, misalnya lingkaran x² + y² = 25 dipotong dua kali oleh garis tegak di antara −5 dan 5.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: lingkaran x² + y² = 25 gagal uji garis vertikal, sedangkan parabola y = x² lolos. Latihan: periksa apakah kurva y² = x + 1 merupakan grafik fungsi.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulang konsep fungsi Buku 01 Bab 15; uji garis vertikal digunakan untuk memeriksa kurva sebelum menetapkan cabang.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai konsep fungsi Buku 01 Bab 15 dan mendukung Subbab C. Sumber: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §1.4; Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §1.5.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan kurva bukan fungsi hanya dari bentuknya; yang menentukan ialah jumlah perpotongan dengan garis vertikal.</p>
</details>
<details>
<summary><h3>C. Kegagalan uji garis vertikal dan penanganan per cabang</h3></summary>
<p><strong>Catatan:</strong> Nyatakan cabang dan domainnya sebelum menentukan turunan agar tanda kemiringan jelas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memecah kurva yang gagal uji garis vertikal menjadi cabang fungsi dan menentukan dy/dx tiap cabang.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemecahan lingkaran menjadi cabang atas dan cabang bawah</li>
<li>Penetapan dy/dx per cabang beserta tanda kemiringannya</li>
<li>Contoh x² + y² = 25 pada cabang atas dan bawah</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Cabang fungsi adalah potongan kurva yang lolos uji garis vertikal. Setiap cabang dapat ditulis sebagai fungsi, sehingga turunannya dapat dihitung dengan dy/dx pada cabang itu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama pecah kurva pada titik bergaris singgung tegak, lalu tulis setiap cabang sebagai fungsi, kemudian hitung turunannya, misalnya lingkaran terpecah menjadi y = √(25 − x²) dan y = −√(25 − x²).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada x² + y² = 25 cabang atas memberi dy/dx = −x/√(25 − x²) dan cabang bawah memberi dy/dx = x/√(25 − x²), sehingga di x = 3 kemiringannya berlawanan tanda. Latihan: pecah y² = x + 1 menjadi cabang-cabangnya beserta turunannya.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada kurva dua cabang; pola untuk lebih banyak cabang dan pemeriksaannya dibahas pada Bab 7.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menggabungkan Subbab A dan B serta menjadi bahan pemeriksaan Bab 21. Sumber: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), 2e (2025), §2.7; Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §3.5.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung dy/dx tanpa menyebut cabang, sehingga tanda kemiringan di titik tertentu tidak jelas.</p>
</details>
<details>
<summary><h3>D. Persamaan garis singgung pada titik bergaris singgung tegak</h3></summary>
<p><strong>Catatan:</strong> Bedakan persamaan garis singgung miring dan tegak, lalu verifikasi titik singgungnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menuliskan garis singgung tegak maupun miring pada kurva implisit dan memeriksanya melalui titik singgung.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penulisan x = a untuk garis singgung tegak di titik (a, b)</li>
<li>Penulisan y − b = m(x − a) untuk garis singgung miring</li>
<li>Contoh garis singgung lingkaran di (3, 4) dan di (5, 0)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Persamaan garis singgung adalah persamaan garis yang menyentuh kurva di satu titik dan sejajar arah kurva di titik itu. Pada titik bergaris singgung tegak bentuknya x = a, sedangkan pada titik biasa bentuknya memakai kemiringan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung kemiringan di titik singgung, lalu pilih bentuk persamaan sesuai kemiringannya dan periksa titik tersebut. Pada (3, 4) di lingkaran x² + y² = 25, diperoleh y − 4 = −0,75(x − 3).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada x² + y² = 25, garis singgung di (3, 4) adalah y = −0,75x + 6,25, sedangkan di (5, 0) bergaris singgung tegak x = 5. Latihan: tentukan persamaan garis singgung x² + 4y² = 16 di titik (4, 0).</p>
<h4>Batas Cakupan</h4>
<p>Menggunakan bentuk persamaan garis dari Buku 01 Bab 19 tanpa mengulang penurunannya.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab A untuk menentukan titik dengan garis singgung tegak. Sumber: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §3.8; Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §3.5.</p>
<h4>Kesalahan umum</h4>
<p>Memakai bentuk y = mx + c untuk garis tegak, sehingga garis tersebut tidak dapat dituliskan.</p>
</details>
<details>
<summary><h3>E. Kasus batas: titik dengan pembilang dan penyebut sama-sama nol</h3></summary>
<p><strong>Catatan:</strong> Tekankan bahwa bentuk 0/0 tidak menentukan kemiringan dan memerlukan pemeriksaan lanjutan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menemukan titik dengan dy/dx berbentuk 0/0 dan menjelaskan perlunya pemeriksaan tambahan untuk menentukan kemiringan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Contoh kurva dengan titik 0/0 pada rumus turunannya</li>
<li>Dua kemungkinan bentuk di titik itu: simpul atau titik teratur dengan arah khusus</li>
<li>Perlunya pemeriksaan lanjutan melalui limit atau bentuk kurva</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Bentuk 0/0 pada dy/dx menandakan bahwa rumus turunan tidak memberi jawaban di titik itu. Keadaannya disebut titik singular, dan penetapan arah kurva di sana memerlukan pemeriksaan lain.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama cari titik tempat pembilang dan penyebut keduanya nol, lalu periksa apakah titik itu terletak pada kurva, kemudian tetapkan perlunya pemeriksaan lanjutan, misalnya kurva y² = x³ mempunyai dy/dx = 3x²/(2y) yang berbentuk 0/0 di titik asal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada y² = x³ titik asal memberi 0/0 dan kurvanya membentuk puncak tajam, sedangkan pada x² + y² = 25 tidak ada titik 0/0. Latihan: periksa apakah titik asal pada y² = x⁴ merupakan titik singular.</p>
<h4>Batas Cakupan</h4>
<p>Berhenti pada pengenalan keadaan 0/0; penggolongan simpul dan puncak tajam dibahas pada Bab 6.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menutup Bab 3 dan menjadi pintu masuk Bab 6. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §3.5; Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §3.8.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap kemiringan di titik 0/0 sama dengan nol, padahal bentuk 0/0 tidak menentukan nilai hasil bagi.</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Turunan Orde Tinggi secara Implisit</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghitung turunan kedua dan seterusnya dari persamaan implisit dengan tetap mengganti turunan orde sebelumnya yang sudah diketahui. Pekerjaannya menuntut disiplin notasi, karena setiap penurunan menambah satu lapis turunan yang harus ditulis dan diganti dengan benar.</p>
<details>
<summary><h3>A. Notasi turunan kedua dan ketiga pada persamaan implisit</h3></summary>
<p><strong>Catatan:</strong> Jaga notasi turunan berorde tinggi dan perlakukan y sebagai fungsi saat menurunkan terhadap x.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menuliskan turunan implisit kedua dan ketiga secara konsisten serta menjelaskan lambangnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Dua notasi turunan kedua: d²y/dx² dan y″</li>
<li>Penulisan turunan ketiga dan seterusnya beserta batas pemakaiannya</li>
<li>Contoh penulisan d²y/dx² dari x² + y² = 25</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Turunan kedua adalah turunan dari turunan pertama, ditulis d²y/dx² atau y″. Turunan ketiga ditulis d³y/dx³ atau y‴, dan seterusnya, walaupun dalam prakteknya jarang melewati orde ketiga.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama tulis hasil turunan pertama dengan rapi, lalu turunkan hasil itu terhadap x sambil memperlakukan y sebagai fungsi, kemudian sederhanakan dan ganti dy/dx dengan hasil sebelumnya, misalnya x² + y² = 25 memberi y′ = −x/y.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: dari x² + y² = 25 diperoleh y″ = −(y − x y′)/y², yang setelah penggantian y′ = −x/y menjadi −(x² + y²)/y³ = −25/y³. Latihan: tuliskan y″ dari x² + xy = 6.</p>
<h4>Batas Cakupan</h4>
<p>Mencakup turunan hingga orde ketiga; turunan orde tinggi untuk deret dibahas pada Buku 08.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai notasi turunan Bab 1 Subbab C dan menjadi dasar Subbab B sampai E. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §3.5; Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §3.8.</p>
<h4>Kesalahan umum</h4>
<p>Menuliskan d²y/dx² sebagai (dy/dx)², sehingga makna lambangnya berubah.</p>
</details>
<details>
<summary><h3>B. Mengganti turunan pertama yang sudah diketahui</h3></summary>
<p><strong>Catatan:</strong> Ganti setiap y′ dengan hasil turunan pertama sebelum menyajikan turunan kedua.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengganti dy/dx dalam hasil turunan kedua dengan turunan pertama, lalu menyederhanakan hasilnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penggantian dy/dx pada hasil turunan kedua sebagai langkah wajib</li>
<li>Penyederhanaan bentuk akhir agar hanya memuat x dan y</li>
<li>Contoh penggantian pada x² + y² = 25 yang memberi y″ = −25/y³</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Penggantian adalah langkah memasukkan hasil turunan pertama ke dalam hasil turunan kedua. Tanpa langkah ini, jawaban masih memuat dy/dx dan belum dinyatakan dalam peubah aslinya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama turunkan hasil pertama untuk memperoleh bentuk yang masih memuat y′, lalu ganti setiap y′ dengan hasil turunan pertama, kemudian sederhanakan, misalnya y″ = −(y − x(−x/y))/y² menjadi −25/y³.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada x² + y² = 25 hasil akhirnya y″ = −25/y³, sehingga di titik (3, 4) nilainya −25/64 ≈ −0,391. Latihan: tentukan y″ dari x² + y² = 16 di titik (2, 2√3).</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada penggantian y′; ulangi hingga bersih bila masih muncul, tanpa menambahkan aturan baru.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab A dan menjadi bahan Subbab C. Sumber: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §3.8; Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §3.5.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan dy/dx dalam jawaban akhir sehingga hasilnya tidak dapat dihitung di titik tertentu.</p>
</details>
<details>
<summary><h3>C. Turunan kedua tanpa menyelesaikan dy/dx terlebih dahulu</h3></summary>
<p><strong>Catatan:</strong> Periksa kembali tanda saat menyubstitusikan y′ ke persamaan turunan kedua.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menurunkan persamaan dua kali secara langsung, lalu menentukan dy/dx dan d²y/dx² dari sistem yang diperoleh.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penurunan langsung persamaan asal dua kali berturut-turut</li>
<li>Penyelesaian dua persamaan: satu untuk dy/dx dan satu untuk d²y/dx²</li>
<li>Contoh x³ + y³ = 9 yang diturunkan dua kali</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Penurunan langsung adalah cara menurunkan persamaan asal dua kali tanpa memisahkan dy/dx lebih dahulu. Cara ini menghasilkan dua persamaan yang diselesaikan bertahap.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Turunkan persamaan asal dua kali: x³ + y³ = 9 memberi 3x² + 3y²y′ = 0 dan 6x + 6y(y′)² + 3y²y″ = 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari x³ + y³ = 9 diperoleh y′ = −x²/y² dan y″ = −2x/y² − 2x⁴/y⁵, sehingga di titik (2, 1) nilainya −36. Latihan: tentukan y″ dari x³ + y³ = 16 di titik (2, 2) dengan cara langsung.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membandingkan efisiensi kedua cara secara panjang; keduanya sah dan pemilihannya disesuaikan dengan bentuk persamaan.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memberi cara alternatif terhadap Subbab B dan menjadi bahan pemeriksaan Subbab D. Sumber: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), 2e (2025), §2.7; Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §3.5.</p>
<h4>Kesalahan umum</h4>
<p>Lupa menurunkan faktor y′ pada suku hasil kali, sehingga suku y″ hilang.</p>
</details>
<details>
<summary><h3>D. Pemeriksaan hasil turunan kedua melalui bentuk eksplisit</h3></summary>
<p><strong>Catatan:</strong> Bandingkan turunan kedua implisit dengan hasil eksplisit hanya pada persamaan yang dapat diselesaikan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memverifikasi turunan kedua implisit melalui bentuk eksplisit jika persamaan memungkinkan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penurunan kedua bentuk eksplisit y = √(25 − x²)</li>
<li>Perbandingan hasil dengan bentuk implisit −25/y³</li>
<li>Contoh pemeriksaan pada titik (3, 4)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pemeriksaan eksplisit orde kedua adalah cara memastikan hasil implisit orde kedua dengan menurunkan dua kali bentuk eksplisitnya. Hasilnya harus sama dengan bentuk implisit pada cabang yang sesuai.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama selesaikan y secara eksplisit, lalu turunkan dua kali, kemudian bandingkan nilainya di satu titik dengan hasil implisit, misalnya y = √(25 − x²) memberi y″ = −25/(25 − x²)^{3/2}.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada x² + y² = 25 di titik (3, 4) bentuk implisit memberi −25/64 ≈ −0,391 dan bentuk eksplisit memberi −25/64 pula. Latihan: periksa hasil turunan kedua x² + y² = 16 di titik (2, 2√3).</p>
<h4>Batas Cakupan</h4>
<p>Hanya untuk persamaan yang dapat diselesaikan eksplisit; persamaan lain diperiksa dengan titik uji pada grafik, seperti di Bab 21.</p>
<h4>Keterkaitan</h4>
<p>Memakai pemeriksaan Bab 1 Subbab D dan menyiapkan verifikasi di Bab 21. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.5; Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §3.8.</p>
<h4>Kesalahan umum</h4>
<p>Turunkan bentuk eksplisit dua kali agar yang dibandingkan benar-benar turunan kedua.</p>
</details>
<details>
<summary><h3>E. Kasus batas: turunan kedua yang tidak terdefinisi di titik tertentu</h3></summary>
<p><strong>Catatan:</strong> Bedakan penyebut nol dari turunan kedua yang tak terdefinisi serta dari titik singular.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menemukan titik tempat turunan kedua implisit tak terdefinisi dan menjelaskan kaitannya dengan garis singgung tegak atau titik singular.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penyebut hasil turunan kedua yang nol di titik tertentu</li>
<li>Contoh x² + y² = 25 di titik (±5, 0) yang turunan keduanya tidak terdefinisi</li>
<li>Pembedaan keadaan tak terdefinisi karena garis singgung tegak dan karena titik singular</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Turunan kedua tidak terdefinisi di titik tempat bentuk hasilnya memuat pembagian oleh nol. Pada kurva implisit keadaan itu biasanya berimpit dengan garis singgung tegak atau dengan titik singular.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periksa penyebut turunan kedua dan cari titik pada kurva yang membuatnya nol. Penyebut nol menunjukkan rumus turunan kedua tidak terdefinisi di titik itu, tetapi tidak dengan sendirinya membuktikan garis singgung tegak atau titik singular. Untuk x² + y² = 25, y″ = −25/y³ tidak terdefinisi saat y = 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada x² + y² = 25, turunan kedua tidak terdefinisi di (5, 0) dan (−5, 0), tempat garis singgungnya tegak; titik-titik itu bukan titik singular. Latihan: periksa titik mana pada y² = x³ yang membuat turunan keduanya tidak terdefinisi.</p>
<h4>Batas Cakupan</h4>
<p>Pengenalan hubungan saja; klasifikasi titik singular dibahas di Bab 6 dan kecekungan kurva implisit di Bab 15.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 4 dan menghubungkan Bab 3 Subbab E dengan Bab 6. Sumber: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §3.8; Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.5.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menyimpulkan seluruh kurva tidak memiliki turunan kedua hanya karena penyebut nol di satu titik.</p>
</details>
</details>
<details>
<summary><h2>Bab 5: Turunan Implisit pada Ekspresi Majemuk dan Campuran</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan aturan rantai, hasil kali, dan hasil bagi pada ekspresi yang mengikat dua peubah tanpa bentuk eksplisit. Yang diuji bukan aturan barunya, melainkan ketepatan memilih aturan pada setiap suku dan kerapian mengumpulkan suku yang memuat dy/dx.</p>
<details>
<summary><h3>A. Suku hasil kali yang memuat kedua peubah</h3></summary>
<p><strong>Catatan:</strong> Terapkan aturan hasil kali pada suku campuran dan pastikan titik yang dipakai memenuhi persamaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menurunkan suku xy, x²y, dan xy³ dengan aturan hasil kali serta mengumpulkan sukunya dengan benar.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Hasil turunan xy sebesar y + x y′</li>
<li>Hasil turunan x²y sebesar 2xy + x² y′</li>
<li>Contoh x² + xy = 6 yang memberi y′ = −(2x + y)/x</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Suku hasil kali adalah suku yang memuat kedua peubah dalam bentuk perkalian. Turunannya memakai aturan hasil kali, dan salah satu bagiannya menyumbang faktor dy/dx.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Turunkan kedua faktor dengan aturan hasil kali, sertakan y′ saat menurunkan faktor yang memuat y, lalu jumlahkan; misalnya xy menjadi y + xy′.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari x² + xy = 8 diperoleh 2x + y + xy′ = 0, sehingga y′ = −(2x + y)/x; di titik (2, 2), nilainya −3. Latihan: tentukan y′ dari x³y + x = 10.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulang pembuktian aturan hasil kali dari Buku 04 Bab 5; fokus pada penerapannya pada suku campuran.</p>
<h4>Keterkaitan</h4>
<p>Memakai aturan hasil kali Buku 04 Bab 5 dan menjadi dasar Subbab B sampai D. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.5; Pembanding: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §2.7.</p>
<h4>Kesalahan umum</h4>
<p>Menurunkan xy sebagai y saja menghilangkan suku xy′.</p>
</details>
<details>
<summary><h3>B. Suku hasil bagi dan pangkat negatif</h3></summary>
<p><strong>Catatan:</strong> Tekankan aturan hasil bagi dan keabsahan pembagian, terutama saat penyebut memuat y.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menurunkan suku y/x atau x/y dengan aturan hasil bagi dan menuliskan hasilnya sebagai satu pecahan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Hasil turunan y/x sebesar (x y′ − y)/x²</li>
<li>Penulisan ulang sebagai pangkat negatif untuk memeriksa hasil</li>
<li>Contoh x² + y/x = 3 yang memberi y′ setelah penyederhanaan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Suku hasil bagi adalah suku berbentuk pembagian dua ekspresi yang memuat peubah. Turunannya memakai aturan hasil bagi, dan hasilnya paling rapi bila ditulis sebagai satu pecahan dengan penyebut dikuadratkan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama tandai pembilang dan penyebut, lalu terapkan aturan hasil bagi dengan menyertakan dy/dx pada turunan pembilang, kemudian sederhanakan menjadi satu pecahan, misalnya y/x menjadi (x y′ − y)/x².</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: dari x² + y/x = 3 diperoleh 2x + (x y′ − y)/x² = 0 sehingga y′ = (y − 2x³)/x. Latihan: tentukan y′ dari x/y + y = 4.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulang aturan hasil bagi Buku 04 Bab 5; bentuk pangkat negatif hanya dipakai sebagai pemeriksaan.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab A dengan aturan berbeda untuk suku campuran. Sumber: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §2.7; Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.5.</p>
<h4>Kesalahan umum</h4>
<p>Menurunkan pembilang dan penyebut secara terpisah lalu membaginya menghilangkan suku silang.</p>
</details>
<details>
<summary><h3>C. Suku campuran dengan fungsi transenden</h3></summary>
<p><strong>Catatan:</strong> Jaga faktor turunan bagian dalam saat menggabungkan aturan rantai dengan aturan hasil kali atau hasil bagi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menurunkan sin(xy), e^(xy), dan ln(y/x) dengan menggabungkan aturan rantai, hasil kali, dan hasil bagi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Hasil turunan sin(xy) sebesar cos(xy)·(y + x y′)</li>
<li>Hasil turunan e^{xy} dan ln(y/x) beserta faktor dalamnya</li>
<li>Contoh e^{xy} = x + y yang diturunkan sekali</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Suku transenden campuran adalah suku yang menggabungkan fungsi transenden dengan perkalian atau pembagian kedua peubah. Penurunannya menuntut aturan rantai pada lapisan luar dan aturan hasil kali atau bagi pada lapisan dalam.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama turunkan fungsi luarnya, lalu turunkan isi yang memuat kedua peubah dengan aturan yang sesuai, kemudian kumpulkan suku ber-dy/dx, misalnya sin(xy) menjadi cos(xy)·(y + x y′).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: dari e^{xy} = x + y diperoleh e^{xy}(y + x y′) = 1 + y′ sehingga y′ = (1 − y e^{xy})/(x e^{xy} − 1). Latihan: tentukan y′ dari ln(xy) = x + 2.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada fungsi transenden yang turunannya telah dikenal; pola yang sama digunakan untuk penggabungan tiga lapis.</p>
<h4>Keterkaitan</h4>
<p>Memakai aturan rantai Buku 04 Bab 3 dan menyiapkan materi Subbab D. Sumber: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §3.8; Pembanding: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §2.7.</p>
<h4>Kesalahan umum</h4>
<p>Menurunkan sin(xy) sebagai cos(xy) saja menghilangkan faktor y + xy′.</p>
</details>
<details>
<summary><h3>D. Menyusun ulang persamaan untuk mengumpulkan dy/dx</h3></summary>
<p><strong>Catatan:</strong> Kumpulkan semua suku yang memuat y′ sebelum memfaktorkan dan membagi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengumpulkan semua suku ber-y′ di satu ruas dan menyelesaikan persamaan hasil turunan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemindahan suku ber-dy/dx ke satu ruas sebagai langkah baku</li>
<li>Pengeluaran faktor dy/dx dari beberapa suku sekaligus</li>
<li>Contoh penyelesaian pada persamaan yang memuat tiga suku campuran</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pengumpulan suku adalah langkah memindahkan semua suku yang memuat dy/dx ke satu ruas dan suku lain ke ruas lainnya. Setelah terkumpul, faktor dy/dx dapat dikeluarkan dan dibagi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama tandai semua suku yang memuat dy/dx, lalu pindahkan ke satu ruas, kemudian keluarkan faktornya dan bagi, misalnya 2x + y + x y′ = 0 menjadi x y′ = −2x − y sehingga y′ = −(2x + y)/x.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: dari x²y + y³ = 8 diperoleh 2xy + x² y′ + 3y² y′ = 0 sehingga y′ = −2xy/(x² + 3y²). Latihan: tentukan y′ dari x y² + sin y = 5.</p>
<h4>Batas Cakupan</h4>
<p>Tidak menambah aturan baru; fokus pada penyusunan ulang aljabar dari Buku 01 Bab 7.</p>
<h4>Keterkaitan</h4>
<p>Menyatukan Subbab A sampai C dan menyiapkan latihan campuran Bab 20. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.5; Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §3.8.</p>
<h4>Kesalahan umum</h4>
<p>Membagi sebelum memfaktorkan y′ dapat menghilangkan suku yang memuatnya.</p>
</details>
<details>
<summary><h3>E. Kasus batas: suku yang membuat dy/dx tidak dapat diselesaikan</h3></summary>
<p><strong>Catatan:</strong> Bedakan koefisien nol dari bentuk 0/0 dan pastikan arah garis singgung diperiksa pada titik terkait.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menunjukkan kapan dy/dx tidak dapat diselesaikan dan menjelaskan arti geometrinya pada kurva.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Keadaan ketika koefisien dy/dx menjadi nol setelah pengumpulan</li>
<li>Hubungan keadaan itu dengan garis singgung tegak</li>
<li>Contoh x² + y² = 25 di titik (±5, 0)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>dy/dx tidak dapat diselesaikan bila koefisiennya nol setelah pengumpulan. Secara geometri keadaan itu berarti garis singgung kurva tegak, sehingga kemiringannya memang tidak berhingga.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kumpulkan suku ber-dy/dx dan periksa koefisiennya; jika koefisien nol, periksa persamaan kurva dan pembilang untuk menentukan apakah ada garis singgung tegak atau kasus 0/0. Pada x² + y² = 25, koefisien 2y nol di y = 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada x² + y² = 25, di (0, 5) diperoleh dy/dx = −x/y = 0/5 = 0, bukan 0/0. Di (±5, 0), penyebut nol sedangkan pembilang tidak nol, sehingga garis singgung tegak. Pada x² − y² = 4, koefisien dy/dx nol di (±2, 0), tempat garis singgung juga tegak. Latihan: tentukan titik dengan koefisien dy/dx bernilai nol pada x² + 4y² = 16.</p>
<h4>Batas Cakupan</h4>
<p>Berhenti pada pengenalan kasus; penggolongan titik singular dibahas di Bab 6, penanganannya di Bab 3 Subbab E.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menutup Bab 5 dan menyiapkan Bab 6. Sumber: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), 2e (2025), §2.7; Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §3.8.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menyimpulkan dy/dx tidak ada di seluruh kurva hanya karena gagal diselesaikan pada satu titik.</p>
</details>
</details>
<details>
<summary><h2>Bab 6: Titik Singular dan Geometri Kurva Implisit</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengenali titik pada kurva implisit yang turunannya tidak ada atau tidak tunggal, beserta bentuk geometrinya seperti simpul dan puncak tajam. Pekerjaannya bertumpu pada satu pemeriksaan, yaitu apakah pembilang dan penyebut hasil turunan sama-sama nol, lalu dilanjutkan dengan membaca bentuk kurva di sekitarnya.</p>
<details>
<summary><h3>A. Mengenali titik singular melalui bentuk 0/0</h3></summary>
<p><strong>Catatan:</strong> Bedakan titik singular dari titik dengan garis singgung tegak: penyebut nol saja tidak cukup.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menemukan titik singular kurva implisit dengan memeriksa titik saat pembilang dan penyebut turunan sama-sama nol.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Syarat titik singular: terletak pada kurva sekaligus membuat penyebut turunan nol</li>
<li>Contoh y² = x³ di titik asal</li>
<li>Pembedaan titik singular dari titik bergaris singgung tegak biasa</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Titik singular adalah titik pada kurva yang membuat hasil turunan implisit berbentuk 0/0. Titik itu harus memenuhi persamaan kurva, tetapi arah kurvanya belum dapat ditetapkan dari rumus turunan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama hitung hasil turunan implisit, lalu cari titik yang membuat penyebutnya nol, kemudian periksa apakah titik itu terletak pada kurva, misalnya y² = x³ memberi y′ = 3x²/(2y) yang berbentuk 0/0 di (0, 0).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: kurva y² = x³ mempunyai titik singular di (0, 0), sedangkan lingkaran x² + y² = 25 tidak mempunyai titik singular walaupun ada titik bergaris singgung tegak. Latihan: cari titik singular pada y² = x²(x + 1).</p>
<h4>Batas Cakupan</h4>
<p>Menetapkan keberadaan titik singular; penggolongannya dibahas pada Subbab B–D, sedangkan turunan parsial ditunda ke Bab 16.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Bab 3 Subbab E dan menjadi dasar Subbab B–E. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §3.5; Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §3.8.</p>
<h4>Kesalahan umum</h4>
<p>Penyebut nol saja tidak menandakan titik singular; lingkaran memiliki titik bergaris singgung tegak yang arah singgungnya tetap jelas.</p>
</details>
<details>
<summary><h3>B. Puncak tajam dan bentuknya</h3></summary>
<p><strong>Catatan:</strong> Jelaskan perilaku kedua cabang di titik asal dengan tepat: keduanya bertemu dengan garis singgung sumbu x.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengenali puncak tajam pada kurva implisit dengan membandingkan arah cabang di kedua sisi titik singular.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Ciri puncak tajam: kedua cabang datang dari arah yang sama lalu berbalik</li>
<li>Contoh y² = x³ yang berpuncak tajam di titik asal menghadap ke kanan</li>
<li>Pemeriksaan melalui penyelesaian y sebagai akar x</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Puncak tajam adalah titik singular tempat kurva membentuk satu ujung runcing, karena kedua cabangnya datang dari arah yang sama lalu berbalik. Bahasanya berasal dari bentuk yang menyerupai paruh burung.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Selesaikan y sebagai akar, periksa tanda kedua cabang, lalu simpulkan bentuknya; y = ±x^{3/2} untuk x ≥ 0 memberi dua cabang yang bertemu di titik asal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Kurva y² = x³ hanya terdefinisi untuk x ≥ 0. Kedua cabang bertemu di (0, 0) dengan garis singgung sumbu x, membentuk puncak tajam. Latihan: tentukan bentuk titik asal pada y² = x⁵.</p>
<h4>Batas Cakupan</h4>
<p>Penyelesaian akar dipakai sebagai alat pemeriksaan, bukan metode umum; kurva yang tak dapat diselesaikan diperiksa dengan uji titik pada Subbab D.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab A dan menjadi pembanding Subbab C. Sumber: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §3.8; Pembanding: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), 2e (2025), §2.7.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menyamakan puncak tajam dengan titik belok; keduanya memiliki perilaku cabang yang berbeda.</p>
</details>
<details>
<summary><h3>C. Simpul dan perpotongan diri</h3></summary>
<p><strong>Catatan:</strong> Tekankan bahwa simpul merupakan perpotongan dua cabang dari satu kurva dengan arah singgung berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengenali simpul kurva implisit sebagai titik tempat kurva melewati dirinya sendiri dengan dua arah berbeda.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Ciri simpul: dua cabang datang dan pergi dengan arah berbeda</li>
<li>Contoh y² = x²(x + 1) yang bersimpul di titik asal</li>
<li>Pembedaan simpul dari puncak tajam melalui jumlah arah</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Simpul adalah titik singular tempat kurva melewati dirinya sendiri, sehingga di titik itu terdapat dua arah datang yang berbeda. Berbeda dari puncak tajam, kurva di simpul melanjutkan perjalanannya melewati titik itu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama tuliskan persamaan dalam bentuk y = ±√(…) untuk melihat dua cabang, lalu periksa kemiringan kedua cabang di titik singular, kemudian simpulkan bentuknya, misalnya y² = x²(x + 1) memberi y = ±x√(x + 1) dengan kemiringan ±1 di titik asal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: y² = x²(x + 1) bersimpul di (0, 0) dengan dua garis singgung y = x dan y = −x, sedangkan y² = x³ berpuncak tajam dengan satu arah saja. Latihan: periksa apakah y² = x²(1 − x) bersimpul di titik asal.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas penghitungan kemiringan cabang melalui deret; metode yang digunakan hanya penyelesaian akar dan uji titik.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab B sebagai pembanding dan menyiapkan penggolongan pada Subbab D. Sumber: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), 2e (2025), §2.7; Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §3.8.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menganggap kurva bersimpul sebagai dua kurva terpisah; titik potongnya termasuk dalam satu kurva.</p>
</details>
<details>
<summary><h3>D. Pemeriksaan bentuk melalui uji titik di sekitar singularitas</h3></summary>
<p><strong>Catatan:</strong> Ingatkan pembaca agar menguji beberapa arah, sebab satu arah saja dapat memberi gambaran yang keliru.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memeriksa bentuk kurva di sekitar titik singular dengan menguji beberapa arah tanpa menyelesaikan persamaan untuk y.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemilihan arah uji: mendatar, tegak, dan dua arah miring</li>
<li>Pembacaan hasil uji sebagai peta keberadaan kurva di sekitar titik</li>
<li>Contoh uji titik pada x² − y² = 0 dan pada x² + y² = 0</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Uji titik di sekitar singularitas adalah pemeriksaan keberadaan kurva pada arah tertentu dengan memasukkan nilai x atau y yang sangat dekat ke titik singular. Hasilnya memberi peta kasar bentuk kurva tanpa menyelesaikan persamaan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama pilih beberapa arah dari titik singular, lalu uji apakah persamaan mempunyai jawaban nyata pada arah itu, kemudian susun petanya, misalnya x² − y² = 0 memberi dua garis lurus sedangkan x² + y² = 0 hanya memberi satu titik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada x² + y² = 0 hanya titik (0, 0) yang memenuhi, sehingga kurvanya berupa titik tunggal, sedangkan pada x² − y² = 0 kurvanya dua garis yang berpotongan. Latihan: uji bentuk x² + 4y² = 0 di sekitar titik asal.</p>
<h4>Batas Cakupan</h4>
<p>Hanya memakai uji titik sederhana; analisis suku berderajat terendah tidak dituntut dan turunan parsial dibahas di Bab 16.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai uji titik Buku 02 Bab 3 dan menjadi alat Subbab E. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §3.5; Pembanding: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), 2e (2025), §2.7.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menyimpulkan bentuk kurva dari satu arah uji saja; kurva mungkin hanya ada pada arah lain.</p>
</details>
<details>
<summary><h3>E. Kasus batas: kurva yang hanya berupa satu titik atau satu garis</h3></summary>
<p><strong>Catatan:</strong> Bedakan himpunan solusi berupa titik atau garis dari kurva lengkung yang menyerupai irisan kerucut.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengenali persamaan implisit yang himpunan solusinya hanya titik atau garis, sehingga pemeriksaan turunan kurva tidak berlaku seperti pada lengkung biasa.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Contoh x² + y² = 0 yang kurvanya satu titik</li>
<li>Contoh x² − y² = 0 yang kurvanya dua garis berpotongan</li>
<li>Akibatnya pada pemakaian dy/dx: tidak ada lengkung yang dapat disinggung</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kurva merosot adalah persamaan implisit yang himpunan penyelesaiannya bukan lengkung, melainkan titik tunggal, garis, atau gabungan beberapa garis. Pada kurva semacam itu pemeriksaan kemiringan tidak berlaku umum.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama periksa apakah persamaan dapat difaktorkan, lalu tentukan himpunan penyelesaiannya, kemudian simpulkan bentuknya, misalnya x² − y² = (x − y)(x + y) = 0 memberi dua garis y = x dan y = −x.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: x² + y² = 0 hanya dipenuhi (0, 0) sehingga kurvanya satu titik, dan x² − y² = 0 memberi dua garis lurus, bukan lengkung. Latihan: tentukan bentuk kurva x² − 4y² = 0.</p>
<h4>Batas Cakupan</h4>
<p>Berhenti pada pengenalan kurva merosot; penggolongan irisan kerucut dibahas di Buku 02 Bab 11 dan tidak diulang.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menutup Bab 6 dan menyiapkan audit cabang pada Bab 7. Sumber: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §3.8; Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §3.5.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menggambar kurva merosot sebagai elips atau hiperbola jika himpunan solusinya hanya titik atau garis.</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Audit Cabang Implisit: Titik Uji, Singularitas, dan Keluaran Baru</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengaudit relasi implisit yang cabangnya tidak tunggal, yaitu memilih cabang melalui titik uji, menandai singularitas, dan menyusun keluaran pemeriksaan yang tidak berhenti pada contoh dasar. Bentuk keluarannya tetap, sehingga hasil pekerjaan dapat diperiksa orang lain tanpa bertanya.</p>
<details>
<summary><h3>A. Menyusun daftar cabang dari sebuah relasi implisit</h3></summary>
<p><strong>Catatan:</strong> Cantumkan syarat domain setiap cabang agar daftar cabang tidak mencakup nilai x yang tak sah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun tabel cabang relasi implisit beserta batas keberlakuan tiap cabang.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemecahan relasi menjadi cabang melalui penyelesaian akar</li>
<li>Batas keberlakuan setiap cabang, misalnya syarat di bawah akar tak negatif</li>
<li>Contoh relasi x² + y² = 25 yang menghasilkan dua cabang</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Daftar cabang adalah tabel yang memuat setiap cabang sebuah relasi beserta rumusnya dan batas keberlakuannya. Daftar itu menjadi rujukan ketika satu cabang dipilih untuk keperluan tertentu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama selesaikan relasi untuk y, lalu catat setiap cabang beserta syaratnya, kemudian susun tabelnya, misalnya x² + y² = 25 memberi y = ±√(25 − x²) dengan syarat |x| ≤ 5.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: x² + y² = 25 memberi dua cabang dengan batas |x| ≤ 5, sedangkan y² = x³ memberi dua cabang dengan batas x ≥ 0. Latihan: susun daftar cabang untuk relasi y² = x² − 9.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas relasi yang tak dapat diselesaikan eksplisit; audit relasi itu memakai uji titik pada Subbab D.</p>
<h4>Keterkaitan</h4>
<p>Memakai Bab 2 Subbab B dan Bab 3 Subbab C, lalu menjadi rujukan Subbab B–F. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §3.5; Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §3.8.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menuliskan cabang bertanda ± tanpa syarat domainnya.</p>
</details>
<details>
<summary><h3>B. Memilih cabang melalui titik uji</h3></summary>
<p><strong>Catatan:</strong> Pilih cabang dengan mensubstitusikan titik uji, lalu hitung kemiringan pada cabang yang benar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih cabang yang memuat titik uji dan menghitung kemiringan di titik tersebut.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemasukan titik uji ke setiap cabang sebagai penentu pilihan</li>
<li>Penghitungan kemiringan pada cabang terpilih</li>
<li>Contoh titik (3, 4) yang memilih cabang atas lingkaran</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Titik uji adalah pasangan (x, y) yang diketahui terletak pada kurva. Cabang yang memuat titik itu dipilih dengan memasukkannya, dan kemiringan di titik itu dihitung dari cabang tersebut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama masukkan titik uji ke setiap cabang, lalu pilih cabang yang memenuhinya, kemudian hitung kemiringannya, misalnya (3, 4) memenuhi cabang atas lingkaran sehingga kemiringannya −x/y = −0,75.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: titik (3, −4) memilih cabang bawah x² + y² = 25 dengan kemiringan 0,75, berbeda tanda dari titik (3, 4). Latihan: pilih cabang dan hitung kemiringan di titik (4, −3) pada x² + y² = 25.</p>
<h4>Batas Cakupan</h4>
<p>Pemilihan memakai satu titik uji; titik uji berbeda pada cabang berbeda diperiksa terpisah.</p>
<h4>Keterkaitan</h4>
<p>Memakai Subbab A dan menjadi bahan pencatatan Subbab C. Sumber: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), 2e (2025), §2.7; Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §3.5.</p>
<h4>Kesalahan umum</h4>
<p>Jangan memilih cabang hanya dari tanda dy/dx tanpa memasukkan titik uji.</p>
</details>
<details>
<summary><h3>C. Menandai singularitas pada daftar cabang</h3></summary>
<p><strong>Catatan:</strong> Bedakan titik ujung cabang, titik singular, dan titik dengan garis singgung tegak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menandai titik singular dan titik bergaris singgung tegak pada daftar cabang serta menjelaskan dampaknya pada dy/dx.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penandaan titik ujung cabang tempat akar menjadi nol</li>
<li>Penandaan titik singular sebagai titik yang rumusnya gagal</li>
<li>Contoh penandaan pada lingkaran dan pada y² = x³</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Penandaan singularitas adalah pencatatan titik pada daftar cabang yang tidak dapat ditangani rumus turunan biasa. Ada dua jenis yang perlu ditandai, yaitu titik ujung cabang dan titik singular.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Cari titik ujung dari syarat akar dan titik singular dari gradien relasi yang nol. Pada lingkaran, (±5, 0) adalah ujung cabang sekaligus titik bergaris singgung tegak; (0, ±5) adalah titik reguler bergaris singgung horizontal, bukan titik singular.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada x² + y² = 25, titik (±5, 0) adalah ujung cabang dengan garis singgung tegak, sedangkan (0, ±5) adalah titik reguler dengan garis singgung horizontal. Pada y² = x³, (0, 0) adalah titik singular berupa puncak tajam. Latihan: tandai titik khusus pada kurva y² = x³ − x.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulang definisi titik singular dari Bab 6; penekanannya pada penandaan dalam daftar kerja.</p>
<h4>Keterkaitan</h4>
<p>Memakai Bab 6 Subbab A dan Bab 3 Subbab A untuk menandai titik khusus. Sumber: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §3.8; Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §3.5.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menyamakan titik ujung cabang dengan titik singular.</p>
</details>
<details>
<summary><h3>D. Audit relasi yang tidak dapat diselesaikan</h3></summary>
<p><strong>Catatan:</strong> Gunakan turunan implisit hanya saat penyebutnya tak nol dan tafsirkan titik dengan bentuk 0/0 secara terpisah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengaudit relasi implisit yang tak dapat diselesaikan eksplisit menggunakan titik-titik terpilih pada kurvanya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemilihan titik pada kurva melalui pencarian jawaban numerik</li>
<li>Penyusunan tabel kemiringan di titik-titik terpilih</li>
<li>Contoh audit pada x³ + y³ = 6xy</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Audit tanpa penyelesaian adalah cara memeriksa relasi yang tidak dapat diubah menjadi y = f(x) dengan memilih beberapa titik pada kurvanya, lalu menghitung kemiringan di titik itu secara implisit.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Diferensiasi x³ + y³ = 6xy memberi y′ = (2y − x²)/(y² − 2x), jika y² − 2x ≠ 0. Jika penyebut nol, periksa persamaan turunan sebelum menyimpulkan nilai y′.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada (3, 3), y′ = (6 − 9)/(9 − 6) = −1. Pada (0, 0), persamaan turunan menjadi 0 = 0 sehingga rumus memberi bentuk 0/0; titik ini memiliki dua garis singgung cabang, y = 0 dan x = 0, sehingga kemiringannya masing-masing 0 dan tak terdefinisi. Latihan: audit titik terpilih pada x³ + y³ = 9 untuk cabang reguler dan titik ujungnya.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada titik terpilih; pemeriksaan seluruh kurva memerlukan alat hitung dan dibahas di Bab 21.</p>
<h4>Keterkaitan</h4>
<p>Memakai Bab 1 Subbab E dan menjadi bahan keluaran Subbab E. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §3.5; Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §3.8.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menyimpulkan bentuk seluruh kurva dari satu titik; kemiringan dapat berbeda di titik lain.</p>
</details>
<details>
<summary><h3>E. Keluaran pemeriksaan yang harus diserahkan</h3></summary>
<p><strong>Catatan:</strong> Pastikan keluaran memuat cabang, titik khusus, tabel kemiringan, dan kesimpulan yang tidak ambigu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun keluaran pemeriksaan relasi implisit berupa daftar cabang, titik khusus, tabel kemiringan, dan kesimpulan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Empat bagian keluaran: daftar cabang, penandaan, tabel kemiringan, kesimpulan</li>
<li>Aturan penulisan kesimpulan yang menyebut cabang dan titiknya</li>
<li>Contoh keluaran lengkap untuk x² + y² = 25</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Keluaran pemeriksaan adalah dokumen ringkas hasil audit relasi implisit. Isinya empat bagian tetap, sehingga hasil kerja dapat diperiksa tanpa melihat prosesnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama susun daftar cabang, lalu tandai titik khusus, kemudian isi tabel kemiringan di titik-titik terpilih, dan tutup dengan kesimpulan, misalnya untuk lingkaran kesimpulannya menyebut dua cabang dan empat titik khusus.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: keluaran untuk x² + y² = 25 memuat dua cabang, empat titik khusus, dan tabel kemiringan di (3, 4), (3, −4), (0, 5), (5, 0). Latihan: susun keluaran lengkap untuk y² = x³ − x.</p>
<h4>Batas Cakupan</h4>
<p>Menetapkan empat bagian keluaran dan aturan penyebutan cabang, bukan format tipografinya.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan Subbab A–D dan menjadi bentuk kerja Bab 20 serta Bab 21. Sumber: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), 2e (2025), §2.7; Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §3.5.</p>
<h4>Kesalahan umum</h4>
<p>Sebutkan cabang dalam kesimpulan agar pernyataan tentang kemiringan tidak ambigu.</p>
</details>
<details>
<summary><h3>F. Kasus batas: relasi dengan cabang yang berpotongan di luar titik singular</h3></summary>
<p><strong>Catatan:</strong> Bedakan keteraturan tiap cabang dari singularitas relasi gabungan pada titik perpotongan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menunjukkan cabang yang berpotongan pada titik teratur dan menjelaskan status titik itu bagi relasi gabungan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Contoh relasi yang terfaktor menjadi dua lengkung berbeda</li>
<li>Perpotongan dua cabang pada titik teratur dengan dua kemiringan berbeda</li>
<li>Pembedaan perpotongan cabang dari simpul satu kurva</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Perpotongan cabang di luar titik singular terjadi ketika relasi implisit terfaktor menjadi dua lengkung yang berbeda. Di titik potongnya, setiap lengkung tetap teratur dengan kemiringannya sendiri.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Faktorkan relasi menjadi y = x² dan y = 4 − x². Keduanya berpotongan saat x = ±√2, y = 2; kemiringan cabang masing-masing 2x dan −2x, sehingga berbeda. Namun, titik potong itu singular bagi relasi gabungan karena gradien fungsi hasil kalinya nol di sana.</p>
<h4>Contoh &amp; latihan</h4>
<p>Relasi (y − x²)(y + x² − 4) = 0 memuat dua parabola yang berpotongan di (±√2, 2). Kemiringan cabangnya berbeda, tetapi titik potongnya singular bagi relasi gabungan; setiap cabang sendiri tetap reguler di titik itu. Latihan: tentukan titik potong cabang relasi (y − x)(y − x²) = 0.</p>
<h4>Batas Cakupan</h4>
<p>Membahas relasi dengan dua faktor; relasi dengan tiga faktor mengikuti pola yang sama.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 7 dan menjadi bahan pemeriksaan Bab 21. Sumber: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §3.8; Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §3.5.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menyebut titik potong cabang sebagai titik reguler relasi gabungan hanya karena tiap cabang memiliki kemiringan.</p>
</details>
</details>
<details>
<summary><h2>Bab 8: Cabang Utama Invers Trigonometri dan Pemilihannya</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan cabang utama arcsin, arccos, dan arctan dengan logika pemisahan cabang yang sama seperti fungsi invers lain, yaitu memilih satu selang tempat fungsi asalnya satu-satu. Pemilihan itu bukan kesepakatan sewenang-wenang, melainkan akibat dari kebutuhan agar nilai inversnya tunggal.</p>
<details>
<summary><h3>A. Masalah banyak nilai pada invers trigonometri</h3></summary>
<p><strong>Catatan:</strong> Tekankan bahwa invers trigonometri memerlukan pembatasan domain agar bernilai tunggal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan mengapa sin, cos, dan tan tidak memiliki invers pada seluruh domainnya serta akibatnya bagi penulisan nilai invers.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sifat periodik yang membuat setiap keluaran muncul berkali-kali</li>
<li>Contoh sin(π/6) = sin(5π/6) = 0,5 sebagai sumber banyak nilai</li>
<li>Kebutuhan memilih satu jawaban agar invers menjadi fungsi</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Banyak nilai adalah keadaan ketika satu keluaran fungsi trigonometri berasal dari tak hingga banyak masukan. Akibatnya inversnya tidak dapat ditulis sebagai fungsi tanpa pembatasan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama tunjukkan dua masukan berbeda yang menghasilkan keluaran sama, lalu jelaskan bahwa invers harus memilih satu di antaranya, kemudian tetapkan perlunya pembatasan domain, misalnya sin(π/6) = sin(5π/6) = 0,5.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: sin x = 0,5 dipenuhi x = π/6, 5π/6, 13π/6, dan seterusnya, sehingga penulisan arcsin(0,5) harus menunjuk satu nilai saja. Latihan: sebutkan tiga nilai x yang memenuhi cos x = 0,5.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulang periodisitas pada Buku 02 Bab 14; fokus pada akibatnya bagi invers.</p>
<h4>Keterkaitan</h4>
<p>Memakai Bab 2 Subbab E dan menjadi dasar Subbab B–E. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §1.5; Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §1.4.</p>
<h4>Kesalahan umum</h4>
<p>Menulis arcsin(0,5) = π/6 + 2kπ sebagai satu nilai, padahal ekspresi itu memuat banyak nilai dan bukan fungsi.</p>
</details>
<details>
<summary><h3>B. Selang cabang utama arcsin dan arccos</h3></summary>
<p><strong>Catatan:</strong> Tegaskan selang cabang utama dan gunakan selang itu untuk memilih nilai invers.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyebut selang cabang utama dan daerah hasil arcsin serta arccos, lalu menggunakannya untuk menghitung nilai invers.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Cabang utama arcsin pada [−π/2, π/2] dengan daerah hasil yang sama</li>
<li>Cabang utama arccos pada [0, π] dengan daerah hasil [0, π]</li>
<li>Contoh arcsin(0,5) = π/6 dan arccos(0,5) = π/3</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Cabang utama adalah selang pilihan tempat fungsi trigonometri satu-satu yang dipakai untuk mendefinisikan inversnya. Untuk arcsin selangnya [−π/2, π/2], dan untuk arccos selangnya [0, π].</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama tentukan nilai sinus atau kosinus yang diberikan, lalu cari sudut di dalam selang cabang utama yang menghasilkan nilai itu, kemudian tuliskan hasilnya, misalnya arcsin(0,5) = π/6 karena π/6 berada di [−π/2, π/2].</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: arcsin(−0,5) = −π/6 sedangkan arccos(−0,5) = 2π/3, karena masing-masing dipilih di dalam selang cabang utamanya. Latihan: hitung arcsin(√2/2) dan arccos(−1).</p>
<h4>Batas Cakupan</h4>
<p>Tidak menurunkan identitas jumlah fungsi invers trigonometri; identitas dibahas seperlunya pada Bab 13.</p>
<h4>Keterkaitan</h4>
<p>Memakai Subbab A dan menjadi bahan Subbab C serta D. Sumber: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §1.4; Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.5.</p>
<h4>Kesalahan umum</h4>
<p>Memilih arccos(0,5) = −π/3, padahal nilai itu di luar selang cabang utama arccos.</p>
</details>
<details>
<summary><h3>C. Selang cabang utama arctan dan batasnya</h3></summary>
<p><strong>Catatan:</strong> Bedakan batas yang didekati arctan dari nilai yang benar-benar dicapai.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyebut cabang utama arctan dan batas nilainya di kejauhan, serta menjelaskan batas tersebut sebagai asimtot.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Cabang utama arctan pada (−π/2, π/2) dengan daerah hasil yang sama</li>
<li>Batas arctan menuju ±π/2 ketika x menuju ±∞</li>
<li>Contoh arctan(1) = π/4 dan arctan(−√3) = −π/3</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Cabang utama arctan adalah selang (−π/2, π/2), yaitu selang tempat tangen naik tegas dari −∞ ke ∞. Karena tangen tidak pernah mencapai ±π/2, nilai arctan hanya mendekati kedua batas itu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama cari sudut di dalam (−π/2, π/2) yang tangennya sama dengan nilai yang diberikan, lalu tuliskan hasilnya, kemudian periksa tanda hasilnya sesuai tanda masukannya, misalnya arctan(1) = π/4.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: arctan(1000) ≈ 1,5698 yang sangat dekat ke π/2 ≈ 1,5708 tetapi tidak pernah mencapainya. Latihan: hitung arctan(0) dan arctan(−1).</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulang sifat asimtot tangen pada Buku 02 Bab 14; batas arctan digunakan untuk memeriksa grafik pada Bab 19.</p>
<h4>Keterkaitan</h4>
<p>Memakai Subbab B sebagai pembanding dan menjadi bahan Subbab D. Sumber: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §2.6; Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §1.4.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap arctan(∞) = π/2 sebagai nilai yang dicapai, padahal π/2 hanya didekati dan menjadi asimtot.</p>
</details>
<details>
<summary><h3>D. Membaca nilai invers trigonometri pada segitiga dan lingkaran satuan</h3></summary>
<p><strong>Catatan:</strong> Periksa kuadran dan cabang utama saat membaca nilai invers dari geometri.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membaca nilai invers trigonometri melalui segitiga siku-siku dan lingkaran satuan, lalu memeriksanya terhadap selang cabang utama.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pembacaan arcsin sebagai sudut dalam segitiga siku-siku</li>
<li>Pemeriksaan melalui lingkaran satuan untuk tanda sudut negatif</li>
<li>Contoh arcsin(3/5) sebagai sudut dengan sisi depan 3 dan sisi miring 5</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pembacaan geometri adalah cara menafsirkan nilai invers trigonometri sebagai sudut pada segitiga siku-siku atau pada lingkaran satuan. Cara ini memudahkan pemeriksaan tanda dan letak kuadran.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama gambar segitiga atau lingkaran satuan yang sesuai nilainya, lalu tandai sudutnya, kemudian periksa apakah sudut itu berada di selang cabang utama, misalnya arcsin(3/5) adalah sudut lancip dengan sin = 3/5.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: arcsin(3/5) ≈ 0,6435 rad ≈ 36,87 derajat, dan arccos(−3/5) ≈ 2,2143 rad ≈ 126,87 derajat karena berada di kuadran kedua. Latihan: baca arctan(3/4) melalui segitiga dan nyatakan dalam derajat.</p>
<h4>Batas Cakupan</h4>
<p>Geometri hanya alat bantu; nilai tepat ditulis dalam bentuk π atau perbandingan sisi, bukan desimal panjang.</p>
<h4>Keterkaitan</h4>
<p>Memakai perbandingan trigonometri Buku 02 Bab 14 dan menjadi bahan Bab 10. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.5; Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §1.4.</p>
<h4>Kesalahan umum</h4>
<p>Membaca arcsin(3/5) sebagai sudut kuadran II, sehingga tandanya keliru.</p>
</details>
<details>
<summary><h3>E. Kasus batas: nilai di luar daerah hasil fungsi asal</h3></summary>
<p><strong>Catatan:</strong> Bedakan domain masukan invers trigonometri berdasarkan daerah hasil fungsi asal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan mengapa arcsin(2) dan arccos(−1,5) tidak terdefinisi pada bilangan nyata serta membedakannya dari nilai terdefinisi yang tidak lazim.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Daerah hasil sin dan cos yang terbatas pada [−1, 1]</li>
<li>Contoh arcsin(2) yang tidak terdefinisi pada bilangan nyata</li>
<li>Pembedaan nilai tak terdefinisi dari nilai yang hanya sukar dihitung</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Nilai di luar daerah hasil adalah masukan yang tidak pernah dihasilkan fungsi asalnya. Karena sin dan cos hanya bernilai antara −1 dan 1, inversnya tidak terdefinisi untuk masukan di luar selang itu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama periksa apakah masukan berada di dalam daerah hasil fungsi asal, lalu bila tidak nyatakan tidak terdefinisi, kemudian bila ya hitung seperti biasa, misalnya arcsin(2) tidak terdefinisi karena 2 &gt; 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: arcsin(2) dan arccos(−1,5) tidak terdefinisi pada bilangan nyata, sedangkan arctan(2) terdefinisi karena daerah hasil tangen mencakup semua bilangan. Latihan: tentukan mana yang terdefinisi antara arccos(1,01) dan arctan(100).</p>
<h4>Batas Cakupan</h4>
<p>Seluruh pembahasan dibatasi pada bilangan nyata; bilangan kompleks tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 8 dan menyiapkan turunan fungsi invers pada Bab 9. Sumber: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §1.4; Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.5.</p>
<h4>Kesalahan umum</h4>
<p>Memaksakan nilai arcsin(2) dengan membalik rumus, padahal tidak ada sudut nyata yang sinusnya 2.</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Turunan Fungsi Invers melalui Aturan Rantai</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan rumus turunan invers umum dari persamaan f(g(x)) = x dan membuktikannya lewat aturan rantai. Rumus itu menjadi induk bagi seluruh turunan invers yang dibahas pada bab-bab berikutnya, termasuk invers trigonometri.</p>
<details>
<summary><h3>A. Persamaan f(g(x)) = x sebagai titik tolak</h3></summary>
<p><strong>Catatan:</strong> Terapkan aturan rantai dengan benar dan perhatikan titik saat turunan invers tidak ada.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggunakan f(g(x)) = x untuk menurunkan hubungan antara turunan fungsi dan turunan inversnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sifat saling membatalkan antara f dan g = f⁻¹</li>
<li>Penurunan kedua ruas terhadap x dengan aturan rantai</li>
<li>Contoh f(x) = x³ dan g(x) = ∛x</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Persamaan f(g(x)) = x menyatakan bahwa fungsi dan inversnya saling membatalkan. Turunannya menghasilkan hubungan antara f′ dan g′ yang berlaku di setiap titik dalam domain.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Turunkan f(g(x)) = x terhadap x: f′(g(x))·g′(x) = 1. Jika f′(g(x)) ≠ 0, maka g′(x) = 1/f′(g(x)); untuk f(x) = x³, 3g(x)²g′(x) = 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk f(x) = x³ dan g(x) = ∛x, 3x^{2/3}g′(x) = 1 sehingga g′(x) = (1/3)x^{−2/3} untuk x ≠ 0; g′(0) tidak terdefinisi. Latihan: tentukan g′ untuk f(x) = x⁵ dengan memperhatikan titik x = 0.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulang pembuktian aturan rantai pada Buku 04 Bab 3; aturan rantai digunakan sebagai alat penurunan.</p>
<h4>Keterkaitan</h4>
<p>Memakai syarat invers Bab 2 Subbab A dan menjadi dasar Subbab B–E. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.5; Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §3.7.</p>
<h4>Kesalahan umum</h4>
<p>Menurunkan f(g(x)) = x sebagai f′(g′(x)) = 1, sehingga faktor turunan fungsi dalam hilang.</p>
</details>
<details>
<summary><h3>B. Rumus turunan invers umum</h3></summary>
<p><strong>Catatan:</strong> Tekankan titik evaluasi f′(g(x)) dan syarat keberlakuan rumus turunan invers.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menuliskan rumus turunan invers umum beserta syaratnya dan menerapkannya pada contoh sederhana.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Rumus g′(x) = 1/f′(g(x)) dengan g = f⁻¹</li>
<li>Syarat f′(g(x)) tidak nol agar rumus berlaku</li>
<li>Contoh turunan ∛x dan turunan √(x + 2) yang diperoleh dari rumus itu</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Rumus turunan invers menyatakan bahwa turunan invers di x sama dengan kebalikan turunan fungsi asal di titik pasangannya, yaitu g′(x) = 1/f′(g(x)). Rumus ini menuntut f′ tidak nol di titik itu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama hitung f′, lalu tentukan titik pasangan g(x), kemudian hitung kebalikan f′ di titik itu, misalnya untuk f(x) = x³ rumusnya memberi g′(x) = 1/(3g(x)²) = (1/3)x^{−2/3}.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk f(x) = x² pada [0, ∞) diperoleh g′(x) = 1/(2√x), dan untuk f(x) = √(x + 2) diperoleh turunan inversnya 2x. Latihan: pakai rumus itu untuk f(x) = 2x + 1.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membuktikan ulang rumus melalui limit; pembuktian aturan rantai cukup, sedangkan sifat invers yang lebih umum dibahas di Bab 17.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab A dan menjadi dasar rumus pada Bab 10 serta Bab 11. Sumber: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §3.7; Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §3.6.</p>
<h4>Kesalahan umum</h4>
<p>Memasukkan x langsung ke f′, bukan ke g(x), sehingga turunan dievaluasi di titik yang keliru.</p>
</details>
<details>
<summary><h3>C. Membaca rumus melalui kemiringan yang bersesuaian</h3></summary>
<p><strong>Catatan:</strong> Tegaskan bahwa kemiringan invers adalah kebalikan kemiringan asal pada titik dengan koordinat tertukar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan hubungan kemiringan pada titik-titik yang koordinatnya tertukar dan menaksir kemiringan invers dari grafik.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Hubungan kemiringan di titik (a, b) pada f dan di (b, a) pada f⁻¹</li>
<li>Kemiringan yang saling berkebalikan, termasuk keadaan kemiringan nol</li>
<li>Contoh kemiringan f(x) = x² di (2, 4) dan kemiringan inversnya di (4, 2)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kemiringan bersesuaian adalah pasangan kemiringan pada titik yang saling bertukar koordinat. Kemiringan invers di (b, a) sama dengan kebalikan kemiringan f di (a, b).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama tentukan titik pada grafik f beserta kemiringannya, lalu tukar koordinatnya dan ambil kebalikan kemiringan itu. Misalnya, f(x) = x² berkemiringan 4 di (2, 4), sehingga inversnya berkemiringan 1/4 di (4, 2).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: f(x) = x³ berkemiringan 3 di (1, 1), sehingga inversnya berkemiringan 1/3 di titik yang sama. Latihan: tentukan kemiringan invers f(x) = √x di titik (2, 4); titik tersebut berada pada grafik invers, dan kemiringannya 4.</p>
<h4>Batas Cakupan</h4>
<p>Pembacaan geometri ini hanya memberi hubungan kemiringan, bukan rumus turunan; rumus diperoleh di Subbab B.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memberi tafsiran geometri bagi Subbab B dan menjadi bahan pemeriksaan Bab 21. Sumber: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), 2e (2025), §2.6; Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §3.6.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap kemiringan invers sama dengan negatif kemiringan asal, padahal hubungannya adalah kebalikan.</p>
</details>
<details>
<summary><h3>D. Turunan invers pada titik dengan kemiringan nol</h3></summary>
<p><strong>Catatan:</strong> Bedakan keberadaan fungsi invers dari keterdiferensialannya ketika kemiringan fungsi asal nol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan perilaku turunan invers saat kemiringan fungsi asal nol dan menghubungkannya dengan garis singgung tegak.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kemiringan asal nol yang membuat kebalikannya tidak berhingga</li>
<li>Contoh f(x) = x² di (0, 0) yang inversnya bergaris singgung tegak di titik asal</li>
<li>Kesimpulan bahwa invers tidak terturunkan di titik itu</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kemiringan nol pada fungsi asal berarti garis singgungnya mendatar. Inversnya di titik pasangan menjadi tegak, sehingga turunannya tidak berhingga dan tidak terdefinisi di titik itu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama cari titik tempat f′ = 0, lalu tentukan titik pasangannya pada invers, kemudian simpulkan sifatnya, misalnya f(x) = x² mempunyai f′(0) = 0 sehingga inversnya bergaris singgung tegak di titik asal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: invers x² pada [0, ∞), yaitu √x, tidak terturunkan di x = 0 karena garis singgungnya tegak. Latihan: tentukan titik tempat invers x³ tidak terturunkan.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan menetapkan perilaku tersebut; perilaku invers di titik ujung dan asimtot dibahas pada Bab 19.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab B dan Bab 3 Subbab A, lalu menjadi bahan Bab 19. Sumber: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §3.7; Pembanding: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), 2e (2025), §2.6.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan invers tidak ada saat kemiringan fungsi asal nol, padahal invers dapat ada tetapi tidak terturunkan.</p>
</details>
<details>
<summary><h3>E. Kasus batas: fungsi yang tidak satu-satu sehingga rumus invers tidak berlaku</h3></summary>
<p><strong>Catatan:</strong> Tekankan bahwa rumus turunan invers memerlukan fungsi satu-satu pada domain yang dipilih.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengenali kapan rumus turunan invers tidak berlaku dan memperbaikinya dengan membatasi domain.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penerapan rumus pada fungsi tidak satu-satu sebagai sumber kesalahan</li>
<li>Perbaikan melalui pemilihan satu cabang</li>
<li>Contoh f(x) = x² pada seluruh garis bilangan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Rumus turunan invers hanya berlaku bila fungsinya satu-satu pada domain yang dibahas. Pada fungsi tidak satu-satu rumus itu hanya berlaku per cabang, dan cabangnya harus disebut lebih dahulu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama periksa keberadaan invers melalui uji garis mendatar. Jika gagal, batasi domain, lalu terapkan rumus pada cabang terpilih, misalnya x² pada [0, ∞).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: x² pada seluruh garis bilangan tidak memiliki invers fungsi. Untuk y &gt; 0, kedua cabang inversnya adalah √y dan −√y, dengan turunan masing-masing 1/(2√y) dan −1/(2√y). Pada [0, ∞), inversnya tunggal, yaitu √y. Latihan: tentukan kedua turunan cabang untuk y &gt; 0.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulang pemeriksaan satu-satu dari Bab 2; fokusnya pada akibat kegagalan syarat bagi rumus turunan invers.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menutup Bab 9 dan menyiapkan penerapannya pada Bab 10 serta Bab 11. Sumber: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §1.4; Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §1.5.</p>
<h4>Kesalahan umum</h4>
<p>Memakai rumus invers tanpa memeriksa syarat satu-satu, sehingga cabang yang digunakan tidak dinyatakan.</p>
</details>
</details>
<details>
<summary><h2>Bab 10: Turunan Invers Trigonometri Dasar</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengembangkan turunan arcsin, arccos, dan arctan dari rumus invers umum beserta bentuk penyederhanaannya. Turunan di sini dibangun dari rumus invers yang sudah dibuktikan pada Bab 9, bukan dari pengantar Buku 04, sehingga batas perkenalan tetap berada di sana.</p>
<details>
<summary><h3>A. Turunan arcsin dan arccos</h3></summary>
<p><strong>Catatan:</strong> Perhatikan cabang utama arcsin dan arccos serta domain turunan pada titik-titik interior.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menurunkan turunan arcsin dan arccos melalui rumus invers umum serta menjelaskan bahwa hasilnya berbeda tanda.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Hasil turunan arcsin sebesar 1/√(1 − x²)</li>
<li>Hasil turunan arccos sebesar −1/√(1 − x²)</li>
<li>Contoh penurunan arcsin melalui rumus 1/f′(g(x))</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Turunan arcsin x adalah 1/√(1 − x²) untuk |x| &lt; 1, sedangkan turunan arccos x adalah −1/√(1 − x²). Keduanya berlaku hanya di dalam selang terbuka karena di x = ±1 garis singgungnya tegak.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama tulis f(x) = sin x dan g = arcsin beserta hubungan cos(g(x)) = √(1 − x²), lalu pakai rumus 1/f′(g(x)), kemudian sederhanakan, misalnya 1/cos(arcsin x) = 1/√(1 − x²).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: turunan arcsin x di x = 0,5 bernilai 1/√(1 − 0,25) = 1,1547, dan turunan arccos x di titik yang sama bernilai −1,1547. Latihan: turunkan arcsin(3x) dengan aturan rantai.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulang pengenalan invers trigonometri di Buku 04 Bab 10; fokus pada penurunan rumus dari rumus invers umum dan bentuk bakunya.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai rumus invers Bab 9 Subbab B dan menjadi dasar Subbab B sampai E. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §3.6; Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §3.7.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan syarat |x| &lt; 1 sehingga menganggap turunan terdefinisi pada x = ±1.</p>
</details>
<details>
<summary><h3>B. Turunan arctan dan bentuk bakunya</h3></summary>
<p><strong>Catatan:</strong> Jaga ketepatan letak kuadrat pada penyebut turunan arctan dan penerapan aturan rantai.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menurunkan turunan arctan melalui rumus invers umum dan menjelaskan bahwa hasilnya terdefinisi di seluruh garis bilangan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Hasil turunan arctan sebesar 1/(1 + x²)</li>
<li>Sebab hasilnya terdefinisi di semua x: 1 + tan² sudut = sec² sudut yang tak pernah nol</li>
<li>Contoh turunan arctan(2x) dengan aturan rantai</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Turunan arctan x adalah 1/(1 + x²). Bentuk ini terdefinisi untuk setiap x karena penyebutnya selalu positif, berbeda dari arcsin dan arccos yang terbatas pada selang tertentu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama tulis f(x) = tan x dan g = arctan, lalu pakai hubungan 1 + tan²(g(x)) = 1 + x², kemudian pakai rumus invers umum, misalnya hasilnya 1/(1 + x²).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: turunan arctan x di x = 1 bernilai 0,5, dan turunan arctan(2x) bernilai 2/(1 + 4x²). Latihan: turunkan arctan(x/3).</p>
<h4>Batas Cakupan</h4>
<p>Bentuk baku menjadi hasil akhir; penyederhanaan lain melalui identitas trigonometri tidak dituntut.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai hasil Subbab A sebagai pembanding dan menjadi bahan Subbab C. Sumber: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §3.7; Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §3.6.</p>
<h4>Kesalahan umum</h4>
<p>Menuliskan turunan arctan sebagai 1/(1 + x)², sehingga letak kuadratnya keliru.</p>
</details>
<details>
<summary><h3>C. Penerapan aturan rantai pada invers trigonometri</h3></summary>
<p><strong>Catatan:</strong> Tekankan aturan rantai dan domain tempat turunan invers trigonometri terdefinisi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menurunkan arcsin(u(x)) dan arctan(u(x)) dengan aturan rantai.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Bentuk umum turunan arcsin(u) sebesar u′/√(1 − u²)</li>
<li>Bentuk umum turunan arctan(u) sebesar u′/(1 + u²)</li>
<li>Contoh arcsin(x²) dan arctan(e^x)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Bentuk umum turunan invers trigonometri adalah hasil kali turunan fungsi dalam dengan turunan bentuk dasarnya. Fungsi dalam boleh berupa polinomial, eksponensial, atau fungsi lain yang terturunkan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama tandai fungsi dalam u(x), lalu hitung u′, kemudian kalikan dengan turunan bentuk dasarnya, misalnya arcsin(x²) menjadi 2x/√(1 − x⁴).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: turunan arcsin(x²) adalah 2x/√(1 − x⁴) untuk |x| &lt; 1, dan turunan arctan(e^x) adalah e^x/(1 + e^{2x}). Latihan: turunkan arccos(1 − x²).</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada satu lapis komposisi; komposisi berlapis dengan invers di tengah dibahas pada Bab 12.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan aturan rantai Buku 04 Bab 3 dan menjadi bahan Subbab D. Sumber: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), 2e (2025), §2.6; Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §3.6.</p>
<h4>Kesalahan umum</h4>
<p>Lupa membagi dengan akar pada turunan arcsin sehingga hasilnya keliru.</p>
</details>
<details>
<summary><h3>D. Pemeriksaan hasil melalui nilai di titik tertentu</h3></summary>
<p><strong>Catatan:</strong> Jadikan nilai di titik tertentu dan kemiringan grafik sebagai pemeriksaan, bukan bukti umum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memeriksa turunan invers trigonometri di satu atau dua titik dengan membandingkannya terhadap kemiringan grafik.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemeriksaan melalui nilai numerik di titik yang mudah dihitung</li>
<li>Perbandingan dengan kemiringan grafik pada titik yang sama</li>
<li>Contoh pemeriksaan turunan arcsin di x = 0 dan arctan di x = 1</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pemeriksaan titik adalah cara memastikan hasil turunan dengan menghitung nilainya di titik yang mudah dan membandingkannya dengan kemiringan yang tampak pada grafik fungsi inversnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama pilih titik yang nilainya mudah, lalu hitung turunan menurut rumus, kemudian bandingkan dengan kemiringan grafik, misalnya turunan arcsin di x = 0 bernilai 1 dan grafiknya memang berkemiringan 1 di sana.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: turunan arctan di x = 1 bernilai 0,5 dan grafik arctan di titik itu memang lebih landai daripada garis y = x. Latihan: periksa turunan arccos di x = 0 dengan cara yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Pemeriksaan memakai satu atau dua titik; jaminan pada seluruh selang berasal dari penurunan Subbab A–C.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menutup pemeriksaan Bab 10 dan membangun kebiasaan yang dipakai pada Bab 21. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §3.6; Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §3.7.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan rumus salah dari satu titik uji yang tidak cocok, padahal selisihnya mungkin hanya akibat pembulatan.</p>
</details>
<details>
<summary><h3>E. Kasus batas: turunan di titik ujung selang</h3></summary>
<p><strong>Catatan:</strong> Bedakan nilai fungsi di titik ujung dari keberadaan turunannya di titik tersebut.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menunjukkan bahwa turunan arcsin dan arccos tidak terdefinisi di x = ±1 serta mengaitkannya dengan garis singgung tegak.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penyebut √(1 − x²) yang menjadi nol di x = ±1</li>
<li>Garis singgung tegak pada grafik arcsin di titik ujung</li>
<li>Perbandingan dengan arctan yang turunannya terdefinisi di semua x</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Turunan invers trigonometri tidak terdefinisi di titik ujung selangnya karena penyebutnya menjadi nol. Secara geometri grafiknya bergaris singgung tegak di titik itu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama periksa titik yang membuat penyebut nol dan apakah titik itu termasuk domain fungsi, lalu simpulkan sifat turunannya; misalnya arcsin tidak memiliki turunan hingga di x = ±1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: grafik arcsin memiliki garis singgung tegak saat x mendekati 1, sedangkan turunan arctan tetap berhingga untuk setiap x. Latihan: tentukan titik tempat turunan arccos tidak terdefinisi dan jelaskan gambarnya.</p>
<h4>Batas Cakupan</h4>
<p>Berhenti pada penetapan sifat di titik ujung; perilaku asimtot dan titik ujung fungsi invers dibahas pada Bab 19.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menutup Bab 10 dan menyiapkan Bab 11. Sumber: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §3.7; Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §3.6.</p>
<h4>Kesalahan umum</h4>
<p>Mengira arcsin tidak terdefinisi di x = 1, padahal nilai fungsinya ada; turunannya saja yang tidak ada.</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Turunan arccot, arcsec, dan arccsc</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghitung turunan arccot, arcsec, dan arccsc, membandingkan tanda hasilnya dengan kelompok dasar, serta menegaskan konvensi cabang dan pemakaian nilai mutlak pada turunan sekan invers. Ketiga fungsi ini jarang dipakai, sehingga kesalahan kecil pada tanda dan nilai mutlak mudah lolos tanpa diperiksa.</p>
<details>
<summary><h3>A. Turunan arccot dan konvensi cabangnya</h3></summary>
<p><strong>Catatan:</strong> Nyatakan konvensi cabang arccot sebelum menentukan tanda turunannya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menurunkan arccot dan menjelaskan ketergantungan tanda turunannya pada konvensi cabang.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Hasil turunan arccot sebesar −1/(1 + x²)</li>
<li>Dua konvensi cabang arccot yang mengubah tanda hasil</li>
<li>Contoh perbandingan dengan turunan arctan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Turunan arccot x adalah −1/(1 + x²) pada konvensi cabang (0, π). Konvensi lain memilih cabang berbeda sehingga tandanya berubah, dan pilihan konvensi harus disebutkan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama tentukan konvensi cabang yang dipakai, lalu turunkan melalui rumus invers umum, kemudian periksa tandanya terhadap arctan, misalnya arccot x = π/2 − arctan x pada satu konvensi sehingga turunannya −1/(1 + x²).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: dengan arccot x = π/2 − arctan x diperoleh turunan −1/(1 + x²), yang besarnya sama dengan turunan arctan tetapi tandanya berlawanan. Latihan: turunkan arccot(2x) dan periksa tandanya.</p>
<h4>Batas Cakupan</h4>
<p>Tidak menetapkan satu konvensi sebagai satu-satunya yang sah; konsistensi konvensi harus dijaga.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai rumus invers Bab 9 Subbab B dan melengkapi kelompok dasar Bab 10. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §3.6; Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §3.7.</p>
<h4>Kesalahan umum</h4>
<p>Menyalin turunan arctan untuk arccot tanpa memeriksa tanda menurut konvensi cabang yang dipakai.</p>
</details>
<details>
<summary><h3>B. Nilai mutlak pada turunan arcsec dan arccsc</h3></summary>
<p><strong>Catatan:</strong> Pertahankan nilai mutlak pada penyebut agar tanda turunan benar di kedua bagian domain.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menurunkan arcsec dan arccsc dengan nilai mutlak pada penyebut serta menjelaskan asalnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Hasil turunan arcsec sebesar 1/(|x|√(x² − 1))</li>
<li>Hasil turunan arccsc sebesar −1/(|x|√(x² − 1))</li>
<li>Asal nilai mutlak dari tanda sekan yang bergantung pada kuadran</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Nilai mutlak pada turunan arcsec muncul karena sekan bernilai positif di kuadran pertama dan negatif di kuadran kedua, sedangkan hasil turunannya harus berlaku di kedua cabang sekaligus.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama turunkan melalui rumus invers umum, lalu periksa tanda sekan di kedua bagian domain, kemudian tulis hasilnya dengan nilai mutlak, misalnya turunan arcsec adalah 1/(|x|√(x² − 1)).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: turunan arcsec di x = 2 bernilai 1/(2√3) ≈ 0,2887, dan di x = −2 bernilai sama karena nilai mutlaknya. Latihan: turunkan arccsc(3x).</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulang sifat sekan di kedua kuadran; sifat dari Buku 02 Bab 14 digunakan untuk menjelaskan nilai mutlak.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai hasil Subbab A dan menyiapkan perbandingan pada Subbab C. Sumber: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §3.7; Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §3.6.</p>
<h4>Kesalahan umum</h4>
<p>Menghilangkan nilai mutlak pada penyebut sehingga tanda turunan di x negatif menjadi keliru.</p>
</details>
<details>
<summary><h3>C. Membandingkan tanda hasil dengan kelompok dasar</h3></summary>
<p><strong>Catatan:</strong> Gunakan tabel tanda untuk memeriksa hasil, bukan menggantikan penurunan dan aturan rantai.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun tabel tanda keenam turunan invers trigonometri dan menggunakannya untuk memeriksa hasil.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tabel tanda: arcsin positif, arccos negatif, arctan positif, arccot negatif</li>
<li>Tanda arcsec positif dan arccsc negatif pada kedua bagian domain</li>
<li>Contoh pemeriksaan cepat melalui tabel itu</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Tabel pembanding tanda adalah daftar keenam turunan invers trigonometri beserta tandanya. Tabel itu memudahkan pemeriksaan hasil, karena kekeliruan tanda adalah kesalahan paling sering pada kelompok fungsi ini.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama tulis hasil turunan yang diperoleh, lalu bandingkan tandanya dengan tabel, kemudian periksa ulang penurunannya bila tandanya berbeda, misalnya turunan arccos harus negatif di seluruh selang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: turunan arccot yang ditulis positif langsung ketahuan keliru dari tabel, dan turunan arccsc yang ditulis positif juga keliru. Latihan: periksa tanda hasil turunan keenam fungsi itu pada x = 2.</p>
<h4>Batas Cakupan</h4>
<p>Tabel hanya menjadi alat pemeriksaan cepat, bukan pengganti penurunan.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini merangkum Bab 10 dan Bab 11 dalam tabel pemeriksaan. Sumber: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), 2e (2025), §2.6; Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §3.7.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan tabel sebagai pengganti penurunan sehingga komposisi fungsi diturunkan tanpa aturan rantai.</p>
</details>
<details>
<summary><h3>D. Domain dan batas keberlakuan ketiga turunan</h3></summary>
<p><strong>Catatan:</strong> Tekankan pemeriksaan domain turunan, terutama batas cabang utama fungsi invers trigonometri.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menetapkan domain setiap turunan dan menjelaskan perbedaannya dari kelompok dasar.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Domain arcsec dan arccsc: |x| &gt; 1 sehingga penyebutnya tak pernah nol</li>
<li>Domain arccot: seluruh bilangan karena penyebutnya 1 + x²</li>
<li>Contoh pemeriksaan nilai di x = 1 dan x = 0,5 pada arcsec</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Domain turunan pada kelompok ini berbeda-beda. Turunan arcsec dan arccsc hanya berlaku untuk |x| &gt; 1, sedangkan turunan arccot berlaku di seluruh bilangan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama periksa penyebut hasil turunan, lalu tentukan nilai yang membuatnya nol atau tak terdefinisi, kemudian tuliskan domainnya, misalnya arcsec memerlukan |x| &gt; 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: turunan arcsec tidak terdefinisi di x = 1 dan tidak berlaku untuk |x| &lt; 1, sedangkan turunan arccot terdefinisi di semua x. Latihan: tentukan domain turunan arccsc(2x).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada domain; perilaku grafik dekat batas dibahas pada Bab 19.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini melengkapi A dan B serta menyiapkan pemeriksaan pada E. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §3.6; Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §3.7.</p>
<h4>Kesalahan umum</h4>
<p>Memakai turunan arcsec di x = 0,5 tanpa memeriksa bahwa fungsinya tidak terdefinisi di sana.</p>
</details>
<details>
<summary><h3>E. Kasus batas: turunan yang berubah tanda di antara dua cabang</h3></summary>
<p><strong>Catatan:</strong> Perjelas peran nilai mutlak dalam rumus turunan arcsec dan arccsc pada kedua cabang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menunjukkan perubahan tanda turunan arcsec dan arccsc antarcabang serta menuliskannya dengan benar.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Dua cabang arcsec: x ≥ 1 dan x ≤ −1</li>
<li>Penulisan hasil dengan nilai mutlak yang menyatukan kedua cabang</li>
<li>Contoh perbandingan penulisan dengan dan tanpa nilai mutlak</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Perubahan tanda antara dua cabang adalah keadaan ketika hasil turunan berbeda tanda pada x positif dan x negatif. Nilai mutlak pada penyebut menyatukan kedua bentuk itu menjadi satu rumus.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk arcsec x, turunan pada x &gt; 1 adalah 1/(x√(x² − 1)) dan pada x &lt; −1 adalah −1/(x√(x² − 1)); bentuk gabungannya 1/(|x|√(x² − 1)). Untuk arccsc x, turunan pada x &gt; 1 adalah −1/(x√(x² − 1)) dan pada x &lt; −1 adalah 1/(x√(x² − 1)); bentuk gabungannya −1/(|x|√(x² − 1)).</p>
<h4>Contoh &amp; latihan</h4>
<p>Di x = 2 dan x = −2, turunan arcsec bernilai 1/(2√3). Bentuk gabungan dengan nilai mutlak memberikan nilai yang benar pada kedua cabang. Latihan: periksa penulisan turunan arccsc di x = −3.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada penyatuan rumus; turunan invers trigonometri yang lebih rumit dibahas seperlunya pada Bab 12.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menutup Bab 11 dan menegaskan pentingnya nilai mutlak. Sumber: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §3.7; Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §3.6.</p>
<h4>Kesalahan umum</h4>
<p>Memakai satu rumus tanpa nilai mutlak pada kedua cabang sehingga tanda turunan untuk x negatif keliru.</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Komposisi Berlapis dengan Fungsi Invers</h2></summary>
<p><strong>Catatan:</strong> Bab ini menangani rantai komposisi yang memuat fungsi invers di tengah, termasuk penggabungan dengan aturan rantai biasa. Kesulitannya bukan pada aturan yang dipakai, melainkan pada urutan lapisan: fungsi mana yang di luar, mana yang di dalam, dan pada titik mana turunan fungsi dalam harus dihitung.</p>
<details>
<summary><h3>A. Mengurai lapisan komposisi yang memuat invers</h3></summary>
<p><strong>Catatan:</strong> Fokuskan penguraian komposisi dari lapisan terluar hingga terdalam dan tandai fungsi invers.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengurai komposisi berlapis dari luar ke dalam dan menandai lapisan yang berupa fungsi invers.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penandaan lapisan luar, tengah, dan dalam pada satu rumus</li>
<li>Contoh arcsin(x²/2), ln(arctan x), dan e^{arcsin x}</li>
<li>Daftar lapisan sebagai langkah sebelum menurunkan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Lapisan komposisi adalah fungsi-fungsi yang tersusun dari luar ke dalam pada satu rumus. Mengurai lapisan berarti menuliskannya sebagai daftar, sehingga setiap aturan turunan dapat diterapkan pada lapisan yang tepat.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama tandai fungsi terluar, lalu lapisan berikutnya, kemudian lapisan terdalam, misalnya ln(arctan x) berlapis ln di luar dan arctan di dalam.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: arcsin(x²/2) berlapis arcsin di luar dan x²/2 di dalam, sedangkan e^{arcsin x} berlapis eksponensial di luar dan arcsin di dalam. Latihan: uraikan lapisan arctan(√(x + 1)).</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulang aturan rantai Buku 04 Bab 3; fokus pada penguraian lapisan yang memuat invers.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai konsep komposisi Buku 01 Bab 17 dan menjadi dasar Subbab B–E. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §3.6; Pembanding: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), 2e (2025), §2.6.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap lapisan dalam sama dengan lapisan luar sehingga komposisi berlapis hanya diturunkan sekali.</p>
</details>
<details>
<summary><h3>B. Aturan rantai berlapis dengan invers di tengah</h3></summary>
<p><strong>Catatan:</strong> Pastikan setiap turunan lapisan dievaluasi pada keluaran lapisan di bawahnya dan cantumkan domain.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menurunkan komposisi tiga lapis yang memuat fungsi invers di lapisan tengah dengan mengalikan turunan tiap lapisan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perkalian turunan lapisan luar, tengah, dan dalam secara berurutan</li>
<li>Contoh ln(arctan x) yang memberi 1/((1 + x²) arctan x)</li>
<li>Pemeriksaan hasil melalui kesederhanaan bentuk akhirnya</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Aturan rantai berlapis adalah penerapan aturan rantai berulang, sekali untuk setiap lapisan. Hasilnya berupa perkalian turunan semua lapisan, dievaluasi pada lapisan di bawahnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Turunan ln(arctan x) adalah (1/arctan x)·1/(1 + x²), dengan domain x &gt; 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Turunan ln(arctan x) adalah 1/((1 + x²) arctan x), untuk x &gt; 0. Turunan e^{arcsin x} adalah e^{arcsin x}/√(1 − x²), untuk −1 &lt; x &lt; 1. Latihan: turunkan arcsin(ln x).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada tiga lapisan; komposisi yang lebih dalam memakai pola sama tanpa aturan baru.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai hasil Bab 10 dan 11 sebagai turunan lapisan tengah. Sumber: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), 2e (2025), §2.5; Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §3.6.</p>
<h4>Kesalahan umum</h4>
<p>Mengevaluasi turunan lapisan pada x, bukan pada keluaran lapisan di bawahnya.</p>
</details>
<details>
<summary><h3>C. Komposisi yang saling membatalkan</h3></summary>
<p><strong>Catatan:</strong> Bedakan pembatalan fungsi invers pada cabang utama dari komposisi yang tidak global saling membatalkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyederhanakan komposisi fungsi dan inversnya sebelum menurunkan serta membandingkannya dengan aturan rantai.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penyederhanaan sin(arcsin x) menjadi x pada domain yang sah</li>
<li>Penyederhanaan ln(e^x) menjadi x dan e^{ln x} menjadi x untuk x &gt; 0</li>
<li>Contoh perbandingan hasil dengan dan tanpa penyederhanaan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Komposisi yang saling membatalkan adalah komposisi fungsi dengan inversnya sendiri. Pada domain yang sah hasilnya kembali menjadi masukan, sehingga turunannya menjadi satu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama periksa apakah komposisinya benar-benar saling membatalkan pada domain yang dibahas, lalu sederhanakan, kemudian turunkan hasil sederhananya, misalnya sin(arcsin x) = x sehingga turunannya 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: turunan sin(arcsin x) adalah 1 untuk |x| &lt; 1, sedangkan turunan arcsin(sin x) hanya 1 pada selang [−π/2, π/2] dan berubah tanda di luarnya. Latihan: turunkan cos(arccos(2x)).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas penyederhanaan komposisi yang tidak saling membatalkan; gunakan aturan rantai biasa.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai sifat saling membatalkan Bab 2 Subbab A dan menjadi bahan pemeriksaan Subbab D. Sumber: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §1.4; Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §1.5.</p>
<h4>Kesalahan umum</h4>
<p>Menyederhanakan arcsin(sin x) menjadi x untuk semua x, padahal hanya berlaku pada cabang utamanya.</p>
</details>
<details>
<summary><h3>D. Pemeriksaan hasil melalui domain dan tanda</h3></summary>
<p><strong>Catatan:</strong> Cantumkan domain turunan secara tepat dan bedakan batas domain fungsi dari titik turunan yang berlaku.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memeriksa turunan komposisi berlapis dengan menetapkan domain dan menguji tandanya pada beberapa titik.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penetapan domain hasil turunan dari batas setiap lapisan</li>
<li>Pemeriksaan tanda pada satu titik di setiap penggal domain</li>
<li>Contoh pemeriksaan pada ln(arctan x) yang menuntut x &gt; 0</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pemeriksaan domain dan tanda adalah cara memastikan hasil turunan komposisi berlapis masuk akal. Domainnya ditetapkan dari batas semua lapisan, dan tandanya diperiksa pada satu titik di setiap penggal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk arcsin(ln x), fungsi terdefinisi pada 1/e ≤ x ≤ e, tetapi turunannya hanya berlaku pada 1/e &lt; x &lt; e.</p>
<h4>Contoh &amp; latihan</h4>
<p>Turunan ln(arctan x) positif untuk x &gt; 0. Turunan arcsin(ln x) berlaku hanya untuk 1/e &lt; x &lt; e. Latihan: tentukan domain dan tanda turunan arctan(√(x − 1)).</p>
<h4>Batas Cakupan</h4>
<p>Gunakan satu titik uji per penggal; tanda di seluruh penggal ditentukan oleh tanda faktor, seperti pada Buku 06 Bab 2.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai penetapan domain Buku 01 Bab 12 dan membentuk kebiasaan kerja Bab 18. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §3.6; Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §3.7.</p>
<h4>Kesalahan umum</h4>
<p>Melaporkan turunan tanpa domain sehingga rumus digunakan di luar selang yang sah.</p>
</details>
<details>
<summary><h3>E. Kasus batas: komposisi yang turunannya tidak dapat disederhanakan</h3></summary>
<p><strong>Catatan:</strong> Tekankan bahwa bentuk turunan yang panjang boleh dipertahankan selama tetap ekuivalen dan sah pada domainnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menangani turunan komposisi yang panjang dan menentukan kapan perlu disederhanakan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Contoh hasil panjang pada arcsin(x/(1 + x²))</li>
<li>Kriteria penyederhanaan: menghilangkan pengulangan, bukan mengejar bentuk pendek</li>
<li>Pemeriksaan bahwa bentuk panjang dan bentuk sederhana bernilai sama</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Hasil yang tidak dapat disederhanakan adalah hasil turunan yang bentuknya panjang dan tidak berubah menjadi bentuk ringkas. Bentuk semacam itu tetap sah, dan penyederhanaan hanya dilakukan bila menghilangkan pengulangan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama turunkan seperti biasa, lalu periksa apakah ada faktor yang sama di pembilang dan penyebut, kemudian sederhanakan seperlunya, misalnya arcsin(x/(1 + x²)) memberi hasil panjang yang tetap sah tanpa disederhanakan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: turunan arcsin(x/(1 + x²)) memuat √(1 − x²/(1 + x²)²) yang dapat ditulis ulang tetapi tidak menjadi jauh lebih pendek. Latihan: turunkan arctan(x/(1 − x)) dan putuskan perlunya penyederhanaan.</p>
<h4>Batas Cakupan</h4>
<p>Tidak menuntut satu bentuk akhir; hasil harus setara dengan bentuk baku pada titik uji.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menutup Bab 12 dan menyiapkan Bab 13. Sumber: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), 2e (2025), §2.5; Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §3.6.</p>
<h4>Kesalahan umum</h4>
<p>Penyederhanaan yang keliru dapat mengubah nilai turunan.</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Aplikasi Turunan Invers dalam Persamaan Transenden</h2></summary>
<p><strong>Catatan:</strong> Bab ini memakai turunan invers untuk menganalisis persamaan yang memuat logaritma, arktangen, dan eksponen. Bentuk persamaan semacam itu jarang dapat diselesaikan secara eksplisit, sehingga yang ditetapkan adalah keberadaan jawaban, letaknya, dan kemiringan kurva di titik jawabannya.</p>
<details>
<summary><h3>A. Menetapkan keberadaan jawaban melalui kemonotonan</h3></summary>
<p><strong>Catatan:</strong> Bedakan keberadaan akar dari ketunggalannya: perubahan tanda memberi keberadaan, sedangkan kemonotonan menjamin ketunggalan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan keberadaan dan ketunggalan solusi persamaan transenden melalui perubahan tanda dan kemonotonan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemeriksaan tanda fungsi di kedua ujung selang</li>
<li>Kemonotonan sebagai jaminan ketunggalan jawaban</li>
<li>Contoh persamaan x = e^{−x} yang mempunyai satu jawaban</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Keberadaan jawaban ditetapkan oleh perubahan tanda fungsi pada sebuah selang, sedangkan ketunggalannya ditetapkan oleh kemonotonan fungsi pada selang itu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama susun fungsi selisih kedua ruas, lalu periksa tandanya di kedua ujung selang, kemudian periksa turunannya untuk memastikan kemonotonan, misalnya f(x) = x − e^{−x} berubah tanda dari negatif ke positif pada [0, 1] dan naik tegas.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: x = e^{−x} mempunyai tepat satu jawaban sekitar 0,5671 karena f(x) = x − e^{−x} naik tegas dengan f(0) = −1 dan f(1) ≈ 0,632. Latihan: tunjukkan x = cos x mempunyai satu jawaban di [0, 1].</p>
<h4>Batas Cakupan</h4>
<p>Tidak merinci metode numerik; Newton dan sekan telah dibahas pada Buku 05 Bab 17.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai kemonotonan Buku 06 Bab 3 dan menjadi dasar Subbab B–E. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §4.3; Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §3.8.</p>
<h4>Kesalahan umum</h4>
<p>Perubahan tanda saja tidak menjamin ketunggalan; periksa juga kemonotonan.</p>
</details>
<details>
<summary><h3>B. Kemiringan kurva invers di titik jawaban</h3></summary>
<p><strong>Catatan:</strong> Jaga kejelasan titik pasangan fungsi dan invers saat menerapkan rumus kemiringan fungsi invers.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan kemiringan kurva invers di titik solusi persamaan transenden dengan rumus turunan fungsi invers.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penerapan rumus 1/f′(g(x)) pada titik jawaban</li>
<li>Pembacaan kemiringan sebagai laju perubahan di sekitar jawaban</li>
<li>Contoh kemiringan invers e^x di titik x = 1</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kemiringan kurva invers di titik jawaban adalah kebalikan kemiringan fungsi asal di titik pasangannya. Nilainya menunjukkan seberapa cepat perubahan kecil pada keluaran menggeser jawaban.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama tentukan titik jawaban pada fungsi asal, lalu hitung turunan fungsi asal di titik itu, kemudian ambil kebalikannya, misalnya invers e^x mempunyai kemiringan 1/e^y = 1/x di titik x.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: invers e^x, yaitu ln x, berkemiringan 1 di x = 1 karena e^x berkemiringan e⁰ = 1 di titik pasangannya (0, 1); invers arctan x, yaitu tan x pada (−π/2, π/2), berkemiringan 1 + tan² x di titik x. Latihan: tentukan kemiringan invers fungsi x + e^x di titik jawaban x = 0.</p>
<h4>Batas Cakupan</h4>
<p>Menggunakan rumus turunan fungsi invers yang telah dibuktikan pada Bab 9 tanpa menurunkannya kembali.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai rumus invers Bab 9 Subbab B dan menjadi bahan tafsiran pada Subbab C. Sumber: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §3.7; Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §3.6.</p>
<h4>Kesalahan umum</h4>
<p>Jangan memakai kemiringan fungsi asal; kemiringan invers adalah kebalikannya jika turunan asal tidak nol.</p>
</details>
<details>
<summary><h3>C. Menyelesaikan persamaan melalui fungsi invers</h3></summary>
<p><strong>Catatan:</strong> Tegaskan penggunaan cabang utama invers trigonometri serta pemeriksaan domain dan solusi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyelesaikan persamaan transenden dengan menerapkan fungsi invers dan memeriksa domain jawabannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penerapan ln pada kedua ruas persamaan eksponensial</li>
<li>Penerapan arctan pada persamaan yang memuat tangen</li>
<li>Contoh 2^{x} = 5 dan tan x = 3 dengan x di cabang utama</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Penyelesaian melalui invers adalah cara mengubah persamaan transenden menjadi bentuk aljabar dengan menerapkan fungsi invers pada kedua ruas. Cara ini hanya sah bila jawabannya berada di dalam selang cabang utama.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama isolasi bentuk transendennya, lalu terapkan invers yang sesuai pada kedua ruas, kemudian periksa jawabannya, misalnya 2^x = 5 memberi x = ln 5/ln 2 ≈ 2,3219.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: 2^x = 5 memberi x ≈ 2,3219, dan tan x = 3 pada cabang utama memberi x = arctan 3 ≈ 1,2490. Latihan: selesaikan e^{2x} = 7 dan arcsin x = 0,3.</p>
<h4>Batas Cakupan</h4>
<p>Tidak merinci penyelesaian mult cabang; solusi cabang lain diperoleh dengan menambahkan kelipatan periode.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai cabang utama Bab 8 dan menjadi bahan pemeriksaan Subbab D. Sumber: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), 2e (2025), §2.6; Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §1.4.</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan invers tanpa memeriksa cabang dapat menghasilkan jawaban di luar selang yang diminta.</p>
</details>
<details>
<summary><h3>D. Menaksir jawaban dan memeriksa ketelitiannya</h3></summary>
<p><strong>Catatan:</strong> Laporkan taksiran bersama selang yang mendukung ketelitiannya; pastikan nilai fungsi dan tanda dihitung benar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menaksir solusi persamaan transenden dengan pendekatan bertahap dan melaporkan ketelitiannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penyempitan selang melalui beberapa nilai uji</li>
<li>Pelaporan jawaban beserta lebar selang pemeriksanya</li>
<li>Contoh penaksiran jawaban x = cos x di [0, 1]</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Taksiran jawaban adalah nilai pendekatan yang diperoleh dengan menyempitkan selang. Ketelitiannya dinyatakan oleh lebar selang terakhir, bukan oleh banyaknya angka yang ditulis.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pilih dua nilai yang memberi tanda berbeda untuk fungsi selisih, lalu sempitkan selang bertahap dan laporkan selang tersebut. Untuk f(x)=cos x−x, akar berada di antara 0,73 dan 0,74.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk f(x)=cos x−x, f(0,73)≈0,01517 dan f(0,74)≈−0,00153. Jadi akar berada di (0,73; 0,74), dengan taksiran sekitar 0,7391; selang ini sendiri tidak membenarkan klaim ketelitian ±0,0001. Latihan: taksir akar x = e^{−x} pada selang selebar 0,01.</p>
<h4>Batas Cakupan</h4>
<p>Membahas penyempitan selang sederhana; Newton untuk ketelitian tinggi telah dibahas pada Buku 05 Bab 17.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai pemeriksaan tanda Subbab A dan menjadi bahan verifikasi Bab 21. Sumber: Burden, Faires, dan Burden, <em>Numerical Analysis</em> 10e, Cengage (2016), , Cengage (2016), §2.1; Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §3.9.</p>
<h4>Kesalahan umum</h4>
<p>Taksiran dengan banyak angka tanpa selang pendukung tidak menunjukkan ketelitiannya.</p>
</details>
<details>
<summary><h3>E. Kasus batas: persamaan dengan lebih dari satu jawaban</h3></summary>
<p><strong>Catatan:</strong> Uji jumlah solusi secara menyeluruh; ketidakmonotonan saja tidak membuktikan bahwa solusi lebih dari satu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menunjukkan persamaan transenden dengan lebih dari satu solusi dan menjelaskan keterbatasan kemonotonan untuk menjamin ketunggalan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Contoh persamaan yang memotong dua kali karena fungsinya tidak monoton</li>
<li>Penetapan jumlah jawaban melalui pemeriksaan tanda pada beberapa selang</li>
<li>Contoh ln x = x/4 yang mempunyai dua jawaban positif</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Persamaan dengan lebih dari satu jawaban terjadi ketika fungsi selisihnya tidak monoton pada selang yang diperiksa. Pada keadaan itu setiap selang perubahan tanda harus diperiksa terpisah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Persamaan e^{−x}=x² hanya mempunyai satu solusi real, yaitu solusi positif sekitar 0,7035; tidak ada solusi negatif karena e^{−x}&gt;x² untuk x&lt;0. Untuk contoh dengan lebih dari satu solusi, gunakan ln x=x/4, yang mempunyai dua solusi positif.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: e^{−x}=x² mempunyai satu solusi real sekitar 0,7035 dan tidak mempunyai solusi negatif. Latihan: tentukan jumlah solusi ln x=x/4; persamaan ini mempunyai dua solusi positif.</p>
<h4>Batas Cakupan</h4>
<p>Menetapkan jumlah solusi saja; penghitungan berketelitian tinggi diserahkan ke Bab 21.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menutup Bab 13 dan menyiapkan aplikasi Bab 14. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §4.3; Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §3.8.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menyimpulkan jumlah solusi hanya dari grafik pada jendela yang terlalu sempit.</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Aplikasi Implisit dalam Model Fisika dan Ekonomi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memodelkan besaran yang saling terikat persamaan seperti kurva indiferen dan lintasan, lalu menurunkannya secara implisit. Nilai tambahnya bukan pada rumus baru, melainkan pada pembacaan hasil: angka yang diperoleh selalu berarti perubahan satu besaran terhadap besaran lain sepanjang batasan yang dipegang tetap.</p>
<details>
<summary><h3>A. Kurva indiferen dan tingkat substitusi marginal</h3></summary>
<p><strong>Catatan:</strong> Tekankan bahwa turunan implisit menyatakan laju substitusi lokal antara dua barang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menurunkan kurva indiferen secara implisit dan menafsirkan turunannya sebagai tingkat substitusi antara dua barang.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Bentuk umum kurva indiferen xy = k atau x^a y^b = k</li>
<li>Hasil dy/dx = −y/x yang menyatakan tingkat substitusi marginal</li>
<li>Contoh kurva xy = 36 dengan tingkat substitusi di titik (6, 6)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kurva indiferen adalah himpunan pasangan dua barang yang memberi tingkat kepuasan sama. Tingkat substitusi marginal adalah perubahan jumlah satu barang yang diperlukan untuk mengganti satu satuan barang lain tanpa mengubah kepuasan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama turunkan persamaan kepuasan secara implisit, lalu selesaikan dy/dx, kemudian tafsirkan hasilnya sebagai perbandingan, misalnya xy = 36 memberi y + x y′ = 0 sehingga y′ = −y/x.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada xy = 36 di titik (6, 6) tingkat substitusinya −1, dan di titik (3, 12) menjadi −4, artinya penggantian menjadi makin mahal. Latihan: tentukan tingkat substitusi x²y = 32 di titik (4, 2).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas fungsi manfaat umum atau keseimbangan konsumen; hanya bentuk kurva yang digunakan.</p>
<h4>Keterkaitan</h4>
<p>Memakai Bab 1 Subbab A dan menjadi bahan perbandingan Subbab B. Sumber: Chiang dan Wainwright, <em>Fundamental Methods of Mathematical Economics</em> 4e, McGraw-Hill (2005), , McGraw-Hill (2005), §8.5; Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §3.5.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap tanda negatif berarti kepuasan berkurang, padahal tanda itu menunjukkan arah penggantian barang.</p>
</details>
<details>
<summary><h3>B. Isokuan dan tingkat substitusi teknis</h3></summary>
<p><strong>Catatan:</strong> Pastikan peubah terikat dan arah rasio substitusi teknis dinyatakan secara konsisten.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menurunkan isokuan secara implisit dan menafsirkan turunannya sebagai tingkat pertukaran dua masukan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Bentuk isokuan seperti K L = c atau K^{0,5} L^{0,5} = q</li>
<li>Hasil dK/dL yang menyatakan pertukaran tenaga kerja dengan modal</li>
<li>Contoh isokuan K L = 100 di titik (10, 10) dan (5, 20)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Isokuan adalah himpunan pasangan masukan produksi yang menghasilkan keluaran sama. Tingkat substitusi teknis adalah perubahan jumlah satu masukan yang diperlukan untuk mengganti satu satuan masukan lain tanpa mengubah keluaran.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dengan K sebagai peubah terikat dan L sebagai peubah bebas, KL = 100 memberi dK/dL = −K/L.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada KL = 100, dK/dL = −1 di (10, 10), sedangkan dK/dL = −1/4 di (K, L) = (5, 20). Latihan: tentukan dK/dL untuk K^{0,5}L^{0,5} = 10 di (K, L) = (4, 25); hasilnya −4/25.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas peminimuman biaya produksi dalam Buku 05 Bab 15; hanya bentuk isokuan yang diturunkan.</p>
<h4>Keterkaitan</h4>
<p>Memakai pola Subbab A dan menjadi bahan pemeriksaan Subbab C. Sumber: Chiang dan Wainwright, <em>Fundamental Methods of Mathematical Economics</em> 4e, McGraw-Hill (2005), , McGraw-Hill (2005), §8.5; Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §3.8.</p>
<h4>Kesalahan umum</h4>
<p>Menukar peubah terikat tanpa menyesuaikan tanda dan rasio hasil turunan.</p>
</details>
<details>
<summary><h3>C. Lintasan partikel dan garis singgungnya</h3></summary>
<p><strong>Catatan:</strong> Bedakan kemiringan garis singgung dari kecepatan partikel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan garis singgung lintasan implisit dan menafsirkannya sebagai arah lintasan di suatu titik.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Bentuk lintasan seperti x² + 4y² = 16 atau x² − y² = 4</li>
<li>Penentuan kemiringan dan arah gerak di satu titik</li>
<li>Contoh lintasan elips di titik (2, √3)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Lintasan implisit adalah kurva yang dilalui partikel dan dinyatakan sebagai persamaan yang mengikat kedua koordinat. Garis singgungnya menunjukkan arah gerak sesaat di satu titik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama hitung dy/dx secara implisit, lalu tentukan nilainya di titik yang dibahas, kemudian tuliskan garis singgungnya, misalnya x² + 4y² = 16 memberi y′ = −x/(4y).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada x² + 4y² = 16 di titik (2, √3) kemiringannya −1/(2√3) ≈ −0,2887, sehingga garis singgungnya y − √3 = −0,2887(x − 2). Latihan: tentukan garis singgung x² − y² = 4 di titik (3, √5).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas kecepatan dan percepatan terhadap waktu; persamaan hanya mengikat kedua koordinat.</p>
<h4>Keterkaitan</h4>
<p>Memakai garis singgung Bab 3 Subbab D dan menjadi bahan tafsiran Subbab D. Sumber: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §3.8; Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §3.5.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap kemiringan garis singgung sebagai kecepatan, padahal kemiringan hanya menunjukkan arah lintasan.</p>
</details>
<details>
<summary><h3>D. Membaca hasil turunan sebagai laju penggantian</h3></summary>
<p><strong>Catatan:</strong> Tekankan bahwa tafsiran turunan berlaku secara lokal untuk perubahan kecil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menafsirkan turunan implisit sebagai laju penggantian dan menyatakannya dalam konteks model.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Aturan penafsiran: hasil turunan dibaca sebagai per satuan peubah bebas</li>
<li>Pemeriksaan tanda dan besaran hasil pada dua titik berbeda</li>
<li>Contoh kalimat tafsiran pada kurva indiferen dan pada lintasan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Laju penggantian adalah banyaknya perubahan peubah terikat untuk setiap satu satuan perubahan peubah bebas sepanjang batasan tetap dipegang. Nilai turunan implisit selalu dibaca dengan cara ini.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama sebut batasan yang dipegang tetap, lalu sebut peubah bebasnya, kemudian nyatakan hasilnya sebagai perbandingan, misalnya pada xy = 36 di titik (3, 12) setiap tambahan satu unit x menuntut pengurangan empat unit y.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada lintasan x² + 4y² = 16 di titik (2, √3) setiap tambahan kecil x menurunkan y sebesar 0,2887 kali tambahan itu. Latihan: tuliskan kalimat tafsiran untuk isokuan K L = 100 di titik (K, L) = (5, 20).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas tafsiran perubahan besar; turunan berlaku untuk perubahan kecil, sedangkan hampiran perubahan besar dibahas di Buku 08.</p>
<h4>Keterkaitan</h4>
<p>Memakai tafsiran Subbab A sampai C dan menjadi bahan laporan pada Bab 20. Sumber: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), 2e (2025), §2.7; Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §3.8.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap turunan sebagai perbandingan jumlah total, bukan laju perubahan kecil di satu titik.</p>
</details>
<details>
<summary><h3>E. Kasus batas: model yang berlaku hanya pada sebagian kurva</h3></summary>
<p><strong>Catatan:</strong> Pisahkan domain matematis kurva dari batas keberlakuan tafsir model.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan bagian kurva implisit yang bermakna bagi model dan menyatakan batas keberlakuannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Contoh kurva indiferen yang hanya bermakna untuk x &gt; 0 dan y &gt; 0</li>
<li>Contoh lintasan yang hanya berlaku sampai titik tertentu</li>
<li>Penetapan batas sebagai bagian dari laporan hasil</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Batas keberlakuan model adalah bagian kurva tempat model masih bermakna dalam bidang asalnya. Di luar bagian itu persamaannya tetap dapat diturunkan, tetapi hasilnya tidak lagi dapat ditafsirkan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk model barang dengan jumlah tidak negatif, xy = 36 bermakna pada x &gt; 0 dan y &gt; 0. Kurva x² + 4y² = 16 merupakan elips penuh secara matematis; jika x dan y dibatasi tidak negatif, bagian yang relevan adalah busur dari (4, 0) hingga (0, 2).</p>
<h4>Contoh &amp; latihan</h4>
<p>Kurva xy = 36 tetap terdefinisi untuk x negatif, tetapi tidak bermakna sebagai jumlah barang jika jumlah barang harus positif. Kurva x² + 4y² = 16 adalah elips penuh; dengan x dan y tidak negatif, bagian modelnya terbatas pada busur dari (4, 0) sampai (0, 2). Latihan: tetapkan batas keberlakuan model KL = 100.</p>
<h4>Batas Cakupan</h4>
<p>Berhenti pada penetapan batas; pemilihan model yang lebih sesuai memerlukan pengetahuan bidang.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 14 dan menjadi bekal laporan Bab 20. Sumber: Chiang dan Wainwright, <em>Fundamental Methods of Mathematical Economics</em> 4e, McGraw-Hill (2005), , McGraw-Hill (2005), §8.5; Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §1.5.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan model di luar batas keberlakuannya sehingga hasil matematis kehilangan tafsir.</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Kekonkavan dan Titik Belok pada Kurva Implisit</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghitung turunan kedua persamaan implisit untuk menguji kecekungan dan menemukan titik belok kurva. Pada kurva implisit, kecekungan tidak selalu seragam sebagaimana pada grafik fungsi, sehingga pembacaan hasil turunan kedua harus dibatasi pada satu cabang.</p>
<details>
<summary><h3>A. Kecekungan per cabang pada kurva implisit</h3></summary>
<p><strong>Catatan:</strong> Periksa tanda turunan kedua pada tiap cabang, bukan pada kurva secara keseluruhan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan kecekungan tiap cabang kurva implisit dengan memeriksa tanda turunan kedua.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pembatasan pemeriksaan kecekungan pada satu cabang</li>
<li>Tanda d²y/dx² sebagai penentu arah lengkung cabang</li>
<li>Contoh lingkaran yang cekung ke bawah pada cabang atas dan ke atas pada cabang bawah</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kecekungan cabang adalah arah lengkung kurva pada satu cabangnya. Karena cabang atas dan cabang bawah dapat melengkung ke arah berlawanan, kecekungannya harus dinyatakan per cabang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama pilih satu cabang melalui titik uji, lalu hitung d²y/dx² pada cabang itu, kemudian tentukan tandanya, misalnya x² + y² = 25 memberi y″ = −25/y³ yang negatif pada cabang atas.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada x² + y² = 25 cabang atas cekung ke bawah karena y″ &lt; 0, sedangkan cabang bawah cekung ke atas karena y″ &gt; 0. Latihan: tentukan kecekungan x² + 4y² = 16 pada kedua cabangnya.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulang konsep kecekungan dalam Buku 06 Bab 4; konsep diterapkan pada tiap cabang kurva implisit.</p>
<h4>Keterkaitan</h4>
<p>Memakai turunan kedua Bab 4 Subbab B dan menjadi dasar Subbab B sampai E. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §4.3; Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §3.8.</p>
<h4>Kesalahan umum</h4>
<p>Menyebut seluruh kurva cekung ke atas, padahal cabang-cabangnya dapat melengkung ke arah berlawanan.</p>
</details>
<details>
<summary><h3>B. Menemukan titik belok melalui turunan kedua implisit</h3></summary>
<p><strong>Catatan:</strong> Bedakan titik belok pada cabang reguler dari perubahan kecekungan di titik singular.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan titik belok kurva implisit dengan menyelesaikan y″ = 0 dan memeriksa perubahan tanda.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penyelesaian d²y/dx² = 0 setelah penggantian y′</li>
<li>Pemeriksaan perpindahan tanda di sekitar calon titik belok</li>
<li>Contoh kurva x² − y² = 4 yang tidak mempunyai titik belok</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Titik belok kurva implisit adalah titik tempat kecekungan berganti dari satu arah ke arah lain. Calonnya diperoleh dari d²y/dx² = 0, tetapi baru sah setelah tandanya berganti.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk x² − y² = 4, y′ = x/y dan y″ = −4/y³, yang tidak nol pada cabang reguler. Untuk y² = x³, cabang y = ±x^{3/2} memiliki y″ = ±3/(4√x), sehingga masing-masing cabang tidak berubah kecekungan. Pada x² + y² = 25, y″ = −25/y³; cabang atas cekung ke bawah dan cabang bawah cekung ke atas, tanpa titik belok pada cabang reguler.</p>
<h4>Contoh &amp; latihan</h4>
<p>Kurva x² − y² = 4 tidak mempunyai titik belok pada cabang regulernya karena y″ = −4/y³ tidak pernah nol. Kurva y² = x³ memiliki cabang atas cekung ke atas dan cabang bawah cekung ke bawah untuk x &gt; 0; titik asal singular, bukan titik belok reguler. Pada x² + y² = 25, cabang atas cekung ke bawah dan cabang bawah cekung ke atas. Latihan: tentukan kecekungan tiap cabang kurva x² − 4y² = 16.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada kurva yang dapat diselesaikan; kurva lain diperiksa di titik terpilih seperti pada Subbab D.</p>
<h4>Keterkaitan</h4>
<p>Memakai Subbab A dan Bab 6 Subbab A untuk membedakan titik belok dari titik singular. Sumber: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), 2e (2025), §2.7; Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §3.5.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menyamakan titik singular dengan titik belok; kurva dapat berbalik tanpa perubahan kecekungan.</p>
</details>
<details>
<summary><h3>C. Kekonkavan pada elips dan hiperbola</h3></summary>
<p><strong>Catatan:</strong> Nyatakan kecekungan sebagai tanda y″ pada tiap cabang, bukan sebagai arah lengkung informal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan kecekungan setiap cabang elips dan hiperbola serta membandingkan bentuknya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Elips yang cekung ke bawah pada cabang atas dan cekung ke atas pada cabang bawah</li>
<li>Hiperbola yang kecekungannya berganti antar cabang</li>
<li>Contoh x²/16 + y²/9 = 1 dan x²/16 − y²/9 = 1</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Elips adalah kurva tertutup yang kedua cabangnya melengkung ke arah berlawanan, sedangkan hiperbola terdiri atas dua cabang terpisah yang masing-masing melengkung menjauhi pusatnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk x²/16 + y²/9 = 1, y″ = −81/(16y³): cabang atas cekung ke bawah dan cabang bawah cekung ke atas. Untuk x²/16 − y²/9 = 1, y″ = −81/(16y³): cabang atas cekung ke bawah dan cabang bawah cekung ke atas (sedangkan hiperbola tegak y²/9 − x²/16 = 1 memberi y″ = 81/(16y³)).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada x²/16 + y²/9 = 1, cabang atas cekung ke bawah dan cabang bawah cekung ke atas. Pada x²/16 − y²/9 = 1, cabang atas cekung ke bawah dan cabang bawah cekung ke atas. Pada y²/9 − x²/16 = 1, cabang atas cekung ke atas dan cabang bawah cekung ke bawah. Latihan: tentukan nilai y″ pada cabang atas elips x²/25 + y²/9 = 1 di x = 0.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulang irisan kerucut pada Buku 02 Bab 11; fokus pada kecekungan.</p>
<h4>Keterkaitan</h4>
<p>Memakai Subbab A dan memberi contoh untuk Bab 20. Sumber: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §3.8; Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §4.3.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menyamakan kecekungan elips dan hiperbola hanya karena bentuk persamaannya mirip.</p>
</details>
<details>
<summary><h3>D. Pemeriksaan kecekungan melalui titik terpilih</h3></summary>
<p><strong>Catatan:</strong> Batasi kesimpulan tanda turunan kedua pada lingkungan titik yang diperiksa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memeriksa kecekungan lokal kurva implisit yang sulit diselesaikan dengan menghitung turunan kedua di titik terpilih.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemilihan titik pada kurva melalui pencarian jawaban numerik</li>
<li>Penghitungan d²y/dx² di titik terpilih beserta tandanya</li>
<li>Contoh pemeriksaan pada x³ + y³ = 6xy</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pemeriksaan melalui titik terpilih adalah cara menetapkan kecekungan tanpa bentuk eksplisit, yaitu dengan menghitung turunan kedua di beberapa titik pada kurva.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada x³ + y³ = 6xy di (3, 3), diperoleh y′ = −1 dan y″ = −16/3, sehingga kurva cekung ke bawah di sekitar titik itu.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada x³ + y³ = 6xy di (3, 3), diperoleh y′ = −1 dan y″ = −16/3; kurva cekung ke bawah di sekitar titik itu. Titik (0, 0) singular, sehingga rumus turunan implisit yang membagi dengan F_y tidak berlaku di sana. Latihan: hitung y″ pada kurva x³ + y³ = 9 di titik (1, 2).</p>
<h4>Batas Cakupan</h4>
<p>Beberapa titik tidak menentukan kecekungan seluruh kurva; kesimpulan hanya berlaku di sekitar titik yang diperiksa.</p>
<h4>Keterkaitan</h4>
<p>Memakai pola audit Bab 7 Subbab D dan menjadi bahan laporan Bab 21. Sumber: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §3.8; Pembanding: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), 2e (2025), §2.7.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menggeneralisasi tanda di satu titik ke seluruh kurva karena kecekungan dapat berubah.</p>
</details>
<details>
<summary><h3>E. Kasus batas: kecekungan di sekitar titik singular</h3></summary>
<p><strong>Catatan:</strong> Hindari menetapkan kecekungan di titik singular hanya dari bentuk cabang tanpa memeriksa tandanya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan keterbatasan rumus kecekungan di titik singular dan memeriksa bentuk cabang di sekitarnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kegagalan rumus y″ di titik singular karena penyebutnya nol</li>
<li>Pemeriksaan bentuk melalui cabang di kedua sisi titik</li>
<li>Contoh y² = x³ di titik asal</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kecekungan di titik singular tidak dapat dibaca dari rumus karena turunan keduanya tidak terdefinisi di sana. Penetapannya memerlukan pemeriksaan bentuk cabang di sekitar titik itu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk y² = x³, cabang y = ±x^{3/2} (x ≥ 0) memiliki y″ = ±3/(4√x) untuk x &gt; 0: cabang atas cekung ke atas dan cabang bawah cekung ke bawah. Di titik asal, turunan kedua tidak terdefinisi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada y² = x³, titik asal singular berbentuk cusp. Untuk x &gt; 0, cabang atas cekung ke atas dan cabang bawah cekung ke bawah; jadi keduanya tidak melengkung dengan kecekungan yang sama. Latihan y² = x²(1 − x) juga memiliki titik asal singular, sehingga periksa masing-masing cabang di sekitarnya.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada pemeriksaan bentuk; klasifikasi titik singular telah dibahas pada Bab 6.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 15 dan menghubungkan Bab 4 dengan Bab 6. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §3.5; Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §3.8.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menghitung kecekungan tepat di titik singular dengan nilai pendekatan yang rentan terhadap galat numerik.</p>
</details>
</details>
<details>
<summary><h2>Bab 16: Turunan Implisit melalui Turunan Parsial</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan rumus dy/dx = −(Fx/Fy) sebagai jalan pintas untuk persamaan F(x, y) = 0, dengan mendefinisikan turunan parsial Fx dan Fy secara lokal di bawah syarat F terturunkan secara sinambung dan Fy tidak nol. Pembuktian penuh rumus itu menjadi milik Buku 16 Bab 10, sehingga di sini rumus diterima sebagai pratinjau dan dipakai dengan hati-hati.</p>
<details>
<summary><h3>A. Turunan parsial sebagai turunan dengan satu peubah ditahan</h3></summary>
<p><strong>Catatan:</strong> Tekankan bahwa peubah yang tidak diturunkan diperlakukan sebagai konstanta.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung F_x dan F_y dengan menahan peubah lain tetap serta membedakannya dari turunan biasa.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pengertian Fx: turunkan terhadap x sambil menahan y</li>
<li>Pengertian Fy: turunkan terhadap y sambil menahan x</li>
<li>Contoh F(x, y) = x² + y² − 25 yang memberi Fx = 2x dan Fy = 2y</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Turunan parsial adalah turunan fungsi dua peubah terhadap satu peubah sementara peubah lain dianggap tetap. Fx adalah turunan terhadap x, dan Fy adalah turunan terhadap y.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama pilih peubah yang diturunkan, lalu perlakukan peubah lain sebagai tetapan, kemudian turunkan seperti biasa, misalnya F = x² + y² − 25 memberi Fx = 2x dan Fy = 2y.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: F(x, y) = x²y + y³ memberi Fx = 2xy dan Fy = x² + 3y², sehingga di titik (1, 2) nilainya Fx = 4 dan Fy = 13. Latihan: hitung Fx dan Fy dari F(x, y) = x³y² − y.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada perhitungan; definisi dan pembuktian turunan parsial dibahas di Buku 16 Bab 10.</p>
<h4>Keterkaitan</h4>
<p>Memakai aturan turunan Buku 04 dan menjadi dasar Subbab B–E. Sumber: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §3.8; Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §3.5.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menyertakan faktor dy/dx saat menghitung turunan parsial terhadap x.</p>
</details>
<details>
<summary><h3>B. Rumus dy/dx = −Fx/Fy dan syaratnya</h3></summary>
<p><strong>Catatan:</strong> Periksa syarat F_y ≠ 0 sebelum menerapkan rumus turunan implisit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan dy/dx = −F_x/F_y pada F(x, y) = 0 setelah memastikan F_y ≠ 0.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Bentuk rumus dan letak tanda negatifnya</li>
<li>Syarat Fy ≠ 0 sebagai syarat keberlakuan</li>
<li>Contoh x² + y² = 25 yang memberi dy/dx = −x/y</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Rumus turunan implisit melalui turunan parsial adalah dy/dx = −Fx/Fy untuk persamaan F(x, y) = 0. Rumus ini hanya berlaku bila Fy tidak nol, yaitu ketika kurvanya tidak bergaris singgung tegak.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama susun F sebagai selisih kedua ruas, lalu hitung Fx dan Fy, kemudian periksa Fy ≠ 0 dan hitung hasilnya, misalnya F = x² + y² − 25 memberi dy/dx = −2x/2y = −x/y.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada x² + y² = 25 rumus memberi −x/y sehingga di titik (3, 4) nilainya −0,75, sama dengan hasil penurunan langsung. Latihan: pakai rumus itu pada x³ + y³ = 9 di titik (2, 1).</p>
<h4>Batas Cakupan</h4>
<p>Rumus diterima dan diterapkan dengan syaratnya; pembuktian lengkap dibahas di Buku 16 Bab 10.</p>
<h4>Keterkaitan</h4>
<p>Memakai Subbab A dan menjadi pemeriksa cepat untuk Bab 1–5. Sumber: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §3.8; Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §3.5.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menghilangkan tanda negatif pada rumus dy/dx = −F_x/F_y.</p>
</details>
<details>
<summary><h3>C. Membandingkan hasil dengan penurunan langsung</h3></summary>
<p><strong>Catatan:</strong> Tekankan bahwa kedua metode memberi hasil yang sama setelah bentuk aljabarnya disederhanakan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan turunan implisit dari rumus turunan parsial dan penurunan langsung serta menjelaskan kesetaraannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbandingan bentuk hasil pada dua persamaan berbeda</li>
<li>Alasan kesamaan: keduanya menurunkan relasi yang sama</li>
<li>Contoh perbandingan pada x²y + y³ = 8</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kesamaan hasil adalah keadaan ketika rumus turunan parsial dan penurunan langsung memberi bentuk yang sama setelah penyederhanaan. Kesamaan itu harus terjadi karena keduanya menurunkan relasi yang sama.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama hitung dengan penurunan langsung, lalu hitung dengan rumus Fx dan Fy, kemudian bandingkan bentuknya, misalnya x²y + y³ = 8 memberi −2xy/(x² + 3y²) pada kedua cara.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada x²y + y³ = 8 penurunan langsung dan rumus turunan parsial sama-sama memberi −2xy/(x² + 3y²). Latihan: bandingkan kedua cara pada x² + xy = 6.</p>
<h4>Batas Cakupan</h4>
<p>Perbandingan dilakukan setelah penyederhanaan; bentuk yang belum disederhanakan tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Memakai Bab 5 Subbab D dan menjembatani ke Bab 17. Sumber: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), 2e (2025), §2.7; Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §3.8.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap rumus turunan parsial salah hanya karena bentuknya berbeda sebelum disederhanakan.</p>
</details>
<details>
<summary><h3>D. Rumus turunan parsial untuk turunan kedua</h3></summary>
<p><strong>Catatan:</strong> Bedakan pemeriksaan tanda turunan kedua dari penentuan nilai turunan kedua.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memakai turunan parsial untuk memeriksa tanda turunan kedua dan menjelaskan batas penggunaannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemeriksaan tanda turunan kedua melalui Fx, Fy, dan turunan lanjutnya</li>
<li>Batas pemakaian: hanya sebagai pemeriksaan, bukan pengganti penurunan penuh</li>
<li>Contoh pemeriksaan pada x² + y² = 25</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pemeriksaan turunan kedua melalui turunan parsial adalah cara memastikan tanda d²y/dx² tanpa menurunkan seluruh bentuk. Caranya memakai turunan parsial orde kedua dari F dan hasil dy/dx.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama hitung Fx, Fy, Fxx, Fxy, dan Fyy, lalu substitusi ke y″ = −(Fxx Fy² − 2 Fxy Fx Fy + Fyy Fx²) / Fy³; misalnya x² + y² = 25 di (3, 4) memberi y″ = −25/64 &lt; 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada x² + y² = 25 di titik (3, 4), y″ = −25/64. Latihan: periksa tanda turunan kedua pada kurva x²y + y³ = 10 di titik (1, 2).</p>
<h4>Batas Cakupan</h4>
<p>Hanya membahas pemeriksaan tanda; penurunan penuh rumus turunan kedua menjadi bahan Buku 16.</p>
<h4>Keterkaitan</h4>
<p>Memakai Bab 4 Subbab D dan menjadi alat pemeriksaan Bab 21. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §3.5; Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §3.8.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap pemeriksaan tanda sebagai nilai turunan kedua.</p>
</details>
<details>
<summary><h3>E. Kasus batas: Fy = 0 dan hubungannya dengan garis singgung tegak</h3></summary>
<p><strong>Catatan:</strong> Jelaskan bahwa Fy = 0 membuat rumus gagal, tetapi garis singgung tegak memerlukan syarat tambahan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan kegagalan rumus turunan implisit saat Fy = 0 dan mengaitkannya dengan garis singgung tegak jika syaratnya terpenuhi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penyebut Fy = 0 yang membuat rumus tidak terdefinisi</li>
<li>Hubungan Fy = 0 dengan garis singgung tegak pada kurva</li>
<li>Contoh x² + y² = 25 di titik (±5, 0)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Keadaan Fy = 0 menandakan bahwa rumus turunan parsial tidak dapat dipakai. Secara geometri keadaan itu berpadanan dengan garis singgung tegak, sehingga kemiringannya memang tidak berhingga.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung Fy dan cari titik pada kurva yang membuatnya nol. Rumus dy/dx = −Fx/Fy tidak berlaku di sana; jika Fx ≠ 0 dan kurva regular, garis singgungnya tegak. Pada x² + y² = 25, Fy = 2y = 0 saat y = 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada x² + y² = 25, titik (5, 0) dan (−5, 0) memiliki Fy = 0 dan Fx = ±10 ≠ 0, sehingga garis singgungnya tegak (x = 5 dan x = −5). Latihan: cari titik dengan Fy = 0 pada x² + 4y² = 16.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas titik singular dengan Fx = Fy = 0; hal itu telah dibahas pada Bab 6.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 16 dan menghubungkan Bab 3 Subbab A dengan Bab 6. Sumber: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §3.8; Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §3.5.</p>
<h4>Kesalahan umum</h4>
<p>Memakai rumus saat Fy = 0 dan menuliskan hasil pembagian nol sebagai bilangan biasa.</p>
</details>
</details>
<details>
<summary><h2>Bab 17: Identitas Implisit dan Pembuktian Sifat Fungsi Invers</h2></summary>
<p><strong>Catatan:</strong> Bab ini memakai diferensiasi implisit untuk membuktikan identitas dan sifat invers tanpa menuliskan invers secara eksplisit. Caranya tetap dan sederhana: turunkan kedua ruas identitas, lalu periksa apakah hasilnya berupa pernyataan benar atau nol.</p>
<details>
<summary><h3>A. Membuktikan identitas dengan penurunan kedua ruas</h3></summary>
<p><strong>Catatan:</strong> Tekankan bahwa kesamaan turunan memberi selisih konstan yang harus ditentukan pada tiap interval domain.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan identitas dengan menurunkan kedua ruas, membandingkan hasilnya, lalu menentukan konstanta melalui titik uji.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Langkah baku: turunkan kedua ruas, sederhanakan, periksa kesamaan</li>
<li>Pemeriksaan tambahan di satu titik untuk menutup kemungkinan selisih tetapan</li>
<li>Contoh arcsin x + arccos x = π/2</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pembuktian melalui penurunan adalah cara memastikan dua bentuk selalu bernilai sama dengan menurunkan keduanya. Bila turunannya sama, kedua bentuk hanya mungkin berbeda oleh tetapan, dan tetapan itu ditetapkan dengan satu titik uji.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama turunkan ruas kiri dan kanan, lalu periksa apakah hasilnya sama, kemudian tetapkan tetapan melalui satu titik uji, misalnya arcsin x + arccos x memberi 1/√(1 − x²) − 1/√(1 − x²) = 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: karena turunan arcsin x + arccos x nol, jumlahnya tetapan, dan di x = 0 nilainya π/2 sehingga identitasnya terbukti. Latihan: buktikan arctan x + arctan(1/x) = π/2 untuk x &gt; 0.</p>
<h4>Batas Cakupan</h4>
<p>Identitas yang ruasnya tidak terturunkan pada sebagian domain diperiksa per penggal seperti pada Subbab E.</p>
<h4>Keterkaitan</h4>
<p>Memakai turunan Bab 10 dan menjadi pola bagi Subbab B sampai E. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §3.6; Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §3.7.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan dua bentuk sama hanya karena turunannya sama, tanpa menentukan kemungkinan selisih konstanta.</p>
</details>
<details>
<summary><h3>B. Membuktikan rumus turunan invers tanpa bentuk eksplisit</h3></summary>
<p><strong>Catatan:</strong> Tampilkan penggunaan aturan rantai pada persamaan f(g(x)) = x secara utuh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan rumus turunan fungsi invers dari f(g(x)) = x menggunakan turunan implisit.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Langkah pembuktian: turunkan f(g(x)) = x secara implisit</li>
<li>Penyelesaian g′(x) dari persamaan hasil penurunan</li>
<li>Contoh pembuktian untuk f(x) = x³ + x yang sulit dibalik secara eksplisit</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pembuktian tanpa bentuk eksplisit adalah cara menetapkan rumus turunan invers walaupun inversnya tidak dapat ditulis sebagai rumus sederhana. Caranya memakai persamaan f(g(x)) = x dan menurunkannya secara implisit.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama tulis persamaan f(g(x)) = x, lalu turunkan kedua ruas, kemudian selesaikan g′(x), misalnya f(x) = x³ + x memberi (3g(x)² + 1)g′(x) = 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk f(x) = x³ + x diperoleh g′(x) = 1/(3g(x)² + 1), dan di x = 2 dengan g(2) = 1 hasilnya 1/4. Latihan: buktikan rumus turunan invers f(x) = x⁵ + x³ di x = 2.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulang penurunan umum Bab 9; fokus pada fungsi yang tidak dapat dibalik secara aljabar seperti f(x) = x³ + x.</p>
<h4>Keterkaitan</h4>
<p>Memakai Bab 9 Subbab A dan menerapkan pola Subbab A. Sumber: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §3.7; Pembanding: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), 2e (2025), §2.6.</p>
<h4>Kesalahan umum</h4>
<p>Menuliskan rumus tanpa langkah penurunan yang memungkinkan pembaca memeriksa keberlakuannya.</p>
</details>
<details>
<summary><h3>C. Sifat kemiringan pada fungsi naik dan turun</h3></summary>
<p><strong>Catatan:</strong> Hubungkan kemonotonan fungsi dan inversnya dengan tanda turunan invers.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan bahwa invers fungsi naik tegas juga naik tegas dan menggunakan sifat itu untuk menentukan tanda turunannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pernyataan sifat: bila f naik tegas maka f⁻¹ naik tegas</li>
<li>Akibatnya turunan invers bernilai positif</li>
<li>Contoh f(x) = x³ + x yang naik tegas di seluruh garis bilangan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Sifat kemonotonan invers adalah pernyataan bahwa arah fungsi terbawa oleh inversnya. Bila f naik tegas, maka f⁻¹ juga naik tegas, sehingga turunannya tidak pernah negatif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama periksa kemonotonan f melalui tanda f′, lalu simpulkan kemonotonan inversnya, kemudian periksa tanda g′ dari rumus 1/f′(g(x)), misalnya f(x) = x³ + x naik tegas sehingga inversnya juga naik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: f(x) = x³ + x naik tegas karena f′(x) = 3x² + 1 &gt; 0, sehingga g′(x) = 1/(3g(x)² + 1) selalu positif. Latihan: tentukan arah invers f(x) = x + e^x.</p>
<h4>Batas Cakupan</h4>
<p>Bukti memakai tanda turunan, bukan definisi limit; pembuktian formal menjadi bahan Buku 08.</p>
<h4>Keterkaitan</h4>
<p>Memakai kemonotonan Buku 06 Bab 3 dan menjadi bahan pemeriksaan Subbab D. Sumber: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), 2e (2025), §2.6; Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §3.7.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap invers fungsi naik tegas dapat turun pada sebagian domainnya.</p>
</details>
<details>
<summary><h3>D. Memeriksa identitas melalui titik uji dan grafik</h3></summary>
<p><strong>Catatan:</strong> Gunakan titik uji dan grafik sebagai pemeriksaan, bukan pengganti bukti.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memeriksa identitas dengan titik uji dan grafik serta menjelaskan batas pemeriksaan tersebut.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemeriksaan numerik di beberapa titik sebagai penunjang</li>
<li>Pembacaan grafik dua ruas identitas sebagai penunjang</li>
<li>Contoh pemeriksaan arctan x + arctan(1/x) di x = 1 dan x = 2</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pemeriksaan identitas adalah kegiatan memastikan hasil pembuktian melalui bilangan dan gambar. Pemeriksaan ini menunjang, tetapi tidak menggantikan pembuktian.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama hitung kedua ruas di beberapa titik, lalu gambar kedua ruas pada satu bidang, kemudian simpulkan kesesuaiannya, misalnya arctan 1 + arctan 1 = π/2 ≈ 1,5708.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: arctan 2 + arctan 0,5 ≈ 1,1071 + 0,4636 = 1,5707, sesuai dengan π/2 sampai pembulatan. Latihan: periksa arcsin 0,6 + arccos 0,6 di dua titik berbeda.</p>
<h4>Batas Cakupan</h4>
<p>Pemeriksaan hanya menunjang; identitas di seluruh domain tetap harus dibuktikan melalui penurunan pada Subbab A.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab A dan membangun kebiasaan yang digunakan pada Bab 21. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §1.5; Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §1.4.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap kecocokan di dua titik membuktikan identitas pada seluruh domain.</p>
</details>
<details>
<summary><h3>E. Kasus batas: identitas yang hanya berlaku pada sebagian domain</h3></summary>
<p><strong>Catatan:</strong> Tegaskan domain dan cabang saat identitas berubah pada penggal yang berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menunjukkan perubahan bentuk identitas menurut penggal domain dan menuliskannya secara per penggal.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Contoh arctan x + arctan(1/x) yang bernilai π/2 untuk x &gt; 0 dan −π/2 untuk x &lt; 0</li>
<li>Pemeriksaan per penggal melalui titik uji di setiap sisi</li>
<li>Contoh arcsin(sin x) yang berbentuk x hanya pada satu selang</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Identitas berpenggal adalah identitas yang bentuknya berbeda pada penggal domain yang berbeda. Bentuknya ditetapkan per penggal, dan setiap penggal diperiksa sendiri.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama tentukan titik tempat bentuk identitas berubah, lalu periksa satu titik di setiap penggal, kemudian tuliskan bentuknya per penggal, misalnya arctan x + arctan(1/x) bernilai π/2 untuk x &gt; 0 dan −π/2 untuk x &lt; 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: arcsin(sin x) bernilai x pada [−π/2, π/2], tetapi bernilai π − x pada [π/2, 3π/2]. Latihan: tuliskan bentuk arccos(cos x) pada dua penggal pertama.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada dua penggal; identitas dengan penggal lebih banyak mengikuti pola yang sama.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menutup Bab 17 dengan menegaskan pentingnya domain. Sumber: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §1.4; Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §1.5.</p>
<h4>Kesalahan umum</h4>
<p>Menuliskan identitas tanpa syarat domain sehingga menerapkan bentuk yang salah pada penggal lain.</p>
</details>
</details>
<details>
<summary><h2>Bab 18: Kesalahan Umum Diferensiasi Implisit dan Turunan Invers</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghimpun kesalahan lazim seperti lupa menurunkan faktor peubah kedua dan salah memilih cabang invers. Setiap kesalahan dibahas sebagai kebiasaan kerja yang dapat dicegah dengan satu pemeriksaan tertentu, bukan sebagai kecelakaan yang sulit dilacak.</p>
<details>
<summary><h3>A. Lupa menyertakan faktor dy/dx dan cara mendeteksinya</h3></summary>
<p><strong>Catatan:</strong> Periksa faktor dy/dx pada setiap suku yang memuat peubah terikat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mendeteksi faktor dy/dx yang hilang dengan memeriksa suku-suku berpeubah terikat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Gejala: persamaan hasil penurunan tidak memuat dy/dx sama sekali</li>
<li>Penyebab: peubah terikat diperlakukan sebagai tetapan</li>
<li>Contoh penurunan x² + y² = 25 yang keliru menjadi 2x + 2y = 0</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Faktor yang hilang adalah faktor dy/dx yang seharusnya muncul setiap kali fungsi yang memuat y diturunkan terhadap x. Tanpa faktor itu, persamaan hasilnya tidak dapat diselesaikan untuk kemiringan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama hitung banyaknya suku yang memuat y pada persamaan asal, lalu pastikan setiap suku itu menyumbang satu faktor dy/dx, kemudian periksa hasilnya, misalnya x² + y² = 25 harus memberi 2x + 2y·dy/dx = 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: penurunan x² + y² = 25 yang menghasilkan 2x + 2y = 0 langsung ketahuan keliru karena tidak ada faktor dy/dx. Latihan: periksa hasil penurunan x³ + xy = 4 dan tandai suku yang kurang faktornya.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulang alasan aturan rantai dari Buku 04 Bab 3; fokus pada deteksi faktor yang hilang.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Bab 1 Subbab B dan menjadi butir pertama daftar periksa Subbab E. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §3.5; Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §3.8.</p>
<h4>Kesalahan umum</h4>
<p>Menyelesaikan hasil penurunan tanpa dy/dx sehingga tidak memperoleh kemiringan.</p>
</details>
<details>
<summary><h3>B. Salah memilih cabang invers dan akibatnya</h3></summary>
<p><strong>Catatan:</strong> Pastikan nilai invers berada pada selang cabang utama yang ditetapkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menunjukkan akibat salah memilih cabang invers dan mencegahnya dengan pemeriksaan selang.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Gejala: nilai invers berada di luar selang cabang utama</li>
<li>Penyebab: rumus dibalik tanpa memeriksa selang</li>
<li>Contoh arccos(−0,5) yang dijawab −π/3 padahal seharusnya 2π/3</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Salah cabang adalah keadaan ketika nilai invers diambil dari selang yang bukan cabang utamanya. Akibatnya nilainya benar sebagai sudut, tetapi salah sebagai nilai fungsi invers.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama hitung nilai sudut yang mungkin, lalu periksa mana yang berada di selang cabang utama, kemudian ambil nilai itu, misalnya arccos(−0,5) harus 2π/3 karena −π/3 berada di luar [0, π].</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: arccos(−0,5) = 2π/3 ≈ 2,0944, bukan −π/3, dan arcsin(−0,5) = −π/6, bukan 7π/6. Latihan: tentukan arctan(−1) pada cabang utama dan jelaskan pilihan Anda.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada cabang utama; cabang lain boleh digunakan jika dinyatakan.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai cabang utama Bab 8 dan menjadi butir kedua daftar periksa Subbab E. Sumber: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §1.4; Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §3.6.</p>
<h4>Kesalahan umum</h4>
<p>Memilih nilai invers dari kuadran yang salah sehingga hasilnya menyimpang.</p>
</details>
<details>
<summary><h3>C. Menurunkan peubah terikat sebagai tetapan pada suku campuran</h3></summary>
<p><strong>Catatan:</strong> Turunkan suku campuran dengan aturan hasil kali dan sertakan turunan peubah terikat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menemukan dan memperbaiki kesalahan saat suku campuran diturunkan seolah-olah salah satu peubah tetap.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Gejala: suku campuran memberi turunan yang jauh lebih sederhana daripada seharusnya</li>
<li>Penyebab: aturan hasil kali tidak dipakai</li>
<li>Contoh penurunan xy yang keliru menjadi y saja</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kesalahan suku campuran terjadi ketika suku berbentuk perkalian dua peubah diturunkan dengan memperlakukan salah satunya sebagai tetapan. Akibatnya satu suku hilang dan hasilnya tidak lengkap.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama tandai semua suku campuran pada persamaan, lalu turunkan masing-masing dengan aturan hasil kali, kemudian periksa jumlah sukunya, misalnya xy harus memberi y + x y′.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: penurunan x² + xy = 6 yang keliru memberi 2x + y = 0, padahal seharusnya 2x + y + x y′ = 0. Latihan: perbaiki penurunan x y² + y = 3 yang menghasilkan 2xy + 1 = 0.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulang aturan hasil kali Buku 04 Bab 5; fokus pada pengenalan gejala kesalahan.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Bab 5 Subbab A dan menjadi butir ketiga daftar periksa Subbab E. Sumber: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), 2e (2025), §2.7; Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §3.8.</p>
<h4>Kesalahan umum</h4>
<p>Menyelesaikan persamaan yang kehilangan suku akibat penurunan suku campuran yang keliru.</p>
</details>
<details>
<summary><h3>D. Menganggap turunan implisit menghasilkan fungsi tunggal</h3></summary>
<p><strong>Catatan:</strong> Nyatakan cabang karena satu nilai x dapat berpasangan dengan beberapa kemiringan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan ketergantungan hasil turunan implisit pada cabang dan menentukan tandanya melalui titik uji.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Gejala: hasil turunan dipakai tanpa menyebut titik atau cabang</li>
<li>Penyebab: kurva implisit umumnya bercabang</li>
<li>Contoh kemiringan lingkaran di x = 3 yang berbeda tanda pada dua cabang</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Anggapan fungsi tunggal adalah kebiasaan memperlakukan hasil turunan implisit sebagai satu rumus yang berlaku sama di seluruh kurva. Pada kurva bercabang rumus yang sama memberi tanda berbeda di cabang berbeda.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama tentukan cabang melalui titik uji, lalu hitung kemiringan pada cabang itu, kemudian sebut cabangnya pada hasil, misalnya di x = 3 kemiringan lingkaran −0,75 pada cabang atas dan 0,75 pada cabang bawah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada x² + y² = 25 di x = 3 terdapat dua kemiringan berbeda, yaitu −0,75 dan 0,75, sehingga jawaban tanpa sebutan cabang tidak lengkap. Latihan: sebutkan kedua kemiringan pada x = 4 untuk kurva x² + y² = 25.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada penetapan cabang melalui titik uji; pembahasan tuntas cabang terdapat di Bab 7.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Bab 7 Subbab B dan menjadi butir keempat daftar periksa Subbab E. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §3.5; Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §3.8.</p>
<h4>Kesalahan umum</h4>
<p>Melaporkan satu kemiringan untuk suatu x meskipun kurva memiliki beberapa titik pada x tersebut.</p>
</details>
<details>
<summary><h3>E. Daftar periksa dan latihan menemukan kesalahan</h3></summary>
<p><strong>Catatan:</strong> Periksa domain dan faktor rantai, serta benahi dua kesalahan pada latihan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menuliskan daftar periksa lima butir dan menggunakannya untuk menemukan kesalahan pada penurunan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Lima butir periksa: faktor dy/dx, cabang, suku campuran, domain, dan tanda</li>
<li>Latihan menemukan kesalahan pada lembar kerja yang sengaja dibuat salah</li>
<li>Pencatatan kesalahan yang paling sering muncul pada pekerjaan sendiri</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Daftar periksa akhir adalah rangkaian lima pertanyaan yang dijawab sebelum hasil penurunan dipakai. Setiap butir merujuk satu kesalahan lazim yang sudah dibahas pada subbab sebelumnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk y = arcsin(x²), domain fungsi adalah |x| ≤ 1 dan y' = 2x/√(1 − x⁴) untuk |x| &lt; 1; turunan tidak terdefinisi di x = ±1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Latihan: temukan tiga kesalahan. Dari x² + y² = 25, turunkan menjadi 2x + 2y(dy/dx) = 0, bukan 2x + 2y = 0. Selain itu, arccos(−0,5) = 2π/3, bukan −π/3. Untuk arcsin(x²), domain fungsi |x| ≤ 1, sedangkan turunannya berlaku untuk |x| &lt; 1.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada kesalahan diferensiasi; kesalahan aritmetika dasar sudah dibahas di Buku 01.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menutup Bab 18 dan menjadi bekal pemeriksaan Bab 21. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §3.5; Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §3.8.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan daftar periksa tanpa menuliskan jawaban, sehingga butir yang terlewat tidak terdeteksi.</p>
</details>
</details>
<details>
<summary><h2>Bab 19: Kasus Batas pada Fungsi Invers: Titik Ujung dan Asimtot</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perilaku invers di batas domainnya, termasuk asimtot yang mewarisi perilaku ujung fungsi asal. Karena invers diperoleh dengan menukar peran masukan dan keluaran, jenis asimtot pun bertukar: asimtot datar menjadi tegak, dan sebaliknya.</p>
<details>
<summary><h3>A. Pertukaran asimtot antara fungsi dan inversnya</h3></summary>
<p><strong>Catatan:</strong> Tekankan pertukaran koordinat asimtot saat grafik fungsi dicerminkan terhadap y = x.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan perubahan asimtot datar fungsi menjadi asimtot tegak invers dan menentukannya tanpa rumus eksplisit.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Aturan pertukaran: asimtot datar y = c menjadi asimtot tegak x = c</li>
<li>Aturan pertukaran arah sebaliknya: asimtot tegak x = a menjadi asimtot datar y = a</li>
<li>Contoh f(x) = e^x dan inversnya ln x</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pertukaran asimtot adalah akibat pertukaran peran peubah pada pencerminan terhadap garis y = x. Garis mendatar menjadi garis tegak, dan garis tegak menjadi garis mendatar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama catat asimtot fungsi asal, lalu tukar jenisnya dan tukar nilai tetapannya, kemudian periksa pada grafik inversnya, misalnya e^x berasimtot datar y = 0 sehingga ln x berasimtot tegak x = 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: f(x) = 1/x berasimtot tegak x = 0 dan datar y = 0, dan inversnya juga 1/x sehingga asimtotnya sama; f(x) = e^x memberi ln x dengan asimtot tegak x = 0. Latihan: tentukan asimtot invers f(x) = 1/(x − 2).</p>
<h4>Batas Cakupan</h4>
<p>Asimtot miring tidak dibahas rinci; Buku 06 Bab 7 membahas asimtot miring fungsi rasional.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai asimtot Buku 06 Bab 6 dan Bab 8, lalu menjadi dasar Subbab B sampai E. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §1.5; Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §1.4.</p>
<h4>Kesalahan umum</h4>
<p>Menukar nilai asimtot tanpa menukar jenisnya, sehingga invers fungsi eksponensial keliru dianggap berasimtot datar.</p>
</details>
<details>
<summary><h3>B. Perilaku invers di titik ujung domain</h3></summary>
<p><strong>Catatan:</strong> Bedakan nilai invers di titik ujung dari turunan invers yang tak berhingga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan perilaku invers di titik ujung domainnya dan menjelaskan mengapa turunannya tak berhingga.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Titik ujung domain fungsi asal menjadi titik ujung daerah hasil invers</li>
<li>Turunan invers yang menuju tak hingga di titik ujung itu</li>
<li>Contoh f(x) = x² pada [0, ∞) dan inversnya √x di x = 0</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Titik ujung domain adalah batas tempat fungsi berhenti terdefinisi. Pada inversnya, titik itu menjadi batas daerah hasil, dan turunannya di sana tidak berhingga karena kemiringan asal bernilai nol.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama tentukan titik ujung domain fungsi asal, lalu periksa kemiringan fungsi di titik itu, kemudian simpulkan perilaku inversnya, misalnya x² pada [0, ∞) berkemiringan nol di 0 sehingga √x bergaris singgung tegak di 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: invers x² pada [0, ∞), yaitu √x, mempunyai turunan 1/(2√x) yang menuju tak hingga ketika x menuju 0. Latihan: tentukan perilaku invers f(x) = x⁴ pada [0, ∞) di titik asal.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada penetapan perilaku; penggambaran grafik mengikuti kaidah Buku 06.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab A dan Bab 9 Subbab D, lalu menjadi bahan pemeriksaan Subbab D. Sumber: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §3.7; Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §3.6.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan invers tidak terdefinisi di titik ujung hanya karena turunannya tak berhingga.</p>
</details>
<details>
<summary><h3>C. Invers fungsi yang mempunyai asimtot tegak</h3></summary>
<p><strong>Catatan:</strong> Periksa letak asimtot invers dengan menukar koordinat asimtot fungsi asal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan asimtot datar invers dari asimtot tegak fungsi asal dan memeriksanya melalui nilai fungsi di sekitarnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Asimtot tegak x = a pada f menjadi asimtot datar y = a pada f⁻¹</li>
<li>Pemeriksaan melalui nilai f di dekat a</li>
<li>Contoh f(x) = 1/(x − 2) dan inversnya</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Invers fungsi berasimtot tegak mempunyai asimtot datar pada nilai a yang menjadi letak asimtot tegak itu. Nilai a muncul sebagai batas daerah hasil fungsi asal, sehingga menjadi batas domain inversnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama catat asimtot tegak fungsi asal, lalu tentukan batas daerah hasilnya, kemudian tuliskan asimtot datar inversnya, misalnya f(x) = 1/(x − 2) berasimtot tegak x = 2 sehingga inversnya berasimtot datar y = 2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: f(x) = 1/(x − 2) mempunyai invers f⁻¹(x) = 2 + 1/x yang berasimtot tegak x = 0 dan datar y = 2. Latihan: tentukan asimtot invers f(x) = 3/(x + 1).</p>
<h4>Batas Cakupan</h4>
<p>Penentuan asimtot tegak fungsi rasional dibahas di Buku 06 Bab 8; subbab ini fokus pada pertukaran jenis asimtot.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan pola Subbab A pada kasus konkret dan menjadi bahan Subbab D. Sumber: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), 2e (2025), §2.6; Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §1.5.</p>
<h4>Kesalahan umum</h4>
<p>Menuliskan asimtot datar invers sebagai y = 0, padahal nilainya ditentukan oleh letak asimtot tegak fungsi asal.</p>
</details>
<details>
<summary><h3>D. Menyusun sketsa invers dari sketsa fungsi</h3></summary>
<p><strong>Catatan:</strong> Pastikan pencerminan dilakukan terhadap garis y = x dan semua ciri ikut dipetakan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyusun sketsa invers dengan mencerminkan sketsa fungsi dan menandai asimtot serta titik ujungnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pencerminan seluruh ciri: titik potong, asimtot, dan titik ujung</li>
<li>Pemeriksaan hasil melalui pertukaran koordinat beberapa titik</li>
<li>Contoh sketsa invers f(x) = e^x dan f(x) = x² pada [0, ∞)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Sketsa invers adalah gambar yang diperoleh dengan mencerminkan sketsa fungsi terhadap garis y = x. Setiap ciri ikut tercermin, termasuk asimtot yang bertukar jenis dan titik ujung yang bertukar peran.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama tandai ciri pada sketsa fungsi, lalu cerminkan setiap ciri terhadap y = x, kemudian periksa beberapa titik dengan menukar koordinatnya, misalnya e^x dengan asimtot y = 0 menjadi ln x dengan asimtot x = 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: sketsa ln x diperoleh dari sketsa e^x dengan menukar sumbu; titik (0, 1) menjadi (1, 0) dan asimtot y = 0 menjadi x = 0. Latihan: susun sketsa invers f(x) = x² pada [0, ∞).</p>
<h4>Batas Cakupan</h4>
<p>Pencerminan grafik sudah dibahas di Buku 02; di sini digunakan untuk menyusun sketsa invers.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai sifat cermin Bab 2 Subbab C dan menjadi bahan pemeriksaan Bab 21. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §1.5; Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §1.4.</p>
<h4>Kesalahan umum</h4>
<p>Mencerminkan kurva terhadap sumbu yang salah, sehingga menghasilkan sketsa yang bukan invers.</p>
</details>
<details>
<summary><h3>E. Kasus batas: invers yang domainnya terbatas oleh asimtot</h3></summary>
<p><strong>Catatan:</strong> Bedakan domain fungsi asal dari domain invers yang ditentukan oleh daerah hasil fungsi asal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan domain invers dari daerah hasil fungsi asal dan menjelaskan batas pemakaian rumus turunannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Contoh ln x yang berdomain x &gt; 0 karena asimtot tegak f(x) = e^x tidak ada</li>
<li>Contoh arctan yang berdomain seluruh bilangan walaupun daerah hasilnya terbatas</li>
<li>Pemeriksaan domain sebelum memakai rumus turunan invers</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Domain terbatas oleh asimtot adalah keadaan ketika daerah hasil fungsi asal hanya mencakup sebagian bilangan. Pada keadaan itu inversnya hanya terdefinisi pada bagian itu, dan rumus turunannya pun demikian.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama tentukan daerah hasil fungsi asal, lalu tetapkan domain inversnya, kemudian periksa pemakaian rumusnya, misalnya e^x berdaerah hasil (0, ∞) sehingga ln x berdomain (0, ∞).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: ln x hanya terdefinisi untuk x &gt; 0, sedangkan arctan terdefinisi untuk semua x walaupun daerah hasilnya terbatas pada (−π/2, π/2). Latihan: tentukan domain invers f(x) = 2^x.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada penetapan domain; rumus turunan invers tidak berlaku di luar domain tersebut.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menutup Bab 19 dan menyiapkan aplikasi terpadu Bab 20. Sumber: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §1.4; Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §1.5.</p>
<h4>Kesalahan umum</h4>
<p>Memakai rumus turunan invers di luar domainnya sehingga menghasilkan logaritma atau akar yang tidak terdefinisi.</p>
</details>
</details>
<details>
<summary><h2>Bab 20: Aplikasi Terpadu: Persamaan Implisit dalam Geometri dan Fisika</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum penggunaan diferensiasi implisit pada lingkaran, elips, dan besaran yang saling terikat dalam satu alur penyelesaian. Setiap contoh menuntut satu rangkaian kerja tetap, yaitu menetapkan cabang, menurunkan, menafsirkan, lalu memeriksa hasilnya terhadap gambar.</p>
<details>
<summary><h3>A. Garis singgung dan garis normal lingkaran</h3></summary>
<p><strong>Catatan:</strong> Bedakan kemiringan garis singgung dan normal melalui diferensiasi implisit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan garis singgung dan normal lingkaran melalui diferensiasi implisit serta memeriksa hubungan keduanya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penurunan x² + y² = r² yang memberi kemiringan −x/y</li>
<li>Garis normal sebagai garis tegak lurus dengan kemiringan kebalikan berlawanan tanda</li>
<li>Contoh x² + y² = 25 di titik (3, 4)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Garis singgung adalah garis yang menyentuh kurva dengan arah kurva di titik itu, sedangkan garis normal adalah garis yang tegak lurus terhadap garis singgung di titik yang sama.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama hitung kemiringan melalui penurunan implisit, lalu tuliskan persamaan garis singgungnya, kemudian hitung kemiringan normal sebagai kebalikan berlawanan tanda, misalnya di (3, 4) kemiringan singgungnya −0,75 dan normalnya 4/3.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada x² + y² = 25 di (3, 4) garis singgungnya y = −0,75x + 6,25 dan garis normalnya y = (4/3)x. Latihan: tentukan garis singgung dan normal x² + y² = 25 di titik (0, −5).</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada lingkaran berpusat di titik asal; lingkaran bergeser mengikuti pola yang sama setelah ditulis dalam bentuk baku.</p>
<h4>Keterkaitan</h4>
<p>Memakai Bab 3 Subbab D dan menjadi contoh baku Subbab E. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §3.5; Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §3.8.</p>
<h4>Kesalahan umum</h4>
<p>Jangan samakan kemiringan garis normal dengan garis singgung; keduanya saling tegak lurus.</p>
</details>
<details>
<summary><h3>B. Elips: kemiringan dan garis singgung</h3></summary>
<p><strong>Catatan:</strong> Pastikan faktor skala elips tetap muncul saat menentukan kemiringan dan garis singgung.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menurunkan persamaan elips secara implisit dan menentukan garis singgung di suatu titik.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penurunan x²/a² + y²/b² = 1 yang memberi kemiringan −(b²x)/(a²y)</li>
<li>Penulisan garis singgung di satu titik pada elips</li>
<li>Contoh x²/16 + y²/9 = 1 di titik (2, 3√3/2)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Elips adalah kurva tertutup dengan dua sumbu simetri, dan kemiringannya di satu titik ditentukan oleh perbandingan kedua sumbunya. Rumus kemiringannya selalu memuat faktor b²/a².</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama turunkan persamaannya secara implisit, lalu selesaikan dy/dx, kemudian hitung nilainya di titik yang dibahas, misalnya x²/16 + y²/9 = 1 memberi y′ = −9x/(16y).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada x²/16 + y²/9 = 1 di titik (2, 3√3/2) kemiringannya −9(2)/(16 · 3√3/2) = −3/(4√3) ≈ −0,4330. Latihan: tentukan kemiringan elips itu di titik (4, 0) dan jelaskan hasilnya.</p>
<h4>Batas Cakupan</h4>
<p>Tidak menghitung luas persegi panjang terbesar; optimasi dibahas di Buku 05 Bab 7.</p>
<h4>Keterkaitan</h4>
<p>Memakai pola Subbab A dan menjadi pembanding Subbab C. Sumber: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §3.8; Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §3.5.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menghilangkan faktor b²/a² pada kemiringan elips.</p>
</details>
<details>
<summary><h3>C. Besaran terikat pada hukum fisika: gas dan lensa</h3></summary>
<p><strong>Catatan:</strong> Nyatakan besaran yang tetap sebelum menafsirkan turunan sebagai laju perubahan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menurunkan hubungan besaran pada hukum gas dan rumus lensa secara implisit serta menafsirkan laju perubahannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Hukum gas P V = n R T dengan dua besaran yang berubah</li>
<li>Rumus lensa 1/f = 1/s + 1/s′ yang mengikat tiga besaran</li>
<li>Contoh penurunan P V = k pada suhu tetap</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Besaran terikat pada hukum fisika adalah besaran-besaran yang dihubungkan oleh satu persamaan, sehingga perubahan satu besaran menuntut perubahan besaran lain. Turunan implisit memberi laju perubahan itu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dengan k tetap, PV = k memberi P dV + V dP = 0 sehingga dP/dV = −P/V.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada PV = 200 dengan P = 20, diperoleh V = 10 dan dP/dV = −P/V = −20/10 = −2 satuan tekanan per satuan volume. Latihan: hitung ds′/ds untuk rumus lensa 1/f = 1/s + 1/s′ dengan f = 10 di s = 15.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas satuan dan ketidakpastian pengukuran atau mengulang materi buku fisika.</p>
<h4>Keterkaitan</h4>
<p>Memakai Bab 14 Subbab D dan menjadi contoh tafsiran pada Subbab D. Sumber: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §3.8; Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §3.9.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menurunkan persamaan tanpa menetapkan besaran yang tetap.</p>
</details>
<details>
<summary><h3>D. Laju terikat dua besaran pada satu persamaan</h3></summary>
<p><strong>Catatan:</strong> Tekankan diferensiasi terhadap waktu dan substitusi nilai setelah persamaan diturunkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyelesaikan soal laju terikat dengan menurunkan persamaan terhadap waktu dan memasukkan nilai yang diketahui.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penurunan persamaan pengikat terhadap waktu, bukan terhadap peubah ruang</li>
<li>Pemasukan nilai yang diketahui untuk memperoleh laju yang ditanyakan</li>
<li>Contoh bola mengembang dengan V = (4/3)π r³</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Laju terikat adalah laju perubahan satu besaran yang dihitung dari laju perubahan besaran lain melalui persamaan pengikat. Penurunannya dilakukan terhadap waktu, sehingga setiap besaran berubah terhadap waktu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama tulis persamaan pengikat, lalu turunkan terhadap waktu, kemudian masukkan nilai yang diketahui dan selesaikan laju yang ditanyakan, misalnya V = (4/3)π r³ memberi dV/dt = 4π r² dr/dt.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: bila jari-jari bola bertambah 0,5 cm per detik pada r = 10 cm, maka volumenya bertambah 4π(100)(0,5) = 200π ≈ 628,3 cm³ per detik. Latihan: tentukan laju perubahan sisi persegi bila luasnya bertambah 12 cm² per detik pada sisi 6 cm.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas laju terikat dengan geometri rumit, seperti segitiga bergerak.</p>
<h4>Keterkaitan</h4>
<p>Memakai Bab 14 Subbab D dan menjadi bahan pemeriksaan Subbab E. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §3.9; Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §3.8.</p>
<h4>Kesalahan umum</h4>
<p>Turunkan terhadap waktu, bukan terhadap x, agar diperoleh laju perubahan terhadap waktu.</p>
</details>
<details>
<summary><h3>E. Laporan penyelesaian terpadu satu halaman</h3></summary>
<p><strong>Catatan:</strong> Pastikan laporan terpadu memuat cabang, turunan, tafsiran bersatuan, dan pemeriksaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun laporan satu halaman yang memuat persamaan, cabang, turunan, tafsiran, dan pemeriksaan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Lima bagian laporan: persamaan, cabang, turunan, tafsiran, pemeriksaan</li>
<li>Aturan penulisan tafsiran yang menyebut besaran dan satuannya</li>
<li>Contoh laporan ringkas untuk soal laju terikat bola</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Laporan penyelesaian terpadu adalah dokumen ringkas yang memuat seluruh langkah satu soal implisit. Panjangnya satu halaman dengan lima bagian tetap, sehingga hasilnya dapat diperiksa tanpa melihat proses kerja.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama tulis persamaan beserta cabangnya, lalu turunkan, kemudian tafsirkan hasilnya dengan satuan, dan tutup dengan pemeriksaan, misalnya laporan bola mengembang memuat V = (4/3)π r³, dV/dt = 4π r² dr/dt, dan nilai 628,3 cm³ per detik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: laporan untuk x² + y² = 25 memuat dua cabang, kemiringan di empat titik, dan pemeriksaan terhadap gambar lingkaran. Latihan: susun laporan satu halaman untuk soal elips Subbab B.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengatur tipografi; fokus pada lima bagian laporan dan pencantuman satuan.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan Subbab A sampai D dan menjadi bentuk kerja Bab 21. Sumber: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), 2e (2025), §2.7; Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §3.8.</p>
<h4>Kesalahan umum</h4>
<p>Cantumkan satuan pada tafsiran agar laju perubahan bermakna.</p>
</details>
<details>
<summary><h3>F. Kasus batas: soal terpadu yang menuntut dua cabang sekaligus</h3></summary>
<p><strong>Catatan:</strong> Laporkan kedua cabang beserta kemiringan masing-masing agar jawaban lengkap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menangani soal dengan jawaban berbeda pada dua cabang dan melaporkan keduanya beserta syaratnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Contoh soal yang menanyakan kemiringan pada satu nilai x dengan dua titik</li>
<li>Penyusunan dua laporan cabang dalam satu dokumen</li>
<li>Contoh lingkaran dan elips pada satu nilai x</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Soal dua cabang adalah soal yang pada satu nilai peubah bebas mempunyai dua jawaban berbeda. Penyelesaiannya menuntut kedua cabang ditulis terpisah beserta syarat pemakaiannya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama cari kedua titik pada nilai x yang diberikan, lalu hitung kemiringan di masing-masing titik, kemudian tuliskan keduanya secara terpisah, misalnya pada x = 3 lingkaran memberi titik (3, 4) dan (3, −4).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada x² + y² = 25 di x = 3 kemiringannya −0,75 di (3, 4) dan 0,75 di (3, −4), dan keduanya harus dilaporkan. Latihan: tentukan kemiringan x²/16 + y²/9 = 1 di x = 2 pada kedua titiknya.</p>
<h4>Batas Cakupan</h4>
<p>Berhenti pada dua cabang; pola yang sama berlaku untuk soal dengan lebih banyak cabang.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 20 dan menyiapkan verifikasi grafik pada Bab 21. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §3.5; Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §3.8.</p>
<h4>Kesalahan umum</h4>
<p>Jangan melaporkan hanya cabang atas; sertakan kedua cabang agar jawaban lengkap.</p>
</details>
</details>
<details>
<summary><h2>Bab 21: Studi Kasus: Memverifikasi Hasil Implisit dan Invers dengan Grafik</h2></summary>
<p><strong>Catatan:</strong> Bab ini memeriksa hasil turunan implisit dan invers terhadap tampilan grafik untuk memastikan kebenaran tiap langkah. Spesifikasi kasusnya ditetapkan lebih dahulu, yaitu satu kurva implisit tertentu beserta titik uji dan hasil periksa yang harus diserahkan, sehingga penutup buku ini berakhir pada satu dokumen yang dapat diperiksa butir demi butir.</p>
<details>
<summary><h3>A. Spesifikasi kasus: kurva x² + 4y² = 16</h3></summary>
<p><strong>Catatan:</strong> Pastikan setiap titik uji memenuhi persamaan kurva sebelum dipakai dalam verifikasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menetapkan titik uji dan keluaran verifikasi untuk kurva x² + 4y² = 16.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penetapan empat titik uji: dua pada cabang atas dan dua pada cabang bawah</li>
<li>Daftar keluaran: turunan, kemiringan, garis singgung, dan gambar</li>
<li>Pemeriksaan bahwa setiap titik uji benar-benar terletak pada kurva</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Spesifikasi kasus adalah penetapan lebih dahulu apa yang akan diperiksa dan apa yang akan diserahkan. Tanpa spesifikasi, verifikasi mudah menyimpang menjadi pemeriksaan gambar secara umum.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama pilih titik uji yang memenuhi persamaan, lalu tetapkan keluaran yang diminta, kemudian periksa kelengkapan titiknya, misalnya (2, √3) dan (0, 2) pada cabang atas serta (2, −√3) dan (0, −2) pada cabang bawah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: titik (2, √3) memenuhi x² + 4y² = 4 + 12 = 16, dan titik (0, 2) memenuhi 0 + 16 = 16 sehingga keduanya sah sebagai titik uji. Latihan: periksa apakah (3, 1) terletak pada kurva itu.</p>
<h4>Batas Cakupan</h4>
<p>Hanya membahas satu kurva; kurva lain mengikuti pola yang sama.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Bab 7 Subbab E dan menjadi dasar Subbab B sampai F. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §3.5; Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §3.8.</p>
<h4>Kesalahan umum</h4>
<p>Memilih titik uji tanpa memeriksa bahwa titik tersebut terletak pada kurva.</p>
</details>
<details>
<summary><h3>B. Menurunkan dan menghitung kemiringan di titik uji</h3></summary>
<p><strong>Catatan:</strong> Perhatikan tanda koordinat y saat menghitung kemiringan pada cabang bawah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menurunkan persamaan secara implisit dan menghitung kemiringan bertanda di keempat titik uji.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Hasil turunan y′ = −x/(4y)</li>
<li>Kemiringan di empat titik uji beserta tandanya</li>
<li>Pemeriksaan tanda terhadap arah cabang pada gambar</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kemiringan di titik uji adalah nilai dy/dx pada titik itu. Tandanya harus sesuai dengan arah cabang, yaitu negatif pada cabang atas di kuadran pertama dan positif pada cabang bawah di kuadran yang sama.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama turunkan persamaannya secara implisit, lalu masukkan koordinat setiap titik uji, kemudian periksa tandanya, misalnya y′ = −x/(4y) memberi −1/(2√3) ≈ −0,2887 di (2, √3).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: di (2, √3) kemiringannya ≈ −0,2887, di (0, 2) kemiringannya 0, di (2, −√3) kemiringannya ≈ 0,2887, dan di (0, −2) kemiringannya 0. Latihan: hitung kemiringan di titik (4, 0) dan jelaskan hasilnya.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulang penurunan implisit Bab 1; hasilnya digunakan untuk verifikasi.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Bab 1 Subbab A dan menjadi bahan Subbab C. Sumber: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §3.8; Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §3.5.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan tanda y sehingga tanda kemiringan pada cabang bawah menjadi keliru.</p>
</details>
<details>
<summary><h3>C. Menuliskan garis singgung dan memeriksanya pada gambar</h3></summary>
<p><strong>Catatan:</strong> Cocokkan garis singgung dengan kemiringan lokal kurva, termasuk pada titik dengan garis singgung vertikal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menuliskan garis singgung di setiap titik uji dan memeriksa kesesuaiannya dengan gambar kurva.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penulisan persamaan garis singgung di empat titik uji</li>
<li>Pemeriksaan bahwa garis singgung menyentuh kurva hanya di titik itu secara lokal</li>
<li>Contoh garis singgung tegak di titik (4, 0)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pemeriksaan garis singgung adalah kegiatan mencocokkan persamaan garis dengan gambar kurva di sekitar titik singgung. Garis yang benar akan tampak menyinggung kurva dan tidak memotongnya di sekitar titik itu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama tulis persamaan garis singgung dengan kemiringan hasil Subbab B, lalu gambar garis itu bersama kurvanya, kemudian periksa persentuhannya, misalnya di (2, √3) garisnya y − √3 = −0,2887(x − 2).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: di (4, 0) garis singgungnya x = 4 karena kemiringannya tidak berhingga, dan garis itu tegak menyinggung ujung kanan elips. Latihan: tuliskan garis singgung di (0, 2) dan periksa gambarnya.</p>
<h4>Batas Cakupan</h4>
<p>Gambar tidak harus presisi; yang dinilai ialah kesesuaian arah garis dan kurva di titik singgung.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab B dan Bab 3 Subbab D, lalu menjadi bahan Subbab D. Sumber: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), 2e (2025), §2.7; Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §3.5.</p>
<h4>Kesalahan umum</h4>
<p>Menggambar garis yang arahnya tidak sesuai dengan kemiringan kurva di titik singgung.</p>
</details>
<details>
<summary><h3>D. Memeriksa hasil invers melalui pencerminan</h3></summary>
<p><strong>Catatan:</strong> Batasi pencerminan pada cabang satu-satu dan gunakan hubungan kemiringan invers hanya di titik interior.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memverifikasi turunan fungsi invers melalui pencerminan grafik dan perbandingan kemiringan titik pasangan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pencerminan kurva terhadap garis y = x sebagai pemeriksaan</li>
<li>Perbandingan kemiringan pada titik pasangan yang saling berkebalikan</li>
<li>Contoh pemeriksaan pada y = 2√(1 − x²/16) dan inversnya</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pemeriksaan pencerminan adalah cara memastikan hasil turunan invers dengan melihat gambar cerminnya. Kemiringan pada titik pasangan harus saling berkebalikan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pilih cabang atas dengan x ∈ [0, 4], yaitu y = 2√(1 − x²/16), lalu cerminkan terhadap y = x. Pada titik interior, kemiringan fungsi invers merupakan kebalikan kemiringan fungsi asal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Fungsi y = 2√(1 − x²/16) pada [0, 4] memiliki invers dengan kemiringan kebalikan pada titik pasangan interior, misalnya (2, √3). Hubungan ini tidak berlaku sebagai kemiringan berhingga di titik ujung.</p>
<h4>Batas Cakupan</h4>
<p>Hanya membahas satu cabang; pencerminan seluruh elips tidak menghasilkan grafik fungsi.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Bab 19 Subbab D dan menjadi bahan Subbab E. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §1.5; Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §3.7.</p>
<h4>Kesalahan umum</h4>
<p>Mencerminkan seluruh kurva tertutup sehingga hasilnya bukan grafik fungsi.</p>
</details>
<details>
<summary><h3>E. Keluaran periksa yang harus diserahkan</h3></summary>
<p><strong>Catatan:</strong> Pastikan keluaran akhir memuat kelima bagian dan catatan pemeriksaan yang dapat ditelusuri.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun keluaran lima bagian: titik uji, turunan, kemiringan, garis singgung, dan catatan pemeriksaan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Lima bagian keluaran beserta isi setiap bagian</li>
<li>Aturan penulisan catatan pemeriksaan yang menyebut sumber setiap ciri</li>
<li>Contoh keluaran lengkap untuk kasus x² + 4y² = 16</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Keluaran periksa adalah dokumen hasil verifikasi yang memuat lima bagian tetap. Setiap bagian merujuk satu langkah kerja yang sudah dibahas pada subbab sebelumnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama susun tabel titik uji, lalu tulis turunan dan kemiringannya, kemudian garis singgung, dan tutup dengan catatan pemeriksaan, misalnya catatan yang menyebut bahwa tanda kemiringan sesuai dengan arah cabang pada gambar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: keluaran kasus ini memuat empat titik uji, turunan y′ = −x/(4y), empat kemiringan, empat garis singgung, dan catatan kesesuaian dengan gambar. Latihan: susun keluaran untuk kurva x² − y² = 4 dengan pola yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Menetapkan lima bagian keluaran dan aturan penyebutan sumber ciri, tanpa mengatur tipografi.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini merangkum Subbab A sampai D sebagai bentuk akhir pekerjaan buku. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §3.5; Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §3.8.</p>
<h4>Kesalahan umum</h4>
<p>Membuat catatan pemeriksaan tanpa menyebut ciri yang menjadi dasar verifikasi.</p>
</details>
<details>
<summary><h3>F. Kasus batas: hasil periksa yang gagal dan perbaikannya</h3></summary>
<p><strong>Catatan:</strong> Perbaiki hanya langkah yang gagal, tetapi telusuri kembali hasil turunannya dengan cermat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengidentifikasi kegagalan hasil periksa dan memperbaiki langkah yang keliru.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tiga kegagalan lazim: titik uji tidak sah, tanda kemiringan salah, dan garis singgung salah tempat</li>
<li>Perbaikan terarah tanpa mengulang seluruh pekerjaan</li>
<li>Contoh perbaikan pada kasus x² + 4y² = 16</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kegagalan hasil periksa adalah keadaan ketika satu bagian keluaran tidak sesuai dengan gambar atau dengan hitungan lain. Perbaikannya terarah, yaitu mengulang hanya langkah yang menghasilkan bagian itu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama catat bagian yang gagal, lalu lacak ke subbab penghasilnya, kemudian ulangi langkah itu, misalnya tanda kemiringan yang salah diperbaiki dengan memeriksa tanda y pada Subbab B.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: keluaran yang menempatkan garis singgung tegak di (0, 2) gagal karena di titik itu kemiringannya 0, bukan tegak, dan perbaikannya cukup memindahkan garis tegak ke (4, 0). Latihan: perbaiki keluaran yang memakai titik (3, 1) sebagai titik uji.</p>
<h4>Batas Cakupan</h4>
<p>Membahas tiga jenis kegagalan; kesalahan aturan turunan dirujuk ke Bab 18.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menegaskan bahwa verifikasi merupakan bagian dari pekerjaan, bukan tambahan di akhir. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), , Cengage (2021), §3.5; Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), , OpenStax (2016), §3.8.</p>
<h4>Kesalahan umum</h4>
<p>Mengulang seluruh keluaran saat hanya satu bagian gagal sehingga kesalahan serupa mudah terulang.</p>
</details>
</details>
