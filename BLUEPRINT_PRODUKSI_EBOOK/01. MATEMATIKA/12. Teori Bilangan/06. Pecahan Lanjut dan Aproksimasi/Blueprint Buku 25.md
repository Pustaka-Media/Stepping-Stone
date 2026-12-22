<h1>Konvergen Terbaik dan Kualitas Aproksimasi Bilangan Irrasional</h1>

<h2>Daftar Bab Buku 25</h2>

<p><strong>Batas Cakupan:</strong> definisi dan uji konvergen terbaik jenis pertama serta kedua, batas galat hampiran, kualitas hampiran akar dua dan bilangan emas, kriteria keperiodikan Lagrange serta rasionalitas pecahan lanjut berhingga, tafsiran galat relatif, dan kajian kasus tabel kualitas hampiran akar tujuh. Dasar algoritma pembentuk pecahan lanjut dan tabel akar tiga berada di <em>Blueprint Buku 24</em>, sedangkan Teorema Dirichlet, prinsip sangkar burung, dan batas Liouville berada di <em>Blueprint Buku 26</em>.</p>

<p><strong>Rujukan Utama:</strong> Hardy &amp; Wright (2008); Niven, Zuckerman, &amp; Montgomery (1991); Khinchin (1997); Rosen (2011).</p>

