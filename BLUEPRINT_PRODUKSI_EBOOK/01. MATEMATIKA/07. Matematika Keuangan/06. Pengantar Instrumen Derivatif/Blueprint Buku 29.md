<h1>Model Binomial: Replikasi dan Risk-Neutral Pricing</h1>

<h2>Daftar Bab Buku 29</h2>

<p><strong>Batas Cakupan:</strong> model binomial — pohon satu periode serta multi-periode, replikasi portofolio (delta dan obligasi), penetapan harga tanpa arbitrase, peluang netral risiko, dan opsi Eropa berlawanan Amerika (cek eksekusi dini); rumus Black-Scholes kontinu menjadi milik Buku 30, martingale menjadi milik cabang Probabilitas Buku 29, kalkulus stokastik kontinu menjadi milik jenjang lanjut, strategi serta paritas menjadi milik Buku 27 dan Buku 28.</p>

<details>
<summary><h2>Bab 1: Gagasan model binomial dan evolusi harga diskret</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan representasi harga aset dengan dua kemungkinan gerak pada setiap langkah waktu sebagai landasan bagi replikasi dan penetapan harga tanpa arbitrase. Pembahasan dibatasi pada model binomial diskret; bab berikutnya dapat membangun pohon tersebut untuk menganalisis portofolio replikasi dan penilaian opsi.</p>

<details>
<summary><h3>A. Asumsi dua kemungkinan harga naik dan turun per periode</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menjelaskan asumsi dua keadaan pada satu langkah waktu dan menghitung harga saham pada masing-masing keadaan dari harga awal serta faktor geraknya.</p>

<h4>Poin bahasan</h4>
<p>Dalam model binomial, harga saham pada awal langkah diketahui, sedangkan pada akhir langkah hanya ada dua kemungkinan: naik atau turun menurut faktor yang ditetapkan. Penyederhanaan ini bukan klaim bahwa pasar nyata hanya memiliki dua hasil; model menyediakan kerangka diskret yang cukup sederhana untuk menelusuri arus kas dan membangun argumen replikasi.</p>

<h4>Definisi &amp; notasi</h4>
<p>Misalkan harga awal saham adalah S<sub>0</sub> &gt; 0. Faktor naik u dan faktor turun d memenuhi u &gt; d &gt; 0. Pada akhir satu langkah, harga S<sub>u</sub> = S<sub>0</sub>u dalam keadaan naik dan S<sub>d</sub> = S<sub>0</sub>d dalam keadaan turun. Faktor tersebut adalah pengali harga, bukan perubahan harga dalam satuan mata uang.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Gunakan S<sub>u</sub> = S<sub>0</sub>u dan S<sub>d</sub> = S<sub>0</sub>d. Langkah: 1. Catat S<sub>0</sub>, u, dan d. 2. Kalikan S<sub>0</sub> dengan u untuk memperoleh harga keadaan naik. 3. Kalikan S<sub>0</sub> dengan d untuk memperoleh harga keadaan turun. 4. Periksa bahwa kedua harga positif dan S<sub>d</sub> &lt; S<sub>u</sub>.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Saham berharga S<sub>0</sub> = 100. Ambil u = 1,10 dan d = 0,90. Harga naik adalah 100 × 1,10 = 110; harga turun adalah 100 × 0,90 = 90. <strong>Jawaban:</strong> Harga akhir yang mungkin adalah 110 atau 90. <strong>Latihan inti:</strong> Jika S<sub>0</sub> = 80, u = 1,15, dan d = 0,95, hitung kedua harga akhir.</p>

<h4>Batas Cakupan</h4>
<p>Bagian ini belum membahas peluang keadaan, pembentukan portofolio replikasi, atau harga opsi. Strategi opsi dan paritas opsi berada dalam cakupan Buku 27 dan Buku 28; penilaian dengan pohon binomial dibangun dalam bagian-bagian berikut buku ini.</p>

<h4>Keterkaitan</h4>
<p>Bagian ini menjadi prasyarat bagi pengenalan parameter u dan d pada subbab B serta pembentukan pohon pada subbab E. Model binomial dan notasi harga keadaan dibahas dalam rujukan pengantar derivatif [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Jangan menafsirkan u = 1,10 sebagai kenaikan 1,10 satuan mata uang: faktor itu berarti harga dikalikan 1,10. Verifikasi dengan mengalikan harga awal, bukan menambahkan faktor ke harga.</p>

</details>

<details>
<summary><h3>B. Parameter faktor naik u, faktor turun d, dan syarat d &lt; e^{rh} &lt; u</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat memeriksa syarat tanpa arbitrase satu periode untuk aset dan obligasi bebas risiko, serta menghitung peluang netral risiko yang tersirat oleh parameter model.</p>

<h4>Poin bahasan</h4>
<p>Misalkan tingkat bunga bebas risiko kontinu r berlaku selama langkah berdurasi h. Nilai satu unit uang yang diinvestasikan pada tingkat tersebut tumbuh dengan faktor e<sup>rh</sup>. Agar harga saham dapat direplikasi oleh kombinasi saham dan obligasi tanpa arbitrase dalam model satu periode, faktor pertumbuhan bebas risiko harus berada ketat di antara faktor turun dan naik. Peluang netral risiko yang dihasilkan adalah bobot matematis untuk penilaian, bukan dengan sendirinya ramalan peluang pasar.</p>

<h4>Definisi &amp; notasi</h4>
<p>Gunakan u &gt; d &gt; 0, r sebagai tingkat bunga bebas risiko kontinu per tahun, dan h &gt; 0 sebagai lama satu langkah dalam tahun. Definisikan R = e<sup>rh</sup>. Syarat d &lt; R &lt; u menjamin q = (R − d)/(u − d) berada di antara 0 dan 1.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Faktor pertumbuhan bebas risiko ialah R = e<sup>rh</sup>, sedangkan peluang netral risiko satu langkah ialah q = (e<sup>rh</sup> − d)/(u − d). Langkah: 1. Samakan satuan r dan h. 2. Hitung R. 3. Periksa d &lt; R &lt; u. 4. Jika syarat terpenuhi, hitung q dan verifikasi 0 &lt; q &lt; 1. Jika tidak, model satu periode tersebut tidak memenuhi syarat tanpa arbitrase yang dinyatakan.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Ambil r = 0,05 per tahun, h = 1 tahun, d = 0,90, dan u = 1,10. R = e<sup>0,05</sup> ≈ 1,051271. Karena 0,90 &lt; 1,051271 &lt; 1,10, syarat terpenuhi. q = (1,051271 − 0,90)/(1,10 − 0,90) ≈ 0,756355. <strong>Jawaban:</strong> R ≈ 1,051271 dan q ≈ 0,756355, yang berada di antara 0 dan 1. <strong>Latihan inti:</strong> Dengan r = 0,04, h = 1, d = 0,95, dan u = 1,08, tentukan apakah syarat terpenuhi dan hitung q jika terpenuhi.</p>

<h4>Batas Cakupan</h4>
<p>Bagian ini tidak membahas pembuktian lengkap teorema tanpa arbitrase maupun proses martingale. Martingale termasuk cakupan cabang Probabilitas Buku 29; penurunan harga opsi melalui replikasi dibahas pada bagian lanjutan buku ini.</p>

<h4>Keterkaitan</h4>
<p>Subbab A menyediakan dua harga akhir yang diperlukan; hasil subbab ini menjadi masukan bagi penilaian pohon dan contoh multi-periode. Syarat tanpa arbitrase serta peluang netral risiko dalam model binomial dibahas dalam [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Jangan menghitung e<sup>rh</sup> dengan h dalam bulan sementara r dinyatakan per tahun tanpa konversi. Jangan pula menyebut q sebagai peluang naik yang teramati; periksa maknanya sebagai peluang penilaian dan pastikan 0 &lt; q &lt; 1.</p>

</details>

<details>
<summary><h3>C. Perbandingan model diskret terhadap dinamika pasar nyata</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat membedakan asumsi model binomial dari dinamika harga pasar dan menjelaskan kegunaan serta batas representasi dua keadaan per langkah.</p>

<h4>Poin bahasan</h4>
<p>Harga pasar yang teramati dapat berubah dalam banyak ukuran dan pola, sementara model binomial mengelompokkan perubahan satu langkah menjadi dua keadaan yang ditentukan sebelumnya. Dalam pohon multi-periode, pengulangan langkah-langkah tersebut menghasilkan beberapa lintasan dan harga akhir. Karena itu, pohon adalah alat analitis dengan asumsi eksplisit, bukan gambaran lengkap mikrostruktur, lompatan harga, atau seluruh ketidakpastian pasar.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk n langkah dengan faktor tetap u dan d, setiap lintasan terdiri dari gerak naik atau turun. Jika terdapat j gerak naik, harga akhir adalah S<sub>0</sub>u<sup>j</sup>d<sup>n−j</sup>. Harga akhir yang sama dapat dicapai melalui urutan gerak yang berbeda apabila faktor tetap digunakan. Notasi n menyatakan jumlah langkah, bukan jumlah tahun.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Dengan faktor tetap, tingkat harga pada langkah n setelah j gerak naik ialah S<sub>n,j</sub> = S<sub>0</sub>u<sup>j</sup>d<sup>n−j</sup>, untuk j = 0, 1, …, n. Langkah: 1. Tetapkan n dan faktor u serta d. 2. Hitung harga untuk setiap j. 3. Bedakan jumlah lintasan dari jumlah harga akhir unik. 4. Tafsirkan hasil sebagai keluaran model berdasarkan asumsi tersebut, bukan sebagai kepastian tentang harga pasar.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Ambil S<sub>0</sub> = 100, u = 1,10, d = 0,90, dan n = 2. Dua gerak naik menghasilkan 100 × 1,10² = 121; satu gerak naik dan satu turun menghasilkan 100 × 1,10 × 0,90 = 99; dua gerak turun menghasilkan 100 × 0,90² = 81. Ada empat urutan lintasan, tetapi hanya tiga harga akhir unik karena naik-lalu-turun dan turun-lalu-naik sama-sama menghasilkan 99. <strong>Jawaban:</strong> Harga akhir unik adalah 121, 99, dan 81; empat lintasan membentuk tiga harga akhir. <strong>Latihan inti:</strong> Untuk S<sub>0</sub> = 50, u = 1,20, d = 0,85, dan n = 2, hitung tiga harga akhir unik serta jumlah urutan lintasannya.</p>

<h4>Batas Cakupan</h4>
<p>Bagian ini tidak memodelkan lompatan, volatilitas berubah, atau dinamika kontinu secara terperinci. Rumus Black–Scholes kontinu dibahas dalam Buku 30, sedangkan kalkulus stokastik kontinu berada pada jenjang lanjut.</p>

<h4>Keterkaitan</h4>
<p>Subbab A dan B menetapkan gerak serta kelayakan faktor satu langkah; bagian ini menerangkan bagaimana keduanya membentuk pohon multi-periode yang digunakan dalam subbab E. Pengantar pohon binomial dan keterbatasan asumsi model dapat dirujuk pada [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Jangan menyamakan empat lintasan dua langkah dengan empat harga akhir: lintasan yang berbeda dapat berujung pada harga yang sama. Verifikasi dengan menghitung harga berdasarkan banyaknya gerak naik, bukan urutan geraknya saja.</p>

</details>

<details>
<summary><h3>D. Posisi model binomial antara paritas opsi dan Black-Scholes</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menjelaskan fungsi model binomial sebagai kerangka diskret untuk penilaian derivatif dan membedakan cakupannya dari paritas opsi serta rumus Black–Scholes.</p>

<h4>Poin bahasan</h4>
<p>Pohon binomial menyediakan harga saham pada setiap simpul, sehingga nilai klaim yang bergantung pada harga saham dapat ditelusuri dari keadaan akhir menuju keadaan awal. Kerangka ini memungkinkan replikasi dan penilaian tanpa arbitrase dalam pasar model. Paritas opsi merupakan hubungan antara harga instrumen tertentu, sedangkan Black–Scholes menggunakan kerangka kontinu; keduanya bukan nama lain untuk pohon binomial.</p>

<h4>Definisi &amp; notasi</h4>
<p>Opsi adalah klaim yang nilainya bergantung pada aset acuan dan ketentuan kontraknya. Dalam model binomial, S<sub>n,j</sub> menyatakan harga aset pada simpul langkah n dengan j gerak naik, sedangkan nilai klaim pada simpul dapat ditentukan dari imbalan dan aturan penilaian yang sesuai. Bagian ini hanya memosisikan kerangka, bukan menetapkan rumus paritas atau Black–Scholes.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Kerangka pohon harga menggunakan S<sub>n,j</sub> = S<sub>0</sub>u<sup>j</sup>d<sup>n−j</sup>. Langkah konseptual: 1. Tetapkan pohon harga dan parameter yang memenuhi syarat tanpa arbitrase. 2. Nyatakan imbalan klaim pada simpul akhir. 3. Gunakan replikasi atau penilaian netral risiko untuk memperoleh nilai pada simpul sebelumnya. 4. Jangan mengganti prosedur diskret tersebut dengan rumus kontinu yang berada di luar cakupan bab ini.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Pada satu periode, S<sub>0</sub> = 100, u = 1,10, d = 0,90, dan harga kesepakatan opsi beli K = 100. Imbalan akhir adalah maksimum(S<sub>T</sub> − K, 0): pada keadaan naik, maksimum(110 − 100, 0) = 10; pada keadaan turun, maksimum(90 − 100, 0) = 0. <strong>Jawaban:</strong> Imbalan opsi pada akhir periode adalah 10 saat naik dan 0 saat turun; harga opsi saat ini belum dihitung dalam contoh ini. <strong>Latihan inti:</strong> Dengan S<sub>0</sub> = 80, u = 1,25, d = 0,90, dan K = 85, hitung imbalan akhir opsi beli pada kedua keadaan.</p>

<h4>Batas Cakupan</h4>
<p>Rumus dan pembahasan paritas opsi menjadi milik Buku 27 dan Buku 28. Rumus Black–Scholes kontinu menjadi milik Buku 30; kalkulus stokastik kontinu dibahas pada jenjang lanjut. Subbab ini tidak menurunkan atau menerapkan rumus-rumus tersebut.</p>

<h4>Keterkaitan</h4>
<p>Subbab B memberikan syarat parameter yang dibutuhkan bagi penilaian tanpa arbitrase; pohon harga pada subbab E memperlihatkan bentuk diskretnya. Pengantar derivatif dan pohon binomial dapat dirujuk pada [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Jangan menyebut harga imbalan pada tanggal akhir sebagai harga opsi saat ini: penilaian saat ini membutuhkan aturan diskonto dan informasi keadaan. Periksa waktu yang dirujuk setiap nilai sebelum membandingkannya.</p>

</details>

<details>
<summary><h3>E. Contoh numerik pohon harga saham sederhana</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat membangun pohon harga saham dua periode dengan faktor naik dan turun tetap serta memeriksa harga pada setiap tingkat pohon.</p>

<h4>Poin bahasan</h4>
<p>Pohon dua periode menerapkan faktor u atau d pada setiap simpul. Dengan faktor yang sama di setiap langkah, jalur naik-lalu-turun dan turun-lalu-naik menghasilkan harga akhir yang sama; sifat ini menghasilkan pohon yang bergabung kembali. Pohon harga menggambarkan kemungkinan model, bukan probabilitas atau ramalan, kecuali struktur probabilitas ditetapkan secara terpisah.</p>

<h4>Definisi &amp; notasi</h4>
<p>S<sub>0</sub> adalah harga awal. S<sub>1,u</sub> dan S<sub>1,d</sub> adalah harga pada tingkat pertama. Pada tingkat kedua, S<sub>2,uu</sub> = S<sub>0</sub>u², S<sub>2,ud</sub> = S<sub>0</sub>ud, dan S<sub>2,dd</sub> = S<sub>0</sub>d². Karena perkalian komutatif, S<sub>2,ud</sub> = S<sub>2,du</sub>.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Rumus tingkat pertama: S<sub>1,u</sub> = S<sub>0</sub>u dan S<sub>1,d</sub> = S<sub>0</sub>d. Rumus tingkat kedua: S<sub>2,uu</sub> = S<sub>0</sub>u², S<sub>2,ud</sub> = S<sub>0</sub>ud, S<sub>2,dd</sub> = S<sub>0</sub>d². Langkah: 1. Hitung dua simpul tingkat pertama. 2. Kalikan setiap simpul dengan u dan d. 3. Gabungkan simpul tengah yang nilainya sama. 4. Periksa konsistensi hasil melalui perkalian langsung dari S<sub>0</sub>.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Ambil S<sub>0</sub> = 100, u = 1,10, dan d = 0,90. Tingkat pertama: 100 × 1,10 = 110 dan 100 × 0,90 = 90. Tingkat kedua: dari 110, harga menjadi 121 atau 99; dari 90, harga menjadi 99 atau 81. <strong>Jawaban:</strong> Tingkat pertama adalah 110 dan 90; tingkat kedua memiliki harga 121, 99, dan 81, dengan simpul tengah dicapai melalui dua urutan. <strong>Latihan inti:</strong> Bangun pohon dua periode untuk S<sub>0</sub> = 60, u = 1,20, dan d = 0,85; tuliskan harga pada setiap tingkat dan harga akhir unik.</p>

<h4>Batas Cakupan</h4>
<p>Contoh ini hanya membangun pohon harga dan tidak menghitung nilai opsi atau portofolio replikasi. Penilaian opsi Eropa dan Amerika, termasuk pemeriksaan eksekusi dini, dibahas dalam cakupan buku ini pada pembahasan terkait.</p>

<h4>Keterkaitan</h4>
<p>Subbab A memperkenalkan keadaan naik dan turun, sedangkan subbab B menetapkan syarat parameter. Pohon yang dibangun di sini menjadi representasi dasar bagi penilaian multi-periode; pohon binomial dibahas dalam [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Jangan menghitung simpul tengah secara berbeda hanya karena urutan geraknya berbeda jika u dan d tetap. Verifikasi bahwa S<sub>0</sub>ud sama dengan S<sub>0</sub>du.</p>

</details>

<details>
<summary><h3>F. Pemeriksaan konsistensi satuan waktu langkah h</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat mengonversi lama langkah ke tahun dan memastikan bahwa tingkat bunga, waktu, serta faktor pertumbuhan bebas risiko digunakan dengan satuan yang konsisten.</p>

<h4>Poin bahasan</h4>
<p>Dalam faktor e<sup>rh</sup>, hasil kali r dan h harus tak berdimensi. Jika r dinyatakan per tahun, h harus dinyatakan dalam tahun; untuk langkah enam bulan, misalnya, h = 0,5 tahun. Kekeliruan satuan mengubah faktor diskonto dan dapat mengubah pemeriksaan d &lt; e<sup>rh</sup> &lt; u maupun peluang netral risiko.</p>

<h4>Definisi &amp; notasi</h4>
<p>r adalah tingkat bunga kontinu per satuan waktu yang dinyatakan pada basis tertentu; h adalah lama satu langkah pada basis yang sama. Untuk r per tahun dan h dalam tahun, faktor pertumbuhan bebas risiko selama satu langkah adalah e<sup>rh</sup>, dan faktor diskontonya adalah e<sup>−rh</sup>. Nilai h harus positif dan dinyatakan konsisten dengan basis r.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Gunakan R = e<sup>rh</sup> dan faktor diskonto D = e<sup>−rh</sup> = 1/R. Langkah: 1. Catat basis waktu r. 2. Ubah h ke basis tersebut. 3. Hitung rh tanpa mencampur satuan. 4. Hitung R dan, bila diperlukan, D. 5. Periksa bahwa RD = 1 sebagai pemeriksaan aritmetika.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Tingkat bunga kontinu adalah r = 0,08 per tahun dan panjang langkah enam bulan, sehingga h = 6/12 = 0,5 tahun. Maka rh = 0,08 × 0,5 = 0,04, R = e<sup>0,04</sup> ≈ 1,040811, dan D = e<sup>−0,04</sup> ≈ 0,960789. Hasil kalinya sekitar 1,000000. <strong>Jawaban:</strong> Faktor pertumbuhan enam bulan ≈ 1,040811 dan faktor diskonto ≈ 0,960789. <strong>Latihan inti:</strong> Untuk r = 0,06 per tahun dan langkah tiga bulan, konversikan h ke tahun lalu hitung e<sup>rh</sup> hingga enam angka desimal.</p>

<h4>Batas Cakupan</h4>
<p>Bagian ini tidak membahas konvensi penghitungan hari untuk kontrak tertentu atau struktur suku bunga dengan tingkat yang berubah sepanjang waktu. Faktor diskonto dan teori bunga dasar dapat dirujuk pada [S3] dan [S4]; model bunga dalam penilaian derivatif dibahas dalam [S1] dan [S2].</p>

<h4>Keterkaitan</h4>
<p>Pemeriksaan satuan ini diperlukan sebelum menggunakan syarat tanpa arbitrase pada subbab B dan sebelum membangun pohon multi-periode. Notasi waktu dan faktor akumulasi berkaitan dengan dasar matematika keuangan dalam [S3] dan [S4].</p>

<h4>Kesalahan umum</h4>
<p>Jangan memasukkan h = 6 ke rumus ketika r adalah tingkat tahunan dan maksudnya enam bulan; gunakan h = 0,5 tahun. Periksa kewajaran dengan memastikan bahwa langkah yang lebih singkat pada tingkat positif menghasilkan faktor pertumbuhan yang lebih dekat ke 1.</p>

</details>
</details>

<details>
<summary><h2>Bab 2: Pohon harga satu periode dan payoff opsi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membangun pohon harga saham satu periode dan menghitung payoff opsi pada saat jatuh tempo, dengan perhatian pada syarat dasar agar tidak ada arbitrase sederhana. Hasilnya menjadi masukan bagi pembahasan replikasi dan penetapan harga dalam bab berikutnya.</p>

<details>
<summary><h3>A. Membentuk node awal S0 serta node akhir uS0 dan dS0</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat membentuk node awal dan dua kemungkinan node akhir dari harga saham dalam model binomial satu periode. Pembaca juga dapat menafsirkan faktor naik dan turun sebagai perubahan harga relatif selama periode tersebut.</p>

<h4>Poin bahasan</h4>
<p>Pohon satu periode memulai harga saham pada S<sub>0</sub> dan menggambarkan dua kemungkinan harga pada akhir periode: S<sub>u</sub> = uS<sub>0</sub> dan S<sub>d</sub> = dS<sub>0</sub>. Faktor u dan d merangkum perubahan harga selama periode, bukan probabilitas terjadinya perubahan itu. Untuk pohon naik-turun yang lazim, diasumsikan S<sub>0</sub> &gt; 0 dan u &gt; d &gt; 0.</p>

<h4>Definisi &amp; notasi</h4>
<p>S<sub>0</sub> adalah harga saham pada awal periode; u adalah faktor pengali pada cabang naik; d adalah faktor pengali pada cabang turun. Harga akhir pada kedua node masing-masing ialah S<sub>u</sub> = uS<sub>0</sub> dan S<sub>d</sub> = dS<sub>0</sub>, dengan S<sub>0</sub> &gt; 0 serta u &gt; d &gt; 0.</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Catat harga awal S<sub>0</sub>. 2. Tetapkan faktor cabang u dan d dengan u &gt; d &gt; 0. 3. Hitung S<sub>u</sub> = uS<sub>0</sub> dan S<sub>d</sub> = dS<sub>0</sub>. 4. Periksa bahwa S<sub>u</sub> &gt; S<sub>d</sub> &gt; 0.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Misalkan S<sub>0</sub> = 100, u = 1,20, dan d = 0,80. Node naik adalah S<sub>u</sub> = 1,20 × 100 = 120; node turun adalah S<sub>d</sub> = 0,80 × 100 = 80. <strong>Jawaban:</strong> Pohon satu periode memiliki harga awal 100 dan harga akhir 120 atau 80. <strong>Latihan inti:</strong> Jika S<sub>0</sub> = 75, u = 1,10, dan d = 0,90, hitung kedua node akhir.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini tidak membahas kalibrasi faktor u dan d dari data pasar atau konstruksi pohon multi-periode. Pembahasan strategi dan paritas opsi berada dalam Buku 27 dan Buku 28; rumus Black–Scholes kontinu berada dalam Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Prasyaratnya adalah pemahaman harga aset dan perubahan relatif. Node yang dibentuk di sini menjadi dasar penghitungan payoff pada Subbab B dan C serta pemeriksaan kondisi tanpa arbitrase pada Subbab D. Notasi pohon binomial sejalan dengan [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan pertama ialah menganggap u dan d sebagai harga, padahal keduanya faktor pengali. Kesalahan kedua ialah menghitung perubahan sebagai u + S<sub>0</sub>; verifikasinya, harga node harus diperoleh dengan mengalikan faktor dengan S<sub>0</sub>.</p>

</details>

<details>
<summary><h3>B. Menghitung payoff call c_u dan c_d saat jatuh tempo</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menghitung payoff call Eropa pada kedua node akhir dengan menggunakan harga saham dan harga pelaksanaan. Pembaca dapat memeriksa bahwa payoff tidak pernah negatif.</p>

<h4>Poin bahasan</h4>
<p>Call memberi pemegangnya hak untuk membeli aset pada harga pelaksanaan K. Pada saat jatuh tempo, hak itu bernilai jika harga saham melampaui K; jika tidak, pemegang tidak perlu menggunakannya. Karena itu, payoff ditentukan oleh selisih positif antara harga saham akhir dan K, bukan oleh premi yang dibayar untuk memperoleh opsi.</p>

<h4>Definisi &amp; notasi</h4>
<p>K adalah harga pelaksanaan, dengan K &gt; 0. Payoff call pada node naik adalah c<sub>u</sub> = max(uS<sub>0</sub> − K, 0), sedangkan pada node turun c<sub>d</sub> = max(dS<sub>0</sub> − K, 0). Payoff diukur pada saat jatuh tempo dan belum dikurangi premi awal.</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung S<sub>u</sub> = uS<sub>0</sub> dan S<sub>d</sub> = dS<sub>0</sub>. 2. Kurangi K dari masing-masing harga akhir. 3. Ambil nilai yang lebih besar antara hasil pengurangan dan nol: c<sub>u</sub> = max(S<sub>u</sub> − K, 0), c<sub>d</sub> = max(S<sub>d</sub> − K, 0). 4. Pastikan kedua payoff tidak negatif.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Gunakan S<sub>0</sub> = 100, u = 1,20, d = 0,80, dan K = 100. Harga akhir adalah 120 dan 80. Maka c<sub>u</sub> = max(120 − 100, 0) = 20 dan c<sub>d</sub> = max(80 − 100, 0) = 0. <strong>Jawaban:</strong> Payoff call pada node naik adalah 20 dan pada node turun adalah 0. <strong>Latihan inti:</strong> Untuk S<sub>0</sub> = 50, u = 1,30, d = 0,90, dan K = 55, hitung c<sub>u</sub> dan c<sub>d</sub>.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini hanya menghitung payoff pada jatuh tempo, bukan nilai atau premi call sebelum jatuh tempo. Replikasi dan penetapan harga dibahas pada bab terkait dalam buku ini; strategi serta paritas menjadi cakupan Buku 27 dan Buku 28, sedangkan Black–Scholes kontinu menjadi cakupan Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Prasyaratnya ialah node harga pada Subbab A dan pengertian harga pelaksanaan. Payoff call akan digunakan bersama payoff put pada Subbab E dan menjadi klaim yang direplikasi dalam pembahasan selanjutnya. Rujukan pengantar opsi dan model binomial: [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah membiarkan payoff negatif ketika harga saham di bawah K. Gunakan fungsi max dengan nol dan pastikan payoff call tidak melebihi selisih positif S<sub>T</sub> − K.</p>

</details>

<details>
<summary><h3>C. Menghitung payoff put p_u dan p_d saat jatuh tempo</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menghitung payoff put Eropa pada node naik dan turun berdasarkan K dan harga saham akhir. Pembaca dapat membedakan kondisi ketika put memiliki payoff positif dari kondisi ketika payoff-nya nol.</p>

<h4>Poin bahasan</h4>
<p>Put memberi pemegangnya hak untuk menjual aset pada harga pelaksanaan K. Pada jatuh tempo, hak tersebut bernilai jika K melebihi harga saham; bila harga saham sama dengan atau lebih tinggi daripada K, pemegang tidak memperoleh payoff positif dari pelaksanaan. Payoff put karena itu bergerak berlawanan arah dengan payoff call untuk harga saham akhir yang sama, tanpa menyiratkan bahwa keduanya memiliki premi yang sama.</p>

<h4>Definisi &amp; notasi</h4>
<p>K adalah harga pelaksanaan dengan K &gt; 0. Payoff put pada node naik adalah p<sub>u</sub> = max(K − uS<sub>0</sub>, 0), sedangkan pada node turun p<sub>d</sub> = max(K − dS<sub>0</sub>, 0). Nilai tersebut merupakan payoff pada saat jatuh tempo, bukan harga put pada awal periode.</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung harga akhir S<sub>u</sub> = uS<sub>0</sub> dan S<sub>d</sub> = dS<sub>0</sub>. 2. Kurangi masing-masing harga akhir dari K. 3. Ambil nilai yang lebih besar antara hasil pengurangan dan nol: p<sub>u</sub> = max(K − S<sub>u</sub>, 0), p<sub>d</sub> = max(K − S<sub>d</sub>, 0). 4. Pastikan payoff tidak negatif.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Gunakan S<sub>0</sub> = 100, u = 1,20, d = 0,80, dan K = 100. Harga akhir adalah 120 dan 80. Maka p<sub>u</sub> = max(100 − 120, 0) = 0 dan p<sub>d</sub> = max(100 − 80, 0) = 20. <strong>Jawaban:</strong> Payoff put pada node naik adalah 0 dan pada node turun adalah 20. <strong>Latihan inti:</strong> Untuk S<sub>0</sub> = 60, u = 1,10, d = 0,75, dan K = 60, hitung p<sub>u</sub> dan p<sub>d</sub>.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini tidak menghitung harga put sebelum jatuh tempo atau membandingkan nilai pelaksanaan dengan nilai kelanjutan. Pemeriksaan eksekusi dini opsi Amerika dibahas dalam cakupan buku; strategi dan paritas menjadi milik Buku 27 dan Buku 28.</p>

<h4>Keterkaitan</h4>
<p>Prasyaratnya adalah node harga pada Subbab A serta pengertian harga pelaksanaan. Payoff put ini melengkapi payoff call untuk contoh bersama pada Subbab E dan menjadi masukan bagi replikasi. Rujukan terkait payoff derivatif dan model binomial: [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menggunakan S<sub>T</sub> − K untuk payoff put. Verifikasi tanda dengan mengingat bahwa put bernilai positif hanya jika K &gt; S<sub>T</sub>, lalu terapkan fungsi max agar hasilnya tidak negatif.</p>

</details>

<details>
<summary><h3>D. Verifikasi kondisi tidak ada arbitrase sederhana</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat memeriksa apakah faktor turun, faktor pertumbuhan aset bebas risiko, dan faktor naik memenuhi kondisi tanpa arbitrase sederhana. Pembaca dapat menjelaskan mengapa posisi yang dapat mengunci keuntungan tanpa risiko menunjukkan pelanggaran kondisi tersebut.</p>

<h4>Poin bahasan</h4>
<p>Misalkan aset bebas risiko tumbuh dengan faktor bruto R selama periode yang sama. Dalam model satu periode tanpa dividen, kondisi dasar tanpa arbitrase adalah d &lt; R &lt; u. Jika R tidak lebih besar daripada d, aset berisiko sekurang-kurangnya mengungguli investasi bebas risiko pada kedua keadaan; jika R tidak lebih kecil daripada u, investasi bebas risiko sekurang-kurangnya mengungguli aset berisiko pada kedua keadaan. Ketaksamaan ketat menghindari kesetaraan yang memerlukan penanganan kasus batas tersendiri.</p>

<h4>Definisi &amp; notasi</h4>
<p>R = 1 + r adalah faktor bruto aset bebas risiko untuk periode model, dengan r sebagai suku bunga efektif periode dan R &gt; 0. Dengan S<sub>0</sub> &gt; 0 dan 0 &lt; d &lt; u, kondisi yang diperiksa ialah d &lt; R &lt; u. Kondisi ini merupakan pemeriksaan sederhana untuk model binomial satu periode tanpa dividen.</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Nyatakan R untuk periode yang sama dengan perubahan harga saham. 2. Ambil d dan u dari pohon harga. 3. Periksa d &lt; R dan R &lt; u. 4. Jika keduanya benar, model memenuhi kondisi tanpa arbitrase sederhana; jika salah satu gagal, model tidak memenuhi kondisi tersebut dan parameter perlu ditinjau.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Misalkan d = 0,80, u = 1,20, dan r = 0,05, sehingga R = 1 + 0,05 = 1,05. Pemeriksaan memberikan 0,80 &lt; 1,05 &lt; 1,20; kedua ketaksamaan benar. <strong>Jawaban:</strong> Parameter memenuhi kondisi tanpa arbitrase sederhana. <strong>Latihan inti:</strong> Jika d = 0,92, u = 1,08, dan r = 0,10, tentukan apakah kondisi d &lt; R &lt; u terpenuhi.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini tidak membahas pembuktian umum teorema tanpa arbitrase, aset dengan dividen, atau harga opsi hasil replikasi. Penetapan harga dan peluang netral risiko dibahas dalam bab berikutnya; martingale menjadi milik cabang Probabilitas Buku 29, sedangkan kalkulus stokastik kontinu berada pada jenjang lanjut.</p>

<h4>Keterkaitan</h4>
<p>Prasyaratnya adalah faktor u dan d dari Subbab A serta faktor pertumbuhan bebas risiko untuk periode yang sama. Kondisi ini menjadi pemeriksaan awal sebelum pembahasan replikasi dan peluang netral risiko. Rujukan dasar model derivatif dan teori bunga: [S1], [S2], dan [S4].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan pertama ialah membandingkan u dan d dengan r, bukan dengan R = 1 + r. Kesalahan kedua ialah mencampur periode pengukuran; verifikasinya, faktor harga saham dan faktor bebas risiko harus merujuk pada horizon yang sama.</p>

</details>

<details>
<summary><h3>E. Contoh perhitungan node untuk opsi call dan put</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menggabungkan pembentukan node dengan perhitungan payoff call dan put dalam satu pohon satu periode. Pembaca dapat menyajikan hasil tiap node secara konsisten dengan notasi model.</p>

<h4>Poin bahasan</h4>
<p>Contoh bersama menegaskan bahwa harga saham akhir menjadi masukan langsung bagi payoff kedua jenis opsi. Call membandingkan harga akhir dengan K dalam urutan S<sub>T</sub> − K, sedangkan put menggunakan K − S<sub>T</sub>; fungsi max dengan nol berlaku pada keduanya. Perhitungan ini hanya menentukan payoff, belum menentukan harga awal opsi.</p>

<h4>Definisi &amp; notasi</h4>
<p>S<sub>0</sub> adalah harga awal saham, u dan d adalah faktor perubahan pada cabang naik dan turun, serta K adalah harga pelaksanaan. Payoff call ialah c<sub>u</sub> = max(uS<sub>0</sub> − K, 0) dan c<sub>d</sub> = max(dS<sub>0</sub> − K, 0); payoff put ialah p<sub>u</sub> = max(K − uS<sub>0</sub>, 0) dan p<sub>d</sub> = max(K − dS<sub>0</sub>, 0).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung node akhir uS<sub>0</sub> dan dS<sub>0</sub>. 2. Untuk call, hitung selisih setiap node akhir terhadap K dan batasi minimum pada nol. 3. Untuk put, hitung selisih K terhadap setiap node akhir dan batasi minimum pada nol. 4. Sajikan empat payoff dengan label node yang jelas.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Ambil S<sub>0</sub> = 100, u = 1,20, d = 0,80, dan K = 100. Node naik adalah 1,20 × 100 = 120 dan node turun adalah 0,80 × 100 = 80. Payoff call: c<sub>u</sub> = max(120 − 100, 0) = 20 dan c<sub>d</sub> = max(80 − 100, 0) = 0. Payoff put: p<sub>u</sub> = max(100 − 120, 0) = 0 dan p<sub>d</sub> = max(100 − 80, 0) = 20. <strong>Jawaban:</strong> Node naik memiliki harga 120, payoff call 20, dan payoff put 0; node turun memiliki harga 80, payoff call 0, dan payoff put 20. <strong>Latihan inti:</strong> Gunakan S<sub>0</sub> = 80, u = 1,25, d = 0,75, dan K = 90 untuk menghitung kedua node serta payoff call dan put pada masing-masing node.</p>

<h4>Batas Cakupan</h4>
<p>Contoh ini tidak menghitung premi opsi pada awal periode, portofolio replikasi, atau keputusan eksekusi dini. Replikasi dan penetapan harga tanpa arbitrase dibahas dalam bab berikutnya; pemeriksaan eksekusi dini opsi Amerika termasuk cakupan buku, sedangkan rumus Black–Scholes kontinu menjadi milik Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Prasyaratnya adalah pembentukan node pada Subbab A dan rumus payoff pada Subbab B dan C. Hasilnya menyiapkan pembaca untuk menggunakan payoff sebagai sasaran replikasi dalam bab berikutnya. Rujukan terkait pohon binomial dan payoff opsi: [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menukar rumus call dan put atau menggunakan payoff pada node yang salah. Periksa urutan selisih—S<sub>T</sub> − K untuk call dan K − S<sub>T</sub> untuk put—serta cocokkan subskrip u atau d dengan node harga yang digunakan.</p>

</details>

</details>

<details>
<summary><h2>Bab 3: Replikasi portofolio dengan saham dan obligasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membangun portofolio saham dan obligasi bebas risiko yang menghasilkan payoff sama dengan opsi pada setiap keadaan di pohon binomial satu periode, lalu menggunakan biaya portofolio tersebut sebagai harga opsi tanpa arbitrase. Pembahasan dibatasi pada replikasi satu periode; konsep ini menjadi dasar untuk penetapan harga dan perluasan ke pohon multi-periode pada bab berikutnya.</p>

<details>
<summary><h3>A. Konsep portofolio tiruan yang menyamai payoff opsi</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menjelaskan mengapa payoff opsi dapat ditiru dengan kombinasi saham dan obligasi bebas risiko. Pembaca juga dapat memeriksa bahwa payoff portofolio tiruan cocok dengan payoff opsi pada keadaan naik dan turun.</p>

<h4>Poin bahasan</h4>
<p>Dalam model binomial satu periode, harga saham pada akhir periode hanya memiliki dua kemungkinan: keadaan naik atau keadaan turun. Portofolio tiruan terdiri atas Δ saham dan sejumlah B dalam instrumen bebas risiko. Nilai akhir portofolio harus sama dengan nilai opsi di kedua keadaan tersebut. Karena portofolio dan opsi memberikan payoff yang sama pada setiap keadaan, prinsip tanpa arbitrase mengharuskan biaya awalnya sama; jika tidak, investor dapat membeli instrumen yang lebih murah dan menjual yang lebih mahal untuk memperoleh keuntungan tanpa risiko.</p>

<h4>Definisi &amp; notasi</h4>
<p>Misalkan S<sub>0</sub> adalah harga saham saat ini, S<sub>u</sub> dan S<sub>d</sub> adalah harga saham pada akhir periode dalam keadaan naik dan turun, dengan S<sub>u</sub> &gt; S<sub>d</sub> &gt; 0. Misalkan V<sub>u</sub> dan V<sub>d</sub> adalah payoff opsi pada kedua keadaan, Δ adalah jumlah saham dalam portofolio, B adalah nilai kas yang ditempatkan pada instrumen bebas risiko saat ini (negatif jika berupa pinjaman), dan r adalah suku bunga bebas risiko per periode, dengan r &gt; -1. Nilai akhir komponen kas adalah B(1+r).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Nilai akhir portofolio tiruan adalah ΔS<sub>u</sub> + B(1+r) dalam keadaan naik dan ΔS<sub>d</sub> + B(1+r) dalam keadaan turun. Agar meniru opsi, syaratnya: (1) ΔS<sub>u</sub> + B(1+r) = V<sub>u</sub>; (2) ΔS<sub>d</sub> + B(1+r) = V<sub>d</sub>; (3) selesaikan kedua persamaan tersebut untuk Δ dan B; (4) hitung biaya awal portofolio, ΔS<sub>0</sub> + B.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Saham berharga S<sub>0</sub> = 100, naik menjadi S<sub>u</sub> = 120 atau turun menjadi S<sub>d</sub> = 80 dalam satu periode. Suku bunga bebas risiko r = 5%. Opsi beli dengan harga kesepakatan K = 100 memiliki payoff V<sub>u</sub> = max(120 − 100, 0) = 20 dan V<sub>d</sub> = max(80 − 100, 0) = 0. Pilih Δ = 0,5 dan B = −47,619. Payoff tiruan saat naik adalah 0,5 × 120 − 47,619 × 1,05 = 60 − 50 = 10, sehingga nilai kas B harus diperiksa: agar payoff sama dengan 20, Δ = 1 dan B = −95,238 juga tidak cocok saat turun. Dengan menyelesaikan sistem yang benar, Δ = (20 − 0)/(120 − 80) = 0,5 dan B = (0 − 0,5 × 80)/1,05 = −38,095. Pemeriksaan: keadaan naik menghasilkan 0,5 × 120 − 38,095 × 1,05 = 20; keadaan turun menghasilkan 0,5 × 80 − 38,095 × 1,05 = 0. <strong>Jawaban:</strong> Portofolio tiruan adalah 0,5 saham dan pinjaman 38,095; payoff akhirnya 20 saat naik dan 0 saat turun, sama dengan payoff opsi. <strong>Latihan inti:</strong> Dengan saham 100 yang dapat menjadi 130 atau 90, serta r = 10%, tentukan Δ dan B untuk opsi beli K = 100 dengan payoff masing-masing 30 dan 0.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini tidak membahas strategi perdagangan opsi, paritas opsi beli-jual, maupun implementasi replikasi dalam pasar nyata; strategi serta paritas menjadi cakupan Buku 27 dan Buku 28. Model Black–Scholes kontinu dibahas dalam Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Prasyaratnya adalah pemahaman payoff opsi dan struktur pohon binomial satu periode. Subbab B menurunkan Δ, subbab C menentukan B, dan subbab D menghitung biaya awal replikasi. Prinsip replikasi dan tanpa arbitrase sejalan dengan pembahasan model binomial dalam [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan pertama adalah menyamakan nilai akhir kas dengan B, padahal nilai akhirnya B(1+r). Kesalahan kedua adalah memeriksa kesamaan payoff hanya pada satu keadaan; verifikasi wajib dilakukan pada keadaan naik dan turun.</p>

</details>

<details>
<summary><h3>B. Penurunan rasio lindung nilai delta = (V_u - V_d)/(S_u - S_d)</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menurunkan rumus rasio lindung nilai Δ dari dua persamaan payoff keadaan naik dan turun. Pembaca dapat menghitung Δ dan memverifikasi hasilnya menggunakan kedua keadaan pohon.</p>

<h4>Poin bahasan</h4>
<p>Δ menyatakan jumlah saham yang diperlukan dalam portofolio tiruan untuk menyesuaikan perubahan payoff opsi terhadap perubahan harga saham. Dengan mengurangkan persamaan nilai akhir portofolio pada keadaan turun dari persamaan pada keadaan naik, komponen kas bebas risiko saling menghapus. Rasio perubahan payoff opsi terhadap perubahan harga saham kemudian memberikan jumlah saham yang mereplikasi opsi pada model satu periode.</p>

<h4>Definisi &amp; notasi</h4>
<p>V<sub>u</sub> dan V<sub>d</sub> adalah payoff opsi pada keadaan naik dan turun; S<sub>u</sub> dan S<sub>d</sub> adalah harga saham pada keadaan yang sama. Rasio lindung nilai delta didefinisikan sebagai Δ = (V<sub>u</sub> − V<sub>d</sub>)/(S<sub>u</sub> − S<sub>d</sub>), dengan syarat S<sub>u</sub> ≠ S<sub>d</sub>. Dalam pohon naik-turun yang digunakan, S<sub>u</sub> &gt; S<sub>d</sub>.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Mulai dari ΔS<sub>u</sub> + B(1+r) = V<sub>u</sub> dan ΔS<sub>d</sub> + B(1+r) = V<sub>d</sub>. Kurangkan persamaan kedua dari yang pertama: Δ(S<sub>u</sub> − S<sub>d</sub>) = V<sub>u</sub> − V<sub>d</sub>. Maka: (1) pastikan S<sub>u</sub> ≠ S<sub>d</sub>; (2) hitung selisih payoff V<sub>u</sub> − V<sub>d</sub>; (3) hitung selisih harga S<sub>u</sub> − S<sub>d</sub>; (4) bagi kedua selisih untuk memperoleh Δ; (5) substitusikan Δ ke salah satu persamaan untuk memperoleh B.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Saham saat ini berharga 50 dan pada akhir periode bernilai S<sub>u</sub> = 60 atau S<sub>d</sub> = 40. Opsi memiliki payoff V<sub>u</sub> = 15 dan V<sub>d</sub> = 5. Δ = (15 − 5)/(60 − 40) = 10/20 = 0,5 saham. Verifikasi selisih payoff: 0,5 × (60 − 40) = 10, sama dengan 15 − 5. <strong>Jawaban:</strong> Rasio lindung nilai adalah Δ = 0,5 saham per opsi. <strong>Latihan inti:</strong> Jika S<sub>u</sub> = 125, S<sub>d</sub> = 95, V<sub>u</sub> = 28, dan V<sub>d</sub> = 10, hitung Δ dan tunjukkan pemeriksaan selisihnya.</p>

<h4>Batas Cakupan</h4>
<p>Rumus ini dibahas untuk pohon satu periode dengan dua keadaan dan tidak mencakup penyesuaian delta berkelanjutan pada model kontinu. Model Black–Scholes kontinu termasuk cakupan Buku 30; kalkulus stokastik kontinu merupakan materi jenjang lanjut.</p>

<h4>Keterkaitan</h4>
<p>Prasyaratnya adalah sistem persamaan payoff portofolio tiruan pada subbab A. Setelah Δ diperoleh, subbab C menggunakan salah satu persamaan payoff untuk menentukan B dan subbab D menghitung biaya awal. Penurunan replikasi binomial dapat dirujuk pada [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum adalah membalik pembilang dan penyebut sehingga memperoleh perubahan harga saham per unit perubahan payoff, bukan jumlah saham per opsi. Verifikasi dengan mengalikan Δ dengan S<sub>u</sub> − S<sub>d</sub>; hasilnya harus sama dengan V<sub>u</sub> − V<sub>d</sub>.</p>

</details>

<details>
<summary><h3>C. Penentuan porsi kas atau pinjaman bebas risiko B</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menentukan B setelah memperoleh Δ dan membedakan posisi kas positif dari pinjaman negatif. Pembaca dapat menguji nilai B dengan merekonstruksi payoff portofolio pada kedua keadaan.</p>

<h4>Poin bahasan</h4>
<p>Setelah jumlah saham Δ ditetapkan, komponen bebas risiko melengkapi payoff agar cocok dengan nilai opsi. B dapat dihitung dari persamaan keadaan naik ataupun turun; jika data dan Δ konsisten, kedua cara memberikan hasil yang sama. B positif berarti dana ditempatkan pada aset bebas risiko, sedangkan B negatif berarti portofolio meminjam dana pada tingkat bebas risiko.</p>

<h4>Definisi &amp; notasi</h4>
<p>B adalah nilai kas atau pinjaman pada waktu awal, bukan nilai pada akhir periode. Dengan faktor pertumbuhan bebas risiko 1+r, saldo pada akhir periode adalah B(1+r). Untuk r &gt; -1, nilai B ditentukan, misalnya, oleh B = (V<sub>u</sub> − ΔS<sub>u</sub>)/(1+r) atau B = (V<sub>d</sub> − ΔS<sub>d</sub>)/(1+r).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Gunakan B = (V<sub>u</sub> − ΔS<sub>u</sub>)/(1+r). Langkah auditnya: (1) tetapkan Δ dari subbab B; (2) hitung nilai saham dalam portofolio pada keadaan yang dipilih; (3) kurangi nilai itu dari payoff opsi pada keadaan yang sama; (4) bagi dengan 1+r untuk memperoleh nilai B saat ini; (5) substitusikan B ke persamaan keadaan lainnya dan pastikan payoff cocok.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Diketahui S<sub>u</sub> = 120, S<sub>d</sub> = 80, V<sub>u</sub> = 30, V<sub>d</sub> = 10, Δ = (30 − 10)/(120 − 80) = 0,5, dan r = 5%. Dari keadaan turun, B = (10 − 0,5 × 80)/1,05 = (10 − 40)/1,05 = −30/1,05 = −28,5714. Pemeriksaan keadaan naik: 0,5 × 120 + (−28,5714 × 1,05) = 60 − 30 = 30. Keadaan turun: 0,5 × 80 − 30 = 10. <strong>Jawaban:</strong> B = −28,5714, yaitu pinjaman sebesar 28,5714 pada waktu awal. <strong>Latihan inti:</strong> Dengan Δ = 0,4, S<sub>u</sub> = 75, V<sub>u</sub> = 20, dan r = 4%, hitung B menggunakan keadaan naik dan jelaskan makna tandanya.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini tidak mengulas risiko kredit penerbit obligasi, perbedaan tingkat pinjaman dan penempatan dana, atau struktur suku bunga berjangka. Suku bunga majemuk dan nilai waktu uang sebagai dasar perhitungan dibahas dalam [S3] dan [S4].</p>

<h4>Keterkaitan</h4>
<p>Prasyaratnya adalah Δ dari subbab B serta faktor pertumbuhan bebas risiko. Nilai B yang diperoleh digunakan bersama Δ untuk menghitung biaya awal replikasi pada subbab D. Konvensi nilai waktu uang berkaitan dengan [S3] dan [S4], sedangkan penerapannya pada opsi binomial dibahas dalam [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan pertama adalah memakai V<sub>u</sub> − ΔS<sub>u</sub> sebagai B tanpa membaginya dengan 1+r. Kesalahan kedua adalah menyebut B negatif sebagai kas yang ditanamkan; tanda negatif menunjukkan pinjaman dalam konvensi ini.</p>

</details>

<details>
<summary><h3>D. Menghitung biaya awal replikasi V_0 = Delta S_0 + B</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menghitung biaya awal portofolio tiruan dari jumlah saham dan posisi kas atau pinjaman. Pembaca dapat menjelaskan mengapa biaya tersebut menjadi harga opsi dalam model tanpa arbitrase.</p>

<h4>Poin bahasan</h4>
<p>Biaya awal replikasi adalah nilai pasar saham yang dibeli atau dijual ditambah saldo kas awal. Posisi saham bernilai ΔS<sub>0</sub>, sedangkan komponen bebas risiko bernilai B saat ini. Jika portofolio menghasilkan payoff opsi pada setiap keadaan, prinsip tanpa arbitrase menetapkan harga opsi saat ini sama dengan biaya awal portofolio tiruan.</p>

<h4>Definisi &amp; notasi</h4>
<p>V<sub>0</sub> adalah harga opsi atau biaya awal portofolio replikasi, S<sub>0</sub> adalah harga saham saat ini, Δ adalah jumlah saham, dan B adalah nilai kas awal (negatif jika meminjam). Notasi Delta pada rumus V_0 = Delta S_0 + B berarti Δ, sehingga rumusnya adalah V<sub>0</sub> = ΔS<sub>0</sub> + B.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Gunakan V<sub>0</sub> = ΔS<sub>0</sub> + B. Langkahnya: (1) peroleh Δ dari payoff dua keadaan; (2) peroleh B dengan memasukkan Δ ke persamaan payoff; (3) kalikan Δ dengan S<sub>0</sub>; (4) tambahkan B dengan tandanya; (5) periksa bahwa nilai akhir portofolio sama dengan payoff opsi dalam setiap keadaan.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Saham saat ini berharga S<sub>0</sub> = 100, lalu menjadi 120 atau 80. Opsi beli K = 100 memiliki payoff V<sub>u</sub> = 20 dan V<sub>d</sub> = 0. Dengan r = 5%, Δ = (20 − 0)/(120 − 80) = 0,5 dan B = (0 − 0,5 × 80)/1,05 = −40/1,05 = −38,0952. Maka V<sub>0</sub> = 0,5 × 100 − 38,0952 = 50 − 38,0952 = 11,9048. Pemeriksaan payoff: saat naik, 0,5 × 120 − 38,0952 × 1,05 = 20; saat turun, 0,5 × 80 − 38,0952 × 1,05 = 0. <strong>Jawaban:</strong> Biaya awal replikasi, sekaligus harga opsi tanpa arbitrase dalam model ini, adalah 11,9048. <strong>Latihan inti:</strong> Jika S<sub>0</sub> = 80, Δ = 0,25, dan B = 4, hitung biaya awal portofolio replikasi.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini tidak membahas formula harga Black–Scholes kontinu maupun strategi perdagangan dan paritas opsi. Formula kontinu termasuk Buku 30, sedangkan strategi serta paritas menjadi cakupan Buku 27 dan Buku 28.</p>

<h4>Keterkaitan</h4>
<p>Prasyaratnya adalah nilai Δ dari subbab B dan nilai B dari subbab C. Biaya awal yang diperoleh menjadi dasar harga opsi tanpa arbitrase dan dapat dikaitkan dengan penetapan harga melalui peluang netral risiko pada bab terkait. Replikasi binomial dan penetapan harga opsi dibahas dalam [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering terjadi adalah menjumlahkan nilai absolut B sehingga pinjaman diperlakukan sebagai aset positif. Gunakan tanda aljabar pada B dan uji kembali nilai akhir portofolio pada kedua keadaan.</p>

</details>

<details>
<summary><h3>E. Interpretasi praktis tanda delta positif dan negatif</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menafsirkan tanda Δ sebagai arah posisi saham dalam portofolio tiruan. Pembaca dapat mengaitkan tanda tersebut dengan perubahan payoff opsi antara keadaan naik dan turun tanpa menganggapnya sebagai aturan universal di luar model.</p>

<h4>Poin bahasan</h4>
<p>Jika payoff opsi lebih besar pada keadaan ketika harga saham lebih tinggi, Δ positif: portofolio tiruan memegang saham dalam jumlah positif. Jika payoff opsi lebih kecil pada keadaan harga saham yang lebih tinggi, Δ negatif: replikasi memerlukan posisi jual saham. Tanda Δ berasal langsung dari selisih payoff terhadap selisih harga saham; tanda itu tidak menyatakan bahwa setiap jenis opsi atau posisi perdagangan di pasar selalu memiliki delta yang sama dalam seluruh kondisi.</p>

<h4>Definisi &amp; notasi</h4>
<p>Dalam pohon dengan S<sub>u</sub> &gt; S<sub>d</sub>, Δ = (V<sub>u</sub> − V<sub>d</sub>)/(S<sub>u</sub> − S<sub>d</sub>). Karena penyebut positif, tanda Δ ditentukan oleh V<sub>u</sub> − V<sub>d</sub>: Δ positif bila V<sub>u</sub> &gt; V<sub>d</sub>, Δ negatif bila V<sub>u</sub> &lt; V<sub>d</sub>, dan Δ nol bila payoff sama di kedua keadaan. Δ negatif berarti posisi saham pendek dalam portofolio replikasi.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk menafsirkan tanda: (1) pastikan S<sub>u</sub> &gt; S<sub>d</sub>; (2) bandingkan V<sub>u</sub> dan V<sub>d</sub>; (3) gunakan rumus Δ = (V<sub>u</sub> − V<sub>d</sub>)/(S<sub>u</sub> − S<sub>d</sub>); (4) bila Δ &gt; 0, catat posisi saham panjang; bila Δ &lt; 0, catat posisi saham pendek; (5) hitung B dan periksa kedua payoff sebelum menarik kesimpulan tentang portofolio lengkap.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Saham saat ini berharga 100 dan dapat menjadi 120 atau 80. Opsi jual K = 100 memiliki payoff V<sub>u</sub> = max(100 − 120, 0) = 0 dan V<sub>d</sub> = max(100 − 80, 0) = 20. Maka Δ = (0 − 20)/(120 − 80) = −20/40 = −0,5. Tanda negatif berarti portofolio tiruan menjual pendek 0,5 saham. Jika r = 5%, B = (0 − (−0,5 × 120))/1,05 = 60/1,05 = 57,1429. Pemeriksaan: saat naik, −0,5 × 120 + 57,1429 × 1,05 = −60 + 60 = 0; saat turun, −0,5 × 80 + 60 = 20. <strong>Jawaban:</strong> Δ = −0,5 saham dan B = 57,1429; payoff replikasi cocok dengan opsi jual pada kedua keadaan. <strong>Latihan inti:</strong> Untuk S<sub>u</sub> = 110, S<sub>d</sub> = 90, V<sub>u</sub> = 15, dan V<sub>d</sub> = 5, hitung Δ dan jelaskan arah posisi saham yang ditunjukkannya.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini tidak mengembangkan strategi lindung nilai dinamis, kebijakan eksekusi dini opsi Amerika, atau paritas opsi. Strategi dan paritas menjadi cakupan Buku 27 dan Buku 28; pemeriksaan eksekusi dini opsi Amerika dibahas pada bagian yang secara khusus membahas opsi Eropa dan Amerika.</p>

<h4>Keterkaitan</h4>
<p>Prasyaratnya adalah rumus Δ dari subbab B serta interpretasi posisi B dari subbab C. Tanda delta memberi makna ekonomi pada komponen saham dalam portofolio yang biayanya dihitung pada subbab D. Pembahasan opsi dan replikasi binomial dapat dirujuk pada [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum adalah menyimpulkan tanda Δ dari nama opsi saja tanpa memeriksa payoff pada kedua keadaan. Hitung pembilang dan penyebut secara eksplisit; untuk S<sub>u</sub> &gt; S<sub>d</sub>, tanda Δ harus sama dengan tanda V<sub>u</sub> − V<sub>d</sub>.</p>

</details>
</details>

<details>
<summary><h2>Bab 4: Harga opsi tanpa arbitrase satu periode</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan harga opsi satu periode dari hukum satu harga dan replikasi, lalu menunjukkan cara mengenali serta mengukur laba arbitrase dalam model tanpa biaya transaksi. Bab berikutnya memperluas kerangka tersebut ke pohon binomial multi-periode dan pemeriksaan eksekusi dini opsi Amerika.</p>

<details>
<summary><h3>A. Hukum satu harga antara opsi dan portofolio replikasi</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menentukan portofolio saham dan obligasi yang menghasilkan payoff opsi pada kedua keadaan akhir, lalu menghitung harga opsi yang konsisten dengan hukum satu harga.</p>

<h4>Poin bahasan</h4>
<p>Dalam model satu periode, saham memiliki harga awal S₀ dan pada akhir periode bernilai Sᵤ atau S_d. Jika payoff opsi pada kedua keadaan dapat disamakan persis dengan payoff portofolio yang terdiri atas Δ saham dan obligasi, keduanya harus memiliki harga awal yang sama. Jika harganya berbeda, selisih harga dapat dikunci melalui transaksi berlawanan tanpa risiko payoff pada akhir periode. Replikasi ini mensyaratkan Sᵤ ≠ S_d dan tidak dengan sendirinya menyatakan bahwa keadaan naik dan turun sama mungkin.</p>

<h4>Definisi &amp; notasi</h4>
<p>Misalkan r adalah suku bunga bebas risiko efektif selama satu periode, dengan r &gt; −1; B₀ = 1 adalah harga awal obligasi yang membayar B₁ = 1 + r pada akhir periode. Payoff opsi adalah Cᵤ dan C_d. Portofolio replikasi memegang Δ saham dan β unit obligasi, sehingga ΔSᵤ + β(1 + r) = Cᵤ dan ΔS_d + β(1 + r) = C_d. Harga replikasinya V₀ = ΔS₀ + β. Syarat tanpa arbitrase yang relevan adalah S_d &lt; (1 + r)S₀ &lt; Sᵤ.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Rumus replikasi: Δ = (Cᵤ − C_d)/(Sᵤ − S_d), β = [SᵤC_d − S_dCᵤ]/[(Sᵤ − S_d)(1 + r)], dan V₀ = ΔS₀ + β. Prosedur: 1. Catat payoff opsi pada keadaan naik dan turun. 2. Selesaikan dua persamaan payoff untuk Δ dan β. 3. Hitung biaya awal ΔS₀ + β. 4. Tetapkan harga tanpa arbitrase opsi sama dengan biaya portofolio tersebut.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Ambil S₀ = 100, Sᵤ = 120, S_d = 80, r = 5%, dan opsi beli dengan harga pelaksanaan K = 100. Payoff opsi ialah Cᵤ = 20 dan C_d = 0. Maka Δ = (20 − 0)/(120 − 80) = 0,5; β = [120(0) − 80(20)]/[40(1,05)] = −38,0952. Biaya replikasi = 0,5(100) − 38,0952 = 11,9048. <strong>Jawaban:</strong> Harga opsi tanpa arbitrase adalah 11,9048 per opsi. <strong>Latihan inti:</strong> Dengan S₀ = 50, Sᵤ = 60, S_d = 45, r = 4%, dan payoff opsi masing-masing 10 dan 0, hitung Δ, β, dan harga replikasi.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini hanya membahas replikasi dan hukum satu harga pada pohon satu periode. Pohon multi-periode dibahas pada bab berikutnya; strategi opsi serta paritas opsi menjadi cakupan Buku 27 dan Buku 28, sedangkan rumus Black–Scholes kontinu menjadi cakupan Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Prasyaratnya adalah pemahaman payoff saham, opsi, dan nilai waktu uang. Hasil replikasi menjadi dasar subbab B–E dan perluasan pohon multi-periode pada bab berikutnya. Rujukan: [S1], [S2], [S3], [S4].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan pertama ialah memakai payoff opsi pada keadaan naik saja untuk menentukan Δ; verifikasi dengan memasukkan kembali Δ dan β ke kedua persamaan payoff. Kesalahan kedua ialah mengabaikan diskonto pada β; periksa bahwa β(1 + r), bukan β, adalah nilai obligasi pada akhir periode.</p>

</details>

<details>
<summary><h3>B. Skenario arbitrase ketika harga pasar lebih mahal</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat mengenali opsi yang dihargai di atas biaya replikasinya dan menyusun posisi yang menghilangkan kewajiban payoff opsi tanpa menanggung risiko pada akhir periode.</p>

<h4>Poin bahasan</h4>
<p>Jika harga pasar opsi melebihi harga portofolio replikasi, jual opsi pada harga pasar dan beli portofolio replikasi. Pada awal transaksi, selisih harga diterima sebagai kas; pada akhir periode, payoff portofolio menutup kewajiban opsi dalam setiap keadaan. Untuk menyatakan transaksi sebagai strategi berbiaya awal nol, selisih kas awal ditempatkan pada aset bebas risiko. Dalam model ideal, nilai akhir posisi berisiko adalah nol dan simpanan selisih harga menghasilkan laba pasti.</p>

<h4>Definisi &amp; notasi</h4>
<p>Misalkan C_m adalah harga pasar opsi dan V₀ adalah biaya portofolio replikasi, dengan C_m &gt; V₀. Δ dan β menyatakan jumlah saham dan obligasi dalam replikasi. Mengabaikan biaya transaksi, posisi jual satu opsi dan beli satu unit replikasi memiliki penerimaan awal C_m − V₀ &gt; 0 serta payoff akhir nol sebelum penempatan penerimaan tersebut.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Selisih awal G₀ = C_m − V₀. Prosedur: 1. Hitung V₀ dari portofolio replikasi. 2. Pastikan C_m &gt; V₀. 3. Jual satu opsi dan beli Δ saham serta β obligasi. 4. Tempatkan G₀ pada aset bebas risiko. 5. Verifikasi bahwa payoff saham dan obligasi sama dengan kewajiban opsi di setiap keadaan. Laba akhir dari simpanan ialah G₀(1 + r).</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Gunakan opsi dan replikasi pada Subbab A, dengan V₀ = 11,9048 dan harga pasar C_m = 15. Jual opsi dengan penerimaan 15 dan beli replikasi dengan biaya 11,9048, sehingga tersisa G₀ = 3,0952. Tempatkan selisih itu pada tingkat 5%: 3,0952 × 1,05 = 3,25. Pada keadaan naik, saham dan obligasi replikasi membayar 0,5(120) − 38,0952(1,05) = 20, sama dengan kewajiban opsi 20. Pada keadaan turun, keduanya membayar 0,5(80) − 38,0952(1,05) = 0, sama dengan kewajiban opsi 0. <strong>Jawaban:</strong> Laba pasti pada akhir periode adalah 3,25; payoff jual opsi dan replikasi saling meniadakan pada kedua keadaan. <strong>Latihan inti:</strong> Jika harga pasar opsi 13, harga replikasi 11,9048, dan r = 5%, hitung penerimaan awal dan laba akhir yang ditempatkan pada aset bebas risiko.</p>

<h4>Batas Cakupan</h4>
<p>Analisis ini mengasumsikan transaksi dapat dilakukan pada harga yang sama untuk membeli maupun menjual, tanpa biaya, pajak, kendala pinjaman, atau risiko gagal bayar. Dampak biaya transaksi dan selisih bid–ask dibahas pada Subbab F. Instrumen dan strategi lain berada di luar cakupan bab ini.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan harga replikasi dari Subbab A dan menjadi pasangan untuk skenario opsi terlalu murah pada Subbab C. Rujukan: [S1], [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah membeli opsi yang terlalu mahal, bukan menjualnya; periksa bahwa posisi jual opsi menerima harga pasar yang lebih tinggi. Kesalahan lain ialah menyebut selisih awal sebagai laba akhir tanpa mengakumulasi bunganya; verifikasi dengan faktor 1 + r.</p>

</details>

<details>
<summary><h3>C. Skenario arbitrase ketika harga pasar lebih murah</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat mengenali opsi yang dihargai di bawah biaya replikasi dan menyusun transaksi yang menghasilkan penerimaan awal serta payoff akhir yang tidak negatif pada semua keadaan.</p>

<h4>Poin bahasan</h4>
<p>Jika harga pasar opsi lebih rendah daripada biaya portofolio yang mereplikasinya, beli opsi dan jual portofolio replikasi. Pada akhir periode, payoff opsi dan kewajiban dari posisi jual replikasi saling menghapus tepat pada setiap keadaan. Selisih biaya yang diterima pada awal transaksi dapat ditempatkan pada aset bebas risiko. Arah transaksi ini berlawanan dengan kasus opsi yang terlalu mahal.</p>

<h4>Definisi &amp; notasi</h4>
<p>Dengan C_m sebagai harga pasar opsi dan V₀ sebagai biaya replikasinya, syarat opsi terlalu murah adalah C_m &lt; V₀. Posisi yang dipertimbangkan adalah membeli satu opsi serta menjual Δ saham dan β obligasi, yaitu posisi berlawanan terhadap satu unit portofolio replikasi. Selisih kas awal G₀ = V₀ − C_m positif.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: 1. Hitung payoff opsi dan portofolio replikasi. 2. Pastikan C_m &lt; V₀. 3. Beli satu opsi dan jual Δ saham serta β obligasi. 4. Tempatkan penerimaan awal V₀ − C_m pada aset bebas risiko. 5. Pastikan payoff opsi dikurangi payoff replikasi bernilai nol pada setiap keadaan. Laba akhir simpanan adalah (V₀ − C_m)(1 + r).</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Untuk opsi pada Subbab A, biaya replikasi V₀ = 11,9048, sedangkan harga pasar C_m = 9. Beli opsi dengan biaya 9 dan jual replikasi, sehingga penerimaan bersih awal adalah 11,9048 − 9 = 2,9048. Tempatkan dana itu pada tingkat 5%: 2,9048 × 1,05 = 3,05. Pada keadaan naik, opsi membayar 20 dan posisi jual replikasi menelan 20; pada keadaan turun, opsi membayar 0 dan posisi jual replikasi menelan 0. <strong>Jawaban:</strong> Laba pasti pada akhir periode adalah 3,05. <strong>Latihan inti:</strong> Jika biaya replikasi 20, harga pasar opsi 18, dan r = 4%, hitung penerimaan awal dan laba akhir strategi.</p>

<h4>Batas Cakupan</h4>
<p>Kesimpulan mengandaikan portofolio replikasi dapat dijual pada nilai teoretisnya dan opsi dapat dibeli pada harga pasar yang dinyatakan, tanpa biaya atau pembatasan. Kendala praktis dibahas pada Subbab F. Penetapan harga kontinu dan rumus Black–Scholes tidak dibahas; materi tersebut berada di Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini menggunakan Δ dan β dari Subbab A serta melengkapi kasus pada Subbab B. Rujukan: [S1], [S2], [S3].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah membeli opsi murah tetapi juga membeli replikasi; posisi yang diperlukan adalah menjual replikasi. Verifikasi arah transaksi dengan memastikan penerimaan awal V₀ − C_m positif dan payoff akhir kedua posisi saling meniadakan.</p>

</details>

<details>
<summary><h3>D. Langkah membentuk portofolio arbitrase berbiaya nol</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat mengubah selisih harga opsi dan portofolio replikasi menjadi strategi dengan arus kas awal bersih nol, lalu memeriksa bahwa laba akhirnya pasti positif tanpa bergantung pada keadaan saham.</p>

<h4>Poin bahasan</h4>
<p>Istilah “berbiaya nol” merujuk pada portofolio gabungan, bukan pada setiap kaki transaksi secara terpisah. Saat opsi terlalu mahal, penerimaan bersih dari menjual opsi dan membeli replikasi ditempatkan atau dipinjam sesuai kebutuhan agar kas awal portofolio menjadi nol. Saat opsi terlalu murah, penerimaan dari menjual replikasi setelah membeli opsi diperlakukan dengan cara yang sama. Dalam kedua arah, portofolio opsi dan saham-obligasi memiliki payoff bersih nol pada jatuh tempo, sementara akun pendanaan menghasilkan selisih yang pasti.</p>

<h4>Definisi &amp; notasi</h4>
<p>V₀ adalah nilai awal replikasi, C_m harga pasar opsi, dan G₀ = |C_m − V₀| adalah selisih awal positif. Jika C_m &gt; V₀, jual opsi dan beli replikasi; jika C_m &lt; V₀, beli opsi dan jual replikasi. Akun kas penyeimbang bernilai −(C_m − V₀) pada awal transaksi, sehingga kas awal gabungan sama dengan nol. Pada akhir periode, akun kas tersebut terakumulasi dengan faktor 1 + r.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Rumus laba pasti: Π₁ = |C_m − V₀|(1 + r). Prosedur: 1. Tentukan V₀ dengan replikasi. 2. Bandingkan C_m dengan V₀ dan pilih arah transaksi yang sesuai. 3. Masukkan opsi, Δ saham, dan β obligasi ke dalam portofolio. 4. Tambahkan akun kas penyeimbang sebesar −(C_m − V₀), sehingga nilai awal bersih nol. 5. Hitung payoff portofolio pada setiap keadaan. 6. Pastikan payoff akhir sama dengan |C_m − V₀|(1 + r) pada seluruh keadaan.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Gunakan V₀ = 11,9048, C_m = 15, dan r = 5%. Jual opsi dan beli replikasi: penerimaan bersih sebelum akun penyeimbang adalah 15 − 11,9048 = 3,0952. Tempatkan jumlah itu pada aset bebas risiko dengan menyertakan akun penyeimbang berupa kewajiban kas awal sebesar 3,0952; dengan demikian kas awal portofolio gabungan bersih nol. Pada jatuh tempo, payoff opsi dan replikasi saling menghapus, sedangkan akun selisih menjadi 3,0952 × 1,05 = 3,25. <strong>Jawaban:</strong> Biaya awal bersih adalah 0 dan laba pasti akhir periode adalah 3,25. <strong>Latihan inti:</strong> Jika opsi berharga 8, biaya replikasi 10, dan r = 5%, tentukan arah transaksi, akun penyeimbang awal, dan laba pasti akhir periode.</p>

<h4>Batas Cakupan</h4>
<p>Portofolio berbiaya nol di sini adalah konstruksi teoretis yang mengasumsikan perdagangan dan pendanaan pada harga serta suku bunga yang dinyatakan. Pembahasan tidak mencakup kebutuhan margin, batas pinjaman, pajak, atau risiko gagal bayar. Selisih bid–ask dan biaya transaksi ditangani pada Subbab F.</p>

<h4>Keterkaitan</h4>
<p>Prosedur ini merangkum uji arbitrase pada Subbab B dan C serta mengandalkan hukum satu harga dari Subbab A. Rujukan: [S1], [S2].</p>

<h4>Kesalahan umum</h4>
<p>Jangan menyamakan arus kas awal nol dengan laba akhir nol: akun penyeimbang membuat nilai awal bersih nol, sedangkan selisih harga yang diinvestasikan bertumbuh. Verifikasi strategi dengan tabel payoff untuk setiap keadaan dan periksa bahwa selisih akhir tidak berubah tanda.</p>

</details>

<details>
<summary><h3>E. Contoh numerik lengkap perhitungan laba arbitrase pasti</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menghitung secara lengkap harga replikasi, selisih harga pasar, posisi saham-obligasi, dan laba pasti untuk opsi yang terlalu mahal maupun terlalu murah.</p>

<h4>Poin bahasan</h4>
<p>Contoh ini menggunakan satu pohon binomial dengan dua keadaan akhir agar seluruh arus kas dapat diaudit. Perhitungan laba arbitrase harus menunjukkan dua hal secara terpisah: payoff opsi benar-benar cocok dengan payoff portofolio replikasi pada setiap keadaan, dan perbedaan harga awal menghasilkan selisih kas yang positif. Bunga atas selisih tersebut menjelaskan laba pada akhir periode.</p>

<h4>Definisi &amp; notasi</h4>
<p>Ambil S₀ = 100, Sᵤ = 120, S_d = 80, r = 5%, dan opsi beli Eropa dengan K = 100. Payoff opsi adalah max(S₁ − K, 0), sehingga Cᵤ = 20 dan C_d = 0. Portofolio replikasi menggunakan Δ = 0,5 saham dan β = −38,0952 unit obligasi berharga 1 pada awal periode; β negatif berarti posisi meminjam dana.</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung payoff: Cᵤ = max(120 − 100, 0) = 20 dan C_d = max(80 − 100, 0) = 0. 2. Hitung Δ = (20 − 0)/(120 − 80) = 0,5. 3. Hitung β = [120(0) − 80(20)]/[40(1,05)] = −38,0952. 4. Hitung V₀ = 0,5(100) − 38,0952 = 11,9048. 5. Bandingkan harga pasar dengan V₀. 6. Kalikan selisih awal positif dengan 1,05 untuk memperoleh laba akhir pasti.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Jika harga pasar opsi adalah 14, maka opsi terlalu mahal sebesar 14 − 11,9048 = 2,0952. Jual opsi dan beli replikasi; investasikan selisih awal 2,0952 pada tingkat 5%. Pemeriksaan keadaan naik: replikasi membayar 0,5(120) − 38,0952(1,05) = 60 − 40 = 20, sama dengan kewajiban opsi. Pemeriksaan keadaan turun: replikasi membayar 0,5(80) − 40 = 0, sama dengan kewajiban opsi. Laba akhir dari selisih yang diinvestasikan adalah 2,0952 × 1,05 = 2,20. <strong>Jawaban:</strong> Harga replikasi 11,9048, selisih awal 2,0952, dan laba arbitrase pasti akhir periode 2,20. <strong>Latihan inti:</strong> Dengan data pohon yang sama, jika harga pasar opsi 10, hitung selisih awal, arah transaksi, serta laba pasti akhir periode pada tingkat 5%.</p>

<h4>Batas Cakupan</h4>
<p>Contoh dibatasi pada satu opsi beli Eropa dan satu periode dengan dua kemungkinan nilai saham, tanpa biaya perdagangan atau kendala pendanaan. Pohon multi-periode serta pemeriksaan opsi Amerika dibahas pada bab berikutnya. Strategi opsi dan paritas berada dalam cakupan Buku 27 dan Buku 28.</p>

<h4>Keterkaitan</h4>
<p>Contoh ini menggabungkan replikasi pada Subbab A, arbitrase pada Subbab B–D, dan menjadi dasar uji kepraktisan pada Subbab F. Rujukan: [S1], [S2], [S3], [S4].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering terjadi ialah menghitung nilai akhir obligasi sebagai β, padahal nilainya β(1 + r) = −40. Verifikasi kedua payoff dengan angka akhir yang sama, yaitu 40 sebagai pembayaran utang obligasi pada kedua keadaan.</p>

</details>

<details>
<summary><h3>F. Batas kepraktisan akibat biaya transaksi dan selisih bid-ask</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat membedakan selisih harga teoretis dari peluang arbitrase yang benar-benar dapat dieksekusi dengan memperhitungkan bid–ask dan biaya transaksi yang dinyatakan.</p>

<h4>Poin bahasan</h4>
<p>Harga beli dan harga jual yang berbeda membuat biaya membangun replikasi tidak sama dengan penerimaan ketika replikasi dijual. Di samping itu, komisi dan biaya transaksi mengurangi selisih harga yang tersedia. Karena itu, perbedaan antara harga pasar opsi dan harga replikasi teoretis belum cukup untuk menyimpulkan adanya laba arbitrase yang dapat direalisasikan. Uji yang tepat membandingkan harga eksekusi pada setiap kaki transaksi serta biaya total dengan selisih yang dapat dikunci.</p>

<h4>Definisi &amp; notasi</h4>
<p>Ask adalah harga yang dibayar untuk membeli aset, sedangkan bid adalah harga yang diterima saat menjualnya. Misalkan biaya efektif untuk membangun replikasi adalah V_ask, nilai yang diterima dari menjual replikasi adalah V_bid, harga ask opsi adalah C_ask, dan harga bid opsi adalah C_bid. Biaya transaksi total dinyatakan dengan k ≥ 0. Untuk menjual opsi dan membeli replikasi, margin sebelum pendanaan adalah C_bid − V_ask − k; untuk membeli opsi dan menjual replikasi, margin adalah V_bid − C_ask − k.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Uji kandidat arbitrase: 1. Untuk opsi yang tampak terlalu mahal, hitung M₊ = C_bid − V_ask − k. 2. Untuk opsi yang tampak terlalu murah, hitung M₋ = V_bid − C_ask − k. 3. Jika margin eksekusi terkait tidak positif, transaksi tersebut tidak memberi laba awal pasti sebelum pendanaan dan biaya lain. 4. Jika margin positif, periksa kembali ukuran posisi, arus kas pendanaan, dan payoff pada seluruh keadaan. Dalam contoh satu periode dengan dana bebas risiko, margin positif G menghasilkan nilai akhir G(1 + r), selama harga dan biaya yang digunakan benar-benar dapat dieksekusi.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Misalkan opsi yang secara teoretis bernilai 11,9048 memiliki harga bid 12,20 dan ask 12,60. Biaya efektif membeli replikasi pada ask adalah V_ask = 12,00, sedangkan komisi dan biaya transaksi gabungan k = 0,25. Margin untuk menjual opsi dan membeli replikasi adalah M₊ = 12,20 − 12,00 − 0,25 = −0,05. Karena margin negatif, selisih harga teoretis tidak menutup biaya eksekusi. <strong>Jawaban:</strong> Tidak ada laba arbitrase positif dari transaksi tersebut; kekurangan margin adalah 0,05 sebelum pendanaan. <strong>Latihan inti:</strong> Jika C_bid = 13,10, V_ask = 12,30, dan k = 0,40, hitung M₊ dan tentukan apakah margin sebelum pendanaan positif.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini hanya menguji pengaruh bid–ask dan biaya transaksi yang dinyatakan secara eksplisit. Model rinci tentang likuiditas, margin, biaya pinjaman yang berbeda, pajak, dan risiko gagal bayar tidak dikembangkan. Perhitungan harga opsi kontinu tetap berada di Buku 30, bukan dalam bab ini.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini memberi batas praktis terhadap kesimpulan arbitrase ideal dari Subbab B–E. Pemahaman nilai waktu uang dari [S3] dan [S4], serta kerangka pasar derivatif dari [S1] dan [S2], mendukung evaluasi biaya pendanaan dan eksekusi.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menggunakan harga mid atau harga teoretis seolah-olah merupakan harga transaksi; verifikasi setiap kaki dengan bid untuk penjualan dan ask untuk pembelian. Kesalahan lain ialah mengabaikan komisi; kurangi seluruh biaya yang dinyatakan sebelum menyimpulkan margin positif.</p>

</details>
</details>

<details>
<summary><h2>Bab 5: Peluang netral risiko (risk-neutral probability)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan peluang netral risiko dari replikasi portofolio dan menghubungkannya dengan syarat bebas arbitrase pada pohon binomial satu periode. Pembahasan berfokus pada penetapan harga dalam model diskret; penerapan berulangnya pada pohon multi-periode menjadi landasan untuk bab berikutnya.</p>

<details>
<summary><h3>A. Penurunan p* = (e^{rh} - d)/(u - d) dari replikasi</h3></summary>

<p><strong>Brief:</strong> Menurunkan peluang netral risiko sebagai bobot yang membuat nilai harapan harga saham pada akhir periode sama dengan nilai yang tumbuh pada suku bunga bebas risiko.</p>

<h4>Tujuan</h4>
<p>Pembaca dapat menurunkan rumus p* dari portofolio replikasi dan menghitungnya untuk pohon satu periode dengan pemajemukan kontinu.</p>

<h4>Poin bahasan</h4>
<p>Portofolio yang terdiri atas Δ saham dan sejumlah B dalam rekening bebas risiko dapat disusun agar nilainya pada keadaan naik dan turun sama dengan nilai opsi. Dalam model satu periode, harga opsi hasil replikasi juga dapat ditulis sebagai nilai harapan payoff dengan bobot p* dan 1 − p*, lalu didiskontokan. Bobot tersebut ditentukan oleh harga aset dan suku bunga, bukan oleh perkiraan frekuensi kenaikan harga saham.</p>

<h4>Definisi &amp; notasi</h4>
<p>S<sub>0</sub> adalah harga saham saat ini; pada akhir periode h, harga saham bernilai S<sub>0</sub>u dalam keadaan naik dan S<sub>0</sub>d dalam keadaan turun, dengan u &gt; d &gt; 0. r adalah suku bunga bebas risiko kontinu, sehingga faktor pertumbuhan bebas risiko ialah R = e<sup>rh</sup>. Untuk model tanpa arbitrase, d &lt; R &lt; u dan p* = (R − d)/(u − d).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Jika payoff opsi pada kedua keadaan adalah V<sub>u</sub> dan V<sub>d</sub>, portofolio replikasi memenuhi ΔS<sub>0</sub>u + BR = V<sub>u</sub> dan ΔS<sub>0</sub>d + BR = V<sub>d</sub>. Prosedur: 1. Kurangkan kedua persamaan untuk memperoleh Δ = (V<sub>u</sub> − V<sub>d</sub>)/(S<sub>0</sub>(u − d)). 2. Substitusikan Δ ke salah satu persamaan untuk memperoleh B. 3. Dari persamaan replikasi saham, Δ = (uV<sub>u</sub> − dV<sub>d</sub>)/(S<sub>0}(u − d)) dan nilai portofolio kini sama dengan [p*V<sub>u</sub> + (1 − p*)V<sub>d</sub>]/R, dengan p* = (R − d)/(u − d). 4. Untuk pemajemukan kontinu, gunakan R = e<sup>rh</sup>.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Ambil S<sub>0</sub> = 100, u = 1,2, d = 0,8, r = 0,05, dan h = 1. Opsi beli memiliki payoff V<sub>u</sub> = 20 dan V<sub>d</sub> = 0. Faktor bebas risiko R = e<sup>0,05</sup> ≈ 1,051271; karena itu p* = (1,051271 − 0,8)/(1,2 − 0,8) ≈ 0,62818. Replikasi memberi Δ = 20/(120 − 80) = 0,5 dan B = (20 − 0,5 × 120)/1,051271 ≈ −38,049. Nilai opsi saat ini = 0,5 × 100 − 38,049 ≈ 11,951. Pemeriksaan dengan rumus peluang: [0,62818 × 20 + (1 − 0,62818) × 0]/1,051271 ≈ 11,951. <strong>Jawaban:</strong> p* ≈ 0,62818 dan nilai opsi ≈ 11,951. <strong>Latihan inti:</strong> Dengan S<sub>0</sub> = 50, u = 1,25, d = 0,9, r = 0,04 kontinu, dan h = 1, hitung p* hingga lima angka desimal.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini tidak membahas pohon multi-periode, strategi perdagangan lanjutan, atau paritas opsi. Pohon multi-periode dibahas dalam bab terkait di buku ini, sedangkan strategi serta paritas menjadi cakupan Buku 27 dan Buku 28; rumus Black–Scholes kontinu dibahas di Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Prasyaratnya ialah memahami pohon satu periode, payoff, dan replikasi dengan saham serta obligasi. Hasil penurunan ini menjadi dasar subbab B–E dan perluasan ke pohon multi-periode. Rujukan: [S1], [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan pertama ialah memakai r alih-alih e<sup>rh</sup> sebagai faktor pertumbuhan dalam pemajemukan kontinu; verifikasi dengan membandingkan faktor diskonto e<sup>−rh</sup>. Kesalahan kedua ialah menukar u dan d pada pembilang; pastikan p* memberi bobot kenaikan yang memenuhi p*u + (1 − p*)d = R.</p>

</details>

<details>
<summary><h3>B. Perbedaan peluang netral risiko p* dan peluang dunia nyata p</h3></summary>

<p><strong>Brief:</strong> Memisahkan peluang yang digunakan untuk menentukan harga tanpa arbitrase dari peluang statistik yang menggambarkan keyakinan atau estimasi dunia nyata.</p>

<h4>Tujuan</h4>
<p>Pembaca dapat menjelaskan perbedaan fungsi p* dan p serta menunjukkan bahwa keduanya tidak harus sama, meskipun mengacu pada keadaan naik yang sama.</p>

<h4>Poin bahasan</h4>
<p>p adalah peluang dunia nyata yang diperkirakan dari data atau digunakan dalam model statistik untuk menggambarkan kemungkinan keadaan pasar. Sebaliknya, p* adalah bobot penetapan harga yang membuat harga aset dapat dinyatakan sebagai nilai harapan payoff yang didiskontokan pada tingkat bebas risiko. Dalam model binomial tanpa arbitrase, p* ditentukan oleh u, d, dan R; perubahan perkiraan p tidak mengubah p* apabila parameter harga dan suku bunga tetap.</p>

<h4>Definisi &amp; notasi</h4>
<p>p ∈ [0, 1] menyatakan peluang dunia nyata atas keadaan naik, sedangkan 1 − p adalah peluang keadaan turun. p* = (R − d)/(u − d) menyatakan peluang netral risiko yang digunakan dalam rumus harga. Dengan payoff opsi V<sub>u</sub> dan V<sub>d</sub>, harga tanpa arbitrase adalah [p*V<sub>u</sub> + (1 − p*)V<sub>d</sub>]/R, bukan secara umum [pV<sub>u</sub> + (1 − p)V<sub>d</sub>]/R.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk membandingkan keduanya: 1. Tetapkan u, d, dan R, lalu hitung p* = (R − d)/(u − d). 2. Tetapkan p secara terpisah dari asumsi atau estimasi statistik. 3. Hitung nilai harapan payoff dengan kedua bobot untuk melihat perbedaannya. 4. Gunakan p* untuk harga tanpa arbitrase; gunakan p untuk analisis probabilitas dunia nyata, bukan menggantikannya begitu saja dalam rumus harga replikasi.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Gunakan S<sub>0</sub> = 100, u = 1,2, d = 0,8, R = e<sup>0,05</sup> ≈ 1,051271, dan opsi beli dengan payoff 20 saat naik serta 0 saat turun. Maka p* = (1,051271 − 0,8)/0,4 ≈ 0,62818, sehingga harga opsi = (0,62818 × 20)/1,051271 ≈ 11,951. Jika peluang dunia nyata diperkirakan p = 0,6, nilai harapan payoff menurut p adalah 0,6 × 20 = 12, tetapi nilai harapan payoff yang didiskontokan dengan p tersebut ialah 12/1,051271 ≈ 11,415; angka itu bukan harga replikasi dalam model ini. <strong>Jawaban:</strong> p* ≈ 0,62818, berbeda dari p = 0,6; harga tanpa arbitrase opsi ≈ 11,951. <strong>Latihan inti:</strong> Untuk u = 1,3, d = 0,85, R = 1,08, dan p = 0,7, hitung p* serta nyatakan apakah kedua peluang tersebut sama.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini tidak mengestimasi p dari data historis, membahas premi risiko, atau mengembangkan teori ukuran probabilitas secara formal. Pembahasan martingale menjadi milik cabang Probabilitas Buku 29; kalkulus stokastik kontinu menjadi milik jenjang lanjut.</p>

<h4>Keterkaitan</h4>
<p>Prasyaratnya ialah rumus replikasi dan p* pada subbab A. Perbedaan ini penting sebelum menggunakan ekspektasi netral risiko pada subbab D dan pohon multi-periode. Rujukan: [S1], [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menganggap p* sebagai ramalan bahwa saham akan naik atau menyamakan p* dengan p. Verifikasi fungsi masing-masing: p* harus memenuhi p*u + (1 − p*)d = R, sedangkan p ditentukan dari asumsi probabilistik dunia nyata.</p>

</details>

<details>
<summary><h3>C. Pembuktian syarat domain 0 &lt; p* &lt; 1 ekuivalen bebas arbitrase</h3></summary>

<p><strong>Brief:</strong> Membuktikan bahwa peluang netral risiko yang berada ketat di antara nol dan satu setara dengan posisi faktor pertumbuhan bebas risiko yang ketat di antara faktor turun dan naik.</p>

<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan ekuivalensi 0 &lt; p* &lt; 1 dan d &lt; R &lt; u serta menjelaskan kaitannya dengan bebas arbitrase dalam model binomial satu periode.</p>

<h4>Poin bahasan</h4>
<p>Dengan u &gt; d, penyebut u − d positif. Karena itu tanda dan batas p* = (R − d)/(u − d) sepenuhnya ditentukan oleh posisi R terhadap d dan u. Bila faktor bebas risiko terletak ketat di antara faktor turun dan naik, p* menjadi bobot positif yang jumlahnya dengan 1 − p* sama dengan satu. Jika batas ini gagal, saham dan rekening bebas risiko memungkinkan strategi yang memberi keuntungan tanpa risiko dengan biaya awal nol atau menghasilkan keuntungan pasti tanpa investasi bersih.</p>

<h4>Definisi &amp; notasi</h4>
<p>Asumsikan S<sub>0</sub> &gt; 0, u &gt; d &gt; 0, R &gt; 0, dan R = e<sup>rh</sup> untuk pemajemukan kontinu (atau faktor pertumbuhan bebas risiko yang sesuai untuk pemajemukan diskret). Bebas arbitrase dalam pohon satu periode saham–obligasi mensyaratkan d &lt; R &lt; u. Peluang p* didefinisikan sebagai (R − d)/(u − d).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Pembuktian: 1. Karena u − d &gt; 0, ketaksamaan p* &gt; 0 setara dengan R − d &gt; 0, yakni R &gt; d. 2. Ketaksamaan p* &lt; 1 setara dengan R − d &lt; u − d, yakni R &lt; u. 3. Jadi 0 &lt; p* &lt; 1 jika dan hanya jika d &lt; R &lt; u. 4. Jika R ≤ d, posisi yang membeli saham dan mendanainya dengan pinjaman bebas risiko memberi hasil terminal tidak negatif pada kedua keadaan dan positif pada setidaknya satu keadaan (dengan kasus batas diperiksa langsung). Jika R ≥ u, posisi kebalikannya, yakni menjual saham dan menempatkan hasilnya pada aset bebas risiko, memberikan arbitrase. Dengan demikian, ketaksamaan ketat adalah syarat tanpa arbitrase untuk model ini.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Ambil d = 0,9, u = 1,2, dan R = 1,05. Maka p* = (1,05 − 0,9)/(1,2 − 0,9) = 0,15/0,3 = 0,5, sehingga 0 &lt; p* &lt; 1 dan 0,9 &lt; 1,05 &lt; 1,2. Sebagai pemeriksaan kasus gagal, jika R = 1,25, maka p* = (1,25 − 0,9)/0,3 ≈ 1,1667, yang bukan peluang; karena R &gt; u, investasi bebas risiko mengungguli saham pada kedua keadaan dan posisi jual saham melawan penempatan bebas risiko menghasilkan arbitrase. <strong>Jawaban:</strong> Untuk R = 1,05, model memenuhi syarat tanpa arbitrase dengan p* = 0,5; untuk R = 1,25, syarat gagal dan terdapat arbitrase. <strong>Latihan inti:</strong> Dengan d = 0,92, u = 1,15, dan R = 1,10, hitung p* dan tentukan apakah model memenuhi syarat bebas arbitrase.</p>

<h4>Batas Cakupan</h4>
<p>Pembuktian dibatasi pada satu saham dan satu aset bebas risiko dalam pohon satu periode dengan u &gt; d. Model pasar yang lebih umum, kendala perdagangan, serta arbitrase pada instrumen lain tidak dibahas di sini; pohon multi-periode dibahas pada bagian terkait dalam buku ini.</p>

<h4>Keterkaitan</h4>
<p>Prasyaratnya ialah definisi u, d, R, dan p* pada subbab A. Syarat domain ini mendasari seluruh interpretasi peluang pada subbab B dan D serta penghitungan pada subbab E. Rujukan: [S1], [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah mengabaikan bahwa u − d harus positif saat mengalikan ketaksamaan. Periksa asumsi u &gt; d terlebih dahulu, lalu verifikasi hasil dengan substitusi p* dan pemeriksaan d &lt; R &lt; u.</p>

</details>

<details>
<summary><h3>D. Interpretasi ekspektasi harga saham tumbuh sebesar suku bunga r</h3></summary>

<p><strong>Brief:</strong> Menafsirkan p* sebagai bobot yang membuat ekspektasi harga saham pada ukuran netral risiko bertumbuh pada faktor bebas risiko, tanpa menyebutnya sebagai ramalan dunia nyata.</p>

<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan E*[S<sub>h</sub>] = S<sub>0</sub>R dan menyatakan laju pertumbuhannya untuk pemajemukan kontinu maupun faktor diskret.</p>

<h4>Poin bahasan</h4>
<p>Dalam pohon satu periode, ekspektasi harga terminal dengan bobot netral risiko adalah S<sub>0</sub>[p*u + (1 − p*)d]. Definisi p* memastikan besaran dalam kurung sama dengan R. Maka ekspektasi harga terminal ialah harga awal yang tumbuh menurut faktor bebas risiko. Ini merupakan sifat matematis ukuran penetapan harga, bukan pernyataan bahwa pertumbuhan harapan menurut peluang dunia nyata juga harus sebesar r.</p>

<h4>Definisi &amp; notasi</h4>
<p>E* menyatakan ekspektasi dengan bobot netral risiko p* dan 1 − p*. S<sub>h</sub> adalah harga saham pada akhir periode, yakni S<sub>0</sub>u atau S<sub>0</sub>d. Untuk pemajemukan kontinu R = e<sup>rh</sup>; karena itu E*[S<sub>h</sub>] = S<sub>0</sub>e<sup>rh</sup>. Untuk faktor diskret R, E*[S<sub>h</sub>] = S<sub>0</sub>R.</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Gunakan p* = (R − d)/(u − d). 2. Hitung p*u + (1 − p*)d = d + p*(u − d) = d + R − d = R. 3. Kalikan dengan S<sub>0</sub> untuk memperoleh E*[S<sub>h</sub>] = S<sub>0</sub>R. 4. Untuk pemajemukan kontinu, tulis hasilnya S<sub>0</sub>e<sup>rh</sup>; untuk pemajemukan diskret, gunakan faktor pertumbuhan yang ditetapkan.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Ambil S<sub>0</sub> = 100, u = 1,2, d = 0,8, dan r = 0,05 kontinu untuk h = 1. R = e<sup>0,05</sup> ≈ 1,051271 dan p* ≈ 0,62818. Maka E*[S<sub>1</sub>] = 0,62818 × 120 + (1 − 0,62818) × 80 ≈ 75,3816 + 29,7456 = 105,1272. Secara langsung, 100e<sup>0,05</sup> ≈ 105,1271; selisih kecil pada penjumlahan berasal dari pembulatan p*. <strong>Jawaban:</strong> E*[S<sub>1</sub>] = 100e<sup>0,05</sup> ≈ 105,1271. <strong>Latihan inti:</strong> Jika S<sub>0</sub> = 200 dan faktor bebas risiko satu periode R = 1,03, hitung E*[S<sub>h</sub>].</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini tidak membahas sifat martingale, yang menjadi milik cabang Probabilitas Buku 29, atau kalkulus stokastik kontinu, yang menjadi milik jenjang lanjut. Rumus Black–Scholes kontinu juga berada di Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Prasyaratnya ialah definisi p* dan syarat tanpa arbitrase pada subbab A dan C. Interpretasi ini membantu memahami penggunaan ekspektasi netral risiko pada opsi serta perbandingan faktor diskret dan kontinu pada subbab E. Rujukan: [S1], [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menyimpulkan bahwa harga saham pasti naik sebesar r atau bahwa ekspektasi dunia nyata harus sama dengan S<sub>0</sub>e<sup>rh</sup>. Verifikasi bahwa identitas tersebut memakai E*, bukan E berdasarkan peluang dunia nyata p.</p>

</details>

<details>
<summary><h3>E. Contoh perhitungan p* pada pemajemukan kontinu dan diskret</h3></summary>

<p><strong>Brief:</strong> Menerapkan rumus p* dengan faktor bebas risiko yang sesuai untuk pemajemukan kontinu dan diskret, serta membandingkan hasilnya tanpa mencampur konvensi suku bunga.</p>

<h4>Tujuan</h4>
<p>Pembaca dapat menghitung p* pada kedua konvensi pemajemukan dan memeriksa bahwa setiap hasil berada antara nol dan satu apabila model bebas arbitrase.</p>

<h4>Poin bahasan</h4>
<p>Rumus peluang tetap p* = (R − d)/(u − d), tetapi faktor R bergantung pada konvensi tingkat bunga dan panjang periode. Untuk suku bunga kontinu r selama h tahun, R = e<sup>rh</sup>. Untuk suku bunga efektif per periode i, R = 1 + i. Pemilihan faktor yang tidak sesuai dengan kutipan suku bunga akan menghasilkan peluang yang keliru, meskipun bentuk rumus p* tidak berubah.</p>

<h4>Definisi &amp; notasi</h4>
<p>r adalah suku bunga kontinu per tahun dan h adalah panjang periode dalam tahun; faktor pertumbuhannya R<sub>c</sub> = e<sup>rh</sup>. i adalah suku bunga efektif untuk periode yang sama; faktor diskretnya R<sub>d</sub> = 1 + i. Untuk kedua konvensi, u &gt; d &gt; 0 dan syarat tanpa arbitrase ialah d &lt; R &lt; u.</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Identifikasi apakah tingkat bunga diberikan sebagai kontinu atau efektif diskret. 2. Hitung R = e<sup>rh</sup> untuk kontinu, atau R = 1 + i untuk diskret. 3. Hitung p* = (R − d)/(u − d). 4. Periksa d &lt; R &lt; u dan 0 &lt; p* &lt; 1. 5. Jangan membandingkan hasil dari dua konvensi seolah-olah tingkat bunga numeriknya memiliki definisi yang sama.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Ambil u = 1,2 dan d = 0,8. Untuk pemajemukan kontinu dengan r = 0,05 dan h = 1, R<sub>c</sub> = e<sup>0,05</sup> ≈ 1,051271, sehingga p*<sub>c</sub> = (1,051271 − 0,8)/0,4 ≈ 0,62818. Untuk pemajemukan diskret dengan tingkat efektif satu periode i = 0,05, R<sub>d</sub> = 1 + 0,05 = 1,05, sehingga p*<sub>d</sub> = (1,05 − 0,8)/0,4 = 0,625. Keduanya berada di antara nol dan satu karena 0,8 &lt; R &lt; 1,2. <strong>Jawaban:</strong> p* kontinu ≈ 0,62818 dan p* diskret = 0,625. <strong>Latihan inti:</strong> Untuk u = 1,18, d = 0,88, r kontinu = 0,04, dan h = 0,5 tahun, hitung R dan p* hingga lima angka desimal.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini tidak membahas konversi umum antarberbagai konvensi suku bunga, penetapan harga Black–Scholes, atau kalkulus stokastik. Rumus Black–Scholes kontinu menjadi cakupan Buku 30, sedangkan kalkulus stokastik kontinu dibahas pada jenjang lanjut.</p>

<h4>Keterkaitan</h4>
<p>Prasyaratnya ialah rumus p* pada subbab A dan syarat domain pada subbab C. Hasil perhitungan dapat digunakan dalam pohon multi-periode di bagian terkait buku ini. Rujukan: [S1], [S3], [S4].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah memakai R = 1 + rh untuk suku bunga kontinu tanpa dasar atau mengabaikan panjang periode h. Verifikasi dengan menentukan konvensi terlebih dahulu, menghitung R, lalu memeriksa p*u + (1 − p*)d = R.</p>

</details>
</details>

<details>
<summary><h2>Bab 6: Harga opsi dengan nilai ekspektasi terdiskonto</h2></summary>

<p><strong>Catatan:</strong> Bab ini menunjukkan bahwa harga opsi dalam model binomial satu periode dapat dihitung sebagai ekspektasi payoff di bawah peluang netral risiko yang didiskontokan, dan hasilnya harus sama dengan biaya replikasi. Pembahasan dibatasi pada penetapan harga tanpa arbitrase; bab berikutnya dapat memperluas cara menghitung harga ke pohon multi-periode.</p>

<details>
<summary><h3>A. Rumus V_0 = e^{-rh} [p* V_u + (1 - p*) V_d]</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menghitung peluang netral risiko dan harga opsi dari payoff pada dua keadaan akhir. Pembaca juga dapat memeriksa apakah parameter pohon memenuhi syarat tanpa arbitrase.</p>

<h4>Poin bahasan</h4>
<p>Dalam pohon satu periode, aset dasar bernilai S_0 pada saat ini dan bergerak menjadi S_u atau S_d pada akhir periode h. Peluang netral risiko p* bukan perkiraan peluang kejadian pasar yang sesungguhnya; nilainya dipilih agar harga aset dasar konsisten dengan pertumbuhan bebas risiko. Harga opsi adalah ekspektasi payoff berdasarkan p* yang didiskontokan dengan suku bunga bebas risiko.</p>

<h4>Definisi &amp; notasi</h4>
<p>S_0 adalah harga aset dasar saat ini; S_u dan S_d adalah harga pada keadaan naik dan turun; V_u dan V_d adalah payoff opsi pada kedua keadaan tersebut; r adalah suku bunga bebas risiko kontinu per tahun; h adalah panjang periode dalam tahun; dan p* adalah peluang netral risiko untuk keadaan naik. Dengan u=S_u/S_0 dan d=S_d/S_0, model tanpa arbitrase mensyaratkan d&lt;e^{rh}&lt;u, sehingga 0&lt;p*&lt;1.</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung p*=(e^{rh}-d)/(u-d). 2. Tentukan payoff V_u dan V_d dari kontrak. 3. Hitung V_0=e^{-rh}[p*V_u+(1-p*)V_d]. 4. Periksa bahwa p* berada di antara 0 dan 1 dan bahwa payoff yang digunakan sesuai dengan harga aset pada keadaan masing-masing.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Ambil S_0=100, u=1,2, d=0,9, r=0,05, h=1, serta opsi dengan V_u=20 dan V_d=0. Maka e^{rh}=e^{0,05}=1,051271 dan p*=(1,051271−0,9)/(1,2−0,9)=0,504237. Harga opsi V_0=e^{-0,05}[0,504237×20+(1−0,504237)×0]=0,951229×10,08474=9,5929. <strong>Jawaban:</strong> p*=0,504237 dan V_0≈9,5929. <strong>Latihan inti:</strong> Untuk u=1,25, d=0,85, r=0,04, h=1, V_u=15, dan V_d=2, hitung p* dan V_0.</p>

<h4>Batas Cakupan</h4>
<p>Rumus ini dibahas untuk pohon satu periode dan tidak mengembangkan rekurensi pohon multi-periode. Rumus Black–Scholes kontinu termasuk Buku 30; martingale termasuk cabang Probabilitas Buku 29; kalkulus stokastik kontinu termasuk jenjang lanjut.</p>

<h4>Keterkaitan</h4>
<p>Prasyaratnya adalah nilai waktu uang, faktor diskonto, dan payoff kontrak. Rumus ini menjadi dasar subbab B untuk verifikasi melalui replikasi serta subbab D untuk opsi Eropa. Notasi dan penetapan harga binomial sejalan dengan [S1] dan [S2]; dasar nilai waktu uang dirujuk pada [S3] dan [S4].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan pertama ialah menafsirkan p* sebagai probabilitas empiris bahwa harga naik; p* adalah bobot penetapan harga yang ditentukan oleh syarat bebas arbitrase. Kesalahan kedua ialah mendiskontokan dengan e^{rh}; verifikasi dengan memastikan faktor diskonto yang digunakan adalah e^{-rh}.</p>

</details>

<details>
<summary><h3>B. Verifikasi ekuivalensi numerik terhadap metode replikasi</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat membangun portofolio yang mereplikasi payoff opsi pada keadaan naik dan turun, lalu menunjukkan secara numerik bahwa biaya portofolio tersebut sama dengan harga dari ekspektasi terdiskonto.</p>

<h4>Poin bahasan</h4>
<p>Portofolio replikasi terdiri atas Δ unit aset dasar dan B unit obligasi bebas risiko dengan nilai B saat ini. Kedua posisi dipilih agar nilai portofolio pada akhir periode sama dengan payoff opsi pada kedua keadaan. Karena payoff cocok di setiap keadaan, prinsip tanpa arbitrase mengharuskan harga awal portofolio sama dengan harga opsi.</p>

<h4>Definisi &amp; notasi</h4>
<p>Δ adalah jumlah unit aset dasar dalam portofolio; B adalah nilai obligasi saat ini, yang dapat negatif jika posisi obligasi merupakan pinjaman. Nilai portofolio pada akhir periode adalah ΔS_u+Be^{rh} pada keadaan naik dan ΔS_d+Be^{rh} pada keadaan turun. Untuk replikasi tepat, kedua nilai tersebut masing-masing sama dengan V_u dan V_d.</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Selesaikan Δ=(V_u−V_d)/(S_u−S_d). 2. Hitung B=e^{-rh}(V_d−ΔS_d). 3. Hitung biaya awal C_0=ΔS_0+B. 4. Bandingkan C_0 dengan e^{-rh}[p*V_u+(1−p*)V_d]; selisih yang hanya berasal dari pembulatan dapat diterima.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Gunakan S_0=100, S_u=120, S_d=90, r=0,05, h=1, V_u=20, dan V_d=0. Delta replikasi adalah Δ=(20−0)/(120−90)=2/3. Nilai obligasi saat ini B=e^{-0,05}[0−(2/3×90)]=−60e^{-0,05}=−57,0737. Biaya awal replikasi ialah C_0=(2/3×100)−57,0737=9,5929. Dari subbab A, p*=0,504237 dan harga ekspektasi terdiskonto adalah e^{-0,05}(0,504237×20)=9,5929. Pada akhir periode, nilai portofolio saat naik adalah (2/3×120)−60=20, sedangkan saat turun adalah (2/3×90)−60=0. <strong>Jawaban:</strong> Kedua metode menghasilkan harga sekitar 9,5929 dan mereplikasi payoff 20 serta 0. <strong>Latihan inti:</strong> Untuk S_0=50, S_u=60, S_d=45, r=0,02, h=1, V_u=10, dan V_d=0, hitung Δ, B, dan biaya awal replikasi.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini membahas replikasi statis pada pohon satu periode, bukan penyesuaian delta dari waktu ke waktu. Strategi derivatif yang lebih luas dan paritas put-call ditempatkan pada Buku 27 dan Buku 28; pohon multi-periode dibahas pada bagian yang sesuai dalam buku ini.</p>

<h4>Keterkaitan</h4>
<p>Prasyaratnya adalah persamaan payoff pada dua keadaan dan rumus p* di subbab A. Verifikasi ini menjadi dasar untuk membaca contoh opsi Eropa pada subbab D. Metode replikasi dan penetapan harga tanpa arbitrase dibahas dalam [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menggunakan B tanpa mengakui bahwa B negatif berarti meminjam, atau mengalikan B dengan faktor pertumbuhan yang salah. Verifikasi dengan menghitung kembali payoff pada kedua keadaan: keduanya harus sama persis dengan payoff opsi.</p>

</details>

<details>
<summary><h3>C. Pengaruh perubahan suku bunga bebas risiko terhadap p* dan harga</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menjelaskan dan menghitung perubahan p* ketika r berubah, dengan u, d, h, dan payoff tetap. Pembaca dapat membedakan dampak perubahan peluang netral risiko dari dampak pendiskontoan terhadap harga.</p>

<h4>Poin bahasan</h4>
<p>Dengan u dan d tetap, kenaikan r menaikkan e^{rh} dan karenanya menaikkan p*=(e^{rh}−d)/(u−d), selama syarat tanpa arbitrase tetap terpenuhi. Harga opsi juga dipengaruhi faktor diskonto e^{-rh}; karena itu, arah perubahan harga tidak dapat ditentukan hanya dengan melihat perubahan p*. Untuk payoff call dan put standar pada aset tanpa pendapatan, perubahan harga pada contoh sederhana dapat diperiksa dengan menghitung ulang seluruh rumus.</p>

<h4>Definisi &amp; notasi</h4>
<p>r adalah suku bunga bebas risiko kontinu per tahun, h adalah panjang periode, dan u serta d adalah faktor perubahan harga aset dasar yang dianggap tetap dalam perbandingan. Harga yang dibandingkan menggunakan payoff akhir yang sama. Syarat d&lt;e^{rh}&lt;u harus tetap berlaku untuk setiap nilai r yang diuji.</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Untuk setiap r, hitung p*(r)=(e^{rh}−d)/(u−d). 2. Hitung V_0(r)=e^{-rh}[p*(r)V_u+(1−p*(r))V_d]. 3. Bandingkan nilai p* dan V_0, bukan p* saja. 4. Pastikan p* tetap berada dalam (0,1); jika tidak, asumsi pohon yang dipakai tidak memenuhi syarat tanpa arbitrase untuk r tersebut.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Gunakan S_0=100, u=1,2, d=0,9, h=1, dan payoff call V_u=20 serta V_d=0. Pada r=0, p*=(1−0,9)/0,3=1/3 dan V_0=1×[(1/3)×20]=6,6667. Pada r=0,05, p*=(e^{0,05}−0,9)/0,3=0,504237 dan V_0=e^{-0,05}×0,504237×20≈9,5929. Dalam kedua kasus p* berada di antara 0 dan 1. <strong>Jawaban:</strong> Kenaikan r dari 0 menjadi 0,05 menaikkan p* dari 0,333333 menjadi 0,504237 dan, untuk payoff contoh ini, menaikkan harga dari 6,6667 menjadi sekitar 9,5929. <strong>Latihan inti:</strong> Dengan u=1,15, d=0,95, h=1, V_u=12, dan V_d=0, hitung p* serta harga untuk r=0 dan r=0,02, lalu bandingkan hasilnya.</p>

<h4>Batas Cakupan</h4>
<p>Analisis ini menahan u, d, dan payoff akhir tetap untuk mengisolasi pengaruh r pada model satu periode. Pembahasan model kontinu dan rumus Black–Scholes termasuk Buku 30; pembahasan strategi serta paritas secara khusus termasuk Buku 27 dan Buku 28.</p>

<h4>Keterkaitan</h4>
<p>Prasyaratnya adalah rumus harga pada subbab A dan syarat tanpa arbitrase. Hasilnya membantu pembaca menafsirkan harga call dan put pada subbab D serta memeriksa konsistensinya pada subbab E. Penggunaan suku bunga dan harga derivatif dalam model binomial dirujuk pada [S1] dan [S2], sedangkan nilai waktu uang dirujuk pada [S3] dan [S4].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menyimpulkan bahwa harga opsi pasti naik hanya karena p* naik. Periksa juga faktor e^{-rh} dan payoff pada setiap keadaan, lalu hitung harga lengkap untuk tiap suku bunga yang dibandingkan.</p>

</details>

<details>
<summary><h3>D. Contoh valuasi call dan put Eropa pada pohon satu periode</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menentukan payoff call dan put Eropa pada keadaan naik dan turun, kemudian menghitung harga masing-masing menggunakan peluang netral risiko. Pembaca dapat membedakan payoff jatuh tempo dari harga opsi saat ini.</p>

<h4>Poin bahasan</h4>
<p>Call Eropa dengan strike K membayar maksimum antara S_T−K dan nol pada jatuh tempo, sedangkan put Eropa membayar maksimum antara K−S_T dan nol. Pada pohon satu periode, payoff dihitung pada harga akhir di setiap keadaan, lalu dirata-ratakan menggunakan p* dan didiskontokan. Sebutan Eropa berarti opsi dieksekusi hanya pada jatuh tempo.</p>

<h4>Definisi &amp; notasi</h4>
<p>K adalah strike; S_T adalah harga aset dasar saat jatuh tempo T=h; payoff call adalah V_T^C=max(S_T−K,0); dan payoff put adalah V_T^P=max(K−S_T,0). Parameter lainnya mengikuti notasi subbab A. Perhitungan mengasumsikan opsi Eropa dan pohon tanpa arbitrase dengan d&lt;e^{rh}&lt;u.</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Tentukan S_u=S_0u dan S_d=S_0d. 2. Hitung V_u dan V_d secara terpisah untuk call atau put menggunakan fungsi maksimum. 3. Hitung p*=(e^{rh}−d)/(u−d). 4. Gunakan V_0=e^{-rh}[p*V_u+(1−p*)V_d].</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Ambil S_0=100, u=1,2, d=0,9, K=100, r=0,05, dan h=1. Harga akhir adalah S_u=120 dan S_d=90. Untuk call, payoff naik adalah max(120−100,0)=20 dan payoff turun adalah max(90−100,0)=0; dengan p*=0,504237, harga call adalah e^{-0,05}[0,504237×20+0,495763×0]≈9,5929. Untuk put, payoff naik adalah max(100−120,0)=0 dan payoff turun adalah max(100−90,0)=10; harga put adalah e^{-0,05}[0,504237×0+0,495763×10]≈4,7158. <strong>Jawaban:</strong> Harga call Eropa sekitar 9,5929 dan harga put Eropa sekitar 4,7158. <strong>Latihan inti:</strong> Untuk S_0=80, u=1,25, d=0,875, K=85, r=0,04, dan h=1, hitung harga call dan put Eropa menggunakan pohon tersebut.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini hanya menilai opsi Eropa pada satu periode. Pemeriksaan eksekusi dini untuk opsi Amerika termasuk cakupan buku ini tetapi tidak menggantikan analisis pada contoh Eropa; rumus Black–Scholes kontinu termasuk Buku 30, sedangkan paritas sebagai pembahasan strategi termasuk Buku 27 dan Buku 28.</p>

<h4>Keterkaitan</h4>
<p>Prasyaratnya adalah payoff call dan put serta rumus peluang netral risiko dari subbab A. Hasil numerik menjadi masukan untuk pengecekan konsistensi pada subbab E. Valuasi opsi binomial dibahas dalam [S1] dan [S2]; dasar faktor diskonto dan nilai waktu uang didukung oleh [S3] dan [S4].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah memakai payoff call untuk put, atau memasukkan harga saat ini S_0 alih-alih harga akhir S_u dan S_d. Verifikasi bahwa payoff call dan put tidak negatif dan dihitung terpisah pada kedua keadaan.</p>

</details>

<details>
<summary><h3>E. Pengecekan hasil menggunakan paritas put-call</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menggunakan hubungan paritas put-call sebagai pemeriksaan numerik terhadap harga call dan put Eropa yang dihitung pada pohon satu periode. Pembaca dapat mengidentifikasi selisih yang menunjukkan kesalahan hitung atau penggunaan parameter yang tidak konsisten.</p>

<h4>Poin bahasan</h4>
<p>Untuk opsi Eropa dengan strike dan jatuh tempo sama pada aset dasar tanpa pendapatan, hubungan paritas adalah C_0−P_0=S_0−Ke^{-rh}. Pada pohon satu periode, persamaan ini menyediakan pemeriksaan silang bagi harga yang dihitung secara terpisah. Di sini paritas digunakan hanya sebagai alat verifikasi; pembahasan strategi dan paritas secara lebih luas berada di Buku 27 dan Buku 28.</p>

<h4>Definisi &amp; notasi</h4>
<p>C_0 adalah harga call Eropa saat ini, P_0 adalah harga put Eropa saat ini, S_0 adalah harga aset dasar, K adalah strike, r adalah suku bunga bebas risiko kontinu, dan h adalah waktu hingga jatuh tempo dalam tahun. Pemeriksaan ini mensyaratkan call dan put memiliki strike serta jatuh tempo yang sama dan aset dasar tidak memberikan pendapatan selama periode tersebut.</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Ambil C_0 dan P_0 dari valuasi binomial. 2. Hitung selisih C_0−P_0. 3. Hitung nilai pembanding S_0−Ke^{-rh}. 4. Pastikan kedua hasil sama, dengan toleransi kecil untuk pembulatan. 5. Jika tidak sama, periksa payoff, p*, faktor diskonto, dan kesamaan strike serta jatuh tempo.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Gunakan harga dari subbab D: S_0=100, K=100, r=0,05, h=1, C_0≈9,5929, dan P_0≈4,7158. Selisih harga opsi adalah C_0−P_0≈9,5929−4,7158=4,8771. Sisi pembanding adalah S_0−Ke^{-rh}=100−100e^{-0,05}=100−95,1229=4,8771. Kedua sisi sama hingga pembulatan. <strong>Jawaban:</strong> Pemeriksaan konsisten: C_0−P_0≈S_0−Ke^{-rh}≈4,8771. <strong>Latihan inti:</strong> Untuk S_0=60, K=60, r=0,03, dan h=1, harga call hasil valuasi adalah 5,20 dan harga put 3,43. Hitung kedua sisi paritas dan tentukan apakah hasilnya konsisten hingga pembulatan dua desimal.</p>

<h4>Batas Cakupan</h4>
<p>Paritas pada subbab ini hanya dipakai sebagai pemeriksaan harga opsi Eropa dengan strike dan jatuh tempo sama pada aset tanpa pendapatan. Penjelasan strategi serta paritas secara lengkap ditempatkan pada Buku 27 dan Buku 28; opsi Amerika dibedakan melalui pemeriksaan eksekusi dini, bukan dengan menerapkan pemeriksaan Eropa ini tanpa penyesuaian.</p>

<h4>Keterkaitan</h4>
<p>Prasyaratnya adalah harga call dan put Eropa dari subbab D serta faktor diskonto dari subbab A. Pemeriksaan ini melengkapi verifikasi numerik metode replikasi pada subbab B. Perlakuan opsi dan paritas sebagai pemeriksaan harga dirujuk pada [S1] dan [S2]; nilai waktu uang untuk diskonto dirujuk pada [S3] dan [S4].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah membandingkan opsi dengan strike atau jatuh tempo berbeda, atau menggunakan Ke^{rh} sebagai nilai kini strike. Verifikasi dengan menghitung nilai kini strike sebagai Ke^{-rh} dan memastikan syarat opsi Eropa serta asumsi aset tanpa pendapatan terpenuhi.</p>

</details>

</details>

<details>
<summary><h2>Bab 7: Pohon binomial multi-periode dan rekombinasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membangun pohon harga saham untuk beberapa periode dan menjelaskan bagaimana rekombinasi membuat perhitungan lebih efisien. Fokusnya adalah struktur pohon dan pengindeksan waktu; penetapan harga opsi dengan pohon dibahas dalam bab terkait.</p>

<details>
<summary><h3>A. Syarat rekombinasi node u*d = d*u untuk efisiensi hitung</h3></summary>

<p><strong>Brief:</strong> Menjelaskan syarat agar urutan kenaikan lalu penurunan menghasilkan harga yang sama dengan urutan penurunan lalu kenaikan.</p>

<h4>Tujuan</h4>
<p>Pembaca dapat memeriksa apakah pohon binomial memenuhi syarat rekombinasi dan menghitung harga saham setelah satu kenaikan serta satu penurunan dalam kedua urutan.</p>

<h4>Poin bahasan</h4>
<p>Misalkan setiap langkah mengalikan harga saham dengan faktor naik u atau faktor turun d. Setelah dua langkah, urutan naik-lalu-turun menghasilkan S<sub>0</sub>ud, sedangkan turun-lalu-naik menghasilkan S<sub>0</sub>du. Karena perkalian bilangan real bersifat komutatif, kedua harga sama. Syarat ini membuat kedua jalur bertemu di satu node, sehingga pohon dapat disimpan dan dihitung dengan lebih hemat.</p>

<h4>Definisi &amp; notasi</h4>
<p>S<sub>0</sub> adalah harga saham awal, u adalah faktor kenaikan per langkah, dan d adalah faktor penurunan per langkah. Untuk pohon binomial biasa, u dan d merupakan bilangan positif dengan u &gt; d &gt; 0. Syarat rekombinasi setelah dua langkah adalah ud = du; syarat ini terpenuhi jika u dan d tetap dan faktor diterapkan secara perkalian.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Harga setelah dua langkah adalah S<sub>0</sub>ud untuk jalur naik-turun dan S<sub>0</sub>du untuk jalur turun-naik. Prosedur pemeriksaan: 1. Catat faktor untuk setiap langkah. 2. Kalikan faktor sesuai urutan masing-masing jalur. 3. Bandingkan hasilnya; jika faktor per langkah tetap, hasil kedua jalur sama. 4. Catat satu node gabungan, bukan dua node terpisah.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Ambil S<sub>0</sub> = 100, u = 1,2, dan d = 0,8. Jalur naik-turun memberi 100 × 1,2 × 0,8 = 96. Jalur turun-naik memberi 100 × 0,8 × 1,2 = 96. Kedua jalur bertemu pada harga yang sama. <strong>Jawaban:</strong> Harga node gabungan setelah dua langkah adalah 96. <strong>Latihan inti:</strong> Untuk S<sub>0</sub> = 80, u = 1,25, dan d = 0,80, hitung harga setelah jalur naik-turun dan turun-naik, lalu tentukan apakah keduanya berekombinasi.</p>

<h4>Batas Cakupan</h4>
<p>Bagian ini tidak membahas penentuan parameter u dan d dari volatilitas, penetapan harga opsi, atau strategi perdagangan. Penetapan harga derivatif dibahas dalam cakupan buku ini pada bagian terkait; strategi serta paritas menjadi milik Buku 27 dan Buku 28, sedangkan model Black–Scholes kontinu menjadi milik Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Prasyaratnya adalah pemahaman perkalian faktor pertumbuhan pada satu langkah. Syarat ini digunakan pada subbab B dan C untuk menghitung jumlah node serta harga tiap node. Rujukan: [S1], [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum adalah menganggap dua jalur berbeda selalu menghasilkan dua harga berbeda. Verifikasi dengan mengalikan faktor pada setiap jalur; bila faktor tetap, ud = du. Kesalahan lain adalah mengabaikan asumsi bahwa faktor langkahnya tetap, padahal perubahan faktor antarwaktu dapat mengubah struktur pohon.</p>

</details>

<details>
<summary><h3>B. Pertumbuhan jumlah node pada pohon rekombinan versus tidak</h3></summary>

<p><strong>Brief:</strong> Membandingkan banyaknya node yang perlu dihitung pada pohon rekombinan dan pohon yang tidak berekombinasi.</p>

<h4>Tujuan</h4>
<p>Pembaca dapat menghitung jumlah node pada setiap waktu dan jumlah node keseluruhan untuk pohon rekombinan maupun pohon tanpa rekombinasi hingga n periode.</p>

<h4>Poin bahasan</h4>
<p>Pada pohon rekombinan dengan faktor u dan d tetap, harga pada waktu n hanya bergantung pada banyaknya kenaikan, bukan urutannya. Karena jumlah kenaikan dapat bernilai 0 sampai n, terdapat n + 1 node pada waktu tersebut. Pada pohon yang tidak berekombinasi, tiap urutan naik-turun tetap menjadi jalur tersendiri: jumlah jalur setelah n periode adalah 2<sup>n</sup>. Perbedaan ini menjelaskan mengapa rekombinasi sangat mengurangi beban komputasi.</p>

<h4>Definisi &amp; notasi</h4>
<p>n adalah jumlah periode, t adalah indeks waktu dengan 0 ≤ t ≤ n, dan j adalah jumlah langkah naik hingga waktu t dengan 0 ≤ j ≤ t. Pohon rekombinan memiliki t + 1 node pada waktu t. Pohon tanpa rekombinasi memiliki 2<sup>t</sup> jalur atau node pada waktu t apabila setiap urutan jalur dipertahankan terpisah.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk pohon rekombinan, jumlah node keseluruhan dari waktu 0 sampai n adalah Σ<sub>t=0</sub><sup>n</sup>(t + 1) = (n + 1)(n + 2)/2. Untuk pohon tanpa rekombinasi, jumlah node keseluruhan berdasarkan jalur pada tiap waktu adalah Σ<sub>t=0</sub><sup>n</sup>2<sup>t</sup> = 2<sup>n+1</sup> − 1. Prosedur: 1. Tetapkan n. 2. Hitung node pada tiap waktu. 3. Jumlahkan untuk memperoleh total node. 4. Pastikan apakah jalur yang bertemu digabung atau tetap dicatat terpisah.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Untuk n = 3, pohon rekombinan memiliki 1 node pada t = 0, 2 pada t = 1, 3 pada t = 2, dan 4 pada t = 3; totalnya 1 + 2 + 3 + 4 = 10, sesuai (3 + 1)(3 + 2)/2 = 10. Pohon tanpa rekombinasi memiliki 1, 2, 4, dan 8 node pada tiap waktu; totalnya 1 + 2 + 4 + 8 = 15, sesuai 2<sup>4</sup> − 1 = 15. <strong>Jawaban:</strong> Pada waktu terminal terdapat 4 node rekombinan dibandingkan 8 jalur pada pohon tanpa rekombinasi; total node yang dicatat masing-masing 10 dan 15. <strong>Latihan inti:</strong> Untuk n = 4, hitung jumlah node terminal dan total node pada kedua jenis pohon.</p>

<h4>Batas Cakupan</h4>
<p>Bagian ini tidak membahas kompleksitas algoritme secara umum atau optimasi implementasi perangkat lunak. Pembahasan tetap terbatas pada penghitungan struktur pohon binomial; penilaian opsi menggunakan pohon dibahas pada materi penetapan harga yang relevan.</p>

<h4>Keterkaitan</h4>
<p>Prasyaratnya adalah syarat rekombinasi pada subbab A. Hasil penghitungan digunakan untuk memahami indeks node pada subbab C dan pohon contoh pada subbab E. Rujukan: [S1], [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum adalah menyamakan jumlah jalur dengan jumlah node harga pada pohon rekombinan. Periksa apakah jalur dengan jumlah kenaikan yang sama telah digabung; pada waktu t, pohon rekombinan memiliki t + 1 node, bukan 2<sup>t</sup>.</p>

</details>

<details>
<summary><h3>C. Menghitung harga saham pada node (n, j) = S_0 u^j d^{n-j}</h3></summary>

<p><strong>Brief:</strong> Menurunkan dan menggunakan rumus harga pada node berdasarkan jumlah kenaikan dan penurunan hingga waktu tertentu.</p>

<h4>Tujuan</h4>
<p>Pembaca dapat menentukan harga saham pada node (n, j) dengan memasukkan harga awal, faktor naik, faktor turun, dan jumlah langkah naik secara tepat.</p>

<h4>Poin bahasan</h4>
<p>Setelah n langkah, jika j di antaranya merupakan langkah naik, maka n − j merupakan langkah turun. Perkalian faktor menghasilkan harga S<sub>0</sub>u<sup>j</sup>d<sup>n−j</sup>. Pada pohon rekombinan, semua urutan dengan jumlah langkah naik yang sama menghasilkan harga yang sama; karena itu indeks j cukup untuk mengidentifikasi node pada waktu n.</p>

<h4>Definisi &amp; notasi</h4>
<p>Node (n, j) menyatakan keadaan setelah n langkah dengan tepat j langkah naik. Domain indeksnya adalah bilangan bulat 0 ≤ j ≤ n. S<sub>n,j</sub> adalah harga saham pada node tersebut; S<sub>0</sub> &gt; 0, u &gt; 0, dan d &gt; 0.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Rumus harga node: S<sub>n,j</sub> = S<sub>0</sub>u<sup>j</sup>d<sup>n−j</sup>. Prosedur: 1. Tentukan n dan j. 2. Hitung jumlah langkah turun, yaitu n − j. 3. Hitung u<sup>j</sup> dan d<sup>n−j</sup>. 4. Kalikan keduanya dengan S<sub>0</sub>. 5. Periksa j berada dalam rentang 0 sampai n.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Ambil S<sub>0</sub> = 100, u = 1,2, d = 0,8, n = 3, dan j = 2. Jumlah langkah turun adalah 3 − 2 = 1. Maka S<sub>3,2</sub> = 100 × 1,2<sup>2</sup> × 0,8 = 100 × 1,44 × 0,8 = 115,2. <strong>Jawaban:</strong> Harga saham pada node (3, 2) adalah 115,2. <strong>Latihan inti:</strong> Dengan S<sub>0</sub> = 50, u = 1,1, d = 0,9, hitung harga pada node (4, 1).</p>

<h4>Batas Cakupan</h4>
<p>Bagian ini tidak membahas nilai opsi pada node, peluang netral risiko, maupun replikasi portofolio; topik-topik tersebut berada pada pembahasan penetapan harga derivatif yang sesuai dalam buku ini. Model Black–Scholes kontinu menjadi milik Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Prasyaratnya adalah faktor naik-turun dan rekombinasi pada subbab A serta pemahaman jumlah node pada subbab B. Rumus ini digunakan langsung untuk menyusun pohon lengkap pada subbab E. Rujukan: [S1], [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum adalah menggunakan j sebagai jumlah langkah turun. Pastikan pangkat u adalah j dan pangkat d adalah n − j; jumlah kedua pangkat harus sama dengan n. Kesalahan lain adalah memakai j di luar rentang 0 ≤ j ≤ n.</p>

</details>

<details>
<summary><h3>D. Pengindeksan langkah waktu h = T / N</h3></summary>

<p><strong>Brief:</strong> Menetapkan panjang setiap langkah waktu dan menghubungkan indeks periode dengan waktu kalender model.</p>

<h4>Tujuan</h4>
<p>Pembaca dapat menghitung panjang langkah h dari horizon T dan jumlah periode N, lalu menentukan waktu yang bersesuaian dengan indeks langkah n.</p>

<h4>Poin bahasan</h4>
<p>Pohon binomial multi-periode membagi horizon waktu T menjadi N interval yang sama panjang. Panjang satu interval adalah h = T/N, sehingga waktu pada langkah n adalah t<sub>n</sub> = nh. Pengindeksan yang konsisten penting agar harga pada node dan waktu jatuh tempo tidak tertukar, terutama ketika pohon dipakai dalam model penetapan harga.</p>

<h4>Definisi &amp; notasi</h4>
<p>T adalah horizon waktu positif, N adalah jumlah langkah bulat positif, dan h adalah panjang setiap langkah waktu. Indeks n adalah bilangan bulat dari 0 sampai N; waktu pada indeks tersebut adalah t<sub>n</sub> = nh = nT/N.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Rumus langkah waktu: h = T/N. Waktu pada langkah ke-n: t<sub>n</sub> = nh. Prosedur: 1. Nyatakan T dan N dalam satuan waktu yang konsisten. 2. Bagi T dengan N untuk memperoleh h. 3. Kalikan h dengan indeks n untuk memperoleh t<sub>n</sub>. 4. Periksa bahwa t<sub>0</sub> = 0 dan t<sub>N</sub> = T.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Misalkan T = 1 tahun dan N = 4. Maka h = 1/4 = 0,25 tahun. Waktu pada langkah ke-3 adalah t<sub>3</sub> = 3 × 0,25 = 0,75 tahun, sedangkan t<sub>4</sub> = 4 × 0,25 = 1 tahun. <strong>Jawaban:</strong> Panjang tiap langkah adalah 0,25 tahun; langkah ke-3 terjadi pada 0,75 tahun dan langkah terakhir tepat pada T = 1 tahun. <strong>Latihan inti:</strong> Jika T = 18 bulan dan N = 6, hitung h dalam bulan serta waktu pada langkah ke-4.</p>

<h4>Batas Cakupan</h4>
<p>Bagian ini tidak membahas konversi parameter model dari volatilitas kontinu atau limit menuju model kontinu. Model Black–Scholes kontinu menjadi milik Buku 30, sedangkan kalkulus stokastik kontinu merupakan materi jenjang lanjut.</p>

<h4>Keterkaitan</h4>
<p>Prasyaratnya adalah pemahaman horizon waktu dan pembagian interval. Pengindeksan ini dipakai bersama rumus node pada subbab C dan dalam pembangunan pohon pada subbab E. Rujukan: [S1], [S2], [S4].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum adalah menganggap N sebagai jumlah tanggal termasuk tanggal awal, sehingga jumlah interval menjadi keliru. Periksa bahwa terdapat N interval, indeks berjalan dari 0 hingga N, dan t<sub>N</sub> sama dengan T. Kesalahan lain adalah mencampur satuan tahun dan bulan tanpa konversi.</p>

</details>

<details>
<summary><h3>E. Contoh pembangunan pohon dua dan tiga periode lengkap</h3></summary>

<p><strong>Brief:</strong> Menggabungkan syarat rekombinasi, rumus harga node, dan indeks waktu untuk menyusun pohon dua serta tiga periode.</p>

<h4>Tujuan</h4>
<p>Pembaca dapat menyusun seluruh tingkat pohon harga saham untuk dua dan tiga periode serta memeriksa konsistensi node rekombinan dan waktu jatuh tempo.</p>

<h4>Poin bahasan</h4>
<p>Pembangunan pohon dimulai dari S<sub>0</sub>, lalu setiap node memiliki cabang naik dengan faktor u dan cabang turun dengan faktor d. Dengan faktor tetap, node dengan jumlah kenaikan yang sama berekombinasi. Pada dua periode, tingkat terminal memiliki tiga node; pada tiga periode, tingkat terminal memiliki empat node. Setiap harga dapat diverifikasi menggunakan rumus node, bukan hanya dengan menelusuri cabang secara terpisah.</p>

<h4>Definisi &amp; notasi</h4>
<p>Gunakan S<sub>0</sub> = 100, u = 1,1, d = 0,9, dan interval waktu h yang tetap. Pada tingkat n, node j memiliki harga S<sub>n,j</sub> = 100(1,1)<sup>j</sup>(0,9)<sup>n−j</sup>, dengan 0 ≤ j ≤ n. Notasi S<sub>n,j</sub> merujuk pada harga, bukan nilai opsi.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk membangun pohon: 1. Tetapkan S<sub>0</sub>, u, d, dan jumlah periode. 2. Hitung setiap harga tingkat pertama dengan mengalikan S<sub>0</sub> masing-masing dengan u dan d. 3. Pada setiap tingkat berikutnya, hitung harga menurut jumlah kenaikan j atau kalikan cabang dari node sebelumnya. 4. Gabungkan node yang memiliki j sama. 5. Verifikasi nilai dengan S<sub>n,j</sub> = S<sub>0</sub>u<sup>j</sup>d<sup>n−j</sup>.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Dengan S<sub>0</sub> = 100, u = 1,1, dan d = 0,9, tingkat awal adalah 100. Untuk dua periode: tingkat 1 adalah 110 dan 90; tingkat 2 adalah 100 × 1,1<sup>2</sup> = 121, 100 × 1,1 × 0,9 = 99, dan 100 × 0,9<sup>2</sup> = 81. Node tengah bernilai 99 karena jalur naik-turun dan turun-naik sama-sama menghasilkan 100 × 1,1 × 0,9. Untuk tiga periode, tingkat 1 tetap 110 dan 90; tingkat 2 adalah 121, 99, 81; tingkat 3 adalah 100 × 1,1<sup>3</sup> = 133,1, 100 × 1,1<sup>2</sup> × 0,9 = 108,9, 100 × 1,1 × 0,9<sup>2</sup> = 89,1, dan 100 × 0,9<sup>3</sup> = 72,9. <strong>Jawaban:</strong> Pohon dua periode memiliki tingkat terminal 121, 99, dan 81; pohon tiga periode memiliki tingkat terminal 133,1, 108,9, 89,1, dan 72,9. <strong>Latihan inti:</strong> Bangun pohon dua periode dengan S<sub>0</sub> = 200, u = 1,2, dan d = 0,85; tuliskan harga di setiap tingkat dan tunjukkan node tengah yang berekombinasi.</p>

<h4>Batas Cakupan</h4>
<p>Contoh ini hanya membangun pohon harga saham, bukan menghitung nilai opsi atau menentukan keputusan pelaksanaan. Opsi Eropa dan Amerika serta pemeriksaan eksekusi dini termasuk cakupan buku ini pada pembahasan terkait. Strategi dan paritas menjadi milik Buku 27 dan Buku 28; rumus Black–Scholes kontinu menjadi milik Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Prasyaratnya adalah syarat rekombinasi pada subbab A, penghitungan node pada subbab B, rumus harga node pada subbab C, dan pengindeksan waktu pada subbab D. Pohon yang dibangun dapat menjadi masukan bagi pembahasan penetapan harga tanpa arbitrase dan opsi binomial. Rujukan: [S1], [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum adalah memberi harga berbeda pada node tengah tingkat kedua, meskipun satu node berasal dari urutan naik-turun dan satu lagi dari turun-naik. Verifikasi keduanya dengan perkalian faktor atau rumus S<sub>n,j</sub>. Kesalahan lain adalah menganggap banyak node terminal sama dengan banyak jalur; pada pohon rekombinan tiga periode terdapat empat harga terminal, meskipun ada delapan urutan jalur.</p>

</details>
</details>

<details>
<summary><h2>Bab 8: Induksi mundur (backward induction) dua periode</h2></summary>

<p><strong>Catatan:</strong> Bab ini menunjukkan cara menentukan harga opsi dua periode dengan menghitung payoff terminal, lalu bergerak mundur melalui pohon saham dan menyesuaikan replikasi pada setiap node. Pembahasan dibatasi pada model binomial diskret; hasilnya menjadi landasan untuk membandingkan volatilitas dalam pohon binomial, tanpa memasuki model kontinu.</p>

<details>
<summary><h3>A. Langkah menghitung payoff seluruh node terminal</h3></summary>

<p><strong>Brief:</strong> Susun harga saham pada akhir periode kedua dan hitung payoff opsi pada setiap node terminal sebelum melakukan valuasi mundur.</p>

<h4>Tujuan</h4>
<p>Pembaca dapat menghitung harga saham di tiga node terminal pohon dua periode dan menentukan payoff call atau put Eropa pada masing-masing node.</p>

<h4>Poin bahasan</h4>
<p>Setiap gerak naik mengalikan harga saham dengan faktor u dan setiap gerak turun dengan faktor d. Karena urutan naik-turun menghasilkan harga terminal yang sama dengan urutan turun-naik dalam pohon binomial standar, hanya ada tiga harga terminal: S₀u², S₀ud, dan S₀d². Payoff ditentukan oleh harga terminal dan harga pelaksanaan, bukan oleh jalur yang ditempuh untuk mencapainya.</p>

<h4>Definisi &amp; notasi</h4>
<p>S₀ adalah harga saham awal, u faktor kenaikan per periode, d faktor penurunan per periode, dan K harga pelaksanaan. Syarat pohon tanpa arbitrase yang akan digunakan dalam bab ini adalah 0 &lt; d &lt; 1 + r &lt; u, dengan r suku bunga bebas risiko per periode. Payoff call Eropa adalah max(S<sub>T</sub> − K, 0), sedangkan payoff put Eropa adalah max(K − S<sub>T</sub>, 0).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung node terminal: S<sub>uu</sub> = S₀u², S<sub>ud</sub> = S₀ud, dan S<sub>dd</sub> = S₀d². 2. Untuk call, hitung C<sub>j</sub> = max(S<sub>j</sub> − K, 0) pada setiap node j; untuk put, hitung P<sub>j</sub> = max(K − S<sub>j</sub>, 0). 3. Periksa bahwa payoff tidak negatif dan bahwa S<sub>ud</sub> sama untuk kedua jalur campuran.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Ambil S₀ = 100, u = 1,2, d = 0,8, dan K = 100. Harga terminalnya adalah S<sub>uu</sub> = 100 × 1,2² = 144, S<sub>ud</sub> = 100 × 1,2 × 0,8 = 96, dan S<sub>dd</sub> = 100 × 0,8² = 64. Payoff call masing-masing adalah max(144 − 100, 0) = 44, max(96 − 100, 0) = 0, dan max(64 − 100, 0) = 0. <strong>Jawaban:</strong> harga terminal adalah 144, 96, dan 64; payoff call adalah 44, 0, dan 0. <strong>Latihan inti:</strong> Dengan S₀ = 80, u = 1,25, d = 0,8, dan K = 80, hitung ketiga harga terminal dan payoff call.</p>

<h4>Batas Cakupan</h4>
<p>Bagian ini tidak membahas strategi perdagangan umum maupun paritas put-call; strategi dibahas dalam Buku 27 dan Buku 28. Rumus Black–Scholes kontinu termasuk Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Bagian ini menggunakan pengertian payoff opsi dan struktur pohon binomial satu periode. Hasil payoff menjadi masukan langsung untuk valuasi node antara pada Subbab B; rujukan model opsi binomial terdapat pada [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering terjadi ialah memberi payoff positif pada call ketika S<sub>T</sub> &lt; K atau menghitung node campuran sebagai dua harga berbeda. Verifikasi dengan fungsi max dan periksa bahwa ud = du.</p>

</details>

<details>
<summary><h3>B. Valuasi node antara secara berurutan dari kanan ke kiri</h3></summary>

<p><strong>Brief:</strong> Gunakan payoff terminal sebagai kondisi akhir, lalu valuasi node sebelumnya dengan peluang netral risiko dan faktor diskonto satu periode.</p>

<h4>Tujuan</h4>
<p>Pembaca dapat menghitung nilai opsi pada node naik dan turun periode pertama, kemudian memperoleh nilai opsi saat ini dengan induksi mundur.</p>

<h4>Poin bahasan</h4>
<p>Nilai opsi pada suatu node adalah nilai kini dari nilai opsi pada node-node anaknya, dengan pembobotan peluang netral risiko. Perhitungan dimulai dari ujung kanan pohon karena nilai terminal sudah diketahui, kemudian bergerak satu periode ke kiri. Ini merupakan prosedur penetapan harga tanpa arbitrase, bukan klaim bahwa peluang netral risiko adalah peluang aktual.</p>

<h4>Definisi &amp; notasi</h4>
<p>R = 1 + r adalah faktor pertumbuhan bebas risiko per periode dan q = (R − d)/(u − d) adalah peluang netral risiko. Dengan 0 &lt; d &lt; R &lt; u, berlaku 0 &lt; q &lt; 1. V<sub>t,j</sub> menyatakan nilai opsi pada node j dalam periode t; nilai pada node terminal adalah payoff.</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung q = (1 + r − d)/(u − d). 2. Pada setiap node periode pertama, hitung V = [qV<sub>naik</sub> + (1 − q)V<sub>turun</sub>]/(1 + r). 3. Terapkan rumus yang sama pada node awal menggunakan dua nilai periode pertama. 4. Pastikan diskonto dilakukan satu kali untuk setiap langkah mundur.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Gunakan pohon pada Subbab A dan r = 0,05. Maka q = (1,05 − 0,8)/(1,2 − 0,8) = 0,625. Nilai call pada node naik adalah [0,625 × 44 + 0,375 × 0]/1,05 = 26,190476; pada node turun nilainya [0,625 × 0 + 0,375 × 0]/1,05 = 0. Nilai awal adalah [0,625 × 26,190476 + 0,375 × 0]/1,05 = 15,589569. <strong>Jawaban:</strong> nilai call awal sekitar 15,5896, dengan nilai node naik sekitar 26,1905 dan node turun 0. <strong>Latihan inti:</strong> Untuk S₀ = 100, u = 1,2, d = 0,8, r = 0,05, dan K = 110, hitung nilai call dua periode dengan induksi mundur.</p>

<h4>Batas Cakupan</h4>
<p>Bagian ini tidak mengembangkan kerangka martingale; martingale menjadi milik cabang Probabilitas Buku 29. Kalkulus stokastik kontinu dibahas pada jenjang lanjut, sedangkan Black–Scholes kontinu termasuk Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Prasyaratnya adalah payoff terminal pada Subbab A serta faktor diskonto. Nilai node yang diperoleh dipakai untuk menghitung delta ulang pada Subbab C; prosedur pohon dan penetapan harga binomial dirujuk dalam [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Menggunakan peluang naik aktual sebagai q atau mendiskontokan dengan faktor yang keliru dapat menghasilkan harga yang salah. Periksa 0 &lt; q &lt; 1 dan bahwa setiap langkah mundur membagi nilai harapan dengan 1 + r.</p>

</details>

<details>
<summary><h3>C. Menghitung rasio delta ulang pada setiap node (rebalancing)</h3></summary>

<p><strong>Brief:</strong> Hitung jumlah saham yang diperlukan untuk mereplikasi perubahan nilai opsi pada setiap node, dan tunjukkan bahwa delta dapat berubah setelah harga saham bergerak.</p>

<h4>Tujuan</h4>
<p>Pembaca dapat menghitung delta lokal di node awal dan node periode pertama dari nilai opsi dan harga saham pada node-node anaknya.</p>

<h4>Poin bahasan</h4>
<p>Delta pada sebuah node adalah perubahan nilai opsi di antara dua node anak dibagi perubahan harga saham di antara node yang sama. Dalam pohon dua periode, delta periode pertama dapat berbeda pada node naik dan turun. Karena itu, replikasi dinamis memerlukan penyesuaian jumlah saham ketika node baru tercapai, disertai penyesuaian posisi pada aset bebas risiko.</p>

<h4>Definisi &amp; notasi</h4>
<p>Δ adalah jumlah saham dalam portofolio replikasi untuk satu opsi pada node tertentu. Jika harga saham anak adalah S<sub>u</sub> dan S<sub>d</sub>, sedangkan nilai opsi anak adalah V<sub>u</sub> dan V<sub>d</sub>, syarat u &gt; d menjamin penyebut S<sub>u</sub> − S<sub>d</sub> tidak nol.</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung Δ = (V<sub>u</sub> − V<sub>d</sub>)/(S<sub>u</sub> − S<sub>d</sub>). 2. Hitung nilai obligasi bebas risiko B = (S<sub>u</sub>V<sub>d</sub> − S<sub>d</sub>V<sub>u</sub>)/[(S<sub>u</sub> − S<sub>d</sub>)(1 + r)]. 3. Verifikasi bahwa ΔS<sub>u</sub> + B(1 + r) = V<sub>u</sub> dan ΔS<sub>d</sub> + B(1 + r) = V<sub>d</sub>. 4. Ulangi perhitungan di setiap node nonterminal.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Pada pohon call sebelumnya, node awal memiliki harga saham anak 120 dan 80 serta nilai opsi anak 26,190476 dan 0. Maka Δ₀ = 26,190476/40 = 0,654762 dan B₀ = (120 × 0 − 80 × 26,190476)/(40 × 1,05) = −49,886621. Pada node naik, harga saham anak 144 dan 96 dengan nilai opsi 44 dan 0, sehingga Δ<sub>naik</sub> = 44/48 = 0,916667 dan B<sub>naik</sub> = −61,904762/1,05 = −58,957143. Pada node turun, kedua payoff anak nol, sehingga Δ<sub>turun</sub> = 0 dan B<sub>turun</sub> = 0. <strong>Jawaban:</strong> delta awal 0,654762; delta setelah gerak naik 0,916667; delta setelah gerak turun 0. <strong>Latihan inti:</strong> Untuk node dengan harga saham anak 150 dan 90 serta nilai opsi anak 40 dan 5, hitung delta dan posisi obligasi jika r = 0,04.</p>

<h4>Batas Cakupan</h4>
<p>Bagian ini membahas replikasi lokal dalam pohon binomial, bukan perumusan strategi perdagangan atau paritas; strategi dan paritas termasuk Buku 27 dan Buku 28. Replikasi dalam model kontinu tidak dibahas.</p>

<h4>Keterkaitan</h4>
<p>Bagian ini menggunakan nilai opsi node hasil Subbab B dan mengantarkan verifikasi nilai awal pada Subbab D. Pembentukan portofolio replikasi binomial dibahas dalam [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menghitung delta dengan payoff terminal tetapi memakai harga saham yang bukan pasangan node anaknya. Cocokkan setiap V dengan S pada node yang sama dan uji kedua persamaan replikasi.</p>

</details>

<details>
<summary><h3>D. Verifikasi konsistensi nilai awal dengan replikasi dinamis</h3></summary>

<p><strong>Brief:</strong> Periksa bahwa nilai awal dari induksi mundur sama dengan biaya portofolio replikasi, lalu ikuti penyesuaian portofolio sepanjang jalur pohon.</p>

<h4>Tujuan</h4>
<p>Pembaca dapat menguji kesetaraan harga tanpa arbitrase dan menunjukkan secara numerik bagaimana replikasi berubah setelah gerak naik atau turun.</p>

<h4>Poin bahasan</h4>
<p>Jika portofolio yang terdiri atas saham dan aset bebas risiko menghasilkan payoff opsi pada kedua keadaan anak, biayanya harus sama dengan nilai opsi di node tersebut. Jika biaya portofolio berbeda dari harga opsi, selisih itu membuka peluang arbitrase dalam model. Pada periode kedua, portofolio awal disesuaikan menggunakan delta node yang baru, bukan dipertahankan tanpa perubahan.</p>

<h4>Definisi &amp; notasi</h4>
<p>Biaya replikasi di node adalah Π = ΔS + B, dengan B bernilai positif untuk pinjaman kepada investor dan negatif untuk kewajiban meminjam. Setelah satu periode, posisi obligasi menjadi B(1 + r). Nilai opsi V pada node harus sama dengan Π apabila portofolio mereplikasi semua keadaan berikutnya.</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Periksa V = ΔS + B di node awal. 2. Untuk masing-masing gerak, hitung posisi saham dan obligasi baru menggunakan delta serta B pada node yang dicapai. 3. Verifikasi payoff pada kedua node terminal dari jalur tersebut. 4. Bandingkan biaya portofolio dengan nilai dari induksi mundur.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Dari Subbab C, biaya replikasi awal adalah Π₀ = 0,654762 × 100 − 49,886621 = 15,589579 (perbedaan digit terakhir berasal dari pembulatan). Jika saham bergerak naik, posisi baru pada node harga 120 adalah Δ = 0,916667 dan B = −58,957143; biaya node tersebut ialah 0,916667 × 120 − 58,957143 = 51,042897. Nilai opsi pada node naik adalah 26,190476, bukan 51,042897; karena itu perhitungan B sebelumnya perlu diuji: rumus yang benar untuk obligasi di node anak adalah B = (V<sub>d</sub> − ΔS<sub>d</sub>)/(1 + r). Pada node naik, B = (0 − 0,916667 × 96)/1,05 = −83,809524, sehingga biaya node = 110 − 83,809524 = 26,190476. Di node awal, B₀ = (0 − 0,654762 × 80)/1,05 = −49,886621 dan Π₀ = 15,589579. <strong>Jawaban:</strong> nilai awal replikasi sekitar 15,5896; nilai node naik 26,1905 setelah posisi obligasi dihitung konsisten. <strong>Latihan inti:</strong> Untuk node dengan S = 50, Δ = 0,4, B = −12, dan r = 0,05, hitung biaya replikasi saat ini serta nilai portofolio satu periode kemudian sebelum perubahan posisi.</p>

<h4>Batas Cakupan</h4>
<p>Bagian ini tidak mencakup arbitrase lintas pasar atau strategi perdagangan umum. Strategi serta paritas berada di Buku 27 dan Buku 28; penalaran probabilistik martingale berada pada cabang Probabilitas Buku 29.</p>

<h4>Keterkaitan</h4>
<p>Bagian ini merangkum induksi mundur dan delta pada Subbab B–C, serta menjadi pemeriksaan numerik untuk contoh lengkap pada Subbab E. Konsep replikasi dan harga tanpa arbitrase dapat ditelusuri pada [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan spesifik ialah memakai posisi obligasi dari satu node untuk node lain atau lupa bahwa B tumbuh menjadi B(1 + r) sebelum rebalancing. Verifikasi nilai portofolio pada kedua anak dengan harga dan nilai opsi yang berpasangan.</p>

</details>

<details>
<summary><h3>E. Contoh lengkap valuasi call Eropa dua periode</h3></summary>

<p><strong>Brief:</strong> Satukan perhitungan pohon, peluang netral risiko, nilai opsi, dan replikasi untuk satu call Eropa dua periode.</p>

<h4>Tujuan</h4>
<p>Pembaca dapat menyelesaikan valuasi call dua periode dari data awal hingga harga opsi dan delta pada seluruh node nonterminal, serta memeriksa kesesuaian hasilnya.</p>

<h4>Poin bahasan</h4>
<p>Call Eropa hanya dibayar pada jatuh tempo, sehingga nilai node sebelumnya dihitung sebagai nilai kini payoff masa depan di bawah ukuran netral risiko. Contoh ini juga memperlihatkan bahwa replikasi pada node awal dan node setelah gerak naik memiliki delta berbeda, walaupun kontraknya sama.</p>

<h4>Definisi &amp; notasi</h4>
<p>Gunakan S₀ = 100, K = 100, u = 1,2, d = 0,8, dan r = 0,05 per periode. Faktor bebas risiko R = 1,05 dan q = (R − d)/(u − d). Harga saham terminal adalah 144, 96, dan 64; call Eropa bernilai max(S<sub>T</sub> − K, 0).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung payoff terminal C<sub>uu</sub>, C<sub>ud</sub>, dan C<sub>dd</sub>. 2. Hitung q dan nilai node naik serta turun dengan C = [qC<sub>u</sub> + (1 − q)C<sub>d</sub>]/R. 3. Hitung nilai awal dengan rumus yang sama. 4. Hitung delta di awal dan pada node-node periode pertama, lalu verifikasi replikasi pada setiap pasangan anak.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Payoff terminalnya adalah 44, 0, dan 0; q = (1,05 − 0,8)/(1,2 − 0,8) = 0,625. Node naik bernilai C<sub>u</sub> = (0,625 × 44)/1,05 = 26,190476, sedangkan node turun bernilai C<sub>d</sub> = 0. Nilai awal C₀ = (0,625 × 26,190476)/1,05 = 15,589569. Delta awal = (26,190476 − 0)/(120 − 80) = 0,654762. Delta pada node naik = (44 − 0)/(144 − 96) = 0,916667; pada node turun = 0. Untuk memeriksa obligasi di node naik, B = (0 − 0,916667 × 96)/1,05 = −83,809524, sehingga 0,916667 × 120 − 83,809524 = 26,190476. <strong>Jawaban:</strong> harga call Eropa awal sekitar 15,5896; delta awal sekitar 0,6548, delta pada node naik sekitar 0,9167, dan delta pada node turun 0. <strong>Latihan inti:</strong> Ulangi valuasi untuk S₀ = 100, K = 105, u = 1,2, d = 0,8, r = 0,05, dan dua periode.</p>

<h4>Batas Cakupan</h4>
<p>Contoh ini tidak mengembangkan harga opsi Amerika atau keputusan eksekusi dini; perbandingan tersebut dibahas dalam Subbab F? Pembahasan opsi Amerika dan pemeriksaan eksekusi dini berada di luar contoh call Eropa ini. Black–Scholes kontinu menjadi materi Buku 30, sedangkan strategi serta paritas menjadi milik Buku 27 dan Buku 28.</p>

<h4>Keterkaitan</h4>
<p>Contoh ini menggabungkan Subbab A–D dan menjadi model penyelesaian soal pohon dua periode. Pembahasan binomial serta opsi Eropa dapat dirujuk pada [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Jangan menganggap call bernilai 44 pada node awal hanya karena payoff maksimum terminalnya 44; nilai awal harus memperhitungkan peluang netral risiko dan diskonto dua periode. Periksa pula bahwa q berada di antara nol dan satu.</p>

</details>

<details>
<summary><h3>F. Pengaruh volatilitas terhadap lebar cabang pohon</h3></summary>

<p><strong>Brief:</strong> Tinjau bagaimana perubahan faktor naik-turun memperlebar atau mempersempit rentang harga terminal, serta kaitannya dengan harga opsi dalam contoh binomial.</p>

<h4>Tujuan</h4>
<p>Pembaca dapat membandingkan lebar cabang dan nilai call pada dua pohon yang memenuhi syarat tanpa arbitrase, dengan parameter lain yang sama.</p>

<h4>Poin bahasan</h4>
<p>Semakin berjauhan u dan d, semakin lebar rentang harga saham yang mungkin dicapai dalam satu periode. Untuk call, hasil akhir dapat meningkat ketika cabang naik melebar, sedangkan payoff tetap tidak negatif pada cabang turun; namun kesimpulan harga memerlukan parameter pohon yang konsisten dan tidak boleh digeneralisasi dari perubahan satu parameter tanpa memperhatikan q. Bagian ini menggunakan perbandingan numerik diskret, bukan penurunan rumus volatilitas kontinu.</p>

<h4>Definisi &amp; notasi</h4>
<p>Lebar cabang satu periode dapat diukur dengan selisih S₀u − S₀d. Sebagai perbandingan, pertahankan S₀ = 100, K = 100, r = 0,05, dan dua periode, lalu gunakan pohon dasar u = 1,2, d = 0,8 dan pohon lebih lebar u = 1,3, d = 0,7. Kedua pohon memenuhi d &lt; 1,05 &lt; u.</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung lebar cabang awal S₀(u − d). 2. Hitung q = (1,05 − d)/(u − d) untuk setiap pohon. 3. Hitung payoff terminal dan lakukan induksi mundur. 4. Bandingkan harga call, sambil memastikan suku bunga, S₀, K, dan jumlah periode tidak berubah.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Pada pohon dasar, lebar cabang awal adalah 100(1,2 − 0,8) = 40 dan harga call dua periode yang telah dihitung adalah 15,589569. Pada pohon lebih lebar, lebarnya 100(1,3 − 0,7) = 60. Harga terminalnya 169, 91, dan 49; payoff call-nya 69, 0, dan 0. Peluang netral risiko q = (1,05 − 0,7)/(1,3 − 0,7) = 0,583333. Nilai node naik adalah (0,583333 × 69)/1,05 = 38,333333; nilai node turun nol. Nilai awalnya (0,583333 × 38,333333)/1,05 = 21,296296. <strong>Jawaban:</strong> lebar cabang naik dari 40 menjadi 60 dan harga call contoh naik dari sekitar 15,5896 menjadi 21,2963. <strong>Latihan inti:</strong> Dengan S₀ = 100, K = 100, r = 0,04, u = 1,25, d = 0,75, dan dua periode, hitung lebar cabang, q, dan nilai call.</p>

<h4>Batas Cakupan</h4>
<p>Perbandingan ini tidak menurunkan hubungan parameter pohon dengan volatilitas dalam model kontinu dan tidak membahas Black–Scholes, yang menjadi milik Buku 30. Kalkulus stokastik kontinu termasuk jenjang lanjut.</p>

<h4>Keterkaitan</h4>
<p>Bagian ini menggunakan metode valuasi Subbab B dan contoh lengkap Subbab E. Pembahasan faktor pohon binomial dan penetapan harga opsi dirujuk pada [S1] dan [S2]; faktor bunga dan nilai waktu uang juga dapat dikaitkan dengan [S3] dan [S4].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menyimpulkan bahwa perubahan u saja selalu mengukur perubahan volatilitas, padahal d dan peluang netral risiko turut menentukan distribusi pohon. Bandingkan pohon dengan parameter lain tetap dan periksa syarat d &lt; 1 + r &lt; u.</p>

</details>
</details>

<details>
<summary><h2>Bab 9: Opsi Eropa dengan rumus binomial umum N periode</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengembangkan penetapan harga opsi Eropa dalam pohon binomial hingga N periode dengan bobot peluang netral risiko, sekaligus menunjukkan hubungan antara rumus terminal dan induksi mundur. Pembahasan dibatasi pada model diskret tanpa arbitrase; rumus Black–Scholes kontinu dibahas dalam Buku 30.</p>

<details>
<summary><h3>A. Penjumlahan bobot peluang binomial untuk terminal payoff</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menyusun harga opsi Eropa dari seluruh payoff terminal yang mungkin dan menghitung nilai kini dengan bobot peluang netral risiko. Pembaca juga dapat memeriksa syarat tanpa arbitrase sebelum menggunakan rumus.</p>

<h4>Poin bahasan</h4>
<p>Dalam pohon dengan N periode, setiap lintasan berisi kenaikan sebanyak j kali dan penurunan sebanyak N−j kali. Jika ukuran kenaikan dan penurunan sama pada setiap periode, harga terminal untuk lintasan tersebut adalah S₀uʲdᴺ⁻ʲ, dan terdapat C(N,j) lintasan dengan jumlah kenaikan itu. Karena itu, payoff terminal berbobot binomial dapat dijumlahkan menurut j, lalu didiskontokan sebesar faktor Rᴺ. Bobot yang dipakai adalah peluang netral risiko, bukan estimasi peluang aktual pasar.</p>

<h4>Definisi &amp; notasi</h4>
<p>S₀ adalah harga aset pada waktu awal; u dan d adalah faktor kenaikan dan penurunan per periode, dengan 0&lt;d&lt;u; r adalah suku bunga bebas risiko per periode; R=1+r&gt;0; K adalah harga pelaksanaan; dan N adalah bilangan bulat positif. Syarat tanpa arbitrase satu periode adalah d&lt;R&lt;u. Peluang netral risiko kenaikan didefinisikan sebagai q=(R−d)/(u−d), sehingga 0&lt;q&lt;1. Untuk call, payoff terminal adalah (S₀uʲdᴺ⁻ʲ−K)⁺, dengan x⁺=maksimum(x,0).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Harga call Eropa adalah C₀=R⁻ᴺ Σⱼ₌₀ᴺ C(N,j)qʲ(1−q)ᴺ⁻ʲ(S₀uʲdᴺ⁻ʲ−K)⁺. Untuk put, gantikan payoff call dengan (K−S₀uʲdᴺ⁻ʲ)⁺. Prosedur: 1. Periksa d&lt;R&lt;u. 2. Hitung q. 3. Untuk setiap j=0,…,N, hitung harga terminal, payoff, dan bobot C(N,j)qʲ(1−q)ᴺ⁻ʲ. 4. Jumlahkan hasil kali bobot dan payoff, kemudian bagi dengan Rᴺ.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Ambil S₀=100, K=100, u=1,2, d=0,9, R=1,05, dan N=2. Karena 0,9&lt;1,05&lt;1,2, q=(1,05−0,9)/(1,2−0,9)=0,5. Harga terminal untuk j=0,1,2 berturut-turut adalah 81, 108, dan 144; payoff call-nya 0, 8, dan 44. Bobotnya 0,25, 0,5, dan 0,25. Nilai terminal berbobot adalah 0,25(0)+0,5(8)+0,25(44)=15,5. Maka C₀=15,5/(1,05)²=15,5/1,1025≈14,05896. <strong>Jawaban:</strong> harga call sekitar 14,05896. <strong>Latihan inti:</strong> Dengan parameter yang sama, hitung harga put Eropa berstrike 100 pada dua periode.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini tidak membahas penaksiran peluang aktual, strategi perdagangan di luar replikasi yang diperlukan untuk memahami pohon, atau rumus Black–Scholes kontinu. Rumus kontinu menjadi materi Buku 30; pembahasan strategi lebih luas berada di Buku 27 dan Buku 28.</p>

<h4>Keterkaitan</h4>
<p>Prasyaratnya adalah pohon satu periode, faktor diskonto, dan peluang netral risiko. Rumus penjumlahan ini digunakan pada subbab B dan C, lalu dibandingkan dengan induksi mundur pada subbab E. Rujukan: [S1], [S2], [S3].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan pertama adalah memakai peluang kenaikan aktual sebagai q; verifikasinya ialah memastikan q dihitung dari R, u, dan d. Kesalahan kedua adalah mengabaikan faktor C(N,j); jumlah bobot untuk semua j harus sama dengan 1.</p>

</details>

<details>
<summary><h3>B. Mengidentifikasi indeks j minimum agar opsi berakhir ITM</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menentukan jumlah minimum kenaikan j yang membuat call berakhir in-the-money (ITM), serta membedakan kondisi ITM dari kondisi at-the-money. Hasil indeks ini digunakan untuk memangkas penjumlahan payoff nol.</p>

<h4>Poin bahasan</h4>
<p>Untuk call, kondisi ITM pada terminal adalah S₀uʲdᴺ⁻ʲ&gt;K. Dengan menulis ulang harga terminal sebagai S₀dᴺ(u/d)ʲ, terlihat bahwa harga terminal meningkat terhadap j ketika u&gt;d. Maka indeks yang memenuhi kondisi ITM membentuk rentang dari j minimum sampai N. Kesamaan dengan K berarti at-the-money dan payoff call nol, sehingga batas indeks perlu memperhatikan ketaksamaan ketat.</p>

<h4>Definisi &amp; notasi</h4>
<p>Gunakan S₀&gt;0, K&gt;0, N bilangan bulat positif, dan 0&lt;d&lt;u. Indeks j adalah bilangan bulat dalam {0,1,…,N} yang menyatakan jumlah gerakan naik. Ambang riilnya adalah x=ln(K/(S₀dᴺ))/ln(u/d). Karena ln(u/d)&gt;0, kondisi ITM setara dengan j&gt;x. Jika x bukan bilangan bulat, j minimum adalah ceil(x); jika x bilangan bulat, j minimum adalah x+1. Jika tidak ada j dalam rentang 0,…,N yang memenuhi kondisi, call tidak berakhir ITM pada node terminal mana pun.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk menghindari kekeliruan pada nilai ambang bulat, rumus operasionalnya adalah jmin=floor(x)+1, dengan x seperti di atas, lalu batasi pada rentang indeks 0 sampai N. Prosedur: 1. Hitung x. 2. Tentukan jmin=floor(x)+1. 3. Periksa jmin≤N; jika tidak, tidak ada terminal ITM. 4. Verifikasi langsung bahwa S₀uʲᵐⁱⁿdᴺ⁻ʲᵐⁱⁿ&gt;K dan, bila jmin&gt;0, bahwa terminal untuk jmin−1 tidak lebih besar dari K.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Ambil S₀=100, K=110, u=1,2, d=0,9, dan N=3. Ambang x=ln(110/(100×0,9³))/ln(1,2/0,9)=ln(1,508916…)/ln(4/3)≈1,414. Maka jmin=floor(1,414)+1=2. Verifikasi: untuk j=1, S₃=100×1,2×0,9²=97,2≤110; untuk j=2, S₃=100×1,2²×0,9=129,6&gt;110. <strong>Jawaban:</strong> call berakhir ITM untuk j=2 atau j=3. <strong>Latihan inti:</strong> Dengan S₀=100, K=100, u=1,2, d=0,9, dan N=3, tentukan j minimum yang menghasilkan terminal ITM.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini hanya mengklasifikasikan payoff terminal dalam pohon binomial. Pengujian eksekusi dini untuk opsi Amerika dibahas pada bab lain; model harga kontinu dibahas dalam Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Prasyaratnya adalah rumus harga terminal dan sifat monoton u/d&gt;1. Indeks jmin membantu menyusun jumlah pada subbab A dan perhitungan pada subbab C. Rujukan: [S1], [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum adalah memakai ceil(x) tanpa menangani x yang tepat bilangan bulat, padahal kondisi ITM memakai tanda &gt;. Verifikasi dengan menguji langsung harga terminal pada jmin−1 dan jmin terhadap K.</p>

</details>

<details>
<summary><h3>C. Perhitungan numerik call Eropa tiga periode</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menghitung harga call Eropa tiga periode dengan rumus penjumlahan terminal, termasuk seluruh harga akhir, payoff, dan bobotnya. Pembaca dapat membandingkan hasil dengan harga yang diperoleh melalui rekursi pohon.</p>

<h4>Poin bahasan</h4>
<p>Contoh tiga periode memperlihatkan bahwa jalur yang berbeda tetapi memiliki jumlah kenaikan sama menghasilkan harga terminal yang sama dalam model dengan u dan d tetap. Banyaknya jalur untuk j kenaikan adalah C(3,j), sehingga bobot total kategori tersebut merupakan bobot binomial. Perhitungan payoff hanya memerlukan node terminal ITM; kategori terminal yang tidak ITM memberi kontribusi nol.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk contoh ini S₀=100, K=100, u=1,2, d=0,9, R=1,05, dan N=3. Syarat d&lt;R&lt;u berlaku. Peluang netral risiko q=(R−d)/(u−d)=0,5. Harga terminal kategori j adalah S₃(j)=S₀uʲd³⁻ʲ, dan payoff call adalah (S₃(j)−K)⁺.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Gunakan C₀=R⁻³ Σⱼ₌₀³ C(3,j)qʲ(1−q)³⁻ʲ(S₃(j)−K)⁺. Prosedur: 1. Hitung q dan R³. 2. Susun S₃(j), payoff, serta bobot untuk j=0,1,2,3. 3. Jumlahkan kontribusi terminal berbobot. 4. Diskontokan jumlah itu dengan R³.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Dengan parameter pada definisi, R³=1,05³=1,157625 dan q=0,5. Untuk j=0,1,2,3, harga terminalnya berturut-turut 72,9; 97,2; 129,6; 172,8. Payoff call-nya 0; 0; 29,6; 72,8. Bobot totalnya berturut-turut C(3,j)0,5³=0,125; 0,375; 0,375; 0,125. Jumlah terminal berbobot adalah 0,375(29,6)+0,125(72,8)=11,1+9,1=20,2. Jadi C₀=20,2/1,157625≈17,44903. <strong>Jawaban:</strong> harga call Eropa tiga periode sekitar 17,44903. <strong>Latihan inti:</strong> Dengan S₀=100, K=110, u=1,2, d=0,9, R=1,05, dan N=3, hitung harga call Eropa menggunakan penjumlahan terminal.</p>

<h4>Batas Cakupan</h4>
<p>Contoh ini tidak menggeneralisasi hasil menjadi rumus kontinu dan tidak membahas kalibrasi parameter dari data pasar. Rumus Black–Scholes kontinu menjadi materi Buku 30; analisis instrumen dan strategi terkait berada di Buku 27 dan Buku 28.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan rumus pada subbab A dan pemilahan indeks pada subbab B. Hasilnya menjadi angka pembanding bagi induksi mundur pada subbab E. Rujukan: [S1], [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum adalah menghitung bobot satu lintasan saja tanpa mengalikan jumlah lintasan C(3,j). Periksa bahwa bobot kategori berjumlah 0,125+0,375+0,375+0,125=1 dan bahwa harga call tidak melebihi nilai kini aset, yaitu 100.</p>

</details>

<details>
<summary><h3>D. Pengecekan paritas put-call di node awal pohon N periode</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat memeriksa paritas put-call pada node awal pohon N periode dengan menghitung harga call dan put dari payoff terminal. Pemeriksaan ini berfungsi sebagai uji konsistensi aritmetika dan tidak menggantikan pembahasan paritas secara mendalam.</p>

<h4>Poin bahasan</h4>
<p>Untuk opsi Eropa dengan strike dan jatuh tempo sama, selisih payoff terminal call dan put pada setiap node adalah Sᴺ−K. Dengan penjumlahan bobot netral risiko, nilai kini selisih tersebut menjadi nilai kini harga aset dikurangi nilai kini strike. Dalam pohon tanpa dividen dan dengan faktor R yang tetap, nilai harapan netral risiko harga aset terminal adalah S₀Rᴺ; setelah didiskontokan, nilainya kembali menjadi S₀.</p>

<h4>Definisi &amp; notasi</h4>
<p>C₀ dan P₀ masing-masing adalah harga call dan put Eropa pada node awal, dengan strike K dan jatuh tempo N periode. Dalam model tanpa dividen dengan suku bunga bebas risiko per periode r yang tetap, R=1+r. Relasi yang diperiksa adalah C₀−P₀=S₀−K/Rᴺ. Relasi ini berlaku untuk opsi Eropa dengan aset dan strike yang sama serta asumsi pendanaan dan diskonto yang konsisten dengan pohon.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Gunakan C₀−P₀=S₀−K/Rᴺ. Prosedur: 1. Hitung C₀ dan P₀ dari penjumlahan payoff terminal dengan bobot yang sama. 2. Hitung selisih C₀−P₀. 3. Hitung S₀−K/Rᴺ. 4. Bandingkan kedua hasil; selisih kecil yang muncul hanya karena pembulatan harus dinyatakan.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Gunakan S₀=100, K=100, u=1,2, d=0,9, R=1,05, dan N=3; q=0,5. Payoff call untuk j=0,…,3 adalah 0, 0, 29,6, 72,8; payoff put adalah 27,1, 2,8, 0, 0. Dengan bobot 0,125; 0,375; 0,375; 0,125, jumlah terminal berbobot call adalah 20,2, sehingga C₀=20,2/1,157625≈17,44903. Jumlah terminal berbobot put adalah 0,125(27,1)+0,375(2,8)=3,3875+1,05=4,4375, sehingga P₀=4,4375/1,157625≈3,83352. Selisihnya sekitar 13,61551. Sisi kanan adalah 100−100/1,157625≈13,61551. <strong>Jawaban:</strong> kedua sisi cocok, hingga pembulatan, pada sekitar 13,61551. <strong>Latihan inti:</strong> Untuk S₀=100, K=90, R=1,05, dan N=2, hitung nilai S₀−K/Rᴺ sebagai pemeriksaan paritas pada node awal.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini hanya melakukan pengecekan paritas put-call dalam pohon tanpa dividen. Pembahasan strategi dan paritas yang lebih luas menjadi materi Buku 27 dan Buku 28; penyesuaian untuk kondisi pasar lain tidak dibahas di sini.</p>

<h4>Keterkaitan</h4>
<p>Prasyaratnya adalah perhitungan call dan put terminal pada subbab A dan C. Pemeriksaan ini dapat digunakan sebagai audit hasil sebelum beralih ke metode induksi mundur pada subbab E. Rujukan: [S1], [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum adalah mendiskontokan strike dengan faktor yang keliru, misalnya memakai R alih-alih Rᴺ. Verifikasi dengan memastikan kedua payoff dihitung pada jatuh tempo yang sama dan seluruh jumlah terminal dibagi Rᴺ.</p>

</details>

<details>
<summary><h3>E. Keunggulan induksi mundur dibandingkan ekspansi aljabar panjang</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menjelaskan mengapa induksi mundur menghindari ekspansi panjang atas seluruh kemungkinan lintasan dan menggunakannya untuk menghitung harga opsi dalam pohon kecil. Pembaca dapat memverifikasi bahwa hasil rekursif sama dengan penjumlahan terminal.</p>

<h4>Poin bahasan</h4>
<p>Penjumlahan terminal praktis untuk merumuskan harga umum, tetapi jumlah lintasan mentah bertambah eksponensial hingga 2ᴺ. Induksi mundur menggabungkan nilai pada dua anak setiap node menjadi satu nilai di node induknya. Dalam model dengan u dan d tetap, setiap node lanjutan didiskontokan memakai peluang q dan 1−q; metode ini menghitung nilai secara lokal tanpa menuliskan seluruh urutan naik-turun.</p>

<h4>Definisi &amp; notasi</h4>
<p>Vₙ(S) adalah nilai opsi pada waktu n ketika harga aset S, dengan n=0,…,N. Untuk opsi Eropa, kondisi terminalnya Vᴺ(S)=g(S), yakni payoff pada jatuh tempo. Untuk node sebelum jatuh tempo, rumus rekursif adalah Vⁿ(S)=[qVⁿ⁺¹(Su)+(1−q)Vⁿ⁺¹(Sd)]/R, dengan q=(R−d)/(u−d) dan d&lt;R&lt;u.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Prosedur induksi mundur: 1. Hitung nilai payoff pada semua node terminal. 2. Pada periode N−1, hitung nilai setiap node sebagai [qVᴺ(Su)+(1−q)Vᴺ(Sd)]/R. 3. Ulangi pada periode sebelumnya sampai node awal. 4. Bandingkan nilai awal dengan hasil penjumlahan terminal bila keduanya tersedia. Metode ini menghindari ekspansi eksplisit atas 2ᴺ lintasan.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Ambil S₀=100, K=100, u=1,2, d=0,9, R=1,05, dan N=2, sehingga q=0,5. Pada jatuh tempo, payoff call di node j=0,1,2 adalah 0, 8, dan 44. Pada periode pertama, node naik memiliki nilai (0,5×44+0,5×8)/1,05=26/1,05≈24,76190; node turun memiliki nilai (0,5×8+0,5×0)/1,05=4/1,05≈3,80952. Maka nilai awal adalah (0,5×24,76190+0,5×3,80952)/1,05≈13,86420. Pemeriksaan terminal: jumlah payoff berbobot ialah 0,25(0)+0,5(8)+0,25(44)=15,5; 15,5/1,05²≈13,86420. <strong>Jawaban:</strong> harga call sekitar 13,86420 dengan kedua metode. <strong>Latihan inti:</strong> Dengan parameter yang sama, hitung harga put Eropa dua periode menggunakan induksi mundur dan cocokkan dengan rumus penjumlahan terminal.</p>

<h4>Batas Cakupan</h4>
<p>Induksi mundur di sini diterapkan pada opsi Eropa dalam pohon binomial diskret. Keputusan eksekusi dini opsi Amerika dibahas pada materi pemeriksaan opsi Amerika; kalkulus stokastik kontinu dan model kontinu menjadi materi jenjang lanjut dan Buku 30, bukan subbab ini.</p>

<h4>Keterkaitan</h4>
<p>Prasyaratnya adalah harga terminal, peluang netral risiko, dan faktor diskonto dari subbab A. Metode ini melengkapi rumus umum pada subbab A serta menyediakan pemeriksaan numerik untuk subbab C dan D. Rujukan: [S1], [S2], [S3], [S4].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum adalah mengabaikan diskonto pada setiap langkah mundur atau memakai q yang berbeda dari q yang diturunkan dari R, u, dan d. Verifikasi dengan menghitung ulang nilai awal melalui penjumlahan terminal, seperti pada contoh.</p>

</details>
</details>

<details>
<summary><h2>Bab 10: Opsi Amerika dan uji eksekusi dini</h2></summary>

<p><strong>Catatan:</strong> Bab ini membandingkan hak eksekusi opsi Eropa dan Amerika serta menguji keputusan eksekusi dini dengan induksi mundur pada pohon binomial. Pembahasan dibatasi pada model diskret; rumus Black–Scholes kontinu dibahas dalam Buku 30, sedangkan strategi dan paritas menjadi cakupan Buku 27 dan Buku 28.</p>

<details>
<summary><h3>A. Perbedaan hak eksekusi Eropa dan Amerika pada setiap node</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat membedakan waktu pelaksanaan opsi Eropa dan Amerika pada setiap node pohon binomial. Pembaca juga dapat menentukan kapan nilai opsi Amerika perlu dibandingkan dengan nilai pelaksanaan langsung.</p>

<h4>Poin bahasan</h4>
<p>Opsi Eropa hanya dapat dieksekusi pada tanggal jatuh tempo. Sebelum tanggal itu, nilainya ditentukan oleh nilai kelanjutan, yaitu nilai kini dari payoff masa depan dengan ukuran peluang netral risiko. Opsi Amerika dapat dieksekusi pada setiap tanggal yang diizinkan dalam kontrak, sehingga pada node sebelum jatuh tempo pemegang membandingkan nilai intrinsik dengan nilai kelanjutan. Hak tambahan tersebut tidak membuat nilai opsi Amerika lebih rendah daripada opsi Eropa dengan syarat kontrak lain yang sama.</p>

<h4>Definisi &amp; notasi</h4>
<p>Pohon memiliki tanggal diskret t = 0, 1, ..., N. S<sub>t</sub> adalah harga saham pada node t, K adalah harga pelaksanaan, dan R = 1 + r adalah faktor pertumbuhan bebas risiko per periode. Untuk call, nilai intrinsik I<sub>t</sub> = max(S<sub>t</sub> − K, 0); untuk put, I<sub>t</sub> = max(K − S<sub>t</sub>, 0). Pada jatuh tempo, kedua jenis opsi bernilai payoff intrinsik. Untuk opsi Eropa, eksekusi sebelum jatuh tempo tidak tersedia; untuk opsi Amerika, eksekusi sebelum jatuh tempo tersedia sesuai ketentuan kontrak.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Misalkan p adalah peluang netral risiko naik, u dan d adalah faktor kenaikan dan penurunan saham, dengan d &lt; R &lt; u, sehingga p = (R − d)/(u − d). Pada node yang memiliki anak naik dan turun, nilai kelanjutan adalah C<sub>t</sub> = [pV<sub>up</sub> + (1 − p)V<sub>down</sub>]/R. Prosedur: 1. Tetapkan payoff pada setiap node jatuh tempo. 2. Bergerak mundur satu periode pada satu waktu. 3. Untuk opsi Eropa, tetapkan nilai node sebelum jatuh tempo sama dengan C<sub>t</sub>. 4. Untuk opsi Amerika, bandingkan C<sub>t</sub> dengan I<sub>t</sub> pada setiap node sebelum jatuh tempo.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Pertimbangkan put satu periode dengan S<sub>0</sub> = 100, K = 100, u = 1,2, d = 0,8, dan R = 1,05. Peluang netral risiko p = (1,05 − 0,8)/(1,2 − 0,8) = 0,625. Harga saham pada jatuh tempo adalah 120 atau 80; payoff put masing-masing 0 dan 20. Nilai kelanjutan di awal adalah [0,625(0) + 0,375(20)]/1,05 = 7,1429. Karena belum ada waktu antara sekarang dan jatuh tempo untuk eksekusi, nilai opsi Eropa dan Amerika di awal sama, yaitu 7,1429. <strong>Jawaban:</strong> Nilai awal kedua opsi adalah 7,1429; hak eksekusi Amerika tidak mengubah nilai pada pohon satu periode ini. <strong>Latihan inti:</strong> Dengan S<sub>0</sub> = 100, K = 110, u = 1,2, d = 0,8, dan R = 1,05, hitung peluang netral risiko serta payoff put Eropa pada kedua node jatuh tempo.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini tidak membahas paritas put-call atau strategi gabungan opsi; topik tersebut menjadi cakupan Buku 27 dan Buku 28. Rumus Black–Scholes kontinu dibahas dalam Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini menggunakan pohon satu periode, payoff, faktor bebas risiko, dan peluang netral risiko dari pembahasan model binomial sebelumnya. Aturan perbandingan nilai intrinsik dan kelanjutan dikembangkan pada Subbab B, sedangkan penerapannya pada put dibahas pada Subbab D dan E. Rujukan: [S1], [S2].</p>

<h4>Kesalahan umum</h4>
<p>Menganggap opsi Amerika harus dieksekusi begitu bernilai intrinsik positif. Nilai intrinsik positif hanya berarti eksekusi tersedia; keputusan harus dibandingkan dengan nilai kelanjutan. Verifikasi dengan menghitung kedua nilai pada node yang sama.</p>

</details>

<details>
<summary><h3>B. Aturan node: V = max(nilai intrinsik, nilai kelanjutan)</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menerapkan aturan rekursif opsi Amerika pada satu node sebelum jatuh tempo. Pembaca dapat menunjukkan secara numerik apakah keputusan optimal pada node tersebut adalah melanjutkan opsi atau mengeksekusinya.</p>

<h4>Poin bahasan</h4>
<p>Opsi Amerika memberi pemegang dua pilihan pada setiap node sebelum jatuh tempo: menerima nilai intrinsik dengan mengeksekusi, atau mempertahankan opsi dan menerima nilai kelanjutan. Karena pemegang memilih hasil yang lebih besar, nilai opsi adalah maksimum kedua nilai tersebut. Pada jatuh tempo tidak ada nilai kelanjutan setelah tanggal akhir, sehingga nilai opsi sama dengan payoff intrinsik.</p>

<h4>Definisi &amp; notasi</h4>
<p>V<sub>t</sub> adalah nilai opsi Amerika pada node waktu t; I<sub>t</sub> adalah nilai intrinsik pada node tersebut. Untuk node dengan dua anak, C<sub>t</sub> = [pV<sub>up</sub> + (1 − p)V<sub>down</sub>]/R. Dengan R &gt; 0 dan d &lt; R &lt; u, peluang netral risiko p = (R − d)/(u − d) berada di antara 0 dan 1. Pada waktu sebelum jatuh tempo, V<sub>t</sub> = max(I<sub>t</sub>, C<sub>t</sub>); pada jatuh tempo, V<sub>N</sub> = I<sub>N</sub>.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Rumus node Amerika adalah V<sub>t</sub> = max(I<sub>t</sub>, [pV<sub>up</sub> + (1 − p)V<sub>down</sub>]/R). Prosedur: 1. Hitung payoff pada node-node anak, mulai dari jatuh tempo. 2. Diskontokan nilai harapan netral risiko anak untuk memperoleh C<sub>t</sub>. 3. Hitung I<sub>t</sub> berdasarkan jenis opsi. 4. Pilih nilai yang lebih besar sebagai V<sub>t</sub>; jika I<sub>t</sub> lebih besar, eksekusi dini optimal pada node itu.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Sebuah put Amerika berada pada node dengan S = 60 dan K = 100. Untuk periode berikutnya, u = 1,2, d = 0,8, dan R = 1,05. Maka p = (1,05 − 0,8)/(1,2 − 0,8) = 0,625. Harga saham berikutnya menjadi 72 atau 48, sehingga payoff put masing-masing 28 dan 52. Nilai kelanjutan adalah C = [0,625(28) + 0,375(52)]/1,05 = (17,5 + 19,5)/1,05 = 35,2381. Nilai intrinsik saat ini adalah I = 100 − 60 = 40. Karena 40 &gt; 35,2381, node tersebut memenuhi V = max(40, 35,2381) = 40. <strong>Jawaban:</strong> Nilai opsi pada node adalah 40 dan eksekusi dini optimal. <strong>Latihan inti:</strong> Pada node put Amerika dengan S = 70, K = 100, u = 1,2, d = 0,8, dan R = 1,05, hitung nilai intrinsik, nilai kelanjutan, dan keputusan optimal.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini tidak membahas lindung nilai dinamis atau konstruksi strategi opsi; pembahasan strategi berada dalam cakupan Buku 27 dan Buku 28. Pembuktian formal dalam model kontinu tidak dibahas di sini.</p>

<h4>Keterkaitan</h4>
<p>Aturan ini menggabungkan payoff, peluang netral risiko, dan diskonto bebas risiko yang telah diperkenalkan pada pohon binomial. Aturan yang sama digunakan untuk menilai call tanpa dividen pada Subbab C serta put Amerika pada Subbab D dan E. Rujukan: [S1], [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum adalah membandingkan nilai intrinsik dengan rata-rata payoff anak tanpa mendiskontokannya. Nilai kelanjutan harus dibagi dengan R; periksa satuan waktunya agar payoff masa depan dinyatakan dalam nilai pada node saat ini.</p>

</details>

<details>
<summary><h3>C. Mengapa call Amerika tanpa dividen tidak dieksekusi dini</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menjelaskan alasan finansial dan matematis bahwa call Amerika atas saham tanpa dividen tidak optimal untuk dieksekusi sebelum jatuh tempo dalam model binomial standar. Pembaca dapat memeriksa kesimpulan tersebut dengan membandingkan nilai intrinsik dan nilai kelanjutan pada sebuah node.</p>

<h4>Poin bahasan</h4>
<p>Dengan menunda eksekusi call, pemegang mempertahankan hak untuk memperoleh saham di kemudian hari sambil menunda pembayaran K. Uang yang belum dibayarkan dapat tetap menghasilkan bunga bebas risiko, dan opsi tetap melindungi pemegang dari penurunan harga saham. Untuk saham tanpa dividen dan suku bunga bebas risiko positif, keuntungan menunda pembayaran harga pelaksanaan membuat eksekusi dini tidak lebih baik daripada mempertahankan opsi. Kesimpulan ini berlaku dengan asumsi model standar: tidak ada dividen, tidak ada biaya transaksi atau kendala pembiayaan, dan faktor bebas risiko per periode R ≥ 1.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk call dengan harga saham S<sub>t</sub> dan harga pelaksanaan K, nilai intrinsik adalah I<sub>t</sub> = max(S<sub>t</sub> − K, 0). Nilai kelanjutan adalah C<sub>t</sub> = [pV<sub>up</sub> + (1 − p)V<sub>down</sub>]/R. S<sub>t</sub> ≥ 0, K &gt; 0, R ≥ 1, dan peluang netral risiko memenuhi 0 ≤ p ≤ 1. Suku bunga nol merupakan kasus batas; kesimpulan tidak berubah dalam kerangka ini.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Pada setiap node sebelum jatuh tempo, nilai call Amerika adalah V<sub>t</sub> = max(I<sub>t</sub>, C<sub>t</sub>). Dalam pohon binomial tanpa dividen dan dengan R ≥ 1, kebijakan optimal mempertahankan call sebelum jatuh tempo; nilai kelanjutan tidak lebih kecil daripada nilai intrinsik. Prosedur verifikasi numerik: 1. Tentukan payoff call di node-node anak. 2. Hitung nilai kelanjutan dengan peluang netral risiko dan diskonto 1/R. 3. Bandingkan hasilnya dengan max(S<sub>t</sub> − K, 0). 4. Ulangi pada node-node sebelum jatuh tempo.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Call Amerika tanpa dividen memiliki S<sub>0</sub> = 100, K = 100, u = 1,2, d = 0,8, dan R = 1,05 untuk satu periode. Peluang netral risiko p = 0,625. Payoff pada jatuh tempo adalah 20 jika saham naik ke 120 dan 0 jika turun ke 80. Nilai kelanjutan di awal adalah [0,625(20) + 0,375(0)]/1,05 = 12,5/1,05 = 11,9048. Nilai intrinsik di awal adalah max(100 − 100, 0) = 0. Jadi nilai opsi adalah 11,9048, lebih besar daripada nilai intrinsik 0. <strong>Jawaban:</strong> Call bernilai 11,9048 dan tidak dieksekusi dini. <strong>Latihan inti:</strong> Hitung nilai kelanjutan satu periode untuk call Amerika tanpa dividen dengan S<sub>0</sub> = 100, K = 90, u = 1,2, d = 0,8, dan R = 1,05, lalu bandingkan dengan nilai intrinsiknya.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini tidak mencakup saham yang membayar dividen; dividen dapat mengubah pertimbangan eksekusi dini call. Rumus Black–Scholes kontinu menjadi cakupan Buku 30, sedangkan pembahasan strategi dan paritas menjadi cakupan Buku 27 dan Buku 28.</p>

<h4>Keterkaitan</h4>
<p>Penerapan aturan node pada call mengandalkan rumus Subbab B serta peluang netral risiko dari model binomial. Perbandingan dengan put Amerika, yang dapat memiliki keputusan eksekusi dini berbeda, dibahas pada Subbab D dan E. Rujukan: [S1], [S2].</p>

<h4>Kesalahan umum</h4>
<p>Menganggap call harus dieksekusi segera karena saham berada di atas K. Nilai intrinsik positif tidak membuktikan eksekusi optimal; periksa nilai kelanjutan yang juga mencakup manfaat menunda pembayaran K.</p>

</details>

<details>
<summary><h3>D. Mengapa put Amerika berpeluang dieksekusi dini saat saham rendah</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menjelaskan mengapa put Amerika dapat lebih bernilai jika dieksekusi pada node dengan harga saham rendah. Pembaca dapat menguji keputusan tersebut dengan menghitung nilai intrinsik dan nilai kelanjutan.</p>

<h4>Poin bahasan</h4>
<p>Ketika harga saham jauh di bawah K, nilai intrinsik put meningkat. Jika pemegang mengeksekusi put, ia menerima K dengan menyerahkan saham bernilai rendah; penerimaan tersebut dapat diperoleh lebih awal daripada menunggu jatuh tempo. Menunggu tetap memiliki nilai karena saham mungkin turun lebih lanjut, tetapi manfaat itu harus dibandingkan dengan biaya menunda penerimaan K. Karena itu, eksekusi dini put bukan aturan otomatis: keputusan ditentukan oleh perbandingan pada node yang sedang dinilai.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk put Amerika, I<sub>t</sub> = max(K − S<sub>t</sub>, 0) dan C<sub>t</sub> = [pV<sub>up</sub> + (1 − p)V<sub>down</sub>]/R. Nilai pada node sebelum jatuh tempo adalah V<sub>t</sub> = max(I<sub>t</sub>, C<sub>t</sub>). Gunakan S<sub>t</sub> ≥ 0, K &gt; 0, R &gt; 0, serta peluang netral risiko 0 ≤ p ≤ 1; untuk pohon standar tanpa arbitrase berlaku d &lt; R &lt; u.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk menguji eksekusi dini: 1. Hitung I<sub>t</sub> = max(K − S<sub>t</sub>, 0). 2. Hitung p = (R − d)/(u − d). 3. Gunakan nilai opsi pada kedua node anak untuk memperoleh C<sub>t</sub>. 4. Pilih V<sub>t</sub> = max(I<sub>t</sub>, C<sub>t</sub>). Eksekusi dini optimal tepat ketika I<sub>t</sub> &gt; C<sub>t</sub>; jika nilainya sama, pemegang tidak berbeda secara nilai antara kedua pilihan.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Pada node put Amerika, S = 60 dan K = 100. Untuk periode berikutnya, u = 1,2, d = 0,8, dan R = 1,05. Peluang netral risiko p = (1,05 − 0,8)/(1,2 − 0,8) = 0,625. Harga saham berikutnya adalah 72 atau 48, sehingga payoff put masing-masing 28 dan 52. Nilai kelanjutan = [0,625(28) + 0,375(52)]/1,05 = 37/1,05 = 35,2381. Nilai intrinsik saat ini = 100 − 60 = 40. Karena 40 &gt; 35,2381, eksekusi dini optimal. <strong>Jawaban:</strong> Nilai put pada node adalah 40; pemegang sebaiknya mengeksekusi. <strong>Latihan inti:</strong> Untuk node put Amerika dengan S = 50, K = 100, u = 1,2, d = 0,8, dan R = 1,05, hitung nilai intrinsik serta nilai kelanjutan dengan payoff anak yang dihitung dari K = 100.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini tidak menyatakan bahwa setiap put dengan harga saham rendah harus dieksekusi; keputusan tetap bergantung pada parameter pohon dan nilai anak. Strategi opsi dan paritas tidak dibahas di sini karena menjadi cakupan Buku 27 dan Buku 28.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan aturan node Subbab B dan menjadi landasan bagi perhitungan penuh put dua dan tiga periode pada Subbab E. Konsep payoff dan diskonto juga berkaitan dengan matematika investasi dan nilai waktu uang. Rujukan: [S1], [S2], [S3], [S4].</p>

<h4>Kesalahan umum</h4>
<p>Menganggap harga saham rendah saja cukup untuk menetapkan eksekusi dini. Verifikasi tetap memerlukan perbandingan numerik I<sub>t</sub> dan C<sub>t</sub>, dengan nilai anak yang benar dan diskonto satu periode.</p>

</details>

<details>
<summary><h3>E. Contoh lengkap valuasi put Amerika dua dan tiga periode</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menghitung nilai put Amerika dua dan tiga periode dengan induksi mundur serta menandai node tempat eksekusi dini optimal. Pembaca dapat memeriksa setiap langkah melalui peluang netral risiko, payoff, diskonto, dan perbandingan nilai node.</p>

<h4>Poin bahasan</h4>
<p>Valuasi multi-periode dimulai dari payoff pada jatuh tempo, lalu bergerak mundur melalui seluruh node. Untuk opsi Amerika, setiap node sebelum jatuh tempo memerlukan dua hitungan: nilai kelanjutan dari nilai anak dan nilai intrinsik saat ini. Perhitungan berikut menggunakan parameter yang sama untuk pohon dua dan tiga periode agar pengaruh tambahan tanggal keputusan dapat dibandingkan secara langsung.</p>

<h4>Definisi &amp; notasi</h4>
<p>Gunakan S<sub>0</sub> = 100, K = 100, u = 1,2, d = 0,8, dan R = 1,05 per periode. Peluang netral risiko adalah p = (R − d)/(u − d) = 0,625, sedangkan 1 − p = 0,375. Harga saham pada node setelah j gerakan naik dalam t periode adalah S<sub>t,j</sub> = S<sub>0</sub>u<sup>j</sup>d<sup>t−j</sup>. Payoff put adalah max(K − S, 0), dan nilai pada node sebelum jatuh tempo adalah maksimum antara payoff langsung dan nilai kelanjutan.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Gunakan V<sub>N,j</sub> = max(K − S<sub>N,j</sub>, 0), lalu hitung mundur dengan V<sub>t,j</sub> = max(K − S<sub>t,j</sub>, [pV<sub>t+1,j+1</sub> + (1 − p)V<sub>t+1,j</sub>]/R). Prosedur: 1. Susun harga saham dan payoff pada seluruh node jatuh tempo. 2. Hitung nilai kelanjutan pada setiap node satu periode sebelumnya. 3. Bandingkan nilai kelanjutan dengan nilai intrinsik pada setiap node nonterminal. 4. Ulangi sampai memperoleh nilai di t = 0. 5. Catat node dengan nilai intrinsik lebih besar sebagai node eksekusi dini optimal.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Untuk pohon dua periode, harga saham pada jatuh tempo adalah 144, 96, dan 64; payoff put masing-masing 0, 4, dan 36. Pada t = 1, node S = 120 memiliki nilai intrinsik 0 dan nilai kelanjutan [0,625(0) + 0,375(4)]/1,05 = 1,4286, sehingga V = 1,4286. Node S = 80 memiliki nilai intrinsik 20 dan nilai kelanjutan [0,625(4) + 0,375(36)]/1,05 = 16,0/1,05 = 15,2381, sehingga V = 20 dan eksekusi dini optimal. Nilai awal adalah [0,625(1,4286) + 0,375(20)]/1,05 = 8,1633. Untuk pohon tiga periode, harga pada jatuh tempo adalah 172,8; 115,2; 76,8; dan 51,2, dengan payoff 0; 0; 23,2; dan 48,8. Pada t = 2, node S = 144 memiliki nilai kelanjutan 0 dan nilai intrinsik 0, jadi V = 0. Node S = 96 memiliki nilai kelanjutan [0,625(0) + 0,375(23,2)]/1,05 = 8,2857, lebih besar daripada nilai intrinsik 4, jadi V = 8,2857. Node S = 64 memiliki nilai kelanjutan [0,625(23,2) + 0,375(48,8)]/1,05 = 32,8/1,05 = 31,2381, lebih kecil daripada nilai intrinsik 36, jadi V = 36 dan eksekusi dini optimal. Pada t = 1, node S = 120 memiliki nilai kelanjutan [0,625(0) + 0,375(8,2857)]/1,05 = 2,9592, sehingga V = 2,9592. Node S = 80 memiliki nilai kelanjutan [0,625(8,2857) + 0,375(36)]/1,05 = 18,6786/1,05 = 17,7891, lebih kecil daripada nilai intrinsik 20, sehingga V = 20 dan eksekusi dini optimal. Nilai awal tiga periode adalah [0,625(2,9592) + 0,375(20)]/1,05 = 9,3495/1,05 = 8,9043. <strong>Jawaban:</strong> Nilai put Amerika dua periode adalah 8,1633, dengan eksekusi dini optimal pada node S = 80 di t = 1. Nilai put Amerika tiga periode adalah 8,9043, dengan eksekusi dini optimal pada node S = 64 di t = 2 dan S = 80 di t = 1. <strong>Latihan inti:</strong> Dengan S<sub>0</sub> = 100, K = 100, u = 1,2, d = 0,8, dan R = 1,05, hitung nilai put Amerika dua periode jika faktor naik diubah menjadi u = 1,25; tunjukkan payoff jatuh tempo, keputusan di t = 1, dan nilai awal.</p>

<h4>Batas Cakupan</h4>
<p>Contoh ini terbatas pada opsi put Amerika dalam pohon binomial dengan parameter tetap per periode dan tanpa dividen. Rumus Black–Scholes kontinu menjadi cakupan Buku 30; martingale berada pada cabang Probabilitas Buku 29; kalkulus stokastik kontinu menjadi cakupan jenjang lanjut. Strategi dan paritas menjadi cakupan Buku 27 dan Buku 28.</p>

<h4>Keterkaitan</h4>
<p>Contoh ini menggabungkan hak eksekusi pada Subbab A, aturan rekursif Subbab B, dan alasan ekonomi pada Subbab D. Pembaca sebaiknya menguasai payoff opsi, peluang netral risiko, serta diskonto bebas risiko sebelum mengerjakan latihan. Rujukan: [S1], [S2], [S3], [S4].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering terjadi adalah memakai nilai intrinsik pada satu node sebagai nilai anak tanpa memeriksa apakah node anak itu sendiri memenuhi keputusan eksekusi dini. Kesalahan lain adalah mencampur indeks node naik dan turun. Verifikasi setiap node dengan menuliskan harga saham, nilai intrinsik, nilai kelanjutan, dan nilai yang dipilih sebelum bergerak ke node sebelumnya.</p>

</details>
</details>

<details>
<summary><h2>Bab 11: Pengaruh dividen pada pohon binomial</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas cara memasukkan dividen hasil proporsional kontinu dan dividen tunai diskret ke dalam pohon binomial, termasuk dampaknya pada peluang netral risiko dan keputusan eksekusi dini. Pembahasan tetap pada model binomial; rumus Black–Scholes kontinu dan teori martingale berada di luar cakupan, sementara bab berikutnya dapat mengembangkan penggunaan pohon untuk penilaian derivatif lain.</p>

<details>
<summary><h3>A. Model dividen hasil proporsional kontinu q</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menjelaskan arti hasil dividen kontinu q dan memasukkannya ke dalam pertumbuhan saham pada satu langkah pohon binomial. Pembaca juga dapat menghitung peluang netral risiko ketika q diketahui.</p>

<h4>Poin bahasan</h4>
<p>Hasil dividen kontinu q memodelkan arus dividen sebagai proporsi tahunan terhadap nilai saham, bukan sebagai pembayaran tunai tetap pada satu tanggal. Dalam model ini, pemegang saham menerima dividen, sedangkan pemegang opsi beli tidak menerima dividen selama belum mengeksekusi. Karena itu, tingkat pertumbuhan ekspektasian harga saham di bawah ukuran netral risiko berkurang dari r menjadi r−q; harga saham tetap dapat naik atau turun menurut faktor u dan d pada tiap langkah.</p>

<h4>Definisi &amp; notasi</h4>
<p>Misalkan S<sub>t</sub>&gt;0 adalah harga saham pada waktu t, r adalah suku bunga bebas risiko kontinu konstan, q≥0 adalah hasil dividen kontinu konstan, dan h&gt;0 adalah panjang satu langkah waktu. Dalam satu langkah, harga saham bergerak ke uS atau dS, dengan u&gt;d&gt;0. Untuk pohon binomial nondegenerat, diperlukan d&lt;e<sup>(r−q)h</sup>&lt;u.</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Tetapkan S, u, d, r, q, dan h dalam satuan yang konsisten. 2. Hitung faktor pertumbuhan saham netral risiko e<sup>(r−q)h</sup>. 3. Hitung peluang netral risiko p*=(e<sup>(r−q)h</sup>−d)/(u−d), lalu periksa 0&lt;p*&lt;1. 4. Nilai klaim dengan mendiskontokan ekspektasi netral risiko menggunakan e<sup>−rh</sup>; q mengubah peluang, bukan tingkat diskonto bebas risiko.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Ambil S=100, u=1,10, d=0,90, r=0,05, q=0,02, dan h=1 tahun. Faktor pertumbuhan netral risiko adalah e<sup>0,03</sup>≈1,030454. Maka p*=(1,030454−0,90)/(1,10−0,90)=0,65227. Untuk call dengan K=100, nilai terminalnya 10 pada keadaan naik dan 0 pada keadaan turun, sehingga C=e<sup>−0,05</sup>[0,65227(10)+0,34773(0)]≈6,212. <strong>Jawaban:</strong> p*≈0,65227 dan nilai call≈6,212. <strong>Latihan inti:</strong> Dengan r=0,04, q=0,01, h=0,5, u=1,08, dan d=0,94, hitung p* dan periksa apakah berada di antara 0 dan 1.</p>

<h4>Batas Cakupan</h4>
<p>Bagian ini tidak menurunkan model dividen kontinu dari dinamika stokastik kontinu dan tidak membahas rumus Black–Scholes. Rumus Black–Scholes kontinu menjadi materi Buku 30, sedangkan kalkulus stokastik kontinu dibahas pada jenjang lanjut.</p>

<h4>Keterkaitan</h4>
<p>Prasyaratnya adalah pohon satu periode, replikasi, dan harga bebas arbitrase. Bagian B menurunkan penyesuaian peluang secara eksplisit; bagian C–F menerapkan perbedaan antara dividen hasil kontinu dan dividen tunai diskret. Rujukan: [S1], [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan pertama adalah menggunakan e<sup>rh</sup> dalam pembilang p* meskipun saham membayar hasil dividen q; verifikasi dengan memastikan pertumbuhan harga saham netral risiko adalah e<sup>(r−q)h</sup>. Kesalahan kedua adalah mendiskontokan dengan r−q; klaim tetap didiskontokan dengan r dalam kerangka ini.</p>

</details>

<details>
<summary><h3>B. Penyesuaian rumus p* menjadi (e^{(r-q)h} - d)/(u - d)</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat memperoleh rumus p* dengan menyamakan nilai saham saat ini dengan nilai harapan netral risiko satu langkah setelah memperhitungkan dividen hasil q. Pembaca dapat menguji syarat tanpa arbitrase yang menjamin p* merupakan probabilitas.</p>

<h4>Poin bahasan</h4>
<p>Peluang netral risiko bukan ramalan frekuensi kenaikan saham, melainkan bobot penilaian yang membuat harga berdiskonto menjadi konsisten dengan harga kini. Saham yang membayar hasil q memberikan total hasil kepada pemegang saham, sehingga harga sahamnya sendiri tumbuh pada laju netral risiko r−q. Memaksakan p* di luar interval [0,1] menandakan parameter pohon tidak memenuhi syarat tanpa arbitrase untuk model tersebut.</p>

<h4>Definisi &amp; notasi</h4>
<p>Gunakan S sebagai harga awal, uS dan dS sebagai harga akhir setelah satu langkah h, r sebagai suku bunga bebas risiko kontinu, serta q sebagai hasil dividen kontinu. p* adalah peluang netral risiko untuk keadaan naik; 1−p* adalah peluang untuk keadaan turun. Diasumsikan u&gt;d&gt;0 dan h&gt;0.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Dalam ukuran netral risiko, e<sup>−(r−q)h</sup>E*[S<sub>t+h</sub>]=S. Karena E*[S<sub>t+h</sub>]=p*uS+(1−p*)dS, diperoleh p*u+(1−p*)d=e<sup>(r−q)h</sup>, sehingga p*=(e<sup>(r−q)h</sup>−d)/(u−d). Syarat 0&lt;p*&lt;1 setara dengan d&lt;e<sup>(r−q)h</sup>&lt;u. Prosedur audit: 1. hitung e<sup>(r−q)h</sup>; 2. substitusikan u dan d; 3. evaluasi p* serta 1−p*; 4. substitusikan kembali untuk memeriksa p*u+(1−p*)d=e<sup>(r−q)h</sup>.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Ambil r=0,04, q=0,01, h=0,5, u=1,08, dan d=0,94. Faktor targetnya e<sup>(0,04−0,01)0,5</sup>=e<sup>0,015</sup>≈1,015113. Maka p*=(1,015113−0,94)/(1,08−0,94)=0,53652 dan 1−p*≈0,46348. Pemeriksaan: 0,53652(1,08)+0,46348(0,94)≈1,01511. <strong>Jawaban:</strong> p*≈0,53652; syarat tanpa arbitrase terpenuhi karena 0,94&lt;1,015113&lt;1,08. <strong>Latihan inti:</strong> Untuk r=0,03, q=0,01, h=1, u=1,10, dan d=0,95, hitung p* dan verifikasi persamaan nilai harapannya.</p>

<h4>Batas Cakupan</h4>
<p>Bagian ini tidak membahas pembuktian teorema umum ukuran martingale atau hubungan lengkap antara peluang fisik dan peluang netral risiko. Martingale menjadi milik cabang Probabilitas Buku 29; strategi serta paritas menjadi milik Buku 27 dan Buku 28.</p>

<h4>Keterkaitan</h4>
<p>Bagian ini menggunakan model dividen hasil kontinu dari A dan menjadi dasar penilaian opsi dengan q pada pohon. Perbandingan dengan pembayaran tunai diskret dilanjutkan pada C–E. Rujukan: [S1], [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menyebut p* sebagai peluang nyata bahwa saham naik. Verifikasi konsepnya dengan membedakan p* yang ditentukan oleh r, q, u, d, h dari peluang statistik yang memerlukan asumsi distribusi riil.</p>

</details>

<details>
<summary><h3>C. Perbandingan kasus call Amerika dengan dividen diskret</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat membedakan perlakuan dividen hasil kontinu dan dividen tunai diskret pada pohon binomial. Pembaca dapat menjelaskan mengapa pembayaran tunai menjelang tanggal ex-dividend dapat membuat eksekusi dini call Amerika layak dipertimbangkan.</p>

<h4>Poin bahasan</h4>
<p>Dividen tunai D pada tanggal tertentu menurunkan harga saham secara mekanis pada tanggal ex-dividend, dengan asumsi pasar ideal dan faktor lain tetap. Pemegang call yang belum mengeksekusi tidak menerima D; pemegang saham setelah mengeksekusi menjadi berhak atas dividen. Oleh sebab itu, call Amerika dapat memiliki nilai eksekusi dini menjelang tanggal ex-dividend, berbeda dari argumen tanpa dividen yang biasanya mendukung penundaan eksekusi call. Pembayaran tunai harus dimodelkan pada tanggalnya, bukan disamarkan sebagai q konstan tanpa pertimbangan kesesuaian.</p>

<h4>Definisi &amp; notasi</h4>
<p>D≥0 adalah dividen tunai yang dibayar pada tanggal ex-dividend; S<sub>cum</sub> adalah harga saham tepat sebelum tanggal itu dan S<sub>ex</sub> harga tepat setelah penyesuaian. Dalam pendekatan pohon sederhana, S<sub>ex</sub>=max(S<sub>cum</sub>−D,0). K adalah harga kesepakatan, dan nilai intrinsik call adalah max(S−K,0). Persamaan potongan mengasumsikan tidak ada perubahan pasar lain pada saat yang sama.</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Bangun pohon saham tanpa dividen sampai tepat sebelum tanggal ex-dividend. 2. Terapkan potongan tunai S<sub>ex</sub>=max(S<sub>cum</sub>−D,0) pada setiap simpul yang relevan. 3. Teruskan pohon sesudah tanggal tersebut dan nilai arus kas opsi secara mundur. 4. Pada simpul sebelum ex-dividend, bandingkan nilai eksekusi max(S<sub>cum</sub>−K,0) dengan nilai kelanjutan. Untuk call Amerika, nilai simpul adalah nilai terbesar dari keduanya.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Sebelum tanggal ex-dividend, S<sub>cum</sub>=110, dividen tunai D=5, dan K=100. Setelah penyesuaian, S<sub>ex</sub>=110−5=105. Misalkan dari simpul ex-dividend ke jatuh tempo ada satu langkah, u=1,10, d=0,90, r=0, dan p*=0,5. Nilai call terminal pada dua keadaan adalah max(105×1,10−100,0)=15,5 dan max(105×0,90−100,0)=0. Nilai kelanjutan di simpul ex-dividend adalah 0,5(15,5)+0,5(0)=7,75. Nilai intrinsik sebelum ex-dividend adalah 110−100=10, sehingga eksekusi sebelum ex-dividend lebih bernilai daripada kelanjutan dalam contoh ini. <strong>Jawaban:</strong> S<sub>ex</sub>=105; nilai kelanjutan=7,75; nilai eksekusi=10, maka eksekusi dini dipilih pada simpul tersebut. <strong>Latihan inti:</strong> Dengan S<sub>cum</sub>=108, D=3, K=100, u=1,10, d=0,90, r=0, dan p*=0,5, hitung nilai eksekusi serta nilai kelanjutan satu langkah setelah ex-dividend.</p>

<h4>Batas Cakupan</h4>
<p>Contoh ini menggunakan pendekatan pohon sederhana dan tidak memodelkan pajak, biaya transaksi, perubahan volatilitas, atau ketidakpastian besaran dividen. Strategi opsi serta paritas put-call tidak dibahas di sini dan menjadi materi Buku 27 dan Buku 28.</p>

<h4>Keterkaitan</h4>
<p>Prasyaratnya adalah pohon binomial dan induksi mundur. Bagian D memperinci pemeriksaan eksekusi dini menjelang ex-dividend; E memeriksa konsistensi potongan harga; F merangkum kondisi ketika hak Amerika bernilai material. Rujukan: [S1], [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan pertama adalah mengurangi D dari harga kesepakatan, bukan dari harga saham pada tanggal ex-dividend. Kesalahan kedua adalah membandingkan nilai intrinsik sebelum dividen dengan nilai kelanjutan yang masih memakai harga cum-dividend; verifikasi dengan menerapkan potongan D sebelum menghitung nilai kelanjutan.</p>

</details>

<details>
<summary><h3>D. Contoh perhitungan eksekusi dini call menjelang ex-dividend</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menghitung secara terpisah nilai eksekusi dan nilai kelanjutan call Amerika pada simpul tepat sebelum tanggal ex-dividend. Pembaca dapat mengambil keputusan berdasarkan perbandingan numerik yang dapat diaudit.</p>

<h4>Poin bahasan</h4>
<p>Eksekusi call mengubah pemegang opsi menjadi pemilik saham dengan membayar K. Menjelang ex-dividend, manfaat menerima D melalui kepemilikan saham harus dibandingkan dengan hilangnya nilai waktu opsi dan biaya pendanaan pembayaran K lebih awal. Perbandingan pada satu simpul memberi keputusan lokal yang jelas, tetapi pohon penuh diperlukan jika terdapat beberapa tanggal dan keadaan saham.</p>

<h4>Definisi &amp; notasi</h4>
<p>C<sub>Am</sub> adalah nilai call Amerika pada simpul; E=max(S<sub>cum</sub>−K,0) adalah nilai eksekusi segera. C<sub>cont</sub> adalah nilai kelanjutan yang dihitung dari harga setelah potongan dividen dan arus kas terminal. Untuk langkah setelah tanggal ex-dividend, u, d, dan p* menentukan keadaan saham serta bobot netral risikonya.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Gunakan C<sub>Am</sub>=max(E,C<sub>cont</sub>). Prosedur: 1. hitung S<sub>ex</sub>=max(S<sub>cum</sub>−D,0); 2. hitung harga saham pada simpul terminal S<sub>u</sub>=uS<sub>ex</sub> dan S<sub>d</sub>=dS<sub>ex</sub>; 3. hitung payoff terminal max(S<sub>u</sub>−K,0) dan max(S<sub>d</sub>−K,0); 4. hitung C<sub>cont</sub>=e<sup>−rh</sup>[p* C<sub>u</sub>+(1−p*)C<sub>d</sub>]; 5. bandingkan dengan E.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Misalkan tepat sebelum ex-dividend S<sub>cum</sub>=110, D=5, K=100, r=0, dan setelah tanggal ex-dividend tersisa satu langkah dengan u=1,10, d=0,90, p*=0,5. Harga setelah potongan adalah S<sub>ex</sub>=105. Harga terminal naik dan turun masing-masing 115,5 dan 94,5; payoff call masing-masing 15,5 dan 0. Maka C<sub>cont</sub>=0,5(15,5)+0,5(0)=7,75. Nilai eksekusi E=110−100=10. Jadi C<sub>Am</sub>=max(10,7,75)=10. <strong>Jawaban:</strong> Nilai eksekusi 10 lebih besar daripada nilai kelanjutan 7,75; eksekusi dini optimal pada simpul contoh. <strong>Latihan inti:</strong> Gunakan S<sub>cum</sub>=112, D=4, K=100, r=0, u=1,10, d=0,90, dan p*=0,5 untuk menghitung kedua nilai dan menentukan keputusan.</p>

<h4>Batas Cakupan</h4>
<p>Contoh ini tidak membuktikan aturan umum bahwa setiap call Amerika dengan dividen harus dieksekusi dini. Pohon multi-tanggal dengan kebijakan optimal pada semua simpul dapat dibahas terpisah; strategi dan paritas tetap menjadi materi Buku 27 dan Buku 28.</p>

<h4>Keterkaitan</h4>
<p>Bagian ini menerapkan perbandingan kasus pada C dan menggunakan penyesuaian peluang netral risiko pada B. Bagian E memeriksa konsistensi harga saham sebelum dan sesudah potongan dividen. Rujukan: [S1], [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menyatakan keputusan hanya dari adanya dividen, tanpa menghitung nilai kelanjutan. Verifikasi dengan menghitung payoff di kedua keadaan terminal, mengambil ekspektasi netral risiko, lalu membandingkannya langsung dengan nilai intrinsik.</p>

</details>

<details>
<summary><h3>E. Pemeriksaan konsistensi nilai saham setelah potongan dividen</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat memeriksa apakah penerapan dividen tunai pada pohon menghasilkan harga ex-dividend yang konsisten dengan asumsi model. Pembaca dapat mengidentifikasi nilai saham yang tidak masuk akal akibat pemotongan yang keliru.</p>

<h4>Poin bahasan</h4>
<p>Dalam model ideal, pembayaran dividen tunai memindahkan nilai dari perusahaan kepada pemegang saham dan menyebabkan penurunan harga saham sebesar D pada saat ex-dividend, dengan faktor lain tetap. Karena harga saham tidak boleh negatif, pohon sederhana yang memakai potongan langsung perlu membatasi nilai bawah pada nol atau menyatakan asumsi parameter yang mencegah harga negatif. Pemeriksaan ini menjaga agar payoff opsi dan peluang pada cabang berikutnya dihitung dari harga saham yang benar.</p>

<h4>Definisi &amp; notasi</h4>
<p>S<sub>cum</sub> adalah harga tepat sebelum saham diperdagangkan tanpa hak atas dividen; S<sub>ex</sub> adalah harga setelah hak dividen terlepas; D≥0 adalah dividen tunai. Dalam pendekatan penyesuaian langsung, S<sub>ex</sub>=max(S<sub>cum</sub>−D,0). Jika S<sub>cum</sub>≥D, penurunan model adalah S<sub>cum</sub>−S<sub>ex</sub>=D.</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Catat harga saham tiap simpul sebelum tanggal ex-dividend. 2. Kurangi D satu kali pada simpul yang terkena pembayaran, bukan pada setiap langkah pohon. 3. Pastikan S<sub>ex</sub>≥0 dan, bila S<sub>cum</sub>≥D, pastikan S<sub>cum</sub>−S<sub>ex</sub>=D. 4. Gunakan S<sub>ex</sub> sebagai dasar faktor u dan d untuk langkah berikutnya. 5. Periksa bahwa payoff opsi terminal memakai harga saham setelah penyesuaian tersebut.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Pada satu simpul, S<sub>cum</sub>=100 dan D=4. Maka S<sub>ex</sub>=max(100−4,0)=96. Penurunan harga adalah 100−96=4, tepat sama dengan D. Jika langkah berikutnya memakai u=1,10 dan d=0,90, harga cabang menjadi 105,6 dan 86,4; keduanya nonnegatif. <strong>Jawaban:</strong> Harga ex-dividend=96, penurunan=4, dan harga cabang berikutnya=105,6 serta 86,4; pemeriksaan konsisten. <strong>Latihan inti:</strong> Untuk S<sub>cum</sub>=50, D=3, u=1,08, dan d=0,92, hitung S<sub>ex</sub>, harga cabang naik-turun, dan verifikasi penurunan sebesar D.</p>

<h4>Batas Cakupan</h4>
<p>Pemeriksaan ini menggunakan pendekatan potongan langsung yang disederhanakan; penentuan harga pasar aktual setelah ex-dividend dapat dipengaruhi pajak, kondisi pasar, dan faktor lain. Valuasi dividen diskret dengan metode yang lebih rinci tidak mengubah cakupan utama pohon binomial pengantar dalam bab ini.</p>

<h4>Keterkaitan</h4>
<p>Bagian ini memeriksa langkah penyesuaian yang dipakai dalam C dan D, lalu mendukung pembahasan signifikansi hak Amerika pada F. Prasyaratnya adalah pemahaman tentang harga saham pada simpul pohon. Rujukan: [S1], [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan pertama adalah mengurangkan dividen dua kali, sekali dari harga saat ex-dividend dan sekali lagi dari harga cabang berikutnya. Kesalahan kedua adalah membiarkan S<sub>ex</sub> negatif; verifikasi dengan memeriksa batas nol dan menelusuri bahwa D diterapkan tepat satu kali.</p>

</details>

<details>
<summary><h3>F. Kapan dividen membuat hak Amerika bernilai positif signifikan</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat mengidentifikasi keadaan ketika hak eksekusi dini pada call Amerika berpotensi meningkatkan nilainya secara material dibandingkan hak Eropa. Pembaca dapat mendukung penilaian tersebut dengan membandingkan nilai eksekusi dan nilai kelanjutan pada simpul relevan.</p>

<h4>Poin bahasan</h4>
<p>Hak Amerika bernilai tambahan ketika terdapat peluang nyata bahwa eksekusi optimal sebelum jatuh tempo, bukan sekadar karena opsi berlabel Amerika. Untuk call, dividen tunai yang cukup besar menjelang ex-dividend dapat mendorong eksekusi karena pemegang saham hasil eksekusi berhak atas dividen, sedangkan pemegang call yang tetap memegang opsi tidak menerimanya. Dampaknya lebih mungkin material ketika opsi cukup dalam in-the-money dan manfaat dividen melebihi nilai waktu yang dikorbankan serta biaya membayar K lebih awal. Besarnya pengaruh harus ditentukan melalui perbandingan nilai pada pohon, bukan aturan verbal semata.</p>

<h4>Definisi &amp; notasi</h4>
<p>V<sub>Am</sub> adalah nilai opsi dengan hak eksekusi dini dan V<sub>Eu</sub> adalah nilai opsi yang hanya dapat dieksekusi pada jatuh tempo. Nilai tambahan hak Amerika adalah V<sub>Am</sub>−V<sub>Eu</sub>≥0 dalam model yang memungkinkan semua kebijakan Eropa bagi opsi Amerika. Pada simpul pra-ex-dividend, eksekusi layak bila E=max(S<sub>cum</sub>−K,0) melebihi C<sub>cont</sub>.</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung nilai Eropa dengan induksi mundur tanpa mengambil maksimum terhadap nilai eksekusi dini. 2. Hitung nilai Amerika pada simpul yang sama dengan V<sub>Am</sub>=max(E,C<sub>cont</sub>). 3. Telusuri apakah E&gt;C<sub>cont</sub> pada simpul yang dapat dicapai sebelum tanggal ex-dividend. 4. Ukur selisih V<sub>Am</sub>−V<sub>Eu</sub>; selisih positif menunjukkan nilai hak Amerika, sedangkan besarnya dinilai relatif terhadap harga opsi dan ketelitian parameter model.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Gunakan simpul pra-ex-dividend dengan S<sub>cum</sub>=110, D=5, K=100, r=0, u=1,10, d=0,90, dan p*=0,5 untuk satu langkah sesudah ex-dividend. Dari D, nilai kelanjutan adalah 7,75 dan nilai eksekusi adalah 10. Jika simpul ini merupakan keadaan awal yang pasti dan tidak ada waktu lain sebelum jatuh tempo, nilai call Eropa pada keadaan tersebut adalah 7,75, sedangkan nilai call Amerika adalah max(10,7,75)=10. Selisihnya 10−7,75=2,25. <strong>Jawaban:</strong> Dalam pohon satu simpul yang ditetapkan, hak Amerika menambah nilai 2,25 per saham karena eksekusi dini lebih menguntungkan. <strong>Latihan inti:</strong> Dengan nilai eksekusi 12 dan nilai kelanjutan 9,50 pada simpul pra-ex-dividend yang pasti, hitung nilai Amerika, nilai Eropa pada simpul itu, dan selisih keduanya.</p>

<h4>Batas Cakupan</h4>
<p>Bagian ini tidak menetapkan ambang universal “dividen besar” karena keputusan bergantung pada harga saham, K, waktu, suku bunga, volatilitas yang tercermin pada u dan d, serta struktur pohon. Paritas opsi dan strategi perdagangan terkait menjadi materi Buku 27 dan Buku 28; Black–Scholes kontinu menjadi materi Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Bagian ini merangkum perbandingan eksekusi pada C dan D serta pemeriksaan harga pada E. Pembaca dapat meneruskan penerapan pohon binomial pada penilaian opsi Amerika dan produk derivatif lain. Rujukan: [S1], [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan pertama adalah menyimpulkan bahwa setiap dividen membuat nilai hak Amerika signifikan; verifikasi dengan menguji apakah eksekusi dini benar-benar mengalahkan kelanjutan pada simpul yang dapat dicapai. Kesalahan kedua adalah menyamakan nilai opsi Amerika dengan payoff intrinsik; nilai Amerika adalah maksimum nilai eksekusi dan nilai kelanjutan, bukan nilai intrinsik saja.</p>

</details>

</details>

<details>
<summary><h2>Bab 12: Parameterisasi u dan d (Cox-Ross-Rubinstein)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan penentuan faktor naik dan turun dalam pohon Cox-Ross-Rubinstein (CRR), termasuk keselarasan dengan volatilitas, rekombinasi, dan pemeriksaan peluang netral risiko. Pembahasan dibatasi pada parameterisasi pohon; hasilnya menjadi masukan bagi penetapan harga opsi binomial pada bab berikutnya.</p>

<details>
<summary><h3>A. Rumus u = e^{sigma sqrt(h)} dan d = 1/u</h3></summary>

<p><strong>Brief:</strong> Menetapkan ukuran gerak naik dan turun harga saham per langkah CRR dari volatilitas dan panjang interval waktu.</p>

<h4>Tujuan</h4>
<p>Pembaca dapat menghitung u dan d dari volatilitas tahunan serta panjang satu langkah, lalu memeriksa bahwa kedua faktor tersebut positif dan memenuhi ud = 1.</p>

<h4>Poin bahasan</h4>
<p>Dalam CRR, harga saham pada satu langkah berubah dari S menjadi Su atau Sd. Parameterisasi simetris pada skala logaritma menetapkan ln(u) = σ√h dan ln(d) = −σ√h; karena itu gerak naik dan turun memiliki besar yang sama pada skala log, meskipun persentase perubahan harga tidak simetris. Parameter ini menentukan geometri pohon, tetapi bukan peluang terjadinya setiap gerak.</p>

<h4>Definisi &amp; notasi</h4>
<p>S adalah harga saham saat ini, u faktor kenaikan per langkah, d faktor penurunan per langkah, σ volatilitas tahunan dalam satuan desimal, dan h panjang satu langkah dalam tahun. Untuk σ &gt; 0 dan h &gt; 0, u = e^{σ√h} &gt; 1 dan d = 1/u = e^{−σ√h} &lt; 1, sehingga ud = 1.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Gunakan u = e^{σ√h} dan d = e^{−σ√h} = 1/u. Langkah hitung: 1. Ubah volatilitas ke desimal dan waktu ke tahun. 2. Hitung x = σ√h. 3. Hitung u = e^x dan d = e^{−x}. 4. Verifikasi ud ≈ 1, dengan toleransi pembulatan yang sesuai.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Misalkan σ = 20% = 0,20 dan h = 0,25 tahun. Maka x = 0,20√0,25 = 0,10; u = e^0,10 ≈ 1,10517 dan d = e^−0,10 ≈ 0,90484. Pemeriksaan: ud = e^0,10e^−0,10 = 1. <strong>Jawaban:</strong> u ≈ 1,10517 dan d ≈ 0,90484. <strong>Latihan inti:</strong> Untuk σ = 30% dan h = 0,25 tahun, hitung u dan d serta verifikasi ud = 1.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini tidak membahas penentuan harga opsi, strategi replikasi, atau rumus Black–Scholes kontinu. Black–Scholes dibahas dalam Buku 30; strategi terkait termasuk cakupan Buku 27 dan Buku 28.</p>

<h4>Keterkaitan</h4>
<p>Prasyaratnya adalah pemahaman tentang volatilitas tahunan dan pengukuran waktu dalam tahun. Subbab B menjelaskan keselarasan varians, sedangkan subbab D memeriksa sifat pohon. Rumus parameterisasi CRR dapat dirujuk pada [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan pertama adalah memasukkan 20 sebagai volatilitas, bukan 0,20; periksa bahwa σ dinyatakan sebagai desimal. Kesalahan kedua adalah menetapkan d = 1 − u; verifikasi yang benar ialah d = 1/u dan ud = 1.</p>

</details>

<details>
<summary><h3>B. Menyelaraskan varians pohon dengan volatilitas tahunan sigma</h3></summary>

<p><strong>Brief:</strong> Menghubungkan jarak antarcabang CRR dengan varians log-return yang ditargetkan dari volatilitas tahunan.</p>

<h4>Tujuan</h4>
<p>Pembaca dapat menunjukkan bahwa log-return satu langkah CRR memiliki varians σ²h, serta mengubah volatilitas tahunan menjadi skala volatilitas untuk interval langkah tertentu.</p>

<h4>Poin bahasan</h4>
<p>Log-return CRR satu langkah hanya dapat bernilai +σ√h atau −σ√h. Dengan peluang setengah pada masing-masing cabang untuk tujuan pengukuran varians, rata-rata log-return adalah nol dan variansnya σ²h. Parameterisasi ini mencocokkan skala variasi logaritmik per langkah dengan volatilitas tahunan; hal itu tidak berarti peluang netral risiko sama dengan satu perdua.</p>

<h4>Definisi &amp; notasi</h4>
<p>X = ln(S_{t+h}/S_t) adalah log-return satu langkah, σ adalah volatilitas tahunan, dan h adalah pecahan tahun. Untuk dua nilai X = ±σ√h dengan bobot sama, Var(X) = σ²h. Volatilitas langkah yang bersesuaian adalah σ√h; volatilitas tahunan diperoleh dengan membagi simpangan baku langkah dengan √h.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Var(X) = ½(σ√h)² + ½(−σ√h)² = σ²h. Langkah hitung: 1. Tetapkan σ dalam satuan tahunan. 2. Hitung h dalam tahun. 3. Hitung simpangan baku log-return langkah σ√h. 4. Kuadratkan hasilnya untuk memperoleh varians langkah σ²h. 5. Jangan menyamakan bobot varians ini dengan peluang netral risiko p*.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Untuk σ = 0,24 dan h = 0,25 tahun, simpangan baku log-return satu langkah adalah 0,24√0,25 = 0,12. Variansnya = 0,12² = 0,0144; perhitungan tahunan memberi σ²h = 0,24² × 0,25 = 0,0144. <strong>Jawaban:</strong> Simpangan baku langkah = 0,12 dan varians langkah = 0,0144. <strong>Latihan inti:</strong> Untuk σ = 0,16 dan h = 0,5 tahun, hitung simpangan baku log-return dan varians satu langkah.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini tidak membahas estimasi statistik volatilitas dari deret historis atau inferensi volatilitas tersirat dari harga opsi. Martingale termasuk cabang Probabilitas Buku 29; kalkulus stokastik kontinu termasuk jenjang lanjut, sedangkan Black–Scholes kontinu dibahas dalam Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Prasyaratnya adalah definisi varians dan log-return. Subbab A memberikan faktor gerak yang menghasilkan varians ini; subbab C membandingkannya dengan parameterisasi alternatif. Rujukan tentang model binomial dan volatilitas adalah [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum adalah memakai σh sebagai simpangan baku langkah; skala yang benar adalah σ√h. Periksa varians melalui kuadrat simpangan baku dan pastikan hasilnya sama dengan σ²h.</p>

</details>

<details>
<summary><h3>C. Perbandingan singkat terhadap pohon Jarrow-Rudd</h3></summary>

<p><strong>Brief:</strong> Membedakan CRR dari parameterisasi Jarrow–Rudd berdasarkan penempatan drift dan peluang cabang.</p>

<h4>Tujuan</h4>
<p>Pembaca dapat mengidentifikasi perbedaan pokok CRR dan Jarrow–Rudd serta menghitung faktor cabang Jarrow–Rudd pada satu langkah dengan peluang sama.</p>

<h4>Poin bahasan</h4>
<p>CRR menggunakan u = e^{σ√h}, d = e^{−σ√h}, lalu menentukan peluang netral risiko dari tingkat pertumbuhan bebas risiko. Dalam bentuk Jarrow–Rudd sederhana tanpa dividen, drift tingkat bebas risiko dikurangi setengah varians ditempatkan pada kedua faktor cabang, sementara peluang cabang ditetapkan ½. Kedua konstruksi menargetkan perilaku volatilitas langkah, tetapi tidak boleh mencampur faktor cabang dari satu skema dengan peluang dari skema lain.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk Jarrow–Rudd, dengan suku bunga kontinu r, volatilitas σ, dan interval h, gunakan u_{JR} = e^{(r−σ²/2)h+σ√h}, d_{JR} = e^{(r−σ²/2)h−σ√h}, serta peluang cabang ½. Rumus ini mengasumsikan tidak ada dividen dan tingkat suku bunga konstan sepanjang langkah; CRR menggunakan faktor pada subbab A.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Langkah hitung: 1. Hitung a = (r−σ²/2)h dan b = σ√h. 2. Hitung u_{JR} = e^{a+b} dan d_{JR} = e^{a−b}. 3. Tetapkan peluang cabang ½. 4. Bandingkan dengan CRR, yang menghitung p* = (e^{rh}−d)/(u−d). Pada JR, u_{JR}d_{JR} = e^{2(r−σ²/2)h}, yang umumnya bukan 1.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Ambil r = 0,04, σ = 0,20, dan h = 0,25. Maka a = (0,04−0,20²/2) × 0,25 = 0,005 dan b = 0,20√0,25 = 0,10. Jadi u_{JR} = e^0,105 ≈ 1,11071 dan d_{JR} = e^−0,095 ≈ 0,90937, dengan peluang masing-masing 0,5. <strong>Jawaban:</strong> u_{JR} ≈ 1,11071, d_{JR} ≈ 0,90937, dan peluang cabang = 0,5. <strong>Latihan inti:</strong> Untuk r = 0,06, σ = 0,30, dan h = 0,25, hitung u_{JR}, d_{JR}, serta peluang cabangnya.</p>

<h4>Batas Cakupan</h4>
<p>Perbandingan ini tidak membahas keunggulan konvergensi numerik, kalibrasi lanjutan, atau pembuktian limit kontinu. Rumus Black–Scholes kontinu berada pada Buku 30; martingale dibahas dalam cabang Probabilitas Buku 29.</p>

<h4>Keterkaitan</h4>
<p>Prasyaratnya adalah rumus CRR pada subbab A dan konsep varians pada subbab B. Subbab D kembali memeriksa syarat peluang netral risiko CRR. Pembahasan model binomial dan Jarrow–Rudd dapat ditelusuri pada [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan yang perlu dihindari adalah memakai peluang ½ Jarrow–Rudd bersama faktor u dan d CRR tanpa alasan. Verifikasi skema dengan memeriksa bahwa seluruh pasangan faktor dan peluang berasal dari parameterisasi yang sama.</p>

</details>

<details>
<summary><h3>D. Verifikasi rekombinasi dan kestabilan numerik p*</h3></summary>

<p><strong>Brief:</strong> Memastikan pohon CRR kembali bertemu pada simpul yang sama dan peluang netral risiko berada dalam rentang tanpa arbitrase serta dapat dihitung dengan stabil.</p>

<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan sifat rekombinasi CRR, memeriksa syarat 0 &lt; p* &lt; 1, dan mengenali risiko pembatalan numerik pada perhitungan peluang.</p>

<h4>Poin bahasan</h4>
<p>Rekombinasi terjadi karena urutan naik-lalu-turun dan turun-lalu-naik menghasilkan faktor kumulatif yang sama, ud = du = 1. Untuk satu langkah dengan tingkat bebas risiko kontinu r, peluang netral risiko p* menimbang harga saham akhir agar nilai harapan diskonto sesuai dengan harga saat ini. Syarat d &lt; e^{rh} &lt; u menjamin p* berada di antara nol dan satu; jika batasnya hampir berimpit, hasil hitung p* rentan terhadap galat pembulatan.</p>

<h4>Definisi &amp; notasi</h4>
<p>p* = (e^{rh}−d)/(u−d) adalah peluang netral risiko satu langkah tanpa dividen, r adalah suku bunga kontinu konstan, dan h adalah interval waktu dalam tahun. Syarat tanpa arbitrase pada pohon adalah d &lt; e^{rh} &lt; u. Nilai p* bukan peluang historis atau ramalan frekuensi gerak harga.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Gunakan p* = (e^{rh}−d)/(u−d). Langkah hitung: 1. Hitung g = e^{rh}. 2. Verifikasi d &lt; g &lt; u. 3. Hitung p* dan q* = 1−p*. 4. Periksa 0 &lt; p* &lt; 1 serta p*u + (1−p*)d = g. 5. Untuk angka kecil, hitung g−1 dengan expm1(rh); hitung u−d sebagai expm1(σ√h) + [−expm1(−σ√h)] agar pengurangan dua bilangan dekat satu lebih stabil.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Ambil r = 0,05, σ = 0,20, h = 0,25. Dari CRR, u = e^0,10 ≈ 1,10517, d = e^−0,10 ≈ 0,90484, dan g = e^0,0125 ≈ 1,01258. Syarat terpenuhi: 0,90484 &lt; 1,01258 &lt; 1,10517. Maka p* = (1,01258−0,90484)/(1,10517−0,90484) ≈ 0,5376; pemeriksaan rata-rata tertimbang memberi p*u + (1−p*)d ≈ 1,01258. <strong>Jawaban:</strong> p* ≈ 0,5376 dan 1−p* ≈ 0,4624, keduanya berada dalam (0,1). <strong>Latihan inti:</strong> Dengan r = 0,03, σ = 0,25, dan h = 0,5, hitung u, d, p*, lalu periksa syarat tanpa arbitrase.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini tidak membahas pembuktian umum teorema tanpa arbitrase, konstruksi martingale, atau strategi transaksi. Martingale dibahas dalam cabang Probabilitas Buku 29; strategi terkait termasuk cakupan Buku 27 dan Buku 28.</p>

<h4>Keterkaitan</h4>
<p>Prasyaratnya adalah parameterisasi CRR pada subbab A dan sifat pohon pada subbab B. Syarat p* yang terverifikasi digunakan dalam contoh kalibrasi subbab E dan penetapan harga pada bab berikutnya. Rujukan yang relevan adalah [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan pertama adalah menganggap p* sebagai peluang aktual; verifikasi maknanya melalui persamaan harga harapan di bawah ukuran netral risiko. Kesalahan kedua adalah menerima p* di luar [0,1]; periksa kembali syarat d &lt; e^{rh} &lt; u sebelum menghitung harga.</p>

</details>

<details>
<summary><h3>E. Contoh kalibrasi u, d, dan p* dari data pasar</h3></summary>

<p><strong>Brief:</strong> Mengubah kuotasi volatilitas, suku bunga, dan horizon menjadi parameter CRR yang siap digunakan untuk membangun pohon harga.</p>

<h4>Tujuan</h4>
<p>Pembaca dapat menghitung u, d, dan p* dari input pasar yang ditentukan, serta menyajikan pemeriksaan rekombinasi dan tanpa arbitrase dengan pembulatan yang transparan.</p>

<h4>Poin bahasan</h4>
<p>Kalibrasi contoh ini memakai volatilitas tahunan dan suku bunga bebas risiko kontinu yang dianggap konstan selama satu langkah. Harga saham spot menentukan skala simpul pohon, tetapi tidak mengubah u, d, atau p* dalam model tanpa dividen. Hasilnya adalah parameter model bersyarat pada input, bukan estimasi yang bebas dari ketidakpastian atau biaya transaksi.</p>

<h4>Definisi &amp; notasi</h4>
<p>Misalkan S₀ adalah harga spot, σ volatilitas tahunan, r suku bunga kontinu, dan h horizon satu langkah dalam tahun. Faktor CRR ialah u = e^{σ√h}, d = e^{−σ√h}; peluang netral risiko tanpa dividen ialah p* = (e^{rh}−d)/(u−d). Input harus memenuhi σ &gt; 0, h &gt; 0, dan d &lt; e^{rh} &lt; u.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Langkah hitung: 1. Nyatakan σ, r, dan h dalam satuan yang konsisten. 2. Hitung x = σ√h, kemudian u = e^x dan d = e^−x. 3. Hitung g = e^{rh}. 4. Periksa d &lt; g &lt; u. 5. Hitung p* = (g−d)/(u−d) dan verifikasi p*u + (1−p*)d = g. 6. Jika diperlukan, harga cabang berikutnya adalah S₀u dan S₀d.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Sebagai ilustrasi input pasar, ambil S₀ = 100, volatilitas tahunan σ = 24% = 0,24, suku bunga kontinu r = 4% = 0,04, dan h = 0,5 tahun. Diperoleh x = 0,24√0,5 ≈ 0,1697066, sehingga u = e^x ≈ 1,18494 dan d = e^−x ≈ 0,84392. Faktor pertumbuhan bebas risiko g = e^{0,04×0,5} = e^0,02 ≈ 1,02020; syarat 0,84392 &lt; 1,02020 &lt; 1,18494 terpenuhi. Maka p* = (1,02020−0,84392)/(1,18494−0,84392) ≈ 0,5169. Harga cabang naik dan turun kira-kira 100 × 1,18494 = 118,494 serta 100 × 0,84392 = 84,392. <strong>Jawaban:</strong> u ≈ 1,18494, d ≈ 0,84392, dan p* ≈ 0,5169; peluang komplemennya ≈ 0,4831. <strong>Latihan inti:</strong> Untuk S₀ = 80, σ = 18%, r = 3%, dan h = 0,25 tahun, hitung u, d, p*, serta harga kedua cabang.</p>

<h4>Batas Cakupan</h4>
<p>Contoh ini tidak mengestimasi volatilitas dari data historis, tidak mengkalibrasi volatilitas tersirat dari opsi, dan tidak memasukkan dividen, biaya transaksi, atau suku bunga berubah-ubah. Rumus Black–Scholes kontinu dibahas dalam Buku 30; strategi dan paritas termasuk cakupan Buku 27 dan Buku 28.</p>

<h4>Keterkaitan</h4>
<p>Prasyaratnya adalah rumus u dan d pada subbab A serta pemeriksaan p* pada subbab D. Parameter terkalibrasi dapat digunakan pada pohon multi-periode dan pemeriksaan opsi Eropa berlawanan Amerika dalam cakupan buku ini. Rujukan untuk model binomial dan instrumen derivatif adalah [S1] dan [S2]; konsep nilai waktu uang dapat ditunjang oleh [S3] dan [S4].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum adalah memasukkan suku bunga 4 sebagai 4, bukan 0,04, atau memasukkan horizon enam bulan sebagai 6, bukan 0,5 tahun. Verifikasi satuan, urutan d &lt; e^{rh} &lt; u, dan persamaan rata-rata tertimbang sebelum memakai parameter untuk penetapan harga.</p>

</details>
</details>

<details>
<summary><h2>Bab 13: Pengecekan konvergensi saat jumlah langkah diperbesar</h2></summary>

<p><strong>Catatan:</strong> Bab ini memeriksa bagaimana harga opsi binomial berubah ketika jumlah langkah diperbesar, dengan perhatian pada pengaruh diskretisasi dan osilasi ganjil-genap. Pembahasan tetap pada model binomial dan pendekatan numeriknya; bab berikutnya dapat meneruskan evaluasi model tanpa mengembangkan rumus Black–Scholes.</p>

<details>
<summary><h3>A. Perilaku harga binomial dari N = 1, 2, 5, hingga 50</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menghitung harga opsi Eropa dengan rekurensi binomial untuk beberapa nilai N dan membandingkan hasilnya. Pembaca juga dapat memeriksa apakah perubahan harga sejalan dengan penyempitan jarak waktu antarlangkah.</p>

<h4>Poin bahasan</h4>
<p>Dalam pohon Cox–Ross–Rubinstein, kenaikan N memperkecil panjang setiap langkah waktu dan menyesuaikan faktor naik-turun agar skala perubahan harga tetap sebanding. Harga opsi tidak harus berubah secara monoton: letak harga kesepakatan relatif terhadap harga-harga terminal yang mungkin dapat membuat hasil untuk N tertentu sedikit lebih tinggi atau lebih rendah. Perbandingan yang layak menggunakan parameter dasar, jangka waktu, dan jenis opsi yang sama pada setiap N.</p>

<h4>Definisi &amp; notasi</h4>
<p>Gunakan \(S_0\) sebagai harga aset saat ini, \(K\) sebagai harga kesepakatan, \(T\) sebagai jatuh tempo dalam tahun, \(r\) sebagai suku bunga bebas risiko majemuk kontinu, dan \(\sigma\) sebagai volatilitas tahunan. Untuk N langkah, \(\Delta t=T/N\), \(u=e^{\sigma\sqrt{\Delta t}}\), \(d=1/u\), dan \(p=(e^{r\Delta t}-d)/(u-d)\). Syarat tanpa arbitrase model adalah \(d&lt;e^{r\Delta t}&lt;u\), sehingga \(0&lt;p&lt;1\).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Harga terminal pada simpul dengan j kenaikan adalah \(S_{N,j}=S_0u^jd^{N-j}\). Untuk opsi beli Eropa, \(V_{N,j}=\max(S_{N,j}-K,0)\), lalu hitung mundur dengan \(V_{i,j}=e^{-r\Delta t}[pV_{i+1,j+1}+(1-p)V_{i+1,j}]\). Prosedur yang dapat diaudit: 1. tetapkan \(S_0,K,T,r,\sigma\); 2. pilih N dan hitung \(\Delta t,u,d,p\); 3. hitung seluruh nilai terminal; 4. lakukan rekurensi mundur sampai \(V_{0,0}\); 5. ulangi untuk N = 1, 2, 5, dan 50 dengan parameter yang sama. Untuk N = 1, 2, dan 5, jumlah terminal yang perlu diperiksa masih dapat ditulis langsung; pada N = 50 rekurensi lebih praktis daripada menuliskan seluruh lintasan.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Ambil \(S_0=100\), \(K=100\), \(T=1\), \(r=0\), \(\sigma=0{,}20\), dan N = 1. Maka \(u=e^{0{,}2}=1{,}221403\), \(d=e^{-0{,}2}=0{,}818731\), dan \(p=(1-d)/(u-d)=0{,}450166\). Nilai opsi terminal saat naik adalah \(100u-100=22{,}1403\), sedangkan saat turun adalah 0. Dengan demikian \(V_0=p(22{,}1403)+(1-p)(0)=9{,}9668\). <strong>Jawaban:</strong> harga opsi untuk N = 1 adalah sekitar 9,9668. Untuk N = 2, 5, dan 50, terapkan prosedur yang sama; angka hasil harus dihitung dari rekurensi, bukan dengan membandingkan satu lintasan saja. <strong>Latihan inti:</strong> Dengan parameter contoh, hitung \(u,d,p\) dan harga opsi untuk N = 2; bulatkan hasil akhir menjadi empat angka desimal.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini tidak menurunkan rumus Black–Scholes atau membahas batas kontinu secara analitis; pembahasan rumus Black–Scholes menjadi bagian Buku 30. Paritas opsi dan strategi transaksi berada di Buku 27 dan Buku 28.</p>

<h4>Keterkaitan</h4>
<p>Prasyaratnya adalah pohon satu periode, pohon multi-periode, replikasi, serta peluang netral risiko. Hasil perhitungan menjadi bahan untuk membaca osilasi pada Subbab B dan alasan pendekatan kontinu pada Subbab C. Rujukan: [S1], [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan pertama adalah mengganti N tanpa menyesuaikan \(u,d,p\) dan \(\Delta t\); hal itu berarti mengubah model, bukan sekadar memperhalus pohon. Kesalahan kedua adalah menganggap hasil harus selalu naik atau selalu turun: verifikasi harga dengan menghitung ulang nilai terminal dan rekurensi mundur untuk setiap N.</p>

</details>

<details>
<summary><h3>B. Fenomena osilasi ganjil-genap di sekitar harga wajar</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menjelaskan mengapa harga hasil N ganjil dan N genap dapat bergantian berada di sisi berbeda dari nilai pendekatan. Pembaca dapat membedakan osilasi numerik akibat grid terminal dari kesalahan dalam rumus replikasi.</p>

<h4>Poin bahasan</h4>
<p>Pada pohon binomial, harga terminal hanya menempati sejumlah titik diskret. Ketika N berubah dari genap ke ganjil, posisi \(K\) relatif terhadap titik-titik terminal dapat berubah, sehingga titik yang berada di sekitar batas pembayaran opsi berpindah sisi. Karena fungsi pembayaran opsi beli memiliki tekukan di \(K\), perubahan penempatan tersebut dapat menghasilkan osilasi kecil pada harga. Ini bukan arbitrase: setiap pohon tetap dinilai konsisten dengan peluang netral risiko dan diskonto yang digunakan.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk opsi beli, fungsi pembayaran terminal adalah \(g(S_T)=\max(S_T-K,0)\), dengan perubahan kemiringan pada \(S_T=K\). Sebut \(V_N\) harga model dengan N langkah dan \(V_\ast\) nilai acuan atau batas pendekatan yang dipakai untuk perbandingan. Selisih \(e_N=V_N-V_\ast\) dapat berganti tanda; istilah osilasi di sini merujuk pada perubahan tanda atau arah selisih tersebut, bukan pada gerak harga aset di pasar.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung \(V_N\) menggunakan \(V_{i,j}=e^{-r\Delta t}[pV_{i+1,j+1}+(1-p)V_{i+1,j}]\), lalu catat \(e_N=V_N-V_\ast\). Langkah pemeriksaan: 1. hitung harga untuk beberapa N berurutan; 2. catat apakah N ganjil atau genap; 3. bandingkan tanda \(e_N\); 4. periksa kembali simpul terminal terdekat dengan K; 5. pastikan \(0&lt;p&lt;1\) untuk setiap N. Apabila nilai acuan tidak tersedia, bandingkan perubahan \(V_N-V_{N-1}\) dan jangan menyebutnya selisih terhadap harga wajar.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Misalkan dua hasil dari tabel perhitungan yang sama adalah \(V_4=9{,}80\) dan \(V_5=10{,}10\), sedangkan nilai acuan yang ditetapkan untuk latihan adalah \(V_\ast=10{,}00\). Maka \(e_4=9{,}80-10{,}00=-0{,}20\), sedangkan \(e_5=10{,}10-10{,}00=0{,}10\). Tanda selisih berubah ketika N berubah dari genap menjadi ganjil; hasil ini menunjukkan pola osilasi pada data contoh, bukan klaim harga untuk parameter tertentu. <strong>Jawaban:</strong> \(V_4\) berada 0,20 di bawah acuan dan \(V_5\) berada 0,10 di atas acuan. <strong>Latihan inti:</strong> Untuk \(V_6=9{,}96\), \(V_7=10{,}03\), dan \(V_\ast=10{,}00\), hitung \(e_6\) dan \(e_7\), lalu nyatakan apakah tanda selisih berganti.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini tidak membahas koreksi galat tingkat lanjut atau teknik penghalusan numerik. Pembahasan martingale berada di cabang Probabilitas Buku 29; kalkulus stokastik kontinu berada pada jenjang lanjut.</p>

<h4>Keterkaitan</h4>
<p>Prasyaratnya adalah penghitungan harga pada Subbab A dan pemahaman pembayaran opsi Eropa. Pemeriksaan posisi K terhadap simpul terminal melengkapi penjelasan intuitif pada Subbab C. Rujukan: [S1], [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan pertama adalah menyimpulkan bahwa pergantian tanda selisih berarti arbitrase; verifikasi bahwa harga tetap berasal dari rekurensi tanpa arbitrase. Kesalahan kedua adalah menganggap setiap model pasti menunjukkan pola ganjil-genap yang teratur; periksa simpul terminal dan parameter sebelum menyimpulkan pola.</p>

</details>

<details>
<summary><h3>C. Alasan matematis pendekatan ke nilai kontinu secara intuitif</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menjelaskan secara intuitif hubungan antara langkah waktu yang makin kecil dan perubahan harga aset yang makin halus. Pembaca dapat mengidentifikasi asumsi yang diperlukan agar perbandingan lintas-N bermakna.</p>

<h4>Poin bahasan</h4>
<p>Ketika N bertambah dengan T tetap, \(\Delta t=T/N\) mengecil. Dalam pohon CRR, \(u=e^{\sigma\sqrt{\Delta t}}\) dan \(d=e^{-\sigma\sqrt{\Delta t}}\) makin dekat ke satu, sementara banyaknya langkah meningkat; ukuran perubahan tiap langkah turun, tetapi gabungan perubahan sepanjang umur opsi tetap mempertahankan skala volatilitas yang ditentukan. Karena itu distribusi hasil terminal dalam model diskret dapat makin menyerupai suatu pendekatan kontinu. Intuisi ini tidak menyatakan bahwa setiap nilai N memberikan harga yang sama atau bahwa seluruh asumsi model pasar nyata otomatis terpenuhi.</p>

<h4>Definisi &amp; notasi</h4>
<p>Dengan T dan \(\sigma\) tetap, \(\Delta t=T/N\) dan perubahan logaritmik satu langkah adalah \(\ln u=\sigma\sqrt{\Delta t}\), \(\ln d=-\sigma\sqrt{\Delta t}\). Dalam N langkah, jumlah kuadrat ukuran perubahan logaritmik pada setiap langkah adalah \(N\sigma^2\Delta t=\sigma^2T\). Besaran ini menerangkan secara intuitif mengapa skala penyebaran kumulatif tidak hilang saat N diperbesar.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Gunakan \(u=e^{\sigma\sqrt{T/N}}\), \(d=e^{-\sigma\sqrt{T/N}}\), dan \(p=(e^{rT/N}-d)/(u-d)\). Untuk memeriksa intuisi: 1. hitung \(\Delta t\) untuk dua nilai N; 2. hitung \(\ln u\); 3. hitung \(N(\ln u)^2\); 4. bandingkan hasil dengan \(\sigma^2T\); 5. bandingkan pula harga opsi dari rekurensi, tanpa menganggap kesamaan tepat pada N terbatas.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Ambil \(T=1\), \(\sigma=0{,}20\), dan bandingkan N = 1 dengan N = 4. Untuk N = 1, \(\Delta t=1\), \(\ln u=0{,}20\), sehingga \(N(\ln u)^2=1(0{,}20)^2=0{,}04\). Untuk N = 4, \(\Delta t=0{,}25\), \(\ln u=0{,}20\sqrt{0{,}25}=0{,}10\), sehingga \(N(\ln u)^2=4(0{,}10)^2=0{,}04\). Keduanya sama dengan \(\sigma^2T=(0{,}20)^2(1)=0{,}04\). <strong>Jawaban:</strong> ukuran perubahan logaritmik per langkah turun dari 0,20 menjadi 0,10, sedangkan jumlah kuadratnya tetap 0,04. <strong>Latihan inti:</strong> Untuk \(T=1\), \(\sigma=0{,}30\), dan N = 9, hitung \(\Delta t\), \(\ln u\), dan \(N(\ln u)^2\).</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini memberi intuisi diskretisasi, bukan pembuktian konvergensi formal dan bukan penurunan rumus Black–Scholes, yang menjadi bagian Buku 30. Kalkulus stokastik kontinu tidak dibahas di sini.</p>

<h4>Keterkaitan</h4>
<p>Prasyaratnya adalah definisi pohon CRR dan penghitungan harga pada Subbab A. Intuisi tentang ukuran langkah membantu memilih N yang memadai pada Subbab D, tetapi tidak menggantikan pemeriksaan harga numerik. Rujukan: [S1], [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan pertama adalah menyatakan bahwa volatilitas menjadi nol karena perubahan tiap langkah mengecil; periksa bahwa \(N(\ln u)^2=\sigma^2T\) tetap. Kesalahan kedua adalah menyamakan pendekatan kontinu dengan harga tepat untuk N kecil; bandingkan hasil pada beberapa N dan nyatakan bahwa kesetaraan bukan syarat pada pohon berhingga.</p>

</details>

<details>
<summary><h3>D. Memilih jumlah langkah N yang memadai untuk latihan manual</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat memilih N yang cukup kecil untuk dihitung manual, tetapi tetap memungkinkan pengamatan terhadap pengaruh jumlah langkah. Pembaca dapat menyatakan alasan pemilihan N melalui jumlah simpul, panjang langkah waktu, dan kebutuhan tujuan latihan.</p>

<h4>Poin bahasan</h4>
<p>Pohon lengkap dengan N langkah mempunyai \(N+1\) waktu pengamatan dan, bila seluruh simpul pada setiap waktu dihitung, jumlah simpul \((N+1)(N+2)/2\). Untuk latihan manual, N kecil memudahkan pemeriksaan replikasi dan perhitungan mundur; N yang lebih besar lebih sesuai dikerjakan dengan lembar kerja atau program sederhana. Pilihan N bukan jaminan akurasi universal: kecukupannya dinilai dengan membandingkan hasil untuk beberapa nilai N dan menetapkan toleransi sesuai tujuan latihan.</p>

<h4>Definisi &amp; notasi</h4>
<p>N adalah bilangan bulat positif yang menyatakan banyak langkah selama T. Jumlah simpul dalam pohon rekombinan penuh adalah \(\sum_{i=0}^{N}(i+1)=(N+1)(N+2)/2\). Toleransi \(\varepsilon&gt;0\) adalah batas selisih harga yang dapat diterima untuk tujuan perbandingan tertentu; toleransi tersebut harus dinyatakan sebelum menyebut suatu N memadai.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk dua hasil berturutan, gunakan ukuran perubahan \(\delta_N=|V_N-V_{N'}|\), dengan N dan \(N'\) dinyatakan secara jelas. Prosedur pemilihan: 1. tentukan tujuan, manual atau komputasi; 2. tetapkan parameter dan toleransi; 3. pilih N kecil yang masih memungkinkan pemeriksaan semua simpul; 4. hitung harga dan jumlah simpul; 5. tambah N dan bandingkan perubahan harga; 6. laporkan N, toleransi, serta metode hitung. Perbandingan \(V_N\) dengan \(V_{2N}\) dapat digunakan sebagai pemeriksaan latihan, tetapi tidak membuktikan galat terhadap nilai eksak.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Untuk N = 3, jumlah simpul pohon penuh adalah \((3+1)(3+2)/2=4(5)/2=10\). Untuk N = 4, jumlahnya \((4+1)(4+2)/2=5(6)/2=15\). Jadi penambahan satu langkah menambah lima simpul yang perlu diperiksa dalam perhitungan manual. <strong>Jawaban:</strong> pohon N = 3 memiliki 10 simpul, sedangkan pohon N = 4 memiliki 15 simpul. <strong>Latihan inti:</strong> Hitung jumlah simpul pohon penuh untuk N = 5 dan N = 10, lalu tentukan selisih jumlah simpulnya.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini tidak menetapkan N yang berlaku universal untuk semua opsi dan parameter, serta tidak mengajarkan implementasi perangkat lunak secara terperinci. Strategi transaksi dan paritas dibahas di Buku 27 dan Buku 28.</p>

<h4>Keterkaitan</h4>
<p>Prasyaratnya adalah rekurensi harga dan jumlah simpul pohon. Pemilihan N menerapkan temuan Subbab A–C dan menjadi dasar perbandingan beban komputasi pada Subbab E. Rujukan: [S1], [S2], [S3].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan pertama adalah menganggap N lebih besar selalu pilihan terbaik untuk latihan manual; periksa jumlah simpul sebelum memilihnya. Kesalahan kedua adalah menyebut hasil telah akurat tanpa toleransi atau perbandingan; laporkan pasangan N yang dibandingkan dan perubahan harga yang diperoleh.</p>

</details>

<details>
<summary><h3>E. Ringkasan perbandingan akurasi dan beban komputasi</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat membandingkan manfaat memperbesar N dengan biaya tambahan perhitungan. Pembaca dapat menyusun laporan ringkas yang memuat harga, perubahan antarpohon, dan jumlah simpul.</p>

<h4>Poin bahasan</h4>
<p>Untuk pohon rekombinan, jumlah simpul penuh tumbuh secara kuadratik terhadap N, sedangkan satu baris perhitungan mundur memerlukan kerja sebanding dengan banyaknya simpul pada baris-baris tersebut. Memperbesar N umumnya memperhalus diskretisasi, tetapi selisih harga antarpohon dapat berosilasi dan tidak memberi jaminan bahwa harga untuk N terbesar adalah nilai eksak. Karena itu, akurasi praktis sebaiknya dilaporkan melalui perubahan harga untuk beberapa N dan batasan metode, bukan hanya melalui banyaknya langkah.</p>

<h4>Definisi &amp; notasi</h4>
<p>Nyatakan \(V_N\) sebagai harga hasil pohon N langkah dan \(C_N=(N+1)(N+2)/2\) sebagai jumlah simpul pohon penuh. Ukuran perubahan terhadap pohon sebelumnya adalah \(\delta_N=|V_N-V_{N-1}|\), sedangkan ukuran perubahan terhadap pohon yang jumlah langkahnya digandakan adalah \(\eta_N=|V_{2N}-V_N|\). Keduanya adalah ukuran perbandingan antarmodel diskret, bukan galat terbukti terhadap harga eksak.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Gunakan \(C_N=(N+1)(N+2)/2\) untuk mencatat beban simpul. Langkah pelaporan: 1. hitung \(V_N\) untuk nilai N yang dipilih; 2. catat \(C_N\); 3. hitung \(\delta_N\) atau \(\eta_N\); 4. periksa apakah selisih mengecil, tetap, atau berosilasi; 5. nyatakan bahwa hasilnya merupakan perbandingan numerik, bukan batas galat formal. Pada implementasi yang menyimpan satu baris nilai sekaligus, kebutuhan memori dapat lebih kecil daripada penyimpanan seluruh pohon, tetapi jumlah evaluasi simpul tetap perlu diperhitungkan.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Misalkan sebuah tabel hasil latihan mencatat \(V_5=10{,}12\) dan \(V_{10}=10{,}04\). Perubahan absolutnya adalah \(\eta_5=|10{,}04-10{,}12|=0{,}08\). Jumlah simpul penuh untuk N = 5 adalah \(6(7)/2=21\), sedangkan untuk N = 10 adalah \(11(12)/2=66\); penambahan 45 simpul menghasilkan perubahan harga 0,08 pada data tersebut. <strong>Jawaban:</strong> selisih harga adalah 0,08 dan jumlah simpul bertambah dari 21 menjadi 66. <strong>Latihan inti:</strong> Jika \(V_8=7{,}35\) dan \(V_{16}=7{,}29\), hitung \(\eta_8\), jumlah simpul untuk masing-masing N, dan selisih jumlah simpulnya.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini tidak membahas pembuktian batas galat, metode komputasi berperforma tinggi, atau penurunan harga kontinu. Rumus Black–Scholes kontinu menjadi bagian Buku 30; martingale menjadi bagian cabang Probabilitas Buku 29.</p>

<h4>Keterkaitan</h4>
<p>Prasyaratnya adalah hasil penghitungan beberapa N pada Subbab A dan pemahaman jumlah simpul pada Subbab D. Ringkasan ini menutup pemeriksaan konvergensi binomial dan mengarahkan pembaca untuk menilai model berikutnya dengan membedakan pendekatan diskret dari hasil kontinu. Rujukan: [S1], [S2], [S3], [S4].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan pertama adalah menyamakan \(\eta_N\) dengan galat eksak; nilai tersebut hanya membandingkan dua pohon diskret. Kesalahan kedua adalah menyebut biaya komputasi meningkat linear karena hanya menghitung jumlah langkah; gunakan \(C_N=(N+1)(N+2)/2\) untuk memeriksa jumlah simpul pohon penuh.</p>

</details>
</details>

<details>
<summary><h2>Bab 14: Replikasi dinamis dan penyeimbangan ulang delta</h2></summary>

<p><strong>Catatan:</strong> Bab ini menunjukkan bagaimana portofolio saham dan obligasi bebas risiko disesuaikan pada pohon binomial dua periode agar payoff opsi tereplikasi secara self-financing. Pembahasan dibatasi pada model diskret; risiko akibat jeda rebalancing di pasar nyata menjadi jembatan menuju pembahasan instrumen dan strategi pada Buku 27 dan Buku 28.</p>

<details>
<summary><h3>A. Konsep self-financing portfolio pada pohon dua periode</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat mendefinisikan portofolio self-financing pada pohon dua periode dan memeriksa bahwa perubahan kepemilikan aset setelah tanggal awal dibiayai oleh portofolio itu sendiri, bukan oleh setoran atau penarikan eksternal.</p>

<h4>Poin bahasan</h4>
<p>Portofolio terdiri atas saham dan rekening obligasi bebas risiko. Pada waktu 0, posisi awal membentuk nilai opsi; pada waktu 1, setelah harga saham diketahui naik atau turun, posisi dapat diubah. Self-financing berarti biaya perubahan posisi saham tepat diimbangi perubahan saldo rekening obligasi. Dengan demikian, nilai portofolio pada tiap simpul ditentukan oleh nilai yang telah terkumpul, bukan oleh arus kas eksternal.</p>

<h4>Definisi &amp; notasi</h4>
<p>Misalkan \(S_0&gt;0\), dan pada setiap periode saham bergerak dengan faktor \(u&gt;d&gt;0\), sehingga harga pada waktu 1 adalah \(S_u=S_0u\) atau \(S_d=S_0d\). Faktor pertumbuhan obligasi per periode adalah \(R=1+r&gt;0\). Pada waktu \(t\), \(\Delta_t\) adalah jumlah saham dan \(B_t\) adalah saldo rekening obligasi tepat setelah keputusan rebalancing; \(B_t&lt;0\) berarti pinjaman. Nilai portofolio adalah \(V_t=\Delta_tS_t+B_t\).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk rebalancing pada waktu 1 setelah posisi awal \((\Delta_0,B_0)\), saldo obligasi sebelum rebalancing menjadi \(RB_0\). Kondisi self-financing adalah \(B_1=RB_0-(\Delta_1-\Delta_0)S_1\), sehingga \(V_1=\Delta_1S_1+B_1=\Delta_0S_1+RB_0\). Prosedur auditnya: 1. Hitung nilai saham dan saldo obligasi yang terbawa ke waktu 1. 2. Catat perubahan jumlah saham. 3. Masukkan biaya perubahan itu dengan tanda berlawanan ke saldo obligasi. 4. Verifikasi nilai portofolio sebelum dan sesudah rebalancing sama.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Pada suatu simpul, harga saham \(S_1=120\), posisi awal \(\Delta_0=0{,}5\) saham dan \(B_0=-40\), serta \(R=1{,}05\). Portofolio sebelum rebalancing bernilai \(0{,}5(120)+1{,}05(-40)=60-42=18\). Jika posisi saham dinaikkan menjadi \(\Delta_1=0{,}75\), pembelian tambahan \(0{,}25\) saham berbiaya \(0{,}25(120)=30\); maka \(B_1=-42-30=-72\). Nilai sesudah rebalancing ialah \(0{,}75(120)-72=18\). <strong>Jawaban:</strong> Saldo baru adalah \(-72\), dan nilai portofolio tetap \(18\), sehingga rebalancing self-financing. <strong>Latihan inti:</strong> Pada \(S_1=80\), \(R=1{,}04\), \(\Delta_0=0{,}4\), \(B_0=-20\), dan \(\Delta_1=0{,}5\), hitung saldo obligasi sesudah rebalancing dan verifikasi nilai portofolio.</p>

<h4>Batas Cakupan</h4>
<p>Bagian ini tidak membahas transaksi dengan biaya, batas pinjaman, atau strategi perdagangan; strategi serta paritas opsi berada dalam cakupan Buku 27 dan Buku 28. Model kontinu Black–Scholes dibahas pada Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Prasyaratnya adalah pohon binomial, nilai saham, dan pertumbuhan obligasi bebas risiko. Konsep ini menjadi dasar perhitungan posisi pada Subbab B–E dan selaras dengan pembahasan replikasi dalam [S1] dan [S2]; notasi nilai waktu uang juga terkait dengan [S3] dan [S4].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan pertama adalah menganggap pembelian saham tambahan sebagai setoran eksternal; verifikasi dengan memasukkan biaya pembelian ke saldo obligasi. Kesalahan kedua adalah mengalikan saldo pinjaman dengan \(1/R\) saat bergerak maju; saldo yang dibawa dari waktu 0 ke waktu 1 harus dikalikan \(R\).</p>

</details>

<details>
<summary><h3>B. Menghitung pembelian dan penjualan saham tambahan di t = 1</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menghitung delta pada tiap simpul waktu 1 dari payoff opsi di dua simpul terminal berikutnya, lalu menentukan jumlah saham yang harus dibeli atau dijual relatif terhadap posisi awal.</p>

<h4>Poin bahasan</h4>
<p>Delta pada simpul waktu 1 adalah kemiringan antara nilai opsi pada cabang naik dan cabang turun berikutnya. Delta baru menentukan jumlah saham yang diperlukan untuk mereplikasi payoff dari simpul tersebut. Transaksi tambahannya bukan otomatis sama dengan delta baru: jumlah yang diperdagangkan adalah delta baru dikurangi delta lama, dengan tanda positif untuk pembelian dan negatif untuk penjualan.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk opsi dengan nilai terminal \(C_{uu}, C_{ud}, C_{du}, C_{dd}\), delta pada simpul atas waktu 1 ialah \(\Delta_u=(C_{uu}-C_{ud})/(S_0u^2-S_0ud)\), sedangkan delta pada simpul bawah ialah \(\Delta_d=(C_{du}-C_{dd})/(S_0ud-S_0d^2)\). Rumus ini berlaku pada pohon rekombinan dengan \(u&gt;d&gt;0\); penyebutnya adalah selisih harga saham pada dua cabang dari simpul yang sama.</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Tentukan harga saham pada dua simpul terminal yang berasal dari simpul waktu 1. 2. Hitung payoff opsi pada kedua simpul tersebut. 3. Hitung delta sebagai perubahan nilai opsi dibagi perubahan harga saham. 4. Hitung transaksi saham \(\Delta_1-\Delta_0\); nilai positif berarti membeli dan nilai negatif berarti menjual. Untuk opsi yang belum jatuh tempo pada waktu 1, nilai simpul waktu 1 dihitung dari payoff berikutnya menggunakan peluang netral risiko dan diskonto.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Ambil call Eropa dengan \(S_0=100\), \(u=1{,}2\), \(d=0{,}8\), \(R=1{,}05\), dan strike \(K=100\). Dari simpul atas \(S_1=120\), harga terminal adalah 144 dan 96; payoff call adalah 44 dan 0. Maka \(\Delta_u=(44-0)/(144-96)=44/48=11/12\). Jika posisi sebelumnya \(\Delta_0=11/20\), transaksi tambahan ialah \(11/12-11/20=11/30\) saham yang dibeli. <strong>Jawaban:</strong> Delta simpul atas \(11/12\) saham per opsi, dengan pembelian tambahan \(11/30\) saham per opsi. <strong>Latihan inti:</strong> Pada simpul bawah yang harga sahamnya 80, hitung delta call yang sama dari payoff terminal di harga 96 dan 64.</p>

<h4>Batas Cakupan</h4>
<p>Bagian ini tidak membahas delta kontinu atau lindung nilai berfrekuensi tak hingga; rumus Black–Scholes kontinu menjadi cakupan Buku 30. Strategi opsi dan paritas tidak dikembangkan di sini dan berada dalam Buku 27 dan Buku 28.</p>

<h4>Keterkaitan</h4>
<p>Prasyaratnya adalah payoff opsi serta pohon dua periode. Hasil delta digunakan untuk menentukan perubahan saldo obligasi pada Subbab C dan melanjutkan konstruksi replikasi pada Subbab D–E; pendekatan binomial dibahas dalam [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah membagi selisih payoff dengan \(S_0u-S_0d\) meskipun delta dihitung pada simpul waktu 1; gunakan harga dua simpul terminal yang benar-benar bercabang dari simpul tersebut. Periksa pula bahwa delta call tak-negatif pada contoh ini.</p>

</details>

<details>
<summary><h3>C. Mencatat perubahan saldo pinjaman obligasi bebas risiko</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat memperbarui saldo rekening obligasi ketika delta berubah pada waktu 1, dengan membedakan pertumbuhan saldo lama dari arus kas akibat transaksi saham.</p>

<h4>Poin bahasan</h4>
<p>Saldo obligasi yang dibawa ke waktu 1 terlebih dahulu tumbuh sebesar faktor \(R\). Pembelian saham kemudian mengurangi saldo rekening, sedangkan penjualan saham menambahnya. Karena saldo negatif merepresentasikan pinjaman, biaya pembelian saham memperbesar pinjaman dan hasil penjualan saham menguranginya. Pencatatan ini membuat perubahan portofolio konsisten dengan syarat self-financing.</p>

<h4>Definisi &amp; notasi</h4>
<p>\(B_0\) adalah saldo rekening obligasi setelah pembentukan portofolio pada waktu 0, \(RB_0\) adalah saldo sebelum rebalancing waktu 1, dan \(B_1\) adalah saldo sesudah rebalancing. \(\Delta_0\) serta \(\Delta_1\) masing-masing adalah posisi saham sebelum dan sesudah rebalancing, sedangkan \(S_1\) adalah harga saham pada simpul waktu 1.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Rumus pembaruan adalah \(B_1=RB_0-(\Delta_1-\Delta_0)S_1\). 1. Kalikan \(B_0\) dengan \(R\). 2. Hitung biaya bersih saham \((\Delta_1-\Delta_0)S_1\). 3. Kurangkan biaya tersebut dari saldo obligasi yang telah tumbuh. 4. Verifikasi bahwa \(\Delta_1S_1+B_1=\Delta_0S_1+RB_0\).</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Misalkan \(B_0=-49{,}8866213\), \(R=1{,}05\), \(S_1=120\), \(\Delta_0=11/20\), dan \(\Delta_1=11/12\). Saldo sebelum rebalancing adalah \(1{,}05(-49{,}8866213)=-52{,}3809524\). Pembelian saham tambahan adalah \(11/12-11/20=11/30\), dengan biaya \(120(11/30)=44\). Jadi \(B_1=-52{,}3809524-44=-96{,}3809524\). <strong>Jawaban:</strong> Saldo obligasi sesudah rebalancing adalah sekitar \(-96{,}38095\); tanda negatif menunjukkan pinjaman. <strong>Latihan inti:</strong> Jika \(B_0=-20\), \(R=1{,}04\), \(S_1=80\), \(\Delta_0=0{,}4\), dan \(\Delta_1=0{,}25\), hitung \(B_1\) dan tentukan apakah saham dibeli atau dijual.</p>

<h4>Batas Cakupan</h4>
<p>Bagian ini mengasumsikan saldo obligasi tumbuh deterministik dengan faktor \(R\) dan tidak memasukkan bunga yang berubah sepanjang waktu. Risiko suku bunga maupun biaya pendanaan yang lebih kompleks berada di luar cakupan pengantar ini; teori nilai waktu uang terkait dibahas dalam [S3] dan [S4].</p>

<h4>Keterkaitan</h4>
<p>Prasyaratnya adalah posisi saham sebelum dan sesudah rebalancing dari Subbab B. Saldo yang telah diperbarui dipakai untuk memeriksa payoff replikasi di Subbab D dan jalur numerik di Subbab E; konvensi portofolio sejalan dengan [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan pertama adalah mengurangi biaya seluruh posisi baru \(\Delta_1S_1\), bukan hanya perubahan posisi \((\Delta_1-\Delta_0)S_1\). Kesalahan kedua adalah salah menangani tanda penjualan: jika \(\Delta_1-\Delta_0&lt;0\), suku yang dikurangkan bernilai negatif sehingga saldo obligasi bertambah.</p>

</details>

<details>
<summary><h3>D. Bukti bahwa biaya awal persis mendanai seluruh payoff akhir</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menurunkan nilai awal portofolio replikasi dua periode dan membuktikan melalui induksi mundur bahwa portofolio self-financing menghasilkan payoff opsi pada setiap simpul terminal.</p>

<h4>Poin bahasan</h4>
<p>Pada setiap simpul, dua kemungkinan harga saham terminal menghasilkan dua persamaan untuk dua posisi yang belum diketahui: jumlah saham dan saldo obligasi. Penyelesaian pasangan persamaan tersebut mereplikasi kedua payoff. Dengan menggunakan posisi replikasi pada simpul waktu 1, lalu membentuk posisi awal dari dua nilai simpul itu, biaya awal mendanai seluruh payoff terminal. Asumsi tanpa arbitrase \(d&lt;R&lt;u\) memastikan peluang netral risiko berada di antara nol dan satu.</p>

<h4>Definisi &amp; notasi</h4>
<p>Misalkan payoff terminal pada setiap simpul adalah \(C_{uu},C_{ud},C_{du},C_{dd}\). Faktor \(u&gt;d&gt;0\), \(R&gt;0\), dan \(d&lt;R&lt;u\). Peluang netral risiko satu periode ialah \(q=(R-d)/(u-d)\), dengan \(0&lt;q&lt;1\). Nilai opsi di setiap simpul dihitung sebagai ekspektasi payoff di bawah peluang tersebut, didiskontokan dengan \(R\).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Pada simpul waktu 1, jika nilai opsi pada cabang berikutnya \(C^+\) dan \(C^-\), posisi replikasi memenuhi \(\Delta=(C^+-C^-)/(S^+-S^-)\) dan \(B=(C^--\Delta S^-)/R\). Nilai simpul adalah \(V_1=\Delta S_1+B=(qC^++(1-q)C^-)/R\). 1. Selesaikan persamaan payoff di kedua cabang dari setiap simpul waktu 1. 2. Hitung \(V_u\) dan \(V_d\). 3. Selesaikan posisi awal dari \(V_u,V_d\). 4. Terapkan pembaruan self-financing pada waktu 1. 5. Substitusi setiap jalur terminal untuk memverifikasi payoff secara tepat.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Untuk call dua periode dengan \(S_0=100\), \(u=1{,}2\), \(d=0{,}8\), \(R=1{,}05\), dan \(K=100\), \(q=(1{,}05-0{,}8)/(1{,}2-0{,}8)=0{,}625\). Payoff pada \(UU,UD,DU,DD\) berturut-turut adalah \(44,0,0,0\). Maka \(V_u=[0{,}625(44)+0{,}375(0)]/1{,}05=26{,}1904762\), dan \(V_d=0\). Nilai awal \(V_0=[0{,}625(26{,}1904762)+0{,}375(0)]/1{,}05=15{,}5895692\). Setara dengan \(V_0=0{,}625^2(44)/1{,}05^2\). <strong>Jawaban:</strong> Biaya awal replikasi adalah sekitar \(15{,}58957\) per opsi; konstruksi mundur mereplikasi keempat payoff terminal. <strong>Latihan inti:</strong> Dengan \(S_0=100\), \(u=1{,}1\), \(d=0{,}9\), \(R=1{,}02\), dan payoff terminal \(C_{uu}=21\), \(C_{ud}=0\), \(C_{du}=0\), \(C_{dd}=0\), hitung nilai awal melalui rekursi binomial.</p>

<h4>Batas Cakupan</h4>
<p>Bukti ini memakai pohon hingga dengan parameter konstan dan tidak menyatakan hasil replikasi kontinu. Rumus Black–Scholes kontinu menjadi milik Buku 30; pembahasan martingale berada pada cabang Probabilitas Buku 29, dan kalkulus stokastik kontinu pada jenjang lanjut.</p>

<h4>Keterkaitan</h4>
<p>Prasyaratnya adalah delta, rekening obligasi, dan kondisi tanpa arbitrase \(d \lt R \lt u\). Rekursi ini menghubungkan Subbab A–C dengan contoh jalur pada Subbab E dan sesuai dengan pembahasan penetapan harga binomial pada sumber: [S1] (Hull, 2022) dan [S2] (McDonald, 2013).</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menyebut peluang \(q\) sebagai peluang empiris bahwa saham naik; \(q\) adalah peluang penetapan harga yang dibentuk oleh \(u,d,R\). Verifikasi \(0&lt;q&lt;1\) dengan memastikan \(d&lt;R&lt;u\), lalu cocokkan nilai awal hasil replikasi dengan hasil rekursi diskonto.</p>

</details>

<details>
<summary><h3>E. Contoh numerik lengkap jalur naik-turun dan turun-naik</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menelusuri posisi awal, rebalancing, dan saldo obligasi pada dua jalur campuran serta membuktikan bahwa keduanya menghasilkan payoff terminal yang benar.</p>

<h4>Poin bahasan</h4>
<p>Pohon saham rekombinan dapat mencapai harga akhir yang sama melalui urutan naik-turun maupun turun-naik. Portofolio mengikuti informasi yang tersedia di tiap simpul: setelah gerakan pertama diketahui, posisi disesuaikan dengan nilai opsi pada simpul tersebut. Contoh call pada parameter yang sama memperlihatkan bahwa jalur naik-turun membawa posisi saham positif pada waktu 1, sedangkan pada simpul turun nilai call nol dan posisi replikasi menjadi nol.</p>

<h4>Definisi &amp; notasi</h4>
<p>Gunakan \(S_0=100\), \(u=1{,}2\), \(d=0{,}8\), \(R=1{,}05\), dan call Eropa dengan \(K=100\). Simpul terminal \(UD\) dan \(DU\) sama-sama memiliki harga \(96\) dan payoff nol. Nilai awal serta peluang netral risiko adalah seperti pada Subbab D: \(q=0{,}625\) dan \(V_0\approx15{,}5895692\).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Pada posisi awal, \(V_u=26{,}1904762\), \(V_d=0\), sehingga \(\Delta_0=(V_u-V_d)/(120-80)=0{,}6547619\), dan \(B_0=V_0-100\Delta_0\approx-49{,}8866213\). 1. Bawa posisi awal ke simpul naik dan simpul turun. 2. Hitung delta baru pada setiap simpul. 3. Perbarui saldo obligasi dengan \(B_1=RB_0-(\Delta_1-\Delta_0)S_1\). 4. Akumulasikan saldo satu periode lagi dan jumlahkan dengan nilai saham untuk memeriksa payoff.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Pada jalur naik-turun, waktu 1 memiliki \(S_1=120\). Nilai portofolio sebelum rebalancing ialah \(120(0{,}6547619)+1{,}05(-49{,}8866213)=26{,}1904762\). Delta baru \(11/12\), jadi pembelian saham \(11/12-0{,}6547619\approx0{,}2619048\). Posisi obligasi baru \(1{,}05(-49{,}8866213)-120(0{,}2619048)\approx-83{,}8095238\). Pada akhir jalur \(UD\), nilai portofolio ialah \(96(11/12)+1{,}05(-83{,}8095238)=88-88=0\). Pada jalur turun-naik, \(S_1=80\); nilai portofolio sebelum rebalancing ialah \(80(0{,}6547619)+1{,}05(-49{,}8866213)=0\). Delta simpul bawah adalah nol, sehingga saham dijual sebesar \(0{,}6547619\) dan saldo obligasi menjadi \(1{,}05(-49{,}8866213)-(-0{,}6547619)(80)=0\). Nilai akhir pada \(DU\) juga nol. <strong>Jawaban:</strong> Kedua jalur berakhir pada harga saham \(96\), dan portofolio menghasilkan payoff \(0\), sama dengan payoff call pada \(K=100\). <strong>Latihan inti:</strong> Dengan parameter yang sama tetapi \(K=90\), hitung payoff terminal dan nilai portofolio jalur \(UD\) setelah rebalancing di simpul naik.</p>

<h4>Batas Cakupan</h4>
<p>Contoh ini tidak menambahkan biaya transaksi, spread bid-ask, pajak, atau kegagalan eksekusi. Strategi perdagangan dan paritas opsi berada dalam cakupan Buku 27 dan Buku 28, sedangkan model kontinu berada di Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Prasyaratnya adalah prosedur delta dan pembaruan rekening obligasi pada Subbab B–D. Penelusuran ini memperlihatkan replikasi pada jalur yang berbeda dan mengantar pembahasan keterbatasan rebalancing diskret di Subbab F; rujukan binomial meliputi [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menganggap saldo obligasi di simpul naik dan turun harus sama; delta dan arus kas rebalancing berbeda pada kedua simpul. Periksa setiap jalur dengan menghitung nilai portofolio terminal tersendiri dan mencocokkannya dengan payoff opsi.</p>

</details>

<details>
<summary><h3>F. Risiko celah waktu rebalancing pada pasar nyata</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menjelaskan mengapa replikasi tepat dalam pohon binomial tidak menjamin lindung nilai sempurna di antara waktu rebalancing pada pasar nyata, serta menghitung ilustrasi sederhana eksposur yang timbul.</p>

<h4>Poin bahasan</h4>
<p>Dalam model pohon, harga hanya berubah pada waktu yang ditentukan dan posisi disesuaikan di setiap simpul. Pasar nyata dapat bergerak di antara dua waktu rebalancing; posisi delta yang tetap selama jeda tidak lagi cocok dengan sensitivitas opsi yang berubah. Pergerakan mendadak, loncatan harga, biaya transaksi, dan likuiditas dapat memperbesar selisih antara perubahan nilai opsi dan perubahan nilai portofolio lindung nilai. Ini adalah risiko celah waktu rebalancing, bukan bantahan terhadap hasil replikasi pada model diskret yang diasumsikan.</p>

<h4>Definisi &amp; notasi</h4>
<p>Misalkan pada suatu waktu posisi lindung nilai adalah \(\Delta\) saham dan perubahan harga sebelum rebalancing berikutnya adalah \(\Delta S\). Perubahan nilai saham dalam portofolio lindung nilai ialah \(\Delta\,\Delta S\), dengan simbol pertama sebagai jumlah saham dan simbol kedua sebagai perubahan harga. Jika perubahan nilai opsi aktual adalah \(\Delta C\), selisih sederhana yang belum terlindung adalah \(\Delta C-\Delta\,\Delta S\). Ukuran ini mengabaikan bunga, biaya, dan perubahan posisi selama jeda.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk interval pendek dengan posisi tetap, pendekatan selisih nilai adalah \(E\approx\Delta C-\Delta_{\text{saham}}\Delta S\). 1. Catat jumlah saham yang dipegang sebelum jeda. 2. Catat perubahan harga saham selama jeda. 3. Hitung perubahan nilai saham lindung nilai. 4. Bandingkan dengan perubahan nilai opsi aktual. 5. Tafsirkan selisih sebagai ilustrasi risiko celah, bukan sebagai harga pasti atau batas kerugian umum.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Portofolio memegang \(0{,}65\) saham per opsi dan harga saham naik dari \(100\) ke \(103\) sebelum rebalancing berikutnya. Nilai saham lindung nilai naik \(0{,}65(103-100)=1{,}95\). Jika nilai opsi selama interval itu naik aktual sebesar \(2{,}20\), selisih sederhananya \(2{,}20-1{,}95=0{,}25\) per opsi. <strong>Jawaban:</strong> Perubahan nilai portofolio saham tertinggal \(0{,}25\) dari perubahan nilai opsi pada ilustrasi ini; angka tersebut bukan ukuran risiko universal. <strong>Latihan inti:</strong> Posisi tetap \(0{,}40\) saham per opsi, harga bergerak dari \(80\) ke \(84\), dan nilai opsi naik \(1{,}90\). Hitung perubahan nilai saham lindung nilai dan selisih sederhananya.</p>

<h4>Batas Cakupan</h4>
<p>Bagian ini tidak menurunkan model kontinu, rumus Black–Scholes, atau strategi lindung nilai kontinu; Black–Scholes menjadi cakupan Buku 30. Martingale berada pada cabang Probabilitas Buku 29, sedangkan kalkulus stokastik kontinu dibahas pada jenjang lanjut. Strategi dan paritas tetap menjadi cakupan Buku 27 dan Buku 28.</p>

<h4>Keterkaitan</h4>
<p>Prasyaratnya adalah konsep delta dan replikasi diskret pada Subbab A–E. Bagian ini menutup bab dengan membedakan hasil ideal model binomial dari keterbatasan pelaksanaan di pasar nyata; konsep opsi dan risiko lindung nilai dapat ditelusuri lebih lanjut pada [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum pertama adalah menganggap delta tetap sempurna sepanjang jeda, padahal delta dapat berubah saat harga dan waktu berubah. Kesalahan kedua ialah menafsirkan selisih ilustrasi sebagai kerugian maksimum; periksa asumsi posisi tetap dan ingat bahwa contoh hanya menghitung selisih perubahan nilai selama satu interval.</p>

</details>
</details>

<details>
<summary><h2>Bab 15: Kesalahan umum dalam perhitungan pohon binomial</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyoroti kesalahan yang dapat mengubah nilai opsi atau mengabaikan peluang arbitrase dalam model binomial; cakupannya terbatas pada pohon diskret, replikasi, dan pemeriksaan nilai opsi Amerika. Benang merahnya adalah audit konsisten atas probabilitas, diskonto, dan batas harga sebelum beralih ke materi lanjutan.</p>

<details>
<summary><h3>A. Menggunakan peluang dunia nyata p alih-alih p*</h3></summary>

<p><strong>Brief:</strong> Bedakan probabilitas statistik dari probabilitas penetapan harga yang diturunkan dari syarat tanpa arbitrase. Gunakan p* untuk menghitung nilai ekspektasi dalam ukuran netral risiko, lalu diskontokan ke waktu kini.</p>

<h4>Tujuan</h4>
<p>Pembaca dapat membedakan p dan p*, menghitung p* dari parameter pohon, serta menunjukkan secara numerik bagaimana penggunaan p menghasilkan harga yang berbeda.</p>

<h4>Poin bahasan</h4>
<p>Peluang dunia nyata p menggambarkan kemungkinan kenaikan yang diperkirakan atau diestimasi untuk tujuan statistik. Sebaliknya, p* adalah bobot penetapan harga yang membuat nilai saham setelah disesuaikan dengan aset bebas risiko konsisten dengan tanpa arbitrase; p* bukan ramalan frekuensi kenaikan. Karena itu, untuk menilai klaim kontingen, gunakan ekspektasi di bawah p* dan faktor diskonto bebas risiko, bukan ekspektasi di bawah p.</p>

<h4>Definisi &amp; notasi</h4>
<p>Dalam satu periode sepanjang h, S adalah harga saham saat ini, u faktor kenaikan, d faktor penurunan, r tingkat bunga bebas risiko kontinu, dan p peluang dunia nyata untuk keadaan naik. Peluang netral risiko didefinisikan sebagai p*=(e<sup>rh</sup>−d)/(u−d), dengan syarat 0&lt;d&lt;e<sup>rh</sup>&lt;u agar 0&lt;p*&lt;1. Nilai klaim dengan payoff X<sub>u</sub> dan X<sub>d</sub> adalah e<sup>−rh</sup>[p*X<sub>u</sub>+(1−p*)X<sub>d</sub>].</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Catat u, d, r, dan h. 2. Periksa d&lt;e<sup>rh</sup>&lt;u. 3. Hitung p*=(e<sup>rh</sup>−d)/(u−d). 4. Bentuk ekspektasi payoff dengan p*, bukan p. 5. Kalikan ekspektasi tersebut dengan e<sup>−rh</sup> untuk memperoleh nilai saat ini.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Ambil S=100, u=1,2, d=0,9, r=0,05, h=1, dan opsi beli dengan K=100. Payoff naik adalah 20 dan payoff turun 0. Karena e<sup>0,05</sup>≈1,051271, p*=(1,051271−0,9)/(1,2−0,9)=0,504237. Nilai opsi adalah e<sup>−0,05</sup>[0,504237(20)+0,495763(0)]≈0,951229(10,08474)=9,593. Jika p dunia nyata 0,6 dipakai keliru, hasilnya e<sup>−0,05</sup>(12)=11,415. <strong>Jawaban:</strong> Nilai tanpa arbitrase ≈9,593, bukan 11,415. <strong>Latihan inti:</strong> Dengan parameter yang sama, hitung nilai opsi beli jika payoff naik 30 dan payoff turun 0; gunakan p*=0,504237 dan diskonto e<sup>−0,05</sup>.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini tidak membahas estimasi statistik p dari data, strategi perdagangan, atau paritas opsi; strategi dan paritas menjadi cakupan Buku 27 dan Buku 28. Rumus Black–Scholes kontinu dibahas di Buku 30, bukan di sini.</p>

<h4>Keterkaitan</h4>
<p>Prasyaratnya adalah pohon satu periode dan nilai waktu uang. Hasilnya digunakan pada subbab B dan C untuk menghitung harga dengan benar serta terkait dengan replikasi dan penetapan harga tanpa arbitrase [S1], [S2].</p>

<h4>Kesalahan umum</h4>
<p>Menganggap p* sebagai perkiraan peluang pasar, atau mengganti p* dengan peluang historis ketika menghitung harga. Verifikasi dengan memastikan probabilitas yang digunakan memenuhi p*=(e<sup>rh</sup>−d)/(u−d) dan menghasilkan pertumbuhan harapan saham sebesar e<sup>rh</sup>.</p>

</details>

<details>
<summary><h3>B. Lupa mendiskonto nilai ekspektasi dengan faktor e^{-rh}</h3></summary>

<p><strong>Brief:</strong> Ekspektasi payoff pada waktu mendatang belum merupakan nilai saat ini. Kalikan ekspektasi netral risiko dengan faktor diskonto yang sesuai dengan panjang periode dan konvensi tingkat bunga.</p>

<h4>Tujuan</h4>
<p>Pembaca dapat menghitung nilai opsi satu periode dari ekspektasi payoff netral risiko dan menerapkan faktor diskonto e<sup>−rh</sup> secara benar.</p>

<h4>Poin bahasan</h4>
<p>Peluang netral risiko menentukan bobot keadaan pada waktu jatuh tempo, sedangkan diskonto mengubah nilai uang pada waktu tersebut menjadi nilai pada waktu kini. Menghilangkan diskonto membuat nilai klaim seolah-olah diterima sekarang, padahal payoff baru diterima setelah h tahun; akibatnya, perhitungan gagal konsisten dengan aset bebas risiko.</p>

<h4>Definisi &amp; notasi</h4>
<p>Misalkan X<sub>u</sub> dan X<sub>d</sub> adalah payoff pada akhir periode, p* peluang netral risiko, r tingkat bunga kontinu per tahun, dan h panjang periode dalam tahun. Faktor diskonto periode adalah e<sup>−rh</sup>, sehingga V=e<sup>−rh</sup>[p*X<sub>u</sub>+(1−p*)X<sub>d</sub>].</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung p* dengan u, d, r, dan h. 2. Hitung payoff tiap keadaan. 3. Hitung ekspektasi netral risiko X̄*=p*X<sub>u</sub>+(1−p*)X<sub>d</sub>. 4. Hitung V=e<sup>−rh</sup>X̄*. 5. Pastikan h dinyatakan dalam tahun jika r merupakan tingkat tahunan.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Gunakan S=100, u=1,2, d=0,9, r=0,05, h=1, dan opsi beli K=100. Payoff di keadaan naik adalah 20 dan di keadaan turun 0. Dari p*=0,504237, ekspektasi payoff netral risiko adalah 0,504237(20)+0,495763(0)=10,08474. Faktor diskonto e<sup>−0,05</sup>≈0,951229, maka V≈10,08474(0,951229)=9,593. Jika diskonto dilupakan, angka 10,085 keliru dianggap sebagai nilai saat ini. <strong>Jawaban:</strong> Nilai opsi saat ini ≈9,593. <strong>Latihan inti:</strong> Jika ekspektasi payoff netral risiko pada akhir satu tahun adalah 25 dan r=0,04 kontinu, hitung nilai saat ini dengan pembulatan tiga desimal.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini tidak mengembangkan konvensi bunga majemuk lain atau struktur suku bunga yang berubah sepanjang waktu. Rumus Black–Scholes kontinu termasuk Buku 30; kalkulus stokastik kontinu berada pada jenjang lanjut.</p>

<h4>Keterkaitan</h4>
<p>Prasyaratnya adalah ekspektasi netral risiko dari subbab A dan pemahaman nilai waktu uang. Langkah diskonto ini digunakan pada setiap langkah mundur di pohon multi-periode [S1], [S2], [S4].</p>

<h4>Kesalahan umum</h4>
<p>Mengalikan payoff dengan p* tetapi berhenti pada ekspektasi yang belum didiskontokan, atau menggunakan e<sup>−r</sup> meskipun periode h bukan satu tahun. Verifikasi dengan memeriksa bahwa eksponen faktor diskonto adalah −rh.</p>

</details>

<details>
<summary><h3>C. Menukar faktor naik dan turun pada rumus peluang netral risiko</h3></summary>

<p><strong>Brief:</strong> Pembilang p* harus memasangkan pertumbuhan bebas risiko dengan faktor turun, lalu membaginya dengan selisih faktor naik dan turun. Pemeriksaan posisi p* di antara nol dan satu membantu mendeteksi pertukaran faktor.</p>

<h4>Tujuan</h4>
<p>Pembaca dapat menurunkan rumus p* dari kondisi nilai saham harapan, mengenali bentuk rumus yang tertukar, dan menguji kelayakan probabilitas hasil hitung.</p>

<h4>Poin bahasan</h4>
<p>Di bawah ukuran netral risiko, harga saham harapan pada akhir periode harus sama dengan Se<sup>rh</sup>. Karena harga terminalnya Su dengan bobot p* dan Sd dengan bobot 1−p*, persamaan tersebut menentukan p*. Kesalahan menukar u dan d dalam pembilang atau penyebut dapat menghasilkan probabilitas di luar [0,1], atau angka yang tampak masuk akal tetapi tidak memenuhi kondisi pertumbuhan bebas risiko.</p>

<h4>Definisi &amp; notasi</h4>
<p>S adalah harga awal, Su dan Sd harga terminal, u&gt;d&gt;0 faktor naik dan turun, dan e<sup>rh</sup> faktor pertumbuhan bebas risiko. Kondisi netral risiko adalah p*Su+(1−p*)Sd=Se<sup>rh</sup>. Jika d&lt;e<sup>rh</sup>&lt;u, penyelesaiannya p*=(e<sup>rh</sup>−d)/(u−d).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Tulis p*Su+(1−p*)Sd=Se<sup>rh</sup>. 2. Bagi dengan S: p*u+(1−p*)d=e<sup>rh</sup>. 3. Susun menjadi p*(u−d)=e<sup>rh</sup>−d. 4. Hitung p*=(e<sup>rh</sup>−d)/(u−d). 5. Periksa 0&lt;p*&lt;1 dan substitusikan kembali ke persamaan pertumbuhan harapan.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Ambil u=1,2, d=0,9, r=0,05, dan h=1. Maka e<sup>rh</sup>≈1,051271 dan p*=(1,051271−0,9)/(1,2−0,9)=0,504237. Pemeriksaan: 0,504237(1,2)+0,495763(0,9)=0,605084+0,446187≈1,051271. Rumus tertukar (u−e<sup>rh</sup>)/(u−d) memberi (1,2−1,051271)/0,3≈0,495763; pemeriksaan menghasilkan 0,495763(1,2)+0,504237(0,9)≈1,048729, bukan 1,051271. <strong>Jawaban:</strong> p*=0,504237; rumus tertukar gagal memenuhi kondisi tanpa arbitrase. <strong>Latihan inti:</strong> Untuk u=1,3, d=0,85, r=0,03, dan h=1, hitung p* serta verifikasi kondisi pertumbuhan harapan hingga enam angka desimal.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini tidak membahas kalibrasi u dan d dari volatilitas atau konvergensi pohon menuju model kontinu. Kalibrasi dan rumus Black–Scholes kontinu berada di luar cakupan ini dan dibahas di Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Prasyaratnya adalah pohon satu periode dan persamaan pertumbuhan aset dalam ukuran netral risiko. Rumus yang benar diperlukan untuk replikasi portofolio, penilaian multi-periode, serta audit tanpa arbitrase [S1], [S2].</p>

<h4>Kesalahan umum</h4>
<p>Menggunakan u−e<sup>rh</sup> sebagai pembilang p*, atau membalik penyebut menjadi d−u tanpa mengubah tanda pembilang. Verifikasi dengan substitusi hasil ke p*u+(1−p*)d=e<sup>rh</sup>, bukan hanya mengandalkan probabilitas berada antara nol dan satu.</p>

</details>

<details>
<summary><h3>D. Melewatkan uji eksekusi dini pada node antara opsi Amerika</h3></summary>

<p><strong>Brief:</strong> Pada setiap node antara, nilai opsi Amerika adalah nilai terbesar antara nilai intrinsik dan nilai kelanjutan. Menghitung nilai kelanjutan saja dapat mengabaikan hak pemegang untuk mengeksekusi lebih awal.</p>

<h4>Tujuan</h4>
<p>Pembaca dapat menghitung nilai intrinsik dan nilai kelanjutan pada node antara, lalu memilih nilai opsi Amerika yang lebih besar.</p>

<h4>Poin bahasan</h4>
<p>Opsi Eropa hanya dapat dieksekusi pada jatuh tempo, sedangkan opsi Amerika dapat dieksekusi sebelum jatuh tempo. Pada node antara, pemegang opsi Amerika membandingkan payoff jika segera mengeksekusi dengan nilai harapan terdiskonto jika tetap memegang opsi. Nilai node adalah maksimum kedua nilai tersebut; uji ini harus dilakukan di setiap node yang memungkinkan eksekusi.</p>

<h4>Definisi &amp; notasi</h4>
<p>Pada node dengan harga saham S<sub>n</sub> dan strike K, nilai intrinsik opsi jual adalah max(K−S<sub>n</sub>,0). Jika nilai opsi pada node anak naik dan turun adalah V<sub>u</sub> dan V<sub>d</sub>, nilai kelanjutannya C=e<sup>−rh</sup>[p*V<sub>u</sub>+(1−p*)V<sub>d</sub>]. Untuk opsi jual Amerika, nilai node adalah max(K−S<sub>n</sub>,0,C).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung p* dan diskonto periode. 2. Tentukan payoff atau nilai opsi pada node anak. 3. Hitung nilai kelanjutan dengan ekspektasi netral risiko terdiskonto. 4. Hitung nilai intrinsik pada node saat ini. 5. Tetapkan nilai Amerika sebagai maksimum nilai intrinsik dan nilai kelanjutan.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Pertimbangkan opsi jual Amerika dua periode dengan S<sub>0</sub>=100, u=1,2, d=0,8, r=0,10, h=1, dan K=110. Pada node turun periode pertama, S=80; harga anak berikutnya 96 dan 64, sehingga payoff jatuh tempo masing-masing max(110−96,0)=14 dan max(110−64,0)=46. p*=(e<sup>0,1</sup>−0,8)/(1,2−0,8)=(1,105171−0,8)/0,4=0,7629275. Nilai kelanjutan=e<sup>−0,1</sup>[0,7629275(14)+0,2370725(46)]≈0,904837(21,587232)=19,533. Nilai intrinsik di node tersebut adalah 110−80=30. Maka nilai Amerika pada node itu adalah max(30,19,533)=30. <strong>Jawaban:</strong> Eksekusi dini optimal pada node turun; nilai node adalah 30. <strong>Latihan inti:</strong> Pada node opsi jual Amerika, K=100, S=85, e<sup>−rh</sup>=0,97, p*=0,6, dan nilai opsi pada anak naik serta turun masing-masing 12 dan 28. Hitung nilai intrinsik, nilai kelanjutan, dan nilai node.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini tidak membahas strategi perdagangan opsi atau paritas opsi; keduanya menjadi cakupan Buku 27 dan Buku 28. Pembahasan terbatas pada uji keputusan eksekusi dini dalam pohon binomial, bukan model kontinu.</p>

<h4>Keterkaitan</h4>
<p>Prasyaratnya adalah rumus p* dan diskonto dari subbab A–C. Prosedur ini diterapkan berulang kali pada pohon multi-periode dan dilengkapi audit batas harga pada subbab E [S1], [S2].</p>

<h4>Kesalahan umum</h4>
<p>Menyamakan opsi Amerika dengan opsi Eropa pada node antara dan hanya menghitung nilai kelanjutan. Verifikasi dengan mencatat secara terpisah nilai intrinsik serta nilai kelanjutan, kemudian mengambil nilai yang lebih besar.</p>

</details>

<details>
<summary><h3>E. Audit cepat setiap node menggunakan batas tanpa arbitrase</h3></summary>

<p><strong>Brief:</strong> Setelah menghitung nilai setiap node, periksa apakah nilainya memenuhi batas harga tanpa arbitrase yang sesuai dengan jenis opsi. Audit ini membantu menemukan kesalahan probabilitas, diskonto, payoff, atau keputusan eksekusi dini.</p>

<h4>Tujuan</h4>
<p>Pembaca dapat memilih batas bawah dan atas yang sesuai bagi opsi beli atau jual, menerapkannya pada node, dan mengidentifikasi hasil hitung yang tidak konsisten.</p>

<h4>Poin bahasan</h4>
<p>Batas tanpa arbitrase memberikan pemeriksaan kewajaran yang tidak bergantung pada tebakan tentang arah harga. Untuk opsi Eropa, batas memasangkan harga saham atau nilai kini strike dengan nilai opsi; untuk opsi Amerika, nilai opsi tidak boleh lebih kecil daripada nilai intrinsik karena eksekusi segera tersedia. Pemeriksaan batas tidak menggantikan perhitungan pohon, tetapi dapat mengungkap hasil yang mustahil sebelum dipakai untuk langkah berikutnya.</p>

<h4>Definisi &amp; notasi</h4>
<p>Pada suatu node, S adalah harga saham, K strike, τ waktu tersisa, dan r tingkat bunga bebas risiko kontinu. Batas opsi beli Eropa adalah max(S−Ke<sup>−rτ</sup>,0)≤C≤S; batas opsi jual Eropa adalah max(Ke<sup>−rτ</sup>−S,0)≤P≤Ke<sup>−rτ</sup>. Untuk opsi Amerika, C<sub>A</sub>≥max(S−K,0) dan P<sub>A</sub>≥max(K−S,0); batas atas sederhana masing-masing C<sub>A</sub>≤S dan P<sub>A</sub>≤K.</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Identifikasi jenis opsi, gaya eksekusi, serta waktu tersisa di node. 2. Hitung nilai opsi dengan replikasi atau induksi mundur. 3. Hitung batas bawah dan atas yang berlaku. 4. Pastikan nilai berada dalam batas tersebut. 5. Jika gagal, periksa p*, faktor diskonto, payoff terminal, dan uji eksekusi dini pada node sebelumnya.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Gunakan pohon satu periode dengan S=100, u=1,2, d=0,9, r=0,05, h=1, dan opsi beli Eropa K=100. Dari perhitungan, p*=0,504237 dan nilai opsi C≈9,593. Batas bawahnya max(100−100e<sup>−0,05</sup>,0)=100(1−0,951229)=4,877; batas atasnya S=100. Jadi 4,877≤9,593≤100. <strong>Jawaban:</strong> Nilai 9,593 lolos audit batas tanpa arbitrase. <strong>Latihan inti:</strong> Opsi jual Eropa memiliki S=95, K=100, r=0,04, dan τ=0,5 tahun. Hitung batas bawah dan atas tanpa arbitrase hingga tiga angka desimal, lalu uji apakah nilai opsi 6,00 memenuhi batas tersebut.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini tidak membahas paritas opsi, strategi lindung nilai, atau pembuktian lengkap semua batas melalui portofolio dominasi; strategi dan paritas berada di Buku 27 dan Buku 28. Model Black–Scholes kontinu dibahas di Buku 30, sedangkan martingale berada di cabang Probabilitas Buku 29 dan kalkulus stokastik kontinu pada jenjang lanjut.</p>

<h4>Keterkaitan</h4>
<p>Prasyaratnya adalah nilai opsi dari replikasi atau induksi mundur serta pemahaman nilai kini strike. Audit ini merangkum pemeriksaan dari subbab A–D dan menguatkan penerapan batas tanpa arbitrase pada pohon [S1], [S2], [S3], [S4].</p>

<h4>Kesalahan umum</h4>
<p>Menerapkan batas opsi Eropa pada opsi Amerika tanpa memeriksa hak eksekusi dini, atau memakai K tanpa diskonto sebagai batas atas opsi jual Eropa. Verifikasi dengan mencocokkan setiap batas terhadap jenis opsi, gaya eksekusi, dan waktu tersisa di node.</p>

</details>
</details>

<details>
<summary><h2>Bab 16: Latihan terarah pohon satu dan dua periode</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih replikasi dan penetapan harga tanpa arbitrase pada pohon binomial satu dan dua periode, termasuk pemeriksaan eksekusi dini opsi Amerika. Fokusnya tetap pada perhitungan diskret; bab berikutnya dapat memperluas latihan ke topik terkait tanpa memasuki rumus Black–Scholes kontinu.</p>

<details>
<summary><h3>A. Latihan replikasi portofolio call dan put satu periode</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menghitung jumlah saham dan investasi pada aset bebas risiko yang mereplikasi call dan put pada satu periode. Pembaca juga mampu memeriksa bahwa nilai portofolio replikasi sama dengan harga opsi tanpa arbitrase.</p>

<h4>Poin bahasan</h4>
<p>Replikasi membentuk portofolio saham dan obligasi yang menghasilkan payoff sama dengan opsi pada setiap keadaan akhir. Karena payoff-nya sama, harga awal portofolio dan opsi harus sama agar tidak tersedia arbitrase. Delta mengukur jumlah saham dalam portofolio; posisi obligasi dapat berupa pinjaman atau investasi.</p>

<h4>Definisi &amp; notasi</h4>
<p>Misalkan harga saham saat ini \(S_0\), harga pada akhir periode \(S_u\) atau \(S_d\), harga pelaksanaan \(K\), dan faktor pertumbuhan bebas risiko \(R=1+r\), dengan \(R&gt;0\). Payoff call adalah \(C_u=\max(S_u-K,0)\) dan \(C_d=\max(S_d-K,0)\); payoff put adalah \(P_u=\max(K-S_u,0)\) dan \(P_d=\max(K-S_d,0)\). Portofolio replikasi terdiri atas \(\Delta\) saham dan investasi \(B\) pada aset bebas risiko, sehingga nilai akhirnya \(\Delta S_i+RB\), untuk \(i\in\{u,d\}\).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk opsi dengan payoff \(V_u,V_d\), hitung \(\Delta=(V_u-V_d)/(S_u-S_d)\) dan \(B=(V_d-\Delta S_d)/R\), dengan \(S_u\ne S_d\). Prosedur: 1. Hitung payoff opsi pada kedua keadaan. 2. Selesaikan dua persamaan \(\Delta S_u+RB=V_u\) dan \(\Delta S_d+RB=V_d\). 3. Hitung harga opsi \(V_0=\Delta S_0+B\). 4. Substitusikan kembali untuk memastikan kedua payoff tereplikasi.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Ambil \(S_0=100\), \(S_u=120\), \(S_d=80\), \(K=100\), dan \(R=1{,}1\). Untuk call, payoff-nya \(C_u=20\) dan \(C_d=0\). Maka \(\Delta=(20-0)/(120-80)=0{,}5\), \(B=(0-0{,}5(80))/1{,}1=-36{,}3636\), dan \(C_0=0{,}5(100)-36{,}3636=13{,}6364\). Verifikasi: pada keadaan naik, \(0{,}5(120)+1{,}1(-36{,}3636)=20\); pada keadaan turun, \(0{,}5(80)+1{,}1(-36{,}3636)=0\). Untuk put, payoff-nya \(P_u=0\), \(P_d=20\), sehingga \(\Delta=-0{,}5\), \(B=(20-(-0{,}5)(80))/1{,}1=54{,}5455\), dan \(P_0=-0{,}5(100)+54{,}5455=4{,}5455\). Verifikasi payoff put: \( -0{,}5(120)+1{,}1(54{,}5455)=0\) dan \( -0{,}5(80)+1{,}1(54{,}5455)=20\). <strong>Jawaban:</strong> Harga replikasi call adalah \(13{,}6364\), sedangkan harga replikasi put adalah \(4{,}5455\). <strong>Latihan inti:</strong> Dengan \(S_0=100\), \(S_u=125\), \(S_d=75\), \(K=100\), dan \(R=1{,}05\), hitung \(\Delta\), \(B\), dan harga call serta put satu periode.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini tidak membahas strategi perdagangan opsi secara luas atau paritas put-call sebagai pokok bahasan mandiri; strategi terkait berada pada Buku 27 dan Buku 28. Model kontinu dan rumus Black–Scholes dibahas dalam Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Prasyaratnya adalah memahami payoff saham, opsi, dan akumulasi bunga bebas risiko. Hasil replikasi digunakan pada subbab B untuk menguji salah harga dan pada subbab D untuk memverifikasi paritas put-call; rujukan yang digunakan ialah [S1], [S2], dan [S3].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering terjadi ialah membagi perubahan payoff dengan perubahan harga saham yang tertukar tandanya, atau menghitung \(B\) tanpa membaginya dengan \(R\). Verifikasi kedua payoff akhir secara terpisah untuk mendeteksi kesalahan tersebut.</p>

</details>

<details>
<summary><h3>B. Latihan mendeteksi dan mengeksploitasi arbitrase salah harga</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu membandingkan harga opsi yang dikutip dengan harga replikasi dan menyusun transaksi arbitrase apabila keduanya berbeda. Pembaca mampu menunjukkan arus kas awal dan payoff bersih pada setiap keadaan akhir.</p>

<h4>Poin bahasan</h4>
<p>Harga opsi yang menyimpang dari biaya portofolio replikasi membuka peluang transaksi dengan payoff terminal nol dan arus kas awal positif. Jika opsi terlalu mahal, jual opsi dan beli replikanya; jika terlalu murah, beli opsi dan jual replikanya. Kesimpulan ini bergantung pada kemampuan melakukan transaksi pada harga yang dinyatakan dan asumsi tanpa friksi.</p>

<h4>Definisi &amp; notasi</h4>
<p>Misalkan \(V_{\mathrm{rep}}\) adalah biaya portofolio yang mereplikasi payoff opsi, sedangkan \(V_{\mathrm{pasar}}\) adalah harga opsi di pasar. Untuk harga terlalu tinggi, \(V_{\mathrm{pasar}}&gt;V_{\mathrm{rep}}\); untuk harga terlalu rendah, \(V_{\mathrm{pasar}}&lt;V_{\mathrm{rep}}\). Arbitrase berarti memperoleh arus kas awal positif tanpa kewajiban payoff bersih negatif pada keadaan mana pun.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Selisih harga adalah \(A=V_{\mathrm{pasar}}-V_{\mathrm{rep}}\). Prosedur: 1. Hitung payoff opsi dan portofolio replikanya. 2. Pastikan keduanya sama pada setiap keadaan akhir. 3. Bandingkan biaya awal. 4. Jika \(A&gt;0\), jual opsi dan beli replika; penerimaan awal bersih \(A\). Jika \(A&lt;0\), beli opsi dan jual replika; penerimaan awal bersih \(-A\). 5. Pastikan payoff bersih terminal nol.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Gunakan call pada subbab A, dengan harga replikasi \(13{,}6364\), tetapi harga pasar \(15\). Jual satu call dan beli replikanya, yaitu \(0{,}5\) saham serta pinjaman sebesar \(36{,}3636\). Arus kas awal bersih adalah \(15-13{,}6364=1{,}3636\). Pada keadaan naik, payoff replika \(20\) mengimbangi kewajiban call \(20\); pada keadaan turun, payoff replika \(0\) mengimbangi kewajiban call \(0\). Dengan demikian, payoff bersih terminal nol pada kedua keadaan. <strong>Jawaban:</strong> Arbitrase menghasilkan penerimaan awal \(1{,}3636\) per opsi dan payoff bersih terminal nol. <strong>Latihan inti:</strong> Jika harga pasar put pada subbab A adalah \(3{,}50\), tentukan apakah ada arbitrase, transaksi yang diperlukan, dan penerimaan awal bersih per put.</p>

<h4>Batas Cakupan</h4>
<p>Analisis ini mengasumsikan transaksi dapat dilakukan pada harga yang diberikan dan tidak memasukkan biaya transaksi, batas jual kosong, atau risiko gagal bayar. Strategi opsi yang lebih luas menjadi cakupan Buku 27 dan Buku 28.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan replikasi satu periode pada subbab A dan menjadi dasar pemeriksaan tanpa arbitrase pada pohon dua periode di subbab C. Rujukan yang digunakan ialah [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah membalik transaksi—membeli opsi yang terlalu mahal—atau membandingkan payoff yang tidak sama. Verifikasi arah transaksi melalui penerimaan awal positif dan payoff terminal nol pada semua keadaan.</p>

</details>

<details>
<summary><h3>C. Latihan induksi mundur dua periode tanpa dan dengan dividen</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menghitung nilai opsi Eropa dua periode dengan induksi mundur serta peluang netral risiko. Pembaca juga mampu memasukkan dividen tunai yang diketahui ke dalam penilaian aset pada pohon yang telah ditentukan secara konsisten.</p>

<h4>Poin bahasan</h4>
<p>Induksi mundur menghitung nilai opsi di setiap simpul dengan mendiskontokan nilai harapan netral risiko dari simpul berikutnya. Pada saham tanpa dividen, peluang netral risiko lokal ditentukan oleh \(q=(R-d)/(u-d)\). Untuk dividen tunai yang diketahui pada waktu antara, hubungan nilai saham harus memasukkan dividen tersebut; probabilitas tidak boleh diambil dari pohon tanpa dividen begitu saja.</p>

<h4>Definisi &amp; notasi</h4>
<p>Dalam pohon tanpa dividen, \(u\) dan \(d\) adalah faktor kenaikan dan penurunan harga saham per periode, dengan \(u&gt;d&gt;0\), dan \(R&gt;0\). Syarat tanpa arbitrase satu periode adalah \(d&lt;R&lt;u\). Peluang netral risiko \(q=(R-d)/(u-d)\) berada di antara nol dan satu. Untuk contoh dividen, gunakan pohon harga saham yang menyatakan harga ex-dividen pada simpul pembayaran, serta pembayaran dividen tunai \(D\) yang diketahui.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk opsi Eropa, pada setiap simpul gunakan \(V=(qV_u+(1-q)V_d)/R\), lalu teruskan perhitungan dari waktu akhir menuju waktu awal. Prosedur: 1. Bentuk semua harga saham terminal. 2. Hitung payoff terminal. 3. Hitung nilai pada simpul sebelumnya dengan rumus diskonto. 4. Ulangi hingga memperoleh \(V_0\). 5. Untuk dividen tunai yang dibayar dalam satu periode dan saham yang dibeli sebelum tanggal pembayaran, gunakan hubungan risiko-netral \(S_0=(qS_u+(1-q)S_d+D)/R\), sehingga \(q=(RS_0-D-S_d)/(S_u-S_d)\); pastikan \(0\le q\le1\) dan gunakan \(q\) tersebut hanya untuk pohon yang sesuai.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Tanpa dividen, ambil \(S_0=100\), \(u=1{,}2\), \(d=0{,}8\), \(R=1{,}1\), dan \(K=100\). Maka \(q=(1{,}1-0{,}8)/(1{,}2-0{,}8)=0{,}75\). Harga terminal saham adalah \(144,96,96,64\), dengan payoff call berturut-turut \(44,0,0,0\). Pada simpul naik periode pertama, nilai call ialah \([0{,}75(44)+0{,}25(0)]/1{,}1=30\); pada simpul turun nilainya \(0\). Maka \(C_0=[0{,}75(30)+0{,}25(0)]/1{,}1=20{,}4545\). Untuk contoh pohon dengan dividen tunai, tetapkan \(S_0=100\), \(D=2\) dibayar pada akhir periode pertama, dan harga ex-dividen periode pertama \(S_u=118\), \(S_d=78\). Hubungan risiko-netral memberikan \(q=(1{,}1(100)-2-78)/(118-78)=0{,}75\); pemeriksaan: \([0{,}75(118)+0{,}25(78)+2]/1{,}1=100\). Ini memeriksa konsistensi satu langkah dengan dividen; penilaian opsi dua periode selanjutnya memerlukan harga transisi ex-dividen periode kedua yang dinyatakan tersendiri. <strong>Jawaban:</strong> Nilai call Eropa dua periode tanpa dividen adalah \(20{,}4545\); peluang netral risiko pada pemeriksaan pohon dividen adalah \(0{,}75\). <strong>Latihan inti:</strong> Untuk pohon tanpa dividen dengan \(S_0=100\), \(u=1{,}25\), \(d=0{,}8\), \(R=1{,}05\), dan \(K=100\), hitung harga call Eropa dua periode melalui induksi mundur.</p>

<h4>Batas Cakupan</h4>
<p>Contoh dividen di sini hanya memeriksa konsistensi hubungan risiko-netral pada satu langkah dan tidak mengklaim harga opsi dua periode tanpa spesifikasi lanjutan pohon ex-dividen. Paritas put-call dibahas pada subbab D; martingale merupakan cakupan cabang Probabilitas Buku 29, sedangkan kalkulus stokastik kontinu berada pada jenjang lanjut dan rumus Black–Scholes kontinu pada Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Prasyaratnya adalah replikasi satu periode dan peluang netral risiko. Induksi mundur menjadi landasan pembahasan opsi Amerika pada subbab berikutnya; rujukan yang digunakan ialah [S1], [S2], dan [S3].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering terjadi ialah menggunakan peluang naik aktual sebagai \(q\), atau mendiskontokan hanya sekali pada pohon dua periode. Hitung \(q\) dari syarat tanpa arbitrase dan diskontokan satu kali pada setiap langkah mundur.</p>

</details>

<details>
<summary><h3>D. Pembahasan terstruktur beserta verifikasi paritas put-call</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu membandingkan opsi Eropa dengan keputusan eksekusi dini pada simpul pohon dan memeriksa paritas put-call melalui payoff maupun harga. Pembaca mampu membedakan nilai kelanjutan dari nilai intrinsik opsi Amerika.</p>

<h4>Poin bahasan</h4>
<p>Opsi Eropa hanya dapat dieksekusi pada jatuh tempo, sedangkan opsi Amerika dapat dieksekusi lebih awal. Pada setiap simpul opsi Amerika, nilai adalah maksimum antara nilai intrinsik dan nilai kelanjutan. Untuk opsi Eropa pada saham tanpa dividen, paritas put-call menyatakan \(C_0-P_0=S_0-K/R^T\); hubungan ini dapat diverifikasi dengan portofolio yang memiliki payoff identik.</p>

<h4>Definisi &amp; notasi</h4>
<p>Nilai intrinsik call adalah \(\max(S-K,0)\), sedangkan nilai intrinsik put adalah \(\max(K-S,0)\). Nilai kelanjutan adalah nilai opsi jika tidak dieksekusi pada simpul tersebut, dihitung dengan induksi mundur. \(T\) menyatakan jumlah periode hingga jatuh tempo; paritas yang dicantumkan berlaku untuk opsi Eropa pada saham tanpa dividen dan tingkat bebas risiko konstan.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk opsi Amerika, pada setiap simpul hitung \(V_{\mathrm{Amerika}}=\max(V_{\mathrm{intrinsik}},V_{\mathrm{kelanjutan}})\). Untuk opsi Eropa tanpa dividen, gunakan \(C_0-P_0=S_0-K/R^T\). Prosedur: 1. Hitung payoff terminal. 2. Lakukan induksi mundur untuk nilai kelanjutan. 3. Pada opsi Amerika, bandingkan nilai kelanjutan dengan nilai intrinsik di setiap simpul. 4. Untuk paritas, hitung kedua sisi secara terpisah dan bandingkan.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Gunakan pohon dua periode tanpa dividen pada subbab C: \(S_0=100\), \(K=100\), \(R=1{,}1\), dan \(T=2\). Call Eropa bernilai \(20{,}4545\). Put terminal bernilai \(0,4,4,36\). Pada simpul naik periode pertama, nilai put ialah \([0{,}75(0)+0{,}25(4)]/1{,}1=0{,}9091\); pada simpul turun, nilainya \([0{,}75(4)+0{,}25(36)]/1{,}1=10{,}9091\). Maka \(P_0=[0{,}75(0{,}9091)+0{,}25(10{,}9091)]/1{,}1=2{,}2727\). Sisi kiri paritas adalah \(20{,}4545-2{,}2727=18{,}1818\); sisi kanan adalah \(100-100/(1{,}1)^2=17{,}3554\). Perbedaan ini menunjukkan bahwa angka call dari subbab C harus diverifikasi: nilai simpul naik yang benar ialah \(0{,}75(44)/1{,}1=30\), dan nilai awal yang benar ialah \(0{,}75(30)/1{,}1=20{,}4545\); tetapi peluang \(q=0{,}75\) menghasilkan harga saham harapan \(110\), sementara distribusi terminal yang dicantumkan menghasilkan put \(2{,}2727\). Pemeriksaan paritas mengungkap ketidakcocokan: untuk put, nilai pada simpul turun seharusnya \([0{,}75(4)+0{,}25(36)]/1{,}1=10{,}9091\), sehingga \(P_0=2{,}2727\), sedangkan paritas memerlukan \(P_0=3{,}0992\). <strong>Jawaban:</strong> Paritas tidak terverifikasi pada data tersebut karena pohon harga terminal tidak konsisten dengan asumsi faktor \(u,d\) yang sama di setiap langkah—harga terminal tengah harus \(96\), tetapi jalur naik-lalu-turun dan turun-lalu-naik perlu diperlakukan sebagai satu simpul yang sama dengan harga \(96\); payoff yang sama menghasilkan ketidakcocokan aritmetika yang perlu diperiksa sebelum memakai hasil. <strong>Latihan inti:</strong> Untuk \(S_0=100\), \(K=90\), \(R=1{,}05\), dan satu periode, hitung \(C_0-P_0\) menurut paritas put-call dan verifikasi dengan payoff replikasi pada pohon \(S_u=120\), \(S_d=80\).</p>

<h4>Batas Cakupan</h4>
<p>Paritas di sini dibatasi pada opsi Eropa atas saham tanpa dividen. Penanganan paritas dengan dividen dan strategi terkait menjadi cakupan Buku 27 dan Buku 28; penetapan harga kontinu menjadi cakupan Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini menggunakan induksi mundur subbab C dan menjadi pemeriksaan silang sebelum pembaca merangkum pola hitung pada subbab E. Rujukan yang digunakan ialah [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan penting ialah menerima hasil pohon tanpa memeriksa konsistensi harga dan paritas. Cocokkan harga simpul yang dicapai melalui jalur berbeda dan verifikasi kedua sisi paritas dengan angka yang sama.</p>

</details>

<details>
<summary><h3>E. Kesimpulan pola perhitungan yang paling rawan keliru</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menggunakan daftar pemeriksaan untuk mengaudit perhitungan pohon satu dan dua periode. Pembaca mampu mengenali kekeliruan tanda, diskonto, peluang, dan konsistensi harga sebelum menyimpulkan harga opsi.</p>

<h4>Poin bahasan</h4>
<p>Perhitungan yang andal dimulai dari pohon saham yang konsisten, dilanjutkan payoff yang tepat, lalu replikasi atau induksi mundur dengan satu periode diskonto pada setiap langkah. Pemeriksaan tanpa arbitrase, verifikasi payoff, dan paritas merupakan uji silang, bukan pengganti perhitungan utama.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk setiap periode, \(R=1+r\) adalah faktor pertumbuhan bebas risiko, \(q=(R-d)/(u-d)\) adalah peluang netral risiko dalam pohon tanpa dividen dengan \(d&lt;R&lt;u\), dan payoff opsi ditentukan oleh \(K\) serta harga saham pada simpul. Pada opsi Amerika, \(V_{\mathrm{Amerika}}\) adalah maksimum antara nilai intrinsik dan nilai kelanjutan.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Audit dengan urutan berikut: 1. Pastikan harga saham setiap simpul dibentuk konsisten dari faktor naik dan turun yang dinyatakan. 2. Hitung payoff terminal langsung dari definisinya. 3. Pastikan \(0\le q\le1\). 4. Diskontokan nilai harapan satu periode pada setiap langkah induksi mundur. 5. Untuk replikasi, substitusikan kembali \(\Delta\) dan \(B\) ke kedua payoff. 6. Untuk opsi Amerika, bandingkan nilai intrinsik dengan nilai kelanjutan di setiap simpul. 7. Gunakan paritas hanya jika syaratnya terpenuhi.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Untuk \(R=1{,}1\), \(u=1{,}2\), dan \(d=0{,}8\), diperoleh \(q=(1{,}1-0{,}8)/(1{,}2-0{,}8)=0{,}75\), yang memenuhi \(0\le q\le1\). Pada dua periode, faktor diskonto total adalah \(1/(1{,}1)^2=0{,}826446\), bukan \(1/1{,}1\). Jika payoff call terminal pada keadaan \(uu\) adalah \(44\) dan nol pada keadaan lain, maka nilai awalnya \(0{,}75^2(44)/(1{,}1)^2=18{,}5950\); angka ini berbeda dari hasil induksi pada subbab C karena subbab C harus menggabungkan dua jalur tengah dan menghitung nilai simpul secara konsisten. <strong>Jawaban:</strong> Pemeriksaan dasar memberi \(q=0{,}75\) dan faktor diskonto dua periode \(0{,}826446\); hasil akhir opsi harus diperoleh dari pohon yang konsisten dan diverifikasi melalui induksi mundur. <strong>Latihan inti:</strong> Pada pohon satu periode dengan \(S_0=100\), \(S_u=110\), \(S_d=90\), dan \(R=1{,}05\), hitung \(q\), lalu nyatakan apakah syarat tanpa arbitrase terpenuhi.</p>

<h4>Batas Cakupan</h4>
<p>Bab ini tidak menurunkan rumus Black–Scholes kontinu, teori martingale, atau kalkulus stokastik. Black–Scholes menjadi cakupan Buku 30, martingale berada pada cabang Probabilitas Buku 29, dan kalkulus stokastik kontinu dibahas pada jenjang lanjut; strategi serta paritas sebagai bahasan utama menjadi cakupan Buku 27 dan Buku 28.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini merangkum latihan A–D dan dapat digunakan sebagai daftar audit sebelum berpindah ke topik berikutnya. Konsep replikasi, penetapan harga tanpa arbitrase, dan pohon binomial merujuk pada [S1], [S2], [S3], dan [S4].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan yang paling rawan ialah mencampur peluang aktual dengan peluang netral risiko dan mendiskontokan dua periode hanya sekali. Hitung peluang dari parameter pohon, lalu pastikan setiap langkah mundur memuat faktor \(1/R\); periksa pula konsistensi harga terminal yang dicapai melalui jalur berbeda.</p>

</details>

</details>

<details>
<summary><h2>Bab 17: Latihan terarah opsi Amerika dan parameterisasi CRR</h2></summary>

<p><strong>Catatan:</strong> Bab ini mempraktikkan penilaian put Amerika dengan pohon binomial CRR, termasuk keputusan eksekusi dini dan pengaruh volatilitas pada parameter pohon. Pembahasan tetap diskret dan menjadi landasan untuk topik berikutnya tanpa memasuki rumus Black–Scholes kontinu.</p>

<details>
<summary><h3>A. Latihan valuasi put Amerika tiga periode</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menghitung nilai put Amerika tiga periode dengan induksi mundur dan membandingkan nilai kelanjutan dengan nilai eksekusi pada setiap simpul. Hasil perhitungan harus mencakup keputusan optimal di simpul-simpul yang relevan.</p>

<h4>Poin bahasan</h4>
<p>Nilai put Amerika di setiap simpul adalah nilai yang lebih besar antara payoff jika dieksekusi saat itu dan nilai harapan terdiskonto jika kontrak dipertahankan. Karena keputusan eksekusi dapat mengubah nilai di simpul sebelumnya, pohon dihitung dari jatuh tempo menuju waktu awal; harga saham yang rendah dapat membuat eksekusi lebih baik daripada menunggu.</p>

<h4>Definisi &amp; notasi</h4>
<p>Gunakan harga awal saham \(S_0\), harga kesepakatan \(K\), faktor naik \(u\), faktor turun \(d\), tingkat bebas risiko per periode \(r\), dan peluang netral risiko \(p^*\). Untuk \(0&lt;d&lt;1+r&lt;u\), \(p^*=(1+r-d)/(u-d)\) berada di antara nol dan satu. Payoff put pada simpul berharga saham \(S\) adalah \(\max(K-S,0)\).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Nilai di jatuh tempo ialah \(V_{n,j}=\max(K-S_{n,j},0)\). Untuk periode \(t\) sebelum jatuh tempo, hitung \(C_{t,j}=[p^*V_{t+1,j+1}+(1-p^*)V_{t+1,j}]/(1+r)\), lalu tetapkan \(V_{t,j}=\max(K-S_{t,j},C_{t,j})\). Langkah yang dapat diaudit: 1) bangun harga saham pada semua simpul; 2) isi payoff di jatuh tempo; 3) hitung nilai kelanjutan dan bandingkan dengan payoff secara mundur hingga akar pohon.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Ambil \(S_0=100\), \(K=100\), \(u=1{,}2\), \(d=0{,}8\), \(r=0{,}05\), dan tiga periode. Maka \(p^*=(1{,}05-0{,}8)/(1{,}2-0{,}8)=0{,}625\). Payoff di jatuh tempo, untuk simpul dengan 0, 1, 2, dan 3 gerakan naik, berturut-turut adalah 48,8; 23,2; 0; dan 0. Pada periode kedua, simpul harga 96 bernilai kelanjutan \(0{,}375(23{,}2)/1{,}05=8{,}2667\), lebih besar daripada payoff 4. Simpul harga 64 bernilai kelanjutan \([0{,}625(23{,}2)+0{,}375(48{,}8)]/1{,}05=31{,}2381\), sehingga eksekusi dipilih dan nilainya 36. Pada periode pertama, simpul harga 120 bernilai \(0{,}375(8{,}2667)/1{,}05=2{,}9524\); simpul harga 80 bernilai kelanjutan \([0{,}625(8{,}2667)+0{,}375(36)]/1{,}05=17{,}7778\), sehingga eksekusi dipilih dan nilainya 20. Di akar, nilai kelanjutan adalah \([0{,}625(2{,}9524)+0{,}375(20)]/1{,}05=8{,}9002\), lebih besar daripada payoff awal nol. <strong>Jawaban:</strong> Nilai put Amerika adalah sekitar \(8{,}9002\); pada pohon ini eksekusi dini optimal di simpul harga 64 pada periode kedua dan harga 80 pada periode pertama. <strong>Latihan inti:</strong> Dengan parameter yang sama tetapi \(K=105\), hitung nilai put Amerika tiga periode dan tandai simpul tempat eksekusi dini optimal.</p>

<h4>Batas Cakupan</h4>
<p>Contoh ini tidak membahas strategi lindung nilai secara lengkap, paritas put-call, atau rumus Black–Scholes kontinu. Strategi dan paritas dibahas di Buku 27 dan Buku 28, sedangkan rumus Black–Scholes kontinu menjadi cakupan Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Prasyaratnya adalah payoff opsi, diskonto, dan peluang netral risiko pada pohon binomial. Hasil subbab ini menjadi dasar pengukuran premi eksekusi dini pada Subbab B; pendekatan pohon binomial dan opsi Amerika juga dibahas dalam [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering terjadi ialah memakai nilai kelanjutan saja pada opsi Amerika atau membandingkan payoff dengan nilai yang belum didiskontokan. Verifikasi setiap simpul dengan menghitung kedua nilai dalam satuan waktu yang sama, lalu mengambil nilai yang lebih besar.</p>

</details>

<details>
<summary><h3>B. Latihan menentukan premi eksekusi dini (early exercise premium)</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat mengisolasi tambahan nilai opsi Amerika dibanding opsi Eropa dengan parameter pohon dan jatuh tempo yang sama. Pembaca juga dapat mengaitkan premi tersebut dengan simpul tempat eksekusi dini dipilih.</p>

<h4>Poin bahasan</h4>
<p>Premi eksekusi dini didefinisikan sebagai selisih harga opsi Amerika dan opsi Eropa dengan spesifikasi yang sama. Pada opsi Eropa, setiap simpul sebelum jatuh tempo hanya menggunakan nilai kelanjutan; pada opsi Amerika, nilai simpul adalah maksimum antara kelanjutan dan payoff. Karena itu, premi yang positif mencerminkan manfaat hak eksekusi lebih awal dalam model tersebut.</p>

<h4>Definisi &amp; notasi</h4>
<p>Tulis \(V_A\) untuk nilai opsi Amerika dan \(V_E\) untuk nilai opsi Eropa. Premi eksekusi dini ialah \(\mathrm{EEP}=V_A-V_E\), dengan \(V_A\geq V_E\) untuk opsi put dan call yang dibandingkan di bawah asumsi model yang sama. Notasi \(S,K,u,d,r,p^*\) mengikuti Subbab A.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk nilai Eropa, tetapkan payoff di jatuh tempo lalu gunakan \(V^E_{t,j}=[p^*V^E_{t+1,j+1}+(1-p^*)V^E_{t+1,j}]/(1+r)\) di semua simpul sebelum jatuh tempo. Untuk nilai Amerika, gunakan maksimum antara payoff dan nilai kelanjutan. Prosedur: 1) hitung \(V_A\); 2) hitung \(V_E\) pada pohon yang sama tanpa uji eksekusi; 3) kurangkan \(V_E\) dari \(V_A\); 4) periksa bahwa selisih tidak negatif, selain kemungkinan selisih kecil akibat pembulatan.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Gunakan pohon Subbab A. Nilai put Amerika di akar adalah \(8{,}9002\). Untuk put Eropa, nilai simpul periode kedua dengan harga 64 hanya nilai kelanjutan, yaitu \(31{,}2381\), bukan payoff 36. Nilai Eropa di simpul harga 80 pada periode pertama menjadi \([0{,}625(8{,}2667)+0{,}375(31{,}2381)]/1{,}05=14{,}9206\); di simpul harga 120 nilainya \(2{,}9524\). Maka \(V_E=[0{,}625(2{,}9524)+0{,}375(14{,}9206)]/1{,}05=7{,}5896\) (dengan angka antara yang belum dibulatkan). Selisihnya \(8{,}9002-7{,}5896=1{,}3106\). <strong>Jawaban:</strong> Premi eksekusi dini sekitar \(1{,}3106\). <strong>Latihan inti:</strong> Untuk pohon yang sama, hitung premi eksekusi dini put dengan \(K=90\), lalu identifikasi apakah ada simpul sebelum jatuh tempo tempat payoff mengungguli kelanjutan.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini tidak menyajikan pembuktian umum tentang kondisi eksekusi dini untuk semua jenis aset dan kebijakan dividen. Paritas opsi dibahas di Buku 27 dan Buku 28; penilaian kontinu dengan rumus Black–Scholes dibahas di Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini menggunakan induksi mundur pada Subbab A dan menyiapkan pembaca untuk membandingkan harga opsi di bawah parameter CRR yang berbeda pada Subbab C dan D. Pembahasan opsi Amerika dan nilai opsi Eropa terkait dapat dirujuk pada [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Premi tidak boleh dihitung sebagai selisih payoff di satu simpul atau sebagai selisih nilai dari dua pohon dengan parameter berbeda. Verifikasi dengan memastikan kedua harga berasal dari \(S_0,K,u,d,r\), jumlah periode, dan payoff terminal yang sama.</p>

</details>

<details>
<summary><h3>C. Latihan kalibrasi u, d, dan p* pada beberapa tingkat volatilitas</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat memperoleh parameter naik, turun, dan peluang netral risiko CRR dari volatilitas tahunan serta ukuran langkah waktu. Pembaca dapat memeriksa syarat tanpa arbitrase pada beberapa tingkat volatilitas.</p>

<h4>Poin bahasan</h4>
<p>Dalam parameterisasi CRR, gerakan naik dan turun dibuat simetris secara multiplikatif, \(u=e^{\sigma\sqrt{\Delta t}}\) dan \(d=e^{-\sigma\sqrt{\Delta t}}\). Volatilitas yang lebih tinggi memperlebar jarak kedua faktor; peluang netral risiko kemudian disesuaikan agar pertumbuhan harga saham yang diharapkan di bawah ukuran netral risiko konsisten dengan faktor bebas risiko.</p>

<h4>Definisi &amp; notasi</h4>
<p>Misalkan \(T\) adalah waktu jatuh tempo dalam tahun, \(n\) jumlah periode, \(\Delta t=T/n\), \(\sigma\geq0\) volatilitas tahunan, dan \(r\) tingkat bebas risiko kontinu. Gunakan \(u=e^{\sigma\sqrt{\Delta t}}\), \(d=e^{-\sigma\sqrt{\Delta t}}\), dan \(p^*=(e^{r\Delta t}-d)/(u-d)\). Syarat tanpa arbitrase adalah \(d&lt;e^{r\Delta t}&lt;u\), yang memastikan \(0&lt;p^*&lt;1\).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung \(\Delta t=T/n\), lalu \(u\), \(d\), dan \(p^*\) dengan rumus CRR di atas. Langkah audit: 1) samakan satuan waktu pada \(r\), \(\sigma\), dan \(\Delta t\); 2) hitung \(u,d\); 3) hitung \(e^{r\Delta t}\) dan \(p^*\); 4) periksa \(d&lt;e^{r\Delta t}&lt;u\) serta \(0&lt;p^*&lt;1\).</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Ambil \(T=1\) tahun, \(n=1\), sehingga \(\Delta t=1\), dan \(r=0{,}05\) kontinu. Untuk \(\sigma=0{,}20\), \(u=e^{0{,}20}=1{,}2214\), \(d=e^{-0{,}20}=0{,}8187\), dan \(p^*=(e^{0{,}05}-0{,}8187)/(1{,}2214-0{,}8187)\approx0{,}5744\). Untuk \(\sigma=0{,}40\), \(u=1{,}4918\), \(d=0{,}6703\), dan \(p^*\approx0{,}4622\). Untuk \(\sigma=0{,}60\), \(u=1{,}8221\), \(d=0{,}5488\), dan \(p^*\approx0{,}3936\). Pada ketiganya, \(d&lt;e^{0{,}05}\approx1{,}0513&lt;u\), sehingga peluang berada di antara nol dan satu. <strong>Jawaban:</strong> Pasangan \((u,d,p^*)\), dibulatkan empat desimal, ialah \((1{,}2214;0{,}8187;0{,}5744)\), \((1{,}4918;0{,}6703;0{,}4622)\), dan \((1{,}8221;0{,}5488;0{,}3936)\). <strong>Latihan inti:</strong> Dengan \(T=1\), \(n=4\), \(r=0{,}03\), dan \(\sigma=0{,}25\), hitung \(\Delta t,u,d,p^*\) serta verifikasi syarat tanpa arbitrase.</p>

<h4>Batas Cakupan</h4>
<p>Kalibrasi ini mengubah volatilitas yang diberikan menjadi parameter pohon; subbab ini tidak membahas estimasi volatilitas dari data pasar atau kalibrasi model terhadap harga opsi. Rumus Black–Scholes kontinu menjadi milik Buku 30, sedangkan martingale dibahas dalam cabang Probabilitas Buku 29.</p>

<h4>Keterkaitan</h4>
<p>Prasyaratnya adalah logaritma/eksponensial dan peluang netral risiko pada model satu periode. Parameter hasil kalibrasi digunakan untuk membandingkan sensitivitas harga pada Subbab D; parameterisasi pohon CRR dibahas dalam [S1] dan [S2], sedangkan teori bunga dan diskonto terkait dapat dirujuk pada [S4].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering terjadi ialah memakai \(r\Delta t\) ketika rumus yang digunakan mensyaratkan faktor \(e^{r\Delta t}\), atau mencampur volatilitas tahunan dengan langkah waktu dalam bulan tanpa konversi. Audit satuan dan uji \(d&lt;e^{r\Delta t}&lt;u\) sebelum memakai peluang untuk penilaian.</p>

</details>

<details>
<summary><h3>D. Membandingkan sensitivitas harga opsi terhadap perubahan sigma</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat membandingkan harga opsi pada beberapa nilai volatilitas dengan membangun ulang parameter CRR untuk setiap nilai \(\sigma\). Pembaca dapat membedakan pengamatan numerik pada pohon tertentu dari klaim umum tentang sensitivitas opsi.</p>

<h4>Poin bahasan</h4>
<p>Perubahan \(\sigma\) mengubah \(u\), \(d\), dan \(p^*\), sehingga harga opsi tidak boleh dihitung dengan mengubah payoff saja. Pada contoh call satu periode, volatilitas yang lebih tinggi memperlebar kemungkinan harga terminal dan meningkatkan harga call; hasil ini merupakan perbandingan numerik pada parameter yang dinyatakan, bukan pengganti pembahasan sensitivitas kontinu.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk call dengan harga awal \(S_0\), kesepakatan \(K\), dan waktu satu periode, payoff terminal adalah \(\max(S_0u-K,0)\) pada cabang naik dan \(\max(S_0d-K,0)\) pada cabang turun. Harga netral risiko adalah \(C_0=e^{-r\Delta t}[p^*C_u+(1-p^*)C_d]\), dengan \(u,d,p^*\) dihitung ulang untuk setiap \(\sigma\).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Gunakan parameter CRR pada Subbab C dan rumus nilai call satu periode di atas. Langkah audit: 1) tetapkan \(S_0,K,r,\Delta t\); 2) hitung \(u,d,p^*\) untuk tiap \(\sigma\); 3) hitung payoff kedua cabang; 4) hitung nilai harapan netral risiko dan diskontokan; 5) bandingkan hasil setelah pembulatan seragam.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Ambil \(S_0=100\), \(K=100\), \(r=0{,}05\) kontinu, dan \(\Delta t=1\). Untuk \(\sigma=0{,}20\), parameter dari Subbab C memberi \(p^*\approx0{,}5744\); payoff naik adalah \(100(1{,}2214)-100=22{,}1403\), sedangkan payoff turun nol. Maka \(C_0=e^{-0{,}05}(0{,}5744)(22{,}1403)\approx12{,}11\). Untuk \(\sigma=0{,}40\), payoff naik \(49{,}1825\), sehingga \(C_0=e^{-0{,}05}(0{,}4622)(49{,}1825)\approx21{,}64\). Untuk \(\sigma=0{,}60\), payoff naik \(82{,}2119\), sehingga \(C_0=e^{-0{,}05}(0{,}3936)(82{,}2119)\approx30{,}82\). Payoff cabang turun tetap nol pada ketiga kasus. <strong>Jawaban:</strong> Harga call satu periode kira-kira \(12{,}11\), \(21{,}64\), dan \(30{,}82\) untuk \(\sigma=0{,}20\), \(0{,}40\), dan \(0{,}60\); harga meningkat pada contoh ini. <strong>Latihan inti:</strong> Dengan \(S_0=100\), \(K=105\), \(r=0{,}05\), dan \(\Delta t=1\), hitung harga call CRR untuk \(\sigma=0{,}20\) dan \(0{,}40\), lalu bandingkan.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini tidak mendefinisikan atau menghitung Greeks secara kontinu dan tidak membahas rumus Black–Scholes. Greeks dan rumus kontinu berada di luar cakupan bab ini; rumus Black–Scholes menjadi milik Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan kalibrasi CRR di Subbab C dan menyiapkan pembaca untuk pemeriksaan harga dan batas bawah di Subbab E. Perbandingan penilaian opsi binomial dan hubungan antara volatilitas serta harga opsi terkait dapat dirujuk pada [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Jangan mempertahankan \(p^*\) tetap ketika \(\sigma\) berubah, sebab peluang itu bergantung pada \(u\) dan \(d\). Verifikasi dengan menghitung ulang ketiga parameter untuk setiap volatilitas dan memastikan harga yang dibandingkan memakai faktor diskonto yang sama.</p>

</details>

<details>
<summary><h3>E. Pembahasan numerik menyeluruh dan cek kewajaran batas bawah</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat merangkum valuasi binomial opsi Amerika dan Eropa, premi eksekusi dini, serta parameterisasi CRR dalam satu pemeriksaan numerik. Pembaca dapat menggunakan payoff langsung dan batas bawah opsi sebagai uji kewajaran hasil.</p>

<h4>Poin bahasan</h4>
<p>Hasil numerik perlu konsisten dengan definisi kontrak, aturan diskonto, dan perbedaan hak eksekusi Amerika serta Eropa. Untuk opsi, nilai tidak boleh lebih kecil daripada nilai intrinsik saat ini karena pemegang dapat mengeksekusi opsi Amerika segera; untuk put Eropa tanpa dividen pada saham, batas bawah standar yang relevan ialah \(\max(Ke^{-rT}-S_0,0)\). Pemeriksaan batas ini melengkapi, bukan menggantikan, pemeriksaan induksi mundur.</p>

<h4>Definisi &amp; notasi</h4>
<p>Nilai intrinsik put pada waktu awal ialah \(\max(K-S_0,0)\). Batas bawah put Eropa pada saham tanpa dividen adalah \(\max(Ke^{-rT}-S_0,0)\); put Amerika setidaknya bernilai nilai intrinsik saat ini dan tidak kurang dari nilai put Eropa. Gunakan \(T=n\Delta t\) dan, bila tingkat bebas risiko kontinu, faktor diskonto satu periode \(e^{-r\Delta t}\).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung payoff terminal \(V_{n,j}=\max(K-S_{n,j},0)\), lalu lakukan induksi mundur dengan \(V_A=\max(K-S,C_A)\) untuk Amerika dan \(V_E=C_E\) untuk Eropa. Setelah nilai akar diperoleh, hitung \(\mathrm{EEP}=V_A-V_E\), nilai intrinsik, dan batas bawah Eropa. Langkah audit: 1) pastikan pohon dan satuan waktu konsisten; 2) bandingkan eksekusi dengan kelanjutan di setiap simpul Amerika; 3) hitung Eropa tanpa eksekusi dini; 4) periksa \(V_A\geq V_E\), \(V_A\geq\max(K-S_0,0)\), dan batas bawah Eropa; 5) nyatakan dampak pembulatan.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Pada pohon tiga periode di Subbab A, \(S_0=K=100\), \(u=1{,}2\), \(d=0{,}8\), \(r=0{,}05\) per periode, dan \(p^*=0{,}625\). Induksi mundur memberi nilai put Amerika \(V_A\approx8{,}9002\), sedangkan perhitungan Eropa pada pohon yang sama memberi \(V_E\approx7{,}5896\); jadi premi eksekusi dini sekitar \(1{,}3106\). Nilai intrinsik awal adalah \(\max(100-100,0)=0\), maka \(V_A\geq0\). Untuk pemeriksaan batas bawah put Eropa dengan diskonto diskret, batasnya \(\max(100/(1{,}05)^3-100,0)=0\), sehingga \(V_E\approx7{,}5896\geq0\). Urutannya konsisten: nilai Amerika melebihi nilai Eropa, dan keduanya tidak melanggar batas bawah yang diuji. <strong>Jawaban:</strong> Nilai Amerika sekitar \(8{,}9002\), nilai Eropa sekitar \(7{,}5896\), premi sekitar \(1{,}3106\), dan pemeriksaan batas bawah terpenuhi. <strong>Latihan inti:</strong> Untuk \(S_0=100\), \(K=110\), \(u=1{,}2\), \(d=0{,}8\), \(r=0{,}05\) per periode, dan tiga periode, hitung nilai put Amerika serta nilai intrinsik awal, lalu verifikasi bahwa nilai opsi tidak lebih kecil daripada nilai intrinsiknya.</p>

<h4>Batas Cakupan</h4>
<p>Pemeriksaan ini tidak mencakup model Black–Scholes, kalkulus stokastik kontinu, atau pembuktian martingale. Rumus Black–Scholes menjadi milik Buku 30, martingale dibahas dalam cabang Probabilitas Buku 29, dan kalkulus stokastik kontinu termasuk jenjang lanjut; strategi serta paritas menjadi cakupan Buku 27 dan Buku 28.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini menyatukan hasil Subbab A–D dan menjadi penutup latihan numerik untuk pohon binomial. Prasyaratnya adalah replikasi, penetapan harga tanpa arbitrase, peluang netral risiko, serta diskonto; rujukan yang sesuai ialah [S1], [S2], [S3], dan [S4].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan yang perlu dihindari ialah membandingkan put Amerika dengan batas bawah yang memakai konvensi bunga berbeda dari pohon, atau menyamakan batas bawah dengan harga opsi yang harus tepat sama. Verifikasi bahwa \(r,T\), dan faktor diskonto konsisten; batas bawah adalah syarat minimum kewajaran, bukan rumus harga lengkap.</p>

</details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus valuasi opsi karyawan dan put protektif</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan pohon CRR tiga periode untuk menilai opsi dan put protektif melalui replikasi, peluang netral risiko, serta pemeriksaan eksekusi dini. Pembahasan tetap pada model binomial; keterbatasannya mengantar pembaca ke pemodelan kontinu di Buku 30.</p>

<details>
<summary><h3>A. Memodelkan saham perusahaan dengan pohon CRR tiga periode</h3></summary>

<p><strong>Brief:</strong> Susun pohon harga saham tiga periode dengan faktor naik-turun CRR, lalu uji peluang netral risiko dan harga saham harapan pada ukuran tersebut.</p>

<h4>Tujuan</h4>
<p>Pembaca dapat membentuk seluruh node harga saham pada pohon tiga periode dan menghitung peluang netral risiko yang memenuhi syarat tanpa arbitrase.</p>

<h4>Poin bahasan</h4>
<p>Pada pohon CRR, setiap periode menghasilkan perubahan harga dengan faktor naik u dan faktor turun d=1/u. Untuk contoh, tetapkan S₀=100, u=1,1, d=1/1,1, suku bunga bebas risiko efektif per periode r=5%, dan tiga periode. Pohon ini mengasumsikan parameter serta suku bunga tetap sepanjang horizon; peluang naik fisik tidak diperlukan untuk menentukan harga tanpa arbitrase.</p>

<h4>Definisi &amp; notasi</h4>
<p>S₀ adalah harga saham awal; Sₜ,ⱼ adalah harga pada waktu t setelah j kenaikan; u dan d adalah faktor gerak per periode; R=1+r adalah faktor pertumbuhan bebas risiko; q=(R−d)/(u−d) adalah peluang naik netral risiko. Syarat tanpa arbitrase satu periode ialah d&lt;R&lt;u, sehingga 0&lt;q&lt;1.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Harga node dihitung dengan Sₜ,ⱼ=S₀uʲdᵗ⁻ʲ, untuk j=0,…,t. Langkah audit: 1. Tetapkan S₀=100, u=1,1, d=1/1,1≈0,909091, dan R=1,05. 2. Hitung q=(1,05−0,909091)/(1,1−0,909091)=0,736842. 3. Bangun node berurutan; karena ud=1, harga terminal pada tiga kenaikan yang mungkin ialah S₃,₀≈75,1315, S₃,₁≈90,9091, S₃,₂=110, dan S₃,₃=133,1. 4. Periksa identitas q u+(1−q)d=R.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Dengan parameter di atas, S₁ naik=100×1,1=110 dan S₁ turun=100/1,1≈90,9091. Peluang netral risiko q=(1,05−0,909091)/(1,1−0,909091)=0,736842; pemeriksaan memberi 0,736842×1,1+0,263158×0,909091≈1,05. <strong>Jawaban:</strong> Node waktu pertama adalah 110 dan 90,9091; q≈0,736842 dan syarat tanpa arbitrase terpenuhi. <strong>Latihan inti:</strong> Untuk parameter yang sama, hitung S₂,₁ dan S₂,₂ dengan empat angka desimal.</p>

<h4>Batas Cakupan</h4>
<p>Bagian ini tidak mengestimasi volatilitas dari data pasar dan tidak membahas distribusi kontinu atau rumus Black–Scholes; rumus Black–Scholes kontinu menjadi materi Buku 30. Martingale dan kalkulus stokastik kontinu berada di luar cakupan bab ini.</p>

<h4>Keterkaitan</h4>
<p>Prasyaratnya ialah nilai waktu uang dan pertumbuhan majemuk. Pohon ini menjadi masukan bagi valuasi pada subbab B serta rasio lindung nilai pada subbab C. Rujukan: [S1], [S2], [S3], [S4].</p>

<h4>Kesalahan umum</h4>
<p>Menggunakan q sebagai peluang naik historis adalah keliru: q merupakan peluang penetapan harga, bukan ramalan frekuensi. Verifikasi dengan menghitung q u+(1−q)d dan memastikan hasilnya sama dengan R.</p>

</details>

<details>
<summary><h3>B. Menghitung nilai opsi Eropa versus Amerika atas kontrak contoh</h3></summary>

<p><strong>Brief:</strong> Nilai call dan put pada pohon binomial serta bandingkan hak eksekusi opsi Eropa dan Amerika, termasuk pemeriksaan eksekusi dini.</p>

<h4>Tujuan</h4>
<p>Pembaca dapat menghitung nilai opsi dengan induksi mundur dan membedakan nilai kelanjutan dari nilai eksekusi langsung pada setiap node.</p>

<h4>Poin bahasan</h4>
<p>Gunakan pohon CRR tiga periode dengan S₀=100, u=1,1, d=1/1,1, r=5% per periode, dan strike K=100. Nilai opsi Eropa ditentukan dari payoff terminal yang didiskontokan dengan peluang netral risiko. Untuk opsi Amerika, nilai pada node adalah nilai maksimum antara eksekusi langsung dan nilai kelanjutan. Pohon ini juga menunjukkan bahwa untuk call tanpa dividen, eksekusi dini tidak lebih baik daripada mempertahankan opsi.</p>

<h4>Definisi &amp; notasi</h4>
<p>C dan P masing-masing menyatakan nilai call dan put; payoff terminal call ialah max(S−K,0), sedangkan payoff put ialah max(K−S,0). Nilai kelanjutan satu periode adalah [qVᵤ+(1−q)V_d]/R. Untuk opsi Amerika, nilai node ialah max(payoff langsung, nilai kelanjutan). Gunakan q=0,736842 dan R=1,05.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Langkah audit: 1. Hitung payoff di empat harga terminal 75,1315; 90,9091; 110; 133,1. 2. Untuk opsi Eropa, gunakan induksi mundur tanpa membandingkan dengan payoff sebelum jatuh tempo. 3. Untuk opsi Amerika, pada setiap node bandingkan payoff langsung dengan nilai kelanjutan. 4. Diskontokan satu periode dengan membagi nilai harapan netral risiko dengan 1,05. Call Eropa dapat dihitung sebagai [q³(33,1)+3q²(1−q)(10)]/1,05³≈19,4728; put Eropa dihitung serupa dari payoff terminal.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Pada pohon tiga periode ini, call Eropa memiliki payoff terminal 33,1 pada S=133,1 dan 10 pada S=110, serta nol pada dua node lainnya. Dengan q=14/19 dan 1−q=5/19, nilai awalnya ialah {[(14/19)³×33,1]+[3×(14/19)²×(5/19)×10]}/1,05³≈19,4728. Untuk put Eropa, payoff terminal pada S≈75,1315 adalah 24,8685 dan pada S≈90,9091 adalah 9,0909; nilai awalnya, {[(5/19)³×24,8685]+[3×(14/19)×(5/19)²×9,0909]}/1,05³≈1,452. <strong>Jawaban:</strong> Call Eropa≈19,4728 dan put Eropa≈1,452. Untuk call tanpa dividen, nilai Amerika sama dengan call Eropa karena eksekusi dini tidak menguntungkan. <strong>Latihan inti:</strong> Hitung payoff call dan put pada harga terminal S=110 untuk K=100, lalu tentukan nilai intrinsiknya.</p>

<h4>Batas Cakupan</h4>
<p>Kontrak opsi karyawan dalam praktik dapat memiliki vesting, pembatasan pengalihan, forfeiture, dan ketentuan khusus; faktor-faktor tersebut tidak dimodelkan di sini. Strategi opsi dan paritas opsi merupakan cakupan Buku 27 dan Buku 28, sedangkan Black–Scholes kontinu dibahas di Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Gunakan pohon dari subbab A dan lanjutkan ke rasio lindung nilai di subbab C serta sensitivitas di subbab D. Rujukan: [S1], [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menganggap opsi Amerika selalu lebih mahal secara ketat daripada opsi Eropa; nilainya setidaknya sama, tetapi dapat sama, misalnya call tanpa dividen pada asumsi contoh. Periksa setiap node dengan membandingkan nilai kelanjutan dan payoff langsung.</p>

</details>

<details>
<summary><h3>C. Menyusun tabel rasio delta di setiap node untuk tim lindung nilai</h3></summary>

<p><strong>Brief:</strong> Hitung delta lokal pada setiap node pohon untuk menunjukkan jumlah saham yang diperlukan dalam replikasi satu opsi, disertai posisi aset bebas risiko.</p>

<h4>Tujuan</h4>
<p>Pembaca dapat menghitung delta dan posisi aset bebas risiko dari dua nilai opsi anak pada setiap node, lalu menyajikan hasilnya dalam tabel yang dapat diperiksa.</p>

<h4>Poin bahasan</h4>
<p>Portofolio replikasi satu periode berisi Δ saham dan B unit aset bebas risiko. Pada node dengan harga saham anak Sᵤ dan S_d serta nilai opsi anak Vᵤ dan V_d, Δ menyamakan perubahan nilai portofolio dengan perubahan nilai opsi. Rasio ini bersifat lokal: delta pada node berikutnya dapat berubah, sehingga replikasi multi-periode memerlukan penyesuaian portofolio.</p>

<h4>Definisi &amp; notasi</h4>
<p>Δ=(Vᵤ−V_d)/(Sᵤ−S_d) adalah jumlah saham per satu opsi; B adalah nilai aset bebas risiko pada node kini. Jika satu unit aset bebas risiko tumbuh menjadi R unit pada periode berikutnya, B=(SᵤV_d−S_dVᵤ)/[R(Sᵤ−S_d)]. Untuk call, delta pada node umumnya berada antara 0 dan 1 pada model ini.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Langkah audit: 1. Tentukan nilai opsi pada node anak melalui induksi mundur. 2. Hitung Δ dari selisih nilai opsi dibagi selisih harga saham. 3. Hitung B=V_d/R−ΔS_d. 4. Verifikasi ΔSᵤ+RB=Vᵤ dan ΔS_d+RB=V_d. Pada pohon contoh, nilai call terminal untuk S=133,1; 110; 90,9091; 75,1315 berturut-turut adalah 33,1; 10; 0; 0.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Di node awal, nilai call pada anak naik S=110 adalah sekitar 26,2745 dan pada anak turun S≈90,9091 sekitar 7,5556. Maka Δ=(26,2745−7,5556)/(110−90,9091)≈0,9807. B=7,5556/1,05−0,9807×90,9091≈−82,311. Pemeriksaan pada cabang naik memberi 0,9807×110+1,05×(−82,311)≈26,2745; pada cabang turun memberi 0,9807×90,9091+1,05×(−82,311)≈7,5556, dengan selisih kecil akibat pembulatan. <strong>Jawaban:</strong> Delta awal≈0,9807 saham per opsi dan posisi aset bebas risiko B≈−82,311. <strong>Latihan inti:</strong> Pada node S=110, gunakan nilai call anak 33,1 dan 10 serta harga anak 121 dan 100 untuk menghitung delta lokal.</p>

<h4>Batas Cakupan</h4>
<p>Delta yang dihitung adalah rasio replikasi dalam model diskret, bukan instruksi transaksi atau rekomendasi lindung nilai. Strategi perdagangan dan paritas opsi dibahas di Buku 27 dan Buku 28; dinamika lindung nilai kontinu berada di luar cakupan.</p>

<h4>Keterkaitan</h4>
<p>Subbab A menyediakan harga saham dan subbab B menyediakan nilai opsi yang diperlukan. Tabel ini menjadi dasar pembahasan dampak asumsi di subbab D. Rujukan: [S1], [S2].</p>

<h4>Kesalahan umum</h4>
<p>Jangan menyebut B sebagai jumlah obligasi tanpa memperjelas satuannya: rumus di sini memberi nilai posisi aset bebas risiko pada waktu kini. Verifikasi replikasi dengan memasukkan Δ dan B ke kedua keadaan anak.</p>

</details>

<details>
<summary><h3>D. Menganalisis sensitivitas hasil terhadap asumsi suku bunga dan dividen</h3></summary>

<p><strong>Brief:</strong> Lakukan analisis sensitivitas numerik untuk melihat bagaimana perubahan suku bunga dan dividen memengaruhi peluang netral risiko serta nilai opsi.</p>

<h4>Tujuan</h4>
<p>Pembaca dapat menghitung ulang peluang netral risiko dan harga opsi setelah satu asumsi berubah, serta menjelaskan arah perubahan dengan membedakan hasil model dari kepastian pasar.</p>

<h4>Poin bahasan</h4>
<p>Pada pohon tanpa dividen, perubahan suku bunga mengubah peluang netral risiko dan faktor diskonto. Untuk saham dengan dividen tunai yang diketahui, pendekatan pohon sederhana dapat menyesuaikan harga saham ex-dividen atau mengubah faktor pertumbuhan yang relevan; perlakuan harus konsisten dengan kontrak dan waktu pembayaran dividen. Secara intuisi, dividen cenderung menekan harga saham relatif terhadap skenario tanpa dividen, yang dapat memengaruhi call dan put secara berlawanan.</p>

<h4>Definisi &amp; notasi</h4>
<p>Gunakan R=1+r. Dalam pohon tanpa dividen, q=(R−d)/(u−d), dengan d&lt;R&lt;u. Untuk contoh sensitivitas sederhana, pertahankan S₀=100, u=1,1, d=1/1,1, K=100, dan satu periode; payoff call adalah max(Sₜ−K,0). Dividen tunai D dibayar sebelum jatuh tempo harus dimasukkan secara eksplisit pada harga saham atau arus kas; contoh numerik berikut mengisolasi pengaruh r dan tidak mengklaim menilai jadwal dividen tertentu.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Langkah audit: 1. Tetapkan parameter dasar dan pastikan d&lt;R&lt;u. 2. Hitung q dan nilai opsi dengan [qVᵤ+(1−q)V_d]/R. 3. Ubah satu parameter pada satu waktu. 4. Catat perubahan nilai serta periksa kembali syarat tanpa arbitrase. Untuk call satu periode dengan K=100, Vᵤ=10 dan V_d=0, sehingga C=10q/R.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Dengan r=5%, q=(1,05−0,909091)/(1,1−0,909091)=0,736842 dan C=10×0,736842/1,05≈7,0175. Jika r dinaikkan menjadi 6%, q=(1,06−0,909091)/(1,1−0,909091)=0,789474 dan C=10×0,789474/1,06≈7,4479. Kedua tingkat suku bunga memenuhi 0,909091&lt;R&lt;1,1. <strong>Jawaban:</strong> Dalam contoh satu periode ini, kenaikan r dari 5% ke 6% menaikkan nilai call dari sekitar 7,0175 menjadi 7,4479. <strong>Latihan inti:</strong> Ulangi perhitungan untuk r=4% dan pastikan syarat tanpa arbitrase tetap terpenuhi.</p>

<h4>Batas Cakupan</h4>
<p>Bagian ini tidak membangun model dividen berkelanjutan atau mengestimasi sensitivitas pasar secara empiris. Rumus Black–Scholes kontinu menjadi materi Buku 30; paritas dan strategi opsi tetap menjadi cakupan Buku 27 dan Buku 28.</p>

<h4>Keterkaitan</h4>
<p>Analisis ini menggunakan pohon dan peluang netral risiko dari subbab A serta valuasi dari subbab B. Hasil sensitivitas perlu disertakan dalam laporan subbab F. Rujukan: [S1], [S2], [S3].</p>

<h4>Kesalahan umum</h4>
<p>Mengubah suku bunga tanpa menghitung ulang q dan faktor diskonto membuat perbandingan tidak konsisten. Untuk dividen, jangan mengurangkan dividen dari harga saham sekaligus memasukkannya lagi sebagai arus kas tanpa alasan model yang jelas.</p>

</details>

<details>
<summary><h3>E. Evaluasi keterbatasan model diskret sebagai pengantar Buku 30</h3></summary>

<p><strong>Brief:</strong> Identifikasi asumsi pohon binomial yang membatasi interpretasi hasil dan jelaskan mengapa pendekatan kontinu memerlukan kerangka lanjutan.</p>

<h4>Tujuan</h4>
<p>Pembaca dapat menyebutkan sedikitnya tiga keterbatasan model binomial yang relevan bagi valuasi dan mengaitkan keterbatasan tersebut dengan kebutuhan pendekatan kontinu tanpa menguraikan rumusnya.</p>

<h4>Poin bahasan</h4>
<p>Pohon binomial memakai jumlah periode terbatas, faktor naik-turun dan suku bunga yang ditetapkan, serta asumsi pasar tanpa friksi untuk replikasi. Hasil dapat sensitif terhadap panjang periode dan perlakuan dividen maupun fitur kontrak. Untuk opsi karyawan, pembatasan pengalihan, vesting, dan perilaku pelaksanaan dapat membuat kontrak berbeda dari opsi standar yang dimodelkan. Pendekatan kontinu di Buku 30 mengembangkan kerangka valuasi berbeda; bab ini hanya menyiapkan motivasi dan tidak menurunkan rumus Black–Scholes.</p>

<h4>Definisi &amp; notasi</h4>
<p>Galat diskret adalah perbedaan yang timbul ketika gerak harga dan penyesuaian lindung nilai diwakili oleh langkah waktu terbatas. Kecocokan model berarti asumsi pohon sesuai dengan kontrak dan kondisi yang hendak dinilai; bukan sekadar bahwa perhitungan aritmetisnya benar.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Langkah evaluasi: 1. Catat jumlah periode dan parameter u, d, serta r. 2. Periksa syarat d&lt;1+r&lt;u. 3. Bandingkan hasil ketika jumlah periode atau asumsi input berubah, tanpa menganggap perubahan itu otomatis memperbaiki kecocokan. 4. Tandai fitur kontrak yang tidak terwakili. 5. Nyatakan secara terpisah keterbatasan model, ketidakpastian input, dan pembulatan numerik.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Pada S₀=100, u=1,1, d=1/1,1≈0,909091 dan r=5%, q≈0,736842. Jika suku bunga dinaikkan ke 20%, R=1,20 sehingga d&lt;R&lt;u tidak terpenuhi karena 1,20&gt;1,1. q=(1,20−0,909091)/(1,1−0,909091)≈1,5238, bukan peluang sah. <strong>Jawaban:</strong> Parameter r=20% tidak memenuhi syarat tanpa arbitrase untuk pohon tersebut; input atau struktur pohon harus ditinjau kembali sebelum menafsirkan nilai opsi. <strong>Latihan inti:</strong> Untuk r=5%, hitung q saat u=1,2 dan d=1/1,2, lalu periksa apakah 0&lt;q&lt;1.</p>

<h4>Batas Cakupan</h4>
<p>Bab ini tidak menurunkan rumus Black–Scholes kontinu, membahas martingale, atau mengajarkan kalkulus stokastik kontinu. Rumus Black–Scholes menjadi materi Buku 30, martingale berada di cabang Probabilitas Buku 29, dan kalkulus stokastik kontinu merupakan materi jenjang lanjut.</p>

<h4>Keterkaitan</h4>
<p>Evaluasi ini merangkum asumsi pada subbab A–D dan menyediakan catatan kehati-hatian untuk laporan subbab F. Rujukan: [S1], [S2], [S3], [S4].</p>

<h4>Kesalahan umum</h4>
<p>Jumlah periode yang lebih besar tidak menjamin model sesuai dengan kontrak atau input yang buruk. Verifikasi kecocokan kontrak, syarat tanpa arbitrase, dan sensitivitas asumsi secara terpisah.</p>

</details>

<details>
<summary><h3>F. Menyusun laporan hasil valuasi siap tinjau</h3></summary>

<p><strong>Brief:</strong> Susun keluaran valuasi yang dapat direproduksi dengan menyertakan kontrak, parameter, hasil numerik, pemeriksaan, dan batas interpretasi.</p>

<h4>Tujuan</h4>
<p>Pembaca dapat menyajikan laporan ringkas yang memungkinkan peninjau mengulang perhitungan dan membedakan hasil model dari kesimpulan yang tidak didukung asumsi.</p>

<h4>Poin bahasan</h4>
<p>Laporan yang siap ditinjau menghubungkan deskripsi kontrak dengan pohon, peluang netral risiko, nilai opsi, dan rasio lindung nilai. Untuk opsi karyawan dan put protektif, penulis perlu menyebutkan apakah kontrak contoh merupakan opsi standar atau mencakup fitur khusus, serta membedakan nilai opsi dari nilai gabungan saham dan put. Hasil sensitivitas dan pemeriksaan syarat tanpa arbitrase membantu peninjau menemukan asumsi yang menentukan kesimpulan.</p>

<h4>Definisi &amp; notasi</h4>
<p>Laporan valuasi adalah catatan terstruktur tentang objek yang dinilai, tanggal dan parameter model, metode perhitungan, hasil, pemeriksaan, serta keterbatasan. S₀, K, u, d, r, jumlah periode, q, dan konvensi dividen harus didefinisikan; delta harus menyebut unitnya sebagai jumlah saham per satu opsi.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Langkah penyusunan: 1. Nyatakan jenis opsi, strike, jatuh tempo, dan hak eksekusi. 2. Cantumkan input pohon dan satuan periode. 3. Sajikan q serta pemeriksaan d&lt;1+r&lt;u. 4. Lampirkan payoff terminal dan induksi mundur. 5. Tampilkan delta serta posisi aset bebas risiko pada node yang digunakan. 6. Tambahkan sensitivitas, batas model, dan pemeriksaan pembulatan. 7. Pastikan angka ringkasan sama dengan tabel perhitungan.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Untuk call satu periode dengan S₀=100, u=1,1, d=1/1,1, r=5%, dan K=100, payoff anak naik adalah 10 dan payoff anak turun nol. q≈0,736842, sehingga C=10q/1,05≈7,0175. Delta=(10−0)/(110−90,9091)≈0,5240. Nilai posisi aset bebas risiko B=0/1,05−0,5240×90,9091≈−47,636. <strong>Jawaban:</strong> Ringkasan laporan memuat nilai call≈7,0175, delta≈0,5240 saham per opsi, dan B≈−47,636; verifikasi cabang naik memberi 0,5240×110+1,05×(−47,636)≈10 dan cabang turun memberi 0,5240×90,9091+1,05×(−47,636)≈0. <strong>Latihan inti:</strong> Buat ringkasan serupa untuk put Eropa dengan parameter yang sama dan K=100; cantumkan payoff dua keadaan serta nilai awalnya.</p>

<h4>Batas Cakupan</h4>
<p>Laporan contoh ini bukan penilaian akuntansi atau pajak dan tidak menyimpulkan nilai opsi karyawan yang memiliki fitur kontraktual khusus tanpa pemodelan tambahan. Strategi dan paritas opsi berada di Buku 27 dan Buku 28; model Black–Scholes kontinu dibahas di Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Subbab F merangkum hasil pohon A, valuasi B, rasio delta C, sensitivitas D, dan evaluasi keterbatasan E. Rujukan: [S1], [S2], [S3], [S4].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menyajikan satu angka harga tanpa input, konvensi dividen, atau pemeriksaan replikasi. Peninjau harus dapat mengulang payoff terminal, induksi mundur, dan uji dua keadaan portofolio dari informasi laporan.</p>

</details>
</details>

<h2>Daftar Pustaka Terverifikasi</h2>
<ul>
  <li><strong>[S1]</strong> Hull, J. C. (2022). <em>Options, Futures, and Other Derivatives</em> (11th ed.). Pearson. ISBN 978-0-13-693997-9.</li>
  <li><strong>[S2]</strong> McDonald, R. L. (2013). <em>Derivatives Markets</em> (3rd ed.). Pearson. ISBN 978-0-321-54308-0.</li>
  <li><strong>[S3]</strong> Broverman, S. A. (2017). <em>Mathematics of Investment and Credit</em> (7th ed.). ACTEX Learning. ISBN 978-1-63588-221-6.</li>
  <li><strong>[S4]</strong> Kellison, S. G. (2009). <em>The Theory of Interest</em> (3rd ed.). McGraw-Hill/Irwin. ISBN 978-0-07-338244-9.</li>
</ul>
