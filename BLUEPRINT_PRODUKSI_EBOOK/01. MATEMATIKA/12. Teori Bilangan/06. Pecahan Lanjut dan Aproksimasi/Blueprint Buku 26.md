<h1>Teorema Dirichlet tentang Aproksimasi Diophantine</h1>

<h2>Daftar Bab Buku 26</h2>

<p><strong>Batas Cakupan:</strong> pernyataan dan pembuktian Teorema Dirichlet melalui prinsip sangkar burung, batas penyebut Q dan jaminan galat 1/(qQ) serta 1/q², hubungan dengan konvergen pecahan lanjut, bilangan dengan hampiran sangat baik, dan pengantar ringkas batas Liouville. Dasar algoritma pembentuk pecahan lanjut berada di <em>Blueprint Buku 24</em>, sedangkan uji sifat konvergen terbaik, bilangan emas, dan kriteria keperiodikan Lagrange berada di <em>Blueprint Buku 25</em>.</p>

<p><strong>Rujukan Utama:</strong> Hardy &amp; Wright (2008); Niven, Zuckerman, &amp; Montgomery (1991); Khinchin (1997); Rosen (2011).</p>

<details>
<summary><h2>Bab 1: Gagasan aproksimasi Diophantine</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan gagasan aproksimasi Diophantine sebagai masalah mendekati bilangan real α dengan pecahan rasional p/q berpenyebut terkendali.</p>
  <details>
  <summary><h3>A. Mendekati bilangan dengan pecahan sederhana</h3></summary>
  <p><strong>Catatan:</strong> Hardy dan Wright (2008) memperkenalkan pendekatan rasional sebagai cara mengukur kedekatan bilangan irasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membandingkan galat suatu pecahan dengan batas yang bergantung pada penyebut dan Q.</p>
  <h4>Poin bahasan</h4><p>Penyebut kecil memudahkan perhitungan, tetapi tidak otomatis menghasilkan galat terkecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat mutlak pecahan p/q terhadap α adalah nilai mutlak selisih α dan p/q, dengan q bilangan bulat positif (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk α=√2, gunakan p/q=7/5 dan Q=5; galatnya sekitar 0,01421, sedangkan 1/(qQ)=1/25=0,04000.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena 0,01421 kurang dari 0,04000 dan q=5 tidak lebih dari Q=5, pecahan 7/5 memenuhi batas contoh.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan menilai satu hampiran numerik dan belum membuktikan bahwa pecahan tersebut terbaik.</p>
  <h4>Keterkaitan</h4><p>Gagasan galat ini menjadi bahan untuk memahami pernyataan eksistensi pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan nilai 7/5 dengan √2; keduanya berbeda sekitar 0,01421.</p>
  </details>
  <details>
  <summary><h3>B. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Niven, Zuckerman, dan Montgomery (1991) menekankan peran perbandingan galat dalam teori bilangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca berlatih memeriksa apakah sebuah pecahan memenuhi batas yang dihitung.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan memerlukan nilai galat dan penyebut yang sama dengan yang muncul pada batas.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas berbentuk 1/(qQ) mengecil ketika salah satu faktor penyebut atau parameter Q membesar (Niven, Zuckerman, &amp; Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk α=√3 dan Q=7, p/q=12/7 memberi galat sekitar 0,01777; batasnya 1/(7×7)=1/49, sekitar 0,02041.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena 0,01777 kurang dari 0,02041, pecahan 12/7 memenuhi batas, dengan q=7 paling besar Q.</p>
  <h4>Batas Cakupan</h4><p>Nilai desimal di sini dibulatkan; kesimpulan berlaku pada ketelitian yang ditampilkan.</p>
  <h4>Keterkaitan</h4><p>Contoh ini menerapkan pengertian galat dari subbab A pada bilangan berbeda.</p>
  <h4>Kesalahan umum</h4><p>Jangan menghitung batas sebagai 1/Q saja; faktor q juga harus disertakan.</p>
  </details>
  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Khinchin (1997) membahas pendekatan rasional melalui batas galat dan penyebut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendeteksi pecahan yang tampak dekat tetapi gagal pada batas tertentu.</p>
  <h4>Poin bahasan</h4><p>Contoh yang gagal tetap berguna apabila kegagalannya ditunjukkan dengan perhitungan terbuka.</p>
  <h4>Definisi &amp; notasi</h4><p>Sebuah pecahan memenuhi batas apabila galat mutlaknya tidak lebih dari nilai batas yang ditetapkan (Khinchin, 1997).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk α=√5 dan Q=9, kandidat 20/9 memiliki galat sekitar 0,01385, melebihi 1/(9×9)=0,01235; sebagai pengganti, 9/4 memiliki galat sekitar 0,01393 dan batas 1/(4×9)=0,02778.</p>
  <h4>Contoh &amp; latihan</h4><p>Pecahan 20/9 gagal, sedangkan 9/4 memenuhi batas karena 0,01393 kurang dari 0,02778 dan q=4 tidak lebih dari 9.</p>
  <h4>Batas Cakupan</h4><p>Pengecekan ini hanya membandingkan dua kandidat, bukan menyusun daftar semua penyebut yang mungkin.</p>
  <h4>Keterkaitan</h4><p>Pembedaan kandidat gagal dan berhasil menyiapkan pembaca untuk memahami bukti eksistensi.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan 20/9 memenuhi teorema hanya karena selisihnya kecil; batasnya harus dihitung memakai q=9.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Rosen (2011) menghubungkan gagasan teori bilangan dengan pernyataan yang dapat diperiksa melalui contoh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat merangkum hubungan antara kualitas hampiran dan batas yang dipakai.</p>
  <h4>Poin bahasan</h4><p>Pecahan dengan penyebut berbeda memiliki batas berbeda, sehingga perbandingan harus dilakukan per kandidat.</p>
  <h4>Definisi &amp; notasi</h4><p>Hampiran rasional adalah pecahan p/q yang digunakan untuk mewakili α dengan galat tertentu (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk α=√6, Q=11, dan 22/9, galatnya sekitar 0,00505; batas 1/(9×11)=1/99, sekitar 0,01010.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena 0,00505 kurang dari 0,01010 dan 9 tidak lebih dari 11, pecahan 22/9 lolos pemeriksaan.</p>
  <h4>Batas Cakupan</h4><p>Kesimpulan numerik ini tidak menyatakan bahwa 22/9 merupakan hampiran paling baik.</p>
  <h4>Keterkaitan</h4><p>Ringkasan ini mengubah perhitungan contoh menjadi pola yang akan dinyatakan secara umum.</p>
  <h4>Kesalahan umum</h4><p>Jangan membandingkan galat 22/9 dengan batas yang memakai penyebut pecahan lain.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menyusun batas hampiran</h3></summary>
  <p><strong>Catatan:</strong> Hardy dan Wright (2008) menjadi rujukan untuk latihan yang menautkan penyebut dengan kekuatan batas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menyusun sendiri perbandingan galat dan batas bagi satu nilai akar.</p>
  <h4>Poin bahasan</h4><p>Latihan menuntut pemeriksaan aritmetika, bukan sekadar menyalin angka hampiran.</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter Q membatasi ukuran penyebut yang dipertimbangkan, sedangkan q adalah penyebut pecahan terpilih (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk α=√7 dan Q=13, kandidat 29/11 memiliki galat sekitar 0,00939, lebih besar daripada 1/(11×13)=1/143, sekitar 0,00699; pecahan 8/3 memiliki galat sekitar 0,02092 dan batas 1/(3×13)=0,02564.</p>
  <h4>Contoh &amp; latihan</h4><p>Kandidat 29/11 gagal, tetapi 8/3 berhasil karena 0,02092 kurang dari 0,02564 dan q=3 tidak lebih dari 13.</p>
  <h4>Batas Cakupan</h4><p>Latihan ini tidak meminta pencarian hampiran paling baik untuk √7.</p>
  <h4>Keterkaitan</h4><p>Keterampilan mengganti kandidat yang gagal berguna saat memeriksa contoh teorema pada bab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyatakan 29/11 lolos hanya dengan mengutip galatnya; nilai itu lebih besar daripada batas yang diberikan.</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa keberadaan pecahan</h3></summary>
  <p><strong>Catatan:</strong> Niven, Zuckerman, dan Montgomery (1991) memberi landasan bagi pembacaan kuantor eksistensi dalam teori bilangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membedakan verifikasi satu pecahan dari klaim bahwa suatu pecahan ada.</p>
  <h4>Poin bahasan</h4><p>Satu saksi yang memenuhi batas cukup untuk menunjukkan keberadaan pada contoh tertentu.</p>
  <h4>Definisi &amp; notasi</h4><p>Saksi numerik adalah pasangan bilangan bulat p dan q yang memenuhi syarat hampiran yang sedang diuji (Niven, Zuckerman, &amp; Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk α=√10, Q=15, dan 19/6, galatnya sekitar 0,00439; batas 1/(6×15)=1/90, sekitar 0,01111.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena 0,00439 kurang dari 0,01111 serta q=6 tidak lebih dari Q=15, pecahan 19/6 menjadi saksi yang memenuhi batas.</p>
  <h4>Batas Cakupan</h4><p>Saksi ini membuktikan keberadaan untuk nilai dan Q yang disebutkan, bukan untuk semua bilangan real.</p>
  <h4>Keterkaitan</h4><p>Gagasan saksi konkret menjadi jembatan menuju pernyataan umum Teorema Dirichlet.</p>
  <h4>Kesalahan umum</h4><p>Jangan menganggap pemeriksaan contoh tunggal sebagai bukti teorema untuk setiap α.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Pernyataan teorema Dirichlet</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan Teorema Dirichlet beserta syarat domain bilangan real α dan batas atas penyebut Q bilangan bulat positif.</p>
  <details>
  <summary><h3>A. Ada pecahan dengan galat kecil</h3></summary>
  <p><strong>Catatan:</strong> Khinchin (1997) membahas bentuk dasar hasil Dirichlet tentang aproksimasi rasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengenali klaim bahwa untuk setiap α dan bilangan bulat positif Q terdapat pecahan yang memenuhi batas terkait.</p>
  <h4>Poin bahasan</h4><p>Pernyataan umum memberi keberadaan; contoh hanya memperlihatkan satu penerapan numerik.</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk teorema yang dipakai menyatakan adanya p dan q dengan 1≤q≤Q serta galat kurang dari atau sama dengan 1/(qQ) (Khinchin, 1997).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk α=√3 dan Q=8, pecahan 12/7 memiliki galat sekitar 0,01777, sedangkan 1/(7×8)=1/56, sekitar 0,01786.</p>
  <h4>Contoh &amp; latihan</h4><p>Nilai 0,01777 kurang dari 0,01786 dan q=7 tidak lebih dari 8, sehingga kandidat ini memenuhi batas.</p>
  <h4>Batas Cakupan</h4><p>Bentuk ini tidak menjamin pecahan yang ditemukan merupakan hampiran terbaik menurut setiap ukuran.</p>
  <h4>Keterkaitan</h4><p>Pernyataan eksistensi ini menjadi sasaran pembuktian prinsip sangkar pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Jangan mengganti syarat q≤Q dengan syarat q=Q; penyebut saksi boleh lebih kecil.</p>
  </details>
  <details>
  <summary><h3>B. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Rosen (2011) membantu menafsirkan klaim eksistensi melalui contoh dan pemeriksaan syarat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menguji kandidat dengan menghitung batas menggunakan Q dan q secara terpisah.</p>
  <h4>Poin bahasan</h4><p>Kandidat yang disediakan tidak selalu memenuhi ketaksamaan, sehingga pemeriksaan wajib mendahului kesimpulan.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat aproksimasi terdiri atas pembatasan penyebut dan pembatasan galat secara bersamaan (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk α=√5 dan Q=10, 20/9 bergalat sekitar 0,01385, lebih besar daripada 1/(9×10)=0,01111; pecahan 9/4 bergalat sekitar 0,01393, kurang dari 1/(4×10)=0,02500.</p>
  <h4>Contoh &amp; latihan</h4><p>Maka 20/9 bukan saksi untuk batas itu, tetapi 9/4 memenuhi batas dan penyebutnya 4 tidak lebih dari 10.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan ini tidak mengurutkan semua pecahan dengan penyebut paling besar 10.</p>
  <h4>Keterkaitan</h4><p>Kasus gagal dan perbaikan saksi memperjelas perbedaan antara contoh terpilih dan kesimpulan teorema.</p>
  <h4>Kesalahan umum</h4><p>Jangan menganggap daftar kandidat yang diberikan pasti benar; kandidat 20/9 justru melampaui batas.</p>
  </details>
  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Hardy dan Wright (2008) menjadi rujukan untuk menafsirkan syarat kuantitatif aproksimasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memastikan kecocokan saksi dengan kedua bagian klaim Dirichlet.</p>
  <h4>Poin bahasan</h4><p>Penyebut yang sah belum cukup jika galatnya tidak memenuhi batas, dan galat kecil belum cukup jika penyebut melampaui Q.</p>
  <h4>Definisi &amp; notasi</h4><p>Saksi Dirichlet pada tingkat Q adalah pecahan dengan penyebut positif tidak lebih dari Q yang galatnya memenuhi batas teorema (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk α=√6, Q=12, dan 22/9, galatnya sekitar 0,00505; batas 1/(9×12)=1/108, sekitar 0,00926.</p>
  <h4>Contoh &amp; latihan</h4><p>Pecahan 22/9 memenuhi kedua syarat sebab 0,00505 kurang dari 0,00926 dan 9 tidak lebih dari 12.</p>
  <h4>Batas Cakupan</h4><p>Contoh ini memeriksa satu saksi, bukan membuktikan bentuk umum hasil Dirichlet.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan berpasangan ini memberi gambaran tentang hasil akhir yang akan dijamin oleh bukti.</p>
  <h4>Kesalahan umum</h4><p>Jangan hanya menguji besarnya galat dan melupakan batas penyebut q.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Niven, Zuckerman, dan Montgomery (1991) menjadi acuan untuk merumuskan kembali syarat teorema secara tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menuliskan kesimpulan yang mengikuti syarat numerik tanpa memperluas klaim.</p>
  <h4>Poin bahasan</h4><p>Kesimpulan harus menyebut pecahan, galat, serta hubungan q dengan Q.</p>
  <h4>Definisi &amp; notasi</h4><p>Kuantitas 1/(qQ) adalah ambang galat yang bergantung pada penyebut saksi dan parameter batas (Niven, Zuckerman, &amp; Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk α=√7, Q=14, dan 37/14, galatnya sekitar 0,00289; batas 1/(14×14)=1/196, sekitar 0,00510.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena 0,00289 kurang dari 0,00510 dan q=14 sama dengan Q, pecahan tersebut memenuhi syarat contoh.</p>
  <h4>Batas Cakupan</h4><p>Kesimpulan tidak menyatakan bahwa satu nilai Q menentukan satu-satunya pecahan yang sah.</p>
  <h4>Keterkaitan</h4><p>Rumusan terukur ini mengantar pembaca dari contoh ke argumen umum pada bab pembuktian.</p>
  <h4>Kesalahan umum</h4><p>Jangan mengubah klaim adanya pecahan menjadi klaim keunikan pecahan.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa keberadaan pecahan</h3></summary>
  <p><strong>Catatan:</strong> Khinchin (1997) mendukung pembacaan teorema sebagai pernyataan keberadaan yang berlaku luas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menilai bagaimana satu saksi mengilustrasikan klaim untuk pilihan α dan Q tertentu.</p>
  <h4>Poin bahasan</h4><p>Keberadaan saksi pada contoh tidak sama dengan pencarian semua saksi yang mungkin.</p>
  <h4>Definisi &amp; notasi</h4><p>Pernyataan eksistensial menyatakan bahwa setidaknya satu pasangan p dan q memenuhi syarat yang ditentukan (Khinchin, 1997).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk α=√10, Q=16, dan 19/6, galatnya sekitar 0,00439, sedangkan 1/(6×16)=1/96, sekitar 0,01042.</p>
  <h4>Contoh &amp; latihan</h4><p>Galat 0,00439 kurang dari 0,01042 dan penyebut 6 tidak lebih dari 16, jadi 19/6 adalah saksi yang layak.</p>
  <h4>Batas Cakupan</h4><p>Contoh ini tidak membahas bagaimana menemukan saksi secara algoritmis.</p>
  <h4>Keterkaitan</h4><p>Perbedaan antara menemukan dan membuktikan keberadaan akan muncul kembali dalam uraian prinsip sangkar.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan bahwa saksi 19/6 adalah satu-satunya pecahan yang memenuhi syarat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Bukti dengan prinsip sangkar</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan Teorema Dirichlet langkah demi langkah menggunakan prinsip sangkar burung pada bagian pecahan {jα}.</p>
  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Rosen (2011) digunakan sebagai rujukan untuk penalaran diskret yang mendasari prinsip sangkar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami bagaimana pembagian ruang nilai dapat memaksa dua bagian berdekatan.</p>
  <h4>Poin bahasan</h4><p>Argumen sangkar beralih dari tebakan pecahan ke pengelompokan sisa atau bagian pecahan.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip sangkar menyatakan bahwa jika lebih banyak objek ditempatkan daripada wadah, setidaknya satu wadah memuat dua objek (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk α=√5 dan Q=11, kandidat 20/9 bergalat sekitar 0,01385, melebihi 1/(9×11)=1/99, sekitar 0,01010; pecahan 9/4 bergalat sekitar 0,01393, kurang dari 1/(4×11)=0,02273.</p>
  <h4>Contoh &amp; latihan</h4><p>Pecahan 20/9 gagal pada batas tersebut, sedangkan 9/4 memenuhi batas karena 0,01393 kurang dari 0,02273.</p>
  <h4>Batas Cakupan</h4><p>Contoh angka ini menguji akibat teorema, bukan menggantikan konstruksi wadah dalam bukti.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan saksi menyediakan target numerik bagi pembuktian melalui prinsip sangkar.</p>
  <h4>Kesalahan umum</h4><p>Jangan menganggap kandidat yang tercantum sebagai hasil yang dijamin tanpa membandingkan galatnya.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Hardy dan Wright (2008) menjadi panduan untuk menghubungkan argumen rasional dengan batas galat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membedakan verifikasi contoh dari mekanisme pembuktian umum.</p>
  <h4>Poin bahasan</h4><p>Bukti sangkar menjamin adanya pasangan yang berdekatan, sedangkan perhitungan desimal memeriksa satu pasangan tertentu.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam penerapan teorema, kedekatan dua bagian pecahan dapat diterjemahkan menjadi galat bagi suatu pecahan rasional (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk α=√6, Q=13, dan 22/9, galat sekitar 0,00505; nilai batas 1/(9×13)=1/117, sekitar 0,00855.</p>
  <h4>Contoh &amp; latihan</h4><p>Nilai galat itu kurang dari 0,00855, dan q=9 tidak lebih dari Q=13, maka saksi memenuhi pemeriksaan.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak menguraikan pembuktian lengkap setiap detail pembagian interval.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan hasil menunjukkan bentuk ketaksamaan yang diharapkan dari konstruksi sangkar.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyebut perhitungan desimal sebagai bukti prinsip sangkar; keduanya memiliki peran berbeda.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Niven, Zuckerman, dan Montgomery (1991) menjadi rujukan untuk menyusun simpulan dari argumen eksistensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca merangkum hasil dengan tetap menjaga batas penyebut dan galat.</p>
  <h4>Poin bahasan</h4><p>Simpulan bukti harus mempertahankan semua syarat yang digunakan pada langkah sebelumnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesimpulan aproksimasi menyatakan adanya pecahan rasional dengan penyebut terkendali dan selisih kecil terhadap bilangan sasaran (Niven, Zuckerman, &amp; Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk α=√7, Q=15, dan 37/14, galatnya sekitar 0,00289; batas 1/(14×15)=1/210, sekitar 0,00476.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena 0,00289 kurang dari 0,00476 sementara q=14 tidak lebih dari 15, contoh ini sejalan dengan simpulan teorema.</p>
  <h4>Batas Cakupan</h4><p>Satu pemeriksaan numerik tidak mencakup seluruh nilai α yang dibahas bukti umum.</p>
  <h4>Keterkaitan</h4><p>Subbab ini merangkum hubungan antara keluaran konstruksi sangkar dan bentuk teorema.</p>
  <h4>Kesalahan umum</h4><p>Jangan menghapus syarat q tidak lebih dari Q saat menyampaikan simpulan.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Khinchin (1997) menjadi rujukan untuk pencatatan batas aproksimasi sebagai hasil kuantitatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mencatat setiap besaran yang diperlukan agar pemeriksaan dapat diulang.</p>
  <h4>Poin bahasan</h4><p>Catatan yang baik memuat α, Q, p/q, galat, batas, dan keputusan memenuhi atau tidak.</p>
  <h4>Definisi &amp; notasi</h4><p>Rekaman verifikasi adalah susunan data numerik yang memungkinkan orang lain mengulangi pemeriksaan ketaksamaan (Khinchin, 1997).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk α=√10, Q=17, dan 19/6, galatnya sekitar 0,00439; batas 1/(6×17)=1/102, sekitar 0,00980.</p>
  <h4>Contoh &amp; latihan</h4><p>Catatan berakhir dengan keputusan memenuhi karena 0,00439 kurang dari 0,00980 dan penyebut 6 tidak lebih dari 17.</p>
  <h4>Batas Cakupan</h4><p>Pencatatan ini tidak menyertakan pembuktian eksak atas semua angka desimal yang ditampilkan.</p>
  <h4>Keterkaitan</h4><p>Format pemeriksaan yang tertib berguna ketika latihan terakhir meminta validasi hasil yang sangat dekat.</p>
  <h4>Kesalahan umum</h4><p>Jangan menulis 1/(qQ) tanpa memasukkan nilai q dan Q sehingga batasnya tidak dapat diaudit.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menyusun batas hampiran</h3></summary>
  <p><strong>Catatan:</strong> Rosen (2011) menjadi rujukan pendukung untuk latihan yang memadukan penalaran dan pemeriksaan aritmetika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menyusun kesimpulan dari nilai akar, penyebut, parameter, dan ambang galat.</p>
  <h4>Poin bahasan</h4><p>Latihan menegaskan bahwa hasil yang sangat dekat tetap harus diuji memakai batas yang tepat.</p>
  <h4>Definisi &amp; notasi</h4><p>Ambang galat adalah nilai pembanding yang ditentukan oleh pasangan q dan Q, bukan oleh α saja (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk α=√11, Q=19, dan 63/19, galatnya sekitar 0,00084; batas 1/(19×19)=1/361, sekitar 0,00277.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena 0,00084 kurang dari 0,00277 dan q=19 sama dengan Q, pecahan 63/19 memenuhi pemeriksaan.</p>
  <h4>Batas Cakupan</h4><p>Latihan berakhir pada verifikasi saksi dan tidak meminta pembahasan aproksimasi terbaik atau pola khusus akar.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan ini menutup rangkaian dari pengenalan galat hingga pemaknaan hasil teorema.</p>
  <h4>Kesalahan umum</h4><p>Jangan membulatkan batas terlalu awal hingga urutan perbandingan berubah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Menerapkan teorema pada contoh</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih penerapan langsung Teorema Dirichlet pada contoh numerik bilangan irasional kuadratik dan rasional.</p>
  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Hardy & Wright (2008). Sudut pandang: pembaca menguji satu kandidat pecahan terhadap batas Dirichlet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali bahwa kandidat yang memenuhi batas merupakan contoh aproksimasi yang sah. Kosakata kunci: galat mutlak dan penyebut.</p>
  <h4>Poin bahasan</h4><p>Untuk α = √6 ≈ 2,44949, kandidat 22/9 memiliki galat 0,00505. Karena Q = 14 dan 1/(9 × 14) ≈ 0,00794, galat kandidat kurang dari batas.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat mutlak adalah nilai positif dari selisih α dan pecahan p/q. Q merupakan batas bilangan bulat positif bagi penyebut yang dicari (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung |α − p/q|, lalu bandingkan dengan 1/(qQ); teorema menjamin adanya p/q dengan 1 ≤ q ≤ Q dan galat kurang dari batas tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Di sini q = 9 ≤ 14 dan 0,00505 kurang dari 0,00794, sehingga 22/9 memenuhi pemeriksaan numerik.</p>
  <h4>Batas Cakupan</h4><p>Contoh ini memeriksa kandidat tertentu, bukan membuktikan bahwa 22/9 adalah hampiran terbaik. Pembahasan tidak memakai algoritma Euclid.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan ini menjadi landasan untuk membedakan klaim keberadaan teorema dari verifikasi pecahan pilihan pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah membandingkan galat dengan 1/Q saja, padahal batas yang diuji di sini adalah 1/(qQ).</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Niven, Zuckerman, & Montgomery (1991). Sudut pandang: pemeriksa memvalidasi hasil desimal sebelum menarik kesimpulan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membiasakan pemeriksaan berurutan atas penyebut, galat, dan batas. Kosakata kunci: pembulatan dan validasi.</p>
  <h4>Poin bahasan</h4><p>Untuk α = √7 ≈ 2,64575, pecahan 37/14 berjarak sekitar 0,00289 dari α. Dengan Q = 16, batas 1/(14 × 16) ≈ 0,00446, sehingga kandidat lolos.</p>
  <h4>Definisi &amp; notasi</h4><p>Validasi numerik adalah pengecekan nilai pendekatan dengan ketelitian yang dinyatakan. Penyebut q harus diperiksa terhadap Q secara terpisah dari galat (Niven, Zuckerman, &amp; Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan q = 14 ≤ 16, kemudian hitung 1/(qQ) = 1/(14 × 16) dan bandingkan dengan galat mutlak.</p>
  <h4>Contoh &amp; latihan</h4><p>Nilai 0,00289 kurang dari 0,00446; karena itu 37/14 memenuhi batas Dirichlet untuk data ini.</p>
  <h4>Batas Cakupan</h4><p>Kesimpulan berlaku pada angka pendekatan yang diberikan dan pembulatan lima desimal. Ini bukan pembuktian simbolis nilai akar.</p>
  <h4>Keterkaitan</h4><p>Urutan validasi ini melengkapi contoh A dengan penekanan pada ketelitian desimal sebelum menyatakan kandidat berhasil.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan uniknya ialah menganggap q = 14 harus sama dengan Q = 16; syaratnya q paling besar Q, bukan harus sama.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Khinchin (1997). Sudut pandang: penafsir merangkum hasil tanpa mengubah contoh menjadi klaim optimalitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun kesimpulan yang mengikuti data dan syarat teorema. Kosakata kunci: pemenuhan batas dan inferensi.</p>
  <h4>Poin bahasan</h4><p>Untuk α = √10 ≈ 3,16228, pecahan 19/6 menghasilkan galat 0,00439. Batas bagi Q = 18 ialah 1/(6 × 18) ≈ 0,00926, jadi kandidat memenuhi batas.</p>
  <h4>Definisi &amp; notasi</h4><p>Inferensi numerik ialah simpulan yang didukung perbandingan eksplisit antara galat dan batas. Simpulan itu tidak dengan sendirinya menyatakan keunikan pecahan (Khinchin, 1997).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa q = 6 ≤ 18 dan 0,00439 kurang dari 1/(6 × 18) ≈ 0,00926.</p>
  <h4>Contoh &amp; latihan</h4><p>Maka 19/6 menjadi satu pecahan yang memenuhi ketaksamaan teorema untuk α dan Q yang diberikan.</p>
  <h4>Batas Cakupan</h4><p>Hasil ini hanya menetapkan kelayakan satu kandidat, bukan daftar semua pecahan yang mungkin. Pembahasan tidak menguji konvergen terbaik.</p>
  <h4>Keterkaitan</h4><p>Kesimpulan berbasis satu kandidat menyiapkan pembaca untuk membedakan pemeriksaan hasil dari pencarian pecahan pada bagian berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah menyimpulkan bahwa 19/6 satu-satunya pecahan yang memenuhi syarat karena hanya satu kandidat yang diuji.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Rosen (2011). Sudut pandang: pencatat membuat jejak hitung yang dapat diaudit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merekam data, operasi, dan keputusan secara ringkas. Kosakata kunci: rekam hitung dan pembilang.</p>
  <h4>Poin bahasan</h4><p>Untuk α = √11 ≈ 3,31662, 10/3 memiliki galat 0,01671. Pada Q = 5, batas 1/(3 × 5) ≈ 0,06667, sehingga galatnya lebih kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Catatan hasil adalah rekaman nilai masukan dan perbandingan yang mendasari keputusan. Pembilang p adalah bilangan bulat di atas garis pecahan (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat (α, p, q, Q), lalu evaluasi |α − p/q| dan 1/(qQ); keputusan berhasil bila galat kurang dari batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Rekamannya ialah (√11, 10, 3, 5), dengan q = 3 ≤ 5 dan 0,01671 kurang dari 0,06667.</p>
  <h4>Batas Cakupan</h4><p>Angka desimal berfungsi sebagai pemeriksaan praktis dengan pembulatan. Catatan ini tidak memberi nilai eksak galat dalam bentuk radikal.</p>
  <h4>Keterkaitan</h4><p>Format rekam ini mendukung latihan E dengan memastikan setiap komponen batas hampiran dicantumkan.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan spesifiknya ialah menulis 10 sebagai penyebut karena tertukar antara pembilang p dan penyebut q.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menyusun batas hampiran</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Hardy & Wright (2008). Sudut pandang: pelajar menyusun sendiri pemeriksaan batas dari data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih penerapan rumus batas tanpa mengandalkan tabel jawaban. Kosakata kunci: hampiran dan substitusi.</p>
  <h4>Poin bahasan</h4><p>Untuk α = √13 ≈ 3,60555, gunakan 18/5 dengan galat 0,00555. Substitusi Q = 7 dan q = 5 memberi 1/(5 × 7) ≈ 0,02857.</p>
  <h4>Definisi &amp; notasi</h4><p>Substitusi adalah penggantian variabel rumus dengan nilai dari soal. Hampiran di sini berarti pecahan yang jaraknya dari α diuji terhadap batas (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun batas sebagai 1/(qQ), masukkan q = 5 dan Q = 7, lalu bandingkan 0,00555 dengan 0,02857.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena q = 5 ≤ 7 dan 0,00555 kurang dari 0,02857, pecahan 18/5 lolos pemeriksaan.</p>
  <h4>Batas Cakupan</h4><p>Latihan hanya menilai satu pecahan yang telah disediakan; pembaca tidak diminta menemukan kandidat baru. Pembulatan dapat memengaruhi digit terakhir.</p>
  <h4>Keterkaitan</h4><p>Substitusi eksplisit memperkuat keterampilan pencatatan yang dikenalkan pada bagian D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan yang perlu dihindari ialah memakai 1/(5 + 7) alih-alih hasil kali qQ pada penyebut batas.</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa keberadaan pecahan</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Niven, Zuckerman, & Montgomery (1991). Sudut pandang: penelaah membedakan sebuah saksi numerik dari pernyataan umum teorema.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan kandidat sebagai saksi bahwa syarat batas dapat dipenuhi pada data contoh. Kosakata kunci: saksi dan keberadaan.</p>
  <h4>Poin bahasan</h4><p>Untuk α = √14 ≈ 3,74166, 15/4 mempunyai galat 0,00834. Dengan Q = 9, batas 1/(4 × 9) ≈ 0,02778, sehingga pecahan itu memenuhi batas.</p>
  <h4>Definisi &amp; notasi</h4><p>Saksi numerik adalah kandidat tertentu yang memperlihatkan suatu syarat terpenuhi. Keberadaan menurut teorema lebih luas daripada satu perhitungan contoh (Niven, Zuckerman, &amp; Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji q = 4 ≤ 9 dan bandingkan |√14 − 15/4| ≈ 0,00834 dengan 1/(4 × 9) ≈ 0,02778.</p>
  <h4>Contoh &amp; latihan</h4><p>Pemeriksaan menunjukkan 0,00834 kurang dari 0,02778; jadi 15/4 menjadi saksi untuk nilai α dan Q tersebut.</p>
  <h4>Batas Cakupan</h4><p>Contoh ini tidak membuktikan teorema untuk semua bilangan irasional. Pembuktian umum berada di luar cakupan subbab.</p>
  <h4>Keterkaitan</h4><p>Gagasan saksi melengkapi kesimpulan pada bagian C dengan menegaskan cakupan klaim yang benar.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan uniknya ialah menyatakan satu contoh numerik sebagai bukti universal bagi semua α.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Batas penyebut hasil teorema</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis bagaimana pemilihan ambang penyebut Q menentukan ketajaman jaminan galat 1/(qQ) dan 1/q².</p>
  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Khinchin (1997). Sudut pandang: pembaca berfokus pada pembatasan ukuran penyebut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa teorema mengendalikan q melalui Q. Kosakata kunci: batas penyebut dan saksi.</p>
  <h4>Poin bahasan</h4><p>Untuk α = √7 ≈ 2,64575, 45/17 memiliki galat sekitar 0,00131. Dengan Q = 17, q = 17 dan 1/(17 × 17) ≈ 0,00346, sehingga kandidat memenuhi batas.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas penyebut menyatakan bahwa penyebut hasil yang dijamin tidak melampaui Q. Kandidat yang ditampilkan merupakan saksi yang cocok dengan batas tersebut (Khinchin, 1997).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa 1 ≤ q ≤ Q dan |α − p/q| kurang dari 1/(qQ); pada data ini q = Q = 17.</p>
  <h4>Contoh &amp; latihan</h4><p>Nilai galat 0,00131 kurang dari 0,00346, dan penyebut 17 sama dengan Q, sehingga 45/17 lolos.</p>
  <h4>Batas Cakupan</h4><p>Kecocokan q = Q pada contoh ini tidak berarti teorema selalu menghasilkan penyebut tepat Q. Tidak dibahas pencarian penyebut terkecil.</p>
  <h4>Keterkaitan</h4><p>Bagian ini menggeser perhatian dari verifikasi umum Bab 4 menuju kendali ukuran penyebut.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah membaca q paling besar Q sebagai pernyataan bahwa q harus sama dengan Q.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Rosen (2011). Sudut pandang: auditor menolak kandidat yang gagal meskipun penyebutnya sah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan syarat batas penyebut dari syarat ketelitian galat. Kosakata kunci: kandidat gagal dan ketaksamaan.</p>
  <h4>Poin bahasan</h4><p>Untuk α = √10 ≈ 3,16228 dan Q = 19, pecahan 60/19 memiliki galat 0,00438, sedangkan 1/(19 × 19) ≈ 0,00277. Kandidat ini tidak memenuhi batas galat.</p>
  <h4>Definisi &amp; notasi</h4><p>Kandidat gagal adalah pecahan yang tidak memenuhi setidaknya satu syarat pemeriksaan. Di sini penyebutnya sah, tetapi galatnya terlalu besar (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji q = 19 ≤ 19, lalu bandingkan 0,00438 dengan 1/(19 × 19) ≈ 0,00277; galat tidak kurang dari batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena 0,00438 lebih dari 0,00277, 60/19 bukan saksi untuk ketaksamaan teorema pada Q ini.</p>
  <h4>Batas Cakupan</h4><p>Kegagalan 60/19 tidak menyangkal teorema, yang menjamin adanya pecahan lain. Subbab ini tidak mencari pecahan pengganti.</p>
  <h4>Keterkaitan</h4><p>Kasus negatif ini menjadi penyeimbang contoh yang lolos pada bagian A dan mencegah generalisasi dari penyebut saja.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan uniknya ialah menyatakan kandidat lolos hanya karena q = Q, tanpa memeriksa galat terhadap batas.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Hardy & Wright (2008). Sudut pandang: penyusun simpulan menimbang dua syarat teorema secara bersama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan hasil yang mencakup batas q dan batas galat. Kosakata kunci: syarat gabungan dan simpulan.</p>
  <h4>Poin bahasan</h4><p>Untuk α = √11 ≈ 3,31662, 10/3 memiliki galat 0,01671. Dengan Q = 6, penyebut 3 tidak melampaui Q dan batas 1/(3 × 6) ≈ 0,05556 lebih besar daripada galat.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat gabungan berarti pembatasan penyebut dan ketelitian harus berlaku serentak. Kegagalan salah satunya menggugurkan kandidat (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpulkan kelayakan hanya setelah memeriksa q = 3 ≤ 6 serta 0,01671 kurang dari 1/(3 × 6) ≈ 0,05556.</p>
  <h4>Contoh &amp; latihan</h4><p>Kedua pemeriksaan terpenuhi, maka 10/3 sesuai dengan batas teorema untuk data ini.</p>
  <h4>Batas Cakupan</h4><p>Simpulan ini berlaku bagi kandidat yang dicantumkan, bukan seluruh pecahan berpenyebut paling besar 6. Tidak ada klaim bahwa kandidat ini unik.</p>
  <h4>Keterkaitan</h4><p>Pola dua syarat ini menjelaskan mengapa bagian B menolak kandidat meskipun penyebutnya diizinkan.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan yang dihindari ialah menyatukan syarat q ≤ Q dengan batas galat seolah keduanya pemeriksaan yang sama.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Niven, Zuckerman, & Montgomery (1991). Sudut pandang: pembuat laporan menonjolkan pasangan penyebut dan batas galat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuat laporan yang ringkas tetapi dapat diperiksa ulang. Kosakata kunci: pasangan data dan rekam verifikasi.</p>
  <h4>Poin bahasan</h4><p>Untuk α = √13 ≈ 3,60555, 18/5 memiliki galat 0,00555. Q = 8 memberi q = 5 ≤ 8 serta batas 1/(5 × 8) = 0,02500.</p>
  <h4>Definisi &amp; notasi</h4><p>Rekam verifikasi menghubungkan data kandidat dengan hasil uji. Pasangan q dan Q menentukan nilai batas yang diperiksa (Niven, Zuckerman, &amp; Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis q, Q, galat, dan 1/(qQ) dalam satu baris; terima kandidat bila galat kurang dari batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Catatan 5, 8, 0,00555, dan 0,02500 menunjukkan bahwa 18/5 memenuhi kedua syarat.</p>
  <h4>Batas Cakupan</h4><p>Pencatatan ini membahas keterlacakan hitung, bukan teori pencarian pecahan. Nilai desimal mengikuti pembulatan yang disediakan.</p>
  <h4>Keterkaitan</h4><p>Format laporan ini memudahkan perbandingan dengan kandidat gagal pada bagian B.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah mencatat 0,02500 sebagai galat, padahal angka itu adalah batas 1/(qQ).</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa keberadaan pecahan</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Khinchin (1997). Sudut pandang: pemeriksa menilai saksi dengan batas penyebut yang longgar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan nilai Q dengan ruang penyebut yang diperbolehkan. Kosakata kunci: ruang kandidat dan kelayakan.</p>
  <h4>Poin bahasan</h4><p>Untuk α = √14 ≈ 3,74166, 15/4 memiliki galat 0,00834. Ketika Q = 10, q = 4 ≤ 10 dan 1/(4 × 10) = 0,02500, sehingga kandidat memenuhi batas.</p>
  <h4>Definisi &amp; notasi</h4><p>Ruang kandidat mencakup penyebut bulat positif yang tidak lebih besar dari Q. Kelayakan tetap mensyaratkan galat yang cukup kecil (Khinchin, 1997).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan galat 0,00834 dengan 1/(qQ) = 1/(4 × 10), setelah memastikan 4 berada dalam ruang penyebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena 4 ≤ 10 dan 0,00834 kurang dari 0,02500, 15/4 merupakan saksi yang layak.</p>
  <h4>Batas Cakupan</h4><p>Batas Q mengizinkan sejumlah penyebut, tetapi contoh hanya menguji q = 4. Tidak dibuat daftar seluruh kandidat.</p>
  <h4>Keterkaitan</h4><p>Pembacaan ruang kandidat memperluas pencatatan bagian D menjadi interpretasi tentang penyebut yang diizinkan.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan uniknya ialah mengira Q = 10 mengharuskan pembilang atau penyebut pecahan bernilai 10.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Perbaikan batas melalui pecahan lanjut</h2></summary>
<p><strong>Catatan:</strong> Bab ini menunjukkan cara mempertajam hampiran yang dijamin Dirichlet dengan memilih konvergen pecahan lanjut.</p>
  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Rosen (2011). Sudut pandang: pembaca membandingkan kandidat pecahan dengan batas dasar sebelum membahas perbaikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai seberapa dekat kandidat dengan ambang Dirichlet. Kosakata kunci: batas dasar dan pecahan lanjut.</p>
  <h4>Poin bahasan</h4><p>Untuk α = √10 ≈ 3,16228, 16/5 memiliki galat 0,03772. Dengan Q = 5, batas 1/(5 × 5) = 0,04000, maka kandidat masih memenuhi batas dasar.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas dasar adalah ambang 1/(qQ) yang dipakai dalam teorema. Pecahan lanjut merupakan alat pengembangan untuk menelaah hampiran, tanpa menguji konvergen terbaik di sini (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung q = 5 ≤ Q = 5, lalu pastikan 0,03772 kurang dari 1/(5 × 5) = 0,04000.</p>
  <h4>Contoh &amp; latihan</h4><p>Selisih terhadap ambang hanya 0,00228, tetapi 16/5 tetap berada di bawah batas yang diizinkan.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini sebatas pemeriksaan dasar dan motivasi perbaikan; tidak menyusun ekspansi pecahan lanjut. Konvergen terbaik berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Kedekatan dengan ambang menjadi alasan untuk meninjau cara memperhalus kontrol hampiran pada bagian berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah menganggap galat yang dekat dengan batas sudah melampaui batas, padahal 0,03772 tetap kurang dari 0,04000.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Hardy & Wright (2008). Sudut pandang: pemeriksa menguji kandidat yang cukup jauh di bawah batas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memantapkan perbandingan numerik sebelum membahas penghalusan. Kosakata kunci: margin dan aproksimasi.</p>
  <h4>Poin bahasan</h4><p>Untuk α = √11 ≈ 3,31662, pecahan 10/3 memiliki galat 0,01671. Pada Q = 7, batas 1/(3 × 7) ≈ 0,04762, yang lebih besar daripada galat.</p>
  <h4>Definisi &amp; notasi</h4><p>Margin adalah jarak antara batas yang diizinkan dan galat kandidat. Aproksimasi diukur melalui selisih mutlak, bukan selisih bertanda (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi 1/(qQ) = 1/(3 × 7) ≈ 0,04762; galat 0,01671 kurang dari batas dan q = 3 ≤ 7.</p>
  <h4>Contoh &amp; latihan</h4><p>Margin numeriknya sekitar 0,03091, sehingga 10/3 memenuhi pemeriksaan Dirichlet.</p>
  <h4>Batas Cakupan</h4><p>Margin ini hanya menggambarkan kandidat dan Q yang diberikan. Tidak disimpulkan bahwa pecahan lanjut menghasilkan perbaikan tertentu.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan kandidat yang lolos memberi pembanding bagi pembahasan batas yang lebih ketat.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan uniknya ialah memakai selisih bertanda α − p/q tanpa nilai mutlak sehingga galat dapat keliru dianggap negatif.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Niven, Zuckerman, & Montgomery (1991). Sudut pandang: penulis simpulan membedakan validitas batas dasar dari klaim perbaikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatakan hasil pemeriksaan tanpa melebih-lebihkan peran pecahan lanjut. Kosakata kunci: batas sah dan penghalusan.</p>
  <h4>Poin bahasan</h4><p>Untuk α = √13 ≈ 3,60555, pecahan 18/5 memiliki galat 0,00555. Dengan Q = 9, batas 1/(5 × 9) ≈ 0,02222, sehingga kandidat lolos.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas sah adalah ambang yang benar-benar dipenuhi kandidat. Penghalusan berarti memperoleh deskripsi yang lebih tajam, bukan sekadar mengulang pemeriksaan (Niven, Zuckerman, &amp; Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan 5 ≤ 9 dan 0,00555 kurang dari 1/(45) ≈ 0,02222 sebelum menyimpulkan kelayakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena kedua syarat terpenuhi, 18/5 sah menurut batas dasar; angka ini sendiri belum membuktikan batas yang diperbaiki.</p>
  <h4>Batas Cakupan</h4><p>Tidak dibahas pengujian konvergen terbaik maupun identifikasi pola khusus bilangan. Kesimpulan terbatas pada kandidat 18/5.</p>
  <h4>Keterkaitan</h4><p>Pemisahan klaim ini menjaga transisi dari teorema dasar menuju teknik penghalusan tetap cermat.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah menyebut setiap kandidat yang lolos batas dasar sebagai hasil perbaikan pecahan lanjut.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Khinchin (1997). Sudut pandang: pencatat memusatkan perhatian pada perubahan ambang ketika Q berubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaitkan nilai Q dengan besarnya batas yang diuji. Kosakata kunci: ambang dan skala penyebut.</p>
  <h4>Poin bahasan</h4><p>Untuk α = √14 ≈ 3,74166, 15/4 memiliki galat 0,00834. Dengan Q = 11, diperoleh 1/(4 × 11) ≈ 0,02273, sehingga kandidat memenuhi batas.</p>
  <h4>Definisi &amp; notasi</h4><p>Ambang adalah nilai pembanding yang ditentukan oleh q dan Q. Skala penyebut memengaruhi besar kecilnya batas melalui hasil kali keduanya (Khinchin, 1997).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat q = 4, Q = 11, lalu hitung 1/(qQ) = 1/44 ≈ 0,02273; bandingkan dengan galat 0,00834.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena 4 ≤ 11 dan 0,00834 kurang dari 0,02273, hasil catatan menyatakan 15/4 lolos.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan ini tidak mengukur peningkatan terhadap pecahan sebelumnya. Fokusnya hanya pada ambang untuk satu pasangan q dan Q.</p>
  <h4>Keterkaitan</h4><p>Pencatatan ambang mempersiapkan latihan E yang membandingkan galat dengan batas pada nilai Q lain.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan uniknya ialah membulatkan 1/44 menjadi 0,00273 karena salah menempatkan angka nol desimal.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menyusun batas hampiran</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Rosen (2011). Sudut pandang: pelajar merangkai data menjadi pemeriksaan lengkap secara mandiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih penyusunan batas dan simpulan dari sebuah kandidat. Kosakata kunci: substitusi akhir dan ketelitian.</p>
  <h4>Poin bahasan</h4><p>Untuk α = √15 ≈ 3,87298, 31/8 memiliki galat 0,00202. Dengan Q = 13, hitung 1/(8 × 13) ≈ 0,00962 untuk batas pembanding.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan lengkap menggabungkan penyebut yang diizinkan dengan perbandingan galat. Ketelitian menyangkut konsistensi angka yang dibulatkan (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan q = 8 ≤ 13 dan nilai 1/(104) ≈ 0,00962; lalu uji apakah 0,00202 kurang dari batas tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Galat 0,00202 kurang dari 0,00962, maka 31/8 memenuhi batas Dirichlet pada Q = 13.</p>
  <h4>Batas Cakupan</h4><p>Latihan ini tidak meminta ekspansi pecahan lanjut atau pembuktian batas yang lebih kuat. Angka desimal dipakai sebagaimana diberikan.</p>
  <h4>Keterkaitan</h4><p>Latihan merangkum pemeriksaan pada bagian A sampai D dalam satu prosedur mandiri.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan yang perlu dihindari ialah memakai penyebut p = 31 dalam rumus batas, padahal q = 8.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Hubungan dengan konvergen</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan hubungan langsung antara pecahan solusi Teorema Dirichlet dan barisan konvergen p_k/q_k.</p>
  <details>
  <summary><h3>A. Contoh pembanding</h3></summary>
  <p><strong>Catatan:</strong> Kosakata kunci ialah konvergen dan galat mutlak; sudut pandangnya membandingkan jaminan umum Dirichlet dengan satu hampiran tertentu. Rujukan: Hardy & Wright (2008).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menilai apakah pecahan yang diberikan memenuhi batas Dirichlet, bukan sekadar tampak dekat.</p>
  <h4>Poin bahasan</h4><p>Untuk α = √11 ≈ 3.31662, pecahan 10/3 bernilai 3.33333 dan galatnya sekitar 0.01671. Karena 0.01671 kurang dari 1/(3 × 8) = 0.04167, contoh ini memenuhi batas yang diuji.</p>
  <h4>Definisi &amp; notasi</h4><p>Konvergen ialah pecahan yang muncul sebagai pendekatan tertentu dalam pecahan berlanjut; pada subbab ini istilah itu hanya menjadi pembanding bagi hampiran yang memenuhi batas (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung galat |α − p/q|, lalu bandingkan dengan 1/(qQ); untuk data ini, |√11 − 10/3| ≈ 0.01671 kurang dari 1/(3 × 8).</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan Q = 8, p/q = 10/3, dan α = √11, batasnya 1/(qQ) = 1/24 ≈ 0.04167, sedangkan galatnya sekitar 0.01671.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan ini hanya memastikan bahwa pecahan memenuhi batas numerik untuk nilai Q tersebut; pemeriksaan ini tidak membuktikan bahwa pecahan itu konvergen.</p>
  <h4>Keterkaitan</h4><p>Perbandingan ini menyiapkan pembaca untuk memeriksa hasil secara sistematis pada subbab B.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah menyebut setiap pecahan yang lolos batas sebagai konvergen, padahal status konvergen memerlukan struktur pecahan berlanjut.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Kosakata yang ditonjolkan ialah verifikasi dan penyebut; sudut pandangnya berupa audit hitungan dari nilai hampiran menuju batas. Rujukan: Niven, Zuckerman, & Montgomery (1991).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memeriksa konsistensi galat, penyebut, dan parameter Q sebelum menarik kesimpulan.</p>
  <h4>Poin bahasan</h4><p>Untuk √13 ≈ 3.60555 dan 18/5 = 3.6, galat sekitar 0.00555. Dengan Q = 10, batas 1/(5 × 10) = 0.02000, sehingga galat berada di bawah batas.</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi hasil ialah penghitungan ulang nilai pecahan, selisih terhadap α, dan batas yang bersesuaian dengan q serta Q (Niven, Zuckerman, &amp; Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan p/q = 18/5 = 3.6, lalu evaluasi |√13 − 3.6| ≈ 0.00555 kurang dari 1/(5 × 10) = 0.02000.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk Q = 10, q = 5, dan α = √13 ≈ 3.60555, perbandingan numeriknya ialah 0.00555 kurang dari 0.02000.</p>
  <h4>Batas Cakupan</h4><p>Pembulatan desimal membuat galat yang ditulis bersifat perkiraan; kesimpulan yang ketat memerlukan nilai atau interval yang cukup teliti.</p>
  <h4>Keterkaitan</h4><p>Langkah audit ini melanjutkan perbandingan pada A dan menjadi dasar pencatatan terstruktur pada C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah memakai Q sebagai penyebut pecahan, padahal batas memakai hasil kali qQ dan q di sini bernilai 5.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Kosakata utama ialah inferensi dan ketaksamaan; sudut pandangnya mengubah hasil hitung menjadi simpulan yang terbatas. Rujukan: Khinchin (1997).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menyusun simpulan yang menyebutkan tepat apa yang dibuktikan oleh perbandingan numerik.</p>
  <h4>Poin bahasan</h4><p>Untuk α = √14 ≈ 3.74166, pecahan 15/4 = 3.75 memiliki galat sekitar 0.00834. Batas dengan Q = 12 ialah 1/(4 × 12) ≈ 0.02083, sehingga data memenuhi ketaksamaan yang diperiksa.</p>
  <h4>Definisi &amp; notasi</h4><p>Simpulan terukur ialah pernyataan yang mengikuti perhitungan, tanpa meluaskan hasil menjadi klaim tentang semua hampiran α (Khinchin, 1997).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan |√14 − 15/4| ≈ 0.00834 dengan 1/(4 × 12) ≈ 0.02083; nilai pertama kurang dari nilai kedua.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil Q = 12 dan p/q = 15/4; galat sekitar 0.00834 kurang dari 1/(qQ) = 1/48 ≈ 0.02083.</p>
  <h4>Batas Cakupan</h4><p>Satu pasangan p dan q yang lolos tidak mengidentifikasi seluruh konvergen maupun menunjukkan keunikan hampiran.</p>
  <h4>Keterkaitan</h4><p>Simpulan pada C menjadi catatan ringkas yang dapat dibandingkan dengan rekaman hasil pada D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah menyimpulkan bahwa pecahan 15/4 adalah yang terbaik hanya karena galatnya lebih kecil daripada batas Dirichlet.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Kosakata yang digunakan ialah rekam hitung dan presisi; sudut pandangnya menekankan dokumentasi agar hasil dapat ditelusuri. Rujukan: Rosen (2011).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membangun catatan yang memuat parameter, pecahan, galat, dan batas dalam satu rekaman.</p>
  <h4>Poin bahasan</h4><p>Untuk √15 ≈ 3.87298, 31/8 = 3.875 dan galatnya sekitar 0.00202. Saat Q = 14, batas 1/(8 × 14) ≈ 0.00893, sehingga rekaman menunjukkan galat kurang dari batas.</p>
  <h4>Definisi &amp; notasi</h4><p>Rekaman hasil ialah ringkasan terstruktur atas masukan dan keluaran hitung yang memungkinkan pemeriksaan ulang (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat berurutan α, Q, p/q, |α − p/q|, lalu 1/(qQ); di sini 0.00202 kurang dari 1/112 ≈ 0.00893.</p>
  <h4>Contoh &amp; latihan</h4><p>Baris rekamnya memuat α = √15, Q = 14, p/q = 31/8, galat ≈ 0.00202, dan batas ≈ 0.00893.</p>
  <h4>Batas Cakupan</h4><p>Pembulatan 3.87298 hanya mendukung pemeriksaan desimal yang ditampilkan dan tidak menggantikan pembuktian simbolik.</p>
  <h4>Keterkaitan</h4><p>Format pencatatan ini memberi kerangka kerja bagi latihan menyusun batas hampiran pada E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah menyalin batas 1/(qQ) sebagai 1/(Q²), walaupun q pada data ini adalah 8.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menyusun batas hampiran</h3></summary>
  <p><strong>Catatan:</strong> Kosakata latihan ialah parameter bebas dan batas terhitung; sudut pandangnya meminta pembaca menyusun sendiri urutan pemeriksaan. Rujukan: Hardy & Wright (2008).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memasukkan Q dan q yang benar untuk memperoleh batas sebelum membandingkan galat.</p>
  <h4>Poin bahasan</h4><p>Untuk √17 ≈ 4.12311, 33/8 = 4.125 dan galatnya sekitar 0.00189. Dengan Q = 16, diperoleh 1/(8 × 16) = 0.00781 setelah pembulatan, sehingga galat kurang dari batas.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas hampiran dalam latihan ini ialah nilai 1/(qQ) yang dihitung dari penyebut pecahan dan pilihan Q (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun 1/(qQ) = 1/(8 × 16) = 1/128 ≈ 0.00781, kemudian uji |√17 − 33/8| ≈ 0.00189 kurang dari 0.00781.</p>
  <h4>Contoh &amp; latihan</h4><p>Masukkan Q = 16 dan p/q = 33/8; hasil batasnya 1/128 ≈ 0.00781, sedangkan galat numeriknya sekitar 0.00189.</p>
  <h4>Batas Cakupan</h4><p>Latihan ini menguji satu pecahan yang disediakan dan tidak meminta pencarian semua pecahan dengan penyebut paling besar 16.</p>
  <h4>Keterkaitan</h4><p>Penyusunan batas secara eksplisit pada E mendukung pertanyaan tentang keberadaan pecahan pada F.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah membulatkan 1/128 terlalu dini hingga angka pembulatan mengubah keputusan perbandingan.</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa keberadaan pecahan</h3></summary>
  <p><strong>Catatan:</strong> Kosakata yang dipakai ialah keberadaan dan saksi numerik; sudut pandangnya memisahkan contoh yang ditemukan dari pembuktian umum. Rujukan: Niven, Zuckerman, & Montgomery (1991).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menjelaskan bahwa satu pecahan yang memenuhi batas menjadi saksi bagi pemeriksaan numerik tertentu.</p>
  <h4>Poin bahasan</h4><p>Untuk √19 ≈ 4.35890, 61/14 ≈ 4.35714 dan galatnya sekitar 0.00176. Dengan Q = 18, batasnya 1/(14 × 18) ≈ 0.00397, sehingga pecahan tersebut lolos uji.</p>
  <h4>Definisi &amp; notasi</h4><p>Saksi numerik ialah pecahan tertentu yang melalui perhitungan memperlihatkan bahwa galatnya berada di bawah batas yang dipilih (Niven, Zuckerman, &amp; Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji saksi p/q = 61/14 melalui |√19 − 61/14| ≈ 0.00176 kurang dari 1/(14 × 18) ≈ 0.00397.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk Q = 18, pecahan 61/14 memberi galat sekitar 0.00176 dan batas sekitar 0.00397.</p>
  <h4>Batas Cakupan</h4><p>Contoh ini menguji pecahan yang telah diberikan; keberadaan pecahan untuk setiap bilangan dan Q berasal dari teorema, bukan dari satu contoh.</p>
  <h4>Keterkaitan</h4><p>Pembedaan antara saksi dan pernyataan umum mengantar pembaca ke pembahasan bilangan dengan hampiran sangat baik pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah menganggap q = 14 harus sama dengan Q = 18, padahal syarat pengujian hanya memakai q dalam batas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Bilangan dengan hampiran sangat baik</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas karakterisasi bilangan dengan hampiran rasional sangat baik beserta makna produk q²|α - p/q| yang kecil.</p>
  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Kosakata kunci ialah kualitas hampiran dan tolok ukur; sudut pandangnya menggunakan satu contoh untuk membedakan kedekatan dari klaim ekstrem. Rujukan: Khinchin (1997).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengukur mutu suatu hampiran dengan galat dan batas yang dinyatakan, bukan dengan kesan visual.</p>
  <h4>Poin bahasan</h4><p>Untuk √13 ≈ 3.60555, 18/5 = 3.6 memiliki galat sekitar 0.00555. Pada Q = 11, batas 1/(5 × 11) ≈ 0.01818, sehingga galat lebih kecil daripada batas.</p>
  <h4>Definisi &amp; notasi</h4><p>Hampiran sangat baik dalam pembahasan ini adalah sebutan perbandingan yang harus disertai tolok ukur numerik, bukan kategori mutlak (Khinchin, 1997).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung |√13 − 18/5| ≈ 0.00555 dan bandingkan dengan 1/(qQ) = 1/(5 × 11) ≈ 0.01818.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan Q = 11, pecahan 18/5 menyimpang sekitar 0.00555 dari √13, sementara batas yang dihitung ialah sekitar 0.01818.</p>
  <h4>Batas Cakupan</h4><p>Lolosnya batas Dirichlet tidak dengan sendirinya membuktikan bahwa bilangan memiliki hampiran luar biasa baik dalam pengertian asimtotik.</p>
  <h4>Keterkaitan</h4><p>Tolok ukur numerik ini menjadi acuan untuk memeriksa contoh kedua pada B.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah menafsirkan ungkapan sangat baik sebagai klasifikasi matematis yang sudah terbukti dari satu nilai Q.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Kosakata yang disorot ialah selisih terukur dan pembilang; sudut pandangnya berupa pemeriksaan ulang aritmetika pecahan. Rujukan: Rosen (2011).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memastikan nilai pecahan dan galatnya cocok sebelum membandingkannya dengan ambang.</p>
  <h4>Poin bahasan</h4><p>Untuk √14 ≈ 3.74166, 15/4 = 3.75 menghasilkan galat sekitar 0.00834. Batas pada Q = 13 ialah 1/(4 × 13) ≈ 0.01923, sehingga hasil memenuhi uji.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan hasil berarti mengonfirmasi nilai p/q, penyebut q, dan selisih mutlak secara terpisah (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena 15/4 = 3.75, diperoleh |√14 − 15/4| ≈ 0.00834 kurang dari 1/52 ≈ 0.01923.</p>
  <h4>Contoh &amp; latihan</h4><p>Gunakan α = √14, Q = 13, dan p/q = 15/4; galatnya sekitar 0.00834 dibandingkan batas sekitar 0.01923.</p>
  <h4>Batas Cakupan</h4><p>Angka desimal yang dicantumkan berfungsi sebagai verifikasi pendekatan dan ketelitiannya dibatasi oleh pembulatan.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan pada B menyediakan pola hitung yang dapat dirangkum menjadi simpulan pada C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah mengurangkan pecahan dari α tanpa nilai mutlak, lalu kehilangan tanda saat menghitung galat.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Kosakata utama ialah simpulan lokal dan ambang; sudut pandangnya menahan klaim agar sesuai dengan satu perhitungan. Rujukan: Hardy & Wright (2008).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca merumuskan simpulan yang hanya berlaku pada pecahan dan Q yang sedang ditelaah.</p>
  <h4>Poin bahasan</h4><p>Untuk √15 ≈ 3.87298 dan 31/8 = 3.875, galatnya sekitar 0.00202. Ketika Q = 15, batas 1/(8 × 15) ≈ 0.00833, jadi galat kurang dari ambang tersebut.</p>
  <h4>Definisi &amp; notasi</h4><p>Simpulan lokal menyatakan hasil uji bagi pasangan p, q dan nilai Q tertentu tanpa menggeneralisasikannya (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa |√15 − 31/8| ≈ 0.00202 kurang dari 1/(8 × 15) ≈ 0.00833.</p>
  <h4>Contoh &amp; latihan</h4><p>Pasangan √15 dan 31/8 lolos uji untuk Q = 15 karena 0.00202 kurang dari 0.00833.</p>
  <h4>Batas Cakupan</h4><p>Hasil ini tidak membandingkan 31/8 dengan semua pecahan lain yang mungkin memiliki penyebut paling besar 15.</p>
  <h4>Keterkaitan</h4><p>Simpulan terukur pada C membantu membentuk catatan ringkas untuk contoh D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah mengubah hasil satu pengujian menjadi pernyataan bahwa galat akan terus menurun untuk semua Q.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Kosakata yang digunakan ialah data pasangan dan notasi ringkas; sudut pandangnya mengutamakan keterlacakan angka. Rujukan: Niven, Zuckerman, & Montgomery (1991).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mencatat seluruh besaran secara konsisten agar hasil dapat dibandingkan dengan contoh lain.</p>
  <h4>Poin bahasan</h4><p>Untuk √17 ≈ 4.12311, 33/8 = 4.125 memiliki galat sekitar 0.00189. Pada Q = 17, batas 1/(8 × 17) ≈ 0.00735, sehingga catatan menunjukkan galat lebih kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Catatan numerik ialah susunan data α, Q, p/q, galat, dan batas dalam format yang dapat diaudit (Niven, Zuckerman, &amp; Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tuliskan 1/(qQ) = 1/(8 × 17) ≈ 0.00735, lalu bandingkan dengan |√17 − 33/8| ≈ 0.00189.</p>
  <h4>Contoh &amp; latihan</h4><p>Rekam √17, Q = 17, 33/8, galat sekitar 0.00189, serta batas sekitar 0.00735.</p>
  <h4>Batas Cakupan</h4><p>Pencatatan tersebut tidak menguji sifat hampiran untuk nilai Q lain dan tidak menetapkan keunikan pecahan.</p>
  <h4>Keterkaitan</h4><p>Format D merangkum perhitungan sebelum pemeriksaan keberadaan pecahan pada E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah mencatat 33/8 sebagai 33 ÷ 7 karena angka Q tertukar dengan penyebut q.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa keberadaan pecahan</h3></summary>
  <p><strong>Catatan:</strong> Kosakata kunci ialah pecahan saksi dan ambang terikat; sudut pandangnya membedakan uji contoh dari teorema eksistensi. Rujukan: Khinchin (1997).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menguji apakah pecahan yang tersedia menjadi saksi numerik bagi batas pada Q tertentu.</p>
  <h4>Poin bahasan</h4><p>Untuk √19 ≈ 4.35890, 61/14 ≈ 4.35714 mempunyai galat sekitar 0.00176. Dengan Q = 19, 1/(14 × 19) ≈ 0.00376, sehingga pecahan ini memenuhi perbandingan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pecahan saksi ialah kandidat p/q yang galatnya dihitung dan dibandingkan dengan ambang 1/(qQ) (Khinchin, 1997).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji |√19 − 61/14| ≈ 0.00176 kurang dari 1/(14 × 19) ≈ 0.00376.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk α = √19 dan Q = 19, pecahan 61/14 memberikan galat 0.00176 yang berada di bawah batas 0.00376.</p>
  <h4>Batas Cakupan</h4><p>Satu saksi yang diberikan tidak menjadi bukti mandiri bagi teorema eksistensi untuk seluruh bilangan riil.</p>
  <h4>Keterkaitan</h4><p>Pembedaan antara saksi dan teorema membuka jalan ke batas khusus bagi bilangan aljabar pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah menyamakan keberhasilan pecahan 61/14 dengan pembuktian bahwa pecahan itu satu-satunya yang memenuhi batas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Batas Liouville secara ringkas</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan batas bawah Liouville secara ringkas untuk bilangan aljabar berderajat d mulai dua.</p>
  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Kosakata kunci ialah bilangan aljabar dan pangkat penyebut; sudut pandangnya memperkenalkan batas Liouville tanpa mengidentikkannya dengan uji Dirichlet. Rujukan: Rosen (2011).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengenali bahwa batas Liouville membahas jenis bilangan dan bentuk galat yang berbeda dari pemeriksaan 1/(qQ).</p>
  <h4>Poin bahasan</h4><p>Untuk √14 ≈ 3.74166 dan 15/4 = 3.75, galatnya sekitar 0.00834; pada Q = 14, batas Dirichlet yang dibandingkan ialah 1/(4 × 14) ≈ 0.01786. Akar kuadrat bilangan bulat bukan kuadrat sempurna merupakan bilangan aljabar berderajat dua, sehingga pembahasan Liouville memerlukan konstanta dan pangkat penyebut tersendiri.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas Liouville menyatakan bahwa bagi bilangan aljabar irasional berderajat d terdapat konstanta positif yang menghalangi galat rasional menjadi sekecil orde 1/q pangkat d atau lebih kecil secara sewenang-wenang (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk contoh Dirichlet, |√14 − 15/4| ≈ 0.00834 kurang dari 1/(4 × 14) ≈ 0.01786; bentuk Liouville secara umum memakai |α − p/q| lebih dari c/q pangkat d untuk suatu c positif.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan Q = 14, p/q = 15/4 memberi galat sekitar 0.00834 di bawah 0.01786; angka ini menguji Dirichlet, bukan menghitung konstanta Liouville.</p>
  <h4>Batas Cakupan</h4><p>Contoh numerik ini tidak menentukan konstanta c dan tidak membuktikan batas Liouville bagi √14.</p>
  <h4>Keterkaitan</h4><p>Pemisahan dua jenis batas ini menyiapkan pemeriksaan yang lebih teliti pada subbab B.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah menyebut 1/(qQ) sebagai batas Liouville, padahal bentuk itu adalah batas hampiran Dirichlet.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Kosakata yang ditonjolkan ialah derajat aljabar dan pemeriksaan batas; sudut pandangnya menjaga agar hitungan contoh tidak disalahartikan sebagai penerapan penuh Liouville. Rujukan: Hardy & Wright (2008).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memeriksa contoh Dirichlet sambil mengidentifikasi informasi tambahan yang diperlukan untuk memakai batas Liouville.</p>
  <h4>Poin bahasan</h4><p>Untuk √15 ≈ 3.87298, 31/8 memberi galat sekitar 0.00202. Pada Q = 16, batas 1/(8 × 16) ≈ 0.00781, tetapi konstanta Liouville tidak diberikan oleh perhitungan tersebut.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan batas ialah pengujian ketaksamaan yang besaran dan asumsinya telah ditentukan secara jelas (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung |√15 − 31/8| ≈ 0.00202 kurang dari 1/128 ≈ 0.00781; penerapan Liouville juga membutuhkan c dan derajat d.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan Q = 16 dan q = 8, galat 0.00202 lolos dari batas Dirichlet 0.00781, sedangkan data ini belum memberi nilai c untuk batas Liouville.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini hanya memeriksa angka yang disediakan dan tidak menurunkan konstanta eksplisit bagi akar √15.</p>
  <h4>Keterkaitan</h4><p>Kebutuhan membedakan hasil numerik dan bentuk teoretis mengantar simpulan pada C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah menganggap satu galat yang lebih kecil daripada 1/(qQ) sudah memverifikasi ketaksamaan Liouville.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Kosakata utama ialah konsekuensi dan ruang lingkup; sudut pandangnya merumuskan simpulan tanpa mencampur dua teorema. Rujukan: Niven, Zuckerman, & Montgomery (1991).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membedakan simpulan numerik untuk satu pecahan dari pernyataan umum mengenai bilangan aljabar.</p>
  <h4>Poin bahasan</h4><p>Untuk √17 ≈ 4.12311, 33/8 memberi galat sekitar 0.00189. Saat Q = 18, batas Dirichlet 1/(8 × 18) ≈ 0.00694, sehingga contoh lolos uji itu, tetapi belum menyimpulkan batas Liouville.</p>
  <h4>Definisi &amp; notasi</h4><p>Simpulan yang sah ialah pernyataan yang mengikuti asumsi, data, dan bentuk batas yang benar-benar diperiksa (Niven, Zuckerman, &amp; Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan |√17 − 33/8| ≈ 0.00189 dengan 1/144 ≈ 0.00694; untuk Liouville, bentuk umumnya memakai konstanta c positif dan derajat aljabar d.</p>
  <h4>Contoh &amp; latihan</h4><p>Pasangan √17 dan 33/8 lolos uji Dirichlet untuk Q = 18 karena 0.00189 kurang dari 0.00694.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan ini tidak membandingkan galat untuk semua penyebut dan tidak menetapkan konstanta eksplisit bagi batas Liouville.</p>
  <h4>Keterkaitan</h4><p>Simpulan yang dibatasi ini menjadi bekal untuk membaca kasus dengan Q kecil pada D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah menganggap kesesuaian satu contoh dengan batas Dirichlet membuktikan semua ketaksamaan yang terkait aproksimasi.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Kosakata yang digunakan ialah nilai kecil parameter dan jejak hitung; sudut pandangnya menunjukkan pentingnya merekam Q secara tepat. Rujukan: Khinchin (1997).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menjaga agar catatan untuk Q kecil tidak tercampur dengan data contoh lain.</p>
  <h4>Poin bahasan</h4><p>Untuk √19 ≈ 4.35890 dan 13/3 ≈ 4.33333, galatnya sekitar 0.02557. Dengan Q = 5, batas 1/(3 × 5) ≈ 0.06667, sehingga galat kurang dari batas.</p>
  <h4>Definisi &amp; notasi</h4><p>Jejak hitung ialah catatan angka masukan dan operasi yang memungkinkan pembaca mengulang pemeriksaan (Khinchin, 1997).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat |√19 − 13/3| ≈ 0.02557 dan 1/(qQ) = 1/(3 × 5) ≈ 0.06667; nilai pertama kurang dari nilai kedua.</p>
  <h4>Contoh &amp; latihan</h4><p>Rekam α = √19, Q = 5, p/q = 13/3, galat sekitar 0.02557, serta batas sekitar 0.06667.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan ini memeriksa batas Dirichlet untuk data tersebut dan tidak menghasilkan konstanta Liouville.</p>
  <h4>Keterkaitan</h4><p>Catatan dengan parameter yang eksplisit mempermudah latihan batas hampiran pada E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah memakai Q = 19 dari nilai radikan, bukan Q = 5 yang dinyatakan dalam data.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menyusun batas hampiran</h3></summary>
  <p><strong>Catatan:</strong> Kosakata latihan ialah penggantian parameter dan pembatasan klaim; sudut pandangnya meminta pembaca menyusun sendiri uji numerik. Rujukan: Rosen (2011).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung batas dari q dan Q yang tersedia, lalu menyatakan batas makna hasilnya.</p>
  <h4>Poin bahasan</h4><p>Untuk √21 ≈ 4.58258, 32/7 ≈ 4.57143 mempunyai galat sekitar 0.01115. Dengan Q = 7, batasnya 1/(7 × 7) = 1/49 ≈ 0.02041, sehingga contoh memenuhi uji Dirichlet.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji batas hampiran ialah prosedur membandingkan galat mutlak dengan nilai ambang yang dihitung dari penyebut dan Q (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan q = 7, lalu hitung 1/(qQ) = 1/(7 × 7) = 1/49 ≈ 0.02041; galat |√21 − 32/7| ≈ 0.01115 kurang dari ambang.</p>
  <h4>Contoh &amp; latihan</h4><p>Gunakan α = √21, Q = 7, dan p/q = 32/7; galat sekitar 0.01115 berada di bawah batas sekitar 0.02041.</p>
  <h4>Batas Cakupan</h4><p>Latihan ini menguji satu pecahan dan tidak menentukan konstanta c dalam batas Liouville ataupun membuktikan teorema umum.</p>
  <h4>Keterkaitan</h4><p>Latihan menutup rangkaian dengan menegaskan kembali perbedaan antara batas numerik Dirichlet dan batas aljabar Liouville.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah menghapus pangkat dua pada penyebut ketika mengutip bentuk Liouville untuk bilangan aljabar berderajat dua.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Tafsiran hasil pada bilangan irasional</h2></summary>
<p><strong>Catatan:</strong> Bab ini menafsirkan konsekuensi ketaksamaan Dirichlet pada himpunan bilangan irasional dibandingkan rasional.</p>
  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Sudut pandang: membaca ketaksamaan sebagai jaminan galat, bukan sebagai nilai galat yang harus dicapai. Rujukan: Hardy & Wright (2008).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memeriksa satu pecahan terhadap batas teorema Dirichlet. Kosakata kunci: bilangan irasional, penyebut, galat mutlak.</p>
  <h4>Poin bahasan</h4><p>Untuk α=√15, p/q=31/8 merupakan contoh konkret yang memenuhi batas dengan Q=17. Pembilang dan penyebutnya adalah bilangan bulat, dengan q positif.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat mutlak ialah nilai mutlak selisih antara α dan p/q. Batas Dirichlet yang dipakai di sini ialah 1/(qQ), dengan 1 ≤ q ≤ Q (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung |α-p/q|, lalu bandingkan dengan 1/(qQ); untuk data ini 1/(8×17)=1/136≈0.00735.</p>
  <h4>Contoh &amp; latihan</h4><p>√15≈3.87298 dan 31/8=3.875, sehingga |√15-31/8|≈0.00202, kurang dari 0.00735. Jadi pecahan tersebut lolos pemeriksaan batas.</p>
  <h4>Batas Cakupan</h4><p>Contoh ini hanya membahas satu nilai α dan satu pilihan Q; ia tidak menyatakan 31/8 sebagai pecahan terbaik. Pembahasan pecahan terbaik berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Perbandingan numerik ini menjadi dasar pencatatan sistematis pada Bab 11. Ketelitian nilai desimal perlu cukup agar keputusan tidak berubah akibat pembulatan.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum yang khas ialah menyamakan 0.00735 dengan galat aktual. Angka itu adalah batas atas, sedangkan galat pada contoh hanya sekitar 0.00202.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Sudut pandang: audit aritmetika atas kandidat yang sudah diberikan. Rujukan: Niven, Zuckerman, & Montgomery (1991).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menguji apakah pecahan memenuhi ketaksamaan dan syarat penyebut. Kosakata kunci: kandidat, audit, ketaksamaan.</p>
  <h4>Poin bahasan</h4><p>Untuk α=√17, kandidat 33/8 harus diperiksa terhadap Q=19, bukan hanya dinilai dari kedekatan desimalnya. Penyebut 8 memang tidak melebihi 19.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan hasil adalah evaluasi terpisah atas syarat 1 ≤ q ≤ Q dan syarat galat. Kedua syarat tersebut tidak saling menggantikan (Niven, Zuckerman, &amp; Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Batasnya 1/(qQ)=1/(8×19)=1/152≈0.00658; galat yang diberikan ialah |√17-33/8|≈0.00189.</p>
  <h4>Contoh &amp; latihan</h4><p>√17≈4.12311 dan 33/8=4.125, sehingga galat sekitar 0.00189, kurang dari 0.00658. Kandidat memenuhi kedua pemeriksaan.</p>
  <h4>Batas Cakupan</h4><p>Kesimpulan ini berlaku untuk angka dan Q yang tercantum saja. Tidak dibahas pencarian seluruh pecahan yang mungkin.</p>
  <h4>Keterkaitan</h4><p>Audit ini menyiapkan pembaca untuk membedakan kolom galat dari kolom batas dalam tabel Bab 11. Keduanya patut diperhatikan secara terpisah.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum yang khas ialah memeriksa galat tetapi lupa memastikan q ≤ Q. Dalam contoh ini syarat penyebut benar, tetapi tetap harus ditulis sebagai pemeriksaan tersendiri.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Sudut pandang: menyusun simpulan terbatas dari perbandingan yang telah dihitung. Rujukan: Khinchin (1997).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan simpulan yang tepat tanpa menggeneralisasi satu contoh. Kosakata kunci: simpulan, jaminan, data.</p>
  <h4>Poin bahasan</h4><p>Pada α=√19, pecahan 13/3 memberikan galat yang lebih kecil daripada batas untuk Q=6. Simpulan yang sah adalah bahwa pasangan ini memenuhi ketaksamaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Simpulan terverifikasi menyatakan hasil yang langsung didukung oleh nilai galat dan batas. Simpulan itu tidak otomatis membuktikan keunikan atau keoptimalan pecahan (Khinchin, 1997).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan q=3 dan Q=6, 1/(qQ)=1/18≈0.05556; bandingkan nilai ini dengan |√19-13/3|≈0.02557.</p>
  <h4>Contoh &amp; latihan</h4><p>√19≈4.35890, sedangkan 13/3≈4.33333, sehingga galat sekitar 0.02557, kurang dari 0.05556. Karena 3 ≤ 6, syarat penyebut juga terpenuhi.</p>
  <h4>Batas Cakupan</h4><p>Simpulan hanya mencakup pemenuhan batas Dirichlet untuk data ini. Tidak ada klaim bahwa pecahan 13/3 paling dekat di antara semua kandidat.</p>
  <h4>Keterkaitan</h4><p>Pemisahan antara hasil dan klaim tambahan berguna ketika hasil dipindahkan ke tabel. Bab 11 menerapkan disiplin pencatatan tersebut.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum yang khas ialah menyebut kandidat yang lolos sebagai pecahan terbaik. Ketaksamaan yang terpenuhi tidak menetapkan peringkat terhadap kandidat lain.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Sudut pandang: membangun catatan hitung yang dapat diaudit kembali. Rujukan: Rosen (2011).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat merekam nilai pendekatan, galat, dan batas secara konsisten. Kosakata kunci: catatan, pembulatan, keterlacakan.</p>
  <h4>Poin bahasan</h4><p>Untuk α=√21, tuliskan Q=8 dan p/q=32/7 bersama nilai pendekatan dan hasil pemeriksaan. Catatan yang baik memungkinkan orang lain mengulang hitungannya.</p>
  <h4>Definisi &amp; notasi</h4><p>Catatan hasil ialah rekaman pasangan data dan operasi yang menghasilkan keputusan. Angka pendekatan perlu disertai penanda bahwa nilainya telah dibulatkan (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas yang diperoleh ialah 1/(7×8)=1/56≈0.01786; galat tercatat |√21-32/7|≈0.01115.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan √21≈4.58258 dan 32/7≈4.57143, galat sekitar 0.01115, kurang dari 0.01786. Maka catat status memenuhi, dengan q=7 ≤ Q=8.</p>
  <h4>Batas Cakupan</h4><p>Pembulatan desimal pada catatan ini tidak menggantikan pembuktian eksak jika selisih sangat dekat dengan batas. Contoh ini tidak membahas metode pembulatan bersertifikat.</p>
  <h4>Keterkaitan</h4><p>Format catatan menjadi pengantar langsung bagi kolom-kolom tabel pada Bab 11. Nilai yang sudah dicatat dapat dibandingkan tanpa mengulang uraian panjang.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum yang khas ialah menulis galat tanpa menyebut nilai pendekatan yang dipakai. Hal itu menyulitkan pemeriksaan ulang terhadap pembulatan.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menyusun batas hampiran</h3></summary>
  <p><strong>Catatan:</strong> Sudut pandang: latihan mandiri menyusun batas sebelum memberi keputusan. Rujukan: Hardy & Wright (2008).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memperoleh batas dari q dan Q, lalu membandingkannya dengan galat. Kosakata kunci: latihan, batas hampiran, substitusi.</p>
  <h4>Poin bahasan</h4><p>Gunakan α=√22, Q=10, dan p/q=47/10 sebagai latihan menyusun batas secara bertahap. Perhatikan bahwa q=10 sama dengan Q.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas hampiran dalam latihan ini adalah nilai 1/(qQ) yang dihitung dari penyebut kandidat dan parameter Q. Nilai tersebut bukan pendekatan baru bagi α (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi q=10 dan Q=10 menghasilkan 1/(10×10)=1/100=0.01000; galat yang tersedia ialah sekitar 0.00958.</p>
  <h4>Contoh &amp; latihan</h4><p>√22≈4.69042 dan 47/10=4.7, sehingga |√22-47/10|≈0.00958, kurang dari 0.01000. Kandidat memenuhi batas dengan selisih yang relatif kecil.</p>
  <h4>Batas Cakupan</h4><p>Karena galat dekat dengan batas, ketelitian angka desimal perlu diperhatikan. Latihan ini tidak membahas estimasi galat pembulatan secara formal.</p>
  <h4>Keterkaitan</h4><p>Latihan ini menghubungkan substitusi rumus dengan format tabel yang akan dipakai pada bab berikutnya. Peserta didik dapat menyalin hasilnya ke kolom batas dan galat.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum yang khas ialah menghitung 1/Q² lalu menganggapnya selalu sama dengan 1/(qQ). Keduanya sama pada contoh ini hanya karena q=Q.</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa keberadaan pecahan</h3></summary>
  <p><strong>Catatan:</strong> Sudut pandang: menguji keberadaan kandidat tertentu, bukan mencari semua kandidat. Rujukan: Niven, Zuckerman, & Montgomery (1991).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memastikan bahwa sebuah pecahan memenuhi batas yang diminta. Kosakata kunci: keberadaan, kandidat, syarat penyebut.</p>
  <h4>Poin bahasan</h4><p>Untuk √23, kandidat 24/5 diuji dengan Q=12. Pemeriksaan ini menunjukkan keberadaan satu pecahan yang memenuhi syarat.</p>
  <h4>Definisi &amp; notasi</h4><p>Pernyataan keberadaan menyatakan bahwa setidaknya satu objek memenuhi kondisi. Pernyataan itu berbeda dari penentuan semua objek yang memenuhi kondisi (Niven, Zuckerman, &amp; Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena q=5, batasnya 1/(5×12)=1/60≈0.01667; nilai galat ialah |√23-24/5|≈0.00417.</p>
  <h4>Contoh &amp; latihan</h4><p>√23≈4.79583 dan 24/5=4.8, sehingga galat sekitar 0.00417, kurang dari 0.01667; selain itu 5 ≤ 12. Jadi kandidat ini memberikan contoh keberadaan.</p>
  <h4>Batas Cakupan</h4><p>Hasil hanya memastikan kandidat 24/5 lolos, bukan bahwa kandidat lain tidak ada. Penentuan daftar lengkap tidak termasuk cakupan.</p>
  <h4>Keterkaitan</h4><p>Cara menyatakan keberadaan secara terbatas membantu pembaca menafsirkan teorema tanpa klaim berlebihan. Tabel Bab 11 dapat menyimpan contoh semacam ini.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum yang khas ialah mengartikan satu kandidat yang lolos sebagai satu-satunya kandidat. Pemeriksaan yang dilakukan tidak membandingkan seluruh pecahan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Tabel hampiran hasil teorema</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun tata letak tabel hampiran hasil Teorema Dirichlet beserta verifikasi batas galat di setiap baris.</p>
  <details>
  <summary><h3>A. Kolom bilangan</h3></summary>
  <p><strong>Catatan:</strong> Sudut pandang: merancang identitas kolom agar isi tabel terbaca tanpa tafsir ganda. Rujukan: Khinchin (1997).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengenali informasi bilangan irasional yang menjadi objek pendekatan. Kosakata kunci: kolom, radikan, nilai pendekatan.</p>
  <h4>Poin bahasan</h4><p>Kolom bilangan memuat α dan nilai desimal pendekatannya, bukan pecahan pembanding atau galat. Contoh entri objek adalah √17≈4.12311.</p>
  <h4>Definisi &amp; notasi</h4><p>Kolom bilangan mengidentifikasi nilai yang hendak dihampiri. Nilai desimal bersifat pendekatan dan perlu dibedakan dari bentuk eksak √17 (Khinchin, 1997).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk baris ini, informasi batas dapat ditambahkan sebagai 1/(qQ); jika memakai pecahan sah 4/1 dengan Q=5, batasnya 1/(1×5)=0.20000.</p>
  <h4>Contoh &amp; latihan</h4><p>Data kandidat 21/5 memiliki galat |√17-21/5|≈0.07689, tetapi batasnya 1/(5×5)=0.04000, sehingga kandidat itu tidak memenuhi batas. Pecahan 4/1 memiliki galat sekitar 0.12311, kurang dari 0.20000 dan penyebutnya paling besar 5.</p>
  <h4>Batas Cakupan</h4><p>Contoh ini berfokus pada pengisian dan pembacaan kolom bilangan, bukan pembuktian teorema. Nilai desimal √17 ditampilkan hingga lima angka di belakang koma.</p>
  <h4>Keterkaitan</h4><p>Kolom bilangan menjadi acuan untuk mengisi kolom pecahan dan galat pada subbab berikutnya. Tanpa identifikasi α, angka galat kehilangan objek pembandingnya.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum yang khas ialah memasukkan nilai pecahan ke kolom bilangan. Akibatnya, pembaca tidak dapat membedakan objek yang dihampiri dari hampiran.</p>
  </details>
  <details>
  <summary><h3>B. Kolom pecahan hampiran</h3></summary>
  <p><strong>Catatan:</strong> Sudut pandang: menguraikan isi pecahan sebagai pembilang dan penyebut yang dapat diuji. Rujukan: Rosen (2011).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengisi kolom p/q dan memeriksa batas penyebutnya. Kosakata kunci: pembilang, penyebut, pecahan hampiran.</p>
  <h4>Poin bahasan</h4><p>Pada baris √19, pecahan 13/3 menjadi kandidat hampiran dengan Q=7. Pecahan ditulis lengkap agar nilai q tidak tersamar.</p>
  <h4>Definisi &amp; notasi</h4><p>Kolom pecahan hampiran mencatat rasio p/q dengan p bilangan bulat dan q bilangan bulat positif. Syarat tabel ini ialah q paling besar Q (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk p/q=13/3, diperoleh q=3 ≤ 7 dan 1/(qQ)=1/(3×7)=1/21≈0.04762.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan √19≈4.35890, galat |√19-13/3|≈0.02557, kurang dari batas 0.04762. Baris tabel mencatat √19, 13/3, Q=7, galat, dan status memenuhi.</p>
  <h4>Batas Cakupan</h4><p>Pencatatan tidak menyederhanakan pembahasan menjadi algoritma pencarian pecahan. Fokusnya ialah menampilkan kandidat yang telah diberikan.</p>
  <h4>Keterkaitan</h4><p>Kolom ini berpasangan dengan kolom bilangan pada subbab A dan menyediakan masukan untuk kolom pemeriksaan. Bab ini tidak membahas pecahan terbaik.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum yang khas ialah menukar posisi p dan q sehingga pecahan berubah makna. Menulis pembilang serta penyebut secara terpisah mencegah kekeliruan itu.</p>
  </details>
  <details>
  <summary><h3>C. Contoh pengisian</h3></summary>
  <p><strong>Catatan:</strong> Sudut pandang: memperagakan satu baris tabel dari data mentah hingga status akhir. Rujukan: Hardy & Wright (2008).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengisi semua informasi untuk satu kandidat secara berurutan. Kosakata kunci: baris data, status, perbandingan.</p>
  <h4>Poin bahasan</h4><p>Gunakan data √21≈4.58258, Q=9, dan 32/7 sebagai latihan pengisian lengkap. Pastikan setiap kolom merujuk pada baris yang sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Baris tabel lengkap memuat objek, parameter Q, pecahan, galat, batas, dan hasil pemeriksaan. Status memenuhi diberikan hanya setelah semua syarat dicek (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas ialah 1/(7×9)=1/63≈0.01587, sedangkan galat yang diberikan sekitar 0.01115.</p>
  <h4>Contoh &amp; latihan</h4><p>Isi baris dengan √21; Q=9; p/q=32/7; galat 0.01115; batas 0.01587; status memenuhi, sebab 7 ≤ 9 dan galat kurang dari batas.</p>
  <h4>Batas Cakupan</h4><p>Pengisian ini mengandalkan pendekatan desimal yang tersedia. Tabel tidak menggantikan argumentasi teoretis yang menjamin keberadaan pecahan.</p>
  <h4>Keterkaitan</h4><p>Contoh lengkap ini menjadi pola pemeriksaan isi, bukan templat kalimat untuk subbab lain. Perbandingan kolom yang sama juga dipakai saat mengaudit data.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum yang khas ialah menyalin batas dari baris sebelumnya ketika Q berubah. Perhitungan 1/(qQ) harus dilakukan ulang untuk setiap baris.</p>
  </details>
  <details>
  <summary><h3>D. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Sudut pandang: menggunakan tabel sebagai alat audit, termasuk untuk menemukan kandidat yang gagal. Rujukan: Niven, Zuckerman, & Montgomery (1991).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menandai hasil sebagai memenuhi atau tidak memenuhi berdasarkan dua syarat. Kosakata kunci: audit, gagal, validasi.</p>
  <h4>Poin bahasan</h4><p>Untuk √22 dengan Q=11, pecahan 47/10 memiliki q=10 yang tidak melebihi Q. Namun, syarat galat perlu diperiksa secara mandiri.</p>
  <h4>Definisi &amp; notasi</h4><p>Validasi tabel memeriksa syarat penyebut dan perbandingan galat terhadap batas. Baris yang gagal salah satu syarat tidak boleh ditandai memenuhi (Niven, Zuckerman, &amp; Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas kandidat 47/10 ialah 1/(10×11)=1/110≈0.00909, sedangkan galatnya sekitar 0.00958.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena 0.00958 lebih dari 0.00909, 47/10 tidak memenuhi batas untuk Q=11. Sebagai pembanding yang lolos, 14/3 memiliki q=3 dan galat |√22-14/3|≈0.02375, kurang dari 1/33≈0.03030.</p>
  <h4>Batas Cakupan</h4><p>Kegagalan kandidat 47/10 tidak membantah teorema, sebab teorema menjamin keberadaan suatu pecahan, bukan keberhasilan setiap pecahan. Pembahasan pencarian kandidat lain dibatasi pada pembanding yang dicantumkan.</p>
  <h4>Keterkaitan</h4><p>Audit negatif ini melengkapi contoh positif pada subbab C. Tabel yang baik merekam kegagalan dengan jelas, bukan menyembunyikannya.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum yang khas ialah menganggap semua pecahan dengan q ≤ Q otomatis memenuhi batas galat. Syarat penyebut saja tidak cukup.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa keberadaan pecahan</h3></summary>
  <p><strong>Catatan:</strong> Sudut pandang: membaca baris tabel sebagai saksi bahwa setidaknya satu kandidat tersedia. Rujukan: Khinchin (1997).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan kesimpulan keberadaan berdasarkan baris yang lolos. Kosakata kunci: saksi, keberadaan, hasil tabel.</p>
  <h4>Poin bahasan</h4><p>Untuk √23 dan Q=13, pecahan 24/5 dapat dicatat sebagai saksi yang memenuhi batas. Nilai penyebutnya 5, sehingga tidak melebihi Q.</p>
  <h4>Definisi &amp; notasi</h4><p>Saksi keberadaan adalah satu pecahan konkret yang memenuhi syarat teorema. Saksi tidak harus menjadi satu-satunya atau yang paling baik (Khinchin, 1997).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung 1/(5×13)=1/65≈0.01538; galat |√23-24/5|≈0.00417.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena 0.00417 kurang dari 0.01538 dan 5 ≤ 13, baris √23, 24/5, Q=13 dapat diberi status memenuhi. Tabel dengan demikian memuat saksi keberadaan yang dapat diperiksa.</p>
  <h4>Batas Cakupan</h4><p>Kesimpulan berhenti pada keberadaan satu pecahan. Tidak ditentukan jumlah seluruh pecahan yang memenuhi syarat.</p>
  <h4>Keterkaitan</h4><p>Pembacaan ini menghubungkan bentuk tabel dengan makna teorema: satu baris sah dapat menjadi bukti numerik untuk satu kasus tertentu. Pernyataan umum teorema tetap memerlukan pembuktian umum.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum yang khas ialah menyimpulkan teorema universal hanya dari satu baris tabel. Baris tersebut memeriksa satu kasus, bukan semua bilangan irasional.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan umum aproksimasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan kesalahan umum seperti menukar penyebut q dengan ambang Q atau menganggap p/q Dirichlet selalu tunggal.</p>
  <details>
  <summary><h3>A. Mengabaikan syarat penyebut</h3></summary>
  <p><strong>Catatan:</strong> Sudut pandang: mendiagnosis kekeliruan syarat domain sebelum menilai kedekatan. Rujukan: Rosen (2011).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami bahwa batas galat terikat pada q yang memenuhi ketentuan. Kosakata kunci: syarat penyebut, domain, pemeriksaan awal.</p>
  <h4>Poin bahasan</h4><p>Untuk √19, Q=8, dan 35/8, nilai q=8 memenuhi syarat penyebut. Namun, galat kandidat sedikit lebih besar daripada batas yang tercantum.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat penyebut pada bentuk teorema ini ialah 1 ≤ q ≤ Q. Kegagalan syarat tersebut membuat penerapan teorema tidak sah, terlepas dari kecilnya galat (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Batasnya 1/(8×8)=1/64=0.015625, sedangkan galat yang diberikan sekitar 0.01610.</p>
  <h4>Contoh &amp; latihan</h4><p>Data √19≈4.35890 dan 35/8=4.375 menghasilkan galat sekitar 0.01610, lebih dari 0.01562; kandidat ini tidak lolos batas. Walaupun q=8 tidak melanggar syarat penyebut, kedua pemeriksaan tetap harus dipisahkan.</p>
  <h4>Batas Cakupan</h4><p>Contoh ini mengoreksi kekeliruan pemeriksaan, bukan membuktikan bahwa tidak ada pecahan lain yang memenuhi teorema. Pembuktian keberadaan umum berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Diagnosis ini menjadi dasar untuk membedakan syarat penyebut dari syarat galat pada subbab berikutnya. Pemeriksaan berurutan mengurangi kesimpulan keliru.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum yang khas ialah hanya menghitung selisih dan lupa mencatat q ≤ Q. Pada data ini syarat penyebut terpenuhi, tetapi kandidat tetap gagal karena galatnya.</p>
  </details>
  <details>
  <summary><h3>B. Salah menafsirkan galat relatif</h3></summary>
  <p><strong>Catatan:</strong> Sudut pandang: membedakan ukuran selisih absolut dari ukuran yang dinormalisasi. Rujukan: Hardy & Wright (2008).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengenali bahwa ketaksamaan yang dipakai menggunakan galat mutlak. Kosakata kunci: galat mutlak, galat relatif, normalisasi.</p>
  <h4>Poin bahasan</h4><p>Untuk α=√21 dan p/q=32/7, teorema membandingkan selisih langsung dengan 1/(qQ). Membagi selisih dengan α menghasilkan ukuran lain.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat mutlak ialah |α-p/q|, sedangkan galat relatif membagi galat mutlak dengan |α|. Keduanya tidak boleh dipertukarkan dalam pemeriksaan batas (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan Q=10, batas mutlak ialah 1/(7×10)=1/70≈0.01429; galat mutlak yang diberikan ialah 0.01115.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk √21≈4.58258, galat relatif kira-kira 0.01115/4.58258≈0.00243, tetapi pemeriksaan teorema tetap memakai 0.01115, yang kurang dari 0.01429.</p>
  <h4>Batas Cakupan</h4><p>Contoh hanya membedakan dua definisi galat dan tidak membahas teori galat relatif untuk pengukuran. Penyebut normalisasi tidak mengubah rumus batas Dirichlet yang sedang dipakai.</p>
  <h4>Keterkaitan</h4><p>Pembedaan ini menjelaskan mengapa kolom galat pada tabel harus diberi nama secara tepat. Bab 11 menggunakan nilai mutlak sebagai besaran pembanding.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum yang khas ialah membandingkan galat relatif 0.00243 dengan batas mutlak 0.01429 seolah keduanya berasal dari ukuran yang sama. Perbandingan sah harus memakai jenis galat yang sesuai.</p>
  </details>
  <details>
  <summary><h3>C. Memakai satu hampiran sebagai bukti umum</h3></summary>
  <p><strong>Catatan:</strong> Sudut pandang: membatasi kekuatan bukti numerik satu kasus. Rujukan: Niven, Zuckerman, & Montgomery (1991).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan ilustrasi numerik dari pembuktian teorema umum. Kosakata kunci: ilustrasi, generalisasi, bukti.</p>
  <h4>Poin bahasan</h4><p>Data √22 dengan Q=12 dan 47/10 memberi contoh yang justru gagal memenuhi batas. Satu hasil demikian tidak membuktikan atau membantah pernyataan umum.</p>
  <h4>Definisi &amp; notasi</h4><p>Bukti umum mencakup semua objek yang dinyatakan dalam teorema melalui argumen logis. Contoh numerik hanya menguji kasus tertentu (Niven, Zuckerman, &amp; Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk q=10 dan Q=12, batasnya 1/(10×12)=1/120≈0.00833; galat 47/10 sekitar 0.00958, lebih dari batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan √22≈4.69042, pecahan 47/10=4.7 memiliki galat sekitar 0.00958, sehingga gagal untuk Q=12. Hasil ini hanya menolak kandidat tersebut pada parameter itu, bukan teorema Dirichlet.</p>
  <h4>Batas Cakupan</h4><p>Tidak dicari kandidat pengganti dan tidak disajikan pembuktian teorema. Fokusnya ialah ruang lingkup kesimpulan dari satu hitungan.</p>
  <h4>Keterkaitan</h4><p>Pembedaan ini menyiapkan pembaca untuk memperbaiki laporan dengan klaim yang sepadan dengan bukti. Subbab D mengarahkan cara menyusun pemeriksaan lebih disiplin.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum yang khas ialah menganggap satu pecahan yang gagal sebagai sanggahan terhadap jaminan keberadaan. Teorema tidak menyatakan setiap pecahan kandidat akan berhasil.</p>
  </details>
  <details>
  <summary><h3>D. Cara memperbaiki</h3></summary>
  <p><strong>Catatan:</strong> Sudut pandang: mengubah kesalahan hitung menjadi prosedur pemeriksaan yang dapat diulang. Rujukan: Khinchin (1997).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyusun urutan kerja yang memisahkan data, batas, dan keputusan. Kosakata kunci: prosedur, verifikasi, koreksi.</p>
  <h4>Poin bahasan</h4><p>Untuk √23, Q=14, dan 24/5, tulis dahulu nilai α dan pecahan, kemudian hitung q, galat, serta batas. Urutan ini mengurangi risiko mencampur syarat.</p>
  <h4>Definisi &amp; notasi</h4><p>Prosedur verifikasi adalah rangkaian pemeriksaan yang menghasilkan keputusan yang dapat ditelusuri. Keputusan memenuhi memerlukan q ≤ Q sekaligus galat kurang dari batas (Khinchin, 1997).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung q=5, lalu 1/(5×14)=1/70≈0.01429; bandingkan dengan galat yang diberikan, sekitar 0.00417.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena 5 ≤ 14 dan 0.00417 kurang dari 0.01429, 24/5 lolos. Catatan koreksi sebaiknya menyimpan kedua pemeriksaan, bukan hanya kata memenuhi.</p>
  <h4>Batas Cakupan</h4><p>Prosedur ini ditujukan untuk verifikasi angka yang sudah tersedia, bukan algoritma pencarian atau pembuktian semua kasus. Pembulatan perlu dicermati apabila kedua nilai hampir sama.</p>
  <h4>Keterkaitan</h4><p>Langkah-langkah ini menyatukan kebiasaan audit dari Bab 10 dan format tabel dari Bab 11. Hasilnya dapat diperiksa ulang oleh pembaca lain.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum yang khas ialah membulatkan batas terlalu kasar sebelum membuat keputusan. Simpan pecahan eksak 1/70 sampai tahap perbandingan bila nilai berdekatan.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Sudut pandang: mengutamakan jejak data yang jujur, termasuk angka pendekatan dan keputusan. Rujukan: Rosen (2011).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuat catatan yang memungkinkan perhitungan direproduksi. Kosakata kunci: rekaman, presisi, transparansi.</p>
  <h4>Poin bahasan</h4><p>Untuk √26, Q=16, dan 51/10, catat nilai galat bersama batas serta syarat penyebut. Angka kecil tidak boleh disajikan tanpa asal perhitungannya.</p>
  <h4>Definisi &amp; notasi</h4><p>Catatan yang dapat direproduksi menyebut nilai masukan, rumus yang digunakan, pembulatan, dan hasil perbandingan. Bentuk ini membantu menemukan salah salin (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Batasnya 1/(10×16)=1/160=0.00625; galat yang diberikan ialah |√26-51/10|≈0.00098.</p>
  <h4>Contoh &amp; latihan</h4><p>√26≈5.09902 dan 51/10=5.1, sehingga galat sekitar 0.00098, kurang dari 0.00625; q=10 ≤ 16. Rekaman dapat ditutup dengan status memenuhi dan presisi desimal yang digunakan.</p>
  <h4>Batas Cakupan</h4><p>Contoh ini memakai nilai pendekatan yang dibulatkan hingga lima angka di belakang koma. Tidak dibahas teknik sertifikasi numerik berpresisi tinggi.</p>
  <h4>Keterkaitan</h4><p>Pencatatan transparan menutup rangkaian dari tafsir hasil hingga pemeriksaan kesalahan. Catatan yang lengkap dapat dipindahkan ke tabel tanpa kehilangan konteks.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum yang khas ialah menuliskan 0.00098 sebagai nilai eksak. Tanda pendekatan perlu dipertahankan karena √26 ditampilkan dalam bentuk desimal terbatas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan batas galat</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan latihan menghitung dan memverifikasi batas galat 1/(qQ) dan 1/q² untuk berbagai nilai Q.</p>
  <details>
  <summary><h3>A. Soal bilangan irasional</h3></summary>
  <p><strong>Catatan:</strong> Latihan menilai galat hampiran irasional dengan sudut pandang perbandingan numerik; rujukan: Hardy & Wright (2008).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menguji apakah pecahan yang diberikan memenuhi batas Dirichlet untuk Q tertentu.</p>
  <h4>Poin bahasan</h4><p>√21 tidak rasional, sedangkan 32/7 adalah hampiran yang harus diperiksa terhadap ambang 1/(qQ).</p>
  <h4>Definisi &amp; notasi</h4><p>Galat mutlak ialah nilai mutlak selisih antara bilangan sasaran dan pecahan hampiran (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk q paling besar Q, uji |α − p/q| kurang dari atau sama dengan 1/(qQ); di sini 1/(7 × 11) = 1/77 ≈ 0,01299.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan α = √21 ≈ 4,58258 dan p/q = 32/7 ≈ 4,57143, galatnya sekitar 0,01115, kurang dari 0,01299.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan ini hanya menilai pecahan 32/7, bukan mencari semua pecahan yang memenuhi teorema.</p>
  <h4>Keterkaitan</h4><p>Hasilnya menjadi latihan dasar sebelum membandingkan pecahan dengan penyebut yang lebih beragam pada subbab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Jangan membulatkan galat ke atas sebelum membandingkan; pembulatan dini dapat mengaburkan selisih kecil terhadap ambang.</p>
  </details>
  <details>
  <summary><h3>B. Soal bilangan rasional</h3></summary>
  <p><strong>Catatan:</strong> Fokusnya ialah membedakan bilangan sasaran dari wakil pecahan yang dipakai untuk pengujian; rujukan: Niven, Zuckerman, & Montgomery (1991).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan batas galat tanpa menyimpulkan bahwa setiap pecahan yang diberikan merupakan pecahan terbaik.</p>
  <h4>Poin bahasan</h4><p>Walaupun √22 irasional, nilai desimalnya dapat diuji terhadap pecahan 61/13 dengan Q = 13.</p>
  <h4>Definisi &amp; notasi</h4><p>Penyebut q adalah bilangan positif pada bentuk p/q dan harus memenuhi q paling besar Q dalam penerapan batas ini (Niven, Zuckerman, &amp; Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambang yang diperiksa ialah 1/(13 × 13) = 1/169 ≈ 0,00592, dengan q = 13.</p>
  <h4>Contoh &amp; latihan</h4><p>√22 ≈ 4,69042 dan 61/13 ≈ 4,69231, sehingga galatnya sekitar 0,00189, kurang dari 0,00592.</p>
  <h4>Batas Cakupan</h4><p>Contoh ini menguji satu pecahan berpenyebut 13 dan tidak membuktikan keunikan hampiran tersebut.</p>
  <h4>Keterkaitan</h4><p>Perhatian pada syarat penyebut menghubungkan pengujian ini dengan prinsip pemilihan Q pada teorema.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyebut √22 rasional hanya karena tersedia desimal pendek; tanda pendekatan desimal tidak mengubah sifat bilangan.</p>
  </details>
  <details>
  <summary><h3>C. Soal campuran</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengambil sudut pandang pemeriksa soal yang harus mengurai data dan memilih uji yang relevan; rujukan: Khinchin (1997).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memasangkan nilai galat dengan ambang yang dibentuk oleh q dan Q.</p>
  <h4>Poin bahasan</h4><p>Pada pecahan 24/5, penyebut kecil membuat ambang untuk Q = 15 mudah dihitung langsung.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas Dirichlet dalam latihan ini adalah kuantitas 1/(qQ) yang menjadi pembanding bagi galat mutlak (Khinchin, 1997).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung qQ = 5 × 15 = 75, maka 1/(qQ) = 1/75 ≈ 0,01333.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk √23 ≈ 4,79583 dan 24/5 = 4,8, galatnya sekitar 0,00417, kurang dari 0,01333.</p>
  <h4>Batas Cakupan</h4><p>Langkah ini tidak membahas cara memperoleh pecahan melalui algoritma atau pecahan berlanjut.</p>
  <h4>Keterkaitan</h4><p>Perhitungan qQ menjadi bekal bagi pembahasan yang menelaah urutan keputusan secara lebih eksplisit.</p>
  <h4>Kesalahan umum</h4><p>Jangan memakai Q sebagai penyebut pecahan; q tetap 5, sedangkan Q hanya batas atas penyebut yang diizinkan.</p>
  </details>
  <details>
  <summary><h3>D. Pembahasan</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan menelusuri verifikasi dari data hingga keputusan akhir; rujukan: Rosen (2011).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjelaskan mengapa satu pasangan p, q lolos uji batas galat.</p>
  <h4>Poin bahasan</h4><p>Pecahan 51/10 mempunyai penyebut 10 yang tidak melampaui Q = 17.</p>
  <h4>Definisi &amp; notasi</h4><p>Kelayakan pada contoh berarti syarat penyebut terpenuhi dan galat tidak melebihi ambang yang dihitung (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Nilai ambang ialah 1/(10 × 17) = 1/170 ≈ 0,00588.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan √26 ≈ 5,09902 dan 51/10 = 5,1, galatnya sekitar 0,00098, kurang dari 0,00588.</p>
  <h4>Batas Cakupan</h4><p>Kesimpulan hanya berlaku pada data hampiran yang tercantum, bukan pada seluruh bilangan irasional.</p>
  <h4>Keterkaitan</h4><p>Urutan cek penyebut lalu galat menyiapkan pembaca menyusun prosedur mandiri pada bagian E.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyatakan galat tepat 0,00098; angka itu hasil pembulatan, sehingga keputusan sebaiknya mempertimbangkan nilai tak dibulatkan.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menyusun batas hampiran</h3></summary>
  <p><strong>Catatan:</strong> Latihan ini menempatkan peserta sebagai penyusun laporan numerik yang harus mencatat ambang lebih dahulu; rujukan: Hardy & Wright (2008).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca sanggup membangun sendiri batas 1/(qQ) sebelum menilai pecahan.</p>
  <h4>Poin bahasan</h4><p>Untuk p/q = 70/13 dan Q = 19, penyebut 13 memenuhi syarat karena paling besar 19.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas hampiran ialah toleransi galat yang dihitung dari pasangan penyebut dan batas penyebut, bukan dari pembilang (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>1/(qQ) = 1/(13 × 19) = 1/247 ≈ 0,00405.</p>
  <h4>Contoh &amp; latihan</h4><p>√29 ≈ 5,38516 dan 70/13 ≈ 5,38462, sehingga galat sekitar 0,00055, kurang dari 0,00405.</p>
  <h4>Batas Cakupan</h4><p>Pembulatan nilai akar dan pecahan desimal hanya dipakai untuk pemeriksaan latihan, bukan sebagai bukti umum.</p>
  <h4>Keterkaitan</h4><p>Penyusunan ambang secara mandiri mengantar ke pertanyaan apakah pecahan yang sesuai selalu tersedia.</p>
  <h4>Kesalahan umum</h4><p>Jangan menghitung 1/(pQ); pembilang 70 tidak masuk ke rumus batas.</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa keberadaan pecahan</h3></summary>
  <p><strong>Catatan:</strong> Sudut pandangnya ialah pemeriksaan kelayakan dalam kasus batas Q yang kecil; rujukan: Niven, Zuckerman, & Montgomery (1991).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengecek apakah contoh memenuhi syarat penyebut dan batas galat sekaligus.</p>
  <h4>Poin bahasan</h4><p>Pecahan 28/5 memiliki q = 5, yang masih paling kecil daripada atau sama dengan Q = 6.</p>
  <h4>Definisi &amp; notasi</h4><p>Keberadaan pecahan yang memenuhi kriteria berarti sekurang-kurangnya satu pilihan p/q lolos kedua pemeriksaan (Niven, Zuckerman, &amp; Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk data ini, 1/(qQ) = 1/(5 × 6) = 1/30 ≈ 0,03333.</p>
  <h4>Contoh &amp; latihan</h4><p>√31 ≈ 5,56776 dan 28/5 = 5,6, dengan galat sekitar 0,03224, kurang dari 0,03333.</p>
  <h4>Batas Cakupan</h4><p>Contoh menunjukkan satu pecahan yang lolos, tetapi tidak menghitung banyaknya pecahan yang mungkin.</p>
  <h4>Keterkaitan</h4><p>Uji ganda ini merangkum keterampilan bab sebelum teorema diterapkan pada soal baru.</p>
  <h4>Kesalahan umum</h4><p>Jangan menganggap galat yang dekat dengan ambang otomatis gagal; bandingkan nilainya secara cermat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan menerapkan teorema</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih penerapan prinsip sangkar burung dan Teorema Dirichlet pada pasangan (α, Q) yang bervariasi.</p>
  <details>
  <summary><h3>A. Soal penyebut kecil</h3></summary>
  <p><strong>Catatan:</strong> Pembaca berperan sebagai pemilih hampiran berpenyebut relatif kecil; rujukan: Khinchin (1997).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa pecahan dengan q lebih kecil daripada Q tanpa mengubah rumus teorema.</p>
  <h4>Poin bahasan</h4><p>Pecahan 61/13 diuji dengan Q = 14, sehingga masih tersedia satu tingkat kelonggaran pada penyebut.</p>
  <h4>Definisi &amp; notasi</h4><p>Penyebut kecil merujuk pada q yang berada di bawah batas Q, bukan pada nilai pecahan p/q (Khinchin, 1997).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambang galatnya 1/(13 × 14) = 1/182 ≈ 0,00549.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk √22 ≈ 4,69042 dan 61/13 ≈ 4,69231, galat sekitar 0,00189, kurang dari 0,00549.</p>
  <h4>Batas Cakupan</h4><p>Latihan ini tidak membandingkan kualitas pecahan tersebut dengan pecahan berpenyebut lain.</p>
  <h4>Keterkaitan</h4><p>Kasus penyebut kecil menjadi pembanding untuk soal penyebut lebih besar pada bagian B.</p>
  <h4>Kesalahan umum</h4><p>Jangan mengganti Q = 14 dengan q = 13 pada ambang; keduanya memiliki peran berbeda.</p>
  </details>
  <details>
  <summary><h3>B. Soal penyebut besar</h3></summary>
  <p><strong>Catatan:</strong> Bagian ini menguji ketelitian saat penyebut hampiran cukup besar namun tetap sah; rujukan: Rosen (2011).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memastikan batas penyebut dipenuhi sebelum melakukan perbandingan galat.</p>
  <h4>Poin bahasan</h4><p>Nilai q = 5 pada 24/5 jauh di bawah Q = 16, sehingga syarat penyebut terpenuhi.</p>
  <h4>Definisi &amp; notasi</h4><p>Penerapan teorema mensyaratkan penyebut positif tidak lebih dari Q (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan q = 5 dan Q = 16, diperoleh 1/(qQ) = 1/80 = 0,01250.</p>
  <h4>Contoh &amp; latihan</h4><p>√23 ≈ 4,79583, sedangkan 24/5 = 4,8; galat 0,00417 kurang dari 0,01250.</p>
  <h4>Batas Cakupan</h4><p>Istilah penyebut besar di sini bersifat relatif terhadap latihan, bukan klaim bahwa q paling besar yang mungkin.</p>
  <h4>Keterkaitan</h4><p>Contoh ini memperkuat pemeriksaan eksplisit yang juga diperlukan ketika data dicampurkan pada bagian C.</p>
  <h4>Kesalahan umum</h4><p>Jangan menilai besar-kecilnya penyebut dari pembilang 24; yang dibatasi oleh Q adalah 5.</p>
  </details>
  <details>
  <summary><h3>C. Soal campuran</h3></summary>
  <p><strong>Catatan:</strong> Peserta diminta menyatukan pembacaan nilai, syarat penyebut, dan evaluasi toleransi; rujukan: Hardy & Wright (2008).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengorganisasi uji teorema tanpa melewatkan salah satu syarat.</p>
  <h4>Poin bahasan</h4><p>Data √26 dan 51/10 dipasangkan dengan batas penyebut Q = 18.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan lengkap memerlukan q paling besar Q serta galat yang paling besar sebesar 1/(qQ) (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambang dihitung sebagai 1/(10 × 18) = 1/180 ≈ 0,00556.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena √26 ≈ 5,09902 dan 51/10 = 5,1, galat sekitar 0,00098, kurang dari 0,00556.</p>
  <h4>Batas Cakupan</h4><p>Angka desimal yang diberikan berfungsi sebagai data latihan dan tidak menggantikan pembuktian teorema.</p>
  <h4>Keterkaitan</h4><p>Susunan pemeriksaan ini dapat diterapkan kembali pada kasus Q kecil di bagian D.</p>
  <h4>Kesalahan umum</h4><p>Jangan berhenti setelah memeriksa 10 paling besar 18; syarat galat juga harus diperiksa.</p>
  </details>
  <details>
  <summary><h3>D. Pembahasan</h3></summary>
  <p><strong>Catatan:</strong> Penyajian mengutamakan penalaran atas ambang yang longgar ketika Q kecil; rujukan: Niven, Zuckerman, & Montgomery (1991).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menguraikan pengaruh Q pada nilai batas tanpa mengubah pecahan yang diuji.</p>
  <h4>Poin bahasan</h4><p>Untuk 27/5, penyebutnya tepat sama dengan Q = 5.</p>
  <h4>Definisi &amp; notasi</h4><p>Semakin kecil hasil kali qQ, semakin besar nilai batas kebalikan 1/(qQ) (Niven, Zuckerman, &amp; Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Di sini 1/(5 × 5) = 1/25 = 0,04000.</p>
  <h4>Contoh &amp; latihan</h4><p>√29 ≈ 5,38516 dan 27/5 = 5,4, sehingga galat sekitar 0,01484, kurang dari 0,04000.</p>
  <h4>Batas Cakupan</h4><p>Pengamatan tentang ukuran ambang ini hanya membandingkan data latihan dan bukan pernyataan tentang mutu hampiran terbaik.</p>
  <h4>Keterkaitan</h4><p>Kasus ini mengantar pada pemeriksaan eksplisit apakah pilihan pecahan memenuhi batas Q pada bagian E.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan bahwa ambang besar berarti galat pecahan juga besar; keduanya adalah kuantitas berbeda.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa keberadaan pecahan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ialah keputusan ya atau tidak berdasarkan satu calon pecahan; rujukan: Khinchin (1997).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyimpulkan keberadaan contoh yang memenuhi dua syarat teorema.</p>
  <h4>Poin bahasan</h4><p>Pada 39/7, q = 7 sama dengan Q, sehingga calon ini berada tepat pada batas penyebut.</p>
  <h4>Definisi &amp; notasi</h4><p>Calon layak harus memiliki penyebut yang diizinkan dan galat yang berada dalam toleransi (Khinchin, 1997).</p>
  <h4>Rumus &amp; prosedur</h4><p>Batasnya 1/(7 × 7) = 1/49 ≈ 0,02041.</p>
  <h4>Contoh &amp; latihan</h4><p>√31 ≈ 5,56776 dan 39/7 ≈ 5,57143; galat sekitar 0,00366, kurang dari 0,02041.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan satu calon tidak menetapkan bahwa pecahan tersebut satu-satunya yang memenuhi syarat.</p>
  <h4>Keterkaitan</h4><p>Cara menyimpulkan ini menjadi model untuk mengubah teorema menjadi keputusan pada konteks pengukuran di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Jangan menolak pecahan hanya karena q sama dengan Q; syarat membolehkan penyebut paling besar Q.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Soal cerita mendekati hasil bagi pengukuran</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan aproksimasi Diophantine untuk menyederhanakan rasio hasil pengukuran menjadi pecahan berpenyebut kecil.</p>
  <details>
  <summary><h3>A. Membaca data</h3></summary>
  <p><strong>Catatan:</strong> Masalah dibingkai sebagai pembacaan rasio hasil pengukuran sebelum memilih kesimpulan; rujukan: Rosen (2011).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengekstrak α, Q, p, dan q dari uraian data.</p>
  <h4>Poin bahasan</h4><p>Nilai pengukuran ideal dimodelkan oleh √23, sementara rasio tercatat diwakili 24/5.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio hampiran adalah pecahan yang digunakan untuk mewakili nilai sasaran dengan galat terukur (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk Q = 17 dan q = 5, toleransinya 1/(5 × 17) = 1/85 ≈ 0,01176.</p>
  <h4>Contoh &amp; latihan</h4><p>√23 ≈ 4,79583 dan 24/5 = 4,8 menghasilkan galat sekitar 0,00417, kurang dari 0,01176.</p>
  <h4>Batas Cakupan</h4><p>Model ini tidak memasukkan ketidakpastian alat ukur atau variasi pengambilan data.</p>
  <h4>Keterkaitan</h4><p>Pembacaan yang benar menyediakan dasar untuk menerapkan teorema pada laporan pengukuran bagian B.</p>
  <h4>Kesalahan umum</h4><p>Jangan keliru membaca 24/5 sebagai 24 dibagi Q; penyebut pecahan tetap 5.</p>
  </details>
  <details>
  <summary><h3>B. Menerapkan teorema</h3></summary>
  <p><strong>Catatan:</strong> Penerapan dilakukan sebagai verifikasi klaim rasio, bukan pencarian algoritmis; rujukan: Hardy & Wright (2008).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menerapkan syarat Dirichlet pada nilai hasil bagi yang telah diukur.</p>
  <h4>Poin bahasan</h4><p>Data memuat α = √26, Q = 19, dan pecahan ukur 51/10.</p>
  <h4>Definisi &amp; notasi</h4><p>Penerapan teorema membandingkan galat pecahan dengan ambang yang ditentukan oleh q dan Q (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambang numeriknya 1/(10 × 19) = 1/190 ≈ 0,00526.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena √26 ≈ 5,09902 dan 51/10 = 5,1, galat sekitar 0,00098, kurang dari 0,00526.</p>
  <h4>Batas Cakupan</h4><p>Kesimpulan matematis mengabaikan galat instrumen yang mungkin muncul dalam pengukuran nyata.</p>
  <h4>Keterkaitan</h4><p>Perbandingan tersebut memberi landasan untuk menyusun kesimpulan kontekstual pada bagian C.</p>
  <h4>Kesalahan umum</h4><p>Jangan menganggap batas teorema sebagai ketelitian alat; batas itu hanya menyangkut selisih matematis.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Pembaca berlatih menyatakan hasil dengan kalimat kontekstual yang terukur; rujukan: Niven, Zuckerman, & Montgomery (1991).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menulis simpulan yang menyebutkan apakah rasio lolos batas.</p>
  <h4>Poin bahasan</h4><p>Rasio 27/5 untuk √29 diuji pada Q = 6 dan memenuhi syarat penyebut karena 5 tidak lebih dari 6.</p>
  <h4>Definisi &amp; notasi</h4><p>Simpulan sah harus didukung oleh perbandingan galat, bukan hanya kedekatan visual angka desimal (Niven, Zuckerman, &amp; Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Nilai pembandingnya 1/(5 × 6) = 1/30 ≈ 0,03333.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk √29 ≈ 5,38516 dan 27/5 = 5,4, galatnya sekitar 0,01484, kurang dari 0,03333; rasio lolos uji.</p>
  <h4>Batas Cakupan</h4><p>Simpulan hanya menilai rasio yang tercatat dan tidak menyatakan akurasi suatu proses ukur.</p>
  <h4>Keterkaitan</h4><p>Pernyataan keputusan ini menjadi pola nalar yang dapat dipakai saat memeriksa catatan pada bagian D.</p>
  <h4>Kesalahan umum</h4><p>Jangan menulis bahwa rasio sama dengan √29; hasilnya hanya hampiran dengan galat terbatas.</p>
  </details>
  <details>
  <summary><h3>D. Memeriksa</h3></summary>
  <p><strong>Catatan:</strong> Pemeriksaan menekankan audit terhadap penyebut pada catatan lapangan; rujukan: Khinchin (1997).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaudit kecocokan q dengan Q sebelum menerima hasil ukur.</p>
  <h4>Poin bahasan</h4><p>Pada 39/7, penyebut 7 memenuhi batas Q = 8.</p>
  <h4>Definisi &amp; notasi</h4><p>Audit penyebut adalah langkah memastikan rasio berada dalam kelas pecahan yang dicakup teorema (Khinchin, 1997).</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas galatnya 1/(7 × 8) = 1/56 ≈ 0,01786.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan √31 ≈ 5,56776 dan 39/7 ≈ 5,57143, galat sekitar 0,00366, kurang dari 0,01786.</p>
  <h4>Batas Cakupan</h4><p>Audit ini tidak memeriksa satuan, kalibrasi, atau asal angka pengukuran.</p>
  <h4>Keterkaitan</h4><p>Pengecekan administrasi angka melengkapi penafsiran hasil yang dilakukan pada bagian E.</p>
  <h4>Kesalahan umum</h4><p>Jangan menggunakan 8 sebagai q hanya karena angka itu nilai Q; penyebut pecahan tetap 7.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Subbab penutup memandang perhitungan sebagai entri ringkas dalam buku catatan laboratorium; rujukan: Rosen (2011).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat merekam data, ambang, dan keputusan secara konsisten.</p>
  <h4>Poin bahasan</h4><p>Catatan perlu memuat nilai α, Q, pecahan p/q, galat, dan pembanding 1/(qQ).</p>
  <h4>Definisi &amp; notasi</h4><p>Rekaman hasil yang dapat ditinjau ulang menyajikan data dan dasar keputusan secara terpisah (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk q = 5 dan Q = 10, batasnya 1/(5 × 10) = 1/50 = 0,02000.</p>
  <h4>Contoh &amp; latihan</h4><p>√2 ≈ 1,41421 dan 7/5 = 1,4 memberikan galat sekitar 0,01421, kurang dari 0,02000.</p>
  <h4>Batas Cakupan</h4><p>Catatan ini menguji batas teorema, bukan menaksir ketidakpastian eksperimen atau membahas pecahan terbaik.</p>
  <h4>Keterkaitan</h4><p>Rekaman tersebut merangkum keterampilan membaca, menguji, dan menyimpulkan hasil bagi pengukuran.</p>
  <h4>Kesalahan umum</h4><p>Jangan membuang nilai Q setelah mencatat pecahan; Q diperlukan untuk merekonstruksi ambang galat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Menaksir galat terjamin</h2></summary>
<p><strong>Catatan:</strong> Bab ini menaksir galat terjamin maksimum berdasarkan anggaran penyebut Q dalam desain numerik.</p>
  <details>
  <summary><h3>A. Contoh pembanding</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Hardy & Wright (2008); pendekatan pertama menilai jarak aktual terhadap batas yang dijamin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membandingkan galat hampiran dengan batas Dirichlet untuk penyebut terpilih.</p>
  <h4>Poin bahasan</h4><p>Gunakan nilai desimal hanya untuk pemeriksaan, sedangkan jaminan ditentukan oleh pecahan batas.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat mutlak adalah nilai mutlak selisih antara bilangan sasaran α dan pecahan p/q (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas pembanding ialah 1/(qQ); syarat yang diperiksa adalah galat paling kecil dari atau sama dengan batas tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk α=√26≈5.09902, Q=5, dan p/q=5/1, galatnya 0.09902, sedangkan 1/(qQ)=1/5=0.20000, sehingga pecahan ini memenuhi batas.</p>
  <h4>Batas Cakupan</h4><p>Contoh ini menguji satu pecahan dengan q=1 dan tidak membuktikan bahwa pecahan tersebut paling baik.</p>
  <h4>Keterkaitan</h4><p>Perbandingan ini menjadi landasan pemeriksaan kewajaran pada subbab B.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah mengira galat 0.09902 sebagai jaminan umum tanpa menyebut Q dan q.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa kewajaran</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Niven, Zuckerman, & Montgomery (1991); sudut pandangnya adalah audit numerik atas klaim batas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menguji apakah data pecahan konsisten dengan batas Dirichlet.</p>
  <h4>Poin bahasan</h4><p>Penyebut lima menghasilkan batas yang perlu dibandingkan langsung dengan selisih terhitung.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan kewajaran ialah verifikasi bahwa ukuran galat tidak melampaui ambang yang ditetapkan (Niven, Zuckerman, &amp; Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk q=5 dan Q=7, hitung 1/(qQ)=1/35≈0.02857, lalu bandingkan dengan |α−p/q|.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan α=√29≈5.38516 dan p/q=27/5=5.4, galatnya 0.01484, kurang dari 0.02857, jadi data memenuhi batas.</p>
  <h4>Batas Cakupan</h4><p>Pembulatan desimal dapat mengubah digit terakhir, sehingga kesimpulan dekat ambang perlu pecahan atau ketelitian tambahan.</p>
  <h4>Keterkaitan</h4><p>Audit ini menyiapkan penarikan kesimpulan eksplisit pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah memakai 1/Q sebagai batas, padahal faktor q pada penyebut tidak boleh dihilangkan.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Khinchin (1997); fokusnya ialah menyatakan hasil secara terukur, bukan mengklaim optimalitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat merumuskan kesimpulan yang didukung oleh perbandingan galat dan batas.</p>
  <h4>Poin bahasan</h4><p>Pernyataan hasil harus memuat nilai sasaran, pecahan, batas, dan status pemenuhan.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesimpulan terjamin menyatakan bahwa galat suatu pecahan tidak melebihi batas yang dihitung (Khinchin, 1997).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk q=7 dan Q=9, batasnya 1/(7·9)=1/63≈0.01587.</p>
  <h4>Contoh &amp; latihan</h4><p>Bagi α=√31≈5.56776 dan p/q=39/7≈5.57143, galat sekitar 0.00367, kurang dari 0.01587, sehingga batas terpenuhi.</p>
  <h4>Batas Cakupan</h4><p>Kesimpulan ini berlaku bagi pasangan data tersebut dan tidak menyatakan bahwa 39/7 adalah hampiran terbaik.</p>
  <h4>Keterkaitan</h4><p>Pernyataan ringkas hasil akan digunakan sebagai format pencatatan pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah menyebut pecahan sebagai terbaik hanya karena galatnya lebih kecil daripada batas.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Rosen (2011); pencatatan dipandang sebagai cara menjaga keterlacakan perhitungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyusun rekaman singkat yang memuat masukan, hasil, dan verifikasi.</p>
  <h4>Poin bahasan</h4><p>Catat Q, p, q, galat, batas, dan keputusan dalam satu urutan yang dapat diperiksa ulang.</p>
  <h4>Definisi &amp; notasi</h4><p>Rekaman hampiran adalah ringkasan tertulis dari data rasional dan hasil pengujian batas (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan q=5 dan Q=11, batas ialah 1/(5·11)=1/55≈0.01818.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk α=√2≈1.41421 dan p/q=7/5=1.4, galatnya 0.01421, kurang dari 0.01818; catatan berakhir dengan status memenuhi.</p>
  <h4>Batas Cakupan</h4><p>Pencatatan ini tidak menetapkan jumlah digit desimal yang diperlukan untuk semua bilangan.</p>
  <h4>Keterkaitan</h4><p>Format rekaman menjadi bekal latihan penyusunan batas pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah mencatat batas tanpa nilai q, sehingga asal angka 0.01818 tidak dapat dilacak.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menyusun batas hampiran</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Hardy & Wright (2008); latihan menekankan penyusunan batas dari dua parameter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membangun batas numerik dan menguji sebuah pecahan secara mandiri.</p>
  <h4>Poin bahasan</h4><p>Kalikan q dengan Q terlebih dahulu, lalu ambil kebalikan hasil kali tersebut.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas hampiran adalah ambang galat yang dihitung dari penyebut pecahan dan parameter Q (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk q=11 dan Q=13, diperoleh 1/(qQ)=1/143≈0.00699.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada α=√3≈1.73205 dan p/q=19/11≈1.72727, galatnya 0.00478, kurang dari 0.00699, maka pecahan memenuhi batas.</p>
  <h4>Batas Cakupan</h4><p>Latihan ini memeriksa satu kandidat dan tidak mencari semua penyebut yang mungkin.</p>
  <h4>Keterkaitan</h4><p>Pengujian kandidat berlanjut pada subbab F dengan perhatian khusus pada kegagalan batas.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah membulatkan 1/143 terlalu kasar sebelum membandingkan galat.</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa keberadaan pecahan</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Niven, Zuckerman, & Montgomery (1991); pemeriksaan membedakan kandidat yang cocok dari saksi teorema.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengenali bahwa data kandidat belum tentu memenuhi batas yang diminta.</p>
  <h4>Poin bahasan</h4><p>Periksa hitungan sebelum menyebut pecahan sebagai saksi bagi klaim batas.</p>
  <h4>Definisi &amp; notasi</h4><p>Saksi batas ialah pecahan yang benar-benar memiliki galat paling besar 1/(qQ) untuk parameter yang diberikan (Niven, Zuckerman, &amp; Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk q=13 dan Q=15, batasnya 1/(13·15)=1/195≈0.00513.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan α=√5≈2.23607 dan p/q=29/13≈2.23077, galatnya 0.00530, lebih dari 0.00513, sehingga kandidat ini tidak memenuhi batas.</p>
  <h4>Batas Cakupan</h4><p>Kegagalan kandidat ini tidak membantah teorema Dirichlet, sebab teorema menjamin keberadaan suatu pecahan, bukan pecahan yang dipilih sembarang.</p>
  <h4>Keterkaitan</h4><p>Pembedaan antara kandidat dan saksi menjadi pengantar bagi pembahasan hubungan teorema dengan pecahan lanjut.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah menganggap semua pecahan dengan q paling besar Q otomatis mencapai batas Dirichlet.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Dirichlet dan pecahan lanjut</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyintesis keterkaitan antara jaminan eksistensi Dirichlet dan algoritma konstruktif pecahan lanjut.</p>
  <details>
  <summary><h3>A. Contoh pembanding</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Khinchin (1997); pecahan lanjut digunakan sebagai latar pembanding, bukan sebagai algoritma utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menguji pecahan berpenyebut besar terhadap jaminan Dirichlet.</p>
  <h4>Poin bahasan</h4><p>Nilai q dan Q perlu dibaca terpisah walaupun pada contoh ini keduanya sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Pecahan p/q adalah kandidat rasional untuk menaksir α dengan penyebut q (Khinchin, 1997).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika q=8 dan Q=8, batas Dirichlet bernilai 1/(8·8)=0.015625≈0.01562.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk α=√29≈5.38516 dan p/q=43/8=5.375, galatnya 0.01016, kurang dari 0.01562, sehingga lolos pemeriksaan.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan ini tidak menguraikan cara menghasilkan pecahan melalui pecahan lanjut.</p>
  <h4>Keterkaitan</h4><p>Kasus pembanding memberi dasar untuk mengaudit hasil berikutnya dengan q lebih kecil dari Q.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah menyamakan peran Q dengan penyebut aktual q hanya karena keduanya bernilai delapan.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Rosen (2011); pemeriksaan diarahkan pada validitas klaim numerik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memverifikasi hasil hampiran tanpa mengandalkan label pecahan lanjut.</p>
  <h4>Poin bahasan</h4><p>Pecahan dapat lolos batas meskipun penyebut aktualnya lebih kecil daripada Q.</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi hasil ialah menghitung selisih aktual dan menilainya terhadap ambang yang sesuai (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk q=7 dan Q=10, ambangnya 1/70≈0.01429.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada α=√31≈5.56776 serta p/q=39/7≈5.57143, galat sekitar 0.00367, kurang dari 0.01429, sehingga hasil lolos.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan ini tidak membandingkan semua pecahan dengan penyebut paling besar sepuluh.</p>
  <h4>Keterkaitan</h4><p>Langkah verifikasi menjadi pijakan untuk membuat simpulan pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah memakai Q=10 sebagai penyebut pecahan saat menghitung galat.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Hardy & Wright (2008); simpulan membedakan jaminan universal dari contoh terpilih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghubungkan hasil numerik dengan pernyataan teorema secara hati-hati.</p>
  <h4>Poin bahasan</h4><p>Pecahan yang diuji di sini memiliki q=Q, sehingga ambangnya berbentuk 1/Q².</p>
  <h4>Definisi &amp; notasi</h4><p>Batas kuadrat adalah bentuk khusus 1/(qQ) ketika q sama dengan Q (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk q=Q=12, 1/(qQ)=1/12²=1/144≈0.00694.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan α=√2≈1.41421 dan 17/12≈1.41667, galat sekitar 0.00245, kurang dari 0.00694, maka contoh memenuhi batas kuadrat.</p>
  <h4>Batas Cakupan</h4><p>Satu contoh yang memenuhi batas tidak membuktikan seluruh klaim teorema untuk semua α.</p>
  <h4>Keterkaitan</h4><p>Bentuk khusus ini melengkapi contoh berpenyebut berbeda pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah menyimpulkan teorema universal hanya dari satu pasangan α dan pecahan.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Niven, Zuckerman, & Montgomery (1991); penyajian hasil menonjolkan keterulangan pemeriksaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat melaporkan secara konsisten nilai galat dan batas untuk satu kandidat.</p>
  <h4>Poin bahasan</h4><p>Tulis penyebut aktual sebelum menghitung kebalikan hasil kali qQ.</p>
  <h4>Definisi &amp; notasi</h4><p>Laporan numerik adalah catatan yang menghubungkan nilai α, p/q, galat, dan keputusan batas (Niven, Zuckerman, &amp; Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk q=11 dan Q=14, batasnya 1/154≈0.00649.</p>
  <h4>Contoh &amp; latihan</h4><p>Bagi α=√3≈1.73205 dan 19/11≈1.72727, galatnya 0.00478, kurang dari 0.00649, sehingga laporan menyatakan memenuhi.</p>
  <h4>Batas Cakupan</h4><p>Laporan ini hanya memuat ketelitian desimal yang tersedia pada data contoh.</p>
  <h4>Keterkaitan</h4><p>Catatan yang terstruktur memudahkan pembaca menilai kandidat yang tidak lolos pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah menyalin 1/(qQ) sebagai galat aktual, padahal keduanya besaran berlainan.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa keberadaan pecahan</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Khinchin (1997); pembacaan kritis memisahkan batas teoretis dari keberhasilan kandidat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menolak klaim yang tidak didukung oleh angka galat.</p>
  <h4>Poin bahasan</h4><p>Batas yang lebih kecil menuntut pemeriksaan lebih teliti terhadap selisih desimal.</p>
  <h4>Definisi &amp; notasi</h4><p>Kandidat yang gagal adalah pecahan yang galatnya lebih besar daripada batas yang ditetapkan (Khinchin, 1997).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk q=13 dan Q=16, batas 1/(13·16)=1/208≈0.00481.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk α=√5≈2.23607 dan 29/13≈2.23077, galatnya 0.00530, lebih dari 0.00481, jadi pecahan ini bukan saksi batas tersebut.</p>
  <h4>Batas Cakupan</h4><p>Penolakan satu kandidat tidak meniadakan keberadaan kandidat lain dengan penyebut paling besar Q.</p>
  <h4>Keterkaitan</h4><p>Kasus gagal ini menegaskan perlunya menafsirkan teorema, bukan sekadar menyalin pecahan.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah mengubah kegagalan 29/13 menjadi kesimpulan bahwa tidak ada pecahan yang memenuhi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus hampiran rasional terbaik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan kajian kasus pemilihan hampiran rasional terbaik yang memenuhi batas Dirichlet pada beberapa ambang Q.</p>
  <details>
  <summary><h3>A. Membaca data</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Rosen (2011); kegiatan membaca data mendahului penilaian klaim terbaik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memisahkan data masukan dari hasil hitung pada kasus hampiran.</p>
  <h4>Poin bahasan</h4><p>Angka Q mengatur batas, sedangkan q berasal dari pecahan yang sedang dibaca.</p>
  <h4>Definisi &amp; notasi</h4><p>Data hampiran mencakup sasaran irasional, parameter Q, dan pasangan bilangan bulat p serta q (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk q=7 dan Q=11, batas pemeriksaan adalah 1/77≈0.01299.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada α=√31≈5.56776 dan 39/7≈5.57143, galat sekitar 0.00367, kurang dari 0.01299, sehingga data konsisten dengan batas.</p>
  <h4>Batas Cakupan</h4><p>Konsistensi batas tidak cukup untuk menetapkan bahwa pecahan merupakan hampiran rasional terbaik.</p>
  <h4>Keterkaitan</h4><p>Pembacaan awal ini menyediakan nilai yang akan dihitung lebih lanjut pada subbab B.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah membaca 39/7 sebagai 39 dibagi 11 karena Q muncul dalam data yang sama.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Hardy & Wright (2008); penghitungan menekankan selisih numerik yang dapat diperiksa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memperoleh galat dan batas dari data akar kuadrat serta pecahan.</p>
  <h4>Poin bahasan</h4><p>Pertahankan penyebut pecahan yang diberikan ketika menghitung ambang.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat numerik adalah jarak pada garis bilangan antara nilai pendekatan dan bilangan sasaran (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan q=12 dan Q=13, batas 1/(12·13)=1/156≈0.00641.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk α=√2≈1.41421 dan 17/12≈1.41667, galat sekitar 0.00245, kurang dari 0.00641, maka uji batas terpenuhi.</p>
  <h4>Batas Cakupan</h4><p>Pembulatan akar dan pecahan dapat memengaruhi digit terakhir, tetapi selisih di sini cukup jauh dari ambang.</p>
  <h4>Keterkaitan</h4><p>Hasil hitung ini menjadi bahan penyusunan simpulan berbeda pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah menghitung selisih bertanda tanpa mengambil nilai mutlak.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Niven, Zuckerman, & Montgomery (1991); simpulan membatasi klaim pada fakta yang diuji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menulis keputusan batas yang jelas tanpa menyatakan optimalitas.</p>
  <h4>Poin bahasan</h4><p>Untuk q=Q, batas 1/(qQ) dapat ditulis sebagai 1/q².</p>
  <h4>Definisi &amp; notasi</h4><p>Simpulan terukur menyatakan hubungan antara galat terhitung dan batas, bukan peringkat pecahan (Niven, Zuckerman, &amp; Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena q=Q=15, batasnya 1/15²=1/225≈0.00444.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk α=√3≈1.73205 dan 26/15≈1.73333, galat sekitar 0.00128, kurang dari 0.00444, sehingga batas dipenuhi.</p>
  <h4>Batas Cakupan</h4><p>Pernyataan memenuhi batas tidak membuktikan bahwa 26/15 mengalahkan setiap pecahan lain.</p>
  <h4>Keterkaitan</h4><p>Batas antara pemenuhan dan keunggulan menjadi penting saat menyiapkan laporan pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah memakai kata terbaik sebagai sinonim dari memenuhi batas.</p>
  </details>
  <details>
  <summary><h3>D. Menyusun laporan</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Khinchin (1997); laporan menata argumen agar pembaca dapat mengaudit setiap angka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyusun hasil yang mencantumkan perhitungan dan penafsiran secara terpisah.</p>
  <h4>Poin bahasan</h4><p>Laporan yang baik menyajikan pecahan, nilai sasaran, galat, batas, lalu keputusan.</p>
  <h4>Definisi &amp; notasi</h4><p>Laporan pemeriksaan adalah uraian ringkas yang menghubungkan bukti hitung dengan kesimpulan terbatas (Khinchin, 1997).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk q=17 dan Q=17, batas kuadrat 1/17²=1/289≈0.00346.</p>
  <h4>Contoh &amp; latihan</h4><p>Bagi α=√5≈2.23607 dan 38/17≈2.23529, galatnya sekitar 0.00077, kurang dari 0.00346, maka laporan mencatat batas terpenuhi.</p>
  <h4>Batas Cakupan</h4><p>Laporan tidak membahas algoritma pembentukan pecahan atau pembuktian sifat terbaik.</p>
  <h4>Keterkaitan</h4><p>Susunan laporan memberi pola evaluasi yang dapat diterapkan pada penyebut berbeda di subbab E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah membulatkan galat menjadi nol lalu menghapus nilai batas dari laporan.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Rosen (2011); pencatatan akhir menjaga agar kesimpulan dapat ditinjau kembali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat merekam satu kasus dengan q berbeda dari Q dan menafsirkan hasilnya.</p>
  <h4>Poin bahasan</h4><p>Tulis hasil kali qQ secara eksplisit agar pembentukan batas transparan.</p>
  <h4>Definisi &amp; notasi</h4><p>Catatan akhir adalah rekaman keputusan numerik yang masih menyertakan angka pendukungnya (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan q=9 dan Q=19, batas 1/(9·19)=1/171≈0.00585.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk α=√6≈2.44949 dan 22/9≈2.44444, galatnya sekitar 0.00505, kurang dari 0.00585, sehingga kandidat memenuhi batas.</p>
  <h4>Batas Cakupan</h4><p>Catatan ini tidak cukup untuk membandingkan kandidat tersebut dengan semua pecahan lain.</p>
  <h4>Keterkaitan</h4><p>Kasus penutup merangkum pemeriksaan batas yang telah digunakan sepanjang kajian.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah menyebut galat 0.00505 sebagai 1/q², padahal q berbeda dari Q dan batasnya 1/(qQ).</p>
  </details>
</details>

<h2>Daftar Pustaka</h2>
<ol>
  <li>Hardy, G. H., &amp; Wright, E. M. (2008). <em>An Introduction to the Theory of Numbers</em> (6th ed., D. R. Heath-Brown &amp; J. Silverman, Eds.). Oxford University Press. ISBN 978-0-19-921986-5.</li>
  <li>Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991). <em>An Introduction to the Theory of Numbers</em> (5th ed.). John Wiley &amp; Sons. ISBN 978-0-471-62546-9.</li>
  <li>Khinchin, A. Ya. (1997). <em>Continued Fractions</em> (Dover ed.). Dover Publications. ISBN 978-0-486-69630-0.</li>
  <li>Rosen, K. H. (2011). <em>Elementary Number Theory and Its Applications</em> (6th ed.). Addison-Wesley. ISBN 978-0-321-50031-1.</li>
</ol>