<details>
<summary><h2>Bab 1: Gagasan hampiran terbaik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun intuisi mengapa hampiran rasional terbaik harus menyeimbangkan kecilnya galat dengan ukuran penyebut.</p>
  <details>
  <summary><h3>A. Pecahan sederhana mendekati bilangan</h3></summary>
  <p><strong>Catatan:</strong> Hardy & Wright (2008) mengarahkan perhatian pada pecahan yang mendekati akar irasional. Sudut pandang subbab ini ialah membandingkan galat mutlak, bukan sekadar melihat besar pembilang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menilai urutan hampiran √2 berdasarkan jaraknya dari nilai sebenarnya. Pembaca juga mengenali bahwa penyebut yang bertambah dapat menyertai galat yang mengecil.</p>
  <h4>Poin bahasan</h4><p>Kosakata utama ialah hampiran, galat mutlak, penyebut, dan konvergen. Contoh berangka menunjukkan galat C0 sebesar 0,41421 dan C4 sebesar 0,00042.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat mutlak pecahan p/q terhadap x ialah nilai mutlak selisih p/q dan x. Dalam contoh ini, C0 sampai C4 adalah pecahan berturut-turut 1/1, 3/2, 7/5, 17/12, dan 41/29 (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk x = √2, hitung e = |x − p/q| bagi setiap pecahan. Data yang diberikan menghasilkan e(C1) = 0,08579 dan e(C3) = 0,00245.</p>
  <h4>Contoh &amp; latihan</h4><p>Nilai 17/12 kira-kira 1,41667, sehingga galatnya terhadap √2 kira-kira 0,00245. Sebaliknya, 1/1 berjarak kira-kira 0,41421 dari √2.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan terbatas pada perbandingan lima pecahan yang tercantum, tanpa membuktikan teorema umum konvergen terbaik. Pembulatan galat mengikuti ketelitian angka pada data.</p>
  <h4>Keterkaitan</h4><p>Pengukuran galat ini menyiapkan pembahasan makna terbaik pada Bab 2. Untuk saat ini, penyebut belum dipakai sebagai syarat pembanding formal.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menganggap pecahan dengan pembilang terbesar pasti paling dekat. Jarak terhadap √2, bukan ukuran pembilang, menentukan mutu hampiran.</p>
  </details>
  <details>
  <summary><h3>B. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Niven, Zuckerman, & Montgomery (1991) menjadi rujukan bagi pembacaan contoh bilangan irasional. Fokus khas bagian ini adalah perubahan pola galat ketika √3 dihampiri oleh pecahan berpenyebut berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menafsirkan daftar hampiran √3 sebagai data perbandingan. Pembaca diharapkan membedakan peningkatan mutu dari sekadar perubahan nilai pecahan.</p>
  <h4>Poin bahasan</h4><p>Kosakata yang ditekankan ialah nilai sebenarnya, selisih, dan urutan hampiran. C2 bernilai 5/3 dengan galat 0,06538, sedangkan C4 bernilai 19/11 dengan galat 0,00478.</p>
  <h4>Definisi &amp; notasi</h4><p>Hampiran rasional adalah bilangan berbentuk p/q dengan p dan q bilangan bulat serta q tidak nol. Galat dalam daftar ini selalu mengukur jarak antara pecahan dan √3 (Niven, Zuckerman, &amp; Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan e_n = |√3 − C_n| untuk membaca setiap baris data. Sebagai contoh, e_2 = |√3 − 5/3| kira-kira 0,06538.</p>
  <h4>Contoh &amp; latihan</h4><p>Pecahan 7/4 bernilai 1,75 dan galatnya 0,01795. Nilai 19/11 kira-kira 1,72727 dan galatnya turun menjadi 0,00478.</p>
  <h4>Batas Cakupan</h4><p>Contoh hanya mengulas C0 hingga C4 dari daftar yang tersedia. Tidak dibahas cara menghasilkan koefisien pecahan lanjut atau sifat seluruh pecahan berpenyebut tertentu.</p>
  <h4>Keterkaitan</h4><p>Pembacaan angka ini melanjutkan pengukuran galat pada subbab sebelumnya, tetapi memakai √3. Hasilnya memberi bahan untuk pemeriksaan lebih cermat pada subbab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan bahwa penurunan galat selalu sama besar pada setiap langkah. Selisih antara galat 0,26795 dan 0,06538 berbeda dari selisih antara 0,01795 dan 0,00478.</p>
  </details>
  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Khinchin (1997) mendukung perhatian pada ketelitian hampiran bilangan irasional. Sudut pandang bagian ini ialah memeriksa angka desimal dan pecahan secara berdampingan untuk √5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menguji konsistensi galat yang dicatat bagi beberapa konvergen. Pembaca juga belajar menafsirkan angka nol pada galat yang telah dibulatkan.</p>
  <h4>Poin bahasan</h4><p>Kosakata pokok mencakup pembulatan, ketelitian, dan verifikasi. C2 = 38/17 memiliki galat sekitar 0,00077, sementara C4 = 682/305 tercatat 0,00000 setelah pembulatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi numerik ialah pemeriksaan bahwa nilai pecahan dan galat yang dilaporkan selaras pada ketelitian tertentu. Galat tercetak 0,00000 tidak berarti jarak sesungguhnya tepat nol (Khinchin, 1997).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa dengan e = |√5 − p/q|, lalu bulatkan hasil sesuai banyak angka desimal yang ditampilkan. Untuk C1 = 9/4, galatnya kira-kira 0,01393.</p>
  <h4>Contoh &amp; latihan</h4><p>Pecahan 161/72 kira-kira 2,23611, sehingga galat terhadap √5 kira-kira 0,00004. Angka ini mendukung catatan C3, bukan menyatakan kesamaan dengan akar.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan memakai pembulatan desimal yang disediakan dan tidak menuntut aritmetika presisi tak berhingga. Pembuktian eksak tentang galat berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Subbab ini memperketat cara membaca data yang diperkenalkan pada A dan B. Sikap verifikasi akan berguna saat menyimpulkan pola pada D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan yang perlu dihindari ialah membaca 0,00000 sebagai galat nol. √5 irasional, sedangkan setiap pecahan yang dicantumkan rasional.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Rosen (2011) menjadi rujukan bergantian untuk penalaran diskret dan penyusunan kesimpulan. Bagian ini memusatkan perhatian pada pola galat hampiran √6, bukan penghitungan koefisiennya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyusun kesimpulan terbatas dari urutan lima galat. Pembaca membedakan pengamatan contoh dari pernyataan yang berlaku untuk semua bilangan irasional.</p>
  <h4>Poin bahasan</h4><p>Kosakata khususnya ialah pola, bukti contoh, dan generalisasi. Pada data √6, galat berubah dari 0,44949 untuk 2/1 menjadi 0,00005 untuk 218/89.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesimpulan empiris ialah pernyataan yang didukung oleh data yang diamati, tetapi belum tentu merupakan teorema umum. Di sini data hanya mencakup lima pecahan tertentu (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan e_n = |√6 − C_n| pada n yang tertera, lalu catat apakah nilainya menurun. Data memberikan e_1 = 0,05051 dan e_3 = 0,00051.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari C2 = 22/9 dengan galat 0,00505 ke C3 = 49/20 dengan galat 0,00051, galat berkurang. Pengamatan itu berlaku bagi pasangan tersebut dalam daftar √6.</p>
  <h4>Batas Cakupan</h4><p>Tidak boleh mengubah pola lima data menjadi klaim universal mengenai setiap barisan hampiran. Pembuktian sifat terbaik secara umum tidak dibahas di sini.</p>
  <h4>Keterkaitan</h4><p>Kesimpulan terukur ini menyatukan pengamatan numerik A sampai C. Subbab E kemudian mengajak pembaca membandingkan beberapa pilihan hampiran secara langsung.</p>
  <h4>Kesalahan umum</h4><p>Generalisasi berlebihan adalah kekeliruan utama: contoh yang menunjukkan galat menurun belum membuktikan semua hampiran memiliki sifat sama. Nyatakan lingkup kesimpulan secara eksplisit.</p>
  </details>
  <details>
  <summary><h3>E. Latihan membandingkan hampiran</h3></summary>
  <p><strong>Catatan:</strong> Hardy & Wright (2008) menjadi pegangan untuk membandingkan rasional terhadap irasional. Latihan ini mengambil sudut pandang pemilihan berdasarkan galat pada contoh √7.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memilih pecahan yang lebih dekat di antara kandidat yang diberikan. Pembaca melatih alasan numerik dengan menyebutkan galat, bukan hanya menyatakan pilihan.</p>
  <h4>Poin bahasan</h4><p>Istilah latihan ialah kandidat, pembanding, dan galat terkecil. C3 = 8/3 memiliki galat 0,02092, sedangkan C4 = 37/14 memiliki galat 0,00289.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam perbandingan terbatas, kandidat terbaik ialah pecahan dengan galat paling kecil di antara pecahan yang sedang diuji. Sebutan itu tidak otomatis mencakup pecahan lain di luar daftar (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap kandidat C_n, hitung e_n = |√7 − C_n|; pilihan dalam daftar ialah yang memiliki e_n paling kecil. Data menunjukkan e_4 = 0,00289.</p>
  <h4>Contoh &amp; latihan</h4><p>Dibandingkan 8/3, pecahan 37/14 lebih dekat ke √7 karena galatnya 0,00289, bukan 0,02092. Perbandingan ini hanya melibatkan dua kandidat tersebut.</p>
  <h4>Batas Cakupan</h4><p>Latihan dibatasi pada C0 sampai C4 yang tercantum. Tidak dicari semua pecahan dengan penyebut di bawah batas tertentu.</p>
  <h4>Keterkaitan</h4><p>Cara memilih berdasarkan galat menerapkan ukuran dari subbab A dan B. Pembatasan kandidat menjadi jembatan menuju arti formal penyebut pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyebut 37/14 terbaik di antara semua pecahan tanpa pembatasan. Data hanya memastikan pilihan itu terbaik di antara kandidat yang ditampilkan.</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa sifat terbaik</h3></summary>
  <p><strong>Catatan:</strong> Niven, Zuckerman, & Montgomery (1991) menjadi rujukan untuk pemeriksaan pendekatan rasional. Bagian ini menelaah secara numerik apakah data √10 mendukung dugaan tentang mutu hampiran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menguji dugaan sifat terbaik terhadap beberapa angka yang tersedia. Pembaca memahami bahwa pemeriksaan contoh bukan pengganti pembuktian.</p>
  <h4>Poin bahasan</h4><p>Kosakata yang dipakai ialah dugaan, pemeriksaan, dan presisi tampilan. C1 = 19/6 memiliki galat 0,00439, sementara galat C3 dan C4 tercetak 0,00000.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan sifat terbaik berarti menguji klaim mutu terhadap kondisi yang disebutkan, bukan menerima klaim tanpa pembanding. Tampilan desimal terbatas hanya memberi informasi pada presisi tersebut (Niven, Zuckerman, &amp; Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur e_n = |√10 − C_n| dan bandingkan nilai yang sudah dibulatkan. Untuk C2 = 117/37, data memberikan e_2 kira-kira 0,00012.</p>
  <h4>Contoh &amp; latihan</h4><p>Nilai 721/228 kira-kira 3,16228, sehingga selisih sebenarnya dari √10 kecil dan tercetak 0,00000 pada data. Pembaca perlu menambah presisi untuk melihat galat tak nolnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak dibuktikan bahwa konvergen mengalahkan setiap pecahan dengan penyebut tertentu. Bab ini berhenti pada pemeriksaan numerik data √10.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan ini menutup bab dengan membedakan pengamatan dari pembuktian. Bab 2 akan memperjelas syarat pembanding melalui ukuran penyebut.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan galat tercetak nol dengan nilai eksak nol menghasilkan kesimpulan keliru. Pembulatan menyembunyikan besaran kecil, bukan menghapusnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Arti konvergen terbaik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedakan konvergen terbaik jenis pertama (jarak pecahan) dan jenis kedua (jarak kelipatan qα ke bilangan bulat terdekat).</p>
  <details>
  <summary><h3>A. Tidak ada penyebut lebih kecil yang lebih dekat</h3></summary>
  <p><strong>Catatan:</strong> Khinchin (1997) menjadi rujukan bagi pengertian pendekatan rasional. Sudut pandang baru di sini membatasi pencarian berdasarkan penyebut saat menilai hampiran √3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjelaskan mengapa frasa penyebut lebih kecil merupakan bagian penting dari klaim terbaik. Pembaca mengenali batas klaim yang dapat disimpulkan dari data contoh.</p>
  <h4>Poin bahasan</h4><p>Kosakata utama ialah penyebut, jarak, dan pembanding terbatas. Untuk √3, pecahan 5/3 memiliki galat 0,06538, tetapi data saja belum memeriksa seluruh pecahan berpenyebut lebih kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Klaim tidak ada penyebut lebih kecil yang lebih dekat menuntut perbandingan dengan semua pecahan yang memenuhi batas penyebut terkait. Daftar konvergen saja tidak selalu mencakup seluruh pembanding itu (Khinchin, 1997).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jarak kandidat p/q ke √3 ialah e = |√3 − p/q|; syarat pembanding harus menyebut batas q secara jelas. Untuk kandidat 5/3, e kira-kira 0,06538.</p>
  <h4>Contoh &amp; latihan</h4><p>Pecahan 2/1 memiliki galat 0,26795, lebih besar daripada galat 5/3 sebesar 0,06538. Perbandingan dua angka ini belum memeriksa semua penyebut yang relevan.</p>
  <h4>Batas Cakupan</h4><p>Bagian ini memperkenalkan makna syarat, bukan membuktikan teorema umum tentang konvergen. Pembuktian dengan prinsip sangkar dan batas aproksimasi tidak termasuk cakupan.</p>
  <h4>Keterkaitan</h4><p>Ukuran galat Bab 1 kini dipasangkan dengan batas penyebut. Subbab B memakai gagasan pembatasan itu pada contoh √5.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan penting ialah membandingkan hanya konvergen yang tercantum lalu mengklaim semua pecahan telah diuji. Klaim menyeluruh memerlukan pemeriksaan menyeluruh atau teorema yang sesuai.</p>
  </details>
  <details>
  <summary><h3>B. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Rosen (2011) menjadi sumber untuk penalaran tentang himpunan pembanding. Contoh √5 menempatkan setiap pecahan dalam konteks penyebutnya, bukan semata-mata urutan konvergen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat merumuskan pertanyaan yang tepat saat menyebut suatu pecahan terbaik. Pembaca menghubungkan galat numerik dengan batas penyebut yang dinyatakan.</p>
  <h4>Poin bahasan</h4><p>Kosakata khasnya ialah himpunan kandidat, batas penyebut, dan kelayakan. C1 = 9/4 mempunyai galat sekitar 0,01393 terhadap √5.</p>
  <h4>Definisi &amp; notasi</h4><p>Himpunan kandidat untuk batas penyebut Q berisi pecahan yang penyebut positifnya paling besar Q, sesuai aturan soal. Penilaian terbaik selalu relatif terhadap himpunan kandidat tersebut (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk himpunan kandidat S, pilih p/q yang meminimalkan |√5 − p/q| di antara anggota S. Nilai galat C1 = 9/4 adalah kira-kira 0,01393.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika yang dibandingkan hanya 2/1 dan 9/4, maka 9/4 lebih dekat ke √5 karena 0,01393 kurang dari 0,23607. Contoh dua anggota ini tidak menetapkan hasil untuk himpunan lain.</p>
  <h4>Batas Cakupan</h4><p>Tidak disusun daftar lengkap pecahan untuk setiap batas Q. Fokusnya adalah ketepatan menyatakan ruang pembanding, bukan algoritma pencarian.</p>
  <h4>Keterkaitan</h4><p>Perumusan himpunan kandidat memperjelas kehati-hatian pada A. Bagian C mengalihkan perhatian pada cara memeriksa klaim numerik.</p>
  <h4>Kesalahan umum</h4><p>Jangan mengabaikan apakah pecahan sudah disederhanakan ketika menetapkan penyebut. Bentuk 2/2 dan 1/1 mewakili bilangan sama tetapi penyebut tertulisnya berbeda.</p>
  </details>
  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Hardy & Wright (2008) menjadi rujukan untuk pemeriksaan hampiran √6. Bagian ini menekankan audit atas pernyataan pembanding, termasuk kecukupan data yang dipakai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memeriksa nilai galat yang dicantumkan sebelum menerima kesimpulan. Pembaca mampu menunjukkan apa yang belum diuji dalam klaim penyebut lebih kecil.</p>
  <h4>Poin bahasan</h4><p>Istilah sentral ialah audit, cakupan pemeriksaan, dan selisih. Data C2 = 22/9 memberikan galat 0,00505, sedangkan C3 = 49/20 memberikan 0,00051.</p>
  <h4>Definisi &amp; notasi</h4><p>Audit hasil adalah pemeriksaan ulang nilai dan alasan yang menopang kesimpulan. Audit yang baik juga mencatat pembanding yang belum diperiksa (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung ulang e = |√6 − p/q| lalu cocokkan pembulatan dengan catatan. Perbandingan C2 dan C3 menunjukkan 0,00051 kurang dari 0,00505.</p>
  <h4>Contoh &amp; latihan</h4><p>Pecahan 49/20 bernilai 2,45, sehingga galatnya terhadap √6 sekitar 0,00051. Angka itu mendukung kedekatan relatifnya terhadap 22/9 dalam dua kandidat tersebut.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan numerik tidak membuktikan keunggulan terhadap seluruh pecahan yang memenuhi batas penyebut. Tidak dibahas teorema umum aproksimasi.</p>
  <h4>Keterkaitan</h4><p>Audit ini menerapkan ukuran galat pada syarat yang dibahas sebelumnya. Subbab D menyusun kesimpulan dengan batas inferensi yang sama.</p>
  <h4>Kesalahan umum</h4><p>Melihat galat lebih kecil pada satu pasangan lalu menyatakannya terbaik mutlak adalah lompatan logika. Sebutkan himpunan pembanding yang benar-benar diuji.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Niven, Zuckerman, & Montgomery (1991) menjadi rujukan untuk menyampaikan kesimpulan matematis secara cermat. Contoh √7 menggarisbawahi perbedaan antara klaim terbatas dan universal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat merangkum arti terbaik dengan menyebut galat dan syarat penyebut. Pembaca menghindari klaim yang melampaui bukti contoh.</p>
  <h4>Poin bahasan</h4><p>Kosakata bagian ini meliputi inferensi, syarat, dan pembuktian. C4 = 37/14 mempunyai galat 0,00289, lebih kecil daripada galat C3 sebesar 0,02092.</p>
  <h4>Definisi &amp; notasi</h4><p>Inferensi terbatas menyatakan hasil untuk data atau kandidat yang telah diperiksa. Pernyataan universal memerlukan alasan yang berlaku bagi seluruh kandidat dalam cakupan (Niven, Zuckerman, &amp; Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk dua kandidat C3 dan C4, bandingkan e_3 = 0,02092 dengan e_4 = 0,00289. Kesimpulan yang sah ialah C4 lebih dekat daripada C3 pada data ini.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan √7 sebagai acuan, 37/14 mengungguli 8/3 pada ukuran galat karena 0,00289 lebih kecil daripada 0,02092. Ini bukan bukti bahwa 37/14 mengalahkan semua pecahan lain.</p>
  <h4>Batas Cakupan</h4><p>Kesimpulan berhenti pada perbandingan dalam daftar √7. Pembuktian tidak ada pecahan berpenyebut lebih kecil yang lebih dekat berada di luar bahasan contoh ini.</p>
  <h4>Keterkaitan</h4><p>Subbab ini merangkum syarat yang dibangun pada A sampai C. Berikutnya, pemeriksaan sifat terbaik akan menguji bagaimana kehati-hatian itu diterapkan.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan frasa lebih dekat pada daftar dengan terbaik di antara semua rasional merupakan kesalahan cakupan. Tambahkan batas kandidat pada setiap simpulan.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa sifat terbaik</h3></summary>
  <p><strong>Catatan:</strong> Khinchin (1997) menjadi rujukan penutup bab untuk gagasan mutu pendekatan. Pemeriksaan √10 menuntut pembaca membedakan indikasi angka dari pembuktian sifat terbaik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menguji contoh dan menyatakan keterbatasan hasilnya. Pembaca memahami bahwa penyebut besar dan galat kecil saja belum memenuhi seluruh pembuktian.</p>
  <h4>Poin bahasan</h4><p>Kosakata yang ditonjolkan ialah validasi, indikasi, dan syarat pembanding. Galat 117/37 tercatat 0,00012, sementara 19/6 memiliki galat 0,00439.</p>
  <h4>Definisi &amp; notasi</h4><p>Validasi numerik memeriksa apakah angka mendukung suatu dugaan dalam kasus tertentu. Sifat terbaik formal juga memerlukan batas penyebut dan pembandingan yang sesuai (Khinchin, 1997).</p>
  <h4>Rumus &amp; prosedur</h4><p>Nilai e_n = |√10 − C_n| digunakan untuk memeriksa kandidat yang tercatat. Untuk C2 = 117/37, e_2 kira-kira 0,00012.</p>
  <h4>Contoh &amp; latihan</h4><p>Galat 117/37 lebih kecil daripada galat 19/6, yakni 0,00012 dibandingkan 0,00439. Perbandingan itu memvalidasi kedekatan relatif dua kandidat tersebut saja.</p>
  <h4>Batas Cakupan</h4><p>Tidak dibahas pembuktian teorema konvergen terbaik atau teknik batas aproksimasi. Analisis tetap pada data √10 yang dicantumkan.</p>
  <h4>Keterkaitan</h4><p>Bagian ini menutup Bab 2 dengan menegaskan bahwa terbaik selalu terkait syarat pembanding. Bab 3 memusatkan latihan pada pemeriksaan sifat itu.</p>
  <h4>Kesalahan umum</h4><p>Galat yang sangat kecil bukan bukti mandiri bahwa suatu pecahan memenuhi definisi terbaik. Pembaca harus menanyakan kandidat mana yang dibandingkan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Memeriksa sifat terbaik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun uji praktis untuk memastikan apakah suatu pecahan p/q benar-benar mengalahkan semua kandidat berpenyebut lebih kecil.</p>
  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Rosen (2011) menjadi rujukan untuk penyusunan alasan yang dapat diperiksa. Contoh √5 dipakai sebagai kasus kerja untuk menguji urutan galat, bukan untuk memperkenalkan cara membentuk pecahan lanjut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyusun catatan pemeriksaan yang memisahkan data dari simpulan. Pembaca menilai dua konvergen berurutan dengan ukuran jarak yang sama.</p>
  <h4>Poin bahasan</h4><p>Kosakata khusus mencakup kasus kerja, konsistensi, dan selisih berurutan. Dari C2 ke C3, galat √5 berubah dari 0,00077 menjadi 0,00004.</p>
  <h4>Definisi &amp; notasi</h4><p>Kasus kerja adalah contoh terpilih yang dipakai untuk memperagakan pemeriksaan langkah demi langkah. Kesimpulannya berlaku pada data yang dianalisis, kecuali ada pembuktian lebih luas (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan pasangan e_n = |√5 − C_n| dan e_{n+1} = |√5 − C_{n+1}|. Untuk n = 2, data menunjukkan 0,00004 kurang dari 0,00077.</p>
  <h4>Contoh &amp; latihan</h4><p>C2 = 38/17 memiliki galat 0,00077, sedangkan C3 = 161/72 memiliki galat 0,00004. Maka anggota kedua lebih dekat dalam pasangan ini.</p>
  <h4>Batas Cakupan</h4><p>Tidak digunakan data di luar C0 sampai C4 untuk √5. Penjelasan tidak menguraikan pembentukan koefisien pecahan lanjut.</p>
  <h4>Keterkaitan</h4><p>Kasus ini menerapkan prinsip pembandingan dari Bab 2 dengan pencatatan berpasangan. Subbab B meminta pemeriksaan hasil dengan penekanan berbeda.</p>
  <h4>Kesalahan umum</h4><p>Menyalin galat tanpa menyatakan pasangan pembanding membuat alasan tidak dapat dinilai. Cantumkan pecahan dan bilangan acuan bersama angkanya.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Hardy & Wright (2008) menjadi acuan pemeriksaan hampiran √6. Perhatian diarahkan pada kecocokan antara pecahan yang ditulis, nilai galat, dan simpulan yang dibuat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengaudit hasil numerik sebelum menafsirkannya. Pembaca melatih penulisan alasan yang dapat ditelusuri dari angka ke kesimpulan.</p>
  <h4>Poin bahasan</h4><p>Kosakata utama ialah pemeriksaan ulang, ketepatan pencatatan, dan pembandingan. Untuk C4 = 218/89, galat yang diberikan adalah 0,00005.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan hasil mencocokkan data perhitungan dengan klaim yang menyertainya. Pemeriksaan ini mencakup kewaspadaan terhadap pembulatan dan kesalahan salin (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan e = |√6 − p/q| lalu cocokkan hasil dengan presisi laporan. Data C1 = 5/2 mencatat galat 0,05051.</p>
  <h4>Contoh &amp; latihan</h4><p>Urutan yang diberikan menempatkan C3 = 49/20 pada galat 0,00051 dan C4 = 218/89 pada 0,00005. Karena nilai kedua lebih kecil, catatan mendukung perbaikan pada pasangan itu.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak memberi metode komputasi presisi tinggi atau pembuktian eksak. Hasil dinilai pada ketelitian desimal yang tersedia.</p>
  <h4>Keterkaitan</h4><p>Audit angka melanjutkan latihan kasus √5 dengan fokus pada keterlacakan data. Pada C, pembaca akan merumuskan simpulan dari pengamatan yang telah diperiksa.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan satu angka nol pada galat dapat mengubah perbandingan berkali-kali lipat. Salin nilai dengan teliti sebelum menarik simpulan.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Niven, Zuckerman, & Montgomery (1991) menjadi rujukan untuk membangun simpulan dari contoh. Deret √7 dipakai untuk menimbang apa yang dapat dan tidak dapat diklaim.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyatakan hasil pengamatan dengan batas yang terang. Pembaca membedakan kecenderungan galat pada tabel dari teorema umum.</p>
  <h4>Poin bahasan</h4><p>Istilah yang ditekankan ialah kecenderungan, cakupan, dan klaim bersyarat. Galat C4 = 0,00289 lebih kecil daripada galat C2 = 0,14575 untuk √7.</p>
  <h4>Definisi &amp; notasi</h4><p>Klaim bersyarat menyebut kondisi yang membuat pernyataan berlaku, seperti daftar kandidat dan bilangan acuan. Tanpa syarat itu, kata terbaik dapat ditafsirkan terlalu luas (Niven, Zuckerman, &amp; Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari data, e_4 = 0,00289 dan e_2 = 0,14575; oleh karena itu e_4 kurang dari e_2. Pernyataan tersebut hanya membandingkan dua anggota tabel.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk √7, 37/14 lebih dekat daripada 5/2 karena galat masing-masing 0,00289 dan 0,14575. Data ini tidak mengurutkan pecahan yang tidak tercantum.</p>
  <h4>Batas Cakupan</h4><p>Tidak dibuat kesimpulan tentang semua penyebut atau seluruh bilangan irasional. Fokusnya adalah simpulan yang sah dari lima konvergen contoh.</p>
  <h4>Keterkaitan</h4><p>Simpulan bersyarat mengikat praktik audit pada B dengan tujuan pemeriksaan sifat terbaik. Subbab D mengubah hasil pengamatan menjadi catatan yang teratur.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan berupa perluasan klaim terjadi jika hasil untuk √7 dinyatakan berlaku bagi √5 atau semua akar. Setiap contoh harus tetap melekat pada acuannya.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Khinchin (1997) menjadi rujukan untuk menata hasil tentang hampiran. Sudut pandang bagian ini ialah dokumentasi: angka √10 disusun agar perubahan galat mudah ditinjau kembali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membuat catatan ringkas yang mencantumkan pecahan, galat, dan simpulan terbatas. Pembaca menjaga agar hasil hitung dapat direproduksi.</p>
  <h4>Poin bahasan</h4><p>Kosakata yang dipilih ialah rekaman, urutan data, dan keterlacakan. C1 = 19/6 mencatat galat 0,00439, sedangkan C2 = 117/37 mencatat 0,00012.</p>
  <h4>Definisi &amp; notasi</h4><p>Catatan hasil adalah rekaman terstruktur atas nilai yang digunakan dan kesimpulan yang ditarik. Catatan yang baik menyertakan ketelitian pembulatan (Khinchin, 1997).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tuliskan setiap baris sebagai C_n = p/q dan e_n = |√10 − p/q|, lalu nyatakan presisi e_n. Untuk C2, pasangan catatannya ialah 117/37 dan 0,00012.</p>
  <h4>Contoh &amp; latihan</h4><p>Catatan ringkas dapat menyebut C3 = 721/228 dengan galat tercetak 0,00000, disertai tanda bahwa nilai dibulatkan. Keterangan itu mencegah pembaca menganggap galatnya eksak nol.</p>
  <h4>Batas Cakupan</h4><p>Bagian ini mengatur pelaporan lima nilai yang tersedia, bukan prosedur menghasilkan nilai berikutnya. Tidak diperluas menjadi pembuktian analitis.</p>
  <h4>Keterkaitan</h4><p>Dokumentasi menggabungkan pemeriksaan angka pada B dan simpulan terbatas pada C. Subbab E menggunakan catatan semacam ini untuk latihan perbandingan.</p>
  <h4>Kesalahan umum</h4><p>Mencatat pecahan tanpa acuan atau tanpa ketelitian galat membuat hasil sulit diperiksa ulang. Sertakan √10 dan keterangan pembulatan.</p>
  </details>
  <details>
  <summary><h3>E. Latihan membandingkan hampiran</h3></summary>
  <p><strong>Catatan:</strong> Rosen (2011) menjadi rujukan penutup untuk penalaran perbandingan. Latihan √11 meminta pembaca memilih kandidat dan mempertahankan pilihannya dengan bukti angka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membandingkan hampiran yang tidak bersebelahan dalam daftar. Pembaca merumuskan alasan dengan galat dan menghindari klaim melampaui kandidat.</p>
  <h4>Poin bahasan</h4><p>Kosakata latihan meliputi pilihan, pembuktian numerik, dan kandidat tak bersebelahan. C2 = 63/19 memiliki galat 0,00084, sedangkan C4 = 1257/379 tercatat 0,00000.</p>
  <h4>Definisi &amp; notasi</h4><p>Perbandingan tak bersebelahan menguji dua anggota daftar yang indeksnya tidak berurutan. Hasilnya tetap merupakan pernyataan relatif terhadap dua kandidat yang dipilih (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan e_2 = 0,00084 dengan e_4 yang tercetak 0,00000 untuk data √11. Karena angka terakhir dibulatkan, simpulan numerik harus menyebut presisi tampilan.</p>
  <h4>Contoh &amp; latihan</h4><p>Antara 63/19 dan 1257/379, data menampilkan galat lebih kecil untuk 1257/379. Nilai 0,00000 menunjukkan pembulatan lima desimal, bukan kepastian galat nol.</p>
  <h4>Batas Cakupan</h4><p>Latihan terbatas pada pecahan dalam daftar √11 dan angka galat yang disediakan. Tidak dicari kandidat baru atau dibuktikan klaim untuk semua penyebut.</p>
  <h4>Keterkaitan</h4><p>Latihan ini memakai dokumentasi hasil dari D dan kebiasaan menyatakan batas pada C. Seluruh bab berujung pada perbandingan yang disertai alasan terukur.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan yang perlu dihindari ialah menganggap angka galat tercetak nol lebih informatif daripada ketelitian yang mendasarinya. Nyatakan bahwa nilainya telah dibulatkan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Batas galat hampiran</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan batas atas dan bawah galat hampiran konvergen |α - p_k/q_k| menggunakan dua penyebut berurutan.</p>
  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Hardy & Wright (2008) menjadi rujukan untuk menafsirkan galat hampiran rasional tanpa mengulang pembentukan pecahan lanjut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengukur perubahan galat pada beberapa hampiran √6. Fokusnya adalah evaluasi nilai, bukan pembuktian sifat optimal.</p>
  <h4>Poin bahasan</h4><p>Kosakata utama meliputi konvergen, pembilang, penyebut, dan galat mutlak. Sudut pandangnya eksperimental: setiap konvergen dinilai terhadap nilai akar.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat mutlak suatu hampiran r terhadap α ialah jarak numerik antara keduanya. Untuk contoh ini, α adalah √6 dan r merupakan konvergen yang tercantum (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan E(r)=|√6−r|; urutan konvergen yang diberikan ialah 2/1, 5/2, 22/9, 49/20, dan 218/89.</p>
  <h4>Contoh &amp; latihan</h4><p>Galat berurutan yang dicatat adalah 0,44949; 0,05051; 0,00505; 0,00051; dan 0,00005. Nilai terakhir menunjukkan peningkatan ketelitian dalam batas pembulatan yang dipakai.</p>
  <h4>Batas Cakupan</h4><p>Angka desimal hanya lima tempat dan tidak menyatakan galat tepat. Pembahasan tidak menghitung koefisien pecahan lanjut dari awal.</p>
  <h4>Keterkaitan</h4><p>Tabel galat ini menyediakan data untuk pemeriksaan hasil pada subbab berikutnya. Perbandingan antartingkat lebih bermakna daripada menilai satu pecahan secara terpisah.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menganggap galat yang tercetak 0,00005 sebagai nol. Pembulatan dapat menyembunyikan digit sisa.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Niven, Zuckerman, & Montgomery (1991) dirujuk untuk ketelitian numerik dan kehati-hatian saat membandingkan bilangan irasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memeriksa apakah deret hampiran √7 makin dekat pada nilai sasaran. Pemeriksaan dilakukan dengan mengurutkan galat yang tersedia.</p>
  <h4>Poin bahasan</h4><p>Istilah yang ditekankan ialah residu numerik dan ketelitian tercetak. Sudut pandangnya audit data: nilai hampiran dan galat diperiksa sebagai pasangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat tercatat adalah pendekatan desimal bagi nilai mutlak selisih antara akar dan konvergen. Konvergen di sini dibatasi pada daftar yang disediakan (Niven, Zuckerman, &amp; Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk Cₖ=pₖ/qₖ, hitung Eₖ≈|√7−pₖ/qₖ|; data galatnya 0,64575; 0,35425; 0,14575; 0,02092; dan 0,00289.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada C₃=8/3, galat tercatat 0,02092, sedangkan C₄=37/14 memiliki galat 0,00289. Selisih galat tersebut memperlihatkan bahwa C₄ lebih dekat pada √7.</p>
  <h4>Batas Cakupan</h4><p>Kesimpulan berlaku bagi lima konvergen dalam daftar, bukan bagi semua pecahan berpenyebut tertentu. Nilai desimal √7 juga merupakan pendekatan.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan ini melengkapi contoh kasus dengan cara membaca tabel secara kritis. Hasilnya dapat dipakai sebagai dasar penarikan kesimpulan pada bagian C.</p>
  <h4>Kesalahan umum</h4><p>Jangan membandingkan pembilang saja untuk memutuskan pecahan mana yang lebih dekat. Penyebut ikut menentukan nilai hampiran.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Khinchin (1997) menjadi latar teori untuk membahas mutu hampiran tanpa memasuki teorema batas universal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menyimpulkan pola galat dari data √10 secara terukur. Penekanan diberikan pada perbedaan antara tren dan ketepatan absolut.</p>
  <h4>Poin bahasan</h4><p>Kosakata penting mencakup pola menurun, resolusi desimal, dan galat sisa. Sudut pandang sintesis menghubungkan beberapa pengukuran menjadi satu pernyataan terbatas.</p>
  <h4>Definisi &amp; notasi</h4><p>Pola galat menurun berarti nilai galat tercatat berkurang dari satu konvergen ke konvergen berikutnya. Istilah itu tidak dengan sendirinya membuktikan batas untuk semua indeks (Khinchin, 1997).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan Eₖ≈|√10−Cₖ| untuk Cₖ=3/1, 19/6, 117/37, 721/228, dan 4443/1405.</p>
  <h4>Contoh &amp; latihan</h4><p>Data yang diberikan bergerak dari 0,16228 menjadi 0,00439, 0,00012, 0,00000, dan 0,00000. Dua nilai nol terakhir hanya berarti galat membulat menjadi nol pada lima tempat desimal.</p>
  <h4>Batas Cakupan</h4><p>Tabel berhenti pada C₄ dan memakai pembulatan lima desimal. Ia tidak menetapkan galat sesungguhnya sama dengan nol.</p>
  <h4>Keterkaitan</h4><p>Kesimpulan tentang pembulatan menjadi pengantar bagi pencatatan hasil pada bagian D. Pembaca perlu mempertahankan nilai galat tak dibulatkan bila tersedia.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyatakan C₃ atau C₄ tepat sama dengan √10 karena tampilan galat nol. Itu merupakan kekeliruan antara tampilan dan nilai eksak.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Rosen (2011) digunakan sebagai rujukan pendamping untuk penyajian numerik yang jelas dan konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menyusun catatan terstruktur untuk hampiran √11. Setiap baris harus memuat pecahan, galat, dan ketelitian desimal.</p>
  <h4>Poin bahasan</h4><p>Kosakata khasnya adalah notasi tabel, angka signifikan, dan pembulatan. Sudut pandang dokumentasi menekankan keterlacakan hasil, bukan penurunan teori.</p>
  <h4>Definisi &amp; notasi</h4><p>Catatan hampiran adalah rekaman pasangan antara konvergen dan estimasi galatnya. Angka yang sudah dibulatkan harus dibedakan dari nilai galat penuh (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kolom galat diisi dengan Eₖ≈|√11−Cₖ|; pasangan datanya 3/1: 0,31662; 10/3: 0,01671; 63/19: 0,00084; 199/60: 0,00004; 1257/379: 0,00000.</p>
  <h4>Contoh &amp; latihan</h4><p>Entri terakhir mencatat 1257/379 dengan galat tercetak 0,00000. Beri penanda bahwa angka itu dibulatkan sampai lima tempat desimal.</p>
  <h4>Batas Cakupan</h4><p>Format ini hanya mengatur pencatatan lima konvergen yang tersedia. Tidak dibahas cara memperoleh ekspansi pecahan lanjut √11.</p>
  <h4>Keterkaitan</h4><p>Pencatatan rapi membuat perbandingan antarkonvergen pada bagian E lebih mudah ditinjau. Keseragaman presisi juga mencegah kesimpulan yang bias.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan nol di belakang atau mencampur jumlah tempat desimal dapat membuat tingkat presisi tampak berbeda. Pertahankan format yang seragam.</p>
  </details>
  <details>
  <summary><h3>E. Latihan membandingkan hampiran</h3></summary>
  <p><strong>Catatan:</strong> Hardy & Wright (2008) menjadi rujukan bergantian untuk konteks kualitas pendekatan rasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Latihan ini melatih pembaca membandingkan konvergen √13 dengan memakai galat, bukan kesan visual pecahannya. Jawaban harus menyebut batas presisi data.</p>
  <h4>Poin bahasan</h4><p>Kosakata yang digunakan ialah selisih, urutan ketelitian, dan pembanding. Sudut pandang latihan mengajak pembaca menguji data, bukan sekadar menyalinnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Konvergen yang lebih baik dalam daftar ini adalah pecahan yang memiliki galat mutlak tercatat lebih kecil. Ukuran tersebut hanya membandingkan kandidat yang disediakan (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan urutan berdasarkan Eₖ≈|√13−Cₖ|, dengan galat 0,60555; 0,39445; 0,10555; 0,06112; dan 0,00555.</p>
  <h4>Contoh &amp; latihan</h4><p>Bandingkan C₂=7/2 yang bergalat 0,10555 dengan C₄=18/5 yang bergalat 0,00555. Dari dua kandidat tersebut, C₄ memiliki galat lebih kecil.</p>
  <h4>Batas Cakupan</h4><p>Latihan tidak meminta pencarian pecahan terbaik di antara seluruh penyebut. Angka yang tersedia berhenti pada C₄.</p>
  <h4>Keterkaitan</h4><p>Perbandingan berbasis galat menjadi bekal untuk menilai sifat terbaik secara lebih hati-hati pada bagian F. Klaim umum memerlukan syarat tambahan.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan pecahan terbaik secara global hanya karena paling baik di dalam lima entri. Ruang kandidatnya terbatas.</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa sifat terbaik</h3></summary>
  <p><strong>Catatan:</strong> Niven, Zuckerman, & Montgomery (1991) menjadi rujukan untuk membedakan pemeriksaan numerik dari pembuktian matematis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menguji secara terbatas kualitas konvergen √14 yang tercantum. Sasaran utamanya adalah memilah bukti hitung dari klaim teoretis.</p>
  <h4>Poin bahasan</h4><p>Istilah kunci ialah kandidat, cakupan perbandingan, dan verifikasi. Sudut pandangnya kritis: data mendukung pengamatan, tetapi belum tentu membuktikan sifat universal.</p>
  <h4>Definisi &amp; notasi</h4><p>Sifat terbaik pada pemeriksaan ini berarti galat kandidat dalam daftar lebih kecil daripada kandidat terdahulu yang dibandingkan. Definisi terbatas ini bukan teorema atas semua pecahan (Niven, Zuckerman, &amp; Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan Eₖ≈|√14−Cₖ| untuk daftar 3/1, 4/1, 11/3, 15/4, dan 101/27, dengan galat berturut-turut 0,74166; 0,25834; 0,07499; 0,00834; 0,00092.</p>
  <h4>Contoh &amp; latihan</h4><p>C₄=101/27 memiliki galat 0,00092, lebih kecil daripada galat C₃=15/4 sebesar 0,00834. Pengamatan ini hanya membandingkan kedua entri tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak dibuktikan bahwa setiap konvergen mengalahkan seluruh pecahan dengan penyebut sebanding. Pembahasan juga tidak memasuki teorema aproksimasi umum.</p>
  <h4>Keterkaitan</h4><p>Pembedaan antara data dan bukti menyiapkan pembaca untuk membandingkan dua hampiran pada Bab 5. Klaim yang lebih luas memerlukan argumen tersendiri.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menyebut hasil numerik terbatas sebagai pembuktian sifat terbaik universal. Nyatakan dengan tepat ruang kandidat yang telah diperiksa.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Membandingkan dua hampiran</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan ketelitian dua hampiran rasional beserta strategi memilih penyebut paling hemat untuk toleransi tertentu.</p>
  <details>
  <summary><h3>A. Contoh pembanding</h3></summary>
  <p><strong>Catatan:</strong> Khinchin (1997) dirujuk untuk memberi konteks pada perbandingan pendekatan rasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membandingkan dua konvergen √7 melalui galatnya. Hasil perbandingan dinyatakan langsung dan dibatasi pada pasangan yang dipilih.</p>
  <h4>Poin bahasan</h4><p>Kosakata khusus meliputi pasangan pembanding, selisih galat, dan keputusan numerik. Sudut pandang berpusat pada keputusan antara dua pilihan, bukan seluruh tabel.</p>
  <h4>Definisi &amp; notasi</h4><p>Perbandingan dua hampiran adalah penilaian atas jarak masing-masing pecahan ke bilangan sasaran yang sama. Nilai yang lebih dekat memiliki galat mutlak lebih kecil (Khinchin, 1997).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk r₁=8/3 dan r₂=37/14, bandingkan |√7−r₁|=0,02092 dengan |√7−r₂|=0,00289.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena 0,00289 lebih kecil daripada 0,02092, 37/14 lebih dekat pada √7 daripada 8/3 berdasarkan data tersebut.</p>
  <h4>Batas Cakupan</h4><p>Putusan hanya berlaku untuk dua pecahan ini dengan galat yang dibulatkan. Tidak ada klaim tentang semua pecahan berpenyebut serupa.</p>
  <h4>Keterkaitan</h4><p>Contoh pasangan menjadi pola penalaran untuk pemeriksaan hasil pada subbab B. Satuan sasaran harus tetap √7 selama perbandingan.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan galat dari akar yang berbeda tidak menghasilkan keputusan yang setara. Pastikan kedua hampiran dinilai terhadap sasaran yang sama.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Rosen (2011) menjadi sumber selang-seling untuk ketepatan penalaran dan notasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menguji perbandingan hampiran √10 dengan memperhatikan pembulatan. Hasil nol pada tabel tidak boleh dipakai sebagai selisih eksak.</p>
  <h4>Poin bahasan</h4><p>Kosakata yang disorot ialah ketelitian tampilan, galat tercetak, dan pembandingan. Sudut pandangnya bersifat pemeriksaan ulang atas kesimpulan yang mungkin terlalu cepat.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat tercetak adalah angka hasil pembulatan yang mewakili, tetapi tidak selalu sama dengan, galat sebenarnya. Dua galat tercetak identik belum tentu merupakan galat eksak identik (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Data memberi E(721/228)=0,00000 dan E(4443/1405)=0,00000 pada lima tempat desimal; bandingkan hanya sejauh resolusi tersebut mengizinkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk C₃=721/228 dan C₄=4443/1405, tabel tidak membedakan galat karena keduanya tampil 0,00000. Kesimpulan yang sah ialah keduanya berada di bawah ambang pembulatan yang ditampilkan.</p>
  <h4>Batas Cakupan</h4><p>Tanpa digit tambahan, urutan galat sebenarnya antara kedua pecahan tidak dapat dipastikan dari tabel. Tidak dilakukan evaluasi presisi arbitrer.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan ini memperhalus contoh pembanding dengan menyoroti keterbatasan angka desimal. Prinsip yang sama diterapkan saat menarik kesimpulan pada bagian C.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyatakan kedua hampiran sama akurat hanya karena angka tercetaknya sama. Pembulatan menghapus informasi pembeda.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Hardy & Wright (2008) digunakan sebagai rujukan teori umum tentang aproksimasi rasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menyusun kesimpulan perbandingan dari rangkaian konvergen √11. Kesimpulan harus menyebut dasar numerik dan keterbatasannya.</p>
  <h4>Poin bahasan</h4><p>Istilah inti mencakup ringkasan komparatif dan ambang pembulatan. Sudut pandang merangkum kecenderungan seluruh daftar tanpa memperluas cakupan.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesimpulan komparatif adalah pernyataan tentang kandidat yang memiliki galat tercatat paling kecil dalam kumpulan tertentu. Kumpulan dalam latihan ini berisi lima konvergen (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Nilai galat √11 yang tersedia ialah 0,31662; 0,01671; 0,00084; 0,00004; dan 0,00000 untuk C₀ hingga C₄.</p>
  <h4>Contoh &amp; latihan</h4><p>Di antara angka yang ditampilkan, C₄=1257/379 mempunyai galat tercetak paling kecil, yaitu 0,00000. Tanda desimal tersebut menunjukkan pembulatan lima tempat, bukan kesamaan tepat.</p>
  <h4>Batas Cakupan</h4><p>Pernyataan paling kecil berlaku pada daftar dan presisi yang diberikan saja. Tidak ditetapkan apakah pecahan lain dapat mengungguli C₄.</p>
  <h4>Keterkaitan</h4><p>Ringkasan ini menyediakan cara menyatakan hasil pada tabel √13 di bagian D. Pemilihan kata harus membedakan nilai tercetak dan nilai sebenarnya.</p>
  <h4>Kesalahan umum</h4><p>Hindari frasa galatnya nol tanpa keterangan presisi. Rumusan itu dapat disalahpahami sebagai kesetaraan eksak.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Niven, Zuckerman, & Montgomery (1991) dirujuk untuk mendukung kebiasaan menyatakan batas ketelitian secara eksplisit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mencatat hasil perbandingan √13 dalam bentuk yang mudah diaudit. Penyajian memisahkan pecahan, galat, dan interpretasi.</p>
  <h4>Poin bahasan</h4><p>Kosakata yang dipakai ialah rekaman komparatif, kolom data, dan presisi. Sudut pandang editor data menuntut konsistensi format.</p>
  <h4>Definisi &amp; notasi</h4><p>Rekaman komparatif menyajikan beberapa nilai yang dapat diperiksa ulang dengan aturan pembulatan yang sama. Satu baris tidak boleh mencampur presisi berbeda tanpa penjelasan (Niven, Zuckerman, &amp; Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat pasangan berurutan C₀ sampai C₄ dengan E≈0,60555; 0,39445; 0,10555; 0,06112; dan 0,00555.</p>
  <h4>Contoh &amp; latihan</h4><p>Baris C₄ dapat ditulis 18/5, galat sekitar 0,00555, lima tempat desimal. Baris itu dapat dibandingkan dengan C₃=11/3 yang bergalat 0,06112.</p>
  <h4>Batas Cakupan</h4><p>Format tersebut tidak mencakup penghitungan galat eksak atau pencarian kandidat tambahan. Semua angka mengikuti data latihan.</p>
  <h4>Keterkaitan</h4><p>Pencatatan yang tertib membantu pembaca menguji sifat terbaik pada bagian E. Jejak angka memudahkan koreksi bila terjadi salah salin.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan pencatatan yang lazim ialah menukar label C₃ dan C₄. Periksa urutan konvergen sebelum menafsirkan angka.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa sifat terbaik</h3></summary>
  <p><strong>Catatan:</strong> Khinchin (1997) menjadi rujukan untuk pembahasan mutu hampiran dalam cakupan terbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menilai klaim bahwa sebuah konvergen lebih baik daripada kandidat sebelumnya untuk √14. Penilaian numerik dipisahkan dari teorema umum.</p>
  <h4>Poin bahasan</h4><p>Kosakata penting ialah dominasi galat, daftar kandidat, dan batas inferensi. Sudut pandang pembuktian awal menanyakan apa yang benar-benar didukung angka.</p>
  <h4>Definisi &amp; notasi</h4><p>Dominasi galat pada daftar berarti satu kandidat memiliki galat tercatat lebih kecil daripada kandidat lain yang diuji. Hal itu tidak otomatis mencakup pecahan di luar daftar (Khinchin, 1997).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan E(15/4)=0,00834 dengan E(101/27)=0,00092; kedua nilai dihitung terhadap √14.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena 0,00092 lebih kecil daripada 0,00834, 101/27 mengungguli 15/4 dalam pasangan ini. Data lengkap juga mencatat galat C₂ sebesar 0,07499.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan tidak membuktikan keunggulan 101/27 atas setiap pecahan dengan penyebut paling besar 27. Tidak digunakan hasil teorema aproksimasi.</p>
  <h4>Keterkaitan</h4><p>Uji terbatas ini mengembangkan perbandingan pasangan dari bagian A menjadi pemeriksaan klaim. Bab berikutnya mengalihkan perhatian pada pola akar kuadrat.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan kemenangan pada satu pasangan dengan sifat terbaik menyeluruh. Nyatakan kandidat pembanding secara eksplisit.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Kualitas hampiran akar dua</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah kualitas hampiran akar dua [1; 2, 2, ...] beserta laju penyempitan selisih terhadap penyebut Pell.</p>
  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Rosen (2011) menjadi rujukan bergantian untuk notasi dan penilaian kuantitatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengamati kualitas lima konvergen √10. Nama bab mengacu pada akar kuadrat secara umum, bukan khusus akar dua.</p>
  <h4>Poin bahasan</h4><p>Kosakata pembuka meliputi laju penurunan galat, konvergen, dan skala desimal. Sudut pandangnya berupa studi kasus pada bilangan irasional tertentu.</p>
  <h4>Definisi &amp; notasi</h4><p>Kualitas numerik dalam subbab ini diukur melalui besar galat mutlak. Ukuran tersebut tidak mencakup biaya komputasi atau kemudahan penggunaan pecahan (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk daftar C₀=3/1, C₁=19/6, C₂=117/37, C₃=721/228, dan C₄=4443/1405, gunakan Eₖ≈|√10−Cₖ|.</p>
  <h4>Contoh &amp; latihan</h4><p>Galat tercatat turun dari 0,16228 pada 3/1 menjadi 0,00439 pada 19/6, lalu 0,00012 pada 117/37. Data C₃ dan C₄ sama-sama tercetak 0,00000.</p>
  <h4>Batas Cakupan</h4><p>Tampilan berhenti pada lima tempat desimal dan hanya meninjau √10. Angka nol tercetak tidak memberi nilai galat eksak.</p>
  <h4>Keterkaitan</h4><p>Studi kasus ini menyiapkan pemeriksaan √11 pada bagian B. Perbandingan antarakarnya memerlukan sasaran yang dinyatakan dengan jelas.</p>
  <h4>Kesalahan umum</h4><p>Jangan mengira lebih banyak digit pada pembilang berarti kualitas lebih baik. Penilaian ditentukan oleh jarak terhadap sasaran.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Hardy & Wright (2008) menjadi rujukan untuk keterkaitan antara hampiran rasional dan bilangan irasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memeriksa tabel galat √11 dan memastikan setiap angka berpasangan dengan konvergen yang tepat. Perhatian khusus diberikan pada digit kecil.</p>
  <h4>Poin bahasan</h4><p>Kosakata utama ialah konsistensi pasangan, galat residual, dan pembulatan. Sudut pandang pemeriksa menitikberatkan kecocokan label serta nilai.</p>
  <h4>Definisi &amp; notasi</h4><p>Residual galat di sini adalah selisih mutlak antara akar sasaran dan pecahan yang diuji. Bentuk tercatatnya merupakan pendekatan desimal (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan Eₖ≈|√11−Cₖ|; untuk C₂=63/19 nilainya 0,00084 dan untuk C₃=199/60 nilainya 0,00004.</p>
  <h4>Contoh &amp; latihan</h4><p>C₃ lebih dekat daripada C₂ menurut data karena 0,00004 lebih kecil daripada 0,00084. Keduanya tetap bukan representasi eksak √11.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan dibatasi pada urutan sampai C₄=1257/379. Nilai desimal lebih rinci tidak tersedia dalam data latihan.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan label dan besar galat menjadi pijakan bagi simpulan pada bagian C. Seluruh perbandingan mempertahankan sasaran √11.</p>
  <h4>Kesalahan umum</h4><p>Jangan membaca 0,00004 sebagai 0,004. Salah menempatkan nol mengubah skala galat secara drastis.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Niven, Zuckerman, & Montgomery (1991) menjadi rujukan untuk menyajikan kesimpulan numerik dengan batas yang tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca merangkum kualitas konvergen √13 berdasarkan galat yang disediakan. Simpulan menyatakan kecenderungan data tanpa klaim universal.</p>
  <h4>Poin bahasan</h4><p>Istilah yang digunakan ialah peringkat galat, kandidat teramati, dan ketelitian terbatas. Sudut pandang ringkasan berfokus pada perubahan dari awal ke akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>Peringkat galat menyusun kandidat dari galat tercatat paling besar hingga paling kecil. Peringkat ini hanya berlaku pada kumpulan yang sedang diamati (Niven, Zuckerman, &amp; Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk √13, galat C₀ hingga C₄ adalah 0,60555; 0,39445; 0,10555; 0,06112; dan 0,00555.</p>
  <h4>Contoh &amp; latihan</h4><p>Data menempatkan C₄=18/5 pada galat paling kecil di antara lima entri, yakni 0,00555. C₀=3/1 memiliki galat terbesar, yaitu 0,60555.</p>
  <h4>Batas Cakupan</h4><p>Simpulan tidak membuktikan bahwa galat akan terus menurun untuk setiap konvergen selanjutnya. Data hanya mencakup lima nilai.</p>
  <h4>Keterkaitan</h4><p>Ringkasan peringkat membantu penyajian catatan √14 pada subbab D. Cara menyatakan cakupan tetap sama meskipun akar sasaran berubah.</p>
  <h4>Kesalahan umum</h4><p>Jangan menafsirkan urutan lima data sebagai hukum tanpa pengecualian untuk semua indeks. Bedakan pengamatan terbatas dari pembuktian.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Khinchin (1997) dirujuk sebagai landasan bacaan mengenai pendekatan rasional pada bilangan irasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menyusun laporan ringkas hasil √14 yang mempertahankan urutan dan presisi data. Laporan harus dapat dibaca tanpa menebak arti notasi.</p>
  <h4>Poin bahasan</h4><p>Kosakata khasnya adalah lembar hasil, urutan indeks, dan keterangan presisi. Sudut pandang pencatat memastikan angka dan interpretasi tidak tercampur.</p>
  <h4>Definisi &amp; notasi</h4><p>Lembar hasil adalah susunan konvergen beserta galatnya dalam urutan indeks yang konsisten. Keterangan presisi menyebut jumlah tempat desimal yang dipakai (Khinchin, 1997).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tuliskan C₀ hingga C₄ sebagai 3/1, 4/1, 11/3, 15/4, 101/27 dengan galat 0,74166; 0,25834; 0,07499; 0,00834; 0,00092.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam laporan, entri C₄ dicatat sebagai 101/27 dengan galat 0,00092 pada lima tempat desimal. Entri tersebut melengkapi jejak dari galat awal 0,74166.</p>
  <h4>Batas Cakupan</h4><p>Laporan tidak menyertakan digit tambahan di luar angka yang diberikan. Tidak dilakukan verifikasi melalui perangkat lunak atau metode lain.</p>
  <h4>Keterkaitan</h4><p>Lembar √14 dapat dibandingkan dengan latihan √15 pada bagian E untuk melihat variasi pola galat. Keseragaman format menjaga perbandingan tetap terbaca.</p>
  <h4>Kesalahan umum</h4><p>Mencatat hanya pecahan terakhir menghapus informasi perkembangan galat. Simpan urutan lengkap ketika tujuan pembahasan adalah kualitas.</p>
  </details>
  <details>
  <summary><h3>E. Latihan membandingkan hampiran</h3></summary>
  <p><strong>Catatan:</strong> Rosen (2011) menjadi rujukan terakhir dalam pergiliran sumber yang diminta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Latihan membandingkan kualitas konvergen √15 memakai galat tercatat. Pembaca diminta membuat penilaian yang tidak melampaui data.</p>
  <h4>Poin bahasan</h4><p>Kosakata latihan mencakup perbaikan relatif, peringkat, dan pembatasan klaim. Sudut pandangnya aktif: pembaca memilih pasangan lalu menjelaskan alasannya.</p>
  <h4>Definisi &amp; notasi</h4><p>Perbaikan relatif dalam konteks latihan berarti penurunan galat dari satu kandidat ke kandidat berikutnya. Istilah ini merujuk pada angka yang diberikan, bukan jaminan umum (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Data √15 memberi E₀=0,87298, E₁=0,12702, E₂=0,01584, E₃=0,00202, dan E₄=0,00026; bandingkan dua nilai pilihan.</p>
  <h4>Contoh &amp; latihan</h4><p>C₂=27/7 memiliki galat 0,01584, sedangkan C₄=213/55 memiliki galat 0,00026. Maka C₄ lebih dekat di antara kedua pilihan itu.</p>
  <h4>Batas Cakupan</h4><p>Latihan membatasi pembanding pada lima konvergen dan galat lima desimal. Tidak diminta membuktikan mutu pecahan terhadap semua kandidat rasional.</p>
  <h4>Keterkaitan</h4><p>Perbandingan ini menutup rangkaian pembacaan tabel kualitas pada Bab 6. Gagasan galat mutlak menghubungkan contoh akar yang berbeda.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyebut galat 0,00026 sebagai ketelitian tepat sampai digit terakhir tanpa mengetahui galat pembulatan. Angka tersebut adalah nilai yang dilaporkan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Kualitas hampiran bilangan emas</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas bilangan emas φ = [1; 1, 1, ...] sebagai bilangan yang paling sulit dihampiri dan hubungannya dengan konstanta Hurwitz √5.</p>
  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Hardy & Wright (2008). Contoh √11 dipakai untuk menilai galat konvergen, bukan untuk membahas pembentukan pecahan lanjut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengenali bahwa konvergen berurutan dapat mendekati √11 dengan ketelitian yang meningkat.</p>
  <h4>Poin bahasan</h4><p>Galat absolut membandingkan nilai hampiran dengan bilangan sasaran. Banyaknya angka desimal yang ditampilkan tidak boleh disamakan dengan galat yang tepat.</p>
  <h4>Definisi &amp; notasi</h4><p>Konvergen ke-n adalah pecahan yang diperoleh dari pemotongan pecahan lanjut setelah suku ke-n. Galat absolutnya adalah nilai mutlak selisih konvergen dan bilangan sasaran (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk C_n = p_n/q_n, galat absolutnya E_n = |√11 − p_n/q_n|.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk √11, daftar yang diberikan ialah C0 = 3/1 dengan galat 0.31662, C1 = 10/3 dengan galat 0.01671, dan C2 = 63/19 dengan galat 0.00084; berikutnya C3 = 199/60 bergalat 0.00004 dan C4 = 1257/379 bergalat sekitar 0.00000 setelah pembulatan lima desimal.</p>
  <h4>Batas Cakupan</h4><p>Pembulatan galat menjadi 0.00000 tidak berarti galat sebenarnya nol. Uraian dibatasi pada lima konvergen pertama untuk √11.</p>
  <h4>Keterkaitan</h4><p>Perbandingan ini menjadi dasar pemeriksaan hasil pada subbab B. Pembaca dapat memakai urutan galat untuk menilai peningkatan ketelitian.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menyebut C4 sama dengan √11 karena tampilan galatnya nol. Nilai itu tetap pecahan hampiran.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Niven, Zuckerman, & Montgomery (1991). Pemeriksaan √13 menekankan selisih numerik dan ketepatan pelaporan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memeriksa apakah angka galat yang dicantumkan konsisten dengan pecahan dan sasaran.</p>
  <h4>Poin bahasan</h4><p>Nilai setiap pecahan perlu dihitung dengan presisi memadai sebelum selisih diambil. Hasil akhir kemudian dibulatkan secara konsisten.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan numerik adalah penghitungan ulang nilai pecahan serta galatnya untuk menemukan kekeliruan hitung atau pembulatan (Niven, Zuckerman, &amp; Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan x = √13 dan C_n = p_n/q_n, hitung E_n = |x − C_n|, lalu bulatkan E_n pada banyak tempat desimal yang ditetapkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk √13, C0 = 3/1 bergalat 0.60555 dan C1 = 4/1 bergalat 0.39445; C2 = 7/2 bergalat 0.10555, C3 = 11/3 bergalat 0.06112, serta C4 = 18/5 bergalat 0.00555.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan ini bergantung pada presisi pendekatan desimal √13. Ia tidak membuktikan sifat terbaik konvergen di antara semua pecahan.</p>
  <h4>Keterkaitan</h4><p>Setelah angka diperiksa, subbab C mengubah pengamatan menjadi kesimpulan tentang pola galat. Pemeriksaan ini juga mencegah klaim yang bersandar pada pembulatan saja.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah membandingkan pecahan dengan √13 yang sudah dibulatkan terlalu kasar. Cara itu dapat mengubah digit akhir galat.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Khinchin (1997). Deret konvergen √14 digunakan untuk menarik kesimpulan terbatas dari data yang tersedia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menyusun simpulan yang sesuai dengan tren galat tanpa menganggap data terbatas sebagai bukti universal.</p>
  <h4>Poin bahasan</h4><p>Galat dalam daftar √14 menurun dari satu konvergen ke konvergen berikutnya. Pola contoh mendukung pengamatan, sedangkan pembuktian umum memerlukan argumen tersendiri.</p>
  <h4>Definisi &amp; notasi</h4><p>Simpulan berbasis data adalah pernyataan yang hanya menggeneralisasi sejauh yang didukung oleh nilai yang dihitung (Khinchin, 1997).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tren menurun pada data dapat dicatat sebagai E0 lebih dari E1 lebih dari E2 lebih dari E3 lebih dari E4.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk √14, galat C0 = 3/1 ialah 0.74166, C1 = 4/1 ialah 0.25834, C2 = 11/3 ialah 0.07499, C3 = 15/4 ialah 0.00834, dan C4 = 101/27 ialah 0.00092.</p>
  <h4>Batas Cakupan</h4><p>Simpulan hanya merangkum lima nilai pada contoh √14. Bagian ini tidak membuktikan teorema tentang seluruh bilangan irasional.</p>
  <h4>Keterkaitan</h4><p>Pola yang diringkas dapat dicatat dalam tabel pada subbab D. Data yang tertata memudahkan perbandingan antarkonvergen.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menyimpulkan bahwa setiap barisan hampiran apa pun pasti memiliki galat yang terus menurun. Contoh ini hanya menunjukkan perilaku konvergen yang tercantum.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Rosen (2011). Pencatatan √15 menyoroti cara menyajikan pecahan, nilai galat, dan pembulatan secara terbaca.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membuat catatan hasil yang memungkinkan urutan konvergen diperiksa dan dibandingkan.</p>
  <h4>Poin bahasan</h4><p>Satu baris catatan sebaiknya memuat indeks, pecahan, dan galat. Jumlah digit pembulatan harus seragam agar penyajian tidak menyesatkan.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel hasil adalah susunan data yang menempatkan nilai konvergen dan galat terkait dalam kolom yang konsisten (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Format pencatatan dapat ditulis sebagai pasangan (n, p_n/q_n, E_n), dengan E_n = |√15 − p_n/q_n|.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk √15, catat C0 = 3/1 dengan galat 0.87298, C1 = 4/1 dengan 0.12702, C2 = 27/7 dengan 0.01584, C3 = 31/8 dengan 0.00202, dan C4 = 213/55 dengan 0.00026.</p>
  <h4>Batas Cakupan</h4><p>Tabel ini merangkum lima konvergen dan galat yang dibulatkan hingga lima desimal. Digit lebih lanjut memerlukan penghitungan presisi lebih tinggi.</p>
  <h4>Keterkaitan</h4><p>Pencatatan seragam menyiapkan latihan perbandingan pada subbab E. Data yang rapi juga membantu penelaahan sifat terbaik di subbab F.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menghilangkan indeks sehingga urutan konvergen menjadi kabur. Kekeliruan lain adalah mencampur nilai galat dengan galat relatif.</p>
  </details>
  <details>
  <summary><h3>E. Latihan membandingkan hampiran</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Hardy & Wright (2008). √17 menjadi bahan latihan untuk membandingkan akurasi berdasarkan galat absolut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengurutkan pecahan hampiran menurut kedekatannya dengan bilangan sasaran.</p>
  <h4>Poin bahasan</h4><p>Perbandingan yang adil menggunakan sasaran serta ukuran galat yang sama. Penyebut yang lebih besar sendiri tidak menjamin galat selalu lebih kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Perbandingan hampiran adalah penilaian relatif terhadap sasaran dengan memakai satu ukuran galat yang ditetapkan (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk dua calon C_i dan C_j, C_i lebih dekat ke √17 jika |√17 − C_i| kurang dari |√17 − C_j|.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam daftar √17, C0 = 4/1 bergalat 0.12311 dan C1 = 33/8 bergalat 0.00189; C2 = 268/65 bergalat 0.00003, sedangkan C3 = 2177/528 dan C4 = 17684/4289 masing-masing ditampilkan dengan galat 0.00000 setelah pembulatan.</p>
  <h4>Batas Cakupan</h4><p>Nilai 0.00000 hanya menandakan pembulatan lima desimal, bukan kesamaan tepat. Latihan dibatasi pada lima pecahan yang tercantum.</p>
  <h4>Keterkaitan</h4><p>Keterampilan mengurutkan galat mendukung pembahasan sifat terbaik pada subbab F. Perbandingan tersebut tetap perlu dibedakan dari pembuktian sifat terbaik.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menyatakan dua hampiran sama akurat karena keduanya tercetak dengan galat 0.00000. Ketelitian angka yang ditampilkan dapat menyembunyikan perbedaan.</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa sifat terbaik</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Niven, Zuckerman, & Montgomery (1991). Contoh √19 dipakai untuk membedakan pengamatan keunggulan konvergen dari pembuktian sifat terbaik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami bahwa klaim terbaik memerlukan pembandingan dengan pecahan lain yang memenuhi batas penyebut tertentu.</p>
  <h4>Poin bahasan</h4><p>Galat konvergen yang kecil belum dengan sendirinya membuktikan bahwa tidak ada pecahan lain yang lebih dekat. Syarat pembanding harus dinyatakan dengan jelas.</p>
  <h4>Definisi &amp; notasi</h4><p>Sifat terbaik pada batas penyebut menyatakan bahwa tidak ada pecahan lain dengan penyebut dalam rentang yang ditentukan yang memiliki galat lebih kecil (Niven, Zuckerman, &amp; Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menguji klaim pada batas q, bandingkan |√19 − p_n/q_n| dengan |√19 − a/b| bagi setiap pecahan pembanding yang memenuhi 1 ≤ b ≤ q.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk √19, C0 = 4/1 bergalat 0.35890, C1 = 9/2 bergalat 0.14110, C2 = 13/3 bergalat 0.02557, C3 = 48/11 bergalat 0.00474, dan C4 = 61/14 bergalat 0.00176.</p>
  <h4>Batas Cakupan</h4><p>Daftar galat √19 saja tidak mencakup semua pecahan pembanding dan karenanya bukan bukti sifat terbaik. Pembuktian formal berada di luar subbab ini.</p>
  <h4>Keterkaitan</h4><p>Pembedaan antara data dan bukti menutup pembahasan kualitas hampiran Bab 7. Bab berikutnya mengalihkan perhatian pada keperiodikan pecahan lanjut.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menganggap galat terkecil dalam daftar otomatis menjadi yang terbaik di antara semua pecahan berpenyebut terbatas. Daftar terbatas tidak menguji calon yang tidak dicantumkan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Menentukan irasionalitas dari keperiodikan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan kriteria keperiodikan Lagrange untuk mengenali irasional kuadratik melalui ekspansi pecahan lanjut.</p>
  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Khinchin (1997). Contoh √13 memperlihatkan pola koefisien yang berulang dalam pecahan lanjut bilangan kuadrat tak sempurna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengenali bentuk berulang pada contoh pecahan lanjut √13 tanpa mencampuradukkannya dengan daftar konvergen.</p>
  <h4>Poin bahasan</h4><p>Keperiodikan berkaitan dengan pola suku pecahan lanjut, sedangkan konvergen adalah pecahan hampiran yang dibangun dari pemotongan suku. Keduanya merupakan objek yang berbeda.</p>
  <h4>Definisi &amp; notasi</h4><p>Pola periodik berarti suatu blok suku berulang secara berurutan dalam ekspansi tak berhingga (Khinchin, 1997).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk √13, bentuk periodiknya dapat ditulis [3; overline{1, 1, 1, 1, 6}], dengan garis atas yang menandai pengulangan blok.</p>
  <h4>Contoh &amp; latihan</h4><p>Awal ekspansi yang diberikan ialah [3; 1, 1, 1, 1, 6]; konvergen yang tercatat meliputi 3/1, 4/1, 7/2, 11/3, dan 18/5.</p>
  <h4>Batas Cakupan</h4><p>Lima koefisien awal saja tidak cukup untuk menetapkan pengulangan tanpa hasil analisis ekspansi. Uraian ini tidak membahas algoritma pembentuk pecahan lanjut.</p>
  <h4>Keterkaitan</h4><p>Pengenalan pola menjadi bahan untuk menguji pembacaan pada √14 di subbab B. Konvergen berfungsi sebagai pemeriksaan numerik, bukan bukti periodisitas.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah mengira bahwa lima suku awal yang tampak berpola membuktikan periodisitas. Pengulangan harus ditetapkan untuk seluruh ekspansi.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Rosen (2011). √14 digunakan untuk menguji apakah pengamatan pola dibedakan dari kesimpulan yang terbukti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memeriksa koefisien yang dicatat dan menghindari klaim periodik yang hanya bertumpu pada sampel pendek.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan dapat mencocokkan urutan koefisien dengan konvergen yang dilaporkan. Nilai hampiran tidak menggantikan pemeriksaan ekspansi tak berhingga.</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi pola adalah penilaian apakah pengulangan yang diduga berlaku pada ekspansi, bukan sekadar pada potongan awal (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika blok B diduga berulang, tuliskan urutan sebagai awalan diikuti B, B, B, dan seterusnya, lalu pastikan setiap suku sesuai dengan aturan yang telah dibuktikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada √14, daftar awalnya [3; 1, 2, 1, 6, 1] dan konvergen yang dicantumkan berakhir pada 101/27 dengan galat 0.00092; daftar pendek itu perlu dibaca sebagai data awal, bukan bukti tunggal pengulangan.</p>
  <h4>Batas Cakupan</h4><p>Bagian ini tidak menguraikan prosedur algoritmik untuk menghasilkan koefisien. Fokusnya ialah mutu verifikasi dan batas kesimpulan dari data berhingga.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan yang cermat membantu menyusun simpulan subbab C. Kewaspadaan terhadap data terbatas juga berlaku pada pencatatan berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah memperlakukan notasi daftar hingga sebagai ekspansi tak berhingga yang telah dibuktikan periodik. Notasi dan bukti mempunyai fungsi berbeda.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Hardy & Wright (2008). Contoh √15 menghubungkan pola pecahan lanjut dengan simpulan tentang sifat bilangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menyatakan simpulan tentang periodisitas secara cermat serta membedakan contoh dari teorema umum.</p>
  <h4>Poin bahasan</h4><p>Pecahan lanjut periodik tak berhingga merupakan ciri penting bilangan kuadrat tak sempurna dalam hasil teori yang sesuai. Simpulan untuk contoh tertentu harus mengikuti ekspansi yang telah ditetapkan.</p>
  <h4>Definisi &amp; notasi</h4><p>Irasionalitas berarti bilangan tidak dapat dinyatakan sebagai hasil bagi dua bilangan bulat dengan penyebut bukan nol (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bentuk [a0; overline{a1, ..., ak}] menyatakan awalan a0 dan pengulangan blok koefisien a1 sampai ak.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk √15, koefisien awal yang tersedia ialah [3; 1, 6, 1, 6, 1], dengan konvergen 3/1, 4/1, 27/7, 31/8, dan 213/55; pengulangan blok perlu dibaca bersama hasil ekspansi, bukan hanya lima suku itu.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan tidak membuktikan teorema periodisitas untuk seluruh bilangan kuadrat irasional dan tidak menggunakan Teorema Dirichlet atau batas Liouville.</p>
  <h4>Keterkaitan</h4><p>Simpulan konseptual ini mengarahkan pembaca pada pencatatan bukti dan pola di subbab D. Bab berikutnya membahas makna pecahan lanjut berhingga secara terpisah.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menyimpulkan bilangan rasional hanya dari kemunculan pola sementara. Perlu dibedakan pengulangan terbatas dan pengulangan tak berhingga.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Niven, Zuckerman, & Montgomery (1991). Catatan √17 menata koefisien dan konvergen tanpa mengklaim pembuktian dari pembulatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menyusun rekaman yang memisahkan koefisien pecahan lanjut, konvergen, dan galat.</p>
  <h4>Poin bahasan</h4><p>Kolom yang terpisah mencegah kekeliruan antara suku ekspansi dan pecahan hampiran. Pembulatan galat perlu diberi keterangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Rekaman ekspansi adalah dokumentasi bertahap yang mempertahankan urutan koefisien serta hasil hampiran terkait (Niven, Zuckerman, &amp; Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Satu catatan dapat berbentuk (a_n, C_n, E_n), dengan E_n = |√17 − C_n|.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk √17, ekspansi awal yang disajikan ialah [4; 8, 8, 8, 8, 8]; C0 = 4/1 bergalat 0.12311 dan C1 = 33/8 bergalat 0.00189, sedangkan galat C2 sampai C4 dibulatkan menjadi 0.00003, 0.00000, dan 0.00000.</p>
  <h4>Batas Cakupan</h4><p>Angka yang ditampilkan terbatas pada lima konvergen dan lima tempat desimal galat. Pembulatan tersebut tidak menentukan sifat periodik dengan sendirinya.</p>
  <h4>Keterkaitan</h4><p>Pemisahan data memperkuat pemeriksaan sifat terbaik di subbab E. Catatan yang teratur juga memudahkan audit perhitungan.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menaruh koefisien 8 dan konvergen 33/8 seolah-olah keduanya jenis data yang sama. Keduanya memiliki peran berbeda.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa sifat terbaik</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Khinchin (1997). Data √19 dipakai untuk menelaah kualitas konvergen tanpa menyamakan kualitas hampiran dengan bukti keperiodikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memeriksa galat konvergen dan membedakan persoalan aproksimasi dari persoalan irasionalitas.</p>
  <h4>Poin bahasan</h4><p>Galat kecil menunjukkan kedekatan numerik, bukan periodisitas ekspansi. Sifat terbaik memerlukan pembanding dan batas penyebut yang dinyatakan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan sifat terbaik membandingkan galat suatu konvergen dengan galat pecahan lain dalam kelas pembanding yang ditentukan (Khinchin, 1997).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk calon p/q dan pembanding a/b, bandingkan |√19 − p/q| dengan |√19 − a/b| sambil menetapkan batas penyebut terlebih dahulu.</p>
  <h4>Contoh &amp; latihan</h4><p>Data √19 memberi C1 = 9/2 dengan galat 0.14110, C2 = 13/3 dengan 0.02557, C3 = 48/11 dengan 0.00474, dan C4 = 61/14 dengan 0.00176.</p>
  <h4>Batas Cakupan</h4><p>Daftar konvergen tidak menguji semua pecahan dengan penyebut yang mungkin. Pembahasan tidak memakai prinsip sangkar atau teorema batas aproksimasi.</p>
  <h4>Keterkaitan</h4><p>Subbab ini melengkapi pembacaan data pada Bab 8 dengan kehati-hatian tentang klaim numerik. Bab 9 beralih ke konsekuensi bentuk berhingga.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah memakai galat kecil sebagai bukti bahwa √19 rasional atau memiliki ekspansi periodik. Ukuran kedekatan bukan kriteria langsung untuk keduanya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Pecahan lanjut berhingga berarti rasional</h2></summary>
<p><strong>Catatan:</strong> Bab ini menegaskan ekuivalensi dua arah antara pecahan lanjut berhingga dan himpunan bilangan rasional.</p>
  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Rosen (2011). Contoh √14 memperlihatkan bahwa daftar konvergen berhingga berbeda dari klaim bahwa pecahan lanjut suatu bilangan berakhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membedakan potongan berhingga ekspansi bilangan irasional dari pecahan lanjut berhingga yang nilainya rasional.</p>
  <h4>Poin bahasan</h4><p>Setiap pemotongan menghasilkan pecahan rasional, meskipun bilangan yang dihampiri dapat irasional. Pemotongan tidak mengubah identitas sasaran.</p>
  <h4>Definisi &amp; notasi</h4><p>Pecahan lanjut berhingga adalah ekspresi dengan jumlah koefisien terbatas yang nilainya merupakan bilangan rasional (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekspresi berhingga [a0; a1, ..., an] dapat dievaluasi secara rekursif sebagai pecahan dengan pembilang dan penyebut bulat.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk √14, lima konvergen yang ditampilkan ialah 3/1, 4/1, 11/3, 15/4, dan 101/27; tiap-tiapnya rasional, tetapi merupakan hampiran bagi √14.</p>
  <h4>Batas Cakupan</h4><p>Contoh ini tidak menjelaskan algoritma pembentukan pecahan lanjut. Fokusnya hanya pada nilai rasional dari pemotongan berhingga.</p>
  <h4>Keterkaitan</h4><p>Perbedaan sasaran dan pemotongan menjadi landasan pemeriksaan pada subbab B. Gagasan yang sama berlaku untuk contoh √15.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menganggap adanya beberapa konvergen rasional berarti bilangan sasaran rasional. Setiap konvergen hanya menyatakan hampiran.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Hardy & Wright (2008). √15 menjadi sarana untuk memeriksa bahwa setiap konvergen berhingga dapat ditulis sebagai rasio bilangan bulat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memverifikasi rasionalitas nilai pemotongan dengan melihat bentuk pecahannya.</p>
  <h4>Poin bahasan</h4><p>Pecahan seperti 27/7 atau 31/8 sudah menyatakan rasio bilangan bulat dengan penyebut bukan nol. Kesimpulan itu berlaku bagi pemotongan, bukan otomatis bagi sasaran.</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan rasional adalah bilangan yang dapat dinyatakan sebagai p/q untuk bilangan bulat p dan q dengan q tidak sama dengan nol (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika pemotongan bernilai p/q dengan p dan q bilangan bulat serta q bukan nol, maka nilai pemotongan itu rasional.</p>
  <h4>Contoh &amp; latihan</h4><p>Daftar √15 memuat C0 = 3/1, C1 = 4/1, C2 = 27/7, C3 = 31/8, dan C4 = 213/55; masing-masing adalah bilangan rasional.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan ini tidak menilai akurasi setiap konvergen dan tidak membuktikan bahwa √15 rasional. Ia hanya mengklasifikasikan nilai pecahan yang tertulis.</p>
  <h4>Keterkaitan</h4><p>Pemisahan antara pemotongan dan sasaran membantu menyusun simpulan umum pada subbab C. Contoh berikutnya menerapkan pembedaan itu pada √17.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menyebut √15 rasional karena konvergennya berupa pecahan. Pecahan rasional dapat menghampiri bilangan irasional.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Niven, Zuckerman, & Montgomery (1991). Contoh √17 menguatkan perbedaan antara ekspresi berhingga yang rasional dan sasaran yang dihampiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menyatakan hasil utama bahwa pecahan lanjut berhingga bernilai rasional tanpa melampaui cakupannya.</p>
  <h4>Poin bahasan</h4><p>Evaluasi berulang terhadap operasi bilangan bulat dan pembagian menghasilkan rasio bilangan bulat. Hal itu tidak menetapkan rasionalitas bilangan yang diwakili oleh ekspansi tak berhingga.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai pecahan lanjut berhingga adalah bilangan hasil evaluasi ekspresi yang hanya memiliki sejumlah suku terbatas (Niven, Zuckerman, &amp; Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan evaluasi bertahap, [a0; a1, ..., an] = p/q untuk suatu p dan q bilangan bulat dengan q bukan nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada √17, C1 = 33/8 dan C2 = 268/65 merupakan bilangan rasional, walaupun daftar tersebut digunakan untuk menghampiri √17.</p>
  <h4>Batas Cakupan</h4><p>Kesimpulan hanya berlaku pada ekspresi berhingga. Pembuktian sifat ekspansi tak berhingga tidak menjadi bagian subbab ini.</p>
  <h4>Keterkaitan</h4><p>Hasil ini menjadi pegangan untuk pencatatan pecahan √19 di subbab D. Bab selanjutnya dapat memakai perbedaan ini saat membahas ekspansi tak berhingga.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah memperluas kesimpulan dari setiap pemotongan ke seluruh limitnya. Limit pecahan rasional tidak harus rasional.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Khinchin (1997). Pencatatan √19 menonjolkan bentuk rasio yang menjadi alasan langsung nilai pemotongan itu rasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca merangkum nilai pemotongan dengan notasi yang menegaskan pembilang dan penyebut bulat.</p>
  <h4>Poin bahasan</h4><p>Penyajian p/q memudahkan pemeriksaan rasionalitas secara langsung. Galat dicatat terpisah karena mengukur kedekatan, bukan jenis bilangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Catatan rasionalitas menyertakan bentuk pecahan dan menegaskan bahwa penyebutnya tidak nol (Khinchin, 1997).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap C_n yang ditulis p_n/q_n, rasionalitas berlaku apabila p_n dan q_n bilangan bulat serta q_n bukan nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk √19, catat C0 = 4/1, C1 = 9/2, C2 = 13/3, C3 = 48/11, dan C4 = 61/14; seluruh nilai tersebut rasional meskipun galatnya berbeda.</p>
  <h4>Batas Cakupan</h4><p>Pencatatan ini mencakup lima konvergen yang tersedia saja. Ia tidak menyatakan bahwa nilai sasaran √19 dapat ditulis sebagai salah satu pecahan itu.</p>
  <h4>Keterkaitan</h4><p>Format ini memudahkan perbandingan rasionalitas pemotongan dalam latihan subbab E. Pemisahan kolom galat menjaga makna setiap data.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menyebut galat sebagai bagian dari bukti rasionalitas konvergen. Bukti langsungnya adalah bentuk p/q dengan syarat penyebut.</p>
  </details>
  <details>
  <summary><h3>E. Latihan membandingkan hampiran</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Rosen (2011). √21 digunakan untuk membandingkan kedekatan konvergen sambil mempertahankan simpulan bahwa setiap pemotongan tetap rasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membandingkan galat sejumlah konvergen dan menyebutkan mana yang lebih dekat tanpa mengubah klasifikasi bilangan.</p>
  <h4>Poin bahasan</h4><p>Galat mengukur kedekatan, sedangkan bentuk p/q menunjukkan rasionalitas konvergen. Kedua pemeriksaan menjawab pertanyaan yang berbeda.</p>
  <h4>Definisi &amp; notasi</h4><p>Hampiran yang lebih baik dalam daftar adalah pecahan yang memiliki galat absolut lebih kecil terhadap sasaran yang sama (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>C_i lebih dekat ke √21 daripada C_j apabila |√21 − C_i| kurang dari |√21 − C_j|.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk √21, C0 = 4/1 bergalat 0.58258, C1 = 5/1 bergalat 0.41742, C2 = 9/2 bergalat 0.08258, C3 = 23/5 bergalat 0.01742, dan C4 = 32/7 bergalat 0.01115.</p>
  <h4>Batas Cakupan</h4><p>Latihan hanya membandingkan lima konvergen yang disediakan. Tidak ada klaim bahwa salah satunya merupakan hampiran terbaik di antara semua pecahan.</p>
  <h4>Keterkaitan</h4><p>Perbandingan ini menyatukan dua gagasan Bab 9: konvergen berhingga rasional dan galatnya dapat berlainan. Pembedaan tersebut menutup bab.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menyimpulkan pecahan dengan galat paling kecil menjadi bilangan sasaran itu sendiri. Hampiran terbaik dalam daftar tetap bukan identitas tepat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Tafsiran galat relatif</h2></summary>
<p><strong>Catatan:</strong> Bab ini menafsirkan galat relatif dan perbandingan ketepatan lintas besaran bilangan yang berbeda skala.</p>
  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Hardy & Wright (2008). Kasus akar lima belas memperlihatkan mengapa galat relatif perlu dibedakan dari selisih biasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menafsirkan galat sebuah konvergen terhadap nilai irasional yang dihampiri. Pembaca juga mengenali bahwa angka galat pada data contoh merupakan galat mutlak.</p>
  <h4>Poin bahasan</h4><p>Konvergen C0 sampai C4 berturut-turut ialah 3/1, 4/1, 27/7, 31/8, dan 213/55. Nilai galat yang dicantumkan turun dari 0,87298 menjadi 0,00026.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat mutlak adalah jarak antara nilai hampiran dan nilai sasaran. Galat relatif adalah galat mutlak yang dibagi nilai mutlak sasaran (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk x bukan nol dan hampiran p/q, galat relatif ialah |x−p/q|/|x|; dalam persen, kalikan hasilnya dengan 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk x=√15 dan C2=27/7, galat mutlaknya sekitar 0,01584, sedangkan galat relatifnya sekitar 0,00409 atau 0,409%.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan hanya menafsirkan ukuran galat pada konvergen yang disediakan. Pembentukan pecahan lanjut dan pembuktian batas umum tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Pembedaan ukuran galat ini menjadi dasar pemilihan kolom dalam tabel Bab 11. Nilai relatif memudahkan perbandingan sasaran dengan skala berbeda.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah menyebut 0,01584 sebagai galat relatif tanpa membaginya dengan √15. Akibatnya, ukuran kesalahan dilaporkan dengan nama yang keliru.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Niven, Zuckerman, & Montgomery (1991). Pemeriksaan √17 menekankan ketelitian angka yang ditampilkan, bukan sekadar banyaknya digit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji konsistensi galat yang dicetak dengan nilai sasaran dan konvergen. Pembaca dapat membedakan nol hasil pembulatan dari galat yang benar-benar nol.</p>
  <h4>Poin bahasan</h4><p>Daftar konvergen dimulai dari 4/1 dan 33/8, lalu berlanjut ke 268/65, 2177/528, dan 17684/4289. Galat tercetak 0,00000 pada dua konvergen terakhir tidak membuktikan bahwa galatnya nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Pembulatan desimal mengganti suatu bilangan dengan nilai berhingga digit yang berdekatan. Galat tak nol dapat tampil sebagai nol apabila ketelitiannya terlalu rendah (Niven, Zuckerman, &amp; Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika galat dibulatkan sampai lima tempat desimal, nilai yang tercetak 0,00000 menunjukkan besar galat kurang dari 0,000005, dengan asumsi pembulatan terdekat.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk √17 sekitar 4,123105626 dan C2=268/65 sekitar 4,123076923, selisihnya sekitar 0,000028703; angka itu dapat tercetak 0,00003.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan ini bergantung pada ketelitian nilai desimal sasaran dan aturan pembulatan. Ia tidak menetapkan ketepatan tak berhingga dari suatu konvergen.</p>
  <h4>Keterkaitan</h4><p>Aturan tampilan angka menjadi penting saat menyusun kolom galat pada Bab 11. Jumlah tempat desimal harus dicatat agar pembaca dapat menafsirkan nol tercetak.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah menyimpulkan 2177/528 sama dengan √17 karena galat yang ditampilkan nol. Tampilan tersebut hanya menyatakan bahwa galat berada di bawah resolusi cetak.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Khinchin (1997). Deret contoh √19 dipakai untuk merumuskan kesimpulan numerik yang sebanding dengan bukti yang tersedia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat merangkum perubahan galat antar-konvergen tanpa membuat klaim melampaui data. Pembaca menghubungkan galat kecil dengan mutu hampiran pada sasaran tertentu.</p>
  <h4>Poin bahasan</h4><p>Konvergen √19 yang dicatat ialah 4/1, 9/2, 13/3, 48/11, dan 61/14. Galat pada daftar menurun dari 0,35890 hingga 0,00176.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesimpulan numerik adalah pernyataan yang didukung oleh pengamatan terhitung pada data terbatas. Mutu hampiran dapat dinilai melalui galat dan biaya penyebut secara bersamaan (Khinchin, 1997).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio galat relatif untuk p/q terhadap x ialah |x−p/q|/|x|; untuk membandingkan dua calon, bandingkan rasio tersebut dan penyebutnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada √19, C3=48/11 memiliki galat tercatat 0,00474 dan C4=61/14 memiliki 0,00176; C4 lebih dekat, tetapi memakai penyebut 14 alih-alih 11.</p>
  <h4>Batas Cakupan</h4><p>Pengamatan lima konvergen tidak membuktikan pola untuk semua indeks atau semua bilangan irasional. Kesimpulan dibatasi pada contoh dan ketelitian yang dicantumkan.</p>
  <h4>Keterkaitan</h4><p>Perbandingan galat serta penyebut mengantar pembaca pada tabel terstruktur di bab berikutnya. Cara menyatakan batas kesimpulan juga mencegah generalisasi tergesa-gesa.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah menyebut konvergen terakhir sebagai pilihan terbaik tanpa menyebut ukuran biaya. Klaim itu mengabaikan bahwa penyebutnya lebih besar.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Rosen (2011). Pencatatan √21 dijadikan latihan menjaga keterlacakan hasil hitung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membuat rekaman konvergen yang memungkinkan pemeriksaan ulang. Pembaca menyertakan satuan ketelitian dan jenis galat yang dipakai.</p>
  <h4>Poin bahasan</h4><p>Untuk √21, deret yang diberikan memuat 4/1, 5/1, 9/2, 23/5, dan 32/7. Galat tercatat berturut-turut 0,58258; 0,41742; 0,08258; 0,01742; dan 0,01115.</p>
  <h4>Definisi &amp; notasi</h4><p>Rekaman numerik adalah susunan data beserta label yang menjelaskan asal dan makna setiap angka. Catatan yang dapat diaudit memuat sasaran, hampiran, galat, dan presisi (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap baris, catat x, p/q, e=|x−p/q|, dan r=e/|x|; tulis aturan pembulatan setelah nilai e dan r.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan √21 sekitar 4,582575695, C2=9/2 memberi e sekitar 0,082575695 dan r sekitar 0,01802; keduanya dapat dicatat terpisah.</p>
  <h4>Batas Cakupan</h4><p>Contoh ini mengolah data numerik hingga ketelitian desimal yang dinyatakan. Ia tidak membahas perangkat lunak atau pembuktian kesetaraan eksak.</p>
  <h4>Keterkaitan</h4><p>Format pencatatan menjadi bahan bagi kolom konvergen dan selisih pada Bab 11. Label galat mutlak dan relatif mencegah pencampuran data.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah mencatat angka galat tanpa menyebut apakah angka itu mutlak atau relatif. Pembaca berikutnya lalu tidak dapat mereproduksi interpretasinya.</p>
  </details>
  <details>
  <summary><h3>E. Latihan membandingkan hampiran</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Hardy & Wright (2008). Contoh √22 meminta pembaca menimbang kedekatan numerik, bukan hanya urutan indeks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membandingkan dua hampiran memakai galat relatif dan penyebut. Pembaca menyampaikan pilihan dengan alasan yang terukur.</p>
  <h4>Poin bahasan</h4><p>C2=14/3, C3=61/13, dan C4=136/29 memiliki galat tercatat 0,02375; 0,00189; dan 0,00076. Galat menurun, sementara penyebut bertambah dari 3 menjadi 29.</p>
  <h4>Definisi &amp; notasi</h4><p>Perbandingan hampiran adalah evaluasi beberapa calon terhadap sasaran dan kriteria yang sama. Kriteria dapat mencakup galat serta kerumitan penyebut (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap calon p/q, hitung r=|x−p/q|/|x|; calon dengan r lebih kecil lebih akurat relatif terhadap x.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk √22, C4=136/29 lebih dekat daripada C3=61/13 menurut galat yang diberikan, yaitu 0,00076 dibanding 0,00189.</p>
  <h4>Batas Cakupan</h4><p>Latihan ini hanya membandingkan calon yang tercantum dan tidak menetapkan pilihan optimal untuk tujuan praktis lain. Bobot biaya penyebut bergantung pada kebutuhan pengguna.</p>
  <h4>Keterkaitan</h4><p>Kriteria berpasangan ini mendukung pembacaan tabel galat di Bab 11. Ia juga memberi konteks bagi pembahasan kesalahan pemilihan pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah memilih pecahan dengan nilai pembilang terbesar sebagai hampiran terbaik. Besarnya pembilang sendiri tidak mengukur kedekatan terhadap √22.</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa sifat terbaik</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Niven, Zuckerman, & Montgomery (1991). √23 menjadi studi pemeriksaan klaim terbaik pada himpunan calon yang dibatasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menguji klaim mutu dengan menyebut kriteria dan ruang pembanding. Pembaca memahami bahwa peringkat numerik terbatas bukan bukti teorema umum.</p>
  <h4>Poin bahasan</h4><p>Untuk √23, konvergen 19/4 memiliki galat 0,04583, sedangkan 24/5 memiliki 0,00417 dan 211/44 memiliki 0,00038. Konvergen terakhir paling dekat di antara nilai yang disajikan.</p>
  <h4>Definisi &amp; notasi</h4><p>Terbaik relatif terhadap kriteria berarti tidak ada calon dalam himpunan pembanding yang mengungguli menurut kriteria itu. Pernyataan tersebut tidak otomatis berlaku di luar himpunan (Niven, Zuckerman, &amp; Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam himpunan H, p/q terbaik menurut galat relatif jika |x−p/q|/|x| paling kecil di antara semua calon dalam H.</p>
  <h4>Contoh &amp; latihan</h4><p>Di antara C0 sampai C4 untuk √23, C4=211/44 mempunyai galat tercatat paling kecil, yakni 0,00038.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan hanya meliputi lima konvergen pada data dan kriteria galat. Teorema umum tentang sifat terbaik dan batas aproksimasi berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Pernyataan bersyarat ini membantu menghindari klaim berlebihan saat tabel diperiksa pada Bab 11. Bab 12 meninjau kekeliruan serupa dalam penggunaan istilah terbaik.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah memperluas hasil lima baris menjadi klaim bahwa tidak ada pecahan lain yang lebih baik. Data tersebut tidak memeriksa semua pecahan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Tabel hampiran dan galat</h2></summary>
<p><strong>Catatan:</strong> Bab ini merancang format tabel hampiran terbaik dan galat terukur untuk verifikasi numerik bertahap.</p>
  <details>
  <summary><h3>A. Kolom konvergen</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Khinchin (1997). Tabel √17 memperagakan cara mengisolasi kolom nilai konvergen dari keterangan lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyusun kolom konvergen secara konsisten dan mengaitkan tiap nilai dengan indeksnya. Pembaca menjaga bentuk pecahan agar mudah diperiksa.</p>
  <h4>Poin bahasan</h4><p>Kolom untuk √17 memuat indeks 0 hingga 4 dengan nilai 4/1, 33/8, 268/65, 2177/528, dan 17684/4289. Setiap baris mewakili satu calon hampiran.</p>
  <h4>Definisi &amp; notasi</h4><p>Kolom konvergen adalah daftar nilai pecahan berurutan yang digunakan sebagai hampiran sasaran. Indeks menunjukkan posisi nilai dalam daftar, bukan tingkat ketelitian desimal (Khinchin, 1997).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tuliskan baris sebagai pasangan (n, Cn), dengan n indeks bilangan bulat tak negatif dan Cn pecahan yang diberikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada n=2, entri tabel √17 ialah C2=268/65, yang bernilai sekitar 4,12308.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini berfokus pada penataan kolom nilai, bukan algoritma untuk membentuk pecahan lanjut. Angka yang tersedia tidak memperluas daftar konvergen.</p>
  <h4>Keterkaitan</h4><p>Kolom ini menjadi acuan saat kolom selisih dibangun pada subbab berikutnya. Penomoran stabil memungkinkan galat dipasangkan dengan calon yang benar.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah menggeser indeks satu baris saat menyalin pecahan. Galat yang kemudian dicantumkan dapat cocok dengan konvergen yang berbeda.</p>
  </details>
  <details>
  <summary><h3>B. Kolom selisih</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Rosen (2011). Data √19 digunakan untuk memberi makna operasional pada kolom selisih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung selisih antara sasaran dan setiap konvergen. Pembaca membedakan selisih bertanda dari besarnya galat mutlak.</p>
  <h4>Poin bahasan</h4><p>Untuk √19, kolom nilai mencakup 4/1, 9/2, 13/3, 48/11, dan 61/14. Galat yang disediakan berturut-turut ialah 0,35890; 0,14110; 0,02557; 0,00474; dan 0,00176.</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih bertanda adalah sasaran dikurangi hampiran, sedangkan galat mutlak adalah nilai mutlak selisih tersebut. Keduanya menjawab pertanyaan berbeda (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk sasaran x dan konvergen Cn, dn=x−Cn dan en=|dn|; galat relatif rn=en/|x| jika x bukan nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada √19 dan C1=9/2, selisih bertanda √19−9/2 sekitar 0,14110, sehingga galat mutlaknya juga sekitar 0,14110.</p>
  <h4>Batas Cakupan</h4><p>Tabel menggunakan nilai sasaran numerik yang dibulatkan, sehingga hasil hitung tidak eksak pada tampilan. Tanda selisih harus ditafsirkan sesuai urutan pengurangan.</p>
  <h4>Keterkaitan</h4><p>Kolom selisih dapat ditempelkan di samping konvergen untuk menampakkan arah dan ukuran penyimpangan. Format ini menyiapkan pengisian contoh secara lengkap.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah menghapus tanda selisih sebelum memeriksa apakah hampiran berada di atas atau di bawah sasaran. Dengan demikian arah penyimpangan hilang.</p>
  </details>
  <details>
  <summary><h3>C. Contoh pengisian</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Hardy & Wright (2008). √21 menjadi latihan mengisi tabel dari nilai pecahan hingga evaluasi galat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melengkapi satu baris tabel dengan hampiran desimal, galat mutlak, dan galat relatif. Pembaca menyatakan presisi setiap hasil.</p>
  <h4>Poin bahasan</h4><p>Daftar √21 menyediakan C0=4/1, C1=5/1, C2=9/2, C3=23/5, dan C4=32/7. Galat yang diberikan tidak semuanya memiliki skala yang sama dengan galat relatif.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengisian tabel adalah pemasangan nilai turunan pada baris konvergen yang sesuai. Kelengkapan berarti tiap angka memiliki label dan aturan pembulatan (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk baris sasaran x, isi hampiran desimal p/q, lalu e=|x−p/q| dan r=e/|x|; jangan menukar kolom e dengan r.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan √21 sekitar 4,582575695, C3=23/5=4,6 menghasilkan e sekitar 0,017424305 dan r sekitar 0,003803.</p>
  <h4>Batas Cakupan</h4><p>Contoh pengisian mengandalkan nilai desimal akar yang diberikan sebagai acuan. Ketelitian tabel dibatasi oleh pembulatan nilai sasaran dan hasil bagi.</p>
  <h4>Keterkaitan</h4><p>Susunan ini mempertemukan data pecahan dan penilaian numerik dalam satu rekaman. Sesudah terisi, tabel dapat ditinjau untuk konsistensi.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah membagi galat dengan hampiran, padahal definisi relatif di sini menggunakan nilai sasaran. Pilihan penyebut yang salah mengubah hasil.</p>
  </details>
  <details>
  <summary><h3>D. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Niven, Zuckerman, & Montgomery (1991). Pemeriksaan tabel √22 menitikberatkan validasi aritmetika dan pembulatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengaudit entri tabel menggunakan hitung ulang dan taksiran kewajaran. Pembaca mendeteksi ketidaksesuaian antara pecahan, desimal, dan galat.</p>
  <h4>Poin bahasan</h4><p>Untuk √22, C2=14/3, C3=61/13, dan C4=136/29 memiliki galat tercatat 0,02375; 0,00189; dan 0,00076. Nilai konvergen dan galat harus dipasangkan pada indeks yang sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Audit tabel adalah pemeriksaan independen atas nilai dan label sebelum hasil dipakai. Pemeriksaan silang memakai representasi berbeda dari besaran yang sama (Niven, Zuckerman, &amp; Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa e=|x−p/q| dengan menghitung p dibagi q terlebih dahulu; lalu cocokkan e terhadap angka tercetak sesuai toleransi pembulatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk √22 sekitar 4,690415760, nilai 61/13 sekitar 4,692307692, sehingga galatnya sekitar 0,001891932 dan membulat menjadi 0,00189.</p>
  <h4>Batas Cakupan</h4><p>Audit desimal menguji kecocokan sampai presisi yang ditampilkan, bukan kesetaraan eksak. Metode ini tidak menggantikan pembuktian sifat umum.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan silang menambah keandalan tabel yang diisi pada subbab sebelumnya. Hasil audit memberi dasar bagi pembahasan kriteria terbaik.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah menganggap angka yang cocok setelah pembulatan pasti benar pada digit berikutnya. Kesepakatan terbatas tidak menjamin semua digit tersembunyi.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa sifat terbaik</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Khinchin (1997). Data √23 digunakan untuk menguji istilah terbaik dengan kriteria tabel yang eksplisit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menilai calon yang tercantum berdasarkan galat dan biaya penyebut. Pembaca membatasi simpulan pada ruang pembanding yang benar-benar diperiksa.</p>
  <h4>Poin bahasan</h4><p>Pada daftar √23, C3=24/5 memiliki galat 0,00417 dan C4=211/44 memiliki 0,00038. Penyebut C4 jauh lebih besar daripada penyebut C3.</p>
  <h4>Definisi &amp; notasi</h4><p>Sifat terbaik dalam tabel adalah peringkat terbaik di antara entri yang ditampilkan menurut ukuran yang dipilih. Kriteria gabungan dapat mempertimbangkan ketelitian dan ukuran penyebut (Khinchin, 1997).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan pasangan (r,q), dengan r=|x−p/q|/|x| dan q penyebut; r lebih kecil berarti lebih akurat, sedangkan q lebih kecil berarti penyebut lebih ringkas.</p>
  <h4>Contoh &amp; latihan</h4><p>C4 untuk √23 mengurangi galat tercatat dari 0,00417 pada C3 menjadi 0,00038, tetapi penyebut berubah dari 5 menjadi 44.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan terbatas pada konvergen yang disediakan dan tidak menguji seluruh pecahan berpenyebut tertentu. Teorema aproksimasi umum tidak menjadi bagian subbab.</p>
  <h4>Keterkaitan</h4><p>Kriteria ganda ini menjelaskan mengapa tabel perlu mencatat penyebut, bukan hanya galat. Perbedaan tujuan pemilihan akan dibahas melalui kesalahan umum.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah menyatakan C4 unggul dalam segala hal karena galatnya paling kecil. Pernyataan itu mengabaikan pertambahan penyebut.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan umum hampiran terbaik</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan kekeliruan umum seperti menyamakan sembarang pecahan dekat dengan konvergen terbaik jenis kedua.</p>
  <details>
  <summary><h3>A. Memakai pecahan dengan penyebut besar tanpa membandingkan</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Rosen (2011). Contoh √19 menyoroti kecenderungan menyamakan pecahan yang rumit dengan pecahan yang unggul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menolak pemilihan berdasarkan besar penyebut semata. Pembaca membandingkan ketelitian dengan kebutuhan representasi.</p>
  <h4>Poin bahasan</h4><p>C3=48/11 dan C4=61/14 pada daftar √19 memiliki galat 0,00474 dan 0,00176. C4 lebih dekat menurut data, tetapi perbandingan tetap perlu menyertakan biaya penyebut.</p>
  <h4>Definisi &amp; notasi</h4><p>Penyebut besar menunjukkan bentuk pecahan yang lebih rinci, bukan jaminan otomatis bahwa galatnya paling kecil. Kualitas hampiran dinilai terhadap sasaran dan kriteria (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Nilai calon dengan pasangan (|x−p/q|,q), atau gunakan galat relatif bersama q, agar ketelitian tidak terpisah dari kerumitan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk √19, 61/14 memiliki galat lebih kecil daripada 48/11, yakni 0,00176 dibanding 0,00474; data itu membenarkan pilihan hanya menurut kedekatan.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan ini mencakup dua calon yang tercantum dan tidak menyatakan mana yang paling sesuai untuk semua keperluan. Batas galat umum tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Memeriksa dua kriteria mencegah tabel dibaca sebagai perlombaan penyebut. Subbab berikutnya beralih ke kekeliruan dalam menghitung galat.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah memilih penyebut terbesar tanpa menghitung selisih terhadap √19. Strategi itu dapat mengutamakan kerumitan, bukan ketepatan.</p>
  </details>
  <details>
  <summary><h3>B. Salah menghitung galat mutlak</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Hardy & Wright (2008). Daftar √21 menjadi bahan mengenali kesalahan tanda dan pengurangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung galat mutlak secara konsisten dari nilai sasaran dan hampiran. Pembaca membedakan galat dari selisih bertanda.</p>
  <h4>Poin bahasan</h4><p>Untuk √21, C1=5/1 berada di atas sasaran, sedangkan C0=4/1 berada di bawahnya. Galat mutlak yang tercatat masing-masing 0,41742 dan 0,58258.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat mutlak adalah besar selisih tanpa memperhatikan arahnya. Selisih bertanda mempertahankan informasi apakah hampiran lebih besar atau lebih kecil daripada sasaran (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>e=|x−p/q|; tanda minus di dalam selisih tidak boleh membuat nilai e negatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena 5−√21 sekitar 0,41742, galat mutlak C1=5/1 ialah |√21−5| sekitar 0,41742, bukan −0,41742.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan menggunakan pendekatan desimal √21 sekitar 4,58258. Pembahasan tidak menguraikan galat pengukuran dari instrumen.</p>
  <h4>Keterkaitan</h4><p>Pemisahan tanda dan besar selisih mendukung kolom galat yang dibahas pada Bab 11. Pemahaman ini juga diperlukan saat membandingkan galat relatif.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah melaporkan selisih negatif sebagai galat mutlak. Tanda arah tidak boleh dipertahankan setelah operasi nilai mutlak.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan irasional dari beberapa suku</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Niven, Zuckerman, & Montgomery (1991). Contoh √22 mengingatkan bahwa daftar pendek adalah data komputasi, bukan bukti sifat bilangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memisahkan pengamatan numerik dari pembuktian irasionalitas. Pembaca menghindari kesimpulan logis yang tidak didukung jumlah suku terbatas.</p>
  <h4>Poin bahasan</h4><p>Lima konvergen √22 yang diberikan berakhir pada 136/29 dengan galat tercatat 0,00076. Ketelitian daftar itu sendiri tidak membuktikan bahwa sasaran irasional.</p>
  <h4>Definisi &amp; notasi</h4><p>Irasionalitas adalah sifat bilangan yang tidak dapat dinyatakan sebagai hasil bagi dua bilangan bulat dengan penyebut bukan nol. Banyak angka desimal atau hampiran pecahan saja bukan bukti sifat tersebut (Niven, Zuckerman, &amp; Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari data C0 sampai C4 dan galat positif, simpulkan hanya bahwa kelima pecahan berbeda dari √22 pada ketelitian yang dihitung; jangan menyimpulkan status bilangan tanpa argumen tambahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Nilai 136/29 sekitar 4,68966 dekat dengan √22 sekitar 4,69042, tetapi kedekatan itu hanya menunjukkan mutu hampiran, bukan irasionalitas.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menolak klaim dari sampel numerik dan tidak menyajikan pembuktian irasionalitas atau teorema batas. Fokusnya adalah disiplin menyatakan kesimpulan.</p>
  <h4>Keterkaitan</h4><p>Pembedaan bukti dan pengamatan melengkapi pemeriksaan tabel pada bab sebelumnya. Perbaikan cara bernalar menjadi pokok subbab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah menganggap galat kecil atau desimal panjang sebagai bukti bahwa √22 irasional. Klaim semacam itu memerlukan alasan matematis yang tidak disediakan oleh tabel.</p>
  </details>
  <details>
  <summary><h3>D. Cara memperbaiki</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Khinchin (1997). Kasus √23 dipakai untuk merancang pemeriksaan yang transparan dan dapat diulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memperbaiki klaim tentang hampiran dengan menyatakan ukuran, presisi, dan ruang pembanding. Pembaca membuat simpulan yang dapat diperiksa pembaca lain.</p>
  <h4>Poin bahasan</h4><p>Untuk √23, galat C2=19/4, C3=24/5, dan C4=211/44 tercatat 0,04583; 0,00417; dan 0,00038. Urutan tersebut mendukung perbandingan khusus pada daftar yang ada.</p>
  <h4>Definisi &amp; notasi</h4><p>Prosedur koreksi adalah rangkaian pemeriksaan yang mengganti klaim kabur dengan pernyataan terukur. Unsurnya mencakup definisi galat, presisi, dan batas data (Khinchin, 1997).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung r=|x−p/q|/|x|, catat pembulatan, lalu nyatakan bahwa calon terpilih meminimalkan r hanya di antara calon yang dibandingkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan kriteria galat tercatat, C4=211/44 lebih dekat daripada C3=24/5 untuk √23, sebab 0,00038 kurang dari 0,00417.</p>
  <h4>Batas Cakupan</h4><p>Prosedur ini memperbaiki pelaporan dan perbandingan pada data terhingga. Ia tidak membuktikan keunggulan terhadap semua pecahan yang mungkin.</p>
  <h4>Keterkaitan</h4><p>Pernyataan bersyarat menjawab kelemahan simpulan pada dua subbab sebelumnya. Pencatatan hasil pada bagian selanjutnya mempertahankan bukti hitungnya.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah memakai kata terbaik tanpa menyebut ukuran atau himpunan calon. Perbaikannya adalah membatasi klaim pada kriteria yang dinyatakan.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Rosen (2011). √26 memberikan latihan pencatatan angka kecil tanpa menghapus ketidakpastian pembulatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat melaporkan galat kecil dengan digit bermakna dan label yang tepat. Pembaca menghindari kesan bahwa nol tercetak berarti nilai eksak nol.</p>
  <h4>Poin bahasan</h4><p>Data √26 mencantumkan C0=5/1, C1=51/10, C2=515/101, C3=5201/1020, dan C4=52525/10301. Galat tercetak turun hingga 0,00000 pada dua entri terakhir.</p>
  <h4>Definisi &amp; notasi</h4><p>Catatan hasil yang memadai menyebut sasaran, pecahan, jenis galat, dan ketelitian pembulatan. Nol tampilan dapat menandai nilai di bawah resolusi pencetakan (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika galat ditampilkan sampai lima tempat desimal dengan pembulatan terdekat, catat 0,00000 sebagai galat kurang dari 0,000005, bukan sebagai kesamaan nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk √26 sekitar 5,099019514, C1=51/10=5,1 memiliki galat sekitar 0,000980486, yang membulat menjadi 0,00098.</p>
  <h4>Batas Cakupan</h4><p>Contoh memakai acuan desimal terbatas dan tidak menentukan digit galat yang tak berhingga. Nilai di bawah ambang tampilan memerlukan presisi tambahan untuk diperinci.</p>
  <h4>Keterkaitan</h4><p>Pencatatan terukur menutup pembahasan kesalahan pelaporan dan menguatkan praktik tabel pada Bab 11. Label presisi menjaga interpretasi galat kecil tetap jujur.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah menulis galat nol untuk C3 atau C4 karena tampilan yang diberikan menunjukkan 0,00000. Bentuk itu mengubah pembulatan menjadi klaim eksak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan memeriksa sifat terbaik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan latihan terarah memeriksa syarat sifat terbaik bagi pecahan rasional berpenyebut kecil hingga sedang.</p>
  <details>
  <summary><h3>A. Soal akar dua</h3></summary>
  <p><strong>Catatan:</strong> Latihan ini menguji ketelitian membaca konvergen √21; landasan bacaan: Hardy & Wright (2008).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menilai apakah pecahan berturut-turut memberi galat yang makin kecil. Fokusnya pemeriksaan numerik, bukan pembuktian teorema umum.</p>
  <h4>Poin bahasan</h4><p>Bandingkan 4/1, 5/1, 9/2, 23/5, dan 32/7 dengan √21. Catat bahwa galat mutlaknya berturut-turut 0,58258; 0,41742; 0,08258; 0,01742; dan 0,01115.</p>
  <h4>Definisi &amp; notasi</h4><p>Konvergen ke-n ialah pecahan yang diperoleh dari pemotongan ke-n pecahan lanjut. Galat mutlak mengukur jarak antara nilai pecahan dan bilangan sasaran (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk sasaran x dan pecahan p/q, hitung e = |x − p/q|. Sifat terbaik diperiksa dengan membandingkan e terhadap pecahan lain yang penyebutnya tidak lebih besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena √21 ≈ 4,58258, konvergen 9/2 = 4,5 memiliki galat sekitar 0,08258, lebih kecil daripada galat 5/1 yang sekitar 0,41742.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan angka desimal hanya mendukung kesimpulan pada ketelitian yang digunakan. Bukti sifat terbaik untuk semua penyebut tidak dibahas di sini.</p>
  <h4>Keterkaitan</h4><p>Hasil perbandingan menjadi bekal untuk latihan galat pada Bab 14. Pembaca dapat menerapkan cara yang sama pada akar bilangan lain.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan nilai pecahan yang lebih dekat dengan pembuktian bahwa ia terbaik pada setiap batas penyebut. Jangan pula membulatkan terlalu awal sehingga urutan galat berubah.</p>
  </details>
  <details>
  <summary><h3>B. Soal akar lima</h3></summary>
  <p><strong>Catatan:</strong> Rangkaian konvergen √22 dipakai untuk melatih pembacaan perubahan galat; rujukan: Niven, Zuckerman, & Montgomery (1991).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menguji peningkatan mutu hampiran ketika penyebut bertambah. Pengamatan diarahkan pada pecahan 14/3 dan 61/13.</p>
  <h4>Poin bahasan</h4><p>Deret yang diberikan ialah 4/1, 5/1, 14/3, 61/13, dan 136/29. Galatnya sekitar 0,69042; 0,30958; 0,02375; 0,00189; dan 0,00076.</p>
  <h4>Definisi &amp; notasi</h4><p>Ukuran penyebut adalah bilangan positif di bawah garis pecahan setelah pecahan disederhanakan. Perbandingan berbatas penyebut menilai galat di antara calon dengan ukuran itu (Niven, Zuckerman, &amp; Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Nilai calon p/q melalui e = |√22 − p/q|, lalu susun pasangan (q,e). Pasangan yang relevan untuk pemeriksaan ialah (3, 0,02375) dan (13, 0,00189).</p>
  <h4>Contoh &amp; latihan</h4><p>Pecahan 14/3 ≈ 4,66667 berjarak sekitar 0,02375 dari √22 ≈ 4,69042. Pecahan 61/13 ≈ 4,69231 memperkecil jarak menjadi sekitar 0,00189.</p>
  <h4>Batas Cakupan</h4><p>Daftar berhenti pada lima konvergen dan tidak menyelidiki semua pecahan dengan penyebut tertentu. Nilai galat dibulatkan hingga lima angka desimal.</p>
  <h4>Keterkaitan</h4><p>Pasangan penyebut dan galat ini memperkenalkan cara menyajikan bukti numerik secara ringkas. Latihan berikutnya memperluas perbandingan ke contoh campuran.</p>
  <h4>Kesalahan umum</h4><p>Hindari membandingkan pembilang saja; pembilang besar tidak otomatis berarti hampiran lebih baik. Pastikan pecahan yang dibandingkan memiliki skala nilai yang sesuai dengan √22.</p>
  </details>
  <details>
  <summary><h3>C. Soal campuran</h3></summary>
  <p><strong>Catatan:</strong> Contoh √23 menggabungkan penaksiran, pembagian, dan pemeriksaan galat; bahan acuan: Khinchin (1997).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghubungkan nilai rasional dengan jaraknya dari sasaran irasional. Perhatian khusus diberikan pada konvergen 24/5.</p>
  <h4>Poin bahasan</h4><p>Konvergen yang dicatat adalah 4/1, 5/1, 19/4, 24/5, dan 211/44. Galat yang menyertainya berturut-turut 0,79583; 0,20417; 0,04583; 0,00417; dan 0,00038.</p>
  <h4>Definisi &amp; notasi</h4><p>Hampiran rasional adalah bilangan berbentuk p/q dengan p dan q bilangan bulat serta q tidak nol. Dalam latihan ini, kualitas hampiran diukur memakai galat mutlak (Khinchin, 1997).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan √23 ≈ 4,79583, galat 24/5 diperoleh dari |4,79583 − 4,8| ≈ 0,00417. Perkiraan ini mengikuti ketelitian desimal yang ditampilkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Nilai 19/4 = 4,75 berselisih sekitar 0,04583 dari √23, sedangkan 24/5 = 4,8 berselisih sekitar 0,00417. Jadi, pada pasangan ini pecahan kedua lebih dekat.</p>
  <h4>Batas Cakupan</h4><p>Contoh ini tidak menguraikan prosedur pembentukan pecahan lanjut. Kesimpulan numerik dibatasi oleh pembulatan nilai √23.</p>
  <h4>Keterkaitan</h4><p>Latihan ini menyiapkan pembaca untuk membedakan urutan konvergen dari besar galatnya. Pembahasan sesudahnya memeriksa data yang galatnya sangat kecil.</p>
  <h4>Kesalahan umum</h4><p>Jangan menafsirkan 0,00417 sebagai selisih bertanda; itu adalah besar jarak. Kesalahan lain ialah menuliskan 24/5 sebagai pecahan yang tepat sama dengan √23.</p>
  </details>
  <details>
  <summary><h3>D. Pembahasan</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan memakai √26 untuk menelaah ketelitian angka kecil; rujukan: Rosen (2011).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengenali dampak pembulatan ketika galat mendekati nol pada tampilan desimal. Sasaran utamanya adalah membaca pecahan secara akurat.</p>
  <h4>Poin bahasan</h4><p>Data konvergen yang dicantumkan ialah 5/1, 51/10, 515/101, 5201/1020, dan 52525/10301. Nilai √26 sekitar 5,09902, sehingga galat dua konvergen terakhir yang ditampilkan sebagai 0,00000 hanya berarti pembulatan lima desimal.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat tercetak nol terjadi ketika pembulatan menghapus digit yang tersisa, bukan ketika nilai rasional sama dengan bilangan irasional. Ketelitian laporan harus dibedakan dari ketepatan matematis (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan e = |√26 − p/q| sebelum pembulatan akhir. Untuk 515/101, galatnya sekitar 0,0000096, sehingga pembulatan lima desimal menjadi 0,00001.</p>
  <h4>Contoh &amp; latihan</h4><p>Pecahan 51/10 = 5,1 berselisih sekitar 0,00098 dari √26 ≈ 5,09902. Pecahan 515/101 ≈ 5,09901 memiliki galat sekitar 0,0000096.</p>
  <h4>Batas Cakupan</h4><p>Nilai deret parsial yang disertakan tidak memeriksa seluruh penyebut. Penulisan koefisien CF=[5; 10, 10, 10, 10, 10] tidak selaras dengan konvergen 515/101; data pecahan tersebut bersesuaian dengan awal [5; 10, 1, 10].</p>
  <h4>Keterkaitan</h4><p>Catatan ketelitian ini berguna saat membandingkan hasil komputasi dengan tabel. Pembaca perlu mempertahankan digit ekstra sebelum menyusun kesimpulan.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyebut galat 0,00000 sebagai nol persis. Jangan pula menerima koefisien pecahan lanjut dan daftar konvergennya sekaligus tanpa memeriksa konsistensi.</p>
  </details>
  <details>
  <summary><h3>E. Latihan membandingkan hampiran</h3></summary>
  <p><strong>Catatan:</strong> √29 menjadi bahan untuk memilih hampiran berdasarkan kedekatan, dengan acuan Hardy & Wright (2008).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membandingkan kualitas beberapa pecahan tanpa mencampuradukkan nilai dan galatnya. Latihan menekankan bahwa peningkatan tidak selalu sama besar.</p>
  <h4>Poin bahasan</h4><p>Urutan yang diberikan ialah 5/1, 11/2, 16/3, 27/5, dan 70/13. Galat masing-masing sekitar 0,38516; 0,11484; 0,05183; 0,01484; dan 0,00055.</p>
  <h4>Definisi &amp; notasi</h4><p>Perbandingan hampiran adalah penilaian dua atau lebih pecahan terhadap satu sasaran yang sama. Agar adil, semua galat dihitung menggunakan definisi dan ketelitian yang seragam (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap kandidat p/q, hitung e = |√29 − p/q|, kemudian pilih e yang paling kecil di antara kandidat. Selisih nilai galat memberi ukuran peningkatan antarkandidat.</p>
  <h4>Contoh &amp; latihan</h4><p>√29 ≈ 5,38516, sedangkan 70/13 ≈ 5,38462, sehingga galatnya sekitar 0,00055. Ini lebih kecil daripada galat 27/5 yang sekitar 0,01484.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan terbatas pada lima pecahan yang tercantum. Tidak dibuat klaim tentang semua pecahan dengan penyebut sampai 13.</p>
  <h4>Keterkaitan</h4><p>Keterampilan memilih berdasarkan galat langsung mendukung pembahasan sifat terbaik. Bab berikutnya dapat memakai hasil ini sebagai dasar pertanyaan pemeriksaan.</p>
  <h4>Kesalahan umum</h4><p>Jangan memilih 27/5 hanya karena penyebutnya sederhana tanpa mempertimbangkan toleransi yang diminta. Jangan mengurangkan nilai tanpa mengambil nilai mutlak.</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa sifat terbaik</h3></summary>
  <p><strong>Catatan:</strong> Pemeriksaan √31 menautkan konvergen dan batas penyebut; rujukan: Niven, Zuckerman, & Montgomery (1991).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca merumuskan dugaan sifat terbaik dari data yang tersedia. Perbedaan antara bukti dan pengamatan menjadi perhatian utama.</p>
  <h4>Poin bahasan</h4><p>Daftar yang diperiksa adalah 5/1, 6/1, 11/2, 39/7, dan 206/37. Galatnya sekitar 0,56776; 0,43224; 0,06776; 0,00366; dan 0,00020.</p>
  <h4>Definisi &amp; notasi</h4><p>Sifat terbaik relatif terhadap batas penyebut berarti tidak ada kandidat yang diizinkan dengan galat lebih kecil. Istilah ini memerlukan penentuan batas secara eksplisit (Niven, Zuckerman, &amp; Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menguji batas Q, bandingkan |√31 − p/q| bagi setiap pecahan tereduksi dengan q paling besar Q. Daftar konvergen saja belum menyelesaikan pemeriksaan terhadap semua kandidat.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kandidat yang dicantumkan, 39/7 ≈ 5,57143 memiliki galat sekitar 0,00366 terhadap √31 ≈ 5,56776. Konvergen 206/37 memperkecilnya menjadi sekitar 0,00020.</p>
  <h4>Batas Cakupan</h4><p>Latihan hanya menyimpulkan perbandingan dalam daftar yang tersedia. Pembuktian menyeluruh bagi seluruh penyebut tidak termasuk cakupan.</p>
  <h4>Keterkaitan</h4><p>Gagasan batas penyebut memberi bahasa yang tepat untuk membahas kualitas hampiran pada bab selanjutnya. Contoh ini juga memperlihatkan manfaat pecahan berpenyebut lebih besar.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyatakan sifat terbaik universal hanya dari lima baris data. Jangan pula mengabaikan syarat pecahan tereduksi saat membuat daftar pembanding.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan membandingkan galat</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih pembandingan galat absolut, galat relatif, dan produk q|qα - p| antar dua konvergen.</p>
  <details>
  <summary><h3>A. Soal dua hampiran</h3></summary>
  <p><strong>Catatan:</strong> Dua kandidat untuk √22 membuka latihan perbandingan galat secara langsung; rujukan: Khinchin (1997).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menyatakan secara kuantitatif kandidat mana yang lebih dekat. Pusat perhatian ialah selisih mutu antara 5/1 dan 14/3.</p>
  <h4>Poin bahasan</h4><p>Nilai sasaran sekitar 4,69042; galat 5/1 sekitar 0,30958 dan galat 14/3 sekitar 0,02375. Maka kandidat kedua memiliki galat lebih kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat mutlak suatu hampiran adalah jarak tak negatif dari sasaran. Dua galat dapat dibandingkan langsung jika dihitung terhadap bilangan yang sama (Khinchin, 1997).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan e₁ = |√22 − 5| dan e₂ = |√22 − 14/3|. Dari data, e₁ − e₂ ≈ 0,28583.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena 14/3 ≈ 4,66667, jaraknya dari √22 ≈ 4,69042 adalah sekitar 0,02375. Jarak 5 dari sasaran sekitar 0,30958.</p>
  <h4>Batas Cakupan</h4><p>Hanya dua hampiran terpilih yang dibandingkan, bukan semua anggota deret. Angka bersifat pendekatan desimal.</p>
  <h4>Keterkaitan</h4><p>Selisih galat dapat membantu menjelaskan seberapa besar peningkatan, bukan sekadar menentukan pemenang. Pola tersebut dikembangkan pada soal tiga hampiran.</p>
  <h4>Kesalahan umum</h4><p>Jangan membandingkan 0,30958 dengan nilai 14/3; bandingkan dengan galat kandidat yang lain. Pastikan kedua jarak memakai sasaran √22 yang sama.</p>
  </details>
  <details>
  <summary><h3>B. Soal tiga hampiran</h3></summary>
  <p><strong>Catatan:</strong> Tiga konvergen √23 dipakai untuk menyusun urutan mutu; rujukan: Rosen (2011).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengurutkan beberapa galat dari paling besar hingga paling kecil. Latihan juga mengembangkan kebiasaan mencantumkan nilai sasaran.</p>
  <h4>Poin bahasan</h4><p>Galat 5/1, 19/4, dan 24/5 berturut-turut sekitar 0,20417; 0,04583; dan 0,00417. Dengan demikian urutan kedekatan meningkat dari 5/1 ke 19/4 lalu 24/5.</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan galat menyusun hampiran berdasarkan jaraknya terhadap sasaran, bukan berdasarkan besar pecahan. Galat paling kecil menandakan kandidat paling dekat dalam kelompok tersebut (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung e(p/q) = |√23 − p/q| untuk setiap calon, lalu urutkan nilai e. Selisih antara galat 19/4 dan 24/5 kira-kira 0,04166.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 24/5 = 4,8 dan √23 ≈ 4,79583, diperoleh galat sekitar 0,00417. Nilai 19/4 = 4,75 berselisih sekitar 0,04583.</p>
  <h4>Batas Cakupan</h4><p>Latihan hanya meminta pengurutan tiga kandidat, bukan perhitungan pecahan lanjut. Pembulatan dapat menyebabkan digit terakhir sedikit berbeda.</p>
  <h4>Keterkaitan</h4><p>Membuat urutan galat mempersiapkan pembaca menghadapi kandidat campuran dengan tingkat ketelitian beragam. Penyajian tabel dapat memudahkan audit hitungan.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyusun urutan berdasarkan penyebut yang paling besar. Jangan menghilangkan nilai mutlak sehingga galat negatif tampak seolah lebih baik.</p>
  </details>
  <details>
  <summary><h3>C. Soal campuran</h3></summary>
  <p><strong>Catatan:</strong> Kasus √26 menguji pencatatan presisi dalam galat yang sangat kecil; bacaan: Hardy & Wright (2008).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membedakan ketelitian hitung dari ketelitian laporan. Perbandingan menyoroti perubahan antara 51/10 dan 515/101.</p>
  <h4>Poin bahasan</h4><p>Galat 51/10 sekitar 0,00098, sedangkan galat 515/101 sekitar 0,0000096. Angka galat yang lebih kecil memerlukan lebih banyak digit untuk terlihat jelas.</p>
  <h4>Definisi &amp; notasi</h4><p>Presisi numerik merujuk pada banyaknya digit yang dipertahankan dalam perhitungan. Pembulatan adalah penyederhanaan tampilan dan tidak mengubah nilai sebenarnya (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan e = |√26 − p/q| dan tahan digit penjaga sebelum pembulatan. Untuk membandingkan dua galat, pertahankan ketelitian yang sama pada keduanya.</p>
  <h4>Contoh &amp; latihan</h4><p>√26 ≈ 5,0990195, sementara 515/101 ≈ 5,0990099, maka e sekitar 0,0000096. Pada lima angka desimal, nilai itu tampil sebagai 0,00001.</p>
  <h4>Batas Cakupan</h4><p>Tidak dibahas analisis galat komputasi atau metode numerik untuk akar kuadrat. Data koefisien CF yang tercantum tidak cocok dengan deret konvergen; awal yang konsisten ialah [5; 10, 1, 10].</p>
  <h4>Keterkaitan</h4><p>Perhatian pada presisi diperlukan saat mengerjakan soal pembahasan dan menyimpulkan urutan hampiran. Koreksi konsistensi data mencegah kesimpulan salah.</p>
  <h4>Kesalahan umum</h4><p>Jangan menghapus digit perantara sebelum selisih dihitung. Menyalin galat 0,00000 sebagai nilai eksak adalah kekeliruan pelaporan.</p>
  </details>
  <details>
  <summary><h3>D. Pembahasan</h3></summary>
  <p><strong>Catatan:</strong> Contoh √29 memperlihatkan cara menafsirkan jarak tanpa kehilangan konteks; acuan: Niven, Zuckerman, & Montgomery (1991).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menjelaskan alasan kuantitatif suatu konvergen lebih baik daripada pendahulunya. Perhatian diarahkan pada penurunan galat 27/5 ke 70/13.</p>
  <h4>Poin bahasan</h4><p>Galat 27/5 sekitar 0,01484, sedangkan galat 70/13 sekitar 0,00055. Penurunan itu menunjukkan peningkatan kedekatan pada kandidat yang ditampilkan.</p>
  <h4>Definisi &amp; notasi</h4><p>Penurunan galat adalah selisih positif antara galat lama dan galat baru ketika galat baru lebih kecil. Ukuran ini menyatakan perubahan mutu secara absolut (Niven, Zuckerman, &amp; Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan e_lama = 0,01484 dan e_baru = 0,00055, penurunannya sekitar e_lama − e_baru = 0,01429. Semua angka tetap perkiraan.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena √29 ≈ 5,38516 dan 70/13 ≈ 5,38462, galat konvergen tersebut sekitar 0,00055. Nilai 27/5 = 5,4 memiliki jarak yang jauh lebih besar.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan ini mengandalkan angka yang tersedia dan tidak menetapkan batas terbaik universal. Pembulatan tiap galat membatasi ketelitian selisih.</p>
  <h4>Keterkaitan</h4><p>Penyajian perubahan galat dapat dipakai untuk mengulas hasil latihan lain. Berikutnya, pemeriksaan diarahkan kembali pada makna sifat terbaik.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyebut penurunan 0,01429 sebagai galat konvergen terakhir. Bedakan galat suatu pecahan dari selisih dua galat.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa sifat terbaik</h3></summary>
  <p><strong>Catatan:</strong> Pecahan untuk √31 menjadi uji kehati-hatian saat menghubungkan galat dan klaim terbaik; rujukan: Khinchin (1997).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membedakan bukti perbandingan terbatas dari klaim menyeluruh. Contoh memakai 11/2 dan 39/7.</p>
  <h4>Poin bahasan</h4><p>Galat 11/2 sekitar 0,06776 dan galat 39/7 sekitar 0,00366. Data ini mendukung bahwa 39/7 lebih dekat di antara dua kandidat tersebut.</p>
  <h4>Definisi &amp; notasi</h4><p>Klaim terbaik harus menyebut himpunan pembanding dan ukuran yang dipakai. Untuk hampiran rasional, batas penyebut merupakan salah satu syarat yang perlu dinyatakan (Khinchin, 1997).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada kumpulan kandidat S, pecahan r disebut terbaik dalam S jika e(r) paling kecil di antara seluruh e(s) untuk s dalam S. Di sini e(p/q) = |√31 − p/q|.</p>
  <h4>Contoh &amp; latihan</h4><p>√31 ≈ 5,56776; nilai 39/7 ≈ 5,57143 berjarak sekitar 0,00366, sedangkan 11/2 = 5,5 berjarak sekitar 0,06776.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan tersebut hanya mencakup dua pecahan. Tidak ada pemeriksaan terhadap setiap pecahan dengan penyebut paling besar tujuh.</p>
  <h4>Keterkaitan</h4><p>Penjelasan himpunan pembanding membuat istilah terbaik lebih cermat. Pembaca dapat memakai batas yang dinyatakan saat merangkum hasil bab.</p>
  <h4>Kesalahan umum</h4><p>Jangan mengubah kesimpulan di antara dua calon menjadi klaim untuk semua calon. Jangan lupa menyebut apakah penyebut dibatasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Soal cerita mendekati panjang irasional</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan konsep hampiran rasional terbaik pada estimasi panjang irasional dalam konteks pengukuran praktis.</p>
  <details>
  <summary><h3>A. Membaca data</h3></summary>
  <p><strong>Catatan:</strong> Soal cerita dibuka dengan menerjemahkan ukuran panjang berbasis √23; rujukan: Rosen (2011).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengenali besaran sasaran dan satuan sebelum memilih hampiran. Data numerik diperlakukan sebagai informasi yang perlu ditafsirkan.</p>
  <h4>Poin bahasan</h4><p>Misalkan panjang diagonal suatu bidang dinyatakan sebagai √23 meter. Nilai acuannya sekitar 4,79583 meter, sementara konvergen yang dicatat mencakup 19/4 dan 24/5.</p>
  <h4>Definisi &amp; notasi</h4><p>Panjang irasional adalah ukuran panjang yang tidak dapat dinyatakan tepat sebagai rasio dua bilangan bulat. Hampiran rasional menyatakan nilai praktis beserta galatnya (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika panjang sasaran L = √23 meter dan laporan memakai r meter, galat panjang ialah |L − r| meter. Satuan harus sama pada kedua suku.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk laporan 24/5 meter, panjangnya 4,8 meter dan galatnya sekitar |4,79583 − 4,8| = 0,00417 meter.</p>
  <h4>Batas Cakupan</h4><p>Contoh menganggap model panjang tepat sebesar √23 meter dan mengabaikan ketidakpastian pengukuran. Tidak dibahas konversi satuan.</p>
  <h4>Keterkaitan</h4><p>Membaca besaran terlebih dahulu memungkinkan pemilihan toleransi yang masuk akal. Langkah berikutnya menentukan konvergen yang memenuhi kebutuhan.</p>
  <h4>Kesalahan umum</h4><p>Jangan menulis angka galat tanpa satuan saat konteksnya panjang. Jangan mengira nilai desimal √23 merupakan hasil pengukuran lapangan.</p>
  </details>
  <details>
  <summary><h3>B. Memilih konvergen</h3></summary>
  <p><strong>Catatan:</strong> Pemilihan hampiran untuk √26 menghubungkan ketelitian dengan kebutuhan penggunaan; acuan: Hardy & Wright (2008).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memilih pecahan yang memenuhi toleransi yang ditentukan. Perhatian diarahkan pada pilihan antara 5 dan 51/10.</p>
  <h4>Poin bahasan</h4><p>Untuk √26 ≈ 5,09902, galat 5/1 sekitar 0,09902, sedangkan galat 51/10 sekitar 0,00098. Pecahan kedua sesuai bila toleransi lebih besar dari 0,00098 dan tidak melebihi 0,09902.</p>
  <h4>Definisi &amp; notasi</h4><p>Toleransi adalah galat maksimum yang dapat diterima dalam suatu penerapan. Konvergen layak dipilih jika galatnya tidak melampaui toleransi tersebut (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih p/q yang memenuhi |√26 − p/q| paling besar sebesar toleransi τ. Untuk 51/10, gunakan galat sekitar 0,00098 sebagai pembanding terhadap τ.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika panjang yang dibutuhkan adalah 5,1 meter dengan toleransi 0,001 meter, 51/10 memiliki galat sekitar 0,00098 meter dan memenuhi syarat tersebut.</p>
  <h4>Batas Cakupan</h4><p>Toleransi contoh bersifat ilustratif, bukan standar teknik. Pembulatan galat membuat keputusan dekat ambang perlu digit tambahan.</p>
  <h4>Keterkaitan</h4><p>Pilihan berdasarkan toleransi menjadi landasan untuk menulis simpulan yang bertanggung jawab. Penggunaan nyata juga perlu mempertimbangkan ketelitian alat ukur.</p>
  <h4>Kesalahan umum</h4><p>Jangan memilih konvergen paling panjang secara otomatis ketika toleransi sudah terpenuhi. Jangan membandingkan galat dengan toleransi yang satuannya berbeda.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Simpulan dari model √29 merangkum pilihan hampiran dan keterbatasannya; rujukan: Niven, Zuckerman, & Montgomery (1991).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menulis keputusan numerik yang menyebut nilai, galat, serta alasan pemilihannya. Simpulan harus mengikuti data, bukan melebih-lebihkannya.</p>
  <h4>Poin bahasan</h4><p>Di antara kandidat yang diberikan, 70/13 memiliki galat sekitar 0,00055 terhadap √29. Angka itu lebih kecil daripada galat 27/5 sebesar 0,01484.</p>
  <h4>Definisi &amp; notasi</h4><p>Simpulan numerik adalah pernyataan yang mengaitkan hasil hitung dengan pertanyaan awal. Simpulan yang baik menyebut ruang lingkup kandidat yang dibandingkan (Niven, Zuckerman, &amp; Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis keputusan dengan pasangan nilai dan galat: r = p/q serta e = |√29 − r|. Jika menilai kelayakan, bandingkan e dengan toleransi τ yang dinyatakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Simpulan yang tepat: untuk kandidat pada daftar, 70/13 ≈ 5,38462 meter memberi galat sekitar 0,00055 meter terhadap √29 meter.</p>
  <h4>Batas Cakupan</h4><p>Pernyataan tidak berlaku di luar daftar kandidat tanpa pemeriksaan tambahan. Satuan meter hanya berlaku jika panjang soal memang menggunakan meter.</p>
  <h4>Keterkaitan</h4><p>Simpulan tertulis menutup proses membaca, memilih, dan memeriksa. Tahap akhir berikutnya adalah mencatat hasil agar dapat ditinjau ulang.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyatakan 70/13 tepat sama dengan √29. Hindari menyebutnya pilihan terbaik tanpa membatasi klaim pada kandidat yang tersedia.</p>
  </details>
  <details>
  <summary><h3>D. Memeriksa</h3></summary>
  <p><strong>Catatan:</strong> Pemeriksaan √31 menempatkan hasil hitung dalam konteks kewajaran; bacaan pendukung: Khinchin (1997).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memeriksa hitungan galat dan kesesuaian unit sebelum menyajikan jawaban. Uji ini mencakup pecahan 39/7.</p>
  <h4>Poin bahasan</h4><p>Nilai √31 sekitar 5,56776, sedangkan 39/7 sekitar 5,57143. Selisih keduanya sekitar 0,00366, sesuai galat yang tercantum setelah pembulatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan hasil adalah penilaian ulang terhadap operasi dan makna angka. Pemeriksaan kewajaran memastikan nilai hampiran berada dekat sasaran yang dimaksud (Khinchin, 1997).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan nilai desimal untuk pemeriksaan: |5,56776 − 39/7| ≈ 0,00367 berdasarkan angka yang dibulatkan. Nilai dengan digit lebih banyak memberi galat sekitar 0,00366.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena 39/7 ≈ 5,5714286, pembulatan nilai sasaran dan pecahan memberi selisih sekitar 0,00367; perbedaan digit terakhir wajar akibat pembulatan.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan desimal ini bukan pembuktian eksak. Hasil selisih bergantung pada jumlah digit yang dipakai untuk √31.</p>
  <h4>Keterkaitan</h4><p>Kebiasaan memeriksa angka mengurangi kesalahan salin sebelum hasil dicatat. Ketelitian tersebut melengkapi pemilihan konvergen pada soal cerita.</p>
  <h4>Kesalahan umum</h4><p>Jangan menganggap selisih 0,00367 bertentangan dengan 0,00366 tanpa memeriksa digit penjaga. Jangan pula membandingkan nilai yang dibulatkan terlalu dini.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Contoh √2 menutup bab dengan catatan hasil yang mudah ditelusuri; rujukan: Rosen (2011).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menyusun catatan berisi sasaran, konvergen, galat, dan keputusan. Format pencatatan harus memungkinkan orang lain memeriksa pilihan.</p>
  <h4>Poin bahasan</h4><p>Untuk √2, konvergen 1/1, 3/2, 7/5, 17/12, dan 41/29 memiliki galat sekitar 0,41421; 0,08579; 0,01421; 0,00245; dan 0,00042.</p>
  <h4>Definisi &amp; notasi</h4><p>Catatan hasil adalah ringkasan terstruktur atas data dan keputusan perhitungan. Catatan yang dapat ditelusuri menyebut pendekatan nilai sasaran serta ketelitian angka (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rekam setiap baris sebagai p/q, nilai desimal, dan e = |√2 − p/q|. Untuk 41/29, galat yang dilaporkan sekitar 0,00042.</p>
  <h4>Contoh &amp; latihan</h4><p>Catatan ringkas dapat berbunyi: sasaran √2 ≈ 1,41421; pilihan 41/29 ≈ 1,41379; galat sekitar 0,00042.</p>
  <h4>Batas Cakupan</h4><p>Format ini tidak menentukan konvergen mana yang wajib dipakai dalam semua penerapan. Banyaknya digit laporan harus disesuaikan dengan kebutuhan.</p>
  <h4>Keterkaitan</h4><p>Catatan yang rapi memudahkan perbandingan ulang dan komunikasi hasil. Rangkaian bab ini menghubungkan pemeriksaan sifat, galat, dan pemakaian hampiran.</p>
  <h4>Kesalahan umum</h4><p>Jangan mencatat pecahan tanpa menyertakan sasaran yang didekati. Jangan mencampur jumlah digit desimal berbeda tanpa menandai pembulatan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Menaksir galat terkecil</h2></summary>
<p><strong>Catatan:</strong> Bab ini menaksir galat terkecil yang dapat dicapai ketika penyebut dibatasi sampai ambang Q tertentu.</p>
  <details>
  <summary><h3>A. Contoh pembanding</h3></summary>
  <p><strong>Catatan:</strong> Hardy & Wright (2008) menjadi rujukan untuk membandingkan galat konvergen secara numerik. Sudut pandangnya adalah perbandingan langsung, bukan pembuktian sifat umum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih hampiran yang galatnya lebih kecil dari beberapa konvergen yang tersedia.</p>
  <h4>Poin bahasan</h4><p>Untuk √26, bandingkan C0 = 5/1 dengan C1 = 51/10 dan C2 = 515/101. Galat yang diberikan turun dari 0,09902 menjadi 0,00098 lalu 0,00001.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat mutlak suatu hampiran p/q terhadap x adalah nilai mutlak dari x dikurangi p/q. Konvergen terbaik dalam perbandingan ini berarti anggota daftar dengan galat paling kecil pada batas indeks yang ditentukan (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung E(p/q) = |x − p/q|, lalu pilih nilai E yang paling kecil; untuk √26, urutan yang dicatat ialah E(C0) = 0,09902, E(C1) = 0,00098, dan E(C2) = 0,00001.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada √26, C3 = 5201/1020 dan C4 = 52525/10301 sama-sama tercatat dengan galat 0,00000 setelah pembulatan lima desimal. Nilai itu tidak berarti galat sebenarnya nol.</p>
  <h4>Batas Cakupan</h4><p>Pembandingan terbatas pada C0 sampai C4 dan ketelitian desimal yang dicantumkan. Tidak dibahas pembentukan pecahan lanjut atau jaminan terbaik untuk semua penyebut.</p>
  <h4>Keterkaitan</h4><p>Hasil perbandingan menyiapkan pemeriksaan kewajaran pada subbab berikutnya. Catatan pembulatan diperlukan agar urutan galat kecil tidak disalahartikan.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menyimpulkan C3 dan C4 tepat sama dengan √26 karena galat tercetak nol. Periksa nilai sebelum pembulatan atau nyatakan ketelitian yang digunakan.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa kewajaran</h3></summary>
  <p><strong>Catatan:</strong> Niven, Zuckerman, & Montgomery (1991) menjadi rujukan bergantian untuk kebiasaan memeriksa hasil hitung. Sudut pandangnya adalah validasi angka sebelum menarik kesimpulan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendeteksi hasil hampiran yang tidak selaras dengan nilai sasaran dan urutan galat.</p>
  <h4>Poin bahasan</h4><p>Untuk √29, nilainya berada di antara 5 dan 6, sehingga 5/1 merupakan taksiran awal yang masuk akal. Daftar galat C0 sampai C4 menurun dari 0,38516 menjadi 0,00055.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan kewajaran adalah pengecekan kasar terhadap posisi dan skala suatu hasil sebelum dipakai lebih lanjut. Pemeriksaan ini tidak menggantikan evaluasi galat (Niven, Zuckerman, &amp; Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk bilangan positif, bila n kuadrat kurang dari x dan x kurang dari (n + 1) kuadrat, maka n kurang dari √x dan √x kurang dari n + 1; karena 25 kurang dari 29 dan 29 kurang dari 36, √29 berada di antara 5 dan 6.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada √29, C1 = 11/2 = 5,5 dan galatnya 0,11484, sedangkan C4 = 70/13 dengan galat 0,00055. Keduanya sesuai dengan rentang kasar 5 sampai 6, tetapi C4 lebih dekat.</p>
  <h4>Batas Cakupan</h4><p>Pengecekan rentang bilangan bulat hanya memberi kendali kasar, bukan nilai galat yang presisi. Kajian ini memakai data konvergen yang tersedia tanpa menurunkan pecahan lanjut.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan rentang melengkapi perbandingan galat pada subbab A. Sesudah lolos pemeriksaan, data dapat diringkas menjadi kesimpulan yang terukur.</p>
  <h4>Kesalahan umum</h4><p>Jangan menganggap pecahan yang berada di antara 5 dan 6 otomatis merupakan hampiran terbaik. Kekeliruan lain ialah menyamakan pemeriksaan rentang dengan pembuktian bahwa galatnya paling kecil.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Khinchin (1997) digunakan sebagai rujukan untuk menempatkan kesimpulan numerik dalam konteks hampiran rasional. Sudut pandangnya adalah merangkum bukti hitung tanpa memperluasnya menjadi teorema.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan konvergen mana yang paling akurat dalam daftar dan menyebutkan dasar pemilihannya.</p>
  <h4>Poin bahasan</h4><p>Untuk √31, galat C2 = 11/2 adalah 0,06776, C3 = 39/7 adalah 0,00366, dan C4 = 206/37 adalah 0,00020. Di antara ketiganya, C4 memiliki galat paling kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesimpulan numerik ialah pernyataan yang mengikuti perbandingan data dalam cakupan yang dinyatakan. Kesimpulan itu tidak serta-merta berlaku bagi semua pecahan rasional (Khinchin, 1997).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika E(Ci) = |√31 − Ci| untuk indeks i yang ditinjau, pilih indeks j dengan E(Cj) paling kecil; dari data C0 sampai C4, pilihan tersebut ialah j = 4.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk √31, C0 = 5/1 memiliki galat 0,56776, sedangkan C4 = 206/37 memiliki galat 0,00020. Maka C4 adalah pilihan paling akurat di antara lima konvergen yang dicatat.</p>
  <h4>Batas Cakupan</h4><p>Pernyataan paling akurat hanya berlaku untuk daftar C0 sampai C4 dan angka galat yang diberikan. Tidak dibuktikan bahwa tidak ada pecahan lain dengan penyebut berbeda yang lebih baik.</p>
  <h4>Keterkaitan</h4><p>Penyimpulan mengubah tabel perbandingan menjadi pernyataan ringkas. Subbab D kemudian menekankan cara menyimpan dasar kesimpulan agar dapat diperiksa ulang.</p>
  <h4>Kesalahan umum</h4><p>Hindari menulis bahwa C4 adalah hampiran terbaik tanpa menyebut batas daftar. Pernyataan yang terlalu luas melampaui data yang diperiksa.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Rosen (2011) menjadi rujukan untuk penyajian hasil matematis yang tertib dan dapat ditelusuri. Sudut pandangnya adalah dokumentasi, bukan penambahan metode aproksimasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun catatan yang menghubungkan sasaran, pecahan, dan galat secara konsisten.</p>
  <h4>Poin bahasan</h4><p>Untuk √2, catat pasangan konvergen dan galatnya dalam urutan indeks yang sama. Contohnya, C2 = 7/5 memiliki galat 0,01421 dan C4 = 41/29 memiliki galat 0,00042.</p>
  <h4>Definisi &amp; notasi</h4><p>Catatan hasil adalah rekaman terstruktur yang memuat objek yang dihampiri, pecahan pembanding, dan ukuran galat. Ketelitian angka harus dicantumkan agar pembaca memahami pembulatan (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan baris berformat Ci, pi/qi, E(Ci), dengan E(Ci) = |√2 − pi/qi|; untuk C3, rekam 17/12 dan 0,00245.</p>
  <h4>Contoh &amp; latihan</h4><p>Urutan catatan √2 memuat C0 = 1/1 dengan galat 0,41421, C1 = 3/2 dengan 0,08579, serta C4 = 41/29 dengan 0,00042. Label indeks mencegah tertukarnya nilai pembilang dan penyebut.</p>
  <h4>Batas Cakupan</h4><p>Format ini hanya mencakup tabel ringkas sampai C4 serta galat yang dibulatkan lima angka di belakang koma. Tidak mencakup kode komputasi atau analisis galat pembulatan mesin.</p>
  <h4>Keterkaitan</h4><p>Dokumentasi yang konsisten menyediakan bahan untuk latihan membandingkan hampiran pada subbab E. Format yang sama juga memudahkan pembaca mengaudit kesimpulan.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan pencatatan yang umum ialah menulis galat tanpa menyebut konvergen terkait atau jumlah desimal pembulatan. Jangan menyamakan angka galat tercatat dengan nilai eksak.</p>
  </details>
  <details>
  <summary><h3>E. Latihan membandingkan hampiran</h3></summary>
  <p><strong>Catatan:</strong> Hardy & Wright (2008) menjadi rujukan untuk pengayaan perbandingan rasional. Sudut pandangnya latihan memilih berdasarkan bukti angka, bukan menghafal urutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan dua hampiran dan menjelaskan pilihan menggunakan selisih terhadap sasaran.</p>
  <h4>Poin bahasan</h4><p>Pada √3, C2 = 5/3 bergalat 0,06538, sedangkan C3 = 7/4 bergalat 0,01795. Karena 0,01795 lebih kecil dari 0,06538, C3 lebih dekat.</p>
  <h4>Definisi &amp; notasi</h4><p>Perbandingan hampiran adalah penilaian relatif atas dua atau lebih pecahan terhadap bilangan sasaran yang sama. Dasar perbandingannya harus menggunakan ukuran galat yang seragam (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk dua pecahan r dan s, bandingkan |√3 − r| dengan |√3 − s|; yang memiliki nilai mutlak selisih paling kecil merupakan pilihan yang lebih dekat.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam daftar √3, C1 = 2/1 bergalat 0,26795 dan C4 = 19/11 bergalat 0,00478. Maka C4 lebih dekat daripada C1 berdasarkan galat yang dicantumkan.</p>
  <h4>Batas Cakupan</h4><p>Latihan terbatas pada pembandingan anggota daftar untuk √3, bukan pencarian pecahan baru. Nilai galat yang ditampilkan telah dibulatkan.</p>
  <h4>Keterkaitan</h4><p>Latihan ini menggunakan format pencatatan dari subbab D dan menyiapkan pemeriksaan sifat terbaik pada subbab F. Pemilihan selalu merujuk pada sasaran yang sama.</p>
  <h4>Kesalahan umum</h4><p>Jangan membandingkan pembilang atau penyebut saja untuk menentukan kedekatan. Pecahan dengan penyebut lebih besar belum tentu memiliki galat lebih kecil.</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa sifat terbaik</h3></summary>
  <p><strong>Catatan:</strong> Niven, Zuckerman, & Montgomery (1991) menjadi rujukan untuk membedakan pengamatan numerik dari klaim matematis. Sudut pandangnya adalah pemeriksaan dalam daftar terhingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji secara terbatas apakah konvergen yang tercatat memiliki galat paling kecil di antara anggota daftar.</p>
  <h4>Poin bahasan</h4><p>Untuk √5, galat C1 = 9/4 adalah 0,01393 dan galat C2 = 38/17 adalah 0,00077. Nilai C4 = 682/305 tercatat 0,00000 setelah pembulatan lima desimal.</p>
  <h4>Definisi &amp; notasi</h4><p>Sifat terbaik dalam pemeriksaan ini berarti galat paling kecil di antara konvergen yang secara eksplisit dibandingkan. Maknanya tidak mencakup semua pecahan dengan penyebut tertentu (Niven, Zuckerman, &amp; Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bentuk himpunan galat E = {E(C0), E(C1), E(C2), E(C3), E(C4)} dengan E(Ci) = |√5 − Ci|, lalu tentukan anggota dengan nilai paling kecil tanpa menganggap pembulatan nol sebagai nol eksak.</p>
  <h4>Contoh &amp; latihan</h4><p>Daftar √5 menunjukkan penurunan dari galat C0 = 0,23607 ke C2 = 0,00077 dan C3 = 0,00004. Catatan C4 = 0,00000 menunjukkan batas ketelitian tampilan, bukan kesamaan tepat dengan √5.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan hanya mencakup lima konvergen dan ketelitian yang dicantumkan. Teorema sifat terbaik untuk semua penyebut tidak dibuktikan di sini.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menutup rangkaian perbandingan dengan membedakan hasil tabel dan klaim universal. Pembedaan tersebut diperlukan sebelum pembahasan konvergen terbaik pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan utama ialah menyebut sifat universal berdasarkan lima baris data saja. Pembulatan galat menjadi 0,00000 juga bukan bukti galat sebenarnya nol.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Konvergen terbaik dan Dirichlet</h2></summary>
<p><strong>Catatan:</strong> Bab ini meninjau titik temu sifat konvergen terbaik dengan jaminan keberadaan hampiran pada Teorema Dirichlet tanpa mengambil alih pembuktiannya.</p>
  <details>
  <summary><h3>A. Contoh pembanding</h3></summary>
  <p><strong>Catatan:</strong> Khinchin (1997) menjadi rujukan untuk mengamati konvergen melalui galat. Sudut pandangnya ialah menilai kandidat berdasarkan penyebut yang muncul dalam daftar, tanpa mengulang pembentukan pecahan lanjut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali kandidat yang lebih dekat pada sasaran dan membedakan pengamatan itu dari klaim teorema.</p>
  <h4>Poin bahasan</h4><p>Pada √29, C3 = 27/5 bergalat 0,01484, sedangkan C4 = 70/13 bergalat 0,00055. Perbandingan tersebut mengutamakan C4 dalam pasangan itu.</p>
  <h4>Definisi &amp; notasi</h4><p>Konvergen adalah pecahan rasional yang tercantum sebagai pendekatan berurutan dalam data pecahan lanjut. Perbandingan terbaik di sini berlaku di dalam daftar yang diberikan (Khinchin, 1997).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk kandidat Ci dan Cj, nilai E(Ci) = |√29 − Ci| serta E(Cj) = |√29 − Cj|; kandidat dengan nilai E lebih kecil lebih dekat pada √29.</p>
  <h4>Contoh &amp; latihan</h4><p>Data √29 memuat C0 = 5/1 dengan galat 0,38516 dan C2 = 16/3 dengan galat 0,05183. C2 lebih dekat daripada C0 menurut angka tersebut.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan hanya menafsirkan konvergen C0 sampai C4 yang disediakan. Teorema Dirichlet dan prinsip sangkar tidak dibuktikan atau dijabarkan.</p>
  <h4>Keterkaitan</h4><p>Perbandingan memberi bahan bagi pemeriksaan hasil pada subbab B. Fokusnya tetap pada mutu numerik, bukan algoritma pembentuk pecahan.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan setiap konvergen mengalahkan semua pecahan berpenyebut sebanding hanya dari tabel √29. Data ini menunjukkan perbandingan terbatas.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Rosen (2011) menjadi rujukan untuk memeriksa konsistensi argumen kuantitatif. Sudut pandangnya menguji kecocokan antara klaim dan bukti angka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa bahwa kesimpulan tentang √31 sesuai dengan galat yang benar-benar tercatat.</p>
  <h4>Poin bahasan</h4><p>C4 = 206/37 memiliki galat 0,00020, lebih kecil dari galat C3 = 39/7 sebesar 0,00366. Selisih ketelitian ini mendukung pilihan C4 dalam daftar.</p>
  <h4>Definisi &amp; notasi</h4><p>Memeriksa hasil berarti mencocokkan klaim, nilai galat, dan ruang lingkup perbandingan. Langkah ini membantu menghindari generalisasi tanpa dukungan (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji klaim C4 lebih dekat daripada C3 dengan memeriksa 0,00020 kurang dari 0,00366; angka yang dibandingkan harus merujuk pada sasaran √31 yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk √31, C0 = 5/1 bergalat 0,56776, sedangkan C2 = 11/2 bergalat 0,06776. Maka klaim bahwa C2 lebih dekat daripada C0 cocok dengan data.</p>
  <h4>Batas Cakupan</h4><p>Verifikasi dilakukan hanya pada nilai yang tersedia dan pembulatan lima desimal. Tidak dilakukan pembuktian optimalitas terhadap semua pecahan rasional.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan menegaskan dasar pemilihan sebelum pembaca merumuskan simpulan pada subbab C. Ketelitian penyebutan cakupan menjadi bagian dari hasil.</p>
  <h4>Kesalahan umum</h4><p>Hindari menyebut hasil terbukti secara umum ketika yang dilakukan hanya membandingkan dua galat. Kesimpulan yang tepat harus menyebut pasangan atau daftar yang diuji.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Hardy & Wright (2008) menjadi rujukan untuk merangkum pola pendekatan rasional. Sudut pandangnya berupa simpulan empiris dari konvergen yang tercatat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuat pernyataan akhir tentang kualitas konvergen √2 dengan alasan kuantitatif yang memadai.</p>
  <h4>Poin bahasan</h4><p>Pada √2, C3 = 17/12 bergalat 0,00245 dan C4 = 41/29 bergalat 0,00042. Berdasarkan tabel, C4 lebih dekat di antara kedua kandidat itu.</p>
  <h4>Definisi &amp; notasi</h4><p>Simpulan berbatas adalah pernyataan yang menyebutkan hasil hanya untuk data yang telah diuji. Batas itu membedakannya dari pernyataan universal (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari data C0 sampai C4, pilih indeks k yang meminimalkan E(Ck) = |√2 − Ck|; galat yang tercatat untuk C4 ialah 0,00042.</p>
  <h4>Contoh &amp; latihan</h4><p>C0 = 1/1 memiliki galat 0,41421, sedangkan C2 = 7/5 memiliki galat 0,01421. Penurunan tersebut menunjukkan C2 lebih dekat daripada C0.</p>
  <h4>Batas Cakupan</h4><p>Simpulan berlaku bagi lima konvergen yang diberikan untuk √2. Kajian ini tidak menyatakan hasil teorema Dirichlet atau batas aproksimasi umum.</p>
  <h4>Keterkaitan</h4><p>Simpulan menyatukan perbandingan pada subbab A dan pemeriksaan pada subbab B. Subbab D mengalihkan perhatian dari argumen ke pelaporan hasil.</p>
  <h4>Kesalahan umum</h4><p>Jangan menulis bahwa galat selalu turun pada setiap langkah untuk semua bilangan irasional berdasarkan satu contoh. Data √2 hanya mendukung simpulan dalam kasus tersebut.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Niven, Zuckerman, & Montgomery (1991) menjadi rujukan untuk penyajian hasil hitung yang dapat diperiksa. Sudut pandangnya adalah keterlacakan informasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melaporkan urutan konvergen √3 beserta galatnya tanpa mengaburkan ketelitian.</p>
  <h4>Poin bahasan</h4><p>Untuk √3, C0 = 1/1 memiliki galat 0,73205 dan C3 = 7/4 memiliki galat 0,01795. Pelaporan yang baik mempertahankan indeks, pecahan, dan satuan ketelitian desimal.</p>
  <h4>Definisi &amp; notasi</h4><p>Laporan hasil aproksimasi adalah uraian ringkas yang menyebut sasaran, kandidat, galat, serta batas pembulatan. Susunan konsisten memungkinkan orang lain menelusuri pilihan (Niven, Zuckerman, &amp; Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat L(Ci) = (indeks i, pembilang pi, penyebut qi, galat Ei), dengan Ei = |√3 − pi/qi|; misalnya L(C2) memuat 5, 3, dan 0,06538.</p>
  <h4>Contoh &amp; latihan</h4><p>C4 = 19/11 pada tabel √3 memiliki galat 0,00478, sedangkan C1 = 2/1 memiliki galat 0,26795. Laporan dapat menyatakan C4 lebih dekat di antara kedua pilihan itu.</p>
  <h4>Batas Cakupan</h4><p>Format pelaporan dibatasi pada data √3 sampai C4 dan galat lima desimal. Tidak meliputi visualisasi grafik atau ketidakpastian perangkat hitung.</p>
  <h4>Keterkaitan</h4><p>Pencatatan membuat hasil pembandingan dapat diaudit dan menjadi landasan pemeriksaan sifat terbaik pada subbab E. Pembulatan harus dibaca bersama keterangannya.</p>
  <h4>Kesalahan umum</h4><p>Jangan menghilangkan indeks saat menyalin pecahan, sebab pembaca dapat keliru mengaitkan galat dengan kandidat. Jangan pula menyajikan angka desimal seolah-olah eksak.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa sifat terbaik</h3></summary>
  <p><strong>Catatan:</strong> Khinchin (1997) menjadi rujukan untuk membahas kualitas pendekatan rasional secara hati-hati. Sudut pandangnya membatasi pemeriksaan pada konvergen yang ditampilkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji kandidat √5 dengan membandingkan galatnya terhadap anggota lain dalam tabel.</p>
  <h4>Poin bahasan</h4><p>Galat C1 = 9/4 ialah 0,01393, sementara galat C3 = 161/72 ialah 0,00004. Tabel mendukung C3 sebagai kandidat lebih dekat dalam pasangan tersebut.</p>
  <h4>Definisi &amp; notasi</h4><p>Sifat terbaik teramati berarti kandidat memiliki galat paling kecil dalam kumpulan terbatas yang diperiksa. Istilah itu tidak dengan sendirinya membuktikan optimalitas menyeluruh (Khinchin, 1997).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun nilai Ei = |√5 − Ci| untuk i dari 0 sampai 4, kemudian bandingkan; untuk C2 dan C3, 0,00077 lebih besar dari 0,00004.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tabel √5, C0 = 2/1 bergalat 0,23607 dan C2 = 38/17 bergalat 0,00077. Karena galat C2 lebih kecil, C2 lebih dekat daripada C0.</p>
  <h4>Batas Cakupan</h4><p>Pengujian berhenti pada C4 dan menggunakan galat yang dibulatkan sebagaimana tercantum. Tidak dibahas teorema umum tentang semua penyebut.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan menyatukan pencatatan pada subbab D dengan gagasan kualitas konvergen. Bab berikutnya memakai keterampilan serupa untuk membaca tabel kasus.</p>
  <h4>Kesalahan umum</h4><p>Angka C3 sebesar 0,00004 tidak membuktikan C3 terbaik di antara semua pecahan rasional. Sebutkan bahwa klaim hanya berlaku dalam daftar yang diuji.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus tabel kualitas hampiran akar tujuh</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan kajian kasus tabel kualitas hampiran akar tujuh [2; 1, 1, 1, 4, ...] hingga konvergen kedelapan.</p>
  <details>
  <summary><h3>A. Membaca data</h3></summary>
  <p><strong>Catatan:</strong> Rosen (2011) menjadi rujukan untuk membaca tabel secara terstruktur. Sudut pandangnya menempatkan label, pecahan, dan galat sebagai kolom yang saling terkait.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menafsirkan tabel √31 tanpa tertukar antara indeks konvergen dan nilai galat.</p>
  <h4>Poin bahasan</h4><p>Baris C2 pada data √31 menunjukkan 11/2 dengan galat 0,06776, sedangkan baris C4 menunjukkan 206/37 dengan galat 0,00020. Angka galat yang lebih kecil menunjukkan kedekatan yang lebih baik pada tabel.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel kualitas hampiran menyajikan pasangan rasional dan ukuran galat terhadap sasaran yang sama. Indeks menandai posisi entri, bukan nilai galat (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Baca setiap baris sebagai Ci = pi/qi dengan Ei = |√31 − pi/qi|; untuk i = 3, pecahannya 39/7 dan Ei = 0,00366.</p>
  <h4>Contoh &amp; latihan</h4><p>C0 = 5/1 memiliki galat 0,56776, sementara C1 = 6/1 bergalat 0,43224. Perbedaan itu memperlihatkan bahwa entri berikutnya lebih dekat dalam dua baris yang dibandingkan.</p>
  <h4>Batas Cakupan</h4><p>Pembacaan dibatasi pada tabel C0 sampai C4 dan pembulatan lima desimal. Judul kasus akar tujuh tidak mengubah data contoh √31 menjadi data √7.</p>
  <h4>Keterkaitan</h4><p>Keterampilan membaca baris diperlukan sebelum menghitung atau menafsirkan pola pada subbab B. Penegasan sasaran mencegah pencampuran tabel.</p>
  <h4>Kesalahan umum</h4><p>Jangan menganggap notasi C4 sebagai angka galat atau mengabaikan penyebut pecahan. Kesalahan baca kolom dapat membalik penilaian.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung</h3></summary>
  <p><strong>Catatan:</strong> Hardy & Wright (2008) menjadi rujukan untuk pengukuran selisih antara bilangan irasional dan rasional. Sudut pandangnya adalah pelaksanaan hitung pada satu tabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung galat sederhana dari sasaran dan pecahan yang diketahui.</p>
  <h4>Poin bahasan</h4><p>Untuk √2, pendekatan desimal √2 sekitar 1,41421 memungkinkan pemeriksaan C1 = 3/2. Selisih mutlaknya sekitar 0,08579, sesuai dengan data.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat mutlak mengukur jarak numerik antara sasaran dan hampiran tanpa mempertimbangkan arah selisih. Besarnya selalu tidak negatif (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>E(p/q) = |x − p/q|; pada C2 untuk √2, E(7/5) sekitar |1,41421 − 1,4| = 0,01421.</p>
  <h4>Contoh &amp; latihan</h4><p>C3 = 17/12 pada tabel √2 bernilai sekitar 1,41667. Selisihnya terhadap 1,41421 sekitar 0,00246, sedangkan tabel mencantumkan 0,00245 akibat nilai akar dan pembulatan yang lebih teliti.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan desimal ini hanya ilustrasi sampai beberapa angka di belakang koma, sehingga selisih manual dapat berbeda pada digit terakhir. Tidak dilakukan analisis galat numerik mendalam.</p>
  <h4>Keterkaitan</h4><p>Penghitungan menjelaskan asal ukuran yang dibaca pada subbab A. Sesudah angka dipahami, pola perbandingan dapat dirumuskan secara lisan.</p>
  <h4>Kesalahan umum</h4><p>Jangan mengurangkan tanpa nilai mutlak, karena tanda negatif bukan ukuran besar galat. Perbedaan digit terakhir dapat muncul jika nilai √2 dibulatkan lebih awal.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Niven, Zuckerman, & Montgomery (1991) menjadi rujukan untuk membedakan pola contoh dari pernyataan umum. Sudut pandangnya adalah simpulan yang sebanding dengan bukti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan pola kualitas yang tampak pada data √3 secara cermat.</p>
  <h4>Poin bahasan</h4><p>Dalam tabel √3, galat C0 sebesar 0,73205 dan C4 sebesar 0,00478. Maka C4 lebih dekat daripada C0 dalam daftar yang tersedia.</p>
  <h4>Definisi &amp; notasi</h4><p>Simpulan tabel adalah pernyataan yang merangkum hubungan antarangka pada data tertentu. Cakupannya tetap mengikuti sasaran dan baris yang dianalisis (Niven, Zuckerman, &amp; Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika Ei = |√3 − Ci|, maka perbandingan C0 dan C4 memberi E4 = 0,00478 kurang dari E0 = 0,73205.</p>
  <h4>Contoh &amp; latihan</h4><p>C2 = 5/3 bergalat 0,06538, sedangkan C3 = 7/4 bergalat 0,01795. Data mendukung pernyataan bahwa C3 lebih dekat daripada C2.</p>
  <h4>Batas Cakupan</h4><p>Simpulan tidak menetapkan aturan untuk semua bilangan irasional dan hanya merujuk pada konvergen √3 yang disajikan. Nilai berasal dari galat yang dibulatkan.</p>
  <h4>Keterkaitan</h4><p>Pernyataan ringkas ini dapat dipakai dalam laporan subbab D. Kualitas simpulan bergantung pada ketepatan pembacaan dan hitungan sebelumnya.</p>
  <h4>Kesalahan umum</h4><p>Jangan mengubah pengamatan pada √3 menjadi hukum bahwa setiap indeks lebih tinggi selalu lebih baik. Nyatakan hanya perbandingan yang memang didukung tabel.</p>
  </details>
  <details>
  <summary><h3>D. Menyusun laporan</h3></summary>
  <p><strong>Catatan:</strong> Khinchin (1997) menjadi rujukan bergantian untuk konteks hampiran bilangan irasional. Sudut pandangnya menyusun hasil sebagai laporan kasus dengan batas yang terang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis laporan singkat untuk kualitas konvergen √5 dengan data dan ketelitian yang sesuai.</p>
  <h4>Poin bahasan</h4><p>Laporan √5 dapat menonjolkan perubahan galat dari 0,23607 pada C0 menjadi 0,00077 pada C2. Cantumkan pecahan yang bersesuaian agar perubahan itu dapat diperiksa.</p>
  <h4>Definisi &amp; notasi</h4><p>Laporan kasus adalah ringkasan terarah yang menyebut sasaran, hasil utama, bukti angka, dan batas penafsiran. Penyusunannya bukan pengganti pembuktian umum (Khinchin, 1997).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun pernyataan dengan pola data sasaran, kandidat p/q, galat |x − p/q|, lalu simpulan berbatas; untuk C3 √5, cantumkan 161/72 dan 0,00004.</p>
  <h4>Contoh &amp; latihan</h4><p>Laporan dapat menyatakan bahwa pada data √5, C4 = 682/305 tercatat bergalat 0,00000 setelah pembulatan lima desimal. Tambahkan keterangan bahwa nilai galat sebenarnya tidak dinyatakan nol.</p>
  <h4>Batas Cakupan</h4><p>Laporan dibatasi pada tabel √5 dari C0 sampai C4 dan tidak menambahkan nilai konvergen yang tidak tersedia. Pembulatan harus dinyatakan secara eksplisit.</p>
  <h4>Keterkaitan</h4><p>Penyusunan laporan memakai pembacaan, hitungan, dan simpulan dari subbab sebelumnya. Subbab E beralih ke pencatatan hasil untuk sasaran lain.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan pelaporan ialah menghapus keterangan pembulatan atau menulis kesimpulan universal dari satu kasus. Pertahankan angka dan ruang lingkup secara bersamaan.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Rosen (2011) menjadi rujukan untuk dokumentasi matematis yang jelas. Sudut pandangnya ialah merekam hasil √6 agar dapat dibandingkan tanpa menata ulang data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyimpan pasangan konvergen √6 dan galatnya dalam urutan yang mudah ditelusuri.</p>
  <h4>Poin bahasan</h4><p>Untuk √6, C1 = 5/2 bergalat 0,05051, sedangkan C4 = 218/89 bergalat 0,00005. Catatan indeks menjaga agar angka tersebut tidak terlepas dari pecahannya.</p>
  <h4>Definisi &amp; notasi</h4><p>Rekaman hasil adalah susunan data yang mempertahankan identitas sasaran, urutan konvergen, pecahan, dan galat. Keterangan pembulatan melengkapi rekaman tersebut (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat rekaman Ri = (Ci, pi/qi, Ei), dengan Ei = |√6 − pi/qi|; entri C3 memuat 49/20 dan galat 0,00051.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada √6, C0 = 2/1 tercatat bergalat 0,44949 dan C2 = 22/9 bergalat 0,00505. Menaruh keduanya pada baris terpisah membuat perubahan kualitas mudah ditinjau.</p>
  <h4>Batas Cakupan</h4><p>Pencatatan mencakup C0 sampai C4 dan angka yang dibulatkan sebagaimana diberikan. Tidak dibahas pembuatan tabel otomatis atau estimasi ketelitian perangkat.</p>
  <h4>Keterkaitan</h4><p>Rekaman ini memperluas latihan pelaporan dari √5 ke √6 tanpa mengubah ukuran galat. Kumpulan catatan yang tertib memudahkan perbandingan antarkasus.</p>
  <h4>Kesalahan umum</h4><p>Jangan menulis 0,00005 tanpa menautkannya pada 218/89 dan √6. Kelalaian menyebut sasaran dapat membuat data tampak berlaku untuk akar yang lain.</p>
  </details>
</details>

<h2>Daftar Pustaka</h2>
<ol>
  <li>Hardy, G. H., &amp; Wright, E. M. (2008). <em>An Introduction to the Theory of Numbers</em> (6th ed., D. R. Heath-Brown &amp; J. Silverman, Eds.). Oxford University Press. ISBN 978-0-19-921986-5.</li>
  <li>Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991). <em>An Introduction to the Theory of Numbers</em> (5th ed.). John Wiley &amp; Sons. ISBN 978-0-471-62546-9.</li>
  <li>Khinchin, A. Ya. (1997). <em>Continued Fractions</em> (Dover ed.). Dover Publications. ISBN 978-0-486-69630-0.</li>
  <li>Rosen, K. H. (2011). <em>Elementary Number Theory and Its Applications</em> (6th ed.). Addison-Wesley. ISBN 978-0-321-50031-1.</li>
</ol>
