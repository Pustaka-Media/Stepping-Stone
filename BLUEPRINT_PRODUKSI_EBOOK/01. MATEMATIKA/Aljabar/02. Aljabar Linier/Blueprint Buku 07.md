<h1>Sistem Persamaan Linear: Eliminasi Gauss, Ruang Solusi, dan Konsistensi</h1>

<h2>Daftar Bab Buku 07</h2>

<details>
<summary><h2>Bab 1: Persamaan linear dan himpunan solusi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menetapkan objek sistem persamaan linear (SPL), cara merepresentasikan koefisien dan variabel secara konsisten, serta arti pemenuhan seluruh persamaan secara serentak. Pembedaan antara jumlah persamaan dan jumlah kendala bebas juga diperkenalkan sebelum eliminasi digunakan untuk mengklasifikasikan himpunan solusi.</p>

  <details>
  <summary><h3>A. Linearitas terhadap variabel yang dicari</h3></summary>

  <p><strong>Catatan:</strong> Kata linear selalu dibaca relatif terhadap daftar besaran yang sedang dicari. Suatu persamaan dapat linear terhadap satu pilihan variabel, tetapi tidak linear terhadap pilihan lain jika besaran yang semula dianggap tetap ikut dijadikan variabel.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan apakah suatu persamaan linear terhadap variabel yang ditetapkan, membedakan variabel dari parameter, dan menjelaskan peran pangkat serta hasil kali antarvariabel dalam penentuan linearitas.</p>

  <h4>Poin bahasan</h4>
  <p>Persamaan linear dalam variabel x₁,…,xₙ berbentuk jumlah suku aᵢxᵢ dengan koefisien tetap, tanpa pangkat variabel selain satu; variabel tidak boleh dikalikan dengan variabel lain, sehingga suku seperti xy atau x₁x₂ bersifat nonlinear; fungsi nonlinear seperti sin x, 1/x, dan x² tidak menjadi linear hanya karena ditulis bersama suku linear; parameter yang nilainya ditetapkan terlebih dahulu dapat menjadi koefisien tetap, tetapi klasifikasi dapat berubah jika parameter tersebut turut diperlakukan sebagai variabel yang dicari.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Terhadap variabel x₁,…,xₙ, persamaan linear adalah persamaan yang dapat ditulis sebagai a₁x₁ + ⋯ + aₙxₙ = b, dengan a₁,…,aₙ,b skalar tetap. Dalam bab ini skalar berada di ℝ. Koefisien boleh bernilai nol; variabel yang koefisiennya nol tidak muncul secara efektif dalam persamaan. Sebuah parameter, misalnya α, diperlakukan sebagai bagian dari koefisien hanya jika nilainya tetap selama variabel x₁,…,xₙ dicari.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan terlebih dahulu daftar variabel yang dicari; tulis ulang persamaan dengan semua suku yang memuat variabel di satu ruas dan konstanta di ruas lainnya; periksa setiap suku yang memuat variabel: setiap variabel harus muncul berpangkat satu, tidak berada di penyebut atau di dalam fungsi nonlinear, dan tidak dikalikan dengan variabel lain; pastikan seluruh pengalinya merupakan skalar tetap; jika semua syarat terpenuhi, nyatakan persamaan linear dan catat koefisien aᵢ serta ruas kanan b, sedangkan jika ada satu suku yang melanggar syarat, persamaan tersebut nonlinear terhadap daftar variabel itu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tentukan linearitas 3u − 2v = 7 terhadap u,v, lalu periksa apakah (u,v) = (3,1) memenuhi persamaan. Langkah 1: koefisien 3 dan −2 serta ruas kanan 7 adalah skalar tetap, dan u serta v masing-masing berpangkat satu; jadi persamaan linear. Langkah 2: susunan koefisien dan ruas kanan ialah (3,−2;7). Langkah 3: substitusi u = 3 dan v = 1 memberikan 3(3) − 2(1) = 9 − 2 = 7. Hasil akhir: persamaan linear dan pasangan (3,1) memenuhi persamaan. Verifikasi: ruas kiri bernilai 7, sama dengan ruas kanan. Latihan: Tentukan apakah 4p + 5q − 2 = 0 linear terhadap p,q; tentukan pula apakah rs + 2r = 6 linear terhadap r,s.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan menggunakan skalar real dan hanya menguji linearitas terhadap variabel yang dinyatakan. Persamaan linear tidak harus memiliki koefisien tak nol untuk setiap variabel. Persamaan dengan koefisien berparameter dapat dibahas sebagai persamaan linear selama parameter dianggap tetap; analisis kasus berdasarkan nilai parameter berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Pembedaan variabel dan parameter menjadi dasar untuk membaca koefisien dalam matriks sistem pada subbab B dan akan digunakan kembali saat mengklasifikasikan sistem berparameter pada Bab 12. Representasi persamaan linear dengan koefisien dan ruas kanan mendasari penyusunan sistem pada Bab 4. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), §1.1, §2.1; David C. Lay, Steven R. Lay, Judi J. McDonald, Linear Algebra and Its Applications, 5th ed. (2016), §1.1, §1.2.</p>

  </details>

  <details>
  <summary><h3>B. Urutan variabel dan koefisien nol</h3></summary>

  <p><strong>Catatan:</strong> Kesalahan penempatan satu koefisien, termasuk koefisien nol untuk suku yang tidak muncul, mengubah representasi sistem sebelum metode eliminasi dijalankan. Urutan variabel harus ditetapkan dan dipertahankan pada setiap persamaan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah persamaan ke bentuk standar dengan urutan variabel tetap, menentukan koefisien setiap variabel, dan menempatkan konstanta pada ruas kanan tanpa mengubah makna persamaan.</p>

  <h4>Poin bahasan</h4>
  <p>Urutan x₁,…,xₙ menentukan posisi koefisien dalam setiap baris dan harus sama untuk seluruh persamaan; variabel yang sukunya tidak muncul diberi koefisien nol, bukan dihilangkan dari urutan; suku sejenis dikumpulkan dan konstanta dipindahkan ke ruas kanan dengan memperhatikan perubahan tanda; baris koefisien (aᵢ₁,…,aᵢₙ) beserta ruas kanan bᵢ dapat ditulis sebagai baris matriks diperbesar (aᵢ₁,…,aᵢₙ | bᵢ).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk persamaan ke-i dalam variabel berurutan x₁,…,xₙ, koefisien aᵢⱼ adalah pengali xⱼ setelah persamaan ditulis dalam bentuk aᵢ₁x₁ + ⋯ + aᵢₙxₙ = bᵢ. Jika xⱼ tidak muncul, maka aᵢⱼ = 0. Baris (aᵢ₁,…,aᵢₙ | bᵢ) menyimpan koefisien dan ruas kanan persamaan tersebut tanpa menyimpan nama variabel di setiap entri.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan satu urutan variabel, misalnya x,y,z; susun ulang setiap persamaan agar koefisien variabel mengikuti urutan tersebut; gabungkan suku sejenis, pindahkan konstanta ke ruas kanan, dan sederhanakan kedua ruas dengan operasi yang sama; tuliskan koefisien setiap variabel dalam urutan yang telah ditetapkan, dengan nol untuk suku yang tidak ada; tambahkan pemisah dan nilai ruas kanan untuk membentuk baris matriks diperbesar; periksa kembali setiap baris dengan membacanya sebagai persamaan semula.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Susun sistem 2x + z = 7, y − 2z = −1, dan x + y + z = 6 dengan urutan variabel x,y,z. Persamaan pertama: 2x + 0y + z = 7, sehingga barisnya (2,0,1 | 7). Persamaan kedua: 0x + y − 2z = −1, sehingga barisnya (0,1,−2 | −1). Persamaan ketiga: 1x + 1y + 1z = 6, sehingga barisnya (1,1,1 | 6). Hasil akhir ialah matriks diperbesar dengan baris (2,0,1 | 7), (0,1,−2 | −1), dan (1,1,1 | 6). Verifikasi: membaca kembali setiap baris menghasilkan tepat tiga persamaan semula. Latihan: Dengan urutan variabel a,b,c, tuliskan baris koefisien dan ruas kanan untuk sistem 3a − c = 8 dan 2b + 4c = 5.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengurutan variabel hanya menetapkan posisi koordinat koefisien; pengurutan ini tidak menukar nilai atau identitas variabel. Subbab ini membahas penyusunan representasi, bukan operasi baris atau penyelesaian sistem. Koefisien nol tetap harus dicatat agar semua baris memiliki jumlah entri yang sama.</p>

  <h4>Keterkaitan</h4>
  <p>Urutan koordinat yang ditetapkan di sini menjadi acuan kolom matriks diperbesar pada Bab 4 dan pembacaan komponen jawaban pada Bab 6D. Penyusunan baris koefisien juga menjadi langkah awal eliminasi pada Bab 5. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), §2.1, §2.2; David C. Lay, Steven R. Lay, Judi J. McDonald, Linear Algebra and Its Applications, 5th ed. (2016), §1.1, §1.2.</p>

  </details>

  <details>
  <summary><h3>C. Solusi sebagai tupel serentak</h3></summary>

  <p><strong>Catatan:</strong> Pemeriksaan kandidat harus dilakukan terhadap setiap persamaan, termasuk persamaan terakhir, meskipun kandidat telah memenuhi persamaan-persamaan sebelumnya. Solusi sistem adalah satu tupel nilai yang memenuhi seluruh persamaan pada saat yang sama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan solusi sebagai tupel terurut, menguji kandidat dengan substitusi ke seluruh persamaan, dan membedakan verifikasi satu kandidat dari pembuktian bahwa semua solusi telah ditemukan.</p>

  <h4>Poin bahasan</h4>
  <p>Komponen tupel berkorespondensi dengan variabel menurut urutan yang telah ditetapkan; suatu tupel merupakan solusi hanya jika semua persamaan benar serentak setelah substitusi; terpenuhinya sebagian persamaan tidak cukup untuk menerima kandidat; satu kandidat yang lolos membuktikan keberadaan setidaknya satu solusi, tetapi tidak membuktikan bahwa solusi itu unik atau bahwa tidak ada solusi lain.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sistem dengan variabel x₁,…,xₙ, himpunan solusinya adalah S = {x ∈ ℝⁿ : setiap persamaan sistem dipenuhi oleh x}. Tupel x = (x₁,…,xₙ) memiliki urutan komponen yang sama dengan urutan variabel. Sistem memiliki solusi jika S tidak kosong; banyaknya anggota S dapat satu atau lebih dari satu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat urutan variabel dan komponen tupel kandidat; substitusikan komponen yang bersesuaian ke persamaan pertama; hitung kedua ruas secara tepat dan catat apakah persamaan benar; ulangi untuk setiap persamaan tanpa berhenti setelah persamaan yang gagal; terima kandidat sebagai solusi jika dan hanya jika semua persamaan benar; jika satu persamaan saja salah, tolak kandidat. Verifikasi ini menguji kandidat, bukan kelengkapan himpunan solusi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Uji tupel (2,−1) dan (1,1) pada sistem x + 2y = 0 dan 3x − y = 7. Untuk (2,−1), persamaan pertama memberi 2 + 2(−1) = 0, benar; persamaan kedua memberi 3(2) − (−1) = 7, benar. Jadi (2,−1) adalah solusi. Untuk (1,1), persamaan pertama memberi 1 + 2(1) = 3, bukan 0; persamaan kedua memberi 3(1) − 1 = 2, bukan 7. Jadi (1,1) bukan solusi. Hasil akhir: dari dua kandidat tersebut, hanya (2,−1) yang memenuhi sistem. Verifikasi: kedua ruas pada kedua persamaan sama untuk (2,−1). Latihan: Uji apakah (3,−2) dan (0,1) merupakan solusi sistem 2u + v = 4 dan u − 3v = 9.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memeriksa tupel yang diberikan dan tidak menyediakan metode untuk menemukan atau menghitung seluruh anggota himpunan solusi. Satu kandidat yang sah belum membuktikan keunikan, sedangkan penolakan kandidat tertentu tidak dengan sendirinya membuktikan bahwa sistem tidak memiliki solusi.</p>

  <h4>Keterkaitan</h4>
  <p>Substitusi menjadi pemeriksa independen bagi keluaran eliminasi pada Bab 5 dan dapat digunakan untuk mengaudit jawaban pada Bab 18F. Tafsir solusi sebagai vektor juga menyiapkan pembahasan bentuk matriks sistem pada Bab 4. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), §2.1, §2.2; David C. Lay, Steven R. Lay, Judi J. McDonald, Linear Algebra and Its Applications, 5th ed. (2016), §1.1, §1.2.</p>

  </details>

  <details>
  <summary><h3>D. Konsisten dan tidak konsisten</h3></summary>

  <p><strong>Catatan:</strong> Keberadaan satu solusi cukup untuk membuktikan bahwa sistem konsisten. Sebaliknya, menyimpulkan bahwa sistem tidak konsisten memerlukan argumen yang menunjukkan tidak mungkin ada tupel yang memenuhi semua persamaan, misalnya dua persamaan yang menuntut nilai berbeda untuk ruas kiri yang sama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan konsistensi sistem dari metode yang digunakan untuk menyelesaikannya, menunjukkan konsistensi dengan memberikan saksi, dan mengenali kontradiksi yang membuktikan ketidakkonsistenan.</p>

  <h4>Poin bahasan</h4>
  <p>Sistem konsisten jika memiliki sekurang-kurangnya satu solusi dan tidak konsisten jika tidak memiliki solusi; satu tupel yang memenuhi seluruh persamaan merupakan saksi konsistensi; persamaan dengan ruas kiri sama tetapi ruas kanan berbeda menghasilkan kontradiksi dan meniadakan kemungkinan solusi; persamaan yang merupakan kelipatan persamaan lain dengan ruas kanan yang juga dikalikan dengan faktor sama bersifat redundan dan tidak menimbulkan kontradiksi; sistem konsisten dapat memiliki satu solusi atau tak hingga banyak solusi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika S menyatakan himpunan solusi sistem, sistem disebut konsisten apabila S ≠ ∅ dan tidak konsisten apabila S = ∅. Dua sistem disebut ekuivalen jika mempunyai himpunan solusi yang sama; dalam subbab ini, kesetaraan atau pertentangan persamaan dibaca dengan memperhatikan semua nilai variabel yang mungkin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menunjukkan konsistensi, berikan tupel kandidat lalu substitusikan ke setiap persamaan dan pastikan semuanya benar; untuk menguji ketidakkonsistenan secara langsung, cari persamaan atau kombinasi persamaan yang menuntut nilai berbeda bagi ungkapan yang sama; jika persamaan kedua diperoleh dengan mengalikan persamaan pertama dengan k, kalikan kedua ruasnya, termasuk ruas kanan, dan bandingkan hasilnya; apabila timbul pernyataan mustahil seperti 0 = c dengan c ≠ 0, sistem tidak konsisten; apabila diperoleh persamaan yang sama tanpa kontradiksi, hal itu saja belum membuktikan seluruh klasifikasi sistem.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tentukan konsistensi dua sistem berikut. Sistem I: p + q = 4 dan p + q = 9. Pengurangan persamaan pertama dari persamaan kedua menghasilkan (p + q) − (p + q) = 9 − 4, sehingga 0 = 5, suatu kontradiksi. Jadi sistem I tidak konsisten. Sistem II: p + q = 4 dan 2p + 2q = 8. Kalikan persamaan pertama dengan 2: 2p + 2q = 8, tepat sama dengan persamaan kedua. Pasangan (p,q) = (1,3) memenuhi persamaan pertama karena 1 + 3 = 4 dan persamaan kedua karena 2(1) + 2(3) = 8. Jadi sistem II konsisten. Hasil akhir: sistem I tidak memiliki solusi, sedangkan sistem II memiliki setidaknya satu solusi. Verifikasi: kontradiksi 0 = 5 membuktikan ketidakkonsistenan sistem I, sementara substitusi pasangan (1,3) membuktikan konsistensi sistem II. Latihan: Tentukan konsistensi sistem r − s = 2, 2r − 2s = 5; tentukan pula konsistensi sistem a + 2b = 7, 3a + 6b = 21.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memperkenalkan kriteria dasar berdasarkan saksi dan kontradiksi, bukan prosedur umum untuk membuktikan konsistensi setiap sistem. Tidak adanya kontradiksi yang langsung terlihat bukan bukti bahwa sistem konsisten. Banyaknya solusi—satu atau tak hingga—dibedakan dari pertanyaan apakah solusi ada.</p>

  <h4>Keterkaitan</h4>
  <p>Bahasa eksistensi dan kontradiksi ini diterjemahkan menjadi baris kontradiksi pada Bab 4E dan menjadi kriteria rank pada Bab 10B. Teknik eliminasi pada Bab 5 menyediakan prosedur sistematis untuk mencari kontradiksi atau menentukan adanya solusi. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), §2.2, §2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, Linear Algebra and Its Applications, 5th ed. (2016), §1.2, §1.3.</p>

  </details>

  <details>
  <summary><h3>E. Jumlah persamaan bukan jumlah kendala bebas</h3></summary>

  <p><strong>Catatan:</strong> Banyaknya persamaan dan variabel memberi ukuran sistem, tetapi tidak dengan sendirinya menentukan apakah sistem konsisten atau berapa banyak solusinya. Dua sistem dengan ukuran sama dapat memiliki kendala yang redundan, kendala yang bertentangan, atau kendala yang benar-benar berbeda.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa jumlah persamaan dan jumlah variabel saja tidak menentukan banyaknya solusi, serta membedakan persamaan redundan dari persamaan yang menyebabkan kontradiksi.</p>

  <h4>Poin bahasan</h4>
  <p>m menyatakan banyaknya persamaan dan n banyaknya variabel, tetapi pasangan ukuran (m,n) tidak menentukan konsistensi sistem; persamaan redundan tidak menambahkan kendala baru jika merupakan akibat dari persamaan lain; persamaan yang ruas kirinya merupakan kelipatan persamaan lain tetapi ruas kanannya tidak mengikuti kelipatan yang sama dapat menimbulkan kontradiksi; jumlah kendala bebas berkaitan dengan ketergantungan linear antarbari koefisien, bukan sekadar banyaknya baris; dua sistem berukuran sama dapat mempunyai himpunan solusi yang berbeda, termasuk satu sistem dengan tak hingga solusi dan sistem lain tanpa solusi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ukuran sistem adalah m × n, dengan m banyaknya persamaan dan n banyaknya variabel. Dalam representasi matriks, koefisien membentuk matriks A berukuran m × n dan ruas kanan membentuk vektor b, sehingga sistem dapat ditulis Ax = b. Persamaan disebut redundan terhadap sistem jika penghapusannya tidak mengubah himpunan solusi; gagasan jumlah kendala bebas merujuk pada banyaknya syarat yang tidak dapat diturunkan dari syarat lain.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat m dan n, tetapi jangan menyimpulkan jumlah solusi hanya dari kedua bilangan itu; bandingkan baris koefisien dan ruas kanan untuk melihat apakah suatu persamaan merupakan kelipatan atau kombinasi persamaan lain; periksa apakah hubungan yang sama berlaku pada ruas kanan, sebab hubungan yang gagal dapat menghasilkan kontradiksi; uji konsistensi dengan mencari saksi atau menunjukkan kontradiksi; untuk menentukan jumlah kendala bebas dan klasifikasi umum, lakukan eliminasi pada matriks diperbesar dan telusuri baris yang tersisa.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Bandingkan dua sistem dengan dua persamaan dan dua variabel. Sistem I: x + 2y = 5 dan 2x + 4y = 10. Persamaan kedua diperoleh dengan mengalikan persamaan pertama dengan 2, sehingga tidak menambah kendala baru. Pasangan (1,2) memenuhi sistem karena 1 + 2(2) = 5 dan 2(1) + 4(2) = 10; sistem konsisten. Sistem II: x + 2y = 5 dan 2x + 4y = 11. Kalikan persamaan pertama dengan 2 untuk memperoleh 2x + 4y = 10, sedangkan persamaan kedua menuntut 2x + 4y = 11. Pengurangan kedua persamaan memberi 0 = 1, sehingga sistem tidak konsisten. Hasil akhir: kedua sistem berukuran 2 × 2, tetapi sistem I konsisten dan sistem II tidak konsisten. Verifikasi: pada sistem I kedua persamaan memiliki hubungan kelipatan yang sama pada ruas kiri dan kanan; pada sistem II ruas kanan tidak mengikuti hubungan tersebut. Latihan: Bandingkan konsistensi sistem u + v = 6, 3u + 3v = 18 dengan sistem r − 2s = 4, 2r − 4s = 10; jelaskan peran persamaan kedua pada masing-masing sistem.</p>

  <h4>Batas Cakupan</h4>
  <p>Ukuran m × n tidak cukup untuk menentukan rank, konsistensi, atau banyaknya solusi. Penentuan jumlah kendala bebas secara sistematis memerlukan eliminasi atau konsep rank yang dibahas kemudian. Contoh subbab ini hanya memperlihatkan bahwa ukuran sama tidak menjamin perilaku solusi yang sama.</p>

  <h4>Keterkaitan</h4>
  <p>Redundansi persamaan mendapat gambaran geometris pada Bab 2D dan ukuran aljabarnya melalui rank pada Bab 10A. Hubungan antara jumlah variabel, kendala independen, dan banyaknya solusi dikembangkan lebih lanjut melalui eliminasi pada Bab 5. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), §2.3, §2.4; David C. Lay, Steven R. Lay, Judi J. McDonald, Linear Algebra and Its Applications, 5th ed. (2016), §1.3, §1.4.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Geometri sistem dua dan tiga variabel</h2></summary>

<p><strong>Catatan:</strong> Menafsirkan solusi sebagai irisan agar keluaran eliminasi memiliki makna, tanpa menjadikan gambar sebagai bukti tunggal.</p>

  <details>
  <summary><h3>A. Garis berpotongan dan titik solusi</h3></summary>

  <p><strong>Catatan:</strong> Ilustrasi titik potong membantu memaknai solusi, bukan menggantikan pemeriksaan koordinat eksak.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan solusi unik sistem dua persamaan linear dalam dua variabel dengan titik perpotongan dua garis. Pembaca juga mampu memperoleh koordinat titik tersebut secara aljabar dan memeriksa bahwa koordinat itu memenuhi kedua persamaan.</p>

  <h4>Poin bahasan</h4>
  <p>Setiap persamaan ax+by=c dengan (a,b) ≠ (0,0) menyatakan sebuah garis di ℝ²; solusi sistem adalah titik yang terletak pada semua garis yang dinyatakan oleh persamaannya; dua garis berpotongan tepat satu kali apabila sistem memiliki solusi tunggal; eliminasi atau substitusi menentukan koordinat titik potong secara eksak; substitusi kembali ke setiap persamaan merupakan pemeriksaan aljabar, sedangkan gambar hanya memberikan perkiraan visual.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan linear dua variabel ditulis ax+by=c, dengan a,b,c ∈ ℝ dan (a,b) ≠ (0,0). Himpunan solusinya adalah {(x,y) ∈ ℝ² : ax+by=c}, yang secara geometris merupakan garis. Untuk dua persamaan, titik solusi bersama adalah pasangan (x,y) yang memenuhi keduanya; jika hanya ada satu pasangan demikian, garis-garis berpotongan pada satu titik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis sistem sebagai a₁x+b₁y=c₁ dan a₂x+b₂y=c₂. Eliminasi salah satu variabel dengan mengalikan persamaan oleh konstanta yang sesuai, lalu menjumlahkan atau mengurangkan kedua persamaan. Selesaikan persamaan satu variabel yang dihasilkan, substitusikan nilainya ke salah satu persamaan semula untuk memperoleh variabel lain, dan periksa pasangan (x,y) pada kedua persamaan. Secara geometris, pasangan yang diperoleh adalah titik potong; koordinatnya tidak boleh ditentukan hanya dengan membaca gambar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tentukan titik potong garis x+y=3 dan x−y=1. Kalikan persamaan kedua dengan −1: −x+y=−1. Jumlahkan dengan persamaan pertama: (x+y)+(−x+y)=3−1, sehingga 2y=2 dan y=1. Substitusikan ke x−y=1: x−1=1, sehingga x=2. Jadi, titik potongnya adalah (2,1). Verifikasi: 2+1=3 dan 2−1=1, sehingga titik tersebut memenuhi kedua persamaan. <strong>Latihan:</strong> Tentukan dan periksa titik potong sistem 2x+y=7 dan x−y=2.</p>

  <h4>Batas Cakupan</h4>
  <p>Gambar hanya ilustrasi; koordinat eksak ditetapkan aljabar. Pembahasan ini berfokus pada dua garis yang berpotongan di satu titik dan belum mengklasifikasikan kasus garis sejajar atau berhimpit.</p>

  <h4>Keterkaitan</h4>
  <p>Titik potong ini menjadi kasus nol parameter dalam klasifikasi rank pada Bab 10C. Cara memperoleh koordinatnya melalui eliminasi mendasari prosedur pada Bab 3. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), §1.1, §2.1; David C. Lay, Steven R. Lay, Judi J. McDonald, Linear Algebra and Its Applications, 5th ed. (2016), §1.1, §1.2.</p>

  </details>

  <details>
  <summary><h3>B. Garis sejajar dan garis berhimpit</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan seluruh persamaan membuat kasus garis vertikal tidak memerlukan aturan terpisah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan sistem dua garis yang tidak memiliki solusi dari sistem yang memiliki tak hingga banyak solusi. Pembaca juga mampu mengenali garis sejajar dan garis berhimpit dengan membandingkan koefisien serta konstanta pada persamaan lengkap.</p>

  <h4>Poin bahasan</h4>
  <p>Jika koefisien x dan y pada dua persamaan sebanding dengan faktor yang sama dan konstanta juga sebanding, kedua persamaan menyatakan garis yang sama; jika koefisien x dan y sebanding tetapi konstanta tidak mengikuti faktor tersebut, garis-garis sejajar berbeda dan tidak memiliki titik persekutuan; perbandingan dapat dilakukan tanpa membagi dengan koefisien yang mungkin nol; persamaan seperti x=k tercakup karena koefisien y-nya nol; baris hasil eliminasi 0=0 menandakan ketergantungan, sedangkan 0=d dengan d ≠ 0 menandakan kontradiksi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua garis berhimpit apabila himpunan titik pada kedua garis sama, sehingga sistemnya memiliki tak hingga banyak solusi. Dua garis sejajar berbeda apabila tidak memiliki titik persekutuan, sehingga sistemnya tidak konsisten. Untuk persamaan a₁x+b₁y=c₁ dan a₂x+b₂y=c₂, kedua ruas koefisien dan konstanta sebanding jika terdapat λ ≠ 0 sehingga (a₂,b₂,c₂)=λ(a₁,b₁,c₁).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun setiap persamaan sebagai tripel (a,b,c). Periksa apakah ada λ ≠ 0 dengan a₂=λa₁ dan b₂=λb₁; lakukan pemeriksaan langsung pada koefisien, bukan dengan membagi koefisien yang mungkin nol. Jika juga c₂=λc₁, garis berhimpit. Jika koefisien x dan y memenuhi hubungan tersebut tetapi c₂≠λc₁, garis sejajar berbeda. Sebagai pemeriksaan alternatif, eliminasi variabel: hasil 0=0 menunjukkan persamaan bergantung dan terdapat tak hingga banyak solusi, sedangkan hasil 0=d, d ≠ 0, menunjukkan tidak ada solusi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Klasifikasikan sistem 3x−2y=5 dan 6x−4y=10. Kalikan persamaan pertama dengan 2: 6x−4y=10. Kurangkan hasil tersebut dari persamaan kedua: 0x+0y=0, atau 0=0. Jadi, kedua persamaan menyatakan garis yang berhimpit dan sistem memiliki tak hingga banyak solusi. Verifikasi: persamaan kedua tepat dua kali persamaan pertama. <strong>Latihan:</strong> Klasifikasikan sistem 4x+6y=8 dan 2x+3y=5; nyatakan apakah sistem konsisten dan berapa banyak solusinya.</p>

  <h4>Batas Cakupan</h4>
  <p>Hindari membagi koefisien yang nol; garis vertikal tetap tercakup. Pembahasan ini mengklasifikasikan pasangan garis berdasarkan hubungan persamaannya, bukan berdasarkan pengukuran kemiringan pada gambar.</p>

  <h4>Keterkaitan</h4>
  <p>Kelipatan yang sama pada seluruh persamaan menjelaskan munculnya identitas atau kontradiksi pada Bab 4E. Pembedaan ini juga menjadi contoh awal konsistensi sistem linear. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), §2.2, §2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, Linear Algebra and Its Applications, 5th ed. (2016), §1.2, §1.3.</p>

  </details>

  <details>
  <summary><h3>C. Bidang dan garis irisan di ruang tiga</h3></summary>

  <p><strong>Catatan:</strong> Satu huruf bebas harus menggerakkan titik di ruang tiga, bukan sekadar memberi nilai satu koordinat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan sistem dua persamaan linear dalam tiga variabel sebagai dua bidang yang beririsan, lalu menyatakan irisan tersebut secara parametrik ketika kedua kendala independen dan irisan berupa garis. Pembaca mampu menghubungkan parameter dengan ketiga koordinat titik pada garis.</p>

  <h4>Poin bahasan</h4>
  <p>Persamaan ax+by+cz=d dengan (a,b,c) ≠ (0,0,0) menyatakan bidang di ℝ³; dua bidang berbeda yang beririsan pada garis memberikan satu derajat kebebasan; variabel bebas dapat ditetapkan sebagai parameter t; setiap koordinat pada garis harus dinyatakan sebagai fungsi t; substitusi bentuk parametrik ke kedua persamaan memverifikasi seluruh titik pada garis irisan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Bidang linear di ℝ³ ditulis ax+by+cz=d, dengan (a,b,c) ≠ (0,0,0). Bentuk parametrik garis irisan dapat ditulis (x,y,z)=(x₀,y₀,z₀)+t(u,v,w), dengan t ∈ ℝ; (x₀,y₀,z₀) adalah satu titik pada garis dan (u,v,w) adalah arah pergerakannya. Dalam pembahasan ini, parameter juga dapat ditampilkan langsung melalui tiga rumus koordinat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Eliminasi atau substitusikan persamaan hingga dua variabel dinyatakan dalam satu variabel bebas. Tetapkan variabel bebas tersebut sama dengan t ∈ ℝ, lalu tulis x(t), y(t), dan z(t) secara eksplisit. Pilih satu nilai t untuk memperoleh titik pangkal jika diperlukan, dan baca perubahan koordinat saat t berubah sebagai arah garis. Substitusikan ketiga rumus koordinat ke setiap persamaan bidang; hasilnya harus menjadi identitas yang berlaku untuk semua t.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tentukan garis irisan bidang x+y+z=5 dan x−y=1. Tetapkan z=t. Dari persamaan kedua, x=y+1. Substitusikan ke persamaan pertama: (y+1)+y+t=5, sehingga 2y=4−t dan y=2−t/2. Maka x=y+1=3−t/2. Irisannya adalah (x,y,z)=(3−t/2, 2−t/2, t), dengan t ∈ ℝ. Verifikasi: (3−t/2)+(2−t/2)+t=5 dan (3−t/2)−(2−t/2)=1 untuk setiap t. <strong>Latihan:</strong> Nyatakan secara parametrik irisan bidang 2x+y+z=4 dan x−z=1, kemudian periksa hasilnya dengan substitusi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membangun teori normal atau hasil kali silang; cukup koordinat konkret. Pembahasan berfokus pada kasus dua bidang independen yang beririsan pada garis, bukan pada dua bidang berhimpit atau dua bidang sejajar berbeda.</p>

  <h4>Keterkaitan</h4>
  <p>Penulisan tiga koordinat diperluas menjadi bentuk vektor parametrik pada Bab 7D. Parameter menunjukkan variabel bebas dalam sistem yang memiliki tak hingga banyak solusi. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), §2.1, §2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, Linear Algebra and Its Applications, 5th ed. (2016), §1.2, §1.3.</p>

  </details>

  <details>
  <summary><h3>D. Tiga bidang dengan garis bersama</h3></summary>

  <p><strong>Catatan:</strong> Persamaan tambahan dapat benar-benar hadir di soal tanpa menyusutkan irisan yang sudah ada.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali bahwa persamaan ketiga dapat merupakan akibat linear dari dua persamaan lain, sehingga tidak menambah kendala baru. Pembaca mampu menentukan garis yang menjadi irisan bersama tiga bidang dengan mempertahankan satu parameter.</p>

  <h4>Poin bahasan</h4>
  <p>Tiga persamaan dalam tiga variabel tidak selalu menghasilkan satu titik; persamaan ketiga dapat menjadi kombinasi linear dua persamaan pertama; jika demikian, pemenuhan dua persamaan pertama otomatis menjamin pemenuhan persamaan ketiga; solusi bersama dapat berupa garis dengan satu parameter; pengujian hubungan linear harus mencakup koefisien dan konstanta pada ruas kanan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan disebut redundan terhadap persamaan lain apabila persamaan itu merupakan kombinasi linear dari persamaan-persamaan tersebut dan tidak menambahkan kendala pada himpunan solusi. Untuk persamaan linear, hubungan ini mencakup koefisien variabel dan konstanta. Tiga bidang memiliki garis bersama apabila himpunan titik yang memenuhi ketiga persamaan sama dengan garis irisan yang ditentukan oleh dua kendala independen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah tripel koefisien dan konstanta persamaan ketiga merupakan jumlah atau kombinasi linear persamaan sebelumnya. Jika persamaan ketiga merupakan akibatnya, selesaikan dua persamaan independen dengan eliminasi, tetapkan variabel bebas t, dan tulis ketiga koordinat solusi sebagai fungsi t. Substitusikan bentuk parametrik ke ketiga persamaan; persamaan redundan akan terpenuhi secara otomatis. Jangan menyimpulkan redundansi hanya dari kemiripan koefisien variabel tanpa memeriksa konstanta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tentukan irisan bersama bidang x+y+z=6, x−y=2, dan 2x+z=8. Jumlahkan dua persamaan pertama: (x+y+z)+(x−y)=6+2, sehingga 2x+z=8; ini tepat sama dengan persamaan ketiga. Untuk menyatakan solusinya, tetapkan y=t. Dari x−y=2 diperoleh x=t+2. Substitusikan ke x+y+z=6: (t+2)+t+z=6, sehingga z=4−2t. Jadi, solusi bersama adalah (x,y,z)=(t+2,t,4−2t), dengan t ∈ ℝ. Verifikasi: x+y+z=6, x−y=2, dan 2x+z=2(t+2)+(4−2t)=8. <strong>Latihan:</strong> Tentukan himpunan solusi bersama sistem x+y+z=7, 2x−y=1, dan 3x+z=8; periksa apakah persamaan ketiga menambah kendala.</p>

  <h4>Batas Cakupan</h4>
  <p>Redundansi tidak berarti sistem kosong dan tidak berarti semua persamaan identik. Contoh ini membahas persamaan ketiga yang mengikuti dua persamaan sebelumnya; kasus tiga bidang yang beririsan pada satu titik atau tidak memiliki irisan bersama berada di luar fokus subbab.</p>

  <h4>Keterkaitan</h4>
  <p>Ide kendala turunan mendahului operasi penjumlahan baris Bab 3C dan pembacaan rank Bab 10A. Persamaan redundan menjadi contoh bahwa jumlah persamaan tidak selalu sama dengan jumlah kendala independen. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), §2.3, §2.4; David C. Lay, Steven R. Lay, Judi J. McDonald, Linear Algebra and Its Applications, 5th ed. (2016), §1.3, §1.4.</p>

  </details>

  <details>
  <summary><h3>E. Persamaan degenerat dan ruang seluruhnya</h3></summary>

  <p><strong>Catatan:</strong> Sebelum menggambar, pembaca harus memastikan persamaan memang mendefinisikan objek geometris yang disebut.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan persamaan linear yang menyatakan garis atau bidang dari persamaan degenerat yang himpunan solusinya adalah seluruh ruang atau himpunan kosong. Pembaca mampu menentukan dampak persamaan semacam itu terhadap irisan dengan persamaan lain.</p>

  <h4>Poin bahasan</h4>
  <p>Jika semua koefisien variabel nol dan konstanta juga nol, persamaan berlaku untuk setiap titik pada ruang yang dibahas; jika semua koefisien variabel nol tetapi konstanta tidak nol, persamaan tidak memiliki solusi; persamaan 0x+0y=0 menyatakan seluruh ℝ², bukan sebuah garis; persamaan 0x+0y=1 menyatakan himpunan kosong; irisan dengan persamaan lain mempertahankan himpunan solusi persamaan lain pada kasus 0=0, tetapi menjadi kosong pada kasus 0=1.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan linear umum dalam dua variabel ditulis ax+by=c. Jika a=b=0 dan c=0, persamaan 0=0 dipenuhi oleh semua (x,y) ∈ ℝ². Jika a=b=0 dan c≠0, persamaan 0=c mustahil dipenuhi dan himpunan solusinya kosong, dilambangkan ∅. Dengan cara yang sama, pada tiga variabel, persamaan 0x+0y+0z=0 berlaku pada seluruh ℝ³, sedangkan 0x+0y+0z=c dengan c≠0 tidak mempunyai solusi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum menafsirkan persamaan sebagai garis atau bidang, periksa seluruh koefisien variabel. Jika setidaknya satu koefisien tidak nol, persamaan menyatakan garis di ℝ² atau bidang di ℝ³. Jika semua koefisien nol, periksa konstanta: 0=0 berarti seluruh ruang dan 0=c, c≠0, berarti himpunan kosong. Untuk sistem, gabungkan hasil pemeriksaan ini dengan kendala lain: irisan seluruh ruang dengan himpunan lain adalah himpunan lain tersebut, sedangkan irisan himpunan kosong dengan himpunan apa pun tetap kosong.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tentukan irisan garis x+2y=5 dengan persamaan 0x+0y=0, lalu bandingkan dengan irisan garis yang sama dengan 0x+0y=1. Untuk persamaan pertama, 0x+0y=0 setara dengan 0=0 dan berlaku bagi setiap (x,y) ∈ ℝ². Karena itu, irisan sama dengan garis x+2y=5. Parametrisasi garis tersebut dengan menetapkan y=t; dari x+2t=5 diperoleh x=5−2t, sehingga irisannya adalah {(5−2t,t): t ∈ ℝ}. Untuk persamaan kedua, 0x+0y=1 setara dengan 0=1, yang mustahil; maka irisan dengan garis tersebut adalah ∅. Verifikasi: (5−2t)+2t=5 untuk setiap t, sedangkan tidak ada pasangan yang dapat memenuhi 0=1. <strong>Latihan:</strong> Tentukan himpunan solusi sistem 3x−y=4 dan 0x+0y=0; kemudian tentukan himpunan solusi sistem yang sama apabila persamaan keduanya diganti menjadi 0x+0y=−2.</p>

  <h4>Batas Cakupan</h4>
  <p>Bentuk linear dapat degenerat; jangan selalu menganggap setiap persamaan sebuah garis. Pembahasan ini membatasi diri pada koefisien variabel yang seluruhnya nol dan dampaknya terhadap himpunan solusi, tanpa membahas objek geometri degenerat lain.</p>

  <h4>Keterkaitan</h4>
  <p>Pembedaan seluruh ruang dan himpunan kosong menjadi penafsiran baris nol di Bab 4E: baris 0=0 tidak menambah kendala, sedangkan baris 0=c dengan c≠0 menyatakan inkonsistensi. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), §2.3, §2.4; David C. Lay, Steven R. Lay, Judi J. McDonald, Linear Algebra and Its Applications, 5th ed. (2016), §1.3, §1.4.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Operasi baris yang mempertahankan solusi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membuktikan bahwa tiga operasi baris elementer mempertahankan himpunan solusi karena masing-masing dapat dibatalkan. Ketelitian menerapkan operasi pada seluruh baris, termasuk ruas kanan, mencegah perubahan sistem yang tidak ekuivalen.</p>

  <details>
  <summary><h3>A. Menukar dua persamaan</h3></summary>

  <p><strong>Catatan:</strong> Pembuktian dimulai dari perubahan urutan yang paling sederhana agar arti ekuivalensi terlihat langsung: persamaan yang sama hanya disusun dalam urutan berbeda.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan dan membuktikan bahwa menukar urutan dua persamaan tidak mengubah himpunan solusi, serta menuliskan operasi yang membatalkan pertukaran tersebut.</p>

  <h4>Poin bahasan</h4>
  <p>Urutan persamaan tidak mengubah syarat yang harus dipenuhi secara bersamaan; pertukaran baris menukar seluruh koefisien dan ruas kanan pada dua persamaan; pertukaran baris merupakan operasinya sendiri sebagai invers, sebab menukar pasangan baris yang sama untuk kedua kalinya mengembalikan susunan semula; menukar baris berbeda dari menukar kolom, karena kolom berhubungan dengan urutan variabel.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi Rᵢ ↔ Rⱼ menyatakan pertukaran seluruh entri pada baris ke-i dan baris ke-j, termasuk entri ruas kanan dalam matriks diperluas. Himpunan solusi suatu sistem adalah himpunan semua tupel nilai variabel yang memenuhi setiap persamaannya; mengubah urutan persamaan tidak mengubah himpunan tersebut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menukar persamaan ke-i dan ke-j, terapkan Rᵢ ↔ Rⱼ pada baris lengkap. Operasi inversnya juga Rᵢ ↔ Rⱼ. Jika sistem semula ditulis sebagai S dan sistem setelah pertukaran sebagai S′, setiap tupel yang memenuhi S memenuhi persamaan-persamaan yang sama dalam S′, dan sebaliknya. Karena itu, himpunan solusi keduanya sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tukar urutan persamaan 3x + y = 7 dan x − y = 1. Matriks diperluasnya adalah [3, 1 | 7] dan [1, −1 | 1]. Setelah R₁ ↔ R₂, baris-barisnya menjadi [1, −1 | 1] dan [3, 1 | 7], yang menyatakan x − y = 1 dan 3x + y = 7. Dari persamaan pertama, x = 1 + y. Substitusi ke persamaan kedua memberi 3(1 + y) + y = 7, sehingga 4y = 4 dan y = 1; akibatnya x = 2. Verifikasi: 3(2) + 1 = 7 dan 2 − 1 = 1. Pertukaran kembali dengan R₁ ↔ R₂ mengembalikan urutan awal tanpa mengubah solusi.</p>
  <p>Latihan: Tukar urutan persamaan 2x + 3y = 13 dan x − 2y = −1. Tentukan solusi sistem dan jelaskan mengapa pertukaran urutan tidak mengubahnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Pertukaran baris hanya mengubah urutan persamaan. Pertukaran kolom dapat mengubah posisi koefisien terhadap variabel, sehingga bukan operasi yang mempertahankan makna sistem dengan label variabel tetap. Bab ini belum membahas strategi pemilihan pivot.</p>

  <h4>Keterkaitan</h4>
  <p>Pertukaran baris yang aman ini digunakan ketika calon pivot pertama bernilai nol pada Bab 5A. Gagasan kesamaan himpunan solusi juga menjadi dasar untuk menilai langkah eliminasi pada subbab-subbab berikutnya. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), §2.2, §2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, Linear Algebra and Its Applications, 5th ed. (2016), §1.2, §1.3.</p>

  </details>

  <details>
  <summary><h3>B. Mengalikan seluruh baris dengan skalar tak nol</h3></summary>

  <p><strong>Catatan:</strong> Pengali nol menghilangkan informasi dari persamaan. Contoh tersebut memperlihatkan mengapa syarat tak nol diperlukan agar operasi mempunyai invers.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan penskalaan baris pada semua entri, menjelaskan peran syarat skalar tak nol, dan menunjukkan secara matematis mengapa pengalian dengan nol tidak menjamin kesetaraan sistem.</p>

  <h4>Poin bahasan</h4>
  <p>Setiap koefisien dan ruas kanan dalam baris yang sama harus dikalikan dengan skalar yang sama; skalar tak nol c memiliki invers perkalian 1/c; penskalaan dengan c dan penskalaan balik dengan 1/c mempertahankan himpunan solusi; penskalaan dengan nol mengubah setiap persamaan pada baris menjadi 0 = 0 dan dapat menghapus syarat yang semula membatasi solusi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi Rᵢ ← cRᵢ menyatakan bahwa seluruh entri baris ke-i diganti dengan hasil perkalian setiap entri baris itu dengan skalar c. Operasi ini reversibel jika dan hanya jika c ≠ 0; operasi inversnya adalah Rᵢ ← (1/c)Rᵢ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk persamaan a₁x₁ + ⋯ + aₙxₙ = b pada baris ke-i, lakukan penskalaan menjadi ca₁x₁ + ⋯ + caₙxₙ = cb. Jika c ≠ 0, persamaan baru dapat dikalikan dengan 1/c untuk memperoleh persamaan semula. Terapkan faktor tersebut pada seluruh koefisien dan ruas kanan; jangan hanya mengubah salah satu sisi persamaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Ubah 5x − 10y = 15 dengan operasi R₁ ← (1/5)R₁. Baris [5, −10 | 15] menjadi [1, −2 | 3], sehingga persamaannya x − 2y = 3. Operasi balik R₁ ← 5R₁ mengembalikan [5, −10 | 15]. Sebagai pembanding, jika baris semula dikalikan nol, persamaan menjadi 0x + 0y = 0, yang dipenuhi semua pasangan (x, y); persamaan semula tidak dipenuhi oleh semua pasangan, misalnya (0, 0) tidak memenuhi 5x − 10y = 15. Jadi, pengalian dengan nol tidak ekuivalen.</p>
  <p>Latihan: Kalikan persamaan 6x + 9y = 12 dengan −1/3, lalu tuliskan operasi inversnya dan jelaskan mengapa pengalian dengan nol tidak dapat digunakan sebagai operasi yang dapat dibatalkan.</p>

  <h4>Batas Cakupan</h4>
  <p>Skalar yang digunakan boleh positif, negatif, bilangan bulat, atau pecahan, tetapi harus bernilai tak nol untuk menjamin operasi invers. Pembahasan ini menyangkut penskalaan seluruh satu baris, bukan pengalian satu koefisien saja.</p>

  <h4>Keterkaitan</h4>
  <p>Larangan membagi dengan nol juga mendasari percabangan kasus ketika nilai parameter menentukan apakah suatu langkah eliminasi sah, sebagaimana dibahas pada Bab 12B. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), §2.2, §2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, Linear Algebra and Its Applications, 5th ed. (2016), §1.2, §1.3.</p>

  </details>

  <details>
  <summary><h3>C. Menambahkan kelipatan baris lain</h3></summary>

  <p><strong>Catatan:</strong> Baris sumber dipertahankan agar operasi invers dapat dituliskan secara langsung dan tidak bergantung pada perubahan baris sasaran.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih kelipatan suatu baris untuk menghilangkan koefisien tertentu, menerapkan perubahan pada seluruh baris sasaran, serta membuktikan bahwa langkah tersebut dapat dibatalkan.</p>

  <h4>Poin bahasan</h4>
  <p>Baris sumber Rⱼ tidak berubah ketika kelipatannya ditambahkan ke baris sasaran Rᵢ; pemilihan c dapat meniadakan entri sasaran dengan menyelesaikan persamaan aᵢₖ + caⱼₖ = 0; operasi invers diperoleh dengan mengganti c menjadi −c; untuk i ≠ j, c boleh bernilai nol, sedangkan penggunaan baris yang sama sebagai sumber dan sasaran harus dinilai tersendiri.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk i ≠ j, notasi Rᵢ ← Rᵢ + cRⱼ menyatakan bahwa baris sasaran Rᵢ diganti dengan jumlah baris itu dan c kali baris sumber Rⱼ. Operasi inversnya adalah Rᵢ ← Rᵢ − cRⱼ. Jika entri pada kolom k masing-masing adalah aᵢₖ dan aⱼₖ, entri baru pada baris sasaran ialah aᵢₖ + caⱼₖ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk meniadakan entri aᵢₖ, cari c yang memenuhi aᵢₖ + caⱼₖ = 0. Jika aⱼₖ ≠ 0, pilih c = −aᵢₖ/aⱼₖ. Kemudian hitung Rᵢ + cRⱼ untuk setiap posisi, termasuk ruas kanan, dan biarkan Rⱼ tetap. Operasi balik menggunakan Rᵢ ← Rᵢ − cRⱼ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Selesaikan sistem 6x + 2y = 14 dan 3x − 4y = 1. Susun baris sebagai [6, 2 | 14] dan [3, −4 | 1]. Untuk menghilangkan koefisien x pada baris kedua, lakukan R₂ ← R₂ − (1/2)R₁. Setengah baris pertama adalah [3, 1 | 7], sehingga baris kedua menjadi [3, −4 | 1] − [3, 1 | 7] = [0, −5 | −6]. Maka −5y = −6, sehingga y = 6/5. Substitusi ke persamaan pertama memberi 6x + 12/5 = 14, jadi x = 29/15. Verifikasi: 6(29/15) + 2(6/5) = 58/5 + 12/5 = 14, dan 3(29/15) − 4(6/5) = 29/5 − 24/5 = 1. Operasi tersebut dibatalkan dengan R₂ ← R₂ + (1/2)R₁.</p>
  <p>Latihan: Pada sistem 5x + 3y = 16 dan 10x − y = 8, gunakan operasi penambahan kelipatan baris untuk menghilangkan koefisien x pada baris kedua. Teruskan hingga memperoleh solusi dan verifikasi hasilnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk i ≠ j, c boleh nol dan operasi selalu reversibel dengan Rᵢ ← Rᵢ − cRⱼ. Jika baris yang sama digunakan sebagai sumber dan sasaran, hasilnya (1 + c)Rᵢ; operasi itu tidak reversibel ketika c = −1. Penskalaan baris Rᵢ ← cRᵢ merupakan jenis operasi berbeda dan memerlukan c ≠ 0.</p>

  <h4>Keterkaitan</h4>
  <p>Pemilihan kelipatan untuk meniadakan entri dilakukan secara sistematis dalam eliminasi pada Bab 5B. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), §2.2, §2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, Linear Algebra and Its Applications, 5th ed. (2016), §1.2, §1.3.</p>

  </details>

  <details>
  <summary><h3>D. Ruas kanan mengikuti operasi yang sama</h3></summary>

  <p><strong>Catatan:</strong> Kolom konstanta merupakan bagian dari persamaan yang diwakili baris, bukan catatan terpisah. Karena itu, setiap operasi baris harus diterapkan juga pada ruas kanan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperlakukan matriks diperluas secara konsisten, menghitung perubahan ruas kanan dalam eliminasi, dan mendeteksi hasil yang salah akibat hanya mengoperasikan kolom koefisien.</p>

  <h4>Poin bahasan</h4>
  <p>Baris matriks diperluas mewakili satu persamaan lengkap, termasuk nilai pada ruas kanannya; operasi baris yang sah diterapkan serentak pada semua entri dalam baris sasaran; hasil operasi dapat dibaca kembali sebagai persamaan baru; perubahan koefisien tanpa perubahan ruas kanan yang sesuai umumnya menghasilkan sistem yang berbeda.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Matriks diperluas [A|b] terdiri atas matriks koefisien A dan kolom ruas kanan b. Untuk sistem Ax = b, setiap baris [aᵢ₁, …, aᵢₙ | bᵢ] menyatakan persamaan aᵢ₁x₁ + ⋯ + aᵢₙxₙ = bᵢ. Semua operasi pada baris berlaku pada seluruh entri di kedua sisi garis pemisah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan setiap persamaan sebagai satu baris [aᵢ₁, …, aᵢₙ | bᵢ]. Saat melakukan Rᵢ ← Rᵢ + cRⱼ, hitung entri baru setiap kolom koefisien dengan aturan aᵢₖ + caⱼₖ dan entri ruas kanan dengan aturan bᵢ + cbⱼ. Setelah operasi, baca kembali baris sebagai persamaan untuk memeriksa konsistensi tanda dan konstanta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Diberikan sistem 2x + 3y = 8 dan 5x − y = 4, dengan baris [2, 3 | 8] dan [5, −1 | 4]. Lakukan R₂ ← R₂ − 2R₁. Dua kali baris pertama adalah [4, 6 | 16]. Maka baris kedua yang baru ialah [5, −1 | 4] − [4, 6 | 16] = [1, −7 | −12], sehingga sistem hasilnya memuat x − 7y = −12. Mengabaikan ruas kanan akan menghasilkan konstanta yang salah. Verifikasi solusi sistem asal: dari x − 7y = −12 diperoleh x = 7y − 12; substitusi ke persamaan pertama memberi 2(7y − 12) + 3y = 8, jadi 17y = 32 dan y = 32/17, lalu x = 20/17. Nilai ini memenuhi kedua persamaan asal.</p>
  <p>Latihan: Untuk sistem 3x + 2y = 7 dan 4x − 3y = 6, lakukan R₂ ← R₂ − R₁ pada matriks diperluas. Tuliskan persamaan baris baru dan jelaskan perubahan ruas kanannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada penafsiran persamaan dan matriks diperluas, belum pada representasi operasi sebagai perkalian dengan matriks elementer. Garis pemisah pada [A|b] hanya menandai perbedaan antara koefisien dan ruas kanan; garis tersebut tidak membatasi cakupan operasi baris.</p>

  <h4>Keterkaitan</h4>
  <p>Kekeliruan tidak memperbarui ruas kanan dapat muncul sebagai jejak perhitungan yang harus diperbaiki pada Bab 18A. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), §2.2, §2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, Linear Algebra and Its Applications, 5th ed. (2016), §1.2, §1.3.</p>

  </details>

  <details>
  <summary><h3>E. Membatalkan operasi untuk membuktikan kesetaraan</h3></summary>

  <p><strong>Catatan:</strong> Argumen maju dan balik mengubah pengamatan numerik menjadi jaminan umum: operasi baris mempertahankan solusi karena memiliki operasi invers yang sah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan kesetaraan dua sistem dengan menunjukkan bahwa setiap solusi sistem pertama merupakan solusi sistem kedua dan bahwa operasi invers memulihkan implikasi sebaliknya.</p>

  <h4>Poin bahasan</h4>
  <p>Kesetaraan sistem berarti kedua sistem memiliki himpunan solusi yang sama, bukan sekadar satu solusi bersama; untuk membuktikan kesamaan himpunan, tunjukkan inklusi dalam dua arah; setiap operasi baris elementer mempunyai invers yang juga merupakan operasi baris elementer; uji satu tupel dapat memeriksa contoh, tetapi tidak membuktikan kesetaraan bagi semua solusi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sistem Ax = b, tuliskan S(A,b) = {x : Ax = b} sebagai himpunan solusinya. Dua sistem ekuivalen jika S(A,b) = S(A′,b′). Kesamaan himpunan ini dapat dibuktikan dengan menunjukkan S(A,b) ⊆ S(A′,b′) dan S(A′,b′) ⊆ S(A,b).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Misalkan satu langkah mengubah sistem S menjadi S′. Pertama, gunakan operasi baris untuk menunjukkan bahwa setiap solusi S memenuhi persamaan hasil, sehingga S(S) ⊆ S(S′). Kedua, terapkan operasi invers pada S′ untuk memperoleh S dan tunjukkan bahwa setiap solusi S′ memenuhi S, sehingga S(S′) ⊆ S(S). Kedua inklusi memberikan S(S) = S(S′). Untuk penskalaan, syarat skalar tak nol harus dipastikan sebelum memakai invers 1/c.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Pertimbangkan sistem x + 2y = 9 dan 4x − y = 3. Pada matriks diperluas, lakukan R₂ ← R₂ − 4R₁. Baris kedua [4, −1 | 3] dikurangi 4[1, 2 | 9] = [4, 8 | 36], sehingga diperoleh [0, −9 | −33], atau −9y = −33. Operasi inversnya adalah R₂ ← R₂ + 4R₁. Jika (x, y) memenuhi sistem semula, kombinasi persamaan kedua dikurangi empat kali persamaan pertama juga terpenuhi. Sebaliknya, jika memenuhi sistem hasil, menjumlahkan empat kali persamaan pertama pada persamaan hasil memulihkan persamaan kedua semula. Jadi kedua sistem mempunyai himpunan solusi yang sama. Penyelesaian memberi y = 11/3 dan x = 5/3. Verifikasi: 5/3 + 2(11/3) = 9 dan 4(5/3) − 11/3 = 3.</p>
  <p>Latihan: Pada sistem 2x − y = 1 dan 3x + 4y = 18, lakukan R₂ ← R₂ − (3/2)R₁. Tuliskan operasi invers dan buktikan bahwa himpunan solusi tidak berubah.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti ini berlaku untuk operasi baris yang reversibel. Menguji satu atau beberapa tupel saja tidak cukup untuk membuktikan kesamaan himpunan solusi secara umum; diperlukan argumen yang mencakup setiap solusi melalui operasi maju dan balik.</p>

  <h4>Keterkaitan</h4>
  <p>Jaminan bahwa langkah eliminasi tidak kehilangan atau menambahkan solusi digunakan untuk membuktikan kelengkapan parameterisasi pada Bab 7E. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), §2.2, §2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, Linear Algebra and Its Applications, 5th ed. (2016), §1.2, §1.3.</p>

  </details>

  <details>
  <summary><h3>F. Mengapa operasi kolom bukan operasi baris</h3></summary>

  <p><strong>Catatan:</strong> Kolom koefisien terikat pada urutan variabel. Mengubah posisi kolom tanpa menyesuaikan label variabel dapat mengubah arti sistem, meskipun angka-angkanya tampak teratur.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan perubahan urutan persamaan dari perubahan urutan variabel, menjelaskan dampak pertukaran kolom terhadap koordinat solusi, dan mempertahankan label variabel secara konsisten.</p>

  <h4>Poin bahasan</h4>
  <p>Baris mewakili persamaan, sedangkan kolom koefisien mewakili variabel menurut urutan yang telah ditetapkan; menukar baris hanya menyusun ulang persamaan, tetapi menukar kolom mengubah koefisien yang melekat pada variabel; pertukaran dua kolom dapat ditafsirkan sebagai pertukaran urutan koordinat jika label variabel juga dipertukarkan; dengan label variabel tetap, sistem setelah pertukaran kolom umumnya mempunyai persamaan dan himpunan solusi yang berbeda.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam urutan variabel x₁, …, xₙ, kolom ke-j pada matriks koefisien berisi koefisien xⱼ. Menukar kolom yang bersesuaian dengan x dan y berarti menukar koefisien kedua variabel pada setiap persamaan. Jika variabel juga dilabel ulang, koordinat solusi harus ditafsirkan ulang dalam urutan yang baru.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menilai pertukaran kolom, tetapkan dahulu urutan variabel. Tuliskan persamaan sebelum dan sesudah pertukaran dengan label tersebut tetap; hitung solusi keduanya; lalu bandingkan apakah solusinya sama atau hanya bertukar koordinat. Jika tujuan pertukaran hanya menyusun ulang urutan variabel, catat perubahan urutan koordinat dan terapkan pelabelan yang sesuai. Jangan menganggap pertukaran kolom sebagai operasi baris yang otomatis mempertahankan sistem dengan label tetap.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Sistem 2x + y = 6 dan 3x + 2y = 11 mempunyai solusi x = 1 dan y = 4, sebab 2(1) + 4 = 6 dan 3(1) + 2(4) = 11. Matriks koefisiennya adalah [2, 1] dan [3, 2]. Jika kedua kolom ditukar sementara label x dan y tetap, sistem menjadi x + 2y = 6 dan 2x + 3y = 11. Sistem baru memiliki solusi x = 4 dan y = 1: 4 + 2(1) = 6 dan 2(4) + 3(1) = 11. Solusi koordinatnya bertukar karena koefisien x dan y ditukar, bukan karena operasi tersebut mempertahankan himpunan solusi dengan label tetap.</p>
  <p>Latihan: Sistem 3x + 2y = 13 dan x + 4y = 9 memiliki solusi x = 2 dan y = 3. Tukar kedua kolom koefisien dengan label variabel tetap, lalu tentukan solusi sistem baru dan jelaskan hubungan koordinatnya dengan solusi semula.</p>

  <h4>Batas Cakupan</h4>
  <p>Metode utama buku ini hanya menggunakan operasi baris elementer untuk menyelesaikan sistem. Subbab ini menjelaskan perbedaan makna operasi kolom, tetapi tidak mengembangkan prosedur pivot kolom atau teori transformasi kolom secara umum.</p>

  <h4>Keterkaitan</h4>
  <p>Penafsiran setiap kolom mengikuti urutan variabel yang ditetapkan pada Bab 1B; operasi matriks yang lebih umum dibahas dalam Buku 08. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), §2.1, §2.2; David C. Lay, Steven R. Lay, Judi J. McDonald, Linear Algebra and Its Applications, 5th ed. (2016), §1.1, §1.2.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Matriks diperbesar dan bentuk eselon</h2></summary>

<p><strong>Catatan:</strong> Menetapkan bentuk eselon baris (REF) serta letak pivot untuk sistem persegi maupun persegi panjang. Pembacaan ukuran, posisi pivot, dan baris terakhir harus dilakukan pada matriks diperbesar agar informasi dari koefisien maupun konstanta tetap terjaga.</p>

  <details>
  <summary><h3>A. Membaca ukuran matriks diperbesar</h3></summary>

  <p><strong>Catatan:</strong> Pencocokan jumlah kolom dengan daftar variabel menjadi pemeriksaan awal sebelum aritmetika. Kolom konstanta berada di luar kolom koefisien dan tidak mewakili variabel tambahan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan m persamaan dan n variabel dengan ukuran matriks koefisien, vektor konstanta, serta matriks diperbesar; pembaca juga mampu memeriksa bahwa setiap baris menyatakan satu persamaan dan setiap kolom koefisien berpadanan dengan satu variabel.</p>

  <h4>Poin bahasan</h4>
  <p>m persamaan direpresentasikan oleh m baris; n variabel direpresentasikan oleh n kolom koefisien; vektor konstanta b memiliki m entri dan ditulis sebagai kolom; matriks diperbesar [A|b] memiliki n+1 kolom, dengan kolom terakhir berisi konstanta dan bukan koefisien variabel; ukuran matriks diperbesar menjadi m×(n+1), baik untuk sistem persegi maupun persegi panjang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sistem linear dengan m persamaan dan n variabel, matriks koefisien ditulis A ∈ ℝ<sup>m×n</sup>, vektor konstanta b ∈ ℝ<sup>m</sup>, dan vektor variabel x ∈ ℝ<sup>n</sup>. Sistem ditulis Ax=b, sedangkan matriks diperbesarnya ialah [A|b] ∈ ℝ<sup>m×(n+1)</sup>. Baris ke-i memuat koefisien persamaan ke-i dan konstanta pada persamaan yang sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan banyak persamaan m dan banyak variabel n; tetapkan urutan variabel, misalnya x₁,…,xₙ; bentuk A dengan memasukkan koefisien sesuai urutan tersebut dan b dengan memasukkan konstanta dalam urutan persamaan; gabungkan keduanya sebagai [A|b]; periksa bahwa A memiliki m baris dan n kolom, b memiliki m entri, serta [A|b] memiliki m baris dan n+1 kolom. Jika terdapat suku variabel yang tidak muncul dalam suatu persamaan, masukkan koefisien nol pada kolom variabel itu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Nyatakan sistem 2x−y+3z=7 dan x+4y−z=−2 sebagai matriks. Urutan variabel ditetapkan x,y,z. Baris pertama koefisiennya (2,−1,3) dengan konstanta 7; baris kedua koefisiennya (1,4,−1) dengan konstanta −2. Jadi A=[[2,−1,3],[1,4,−1]] berukuran 2×3, b=[7,−2]ᵀ berukuran 2×1, dan [A|b]=[[2,−1,3,7],[1,4,−1,−2]] berukuran 2×4. Verifikasi: ada dua persamaan, tiga variabel, dan tepat satu kolom tambahan untuk konstanta. Latihan: Tuliskan matriks koefisien, vektor konstanta, dan matriks diperbesar untuk sistem 3u+2v=5, −u+4v=6, 2u−v=−1; nyatakan ukuran masing-masing.</p>

  <h4>Batas Cakupan</h4>
  <p>Matriks adalah objek matematis yang menyimpan koefisien dan konstanta, bukan tabel data Markdown. Pembahasan ini membatasi diri pada pembentukan dan pemeriksaan ukuran; operasi baris elementer serta penentuan himpunan solusi dibahas pada subbab dan bab berikutnya.</p>

  <h4>Keterkaitan</h4>
  <p>Ukuran A menentukan bahwa masukan Ax berupa vektor di ℝⁿ dan hasilnya berada di ℝᵐ; hubungan ini menjadi landasan pembahasan transformasi linear pada Bab 11A. Bentuk Ax=b juga menghubungkan representasi sistem dengan operasi baris pada Bab 5. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), §1.1, §2.1; David C. Lay, Steven R. Lay, Judi J. McDonald, Linear Algebra and Its Applications, 5th ed. (2016), §1.1, §1.2.</p>

  </details>

  <details>
  <summary><h3>B. Entri pemimpin dan baris nol</h3></summary>

  <p><strong>Catatan:</strong> Pemindaian harus mencakup kolom konstanta agar kontradiksi tidak tertutup oleh nol di bagian koefisien. Entri pemimpin menunjukkan posisi entri tak nol paling kiri pada suatu baris, tetapi perlu dibedakan dari statusnya sebagai pivot dalam proses eliminasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan entri pertama tak nol pada setiap baris matriks diperbesar, mengenali baris nol, dan menafsirkan entri pemimpin yang terletak pada kolom konstanta.</p>

  <h4>Poin bahasan</h4>
  <p>Pindai setiap baris dari kolom paling kiri ke kanan; entri tak nol pertama disebut entri pemimpin baris; baris yang seluruh entrinya nol tidak memiliki entri pemimpin; pemimpin pada kolom koefisien dapat menjadi pivot variabel, sedangkan pemimpin pada kolom konstanta menyatakan baris kontradiksi; pemimpin baris dan pivot dalam bentuk eselon berkaitan, tetapi istilah pivot merujuk pada posisi utama yang ditetapkan oleh proses eliminasi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk baris (a₁,…,aₙ;c) pada [A|b], entri pemimpin ialah aⱼ dengan indeks terkecil j yang memenuhi aⱼ≠0, jika entri demikian ada pada bagian koefisien. Jika a₁=⋯=aₙ=0 dan c≠0, entri pemimpin seluruh baris berada pada kolom konstanta dan baris menyatakan 0=c. Jika semua entri termasuk c bernilai nol, baris tersebut adalah baris nol dan tidak memiliki pemimpin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk setiap baris, periksa entri dari kolom pertama A sampai kolom terakhir [A|b]; catat indeks kolom entri tak nol pertama; tandai baris dengan seluruh entri nol secara terpisah; jika indeks pemimpin ≤n, catat bahwa posisi itu berada pada kolom variabel; jika indeks pemimpin =n+1, tuliskan persamaan yang diwakilinya sebagai 0=c dan periksa bahwa c≠0; jangan menganggap kolom konstanta sebagai variabel atau sebagai pivot variabel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Periksa baris (0,−3,5;8), (0,0,0;−6), dan (0,0,0;0). Pada baris pertama, kolom 1 bernilai 0, lalu kolom 2 bernilai −3≠0; jadi pemimpinnya berada di kolom 2 dan baris menyatakan −3x₂+5x₃=8. Pada baris kedua, ketiga koefisien bernilai 0 dan konstanta −6≠0; pemimpinnya berada di kolom konstanta dan baris menyatakan 0=−6, suatu kontradiksi. Pada baris ketiga, semua entri nol sehingga baris itu tidak memiliki pemimpin dan menyatakan 0=0. Verifikasi: pemindaian mencakup keempat entri pada setiap baris, termasuk kolom konstanta. Latihan: Tentukan entri pemimpin atau status baris untuk (4,0,−2;1), (0,0,7;−3), dan (0,0,0;0); nyatakan persamaan yang diwakili masing-masing baris.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemimpin pada kolom konstanta berarti kontradiksi, bukan variabel baru; satu baris seperti itu membuat seluruh sistem tidak konsisten. Penentuan banyak solusi dan pembuktian kriteria konsistensi dibahas lebih lanjut pada bab tentang rank dan ruang solusi.</p>

  <h4>Keterkaitan</h4>
  <p>Pemindaian seluruh baris mendukung pembacaan hasil eliminasi dan mencegah baris kontradiksi terlewat. Pivot pada kolom konstanta menjelaskan mengapa rank matriks diperbesar dapat melebihi rank matriks koefisien, sebagaimana dibahas pada Bab 10B. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), §2.2, §2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, Linear Algebra and Its Applications, 5th ed. (2016), §1.2, §1.3.</p>

  </details>

  <details>
  <summary><h3>C. Syarat bentuk eselon baris</h3></summary>

  <p><strong>Catatan:</strong> Bentuk eselon diperkenalkan sebagai sekumpulan syarat yang dapat diuji, bukan sebagai keharusan berbentuk diagonal. Bentuk eselon baris tidak mensyaratkan setiap pivot bernilai 1.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji apakah suatu matriks berada dalam bentuk eselon baris (REF) dengan memeriksa urutan baris, pergeseran posisi pivot, dan entri di bawah pivot, tanpa keliru mewajibkan pivot bernilai 1 atau entri di atas pivot bernilai 0.</p>

  <h4>Poin bahasan</h4>
  <p>Semua baris nol, jika ada, harus berada di bawah baris tak nol; entri pemimpin setiap baris tak nol harus terletak lebih ke kanan daripada entri pemimpin baris tak nol di atasnya; semua entri di bawah setiap pivot harus nol; nilai pivot boleh berupa bilangan tak nol selain 1; entri di atas pivot boleh tak nol pada REF dan baru diwajibkan nol dalam bentuk eselon baris tereduksi (RREF).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Matriks berada dalam REF jika memenuhi tiga syarat: baris nol berada di bawah semua baris tak nol; posisi pivot pada setiap baris tak nol bergeser ke kanan saat bergerak ke bawah; dan semua entri di bawah setiap pivot bernilai nol. Pivot adalah entri tak nol pertama pada baris tak nol dalam susunan eselon. REF tidak mengharuskan pivot bernilai 1 dan tidak mengharuskan entri di atas pivot bernilai nol; syarat tambahan tersebut termasuk dalam definisi RREF.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Temukan entri pemimpin pada setiap baris tak nol; periksa dari atas ke bawah bahwa tidak ada baris nol yang mendahului baris tak nol; jika posisi pivot baris ke-i adalah pᵢ, periksa p₁&lt;p₂&lt;⋯ untuk baris-baris tak nol berurutan; untuk setiap pivot pada kolom pᵢ dan baris i, periksa aₖ,pᵢ=0 bagi semua baris k&gt;i; jika salah satu syarat gagal, sebutkan syarat dan lokasi kegagalannya. Jangan menolak matriks hanya karena pivot bukan 1 atau karena terdapat entri tak nol di atas pivot.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Uji matriks [[3,−2,5],[0,−4,1],[0,0,0]]. Baris pertama memiliki pivot 3 di kolom 1; baris kedua memiliki pivot −4 di kolom 2; baris ketiga adalah baris nol. Baris nol berada di bawah baris tak nol, dan posisi pivot bergeser dari kolom 1 ke kolom 2. Entri di bawah pivot kolom 1 bernilai 0, begitu pula entri di bawah pivot kolom 2. Jadi matriks tersebut berada dalam REF, walaupun pivotnya bukan 1 dan terdapat entri tak nol di atas pivot kolom 2. Sebaliknya, [[0,2,1],[5,0,3]] bukan REF: pivot baris pertama berada di kolom 2, sedangkan pivot baris kedua berada di kolom 1, sehingga pivot tidak bergeser ke kanan. Verifikasi dilakukan dengan membandingkan posisi entri pemimpin kedua baris. Latihan: Tentukan apakah [[2,1,0],[0,0,−5],[0,0,0]] dan [[1,4,2],[0,3,−1],[0,2,6]] berada dalam REF; sebutkan syarat yang menentukan jawaban.</p>

  <h4>Batas Cakupan</h4>
  <p>Definisi REF dalam buku ini tidak mewajibkan pivot 1 dan tidak mewajibkan nol di atas pivot; kedua syarat tambahan itu termasuk dalam RREF. Perbedaan ini penting karena eliminasi maju dapat menghasilkan REF tanpa harus dilanjutkan menjadi RREF.</p>

  <h4>Keterkaitan</h4>
  <p>REF merupakan keluaran yang lazim dari tahap maju eliminasi Gauss pada Bab 5 dan menjadi masukan bagi normalisasi serta eliminasi balik pada Bab 6A. RREF memberikan bentuk yang lebih lanjut untuk membaca solusi. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), §2.2, §2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, Linear Algebra and Its Applications, 5th ed. (2016), §1.2, §1.3.</p>

  </details>

  <details>
  <summary><h3>D. Kolom yang dilewati saat mencari pivot</h3></summary>

  <p><strong>Catatan:</strong> Kemajuan algoritme diukur melalui posisi baris dan kolom yang sedang aktif, bukan melalui tuntutan bahwa pivot harus selalu berada pada diagonal. Kolom yang tidak memiliki pivot tetap menyimpan informasi tentang variabel.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melanjutkan eliminasi ketika kolom kandidat tidak menyediakan pivot, memahami bahwa pivot tidak harus berada pada posisi diagonal, dan mengenali kolom variabel yang tidak memiliki pivot sebagai kandidat variabel bebas setelah konsistensi sistem dipastikan.</p>

  <h4>Poin bahasan</h4>
  <p>Posisi pivot ditentukan oleh entri tak nol yang tersedia pada atau di bawah baris aktif, bukan oleh nomor diagonal; kolom kandidat yang seluruh entrinya nol pada bagian aktif dilewati; setelah pivot ditemukan, eliminasi meniadakan entri di bawahnya dan posisi baris aktif maju satu baris; kolom variabel tanpa pivot menjadi kolom bebas dalam pembacaan solusi; kolom konstanta tidak diperlakukan sebagai kolom variabel dan tetap diperiksa untuk mendeteksi kontradiksi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada eliminasi maju, baris aktif adalah baris pertama yang belum memiliki pivot, sedangkan kolom kandidat adalah kolom yang sedang diperiksa. Jika semua entri pada atau di bawah baris aktif dalam suatu kolom kandidat bernilai nol, kolom itu dilewati dan pencarian dilanjutkan ke kolom berikutnya. Kolom variabel tanpa pivot disebut kolom bebas setelah matriks mencapai REF; status ini tidak dengan sendirinya menjamin sistem konsisten.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dengan baris aktif r=1 dan kolom kandidat j=1 pada matriks [A|b]; jika ada entri tak nol pada baris r atau di bawahnya dalam kolom j, pilih salah satunya sebagai pivot, tukar baris jika diperlukan, lalu gunakan operasi Rᵢ←Rᵢ−(aᵢⱼ/aᵣⱼ)Rᵣ untuk meniadakan entri di bawah pivot; majukan r satu baris dan j satu kolom; jika tidak ada entri tak nol dalam kolom j pada bagian aktif, tandai kolom j tanpa pivot dan majukan j tanpa memajukan r; lanjutkan sampai baris aktif atau kolom variabel habis, lalu periksa kolom konstanta untuk baris kontradiksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Pertimbangkan matriks diperbesar [[0,2,1,5],[0,4,3,11]]. Kolom variabel pertama seluruhnya nol, sehingga kolom 1 dilewati dan baris aktif tetap baris pertama. Pivot pertama dipilih pada kolom 2, bernilai 2. Lakukan R₂←R₂−2R₁: (0,4,3;11)−2(0,2,1;5)=(0,0,1;1). Hasilnya [[0,2,1,5],[0,0,1,1]], yang berada dalam REF dengan pivot di kolom 2 dan 3. Kolom variabel 1 tidak memiliki pivot. Verifikasi: operasi baris mempertahankan persamaan, dan kolom konstanta tidak menjadi pivot dalam contoh ini. Latihan: Lakukan eliminasi maju pada matriks diperbesar [[0,3,−1,4],[0,6,2,10]]; tentukan kolom yang dilewati, posisi pivot, dan apakah ada baris kontradiksi.</p>

  <h4>Batas Cakupan</h4>
  <p>Kolom pertama yang seluruhnya nol tidak berarti seluruh sistem tidak mempunyai solusi. Kolom itu hanya menunjukkan bahwa tidak ada pivot pada variabel yang bersesuaian; konsistensi tetap ditentukan dengan memeriksa baris yang koefisiennya nol tetapi konstantanya tak nol.</p>

  <h4>Keterkaitan</h4>
  <p>Kolom variabel tanpa pivot menjadi variabel bebas yang didaftarkan dalam parameterisasi solusi pada Bab 7A, jika sistem konsisten. Prosedur melewati kolom dan tetap mencari pivot pada kolom berikutnya merupakan bagian dari eliminasi Gauss pada Bab 5. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), §2.2, §2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, Linear Algebra and Its Applications, 5th ed. (2016), §1.2, §1.5.</p>

  </details>

  <details>
  <summary><h3>E. Baris kontradiksi dan baris identitas</h3></summary>

  <p><strong>Catatan:</strong> Dua baris dengan semua koefisien nol dapat memiliki akibat logis yang berlawanan: satu menyatakan identitas dan satu lagi menyatakan kontradiksi. Keduanya harus dibaca pada matriks diperbesar, termasuk kolom konstanta.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan baris akhir sebagai persamaan, membedakan identitas 0=0 dari kontradiksi 0=c dengan c≠0, dan menyimpulkan bahwa satu kontradiksi saja membuat sistem tidak konsisten.</p>

  <h4>Poin bahasan</h4>
  <p>Baris (0,…,0;0) menyatakan identitas 0=0 dan tidak menambahkan kendala pada variabel; baris (0,…,0;c) dengan c≠0 menyatakan kontradiksi; baris nol dapat diabaikan saat menentukan kendala baru, tetapi harus dibedakan dari baris kontradiksi; satu baris kontradiksi cukup untuk meniadakan keberadaan solusi bagi seluruh sistem; parameter bebas pada baris lain tidak dapat mengatasi kontradiksi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam matriks diperbesar [A|b], baris (0,…,0;c) mewakili persamaan 0=c. Jika c=0, baris tersebut adalah baris identitas atau baris nol; jika c≠0, baris tersebut adalah baris kontradiksi. Sistem konsisten jika dan hanya jika tidak terdapat baris kontradiksi dalam bentuk eselon yang ekuivalen baris dengan sistem semula.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setelah eliminasi, periksa setiap baris matriks diperbesar; jika setidaknya satu koefisien variabel tak nol, baca baris sebagai persamaan yang masih membatasi variabel; jika semua koefisien nol, periksa konstanta c; untuk c=0, tandai sebagai identitas tanpa kendala baru; untuk c≠0, tandai sebagai kontradiksi dan simpulkan tidak ada solusi; hanya jika tidak ditemukan kontradiksi, lanjutkan menentukan variabel pivot dan variabel bebas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Pertimbangkan sistem x+2y=3, 2x+4y=7, dan 3x+6y=9. Matriks diperbesarnya ialah [[1,2,3],[2,4,7],[3,6,9]]. Lakukan R₂←R₂−2R₁ dan R₃←R₃−3R₁, sehingga diperoleh [[1,2,3],[0,0,1],[0,0,0]]. Baris kedua berarti 0x+0y=1, yaitu 0=1, sehingga merupakan kontradiksi. Baris ketiga berarti 0=0, yaitu identitas. Karena baris kedua mustahil dipenuhi, sistem tidak mempunyai solusi meskipun baris ketiga merupakan identitas. Verifikasi: persamaan pertama mengharuskan x+2y=3, sedangkan persamaan kedua mengharuskan x+2y=7/2; kedua tuntutan itu tidak dapat berlaku sekaligus. Latihan: Gunakan eliminasi baris pada sistem 2p−q=1, 4p−2q=2, dan 6p−3q=5; tentukan baris akhir yang muncul dan apakah sistem konsisten.</p>

  <h4>Batas Cakupan</h4>
  <p>Keberadaan satu baris kontradiksi mengalahkan kemungkinan memilih parameter bebas pada baris lain: sistem secara keseluruhan tetap tidak mempunyai solusi. Pembahasan ini menafsirkan baris hasil eliminasi; penghitungan dimensi ruang solusi dan parameterisasi lengkap dibahas pada bab tersendiri.</p>

  <h4>Keterkaitan</h4>
  <p>Pembacaan baris kontradiksi harus dilakukan sebelum menghitung parameter pada Bab 10D dan sebelum audit konsistensi pada Bab 18C. Kriteria ini juga berkaitan dengan perbandingan rank matriks koefisien dan matriks diperbesar pada Bab 10B. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), §2.3, §2.4; David C. Lay, Steven R. Lay, Judi J. McDonald, Linear Algebra and Its Applications, 5th ed. (2016), §1.2, §1.5.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Eliminasi Gauss dan substitusi balik</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas cara memperoleh dan memeriksa solusi sistem persamaan linear melalui eliminasi maju menuju bentuk eselon baris (REF), dilanjutkan substitusi balik. Setiap operasi dan hasil antara perlu dicatat agar proses dapat ditelusuri dan kesalahan dapat ditemukan.</p>

  <details>
  <summary><h3>A. Memilih pivot tak nol</h3></summary>

  <p><strong>Catatan:</strong> Pertukaran baris memungkinkan eliminasi berlanjut ketika entri pada posisi calon pivot bernilai nol. Pertukaran baris tidak mengubah nama variabel atau himpunan solusi sistem.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan calon pivot pada blok aktif, mengenali kapan entri calon pivot bernilai nol, dan memilih baris yang sesuai untuk dipindahkan ke posisi pivot. Pembaca juga mampu membedakan pertukaran baris dari pertukaran kolom.</p>

  <h4>Poin bahasan</h4>
  <p>Calon pivot adalah entri pada kolom aktif dan baris aktif; jika entri tersebut nol, pencarian dilanjutkan ke baris-baris di bawahnya dalam kolom yang sama; pertukaran dua baris adalah operasi elementer yang mempertahankan himpunan solusi; jika tidak ada entri tak nol pada bagian kolom aktif yang sedang diperiksa, kolom itu tidak menyediakan pivot untuk blok tersebut dan pencarian dapat dilanjutkan pada kolom berikutnya; dalam perhitungan eksak, nilai pecahan dipertahankan tanpa pembulatan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada matriks augmented, posisi aktif \((i,j)\) menunjuk entri pada baris aktif ke-\(i\) dan kolom koefisien aktif ke-\(j\). Entri tak nol yang dipilih sebagai pemimpin eliminasi disebut pivot, ditulis \(p=a_{ij}\ne 0\). Notasi \(R_i\leftrightarrow R_k\) menyatakan pertukaran baris ke-\(i\) dan ke-\(k\). Kolom konstanta tidak dipilih sebagai kolom pivot untuk variabel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dari posisi aktif \((i,j)\). Periksa entri \(a_{ij}\). Jika \(a_{ij}\ne0\), tetapkan \(p=a_{ij}\) sebagai pivot. Jika \(a_{ij}=0\), cari indeks \(k>i\) dengan \(a_{kj}\ne0\). Jika indeks semacam itu ditemukan, lakukan \(R_i\leftrightarrow R_k\), lalu tetapkan entri baru di posisi \((i,j)\) sebagai pivot. Jika tidak ditemukan, jangan membagi dengan nol; lanjutkan pencarian pada kolom koefisien berikutnya sesuai aturan eliminasi. Catat pertukaran yang dilakukan dan jangan menukar kolom, sebab pertukaran kolom akan mengubah urutan variabel yang diwakili.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pilih pivot pertama untuk matriks augmented \(\left[\begin{array}{cc|c}0&2&4\\1&3&7\end{array}\right]\). Entri pertama pada kolom koefisien pertama bernilai nol, sedangkan entri di bawahnya bernilai satu. Tukar baris: \(R_1\leftrightarrow R_2\), sehingga diperoleh \(\left[\begin{array}{cc|c}1&3&7\\0&2&4\end{array}\right]\). Pivot pertama sekarang adalah \(1\) pada posisi \((1,1)\), sehingga eliminasi di bawah pivot pertama tidak memerlukan operasi tambahan. Verifikasi singkat: pertukaran baris hanya mengubah urutan persamaan; sistemnya tetap \(x+3y=7\) dan \(2y=4\), dengan solusi \(y=2\) dan \(x=1\).<br><strong>Latihan:</strong> Untuk \(\left[\begin{array}{cc|c}0&-2&6\\4&1&9\end{array}\right]\), tentukan operasi baris yang diperlukan agar pivot pertama tak nol dan tuliskan matriks hasilnya. Apakah pertukaran kolom diperlukan?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pemilihan pivot dalam eliminasi eksak dan tidak membagi dengan pivot nol. Strategi pivot parsial untuk mengurangi galat pembulatan dalam komputasi numerik berada di luar cakupan. Jika suatu kolom aktif tidak memiliki entri tak nol pada baris-baris yang tersedia, proses tidak memaksakan pivot pada kolom itu.</p>

  <h4>Keterkaitan</h4>
  <p>Pemilihan pivot menggunakan pertukaran baris sebagai operasi elementer yang telah dibahas pada Bab 3A. Kasus sistem berparameter yang memerlukan pertukaran baris untuk nilai parameter tertentu dibahas pada Bab 12E. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2.</p>

  </details>

  <details>
  <summary><h3>B. Menghilangkan entri di bawah pivot</h3></summary>

  <p><strong>Catatan:</strong> Pengali eliminasi ditentukan dari syarat agar entri sasaran menjadi nol. Dengan demikian, operasi baris diperoleh dari perhitungan, bukan sekadar dihafal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung pengali eliminasi untuk setiap entri di bawah pivot, menerapkan operasi tersebut pada seluruh baris augmented, dan memeriksa bahwa entri sasaran benar-benar menjadi nol.</p>

  <h4>Poin bahasan</h4>
  <p>Pengali eliminasi adalah perbandingan antara entri yang hendak dihilangkan dan pivot; operasi dilakukan pada seluruh entri baris, termasuk kolom konstanta; baris pivot tidak berubah ketika operasi diterapkan pada baris di bawahnya; hasil operasi harus diperiksa pada kolom pivot dan pada ruas kanan; perhitungan rasional eksak mempertahankan pecahan tanpa pembulatan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika pivot \(p=a_{ij}\ne0\) berada pada baris \(i\), dan entri yang hendak dihilangkan pada baris \(k\) adalah \(a_{kj}\), pengali eliminasi ialah \(m_{ki}=a_{kj}/p\). Operasi yang digunakan adalah \(R_k\leftarrow R_k-m_{ki}R_i\). Entri baru pada posisi sasaran menjadi \(a_{kj}-m_{ki}p=0\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan pivot \(p\ne0\). Untuk setiap baris \(k\) di bawah baris pivot, hitung \(m_{ki}=a_{kj}/p\). Terapkan \(R_k\leftarrow R_k-m_{ki}R_i\) pada seluruh kolom matriks augmented. Periksa bahwa entri pada kolom pivot berubah menjadi \(a_{kj}-m_{ki}p=0\). Ulangi untuk setiap baris di bawah pivot dan catat nilai pengali agar jejak eliminasi dapat ditelusuri.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Hilangkan entri \(6\) di bawah pivot \(3\) pada \(\left[\begin{array}{cc|c}3&2&7\\6&-1&8\end{array}\right]\). Pengalinya \(m=6/3=2\). Lakukan \(R_2\leftarrow R_2-2R_1\): baris kedua menjadi \((6,-1,8)-2(3,2,7)=(6,-1,8)-(6,4,14)=(0,-5,-6)\). Matriks hasilnya \(\left[\begin{array}{cc|c}3&2&7\\0&-5&-6\end{array}\right]\). Verifikasi singkat: entri pertama baris kedua adalah \(6-2(3)=0\), dan sistem hasil memberi \(y=6/5\), lalu \(x=23/15\); substitusi ke persamaan asal memenuhi \(3x+2y=7\) dan \(6x-y=8\).<br><strong>Latihan:</strong> Pada \(\left[\begin{array}{cc|c}4&-3&5\\-8&2&-10\end{array}\right]\), hitung pengali eliminasi dan lakukan satu operasi untuk menghilangkan entri di bawah pivot. Tuliskan matriks hasilnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Semua hitungan dalam subbab ini menggunakan aritmetika eksak, termasuk pecahan. Pembulatan dan analisis galat numerik tidak dibahas. Operasi eliminasi diterapkan pada seluruh baris, bukan hanya pada koefisien di kolom pivot.</p>

  <h4>Keterkaitan</h4>
  <p>Operasi baris yang digunakan merupakan operasi elementer yang dapat dibalik, sebagaimana dibahas pada Bab 3C. Pengulangan eliminasi pada blok yang makin kecil dibahas pada Bab 5C. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2 dan §1.3.</p>

  </details>

  <details>
  <summary><h3>C. Mengulang proses pada blok tersisa</h3></summary>

  <p><strong>Catatan:</strong> Sistem tiga variabel memperlihatkan bahwa eliminasi merupakan pengulangan proses lokal pada blok yang tersisa. Entri nol yang telah dibuat di bawah pivot sebelumnya harus tetap terjaga.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melaksanakan eliminasi maju secara bertahap, memperbarui blok aktif setelah setiap pivot, mempertahankan nol yang telah terbentuk, dan mengenali kapan hasil telah mencapai bentuk eselon baris yang dapat diselesaikan dengan substitusi balik.</p>

  <h4>Poin bahasan</h4>
  <p>Setelah pivot dipilih, semua entri di bawahnya dalam kolom yang sama dihilangkan; blok aktif berikutnya terdiri atas baris di bawah pivot dan kolom di sebelah kanan kolom pivot; pertukaran baris dapat diperlukan lagi pada blok yang lebih kecil; baris nol dapat muncul dan ditempatkan di bawah baris tak nol; proses berhenti ketika tidak ada lagi kolom koefisien yang dapat menyediakan pivot.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Blok aktif adalah bagian matriks yang belum diproses, yaitu baris-baris di bawah pivot terakhir dan kolom-kolom koefisien di sebelah kanan kolom pivot tersebut. Bentuk eselon baris (REF) memiliki baris nol di bawah baris tak nol, posisi pivot yang bergeser ke kanan dari satu baris pivot ke baris berikutnya, serta entri nol di bawah setiap pivot.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada setiap tahap, cari pivot tak nol dalam blok aktif; jika diperlukan, tukar baris untuk memindahkannya ke baris aktif. Untuk setiap entri di bawah pivot, gunakan \(R_k\leftarrow R_k-(a_{kj}/p)R_i\). Setelah seluruh entri di bawah pivot menjadi nol, majukan baris aktif dan batasi pencarian pada kolom di sebelah kanan pivot. Ulangi sampai blok aktif habis. Setelah memperoleh REF, mulai substitusi balik dari baris tak nol terbawah dengan rumus \(x_i=(b_i-\sum_{j>i}a_{ij}x_j)/a_{ii}\), apabila pivot \(a_{ii}\ne0\).</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Selesaikan sistem \(x+y+z=6\), \(2x-y+z=3\), dan \(x+2y-z=2\). Matriks augmented awal adalah \(\left[\begin{array}{ccc|c}1&1&1&6\\2&-1&1&3\\1&2&-1&2\end{array}\right]\). Lakukan \(R_2\leftarrow R_2-2R_1\) dan \(R_3\leftarrow R_3-R_1\), sehingga diperoleh \(\left[\begin{array}{ccc|c}1&1&1&6\\0&-3&-1&-9\\0&1&-2&-4\end{array}\right]\). Untuk menghilangkan entri \(1\) di bawah pivot \(-3\), lakukan \(R_3\leftarrow R_3+\frac13R_2\). Hasilnya \(\left[\begin{array}{ccc|c}1&1&1&6\\0&-3&-1&-9\\0&0&-\frac73&-7\end{array}\right]\), yang merupakan REF. Substitusi balik memberikan \(-\frac73z=-7\), jadi \(z=3\); \(-3y-z=-9\), jadi \(y=2\); dan \(x+y+z=6\), jadi \(x=1\). Hasil akhir adalah \((x,y,z)=(1,2,3)\). Verifikasi: ketiga ruas kiri pada sistem asal berturut-turut bernilai \(6\), \(3\), dan \(2\).<br><strong>Latihan:</strong> Selesaikan \(x+y+z=5\), \(2x-y=1\), dan \(x+2y+z=6\). Tuliskan REF yang diperoleh sebelum melakukan substitusi balik.</p>

  <h4>Batas Cakupan</h4>
  <p>Eliminasi maju tidak menjamin bahwa setiap sistem menghasilkan matriks segitiga persegi dengan pivot pada setiap variabel. Baris nol, variabel bebas, atau baris yang menunjukkan ketakkonsistenan dapat muncul. Penentuan seluruh himpunan solusi untuk berbagai jenis sistem dibahas dalam pembahasan konsistensi dan ruang solusi.</p>

  <h4>Keterkaitan</h4>
  <p>Proses ini menerapkan syarat bentuk eselon yang dibahas pada Bab 4C dan menghasilkan sistem yang dapat diselesaikan melalui substitusi balik pada Bab 5D. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2 dan §2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2 dan §1.3.</p>

  </details>

  <details>
  <summary><h3>D. Substitusi balik pada sistem segitiga</h3></summary>

  <p><strong>Catatan:</strong> Persamaan dibaca dari bawah ke atas agar setiap variabel yang disubstitusikan telah diketahui dari baris sebelumnya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan sistem segitiga atas dengan memulai dari baris terbawah, membagi dengan pivot yang tak nol, lalu memasukkan hasil secara berurutan ke baris-baris di atasnya. Pembaca juga mampu mengenali kapan suatu baris menyatakan variabel bebas, bukan nilai tunggal.</p>

  <h4>Poin bahasan</h4>
  <p>Baris terbawah menentukan variabel paling kanan jika koefisiennya tak nol; setiap baris berikutnya di atasnya memuat variabel yang telah dihitung dan dapat digunakan untuk menentukan variabel sebelumnya; rumus penyelesaian membagi ruas kanan yang telah dikurangi kontribusi variabel di kanan; pivot nol tidak boleh digunakan sebagai pembagi; jika variabel bebas hadir, variabel pivot dinyatakan sebagai fungsi parameter.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Sistem segitiga atas berbentuk \(a_{ii}x_i+\sum_{j=i+1}^{n}a_{ij}x_j=b_i\) untuk \(i=1,\ldots,n\), dengan \(a_{ii}\ne0\) pada sistem segitiga atas tak singular. Substitusi balik menghitung variabel dalam urutan \(x_n,x_{n-1},\ldots,x_1\), menggunakan rumus \(x_i=(b_i-\sum_{j=i+1}^{n}a_{ij}x_j)/a_{ii}\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dari baris terakhir, hitung \(x_n=b_n/a_{nn}\) jika \(a_{nn}\ne0\). Untuk \(i=n-1,n-2,\ldots,1\), kurangi \(b_i\) dengan \(\sum_{j=i+1}^{n}a_{ij}x_j\), lalu bagi hasilnya dengan \(a_{ii}\). Catat setiap nilai secara eksak dan lanjutkan ke baris di atasnya. Jika koefisien diagonal suatu baris nol, jangan menerapkan rumus pembagian; periksa apakah baris tersebut memberikan syarat konsistensi atau memuat variabel bebas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Selesaikan sistem segitiga \(x+2y-z=4\), \(y+3z=10\), dan \(2z=6\). Dari baris terbawah, \(2z=6\), sehingga \(z=3\). Substitusikan ke baris kedua: \(y+3(3)=10\), jadi \(y=1\). Substitusikan \(y=1\) dan \(z=3\) ke baris pertama: \(x+2(1)-3=4\), sehingga \(x=5\). Hasil akhirnya \((x,y,z)=(5,1,3)\). Verifikasi: \(5+2(1)-3=4\), \(1+3(3)=10\), dan \(2(3)=6\).<br><strong>Latihan:</strong> Selesaikan dengan substitusi balik \(2x-y+z=1\), \(3y+2z=11\), dan \(4z=8\). Tuliskan nilai variabel dalam urutan \(z,y,x\) sebelum menyatakan tupel solusi.</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus substitusi balik dengan pembagian langsung berlaku apabila pivot pada baris yang digunakan tak nol. Jika terdapat variabel bebas, nilai variabel pivot harus dinyatakan sebagai fungsi parameter; variabel bebas tidak boleh dipaksa memiliki nilai tertentu tanpa syarat tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Substitusi balik dilaksanakan setelah eliminasi maju pada Bab 5C. Sesudah memperoleh kandidat solusi, setiap persamaan asal perlu diperiksa sebagaimana dibahas pada Bab 5E. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2 dan §1.3.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa solusi pada sistem asal</h3></summary>

  <p><strong>Catatan:</strong> Verifikasi harus dilakukan pada sistem asal, bukan hanya pada matriks antara. Cara ini membantu menemukan kesalahan tanda, kesalahan hitung, atau kesalahan penyalinan yang mungkin terbawa selama eliminasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji kandidat solusi dengan mensubstitusikannya ke setiap persamaan asal, menghitung residu untuk tiap persamaan, dan membedakan pembuktian bahwa satu tupel merupakan solusi dari pembuktian bahwa semua solusi telah ditemukan.</p>

  <h4>Poin bahasan</h4>
  <p>Residu mengukur selisih antara ruas kiri dan ruas kanan pada persamaan asal; residu nol untuk setiap persamaan menunjukkan bahwa kandidat memenuhi sistem; satu residu tak nol cukup untuk menolak kandidat sebagai solusi; pemeriksaan seluruh persamaan asal dapat mendeteksi kesalahan yang tidak tampak pada satu baris antara; verifikasi satu kandidat tidak membuktikan kelengkapan himpunan solusi jika sistem memiliki variabel bebas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sistem \(A\mathbf{x}=\mathbf{b}\) dan kandidat \(\widehat{\mathbf{x}}\), vektor residu didefinisikan sebagai \(\mathbf{r}=A\widehat{\mathbf{x}}-\mathbf{b}\). Komponen ke-\(i\), \(r_i\), adalah nilai ruas kiri persamaan ke-\(i\) setelah substitusi dikurangi konstanta di ruas kanannya. Kandidat merupakan solusi sistem tepat jika dan hanya jika \(\mathbf{r}=\mathbf{0}\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil kandidat \(\widehat{\mathbf{x}}=(\widehat{x}_1,\ldots,\widehat{x}_n)\). Untuk setiap persamaan asal, hitung ruas kiri dengan memasukkan seluruh komponen kandidat. Kurangi nilai tersebut dengan ruas kanan untuk memperoleh \(r_i\). Susun \(\mathbf{r}=(r_1,\ldots,r_m)\). Jika semua \(r_i=0\), kandidat memenuhi sistem; jika ada \(r_i\ne0\), kandidat bukan solusi. Untuk menyimpulkan bahwa tidak ada solusi lain, gunakan analisis sistem hasil eliminasi, bukan verifikasi satu kandidat saja.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Periksa kandidat \((x,y)=(3,2)\) pada sistem asal \(2x+y=8\) dan \(x-y=1\). Persamaan pertama memberikan residu \(r_1=2(3)+2-8=6+2-8=0\). Persamaan kedua memberikan \(r_2=3-2-1=0\). Jadi \(\mathbf{r}=(0,0)\), sehingga \((3,2)\) merupakan solusi sistem. Verifikasi ini membuktikan bahwa tupel tersebut memenuhi kedua persamaan, tetapi tidak sendirinya membuktikan bahwa tidak ada solusi lain.<br><strong>Latihan:</strong> Hitung vektor residu untuk kandidat \((u,v)=(2,-1)\) pada sistem \(3u+2v=4\) dan \(u-4v=6\). Tentukan apakah kandidat tersebut merupakan solusi.</p>

  <h4>Batas Cakupan</h4>
  <p>Residu nol membuktikan bahwa kandidat yang diuji memenuhi sistem asal. Pemeriksaan tersebut saja tidak membuktikan bahwa kandidat adalah satu-satunya solusi atau bahwa semua solusi telah ditemukan, terutama pada sistem singular. Kelengkapan himpunan solusi ditentukan melalui bentuk hasil eliminasi dan analisis variabel pivot serta variabel bebas.</p>

  <h4>Keterkaitan</h4>
  <p>Uji substitusi ini menerapkan pemeriksaan tupel solusi yang diperkenalkan pada Bab 1C dan menjadi kebiasaan penting dalam tugas integratif Bab 19A. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1 dan §2.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.1 dan §1.2.</p>

  </details>

  <details>
  <summary><h3>F. Membandingkan urutan eliminasi</h3></summary>

  <p><strong>Catatan:</strong> Dua urutan eliminasi yang sah dapat menghasilkan pecahan atau matriks antara yang berbeda. Perbedaan tersebut tidak menunjukkan bahwa salah satu jejak keliru selama operasi barisnya sah dan himpunan solusi akhirnya sama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan dua urutan operasi eliminasi pada sistem yang sama, menjelaskan mengapa hasil antara dapat berbeda, dan memeriksa bahwa kedua jalur menghasilkan himpunan solusi yang sama.</p>

  <h4>Poin bahasan</h4>
  <p>Pemilihan pivot atau pertukaran baris dapat mengubah koefisien antara dan jumlah pecahan yang muncul; operasi baris elementer mempertahankan himpunan solusi sistem; REF suatu matriks tidak harus tunggal, meskipun setiap REF yang sah merepresentasikan sistem yang ekuivalen; perbandingan jejak perlu mencakup matriks antara dan hasil akhir, bukan hanya nilai solusi; dalam konteks numerik, pemilihan pivot juga dapat memengaruhi galat pembulatan, tetapi persoalan tersebut berbeda dari perbandingan aljabar eksak.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua matriks augmented disebut ekuivalen baris apabila salah satunya dapat diperoleh dari yang lain melalui sejumlah berhingga operasi baris elementer. Operasi tersebut mempertahankan himpunan solusi. REF tidak tunggal karena urutan operasi yang berbeda dapat menghasilkan bentuk antara atau bentuk eselon yang berbeda. Bentuk eselon baris tereduksi (RREF), sebaliknya, bersifat tunggal untuk suatu matriks.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dari matriks augmented yang sama dan tentukan dua urutan eliminasi yang sah, misalnya memilih baris pivot yang berbeda melalui pertukaran baris. Pada setiap jalur, catat operasi baris yang dilakukan dan pastikan pivot yang digunakan tak nol. Lanjutkan eliminasi sampai diperoleh bentuk yang dapat diselesaikan. Bandingkan himpunan solusi kedua hasil; jika hasil antara berbeda, gunakan ekuivalensi baris dan substitusi balik untuk memastikan bahwa keduanya tetap merepresentasikan sistem asal yang sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Bandingkan dua urutan eliminasi untuk sistem \(3x+y=7\) dan \(x+2y=4\). Dengan baris pertama sebagai pivot, matriks augmented \(\left[\begin{array}{cc|c}3&1&7\\1&2&4\end{array}\right]\) diubah melalui \(R_2\leftarrow R_2-\frac13R_1\) menjadi \(\left[\begin{array}{cc|c}3&1&7\\0&\frac53&\frac53\end{array}\right]\). Maka \(y=1\), lalu \(3x+1=7\) memberikan \(x=2\). Dengan baris kedua sebagai pivot, tukar baris terlebih dahulu: \(\left[\begin{array}{cc|c}1&2&4\\3&1&7\end{array}\right]\). Lakukan \(R_2\leftarrow R_2-3R_1\), sehingga diperoleh \(\left[\begin{array}{cc|c}1&2&4\\0&-5&-5\end{array}\right]\). Maka \(y=1\), lalu \(x+2=4\) memberikan \(x=2\). Kedua jalur menghasilkan solusi yang sama, \((x,y)=(2,1)\), meskipun matriks antara berbeda. Verifikasi: \(3(2)+1=7\) dan \(2+2(1)=4\).<br><strong>Latihan:</strong> Untuk sistem \(2p+q=8\) dan \(p-3q=-7\), selesaikan dengan dua pilihan baris pivot pertama yang berbeda. Catat matriks antara pada tiap jalur dan bandingkan solusi akhirnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membandingkan jejak eliminasi secara aljabar eksak dan tidak menurunkan algoritme faktorisasi LU. Pengaruh pemilihan pivot terhadap stabilitas numerik, pembulatan, dan galat komputasi tidak dianalisis secara terperinci.</p>

  <h4>Keterkaitan</h4>
  <p>Perbedaan bentuk eselon baris dalam subbab ini dikontraskan dengan keunikan RREF yang dibahas pada Bab 6E. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2 dan §2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2 dan §1.3.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Gauss–Jordan dan eselon tereduksi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas reduksi Gauss–Jordan hingga bentuk eselon baris tereduksi (RREF), lalu menggunakan bentuk tersebut untuk membaca relasi antarvariabel dan memeriksa hasil reduksi. RREF memudahkan analisis solusi, tetapi keberadaan dan banyaknya solusi tetap merupakan sifat sistem persamaannya, bukan sifat proses reduksinya.</p>

  <details>
  <summary><h3>A. Menormalkan pivot menjadi satu</h3></summary>

  <p><strong>Catatan:</strong> Normalisasi adalah operasi tambahan untuk memperoleh pivot satu. Operasi ini dibedakan dari eliminasi yang menghasilkan bentuk eselon baris (REF), agar pembaca dapat melihat syarat khusus RREF.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah pivot tak nol menjadi satu dengan membagi seluruh entri pada baris terkait, termasuk entri pada ruas kanan matriks diperbesar, serta menjelaskan mengapa operasi tersebut mempertahankan himpunan solusi.</p>

  <h4>Poin bahasan</h4>
  <p>Operasi skala baris \(R_i\leftarrow cR_i\) diperbolehkan hanya untuk \(c\ne0\); jika pivot pada baris ke-\(i\) bernilai \(p\ne0\), normalisasi dilakukan dengan \(R_i\leftarrow \frac{1}{p}R_i\); operasi harus diterapkan pada seluruh entri baris, termasuk kolom konstanta; pembagian mengubah nilai entri lain pada baris yang sama, tetapi tidak mengubah persamaan yang diwakili karena kedua ruas dikalikan dengan skalar tak nol yang sama.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika baris \(i\) memiliki pivot \(p\ne0\), normalisasi pivot ditulis \(R_i\leftarrow R_i/p\), yang berarti setiap entri baris \(i\) dibagi dengan \(p\). Pada matriks diperbesar \([A\mid b]\), pembagian berlaku pada entri \(A\) maupun entri \(b\) di baris tersebut. Pivot adalah entri pemimpin tak nol dalam suatu baris tak nol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih baris \(i\) yang pivotnya \(p\ne0\); hitung \(1/p\); kalikan setiap entri baris tersebut dengan \(1/p\), yakni \(R_i\leftarrow(1/p)R_i\); periksa bahwa entri pivot kini \(p(1/p)=1\); pastikan seluruh entri lain pada baris, termasuk ruas kanan, telah diskalakan dengan faktor yang sama. Contohnya, \((a_1,\ldots,p,\ldots,a_n\mid d)\) menjadi \((a_1/p,\ldots,1,\ldots,a_n/p\mid d/p)\).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Normalisasikan baris \((0,-3\mid-6)\). Pivotnya adalah \(-3\), sehingga \(R_1\leftarrow R_1/(-3)\). Perhitungan per entri: \(0/(-3)=0\), \((-3)/(-3)=1\), dan \((-6)/(-3)=2\). Hasilnya \((0,1\mid2)\), yang menyatakan persamaan \(y=2\). Verifikasi: mengalikan kembali baris hasil dengan \(-3\) menghasilkan \((0,-3\mid-6)\). Latihan: Normalisasikan baris \((4,0,-8\mid12)\) menggunakan pivot pertamanya; tuliskan baris hasil dan persamaan yang diwakilinya.</p>

  <h4>Batas Cakupan</h4>
  <p>Pivot satu tidak disyaratkan dalam REF, tetapi setiap pivot pada RREF harus bernilai satu. Normalisasi saja belum menjamin RREF: entri tak nol di atas atau di bawah pivot masih harus dihilangkan, dan urutan pivot serta posisi baris nol tetap perlu diperiksa.</p>

  <h4>Keterkaitan</h4>
  <p>Normalisasi menggunakan operasi skala baris yang diperkenalkan pada Bab 3B dan menyiapkan pivot satu untuk penghilangan entri di atas pivot pada Bab 6B. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2 dan §2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2.</p>

  </details>

  <details>
  <summary><h3>B. Menghilangkan entri di atas pivot</h3></summary>

  <p><strong>Catatan:</strong> Penghilangan entri ke arah atas menyelesaikan kolom pivot secara penuh. Proses ini tidak mengharuskan setiap kolom matriks memiliki pivot; kolom tanpa pivot tetap dapat memuat entri tak nol.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melanjutkan eliminasi dari REF menuju RREF dengan menghilangkan entri tak nol di atas setiap pivot, tanpa memerlukan substitusi balik sebagai langkah terpisah untuk membaca persamaan.</p>

  <h4>Poin bahasan</h4>
  <p>RREF mensyaratkan setiap pivot satu menjadi satu-satunya entri tak nol pada kolomnya; penghilangan entri di atas pivot dilakukan dari pivot terbawah menuju pivot teratas; operasi baris diterapkan pada seluruh baris, termasuk kolom konstanta; eliminasi pada kolom pivot tidak menghapus kewajiban memeriksa kolom tanpa pivot; pivot yang telah dibersihkan dapat tetap terjaga jika eliminasi dilakukan berurutan dari bawah ke atas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kolom pivot adalah kolom yang memuat pivot. Untuk memperoleh nol pada entri \(a_{ij}\) di atas pivot satu pada posisi \((k,j)\), gunakan \(R_i\leftarrow R_i-a_{ij}R_k\). Dalam RREF, setiap kolom pivot memiliki tepat satu entri tak nol, yaitu pivot satu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dari REF dan pastikan pivot yang akan digunakan bernilai satu; pilih pivot terbawah pada kolom \(j\); untuk setiap baris \(i\) di atasnya dengan entri \(a_{ij}\ne0\), lakukan \(R_i\leftarrow R_i-a_{ij}R_k\), dengan \(R_k\) baris pivot; lanjutkan ke pivot yang terletak lebih atas; sesudah semua kolom pivot dibersihkan, periksa kembali entri pivot, kolom pivot, dan baris nol. Jika pivot belum satu, normalisasikan terlebih dahulu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Hilangkan entri di atas pivot pada matriks diperbesar \(\begin{bmatrix}1&2&\mid&5\\0&1&\mid&3\end{bmatrix}\). Pivot kedua sudah satu. Entri di atasnya adalah \(2\), sehingga lakukan \(R_1\leftarrow R_1-2R_2\): baris pertama menjadi \((1,2\mid5)-2(0,1\mid3)=(1,0\mid-1)\), sedangkan baris kedua tetap \((0,1\mid3)\). Hasilnya \(\begin{bmatrix}1&0&\mid&-1\\0&1&\mid&3\end{bmatrix}\), sehingga \(x=-1\) dan \(y=3\). Verifikasi: pasangan tersebut memenuhi \(x+2y=5\) dan \(y=3\). Latihan: Lakukan penghilangan entri di atas pivot pada \(\begin{bmatrix}1&-3&\mid&4\\0&1&\mid&-2\end{bmatrix}\), lalu baca nilai kedua variabel.</p>

  <h4>Batas Cakupan</h4>
  <p>Kolom tanpa pivot tidak harus menjadi kolom nol dan tidak harus dibersihkan. Penghilangan entri di atas pivot juga tidak dengan sendirinya menentukan bahwa semua variabel memiliki nilai tunggal; kolom variabel tanpa pivot dapat menunjukkan adanya variabel bebas.</p>

  <h4>Keterkaitan</h4>
  <p>Kolom pivot yang telah bersih memudahkan pembacaan variabel pivot, sedangkan variabel bebas tetap harus diperiksa pada Bab 7A. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2 dan §2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2 dan §1.5.</p>

  </details>

  <details>
  <summary><h3>C. Menguji seluruh syarat RREF</h3></summary>

  <p><strong>Catatan:</strong> Matriks yang tampak rapi atau memiliki beberapa entri diagonal satu belum tentu merupakan RREF. Pemeriksaan harus mencakup seluruh syarat eselon dan seluruh kolom pivot.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan apakah suatu matriks berada dalam RREF dengan menguji syarat baris nol, urutan pivot, nilai pivot, dan kebersihan kolom pivot secara terpisah.</p>

  <h4>Poin bahasan</h4>
  <p>Semua baris nol, jika ada, harus berada di bawah baris tak nol; posisi pivot harus bergerak semakin ke kanan saat bergerak ke baris berikutnya; setiap pivot harus bernilai satu; setiap pivot harus menjadi satu-satunya entri tak nol pada kolomnya; entri tak nol pada kolom tanpa pivot tidak menggagalkan RREF dengan sendirinya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk eselon baris tereduksi (RREF, <em>reduced row echelon form</em>) adalah matriks yang memenuhi semua syarat REF serta memiliki setiap pivot bernilai satu dan sebagai satu-satunya entri tak nol dalam kolomnya. Untuk matriks diperbesar, syarat ini diperiksa pada seluruh kolom, termasuk kolom konstanta.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Audit matriks dari atas ke bawah: pastikan tidak ada baris tak nol di bawah baris nol; identifikasi entri tak nol pertama pada setiap baris tak nol dan pastikan posisinya bergerak ke kanan; pastikan setiap entri pemimpin tersebut bernilai satu; untuk setiap kolom pivot, periksa semua entri selain pivot dan pastikan bernilai nol. Jika salah satu syarat gagal, matriks belum RREF; tentukan operasi baris yang diperlukan untuk memperbaikinya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Uji matriks diperbesar \(\begin{bmatrix}1&2&0&\mid&4\\0&1&3&\mid&2\end{bmatrix}\). Baris nol tidak ada dan posisi pivot bergerak dari kolom pertama ke kolom kedua; kedua pivot bernilai satu. Namun, pada kolom kedua terdapat entri \(2\) di atas pivot kedua, sehingga kolom pivot tersebut belum bersih dan matriks belum RREF. Lakukan \(R_1\leftarrow R_1-2R_2\): baris pertama menjadi \((1,0,-6\mid0)\), sedangkan baris kedua tetap \((0,1,3\mid2)\). Hasil \(\begin{bmatrix}1&0&-6&\mid&0\\0&1&3&\mid&2\end{bmatrix}\) memenuhi seluruh syarat RREF; kolom ketiga boleh memiliki entri tak nol karena bukan kolom pivot. Verifikasi: setiap kolom pivot, yaitu kolom pertama dan kedua, hanya berisi satu pivot satu. Latihan: Tentukan apakah \(\begin{bmatrix}1&0&2&\mid&3\\0&1&-1&\mid&0\\0&0&0&\mid&0\end{bmatrix}\) berada dalam RREF; berikan alasan berdasarkan semua syaratnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Audit ini menentukan apakah bentuk matriks memenuhi definisi RREF, bukan apakah sistem konsisten atau berapa banyak solusinya. Jangan menyimpulkan bahwa matriks adalah RREF hanya karena pivotnya satu atau karena bagian tertentu tampak diagonal.</p>

  <h4>Keterkaitan</h4>
  <p>Pemeriksaan seluruh syarat diperlukan sebelum menggunakan keunikan RREF pada Bab 6E atau membaca variabel pada Bab 6D. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2 dan §2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2.</p>

  </details>

  <details>
  <summary><h3>D. Membaca variabel dari baris tereduksi</h3></summary>

  <p><strong>Catatan:</strong> Matriks tereduksi tetap perlu diterjemahkan ke dalam persamaan dengan urutan variabel semula. Kolom konstanta pada matriks diperbesar bukanlah kolom variabel.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan setiap baris tak nol pada RREF matriks diperbesar menjadi persamaan, mengaitkan posisi kolom dengan variabel yang benar, dan mengenali variabel pivot serta variabel bebas.</p>

  <h4>Poin bahasan</h4>
  <p>Urutan kolom variabel harus tetap sama dengan urutan variabel yang ditetapkan pada sistem awal; setiap baris \((r_1,\ldots,r_n\mid d)\) menyatakan \(r_1x_1+\cdots+r_nx_n=d\); variabel \(x_j\) merupakan variabel pivot jika kolom ke-\(j\) pada bagian koefisien memuat pivot; kolom koefisien tanpa pivot berpadanan dengan variabel bebas; baris nol menyatakan \(0=0\), sedangkan baris \((0,\ldots,0\mid d)\) dengan \(d\ne0\) menyatakan kontradiksi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk matriks diperbesar \([A\mid b]\), dengan urutan variabel \(x_1,\ldots,x_n\), kolom \(j\) pada \(A\) berpadanan dengan \(x_j\), sedangkan kolom setelah garis pemisah memuat ruas kanan. Variabel pivot adalah variabel yang kolom koefisiennya merupakan kolom pivot; variabel pada kolom koefisien tanpa pivot disebut variabel bebas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan urutan variabel dan pertahankan urutannya; untuk setiap baris tak nol \((r_1,\ldots,r_n\mid d)\), tulis \(r_1x_1+\cdots+r_nx_n=d\); identifikasi kolom pivot hanya pada bagian koefisien \(A\), bukan pada kolom konstanta; tandai variabel dari kolom koefisien tanpa pivot sebagai variabel bebas; periksa apakah ada baris kontradiksi \((0,\ldots,0\mid d)\) dengan \(d\ne0\). Parameterisasi solusi, jika diperlukan, dilakukan setelah variabel bebas ditetapkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Dengan urutan variabel \(x,y,z\), baca matriks diperbesar \(\begin{bmatrix}1&0&2&\mid&-1\\0&1&-3&\mid&4\end{bmatrix}\). Baris pertama menyatakan \(x+2z=-1\); baris kedua menyatakan \(y-3z=4\). Kolom pertama dan kedua adalah kolom pivot, sehingga \(x\) dan \(y\) merupakan variabel pivot; kolom ketiga tidak memiliki pivot, sehingga \(z\) merupakan variabel bebas. Verifikasi: koefisien setiap variabel pada kedua persamaan sesuai dengan kolomnya, dan ruas kanan adalah \(-1\) serta \(4\). Latihan: Untuk urutan variabel \(u,v,w\), terjemahkan baris-baris \(\begin{bmatrix}1&-2&0&\mid&5\\0&0&1&\mid&-3\end{bmatrix}\) menjadi persamaan, lalu tentukan variabel pivot dan variabel bebas.</p>

  <h4>Batas Cakupan</h4>
  <p>Membaca baris dan menandai variabel bebas belum menetapkan nilai parameter atau menuliskan seluruh himpunan solusi dalam bentuk parametrik. Parameterisasi lengkap dibahas pada Bab 7; pemeriksaan kontradiksi tetap diperlukan untuk membedakan sistem konsisten dan tidak konsisten.</p>

  <h4>Keterkaitan</h4>
  <p>Relasi yang dibaca dari RREF menjadi dasar penetapan parameter bagi variabel bebas pada Bab 7B. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2 dan §2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2 dan §1.5.</p>

  </details>

  <details>
  <summary><h3>E. Keunikan RREF dan pemeriksaan dua jalur</h3></summary>

  <p><strong>Catatan:</strong> Keunikan RREF berarti bahwa semua matriks yang ekuivalen baris dengan matriks awal memiliki RREF yang sama. Pernyataan ini tidak berarti bahwa sistem yang diwakili matriks tersebut hanya memiliki satu solusi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan keunikan RREF untuk memeriksa hasil reduksi yang diperoleh melalui urutan operasi baris berbeda, serta membedakan keunikan bentuk matriks dari keunikan solusi sistem.</p>

  <h4>Poin bahasan</h4>
  <p>Operasi baris elementer yang reversibel mempertahankan kesetaraan baris dan himpunan solusi sistem yang konsisten; bentuk REF suatu matriks dapat berbeda bergantung pada urutan operasi; setiap kelas matriks yang ekuivalen baris memiliki tepat satu RREF; matriks-matriks ekuivalen baris mempunyai RREF yang sama meskipun jalur perhitungannya berbeda; sistem dengan variabel bebas dapat memiliki banyak solusi meskipun RREF-nya tunggal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua matriks disebut ekuivalen baris jika salah satunya dapat diperoleh dari yang lain melalui sejumlah berhingga operasi baris elementer. Untuk matriks \(A\), RREF-nya adalah bentuk eselon baris tereduksi yang ekuivalen baris dengan \(A\). Keunikan RREF menyatakan bahwa jika \(R\) dan \(S\) sama-sama merupakan RREF dan keduanya ekuivalen baris dengan \(A\), maka \(R=S\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk memeriksa hasil melalui dua jalur, mulai dari matriks yang sama dan gunakan pilihan pivot atau urutan operasi baris yang berbeda; selesaikan kedua jalur hingga seluruh syarat RREF terpenuhi; bandingkan semua entri, termasuk kolom konstanta; hasil harus sama karena RREF matriks tersebut tunggal. Dasar keunikannya dapat dinyatakan melalui ruang baris: operasi baris reversibel mempertahankan ruang baris, dan pada RREF tak nol, pivot pada kombinasi baris tak nol muncul pada kolom pivot. Karena itu, bentuk tereduksi yang memiliki ruang baris sama harus mempunyai pivot dan baris tak nol yang sama, sehingga kedua RREF tersebut identik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Reduksikan matriks diperbesar \(\begin{bmatrix}2&1&\mid&5\\1&-1&\mid&1\end{bmatrix}\) melalui dua pilihan pivot. Jalur pertama, gunakan pivot pertama pada baris pertama. Lakukan \(R_1\leftarrow R_1/2\), sehingga baris pertama menjadi \((1,\frac12\mid\frac52)\). Lalu \(R_2\leftarrow R_2-R_1\), sehingga baris kedua menjadi \((0,-\frac32\mid-\frac32)\). Normalisasikan dengan \(R_2\leftarrow-\frac23R_2\), menghasilkan \((0,1\mid1)\). Bersihkan entri di atas pivot kedua dengan \(R_1\leftarrow R_1-\frac12R_2\), sehingga diperoleh \(\begin{bmatrix}1&0&\mid&2\\0&1&\mid&1\end{bmatrix}\). Jalur kedua, tukar baris terlebih dahulu: \(R_1\leftrightarrow R_2\), menghasilkan baris \((1,-1\mid1)\) dan \((2,1\mid5)\). Lakukan \(R_2\leftarrow R_2-2R_1\), sehingga baris kedua menjadi \((0,3\mid3)\); lanjutkan dengan \(R_2\leftarrow R_2/3\), menghasilkan \((0,1\mid1)\); terakhir, \(R_1\leftarrow R_1+R_2\), menghasilkan \((1,0\mid2)\). Kedua jalur memberikan RREF yang sama, yaitu \(\begin{bmatrix}1&0&\mid&2\\0&1&\mid&1\end{bmatrix}\). Verifikasi: \(2(2)+1=5\) dan \(2-1=1\). Latihan: Reduksikan \(\begin{bmatrix}3&2&\mid&8\\1&-2&\mid&-2\end{bmatrix}\) dengan dua urutan operasi baris berbeda, lalu bandingkan RREF yang diperoleh.</p>

  <h4>Batas Cakupan</h4>
  <p>Keunikan RREF berlaku untuk matriks-matriks yang ekuivalen baris, bukan semata-mata karena dua sistem mempunyai satu solusi yang sama. Operasi baris reversibel mempertahankan ruang baris; untuk matriks diperbesar, operasi tersebut juga mempertahankan himpunan solusi, termasuk ketika himpunan solusi kosong. Keunikan RREF tidak menyatakan bahwa sistem konsisten ataupun bahwa solusinya tunggal.</p>

  <h4>Keterkaitan</h4>
  <p>Sifat operasi baris reversibel yang menjaga ekuivalensi baris dibahas pada Bab 3E; banyaknya solusi ditentukan secara terpisah pada Bab 10. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2 dan §2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2 dan §1.5.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Variabel bebas dan bentuk parametrik</h2></summary>

<p><strong>Catatan:</strong> Menulis seluruh solusi konsisten tanpa menghilangkan koordinat bebas atau mengacaukan parameter dan variabel.</p>

  <details>
  <summary><h3>A. Menentukan variabel pivot dan bebas</h3></summary>

  <p><strong>Catatan:</strong> Variabel bebas dibaca dari bagian koefisien setelah konsistensi sistem diperiksa. Kolom pivot pada matriks koefisien menentukan variabel pivot; kolom tanpa pivot menentukan variabel bebas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan variabel pivot dan variabel bebas dari bentuk eselon baris tereduksi (RREF) matriks diperbesar, setelah memastikan bahwa sistem konsisten.</p>

  <h4>Poin bahasan</h4>
  <p>Kolom pivot adalah kolom matriks koefisien yang memuat posisi utama (pivot) pada bentuk eselon; variabel yang bersesuaian dengan kolom pivot disebut variabel pivot; setiap kolom matriks koefisien tanpa pivot bersesuaian dengan satu variabel bebas; kolom ruas kanan tidak mewakili variabel dan tidak dihitung sebagai kolom pivot variabel; baris berbentuk [0 … 0 | c], dengan c ≠ 0, menunjukkan ketakkonsistenan sehingga tidak ada himpunan solusi untuk diparameterkan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sistem Ax = b dengan A berukuran m × n, variabel x<sub>j</sub> disebut variabel pivot jika kolom ke-j dari A memuat pivot setelah matriks diperbesar [A | b] direduksi. Variabel x<sub>j</sub> disebut variabel bebas jika kolom ke-j dari A tidak memuat pivot. Kolom b selalu merupakan kolom ruas kanan, bukan kolom variabel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bentuk matriks diperbesar [A | b], lalu lakukan operasi baris elementer hingga diperoleh RREF. Periksa konsistensi: jika muncul baris [0 … 0 | c] dengan c ≠ 0, hentikan karena sistem tidak mempunyai solusi. Jika sistem konsisten, catat indeks kolom pivot hanya di antara n kolom A. Untuk setiap j ∈ {1, …, n}, tetapkan x<sub>j</sub> sebagai variabel pivot jika kolom ke-j memuat pivot dan sebagai variabel bebas jika tidak. Jangan memasukkan kolom ke-n + 1, yaitu kolom b, ke dalam daftar variabel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tentukan variabel pivot dan bebas untuk sistem x + 2y + z = 5, 2x + 4y + 3z = 8. Matriks diperbesarnya adalah [1 2 1 | 5; 2 4 3 | 8]. Lakukan R<sub>2</sub> ← R<sub>2</sub> − 2R<sub>1</sub>, sehingga diperoleh [1 2 1 | 5; 0 0 1 | −2]. Lalu lakukan R<sub>1</sub> ← R<sub>1</sub> − R<sub>2</sub>, sehingga diperoleh [1 2 0 | 7; 0 0 1 | −2]. Pivot berada pada kolom pertama dan ketiga matriks koefisien. Jadi, x dan z adalah variabel pivot, sedangkan y adalah variabel bebas. Sistem konsisten karena tidak ada baris dengan bagian kiri nol dan ruas kanan tak nol; persamaannya setara dengan x + 2y = 7 dan z = −2.</p>
  <p>Latihan: Tentukan variabel pivot dan bebas serta periksa konsistensi sistem 3u + v − 2w = 1, 6u + 2v − 3w = 0. Tuliskan matriks eselon barisnya dan jelaskan kolom mana yang tidak memuat pivot.</p>

  <h4>Batas Cakupan</h4>
  <p>Kolom b bukan variabel bebas. Penentuan kolom tanpa pivot harus dilakukan pada matriks koefisien setelah reduksi yang benar, sedangkan keberadaan variabel bebas saja tidak menjamin sistem konsisten. Jika sistem tidak konsisten, tidak ada solusi, meskipun masih terdapat kolom tanpa pivot.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai konsep pivot dan operasi baris dari Bab 4D, serta menyiapkan penghitungan banyaknya variabel bebas dan nullitas pada Bab 9F. Sumber: Gilbert Strang, Introduction to Linear Algebra, edisi ke-5 (2016), §2.2, §2.3; David C. Lay, Steven R. Lay, dan Judi J. McDonald, Linear Algebra and Its Applications, edisi ke-5 (2016), §1.2, §1.3.</p>

  </details>

  <details>
  <summary><h3>B. Satu parameter dan tiga koordinat</h3></summary>

  <p><strong>Catatan:</strong> Koordinat yang dipilih bebas tetap dituliskan dalam tupel akhir agar jawaban tidak kehilangan dimensi. Parameter menyatakan nilai variabel bebas, bukan variabel baru dalam sistem semula.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan seluruh koordinat solusi tiga variabel sebagai fungsi satu parameter real ketika tepat satu variabel bebas.</p>

  <h4>Poin bahasan</h4>
  <p>Variabel bebas diberi parameter, misalnya z = t dengan t ∈ ℝ; variabel pivot ditentukan dari persamaan yang telah direduksi; setiap koordinat harus dicantumkan dalam tupel berurutan; setiap nilai t yang diizinkan menghasilkan satu solusi; himpunan semua nilai t membentuk keluarga solusi, bukan hanya satu solusi tertentu.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika z merupakan satu-satunya variabel bebas, tetapkan z = t, dengan t ∈ ℝ. Bentuk parametrik lengkap ditulis sebagai (x, y, z) = (f(t), g(t), t), dengan f dan g diperoleh dari persamaan sistem. Urutan koordinat mengikuti urutan variabel semula.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa bahwa sistem konsisten dan hanya memiliki satu variabel bebas. Tetapkan variabel bebas sama dengan parameter t pada seluruh ℝ, kecuali ada pembatasan domain yang dinyatakan dalam soal. Substitusikan nilai tersebut ke persamaan pivot untuk memperoleh setiap variabel pivot sebagai fungsi t. Susun hasilnya menjadi tupel (x<sub>1</sub>, x<sub>2</sub>, x<sub>3</sub>), lalu substitusikan kembali untuk memeriksa bahwa semua persamaan terpenuhi untuk setiap t.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tuliskan bentuk parametrik seluruh solusi sistem x − y = 2 dan y + 2z = 5. Matriks diperbesar [1 −1 0 | 2; 0 1 2 | 5] sudah berbentuk eselon. Kolom pertama dan kedua memuat pivot, sehingga z bebas. Tetapkan z = t, dengan t ∈ ℝ. Dari y + 2z = 5 diperoleh y + 2t = 5, sehingga y = 5 − 2t. Dari x − y = 2 diperoleh x = 2 + y = 7 − 2t. Jadi, (x, y, z) = (7 − 2t, 5 − 2t, t), t ∈ ℝ. Verifikasi: (7 − 2t) − (5 − 2t) = 2 dan (5 − 2t) + 2t = 5.</p>
  <p>Latihan: Nyatakan seluruh solusi sistem p + 3q − r = 4 dan 2q + r = 1 dalam bentuk parametrik, dengan parameter berupa variabel bebas yang sesuai. Tulis ketiga koordinat dalam tupel dan verifikasi kedua persamaan.</p>

  <h4>Batas Cakupan</h4>
  <p>Menetapkan parameter sama dengan nol hanya menghasilkan satu solusi khusus, bukan seluruh keluarga solusi. Parameter real berlaku jika variabel berada di ℝ dan tidak ada pembatasan tambahan; pembatasan domain, seperti parameter harus positif, harus dinyatakan dan diperiksa secara terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Parameterisasi ini memakai klasifikasi variabel pivot dan bebas pada Subbab A. Pengelompokan koordinat tetap dan koefisien parameter menjadi vektor pangkal dan vektor arah dibahas pada Subbab D. Sumber: Gilbert Strang, Introduction to Linear Algebra, edisi ke-5 (2016), §2.2, §2.3; David C. Lay, Steven R. Lay, dan Judi J. McDonald, Linear Algebra and Its Applications, edisi ke-5 (2016), §1.2, §1.3.</p>

  </details>

  <details>
  <summary><h3>C. Dua parameter yang independen</h3></summary>

  <p><strong>Catatan:</strong> Jika dua variabel bebas dipilih, keduanya harus diberi parameter yang dapat berubah secara independen. Menyamakan keduanya tanpa kendala dari sistem akan membatasi keluarga solusi dan dapat menghilangkan solusi yang sah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mempertahankan dua derajat kebebasan secara terpisah dan menuliskan seluruh koordinat sebagai fungsi dua parameter.</p>

  <h4>Poin bahasan</h4>
  <p>Dua kolom tanpa pivot menghasilkan dua variabel bebas pada sistem konsisten; parameter s dan t dapat dipilih secara independen di ℝ; variabel pivot dinyatakan sebagai fungsi keduanya; menyamakan s dan t tanpa alasan menambahkan kendala yang tidak terdapat pada sistem; jumlah parameter pada bentuk parametrik harus sama dengan jumlah variabel bebas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk dua variabel bebas, misalnya y dan z, tetapkan y = s dan z = t, dengan s, t ∈ ℝ dipilih secara independen. Variabel pivot kemudian ditentukan dari persamaan sistem. Notasi (s, t) ∈ ℝ² menyatakan bahwa tidak ada hubungan tambahan antara kedua parameter.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Reduksi matriks diperbesar dan pastikan sistem konsisten. Identifikasi dua kolom tanpa pivot, lalu tetapkan variabel yang bersesuaian sama dengan s dan t. Substitusikan keduanya ke persamaan pivot untuk memperoleh variabel pivot. Tulis semua koordinat dalam urutan variabel semula sebagai fungsi s dan t. Verifikasi dengan substitusi, tanpa mengasumsikan s = t atau hubungan lain yang tidak diberikan sistem.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tentukan bentuk parametrik sistem x + 2y − z = 4. Matriks diperbesar [1 2 −1 | 4] sudah berbentuk eselon; hanya kolom pertama memuat pivot, sehingga y dan z bebas. Tetapkan y = s dan z = t, dengan s, t ∈ ℝ. Persamaan memberi x + 2s − t = 4, sehingga x = 4 − 2s + t. Jadi, (x, y, z) = (4 − 2s + t, s, t), dengan s dan t dipilih secara independen. Verifikasi: (4 − 2s + t) + 2s − t = 4. Jika secara keliru dipaksakan s = t, hanya diperoleh bagian (4 − s, s, s) dari keluarga itu; misalnya solusi (3, 0, 1) termasuk keluarga penuh tetapi tidak memenuhi syarat y = z.</p>
  <p>Latihan: Tentukan seluruh solusi sistem 2a − b + 3c = 7 dalam bentuk parametrik. Gunakan dua parameter independen, tuliskan tupel (a, b, c), dan tunjukkan satu solusi yang tidak termasuk jika kedua parameter secara keliru disamakan.</p>

  <h4>Batas Cakupan</h4>
  <p>Parameter berbeda tidak boleh disamakan atau dihubungkan tanpa kendala tambahan yang memang berasal dari soal. Banyaknya parameter yang independen ditentukan oleh banyaknya variabel bebas, bukan oleh banyaknya persamaan saja.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini memperluas klasifikasi pada Subbab A dan menyiapkan bentuk vektor parametrik pada Subbab D. Hubungan antara banyaknya arah bebas dan independensi vektor dibahas pada Bab 8E. Sumber: Gilbert Strang, Introduction to Linear Algebra, edisi ke-5 (2016), §2.2, §2.3; David C. Lay, Steven R. Lay, dan Judi J. McDonald, Linear Algebra and Its Applications, edisi ke-5 (2016), §1.2, §1.3.</p>

  </details>

  <details>
  <summary><h3>D. Bentuk vektor parametrik</h3></summary>

  <p><strong>Catatan:</strong> Memisahkan konstanta dari koefisien parameter membuat struktur keluarga dapat diperiksa melalui substitusi. Setiap vektor arah harus dikalikan dengan parameter yang bersesuaian, sedangkan vektor pangkal memuat bagian tetap.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah bentuk koordinat parametrik menjadi penjumlahan vektor pangkal dan vektor arah serta memeriksa hasilnya terhadap sistem.</p>

  <h4>Poin bahasan</h4>
  <p>Vektor pangkal adalah solusi yang diperoleh saat seluruh parameter dipilih nol; setiap vektor arah berisi koefisien satu parameter pada seluruh koordinat; bentuk dengan k parameter ditulis sebagai x = x<sub>p</sub> + t<sub>1</sub>v<sub>1</sub> + ⋯ + t<sub>k</sub>v<sub>k</sub>; vektor arah memenuhi sistem homogen terkait; vektor pangkal memenuhi sistem nonhomogen; bentuk vektor harus mempertahankan urutan koordinat dan parameter.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk vektor parametrik untuk himpunan solusi sistem Ax = b adalah x = x<sub>p</sub> + t<sub>1</sub>v<sub>1</sub> + ⋯ + t<sub>k</sub>v<sub>k</sub>, dengan Ax<sub>p</sub> = b, Av<sub>j</sub> = 0 untuk setiap j, dan parameter t<sub>1</sub>, …, t<sub>k</sub> berada pada domain yang ditentukan. Vektor x<sub>p</sub> disebut vektor pangkal atau solusi partikular, sedangkan v<sub>j</sub> disebut vektor arah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dari koordinat parametrik lengkap. Pisahkan setiap koordinat menjadi suku konstan dan suku yang memuat parameter. Kumpulkan semua suku konstan sebagai x<sub>p</sub>; untuk setiap parameter t<sub>j</sub>, kumpulkan koefisiennya pada seluruh koordinat sebagai vektor v<sub>j</sub>. Periksa dengan perkalian matriks bahwa Ax<sub>p</sub> = b dan Av<sub>j</sub> = 0. Terakhir, kembangkan kembali bentuk vektor untuk memastikan koordinatnya sama dengan parameterisasi semula.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Nyatakan solusi sistem r + s = 4 dan s − 2q = 1 dalam bentuk vektor parametrik. Ambil q = t, dengan t ∈ ℝ. Dari s − 2q = 1 diperoleh s = 1 + 2t. Dari r + s = 4 diperoleh r = 4 − s = 3 − 2t. Maka (r, s, q) = (3 − 2t, 1 + 2t, t) = (3, 1, 0) + t(−2, 2, 1). Verifikasi: untuk vektor pangkal, r + s = 3 + 1 = 4 dan s − 2q = 1; untuk vektor arah, komponen-komponennya memenuhi (−2) + 2 = 0 dan 2 − 2(1) = 0. Karena itu, penambahan kelipatan vektor arah mempertahankan kedua ruas kanan.</p>
  <p>Latihan: Ubah bentuk (m, n, p) = (2 + 3u − v, −1 + 2u + 4v, 5 − u + 2v) menjadi bentuk vektor parametrik. Identifikasi vektor pangkal dan kedua vektor arah, lalu periksa apakah arah-arah itu independen.</p>

  <h4>Batas Cakupan</h4>
  <p>Vektor arah bukan, dengan sendirinya, solusi sistem nonhomogen Ax = b; vektor arah harus memenuhi Av = 0. Vektor pangkal harus merupakan solusi partikular, dan pemilihan vektor pangkal yang berbeda dapat menghasilkan bentuk parametrik lain untuk himpunan solusi yang sama.</p>

  <h4>Keterkaitan</h4>
  <p>Vektor arah berasal dari solusi sistem homogen yang dibahas pada Bab 8C, sedangkan vektor pangkal partikular terkait dengan Bab 9A. Bentuk ini juga menjadi pengantar bagi deskripsi himpunan solusi sebagai translasi ruang null pada Bab 9C. Sumber: Gilbert Strang, Introduction to Linear Algebra, edisi ke-5 (2016), §2.3, §2.4; David C. Lay, Steven R. Lay, dan Judi J. McDonald, Linear Algebra and Its Applications, edisi ke-5 (2016), §1.5, §1.6.</p>

  </details>

  <details>
  <summary><h3>E. Memastikan seluruh solusi terwakili</h3></summary>

  <p><strong>Catatan:</strong> Dua arah pembuktian harus ditulis terpisah agar rumus yang hanya menghasilkan sebagian solusi tidak diterima. Memeriksa beberapa nilai parameter saja tidak membuktikan bahwa representasi mencakup seluruh solusi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa suatu parameterisasi menghasilkan solusi dan bahwa setiap solusi sistem dapat diperoleh dari parameterisasi tersebut.</p>

  <h4>Poin bahasan</h4>
  <p>Arah pertama menunjukkan bahwa setiap pilihan parameter menghasilkan solusi dengan substitusi ke semua persamaan; arah kedua mengambil solusi sembarang dan menunjukkan cara memperoleh nilai parameter dari koordinat bebasnya; kelengkapan memerlukan kedua arah tersebut; parameter harus bebas mengambil semua nilai dalam domain yang ditetapkan; pemeriksaan sejumlah contoh numerik tidak menggantikan pembuktian umum.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan S adalah himpunan solusi sistem dan P adalah himpunan yang diberikan oleh suatu parameterisasi. Representasi lengkap berarti P = S. Kesamaan himpunan ini dibuktikan dengan menunjukkan P ⊆ S dan S ⊆ P, bukan hanya dengan menunjukkan bahwa beberapa unsur P merupakan solusi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membuktikan P ⊆ S, ambil parameter sembarang dalam domainnya, masukkan rumus setiap koordinat ke persamaan sistem, lalu sederhanakan hingga seluruh persamaan terpenuhi. Untuk membuktikan S ⊆ P, ambil solusi sembarang dalam S, tentukan parameter dari koordinat bebasnya, dan gunakan persamaan sistem untuk menunjukkan bahwa koordinat pivotnya sama dengan rumus parametrik. Simpulkan P = S hanya setelah kedua inklusi terbukti.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Buktikan bahwa seluruh solusi sistem 2x − y + z = 3 dan x + y − 2z = 0 diberikan oleh (x, y, z) = (1 + t, −1 + 3t, t), t ∈ ℝ. Arah pertama: untuk sembarang t, 2(1 + t) − (−1 + 3t) + t = 3 dan (1 + t) + (−1 + 3t) − 2t = 0; jadi setiap tupel pada parameterisasi merupakan solusi. Arah kedua: ambil sembarang solusi (x, y, z), lalu tetapkan t = z. Dari persamaan pertama diperoleh 2x − y = 3 − t, sedangkan persamaan kedua memberi x + y = 2t. Menjumlahkan kedua persamaan menghasilkan 3x = 3 + t, sehingga x = 1 + t. Substitusi ke x + y = 2t menghasilkan y = −1 + t. Namun, ini berbeda dari parameterisasi yang diklaim; karena itu bentuk yang diuji tidak lengkap dan tidak benar sebagai representasi solusi. Reduksi sistem secara tepat memberi x = 1 + t dan y = t − 1, sehingga himpunan solusi yang benar adalah (x, y, z) = (1 + t, t − 1, t), t ∈ ℝ. Verifikasi: 2(1 + t) − (t − 1) + t = 3 dan (1 + t) + (t − 1) − 2t = 0; langkah arah kedua juga menunjukkan setiap solusi mempunyai bentuk tersebut.</p>
  <p>Latihan: Buktikan dengan dua inklusi bahwa seluruh solusi sistem a + 2b + c = 5 dan 2a + b − c = 1 diberikan oleh bentuk parametrik yang Anda peroleh dengan menjadikan c sebagai parameter. Jangan hanya menguji beberapa nilai parameter.</p>

  <h4>Batas Cakupan</h4>
  <p>Substitusi langsung membuktikan bahwa hasil parameterisasi adalah solusi, tetapi tidak dengan sendirinya membuktikan bahwa semua solusi telah tercakup. Pembuktian kelengkapan harus memakai persamaan sistem untuk solusi sembarang dan tidak boleh mengandalkan uji numerik terbatas.</p>

  <h4>Keterkaitan</h4>
  <p>Teknik dua inklusi ini menjadi dasar pembuktian deskripsi himpunan solusi S = x<sub>p</sub> + N(A) pada Bab 9C. Teknik ini juga melengkapi pembentukan parameterisasi pada Subbab B–D. Sumber: Gilbert Strang, Introduction to Linear Algebra, edisi ke-5 (2016), §2.3, §2.4; David C. Lay, Steven R. Lay, dan Judi J. McDonald, Linear Algebra and Its Applications, edisi ke-5 (2016), §1.3, §1.5.</p>

  </details>

  <details>
  <summary><h3>F. Parameterisasi berbeda untuk himpunan sama</h3></summary>

  <p><strong>Catatan:</strong> Kesamaan keluarga ditentukan oleh himpunan yang dicapai, bukan kesamaan nama atau skala parameter. Perubahan parameter harus mempertahankan seluruh nilai yang diperlukan dan memperhatikan domainnya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa apakah dua rumus parametrik menggambarkan himpunan solusi yang sama dengan mencari hubungan parameter dan membandingkan himpunan yang dicapai.</p>

  <h4>Poin bahasan</h4>
  <p>Pergeseran atau penskalaan parameter dapat mempertahankan seluruh himpunan jika transformasinya bijektif pada domain parameter; parameter dengan nama berbeda tidak otomatis berarti himpunan berbeda; kesamaan arah saja belum cukup jika titik pangkalnya berbeda; transformasi yang tidak menjangkau semua nilai parameter dapat menghasilkan hanya sebagian keluarga; domain parameter harus dinyatakan dan diuji bersama rumus koordinatnya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua parameterisasi x = f(t) dan x = g(u) menggambarkan himpunan yang sama jika {f(t) : t ∈ T} = {g(u) : u ∈ U}. Salah satu cara membuktikannya adalah menemukan perubahan parameter yang bijektif antara T dan U serta menunjukkan f(t) = g(u) untuk parameter yang saling berkorespondensi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat domain setiap parameterisasi. Samakan koordinat-koordinat yang bersesuaian atau nyatakan satu parameter sebagai fungsi parameter lainnya. Pastikan hubungan itu berlaku pada semua koordinat. Periksa apakah perubahan parameter dapat dibalik dan memetakan seluruh domain ke seluruh domain. Jika hanya satu arah ketercakupan yang terbukti, simpulkan bahwa satu himpunan hanya merupakan bagian dari himpunan lainnya, bukan menyatakan keduanya sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Bandingkan keluarga (x, y) = (2 + 3t, −1 − 2t), t ∈ ℝ, dan (x, y) = (8 + 6u, −5 − 4u), u ∈ ℝ. Samakan koordinat pertama: 2 + 3t = 8 + 6u, sehingga 3t = 6 + 6u dan t = 2 + 2u. Untuk hubungan ini, koordinat kedua pada keluarga pertama menjadi −1 − 2(2 + 2u) = −5 − 4u, tepat sama dengan koordinat kedua keluarga kedua. Karena u dapat mengambil semua nilai real dan t = 2 + 2u memiliki invers u = (t − 2)/2 yang juga berlaku untuk semua t ∈ ℝ, kedua keluarga memiliki himpunan yang sama. Sebagai pemeriksaan, u = 0 bersesuaian dengan t = 2 dan kedua rumus menghasilkan (8, −5); kesamaan seluruh keluarga, bagaimanapun, dijamin oleh hubungan bijektif tersebut, bukan oleh pemeriksaan satu nilai saja.</p>
  <p>Latihan: Tentukan apakah keluarga (a, b) = (1 − 4r, 3 + 2r), r ∈ ℝ, dan (a, b) = (−7 + 8s, 7 − 4s), s ∈ ℝ, menghasilkan himpunan yang sama. Jika sama, nyatakan hubungan parameter yang bijektif; jika tidak, jelaskan alasannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Perubahan parameter t = u² dengan u ∈ ℝ hanya menghasilkan t ≥ 0, sehingga tidak mencakup seluruh nilai t ∈ ℝ. Kesamaan rumus untuk sebagian parameter atau kesamaan arah tanpa pemeriksaan titik pangkal dan domain tidak cukup untuk menyimpulkan kesamaan himpunan solusi.</p>

  <h4>Keterkaitan</h4>
  <p>Pergeseran titik pangkal dan deskripsi keluarga solusi terkait dengan Bab 9E, sedangkan pemeriksaan domain parameter penting ketika membandingkan pemetaan pada Bab 15C. Sumber: Gilbert Strang, Introduction to Linear Algebra, edisi ke-5 (2016), §2.3, §2.4; David C. Lay, Steven R. Lay, dan Judi J. McDonald, Linear Algebra and Its Applications, edisi ke-5 (2016), §1.5, §1.6.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Sistem homogen dan ruang nol</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas struktur solusi sistem homogen \(Ax=0\), mulai dari keberadaan solusi trivial hingga cara membangun dan menggabungkan solusi nontrivial. Eliminasi baris mengungkap variabel pivot dan variabel bebas; dari sana, semua solusi dapat dinyatakan sebagai kombinasi linear vektor-vektor dalam ruang nol matriks \(A\).</p>

  <details>
  <summary><h3>A. Mengapa solusi nol selalu ada</h3></summary>

  <p><strong>Catatan:</strong> Vektor nol adalah titik awal pembuktian bahwa setiap sistem homogen konsisten. Keberadaannya tidak dengan sendirinya menunjukkan bahwa solusi tersebut satu-satunya solusi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan dan membuktikan bahwa setiap sistem homogen \(Ax=0\) konsisten, serta membedakan keberadaan solusi trivial dari keunikan solusi.</p>

  <h4>Poin bahasan</h4>
  <p>Sistem homogen memiliki ruas kanan berupa vektor nol di \(\mathbb{R}^m\); substitusi vektor masukan nol menghasilkan \(A0=0\); solusi trivial selalu ada, tetapi solusi nontrivial mungkin ada atau tidak; ukuran vektor nol masukan ditentukan oleh jumlah kolom \(n\), sedangkan ukuran vektor nol keluaran ditentukan oleh jumlah baris \(m\).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Sistem homogen adalah sistem persamaan linear yang dapat ditulis sebagai \(Ax=0\), dengan \(A\in\mathbb{R}^{m\times n}\), \(x\in\mathbb{R}^n\), dan \(0\in\mathbb{R}^m\). Vektor \(x=0\in\mathbb{R}^n\) disebut solusi trivial karena \(A0=0\). Sistem disebut konsisten apabila mempunyai sekurang-kurangnya satu solusi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menguji konsistensi dasar, tulis sistem sebagai \(Ax=0\); pilih \(x=0_n\), yaitu vektor nol dengan \(n\) komponen; hitung \(A0_n=0_m\), sebab setiap baris \(A\) dikalikan dengan komponen-komponen nol; simpulkan bahwa \(x=0_n\) memenuhi semua persamaan. Untuk menentukan apakah solusi itu tunggal, lanjutkan dengan eliminasi baris dan periksa apakah terdapat variabel bebas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Periksa konsistensi sistem \(2x-y+z=0\) dan \(x+3y-2z=0\). Substitusi \((x,y,z)=(0,0,0)\) ke persamaan pertama memberi \(2(0)-0+0=0\). Substitusi ke persamaan kedua memberi \(0+3(0)-2(0)=0\). Jadi, \((0,0,0)\) adalah solusi trivial dan sistem konsisten. Pemeriksaan matriksnya: \(\begin{bmatrix}2&-1&1\\1&3&-2\end{bmatrix}\begin{bmatrix}0\\0\\0\end{bmatrix}=\begin{bmatrix}0\\0\end{bmatrix}\).</p>
  <p><strong>Latihan:</strong> Tunjukkan dengan substitusi langsung bahwa vektor nol memenuhi sistem \(3u+v-2w=0\) dan \(u-4v+5w=0\). Nyatakan ukuran vektor masukan dan vektor keluarannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian ini menjamin keberadaan solusi trivial, bukan keunikan atau keberadaan solusi nontrivial. Jika \(A\in\mathbb{R}^{m\times n}\), vektor masukan nol berada di \(\mathbb{R}^n\), sedangkan vektor ruas kanan nol berada di \(\mathbb{R}^m\); keduanya memiliki ukuran berbeda apabila \(m\ne n\).</p>

  <h4>Keterkaitan</h4>
  <p>Keberadaan solusi trivial menjadi landasan untuk membahas solusi nontrivial dan variabel bebas pada Bab 8B. Eliminasi baris untuk menguji keunikan solusi dikembangkan dalam pembahasan sistem persamaan linear. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1, §2.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.1, §1.2.</p>

  </details>

  <details>
  <summary><h3>B. Solusi nontrivial dan kolom bebas</h3></summary>

  <p><strong>Catatan:</strong> Variabel bebas memungkinkan solusi homogen selain solusi trivial. Hubungan ini ditentukan oleh banyaknya kolom pivot dibandingkan jumlah kolom matriks, bukan semata-mata oleh banyaknya persamaan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan dari bentuk eselon baris apakah sistem homogen mempunyai solusi nontrivial, serta menghubungkan variabel bebas dengan parameter solusi.</p>

  <h4>Poin bahasan</h4>
  <p>Solusi nontrivial adalah solusi \(x\ne0\); kolom pivot menentukan variabel pivot, sedangkan kolom tanpa pivot menentukan variabel bebas; sistem homogen mempunyai solusi nontrivial tepat ketika terdapat variabel bebas; jika \(r=\operatorname{rank}(A)\), kondisi tersebut setara dengan \(r<n\); banyak persamaan saja tidak menentukan rank karena beberapa persamaan dapat saling bergantung.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk \(A\in\mathbb{R}^{m\times n}\), solusi sistem homogen adalah vektor \(x\in\mathbb{R}^n\) yang memenuhi \(Ax=0\). Solusi disebut nontrivial jika \(x\ne0\). Rank \(r\) adalah banyaknya pivot dalam bentuk eselon baris; jumlah variabel bebas adalah \(n-r\). Dengan demikian, \(Ax=0\) mempunyai solusi nontrivial jika dan hanya jika \(n-r>0\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bentuk matriks \(A\) atau matriks diperbesar \([A\mid0]\); lakukan eliminasi baris elementer sampai bentuk eselon; hitung jumlah pivot \(r\) dan identifikasi kolom tanpa pivot; jika ada kolom tanpa pivot, tetapkan salah satu variabel bebas sama dengan \(1\), tetapkan variabel bebas lainnya sama dengan \(0\), lalu hitung variabel pivot dari persamaan eselon. Nilai parameter bebas yang tidak semuanya nol menghasilkan solusi nontrivial.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Tentukan apakah sistem \(x+2y-z=0\), \(2x+4y-2z=0\) mempunyai solusi nontrivial. Matriks diperbesarnya ialah \(\left[\begin{array}{ccc|c}1&2&-1&0\\2&4&-2&0\end{array}\right]\). Lakukan \(R_2\leftarrow R_2-2R_1\), sehingga diperoleh \(\left[\begin{array}{ccc|c}1&2&-1&0\\0&0&0&0\end{array}\right]\). Pivot hanya berada di kolom pertama; \(z\) dan \(y\) bebas. Ambil \(y=0\) dan \(z=1\). Persamaan pivot memberi \(x+2(0)-1=0\), jadi \(x=1\). Maka \((1,0,1)\) adalah solusi nontrivial. Verifikasi: \(1+2(0)-1=0\) dan \(2+4(0)-2=0\).</p>
  <p><strong>Latihan:</strong> Gunakan eliminasi baris untuk menentukan apakah sistem \(a-b+2c=0\), \(2a-2b+4c=0\), \(3a-3b+6c=0\) mempunyai solusi nontrivial. Jika ada, berikan satu contohnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Kriteria \(r<n\) berlaku untuk sistem homogen \(Ax=0\) dengan \(n\) variabel; kriteria ini tidak boleh diterapkan hanya dengan membandingkan banyak persamaan dan banyak variabel tanpa menghitung rank. Pembahasan ini menggunakan matriks real dan eliminasi baris; argumen yang sama juga berlaku atas medan lain.</p>

  <h4>Keterkaitan</h4>
  <p>Setiap variabel bebas menghasilkan satu arah solusi khusus, yang dibangun secara sistematis pada Bab 8C. Hubungan antara pivot, kolom bebas, dan konsistensi terkait langsung dengan eliminasi sistem linear. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2, §2.3, §2.4; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2, §1.3, §1.4.</p>

  </details>

  <details>
  <summary><h3>C. Membangun solusi khusus homogen</h3></summary>

  <p><strong>Catatan:</strong> Dengan mengaktifkan satu variabel bebas pada satu waktu, kita memperoleh vektor-vektor solusi yang masing-masing menandai pengaruh satu parameter bebas. Koordinat variabel pivot harus dihitung dari persamaan hasil eliminasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperoleh satu vektor solusi khusus untuk setiap variabel bebas dan menyatakan seluruh solusi homogen sebagai kombinasi vektor-vektor tersebut.</p>

  <h4>Poin bahasan</h4>
  <p>Variabel bebas menjadi parameter dalam bentuk solusi; setiap vektor khusus diperoleh dengan menetapkan satu parameter sama dengan \(1\) dan parameter bebas lainnya sama dengan \(0\); koordinat variabel pivot dihitung menggunakan persamaan eselon; semua solusi merupakan kombinasi linear vektor-vektor khusus dengan koefisien berupa parameter bebas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan bentuk eselon sistem homogen mempunyai variabel bebas \(x_{j_1},\ldots,x_{j_k}\), dengan parameter \(t_1,\ldots,t_k\). Untuk setiap \(i\), vektor \(v_i\) adalah solusi yang diperoleh dengan menetapkan \(t_i=1\) dan \(t_\ell=0\) untuk \(\ell\ne i\), lalu menghitung variabel pivot. Setiap solusi dapat ditulis sebagai \(x=t_1v_1+\cdots+t_kv_k\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Reduksi matriks \(A\) ke bentuk eselon baris; identifikasi variabel pivot dan bebas; tulis variabel pivot sebagai fungsi parameter bebas; untuk setiap parameter \(t_i\), ambil \(t_i=1\) dan semua parameter lainnya \(0\); substitusikan nilai tersebut ke rumus variabel pivot untuk memperoleh \(v_i\); verifikasi \(Av_i=0\). Karena sistem bersifat linear, seluruh solusi kemudian berbentuk \(x=\sum_{i=1}^{k}t_iv_i\).</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Cari solusi khusus untuk sistem \(x_1+x_3+2x_4=0\), \(x_2-x_3+x_4=0\). Kolom pivot adalah kolom pertama dan kedua, sehingga \(x_3=s\) dan \(x_4=t\) merupakan variabel bebas. Persamaan pertama memberi \(x_1=-x_3-2x_4=-s-2t\); persamaan kedua memberi \(x_2=x_3-x_4=s-t\). Jadi, \(x=(-s-2t,\ s-t,\ s,\ t)=s(-1,1,1,0)+t(-2,-1,0,1)\). Dengan \(s=1,t=0\), diperoleh \(v_1=(-1,1,1,0)\); dengan \(s=0,t=1\), diperoleh \(v_2=(-2,-1,0,1)\). Verifikasi: untuk \(v_1\), kedua ruas kiri bernilai \(-1+1=0\) dan \(1-1=0\); untuk \(v_2\), keduanya bernilai \(-2+2=0\) dan \(-1+1=0\).</p>
  <p><strong>Latihan:</strong> Untuk sistem \(p+2r-s=0\), \(q-r+3s=0\), nyatakan solusi umum dengan parameter bebas dan tentukan satu vektor khusus untuk setiap parameter bebas.</p>

  <h4>Batas Cakupan</h4>
  <p>Vektor khusus harus dihitung dari seluruh persamaan pivot; koordinat pivot tidak boleh ditetapkan sama dengan nol tanpa memeriksa relasinya dengan parameter bebas. Prosedur ini membangun vektor pembangkit ruang solusi, tetapi pembuktian formal bahwa vektor-vektor tersebut independen dibahas pada Bab 8E.</p>

  <h4>Keterkaitan</h4>
  <p>Representasi solusi sebagai kombinasi linear menjadi dasar pembahasan kombinasi solusi pada Bab 8D dan independensi pada Bab 8E. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.3, §2.4, §2.5; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.4, §1.5.</p>

  </details>

  <details>
  <summary><h3>D. Kombinasi linear solusi homogen</h3></summary>

  <p><strong>Catatan:</strong> Sifat distributif perkalian matriks terhadap penjumlahan dan perkalian skalar menjamin bahwa kombinasi linear solusi homogen tetap merupakan solusi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa jumlah berhingga solusi homogen yang dikalikan dengan skalar tetap menghasilkan solusi sistem yang sama.</p>

  <h4>Poin bahasan</h4>
  <p>Jika \(Au=0\) dan \(Av=0\), maka \(A(su+tv)=0\) untuk setiap skalar \(s,t\); sifat tersebut berlaku bagi kombinasi linear berhingga; himpunan solusi \(N(A)\) tertutup terhadap penjumlahan dan perkalian skalar; semua kombinasi vektor solusi khusus yang dibangun pada Bab 8C tetap berada dalam \(N(A)\).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ruang nol atau kernel matriks \(A\) adalah \(N(A)=\{x\in\mathbb{R}^n:Ax=0\}\). Kombinasi linear berhingga vektor \(u_1,\ldots,u_k\) adalah \(c_1u_1+\cdots+c_ku_k\), dengan \(c_i\in\mathbb{R}\). Sifat tertutup berarti hasil operasi tersebut tetap merupakan anggota \(N(A)\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil solusi \(u_1,\ldots,u_k\in N(A)\), sehingga \(Au_i=0\) untuk setiap \(i\); ambil skalar \(c_1,\ldots,c_k\); gunakan linearitas perkalian matriks: \(A\left(\sum_{i=1}^{k}c_iu_i\right)=\sum_{i=1}^{k}c_iAu_i=\sum_{i=1}^{k}c_i0=0\); simpulkan \(\sum_{i=1}^{k}c_iu_i\in N(A)\).</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pertimbangkan sistem \(x+2y-z=0\), \(2x-y+z=0\). Penjumlahan kedua persamaan menghasilkan \(3x+y=0\), sehingga \(y=-3x\). Substitusi ke persamaan pertama memberi \(x-6x-z=0\), jadi \(z=-5x\). Dengan \(x=t\), semua solusi berbentuk \(t(1,-3,-5)\). Ambil solusi \(u=(1,-3,-5)\) dan \(v=(-2,6,10)=-2u\). Untuk skalar \(s=3\) dan \(t=1\), kombinasinya \(3u+v=(1,-3,-5)\). Verifikasi pada sistem: \(1+2(-3)-(-5)=0\) dan \(2(1)-(-3)+(-5)=0\); oleh karena itu kombinasi tersebut juga solusi.</p>
  <p><strong>Latihan:</strong> Untuk sistem \(2a+b-c=0\), \(a-b+2c=0\), verifikasi bahwa \((1,0,2)\) dan \((1,-3,-1)\) merupakan solusi. Kemudian tentukan apakah \(2(1,0,2)-3(1,-3,-1)\) juga merupakan solusi dan periksa hasilnya pada kedua persamaan.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian ini hanya memakai linearitas perkalian matriks dan berlaku untuk kombinasi linear berhingga. Pembahasan aksioma ruang vektor secara abstrak berada di luar cakupan bab ini; di sini sifat tertutup dibuktikan langsung untuk himpunan solusi persamaan \(Ax=0\).</p>

  <h4>Keterkaitan</h4>
  <p>Sifat tertutup ruang nol menjelaskan mengapa parameterisasi solusi pada Bab 8C menghasilkan solusi yang sah untuk setiap nilai parameter. Untuk sistem nonhomogen, perbedaan antara solusi tertentu dan solusi ruang nol dibahas pada Bab 9C. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.5, §2.6; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.5, §2.8.</p>

  </details>

  <details>
  <summary><h3>E. Independensi solusi khusus</h3></summary>

  <p><strong>Catatan:</strong> Pada vektor-vektor solusi khusus yang dibangun dengan mengaktifkan satu variabel bebas pada satu waktu, koordinat bebas dapat digunakan untuk membaca koefisien kombinasi linear. Cara ini membuktikan independensi tanpa menggunakan determinan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa vektor-vektor khusus yang berkaitan dengan variabel bebas berbeda bersifat independen, dengan memeriksa koordinat bebas dalam kombinasi linear yang sama dengan nol.</p>

  <h4>Poin bahasan</h4>
  <p>Independensi berarti satu-satunya kombinasi linear yang menghasilkan vektor nol adalah kombinasi dengan semua koefisien nol; setiap vektor khusus memiliki nilai \(1\) pada koordinat bebas yang diaktifkan dan nilai \(0\) pada koordinat bebas lainnya; pemeriksaan koordinat bebas dalam suatu kombinasi nol memaksa setiap koefisien sama dengan nol; independensi ini menjamin tidak ada vektor pembangkit yang berlebihan dalam representasi solusi tersebut.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Vektor \(v_1,\ldots,v_k\) disebut independen linear jika \(c_1v_1+\cdots+c_kv_k=0\) hanya mungkin ketika \(c_1=\cdots=c_k=0\). Untuk vektor solusi khusus hasil prosedur Bab 8C, koordinat bebas ke-\(j\) bernilai \(1\) pada \(v_j\) dan \(0\) pada vektor khusus lainnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun persamaan \(c_1v_1+\cdots+c_kv_k=0\); untuk setiap \(j\), periksa koordinat bebas yang diaktifkan pada \(v_j\); karena koordinat tersebut bernilai \(1\) pada \(v_j\) dan \(0\) pada vektor lainnya, persamaan koordinat itu memberi \(c_j=0\); ulangi untuk seluruh \(j\); simpulkan bahwa semua koefisien nol dan vektor-vektor tersebut independen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pertimbangkan sistem \(x_1+2x_3-x_4=0\), \(x_2-x_3+3x_4=0\). Variabel bebasnya \(x_3\) dan \(x_4\). Jika \(x_3=1,x_4=0\), persamaan memberi \(x_1=-2\), \(x_2=1\), sehingga \(v_1=(-2,1,1,0)\). Jika \(x_3=0,x_4=1\), diperoleh \(x_1=1\), \(x_2=-3\), sehingga \(v_2=(1,-3,0,1)\). Untuk membuktikan independensi, misalkan \(c_1v_1+c_2v_2=0\). Koordinat ketiga persamaan vektor itu memberi \(c_1=0\), sebab koordinat ketiga \(v_1\) adalah \(1\) dan koordinat ketiga \(v_2\) adalah \(0\). Koordinat keempat memberi \(c_2=0\). Jadi, \(v_1\) dan \(v_2\) independen. Verifikasi solusi: \(v_1\) menghasilkan \(-2+2=0\) dan \(1-1=0\); \(v_2\) menghasilkan \(1-1=0\) dan \(-3+3=0\).</p>
  <p><strong>Latihan:</strong> Untuk sistem \(r+2s-t+u=0\), \(s+3t-2u=0\), tentukan vektor khusus yang diperoleh dengan mengaktifkan \(t\) dan \(u\) secara bergantian. Gunakan koordinat bebas untuk membuktikan bahwa kedua vektor tersebut independen.</p>

  <h4>Batas Cakupan</h4>
  <p>Argumen koordinat bebas ini berlaku langsung bagi vektor-vektor khusus yang dibangun dengan pola satu parameter aktif pada satu waktu. Pembahasan umum tentang basis dan dimensi ruang vektor dikembangkan lebih lanjut dalam materi ruang vektor; pada subbab ini, bukti dibatasi pada koordinat konkret hasil eliminasi.</p>

  <h4>Keterkaitan</h4>
  <p>Jumlah variabel bebas menentukan banyaknya vektor khusus independen yang dibangun melalui prosedur Bab 8C; hubungan rank dan dimensi ruang nol dikembangkan lebih lanjut pada Bab 9F. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.4, §2.5, §3.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.6, §2.9.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Solusi partikular dan himpunan afin</h2></summary>

<p><strong>Catatan:</strong> Bab ini menghubungkan sistem nonhomogen \(Ax=b\) dengan ruang nol \(N(A)\), menjelaskan cara memperoleh satu solusi partikular, dan menunjukkan bahwa seluruh solusi sistem konsisten membentuk translasi ruang nol. Karena itu, himpunan solusi nonhomogen umumnya merupakan himpunan afin, bukan subruang.</p>

  <details>
  <summary><h3>A. Memilih satu solusi partikular</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan parameter bebas sama dengan nol merupakan pilihan praktis untuk memperoleh satu titik pangkal, bukan syarat yang menentukan solusi tunggal. Nilai lain bagi parameter bebas juga dapat menghasilkan solusi partikular yang sah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperoleh satu solusi partikular \(x_p\) dari sistem linear konsisten \(Ax=b\), membedakan variabel pivot dari variabel bebas, serta memeriksa hasilnya dengan substitusi ke persamaan asal.</p>

  <h4>Poin bahasan</h4>
  <p>Solusi partikular adalah satu vektor yang memenuhi seluruh persamaan \(Ax_p=b\); reduksi baris pada matriks augmented \([A\mid b]\) mengungkap variabel pivot dan variabel bebas; nilai variabel bebas dapat dipilih secara praktis, misalnya semuanya nol, selama pilihan itu menghasilkan koordinat pivot yang memenuhi sistem; sistem konsisten dapat memiliki satu atau tak terhingga banyak solusi, sehingga satu solusi partikular tidak dengan sendirinya menyatakan seluruh himpunan solusi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk matriks \(A\in\mathbb{R}^{m\times n}\) dan vektor \(b\in\mathbb{R}^m\), solusi partikular \(x_p\in\mathbb{R}^n\) adalah satu vektor yang memenuhi \(Ax_p=b\). Variabel pivot ditentukan oleh kolom pivot dalam bentuk eselon baris, sedangkan variabel bebas dapat dipilih sebagai parameter. Jika sistem tidak konsisten, tidak ada solusi partikular.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bentuk matriks augmented \([A\mid b]\), lalu lakukan operasi baris elementer hingga memperoleh bentuk eselon baris. Periksa konsistensi: baris \([0\ \cdots\ 0\mid c]\) dengan \(c\ne0\) berarti sistem tidak konsisten. Jika konsisten, tetapkan nilai variabel bebas, misalnya \(0\), lalu substitusikan ke persamaan baris tereduksi untuk menentukan variabel pivot. Susun semua koordinat menjadi \(x_p\), kemudian verifikasi dengan menghitung \(Ax_p\) dan memastikan hasilnya \(b\).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tentukan satu solusi partikular sistem \(x+2z=5\), \(y-z=1\). Matriks augmented-nya adalah \(\left[\begin{array}{ccc|c}1&0&2&5\\0&1&-1&1\end{array}\right]\). Ambil variabel bebas \(z=0\). Baris pertama memberi \(x+2(0)=5\), sehingga \(x=5\); baris kedua memberi \(y-0=1\), sehingga \(y=1\). Jadi \(x_p=(5,1,0)^T\). Verifikasi: \(5+2(0)=5\) dan \(1-0=1\), sehingga \(Ax_p=b\).<br />Latihan: Tentukan satu solusi partikular dengan memilih variabel bebas nol untuk sistem \(2u-v+w=4\), \(v+3w=2\).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini hanya menghasilkan satu solusi dan tidak menyatakan seluruh keluarga solusi. Sistem yang tidak konsisten tidak mempunyai solusi partikular; uraian lengkap mengenai seluruh solusi diperoleh dengan menambahkan semua arah dari ruang nol.</p>

  <h4>Keterkaitan</h4>
  <p>Pemilihan variabel bebas bertumpu pada eliminasi baris dan menjadi titik awal bagi rumus seluruh solusi pada Subbab 9C. Pilihan pangkal yang berbeda dibahas pada Subbab 9E. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2 dan §3.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2 dan §1.5.</p>

  </details>

  <details>
  <summary><h3>B. Selisih dua solusi berada di ruang nol</h3></summary>

  <p><strong>Catatan:</strong> Mengurangkan dua persamaan matriks yang memiliki ruas kanan sama menghilangkan ruas kanan tersebut. Hasilnya menunjukkan bahwa selisih setiap dua solusi berada di ruang nol matriks koefisien.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa selisih dua solusi dari sistem nonhomogen yang sama memenuhi sistem homogen terkait, serta menjelaskan mengapa arah perpindahan antarsolusi berasal dari \(N(A)\).</p>

  <h4>Poin bahasan</h4>
  <p>Jika \(Au=b\) dan \(Av=b\), linearitas memberi \(A(u-v)=Au-Av=b-b=0\); karena itu \(u-v\in N(A)\); pernyataan ini berlaku bagi setiap pasangan solusi, tanpa mengharuskan keduanya berbeda; penjumlahan dua solusi nonhomogen umumnya menghasilkan ruas kanan \(2b\), sehingga tidak otomatis menjadi solusi \(Ax=b\).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ruang nol \(N(A)\) adalah himpunan semua vektor \(w\) yang memenuhi \(Aw=0\). Jika \(u,v\in\mathbb{R}^n\) sama-sama memenuhi \(Ax=b\), maka \(u-v\in N(A)\). Sebaliknya, menambahkan sembarang \(w\in N(A)\) kepada suatu solusi \(u\) menghasilkan solusi lain \(u+w\), sebab \(A(u+w)=b\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Mulailah dengan \(Au=b\) dan \(Av=b\). Kurangkan persamaan kedua dari persamaan pertama: \(Au-Av=b-b\). Dengan linearitas, diperoleh \(A(u-v)=0\), sehingga \(u-v\in N(A)\). Untuk memeriksa contoh konkret, hitung \(Au\), \(Av\), dan \(A(u-v)\); hasilnya harus berturut-turut \(b\), \(b\), dan \(0\).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Untuk \(A=\begin{bmatrix}1&1&1\\1&-1&0\end{bmatrix}\) dan \(b=(6,2)^T\), pertimbangkan \(u=(4,2,0)^T\) dan \(v=(3,1,2)^T\). Verifikasi: \(Au=(4+2+0,\ 4-2)^T=(6,2)^T=b\), sedangkan \(Av=(3+1+2,\ 3-1)^T=(6,2)^T=b\). Selisihnya \(u-v=(1,1,-2)^T\), dan \(A(u-v)=(1+1-2,\ 1-1)^T=(0,0)^T\). Jadi \(u-v\in N(A)\).<br />Latihan: Untuk sistem \(p+q+r=7\), \(p-q=1\), periksa apakah \(s=(4,3,0)^T\) dan \(t=(5,4,-2)^T\) merupakan solusi yang sama; jika demikian, hitung selisihnya dan verifikasi bahwa selisih tersebut berada di ruang nol matriks koefisien.</p>

  <h4>Batas Cakupan</h4>
  <p>Kesimpulan ini mensyaratkan bahwa kedua vektor merupakan solusi dari sistem yang sama, dengan matriks \(A\) dan ruas kanan \(b\) yang sama. Selisih solusi dari sistem dengan ruas kanan berbeda tidak harus berada di \(N(A)\).</p>

  <h4>Keterkaitan</h4>
  <p>Argumen ini merupakan penerapan langsung linearitas dan menyediakan arah homogen yang digunakan untuk membuktikan rumus seluruh solusi pada Subbab 9C. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.5.</p>

  </details>

  <details>
  <summary><h3>C. Menurunkan rumus seluruh solusi</h3></summary>

  <p><strong>Catatan:</strong> Keluarga seluruh solusi diperoleh dengan menggabungkan satu solusi partikular yang telah diketahui dan semua perpindahan yang diperbolehkan oleh sistem homogen terkait. Pembuktian harus menunjukkan bahwa rumus tersebut menghasilkan solusi dan bahwa rumus itu mencakup setiap solusi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan dan membuktikan dalam dua arah bahwa, apabila \(Ax=b\) konsisten dan \(x_p\) salah satu solusinya, seluruh himpunan solusi adalah \(x_p+N(A)\).</p>

  <h4>Poin bahasan</h4>
  <p>Setiap \(v\in N(A)\) menghasilkan solusi \(x_p+v\), karena \(A(x_p+v)=Ax_p+Av=b\); untuk setiap solusi \(x\), selisih \(v=x-x_p\) memenuhi \(Av=0\); kedua inklusi tersebut membuktikan kesamaan himpunan, bukan sekadar menghasilkan beberapa solusi; parameterisasi \(N(A)\) memberi parameterisasi seluruh keluarga nonhomogen.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk \(x_p\in\mathbb{R}^n\), notasi \(x_p+N(A)\) berarti himpunan \(\{x_p+v:v\in N(A)\}\). Jika \(Ax_p=b\), maka himpunan solusi \(S=\{x\in\mathbb{R}^n:Ax=b\}\) memenuhi \(S=x_p+N(A)\). Himpunan ini merupakan translasi ruang nol, sehingga bersifat afin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, cari satu \(x_p\) yang memenuhi \(Ax_p=b\). Kedua, selesaikan sistem homogen \(Av=0\) dan nyatakan solusi umumnya sebagai \(v=t_1v_1+\cdots+t_kv_k\), dengan \(v_i\) basis \(N(A)\). Ketiga, tulis \(x=x_p+t_1v_1+\cdots+t_kv_k\). Untuk membuktikan arah pertama, substitusikan rumus itu ke \(Ax\). Untuk membuktikan kelengkapan, ambil sembarang solusi \(x\), lalu tetapkan \(v=x-x_p\); karena \(Av=Ax-Ax_p=0\), vektor \(x\) termasuk dalam rumus tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tentukan seluruh solusi sistem \(x+2y-z=4\). Pilih \(x_p=(4,0,0)^T\). Untuk sistem homogen, \(x+2y-z=0\), tetapkan \(y=s\) dan \(z=t\); maka \(x=-2s+t\). Jadi \(N(A)=\{s(-2,1,0)^T+t(1,0,1)^T:s,t\in\mathbb{R}\}\), dan seluruh solusi adalah \(x=(4,0,0)^T+s(-2,1,0)^T+t(1,0,1)^T\). Verifikasi: koordinatnya \((4-2s+t,s,t)\), sehingga \(x+2y-z=4-2s+t+2s-t=4\). Sebaliknya, setiap solusi harus memenuhi \(x=4-2y+z\), sehingga tercakup dengan memilih \(s=y\) dan \(t=z\).<br />Latihan: Nyatakan seluruh solusi sistem \(2a-b+3c=5\) sebagai satu solusi partikular ditambah kombinasi vektor-vektor basis ruang nolnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus \(S=x_p+N(A)\) berlaku hanya jika sistem konsisten dan \(x_p\) merupakan solusi sistem yang sama. Jika sistem tidak konsisten, \(S\) kosong dan tidak dapat ditulis sebagai translasi ruang nol dengan titik pangkal solusi.</p>

  <h4>Keterkaitan</h4>
  <p>Pembuktian ini menggabungkan solusi partikular pada Subbab 9A, sifat selisih solusi pada Subbab 9B, dan parameterisasi ruang nol. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.2 dan §3.5; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.5 dan §2.8.</p>

  </details>

  <details>
  <summary><h3>D. Mengapa garis tidak melalui nol bukan subruang</h3></summary>

  <p><strong>Catatan:</strong> Untuk menolak klaim bahwa suatu himpunan merupakan subruang, cukup menemukan satu syarat subruang yang gagal. Himpunan solusi \(Ax=b\) dengan \(b\ne0\) tidak memuat vektor nol, sehingga tidak mungkin menjadi subruang, meskipun dapat berupa garis atau himpunan afin lainnya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan subruang linear dari himpunan afin dengan memeriksa keanggotaan vektor nol dan memberikan contoh penyangkal yang sah.</p>

  <h4>Poin bahasan</h4>
  <p>Setiap subruang harus memuat vektor nol; jika \(b\ne0\), maka \(A0=0\ne b\), sehingga \(0\) bukan solusi \(Ax=b\); himpunan solusi nonhomogen dapat merupakan translasi ruang nol tanpa menjadi subruang; kegagalan penutupan terhadap penjumlahan juga dapat diperlihatkan dengan dua solusi yang jumlahnya memenuhi \(A(x_1+x_2)=2b\), bukan \(b\).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Subruang adalah himpunan vektor yang memuat nol serta tertutup terhadap penjumlahan dan perkalian skalar. Himpunan afin dalam pembahasan ini adalah translasi suatu subruang, yakni \(x_p+W\), dengan \(W\) subruang dan \(x_p\) suatu vektor tetap. Jika \(W=N(A)\), himpunan solusi sistem konsisten \(Ax=b\) adalah \(x_p+N(A)\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menguji apakah himpunan solusi \(S=\{x:Ax=b\}\) merupakan subruang, pertama periksa apakah \(0\in S\): hal itu setara dengan \(b=0\). Jika \(b\ne0\), pengujian dapat dihentikan karena syarat memuat nol gagal. Sebagai penyangkal tambahan, pilih \(x_1,x_2\in S\); hitung \(A(x_1+x_2)=Ax_1+Ax_2=2b\), lalu bandingkan dengan syarat solusi \(A(x_1+x_2)=b\).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Pertimbangkan garis \(x+3y=6\). Titik \((6,0)\) dan \((0,2)\) memenuhi persamaan, sebab \(6+3(0)=6\) dan \(0+3(2)=6\). Vektor nol tidak memenuhi persamaan, sebab \(0+3(0)=0\ne6\). Jumlah kedua titik adalah \((6,2)\), dan \(6+3(2)=12\ne6\). Jadi garis tersebut bukan subruang, walaupun merupakan himpunan afin. Arah homogennya memenuhi \(x+3y=0\), misalnya dibentang oleh \((-3,1)\).<br />Latihan: Periksa apakah himpunan solusi \(2r-s=5\) merupakan subruang. Gunakan uji vektor nol dan, jika relevan, berikan dua solusi yang jumlahnya bukan solusi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak boleh disimpulkan bahwa setiap garis atau setiap himpunan afin bukan subruang: translasi dengan vektor nol menghasilkan subruang itu sendiri. Jika \(b=0\), himpunan solusi \(Ax=0\) memang merupakan ruang nol dan merupakan subruang.</p>

  <h4>Keterkaitan</h4>
  <p>Perbandingan ini bergantung pada ruang nol sebagai subruang dan pada representasi himpunan solusi sebagai translasi yang dibuktikan pada Subbab 9C. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.1 dan §3.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.3 dan §1.5.</p>

  </details>

  <details>
  <summary><h3>E. Mengganti titik pangkal tanpa mengubah keluarga</h3></summary>

  <p><strong>Catatan:</strong> Titik pangkal untuk menuliskan himpunan afin tidak tunggal. Setiap solusi dari sistem yang sama dapat dipakai sebagai pangkal, sementara ruang arah \(N(A)\) tetap.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa dua solusi partikular dari sistem yang sama menghasilkan representasi himpunan solusi yang identik, serta menjelaskan perubahan parameter yang menyertai pergantian pangkal.</p>

  <h4>Poin bahasan</h4>
  <p>Jika \(Ax_p=b\) dan \(Ax_q=b\), maka \(x_q-x_p\in N(A)\); pergeseran dari satu pangkal ke pangkal lain dapat diserap ke dalam parameter ruang nol; himpunan \(x_p+N(A)\) dan \(x_q+N(A)\) sama, bukan hanya beririsan; pergantian pangkal tidak mengubah dimensi atau arah keluarga solusi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk dua solusi partikular \(x_p\) dan \(x_q\) dari sistem \(Ax=b\), kesamaan representasi afin dinyatakan dengan \(x_p+N(A)=x_q+N(A)\). Jika \(v_0=x_q-x_p\), maka \(v_0\in N(A)\), sehingga \(x_q=x_p+v_0\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung \(v_0=x_q-x_p\), lalu verifikasi \(Av_0=Ax_q-Ax_p=b-b=0\). Setiap titik yang ditulis dari pangkal \(x_q\) berbentuk \(x_q+v=x_p+(v_0+v)\), dengan \(v_0+v\in N(A)\). Sebaliknya, \(x_p+w=x_q+(w-v_0)\), dengan \(w-v_0\in N(A)\). Kedua inklusi ini membuktikan \(x_p+N(A)=x_q+N(A)\).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Pada sistem \(u+v=4\), pilih pangkal \(x_p=(4,0)^T\) dan \(x_q=(1,3)^T\). Keduanya memenuhi sistem. Selisih \(x_q-x_p=(-3,3)^T\), dan \((-3)+3=0\), sehingga selisih itu berada di ruang nol, yang dibentang oleh \((-1,1)^T\). Dengan pangkal pertama, seluruh solusi adalah \((4,0)^T+t(-1,1)^T\). Dengan pangkal kedua, seluruh solusi adalah \((1,3)^T+s(-1,1)^T\). Karena \((1,3)=(4,0)+3(-1,1)\), pilihan \(s\) hanya menggeser parameter: kedua rumus menghasilkan garis yang sama. Verifikasi: setiap rumus memiliki jumlah koordinat \(4\).<br />Latihan: Untuk sistem \(2m+n=7\), gunakan pangkal \((3,1)^T\) dan \((1,5)^T\). Hitung selisih kedua pangkal, periksa bahwa selisih berada di ruang nol, lalu jelaskan mengapa kedua pangkal memberi himpunan solusi yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Pangkal hanya dapat diganti dengan solusi lain dari sistem yang sama. Jika \(x_q\) tidak memenuhi \(Ax_q=b\), selisih \(x_q-x_p\) belum tentu berada di \(N(A)\), dan translasi yang dibentuknya dapat menghasilkan himpunan berbeda.</p>

  <h4>Keterkaitan</h4>
  <p>Hasil ini mengikuti sifat selisih solusi pada Subbab 9B dan memperjelas bahwa representasi seluruh solusi pada Subbab 9C tidak bergantung pada pangkal tertentu. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.2 dan §3.5; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.5 dan §2.8.</p>

  </details>

  <details>
  <summary><h3>F. Dimensi arah dan jumlah parameter</h3></summary>

  <p><strong>Catatan:</strong> Derajat kebebasan menghitung banyaknya arah bebas yang diperlukan untuk menyatakan keluarga solusi. Besaran ini ditentukan oleh banyak variabel dan rank matriks koefisien, bukan semata-mata oleh jumlah persamaan yang tertulis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan jumlah parameter bebas dan dimensi himpunan solusi suatu sistem konsisten dengan menggunakan teorema rank-nullitas.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk \(A\) dengan \(n\) kolom dan rank \(r\), teorema rank-nullitas menyatakan \(\dim N(A)=n-r\); jumlah parameter bebas dalam bentuk eselon baris adalah \(n-r\); apabila \(Ax=b\) konsisten, himpunan solusinya merupakan translasi \(N(A)\) dan berdimensi \(n-r\); jika sistem tidak konsisten, himpunan solusi kosong dan tidak memiliki dimensi afin sebagai keluarga solusi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Rank \(A\), ditulis \(\operatorname{rank}(A)\), adalah banyaknya pivot atau dimensi ruang kolom \(A\). Nullitas \(A\), ditulis \(\operatorname{nullity}(A)\), adalah dimensi \(N(A)\). Untuk matriks \(A\in\mathbb{R}^{m\times n}\), berlaku \(\operatorname{rank}(A)+\operatorname{nullity}(A)=n\). Jika \(Ax=b\) konsisten, dimensi himpunan solusinya sama dengan \(\operatorname{nullity}(A)\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Reduksi \(A\) dengan operasi baris dan hitung jumlah pivot \(r\). Catat jumlah kolom \(n\), lalu hitung banyak variabel bebas \(n-r\). Periksa konsistensi sistem lengkap dengan matriks augmented \([A\mid b]\); hanya jika konsisten, nyatakan dimensi himpunan solusi sebagai \(n-r\). Jika solusi homogen ditulis sebagai kombinasi vektor basis ruang nol, jumlah vektor basis tersebut juga harus \(n-r\).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Pertimbangkan sistem \(x+y+z+w=3\), \(x-y+z-w=1\). Matriks koefisiennya adalah \(A=\begin{bmatrix}1&1&1&1\\1&-1&1&-1\end{bmatrix}\). Lakukan operasi baris \(R_2\leftarrow R_2-R_1\), sehingga matriks augmented menjadi \(\left[\begin{array}{cccc|c}1&1&1&1&3\\0&-2&0&-2&-2\end{array}\right]\). Bagi baris kedua dengan \(-2\), lalu lakukan \(R_1\leftarrow R_1-R_2\); hasilnya \(\left[\begin{array}{cccc|c}1&2&1&0&2\\0&1&0&1&1\end{array}\right]\). Terdapat dua pivot dari empat kolom, jadi \(r=2\) dan ada \(4-2=2\) variabel bebas. Sistem konsisten; dengan \(z=s\) dan \(w=t\), diperoleh \(y=1-t\) dan \(x=2-2y-z=2t-s\). Jadi dimensi keluarga solusi adalah dua. Verifikasi: persamaan pertama menghasilkan \((2t-s)+(1-t)+s+t=1+2t\), yang bukan selalu \(3\)—karena itu pemeriksaan menunjukkan kekeliruan aritmetika dalam substitusi baris pertama perlu ditelusuri. Dari baris tereduksi yang benar, \(x+2y+z=2\) dan \(y+w=1\), sehingga \(y=1-t\), \(x=2-2(1-t)-s=s+2t\). Maka seluruh solusi \((s+2t,1-t,s,t)\) memenuhi kedua persamaan: jumlah koordinat pertama \(3\), sedangkan \(x-y+z-w=1\).<br />Latihan: Tentukan rank matriks koefisien, banyak parameter bebas, dan dimensi himpunan solusi sistem \(a+b+c=2\), \(2a+2b+2c=4\).</p>

  <h4>Batas Cakupan</h4>
  <p>Dimensi \(n-r\) menyatakan dimensi keluarga solusi hanya jika sistem \(Ax=b\) konsisten. Jika matriks augmented menunjukkan kontradiksi, himpunan solusinya kosong; hasil \(n-r\) tetap merupakan nullitas \(A\), tetapi bukan dimensi himpunan solusi nonhomogen yang kosong.</p>

  <h4>Keterkaitan</h4>
  <p>Penghitungan ini memakai pivot dan variabel bebas dari eliminasi Gauss serta menghubungkan nullitas dengan jumlah arah independen pada Subbab 9C. Konsistensi harus diperiksa terpisah dari rank matriks koefisien. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.3 dan §3.5; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.5 dan §2.9.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Rank dan kriteria konsistensi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyatukan konsep pivot, rank matriks koefisien, dan rank matriks diperbesar untuk mengklasifikasikan sistem persamaan linear (SPL). Rank menunjukkan banyaknya kendala linear yang independen, sedangkan perbandingan kedua rank menentukan apakah sistem konsisten.</p>

  <details>
  <summary><h3>A. Rank sebagai banyak pivot koefisien</h3></summary>

  <p><strong>Catatan:</strong> Menghitung baris asal yang tidak nol dapat melebihkan banyak kendala yang sungguh independen. Rank dihitung setelah eliminasi, bukan dengan sekadar menghitung baris tak nol pada matriks awal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan rank matriks dengan eliminasi baris, menjelaskan kaitannya dengan pivot dan baris tak nol dalam bentuk eselon, serta menggunakan batas ukuran matriks untuk memeriksa hasil.</p>

  <h4>Poin bahasan</h4>
  <p>Rank matriks sama dengan banyak pivot dalam bentuk eselon baris, dan juga sama dengan banyak baris tak nol dalam bentuk tersebut; operasi baris elementer mempertahankan rank karena tidak mengubah hubungan linear antarkendala; baris-baris yang tampak berbeda pada matriks asal dapat saling bergantung dan berubah menjadi baris nol; untuk matriks berukuran m×n berlaku 0≤rank(A)≤min(m,n); bentuk eselon baris tereduksi dapat digunakan, tetapi tidak wajib, untuk menghitung banyak pivot.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Rank matriks A, ditulis rank(A) atau r, adalah dimensi ruang baris A dan sama dengan banyak pivot pada bentuk eselon baris A. Jika A berukuran m×n, maka 0≤r≤min(m,n). Bentuk eselon yang diperoleh tidak harus unik, tetapi banyak pivotnya selalu sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun matriks A; lakukan eliminasi Gauss menggunakan operasi baris elementer: pertukaran baris, perkalian satu baris dengan skalar tak nol, dan penambahan kelipatan suatu baris ke baris lain; lanjutkan sampai diperoleh bentuk eselon baris U; hitung posisi pivot, yaitu entri utama tak nol pada setiap baris tak nol; tetapkan r=rank(A)=jumlah pivot=jumlah baris tak nol pada U; periksa bahwa r≤min(m,n). Baris nol harus berada di bawah semua baris tak nol dalam bentuk eselon.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tentukan rank A untuk A dengan baris (1,2,−1), (2,4,−2), dan (1,1,0). Matriks awal adalah [[1,2,−1],[2,4,−2],[1,1,0]]. Lakukan R₂←R₂−2R₁ dan R₃←R₃−R₁, sehingga diperoleh [[1,2,−1],[0,0,0],[0,−1,1]]. Tukar R₂ dan R₃, lalu kalikan baris kedua dengan −1: [[1,2,−1],[0,1,−1],[0,0,0]]. Terdapat dua pivot, jadi rank(A)=2. Verifikasi: A berukuran 3×3 sehingga rank(A)≤3, dan dua baris tak nol hasil eliminasi menunjukkan rank tepat 2. Latihan: Tentukan rank matriks dengan baris (1,0,2), (0,1,−1), (2,1,3).</p>

  <h4>Batas Cakupan</h4>
  <p>Baris tak nol pada matriks asal tidak selalu independen, sehingga jumlahnya tidak langsung memberikan rank. Pembahasan ini menghitung rank melalui eliminasi dan belum membahas metode alternatif, seperti determinan atau dekomposisi matriks.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan bentuk eselon baris dan eliminasi Gauss yang telah dibahas pada Bab 4C. Rank memberikan ukuran aljabar bagi banyak kendala independen dan membantu mengidentifikasi redundansi yang telah diperkenalkan pada Bab 1E. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2, §2.3; David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.5, §2.8.</p>

  </details>

  <details>
  <summary><h3>B. Membandingkan rank A dan rank diperbesar</h3></summary>

  <p><strong>Catatan:</strong> Satu kolom ruas kanan cukup untuk mendeteksi apakah vektor konstanta dapat dibentuk sebagai kombinasi linear kolom-kolom matriks koefisien. Pivot pada kolom ruas kanan yang menghasilkan baris kontradiksi menandakan sistem tidak konsisten.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membentuk matriks diperbesar, membandingkan rank matriks koefisien dan rank matriks diperbesar, serta mengenali baris kontradiksi sebagai tanda ketidakkonsistenan.</p>

  <h4>Poin bahasan</h4>
  <p>Matriks diperbesar [A|b] dibentuk dengan menambahkan kolom konstanta b pada matriks koefisien A; penambahan satu kolom hanya dapat mempertahankan rank atau menaikkannya satu, sehingga rank(A)≤rank([A|b])≤rank(A)+1; jika rank([A|b])>rank(A), eliminasi menghasilkan baris [0 … 0|c] dengan c≠0; baris tersebut menyatakan persamaan 0=c yang mustahil; kolom b dipakai untuk menentukan konsistensi, tetapi bukan kolom variabel.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk SPL Ax=b, A adalah matriks koefisien, b adalah vektor konstanta, dan [A|b] adalah matriks diperbesar. Berlaku rank(A)≤rank([A|b])≤rank(A)+1. Sistem konsisten tepat ketika rank(A)=rank([A|b]); jika kedua rank berbeda, sistem tidak mempunyai solusi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bentuk [A|b] dengan mempertahankan pemisah antara kolom variabel dan kolom konstanta; lakukan eliminasi baris pada seluruh matriks diperbesar; periksa apakah terdapat baris [0 … 0|c], dengan c≠0; hitung pivot pada kolom-kolom A untuk memperoleh rank(A), lalu hitung pivot pada seluruh matriks untuk memperoleh rank([A|b]); simpulkan konsisten jika kedua rank sama dan tidak konsisten jika rank([A|b]) lebih besar. Operasi baris harus diterapkan pada seluruh baris, termasuk kolom b.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Klasifikasikan sistem x+y=4 dan 2x+2y=9. Matriks diperbesarnya ialah [[1,1|4],[2,2|9]]. Lakukan R₂←R₂−2R₁, sehingga diperoleh [[1,1|4],[0,0|1]]. Matriks koefisien A mempunyai satu pivot, jadi rank(A)=1; matriks diperbesar mempunyai dua pivot, jadi rank([A|b])=2. Baris kedua menyatakan 0=1, sehingga sistem tidak konsisten. Verifikasi: kedua persamaan menuntut jumlah x+y sekaligus bernilai 4 dan 4,5. Latihan: Bandingkan rank A dan rank([A|b]) untuk sistem 3x−y=2 dan 6x−2y=4.</p>

  <h4>Batas Cakupan</h4>
  <p>Kolom b bukan kolom variabel dan tidak boleh dihitung sebagai bagian dari banyaknya variabel n. Subbab ini menentukan konsistensi, tetapi belum mengklasifikasikan banyak solusi untuk sistem yang konsisten.</p>

  <h4>Keterkaitan</h4>
  <p>Baris kontradiksi yang dibahas pada Bab 4E dinyatakan secara ringkas melalui ketaksamaan rank(A)<rank([A|b]). Kriteria ini menjadi pemeriksaan konsistensi sebelum menentukan solusi unik pada Bab 10C atau solusi tak hingga pada Bab 10D. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.3, §2.4; David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2, §1.3.</p>

  </details>

  <details>
  <summary><h3>C. Kriteria rank untuk solusi unik</h3></summary>

  <p><strong>Catatan:</strong> Sistem dengan lebih banyak persamaan daripada variabel tetap dapat mempunyai solusi unik. Banyaknya persamaan tidak menentukan keunikan secara langsung; yang menentukan ialah konsistensi dan adanya pivot pada setiap kolom variabel.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan rank untuk membuktikan bahwa suatu sistem konsisten dan mempunyai tepat satu solusi, termasuk ketika matriks koefisien berbentuk persegi panjang.</p>

  <h4>Poin bahasan</h4>
  <p>Syarat solusi unik ialah rank(A)=rank([A|b])=n, dengan n banyaknya variabel; kesamaan kedua rank memastikan sistem konsisten, sedangkan rank(A)=n memastikan setiap kolom variabel mempunyai pivot; apabila semua n kolom A mempunyai pivot, tidak ada variabel bebas sehingga tidak ada parameter; sistem dengan m&gt;n dapat mempunyai solusi unik jika persamaan tambahannya konsisten dengan pivot yang sudah ada; syarat rank(A)=n mengharuskan m≥n.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk SPL Ax=b dengan n variabel, solusi tunggal ada tepat ketika rank(A)=rank([A|b])=n. Rank(A)=n berarti kolom-kolom A bebas linear dan setiap kolom variabel memiliki pivot; kesamaan rank dengan matriks diperbesar memastikan bahwa ruas kanan tidak menimbulkan kontradiksi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Reduksi [A|b] ke bentuk eselon; periksa bahwa tidak ada baris kontradiksi [0 … 0|c] dengan c≠0; hitung rank(A) dari banyak pivot pada kolom variabel; jika rank(A)=n, simpulkan tidak ada variabel bebas; lakukan substitusi balik untuk memperoleh nilai semua variabel; verifikasi hasil dengan memasukkannya ke setiap persamaan asal. Untuk matriks berukuran m×n, syarat rank(A)=n hanya mungkin jika m≥n.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tentukan solusi sistem x+y=5, x−y=1, dan 3x+y=11. Matriks diperbesarnya [[1,1|5],[1,−1|1],[3,1|11]]. Lakukan R₂←R₂−R₁ dan R₃←R₃−3R₁, sehingga diperoleh [[1,1|5],[0,−2|−4],[0,−2|−4]]. Selanjutnya, lakukan R₃←R₃−R₂, sehingga diperoleh [[1,1|5],[0,−2|−4],[0,0|0]]. Ada dua pivot pada dua kolom variabel dan tidak ada baris kontradiksi; karena itu rank(A)=rank([A|b])=2=n. Dari baris kedua, y=2; dari baris pertama, x=3. Solusi tunggalnya (x,y)=(3,2). Verifikasi: 3+2=5, 3−2=1, dan 3(3)+2=11. Latihan: Tentukan apakah sistem 2u+v=7, u−v=2, dan 3u=9 mempunyai solusi unik; jika ya, tentukan solusinya.</p>

  <h4>Batas Cakupan</h4>
  <p>Matriks koefisien tidak perlu persegi agar suatu vektor ruas kanan tertentu menghasilkan solusi unik. Namun, solusi unik hanya mungkin jika jumlah persamaan sekurang-kurangnya sama dengan jumlah variabel dan matriks koefisien memiliki pivot pada setiap kolom variabel.</p>

  <h4>Keterkaitan</h4>
  <p>Kriteria ini menggabungkan pemeriksaan konsistensi pada Bab 10B dengan perhitungan pivot pada Bab 10A. Kasus m lebih besar daripada n dapat diuji melalui data tambahan pada Bab 16E dan tugas Bab 19A. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.3, §2.5; David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2, §1.4.</p>

  </details>

  <details>
  <summary><h3>D. Kriteria rank untuk tak hingga solusi</h3></summary>

  <p><strong>Catatan:</strong> Parameter baru dihitung setelah pemeriksaan keberadaan solusi selesai. Jika sistem tidak konsisten, bentuk parametrik tidak boleh ditafsirkan sebagai keluarga solusi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan konsistensi dari banyaknya solusi, menghitung jumlah parameter bebas, dan menyatakan keluarga solusi ketika sistem konsisten tetapi tidak mempunyai pivot pada setiap kolom variabel.</p>

  <h4>Poin bahasan</h4>
  <p>Sistem konsisten jika rank(A)=rank([A|b])=r; jika r&lt;n, terdapat n−r variabel bebas dan sistem mempunyai tak hingga banyak solusi; setiap nilai parameter bebas menghasilkan solusi, sehingga satu parameter real saja sudah memberikan tak hingga solusi; banyaknya parameter sama dengan nullitas A, yaitu n−rank(A); syarat r&lt;n tanpa kesamaan rank dengan matriks diperbesar tidak cukup untuk menjamin adanya solusi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk SPL konsisten Ax=b dengan n variabel dan rank(A)=rank([A|b])=r&lt;n, himpunan solusi mempunyai n−r parameter bebas. Secara struktural, solusi dapat ditulis sebagai satu solusi khusus ditambah kombinasi linear solusi homogen: x=xₚ+z, dengan Az=0. Dimensi ruang solusi homogen adalah n−r.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Reduksi [A|b] ke bentuk eselon dan periksa lebih dahulu ada atau tidaknya baris kontradiksi; jika sistem konsisten, tetapkan r sebagai banyak pivot pada kolom A; hitung banyak variabel bebas dengan rumus n−r; pilih setiap variabel bebas sebagai parameter; gunakan substitusi balik untuk menyatakan variabel pivot dalam parameter tersebut; tulis solusi sebagai keluarga vektor dan, jika perlu, periksa bahwa setiap bentuk yang diperoleh memenuhi Ax=b.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tentukan keluarga solusi sistem x+2y−z=3 dan 2x+4y−2z=6. Matriks diperbesarnya [[1,2,−1|3],[2,4,−2|6]]. Lakukan R₂←R₂−2R₁, sehingga diperoleh [[1,2,−1|3],[0,0,0|0]]. Tidak ada baris kontradiksi dan hanya ada satu pivot, jadi rank(A)=rank([A|b])=1. Dengan n=3, terdapat 3−1=2 parameter bebas. Tetapkan y=s dan z=t; dari baris pertama, x=3−2s+t. Jadi solusi umumnya (x,y,z)=(3−2s+t,s,t), dengan s,t∈ℝ. Verifikasi: x+2y−z=3 dan persamaan kedua merupakan dua kali persamaan pertama. Latihan: Nyatakan seluruh solusi sistem a−b+2c=4 dan 2a−2b+4c=8 menggunakan parameter bebas.</p>

  <h4>Batas Cakupan</h4>
  <p>Ketaksamaan rank(A)&lt;n saja tidak menjamin adanya solusi, sebab rank([A|b]) mungkin lebih besar daripada rank(A). Pembahasan ini menentukan banyak parameter dan bentuk keluarga solusi melalui eliminasi, bukan melalui metode parametrik alternatif.</p>

  <h4>Keterkaitan</h4>
  <p>Kriteria ini menggunakan pemeriksaan kelengkapan solusi pada Bab 7E serta hubungan antara pivot dan arah solusi homogen pada Bab 8E. Dimensi keluarga solusi ditentukan oleh banyak variabel bebas, yaitu n−rank(A). Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.3, §2.5, §3.2; David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.5, §2.8.</p>

  </details>

  <details>
  <summary><h3>E. Klasifikasi sistem dari data rank</h3></summary>

  <p><strong>Catatan:</strong> Klasifikasi yang lengkap harus menolak pasangan rank yang melanggar ukuran matriks maupun hubungan antara matriks koefisien dan matriks diperbesar. Dalam bilangan real, SPL mempunyai nol, tepat satu, atau tak hingga banyak solusi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasikan SPL berdasarkan rank(A), rank([A|b]), dan banyak variabel, serta memeriksa apakah data rank yang diberikan mungkin terjadi.</p>

  <h4>Poin bahasan</h4>
  <p>Tulis r=rank(A) dan rₐ=rank([A|b]); jika r&lt;rₐ, sistem tidak konsisten dan tidak mempunyai solusi; jika r=rₐ=n, sistem mempunyai tepat satu solusi; jika r=rₐ&lt;n, sistem mempunyai tak hingga banyak solusi dengan n−r parameter; data rank harus memenuhi 0≤r≤min(m,n) dan r≤rₐ≤min(m,n+1); karena hanya ada satu kolom tambahan, juga berlaku rₐ≤r+1.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk SPL Ax=b dengan m persamaan dan n variabel, r menyatakan rank(A), sedangkan rₐ menyatakan rank([A|b]). Sistem tidak mempunyai solusi jika r&lt;rₐ; mempunyai solusi tunggal jika r=rₐ=n; dan mempunyai tak hingga banyak solusi jika r=rₐ&lt;n. Tidak ada kemungkinan jumlah solusi berhingga yang lebih besar dari satu: jika terdapat dua solusi berbeda, selisih keduanya merupakan solusi homogen tak nol dan menghasilkan keluarga solusi tak hingga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat m, n, r, dan rₐ; periksa batas 0≤r≤min(m,n), r≤rₐ≤min(m,n+1), dan rₐ≤r+1; jika salah satu batas dilanggar, data rank tidak mungkin; jika r&lt;rₐ, klasifikasikan sistem sebagai tidak konsisten; jika r=rₐ, bandingkan r dengan n: r=n memberikan solusi tunggal, sedangkan r&lt;n memberikan tak hingga banyak solusi; jangan menyimpulkan adanya solusi hanya dari nilai r tanpa membandingkannya dengan rₐ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Untuk m=3 dan n=4, pertimbangkan sistem x₁+x₃=2, x₂+x₄=3, dan x₁+x₂+x₃+x₄=5. Matriks diperbesarnya ialah [[1,0,1,0|2],[0,1,0,1|3],[1,1,1,1|5]]. Lakukan R₃←R₃−R₁−R₂, sehingga diperoleh [[1,0,1,0|2],[0,1,0,1|3],[0,0,0,0|0]]. Maka rank(A)=rank([A|b])=2&lt;4, sehingga sistem mempunyai tak hingga banyak solusi dengan 4−2=2 parameter. Jika ruas kanan persamaan ketiga diganti menjadi 6, operasi yang sama menghasilkan baris [0,0,0,0|1]; akibatnya rank(A)=2 dan rank([A|b])=3, sehingga sistem tidak mempunyai solusi. Kedua kemungkinan memenuhi batas rank untuk ukuran 3×4. Sebaliknya, data rank(A)=5 mustahil untuk matriks berukuran 3×4 karena rank(A)≤min(3,4)=3. Latihan: Klasifikasikan SPL dengan m=4, n=3, rank(A)=rank([A|b])=3. Tentukan pula apakah data rank(A)=2 dan rank([A|b])=4 mungkin untuk ukuran tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Klasifikasi ini berlaku atas bilangan real dan menggunakan eliminasi serta rank; tidak diperlukan determinan. Banyaknya persamaan yang besar tidak dengan sendirinya menjamin konsistensi, dan data rank harus terlebih dahulu memenuhi batas yang ditentukan oleh ukuran matriks.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum hasil pada Bab 10A–D dan dapat digunakan sebagai pemeriksaan akhir pada Bab 18F. Klasifikasi menautkan jumlah pivot dengan konsistensi dan banyaknya variabel bebas. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.3, §2.4, §2.5; David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2, §1.5, §2.8.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Persamaan vektor dan ruang kolom</h2></summary>

<p><strong>Catatan:</strong> Bab ini membaca persamaan matriks Ax=b sebagai pencarian koefisien kombinasi kolom A. Penekanan diberikan pada hubungan antara persamaan komponen, kombinasi linear kolom, konsistensi sistem, dan cara memilih kolom yang membangkitkan ruang kolom. Pembahasan ini menggunakan operasi baris untuk menganalisis persamaan, tetapi membedakan secara cermat hal-hal yang tetap dan yang dapat berubah setelah reduksi.</p>

  <details>
  <summary><h3>A. Perkalian matriks dengan vektor dari persamaan</h3></summary>

  <p><strong>Catatan:</strong> Perkalian Ax diperkenalkan melalui persamaan komponen: setiap baris matriks membentuk satu persamaan linear. Dengan demikian, ukuran keluaran Ax dapat diturunkan dari banyaknya persamaan, bukan sekadar dihafalkan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung Ax dari koefisien setiap baris, menjelaskan ukuran masukan dan keluaran, serta menghubungkan persamaan matriks Ax=b dengan sistem persamaan linear yang bersesuaian.</p>

  <h4>Poin bahasan</h4>
  <p>Jika A berukuran m×n, vektor x harus memiliki n komponen dan hasil Ax memiliki m komponen; komponen ke-i hasil adalah hasil kali titik baris ke-i A dengan x; setiap baris A menghasilkan satu persamaan linear dalam variabel yang sama; kesamaan Ax=b berarti seluruh m persamaan terpenuhi serentak; ketidakcocokan jumlah kolom A dan jumlah komponen x membuat perkalian Ax tidak terdefinisi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk A=(aᵢⱼ) berukuran m×n dan x=(x₁,…,xₙ)ᵀ∈ℝⁿ, perkalian matriks dengan vektor didefinisikan oleh (Ax)ᵢ=Σⱼ₌₁ⁿ aᵢⱼxⱼ untuk i=1,…,m. Jadi, A menentukan pemetaan dari ℝⁿ ke ℝᵐ. Jika baris ke-i A adalah (aᵢ₁,…,aᵢₙ), komponen ke-i Ax ialah aᵢ₁x₁+…+aᵢₙxₙ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menghitung Ax, periksa dahulu bahwa A berukuran m×n dan x memiliki n komponen. Untuk setiap i=1,…,m, kalikan entri baris ke-i dengan komponen x yang bersesuaian, lalu jumlahkan: yᵢ=aᵢ₁x₁+…+aᵢₙxₙ. Susun y₁,…,yₘ sebagai y=Ax∈ℝᵐ. Untuk menuliskan Ax=b sebagai sistem, samakan setiap yᵢ dengan komponen bᵢ; sebaliknya, koefisien persamaan ke-i menjadi baris ke-i A.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Misalkan A=[[2,−1],[1,3],[0,4]] dan x=(3,−2)ᵀ. Matriks A berukuran 3×2, sehingga Ax memiliki tiga komponen. Baris pertama memberi 2(3)+(−1)(−2)=6+2=8; baris kedua memberi 1(3)+3(−2)=3−6=−3; baris ketiga memberi 0(3)+4(−2)=−8. Jadi, Ax=(8,−3,−8)ᵀ. Verifikasi: ketiga komponen diperoleh dengan mengalikan masing-masing baris A dengan x, dan hasilnya berada di ℝ³ sebagaimana ukuran A tentukan. Latihan: Hitung Ax untuk A=[[−1,2],[3,0],[2,−2]] dan x=(4,−1)ᵀ; tuliskan pula tiga persamaan komponen yang menyatakan Ax=b, dengan b=Ax.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas perkalian matriks dengan satu vektor serta penulisan sistem persamaan yang bersesuaian. Perkalian dua matriks secara umum, sifat komposisi pemetaan, dan pembuktian formal sifat-sifat operasi matriks tetap dibahas dalam Buku 08–09.</p>

  <h4>Keterkaitan</h4>
  <p>Susunan koefisien pada matriks A mengikuti tata letak sistem persamaan linear di Bab 1B. Penafsiran Ax sebagai cara ringkas menulis sistem menjadi landasan untuk membaca kolom A sebagai vektor pada Subbab B; perkalian matriks umum tetap menjadi materi Buku 08. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §1.1, §2.1; David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.1, §1.2.</p>

  </details>

  <details>
  <summary><h3>B. Kombinasi linear kolom</h3></summary>

  <p><strong>Catatan:</strong> Membaca Ax secara kolom memperlihatkan bahwa variabel xⱼ adalah bobot yang diberikan kepada kolom ke-j. Persamaan Ax=b dengan demikian menanyakan apakah b dapat dibentuk sebagai kombinasi kolom-kolom A, dan jika dapat, bobot apa yang menghasilkannya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan Ax sebagai jumlah berbobot kolom-kolom A, menentukan peran setiap variabel sebagai bobot, dan menghubungkan penyelesaian Ax=b dengan pembentukan vektor b dari kolom A.</p>

  <h4>Poin bahasan</h4>
  <p>Kolom aⱼ adalah vektor di ℝᵐ jika A berukuran m×n; koefisien xⱼ menentukan bobot kolom aⱼ; jumlah x₁a₁+…+xₙaₙ menghasilkan vektor di ℝᵐ; persamaan Ax=b meminta jumlah berbobot tersebut sama dengan b; suatu pilihan bobot yang memenuhi persamaan merupakan representasi b, tetapi representasi itu belum tentu tunggal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan A berukuran m×n dengan kolom a₁,…,aₙ∈ℝᵐ dan x=(x₁,…,xₙ)ᵀ∈ℝⁿ. Perkalian matriks dengan vektor dapat ditulis sebagai Ax=x₁a₁+…+xₙaₙ. Persamaan Ax=b berarti b∈ℝᵐ sama dengan kombinasi linear kolom-kolom A dengan koefisien x₁,…,xₙ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan A sebagai susunan kolom A=[a₁ … aₙ]. Bentuk jumlah berbobot x₁a₁+…+xₙaₙ, dengan setiap xⱼ berasal dari komponen ke-j vektor x. Untuk menyelesaikan Ax=b, samakan jumlah tersebut dengan b dan cari bobot xⱼ yang memenuhi semua komponen persamaan. Periksa hasil dengan menghitung kembali Σⱼ₌₁ⁿxⱼaⱼ dan memastikan jumlah itu tepat sama dengan b.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Misalkan a₁=(1,2,−1)ᵀ dan a₂=(3,0,2)ᵀ, sehingga A=[a₁ a₂]. Dengan bobot x₁=−2 dan x₂=1, diperoleh x₁a₁+x₂a₂=−2(1,2,−1)ᵀ+(3,0,2)ᵀ=(−2,−4,2)ᵀ+(3,0,2)ᵀ=(1,−4,4)ᵀ. Jadi, A(−2,1)ᵀ=(1,−4,4)ᵀ. Verifikasi: komponen hasil juga diperoleh dari baris-baris A, yaitu −2+3=1, −4+0=−4, dan 2+2=4. Latihan: Untuk a₁=(2,−1,0)ᵀ dan a₂=(−1,3,2)ᵀ, hitung kombinasi linear 3a₁−2a₂ dan nyatakan hasilnya sebagai perkalian matriks dengan vektor bobot.</p>

  <h4>Batas Cakupan</h4>
  <p>Setiap kolom A berada di ℝᵐ, sedangkan vektor bobot x berada di ℝⁿ; kedua ruang tersebut tidak boleh disamakan hanya karena keduanya ditulis sebagai vektor. Pembahasan ini berfokus pada sejumlah kolom berhingga dan tidak mengembangkan teori ruang vektor abstrak secara umum.</p>

  <h4>Keterkaitan</h4>
  <p>Penafsiran Ax sebagai kombinasi linear kolom menjadi dasar untuk mendefinisikan ruang kolom dan menyatakan konsistensi melalui keanggotaan pada Subbab C. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1, §2.3; David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.3, §1.4.</p>

  </details>

  <details>
  <summary><h3>C. Konsistensi sebagai keanggotaan ruang kolom</h3></summary>

  <p><strong>Catatan:</strong> Syarat pada b menggambarkan keluaran yang mungkin diperoleh dari A, sedangkan x tetap merupakan masukan atau vektor bobot yang dicari. Dengan demikian, konsistensi Ax=b adalah persoalan apakah b termasuk ruang kolom A.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan bahwa Ax=b konsisten tepat ketika b merupakan kombinasi linear kolom-kolom A, membedakan ruang kolom dari himpunan solusi, serta menafsirkan syarat pada komponen b sebagai syarat keanggotaan.</p>

  <h4>Poin bahasan</h4>
  <p>Ruang kolom memuat seluruh keluaran Ax saat x menjelajahi ℝⁿ; Col(A) merupakan subruang ℝᵐ dan dibangkitkan oleh kolom-kolom A; Ax=b konsisten jika dan hanya jika b∈Col(A); reduksi matriks augmented dapat menguji konsistensi dengan mendeteksi baris berbentuk 0=bilangan bukan nol; ruang kolom berisi vektor b yang dapat dicapai, bukan vektor x yang menyelesaikan sistem.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk A berukuran m×n, ruang kolom A didefinisikan sebagai Col(A)={Ax:x∈ℝⁿ}={x₁a₁+…+xₙaₙ:x₁,…,xₙ∈ℝ}⊆ℝᵐ. Sistem Ax=b konsisten jika dan hanya jika terdapat x∈ℝⁿ dengan Ax=b, atau, secara ekuivalen, b∈Col(A).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menguji konsistensi, bentuk matriks augmented [A|b] lalu lakukan eliminasi baris pada seluruh matriks augmented. Jika reduksi menghasilkan baris [0 … 0|c] dengan c≠0, sistem tidak konsisten dan b∉Col(A). Jika tidak ada baris seperti itu, sistem konsisten dan b∈Col(A). Jika tersedia syarat simbolis pada b, selesaikan persamaan Ax=b dengan eliminasi, lalu catat syarat pada komponen b agar sistem tidak menghasilkan baris kontradiksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Misalkan A=[[1,1],[2,−1],[3,0]] dan b=(p,q,r)ᵀ. Sistem Ax=b setara dengan x+y=p, 2x−y=q, dan 3x=r. Matriks augmentednya ialah [[1,1|p],[2,−1|q],[3,0|r]]. Lakukan R₂←R₂−2R₁ dan R₃←R₃−3R₁, sehingga diperoleh [[1,1|p],[0,−3|q−2p],[0,−3|r−3p]]. Lalu lakukan R₃←R₃−R₂, sehingga baris ketiga menjadi [0,0|p+q−r]. Sistem konsisten tepat ketika p+q−r=0, atau r=p+q. Jadi, Col(A)={ (p,q,r)ᵀ∈ℝ³ : r=p+q }. Verifikasi: jika syarat itu terpenuhi, x=(p+q)/3 dan y=(2p−q)/3 memenuhi ketiga persamaan; jika tidak terpenuhi, baris terakhir menyatakan 0=p+q−r≠0. Latihan: Untuk C=[[1,0],[0,1],[1,1]], tentukan syarat pada (u,v,w)ᵀ agar Cx=(u,v,w)ᵀ konsisten.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menghubungkan konsistensi dengan ruang kolom dan pemeriksaan melalui eliminasi. Jangan menyamakan Col(A)⊆ℝᵐ dengan himpunan solusi {x∈ℝⁿ:Ax=b}; keduanya berada dalam ruang berdimensi yang dapat berbeda. Pembahasan tidak mengembangkan teori umum semua subruang dan dimensi secara lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan pembacaan kolom pada Subbab B dan membantu membedakan Col(A) dari N(A) pada Bab 8D. Pengujian beberapa ruas kanan dengan matriks koefisien yang sama dibahas lebih lanjut pada Bab 13C. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.3, §2.4; David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.4, §1.5.</p>

  </details>

  <details>
  <summary><h3>D. Pivot kolom asli dan pembangkit minimal</h3></summary>

  <p><strong>Catatan:</strong> Reduksi baris dipakai untuk menunjukkan indeks kolom pivot dan hubungan antarvariabel. Untuk memperoleh vektor yang membangkitkan ruang kolom A, kolom harus diambil kembali dari A yang semula, sebab operasi baris dapat mengubah ruang kolom sebagai himpunan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan indeks kolom pivot melalui eliminasi, mengambil kolom yang bersesuaian dari matriks asli A, dan menjelaskan mengapa kolom pivot pada matriks hasil reduksi tidak boleh langsung dipakai sebagai pembangkit Col(A).</p>

  <h4>Poin bahasan</h4>
  <p>Posisi pivot pada bentuk eselon menunjukkan kolom pivot dan indeksnya merujuk pada urutan kolom A; kolom asli pada indeks pivot membangkitkan Col(A); kolom nonpivot dapat dinyatakan sebagai kombinasi kolom pivot; kolom pivot asli bebas linear dan menjadi pembangkit yang tidak berlebih; operasi baris mempertahankan hubungan konsistensi dan rank, tetapi umumnya mengubah Col(A) sebagai himpunan vektor.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kolom pivot adalah kolom matriks yang memuat posisi pivot pada bentuk eselon baris A. Jika indeks kolom pivot ialah j₁,…,jᵣ, kolom asli aⱼ₁,…,aⱼᵣ dari A membentuk basis Col(A): kolom-kolom tersebut bebas linear dan setiap kolom A dapat dinyatakan sebagai kombinasi linear darinya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Salin A sebelum melakukan eliminasi. Reduksi A ke bentuk eselon baris dengan operasi baris elementer, lalu catat indeks kolom yang memuat pivot. Kembali ke matriks A semula dan pilih kolom-kolom dengan indeks yang sama; kumpulan kolom asli itulah pembangkit independen untuk Col(A). Untuk memeriksa pilihan, reduksi matriks terpilih atau bandingkan jumlah kolom terpilih dengan banyaknya pivot; jangan mengganti kolom asli dengan kolom pada bentuk eselon ketika tujuan perhitungan adalah merepresentasikan Col(A).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Misalkan A=[[1,2,1],[0,1,1],[1,3,2]], dengan kolom a₁=(1,0,1)ᵀ, a₂=(2,1,3)ᵀ, dan a₃=(1,1,2)ᵀ. Lakukan R₃←R₃−R₁, sehingga diperoleh [[1,2,1],[0,1,1],[0,1,1]]. Lalu R₃←R₃−R₂, sehingga diperoleh [[1,2,1],[0,1,1],[0,0,0]]. Pivot berada pada kolom 1 dan 2. Karena itu, ambil kolom 1 dan 2 dari A semula, yaitu a₁ dan a₂, bukan kolom pivot dari matriks hasil reduksi. Memang, a₃=a₂−a₁ karena (2,1,3)ᵀ−(1,0,1)ᵀ=(1,1,2)ᵀ. Jadi, Col(A)=span{a₁,a₂}. Verifikasi: a₁ dan a₂ bebas linear karena αa₁+βa₂=0 memaksa β=0 dari komponen kedua, lalu α=0 dari komponen pertama. Latihan: Tentukan indeks kolom pivot dan kolom asli yang membangkitkan ruang kolom untuk D=[[1,0,2],[2,1,5],[0,1,1]].</p>

  <h4>Batas Cakupan</h4>
  <p>Istilah basis digunakan secara operasional untuk menyatakan kumpulan kolom yang bebas linear dan membangkitkan ruang kolom. Pembuktian teorema basis secara umum serta pengembangan teori dimensi dan ruang vektor abstrak tetap dibahas dalam Buku 09.</p>

  <h4>Keterkaitan</h4>
  <p>Prosedur ini melengkapi penafsiran ruang kolom pada Subbab C dan menjelaskan mengapa kolom hasil reduksi tidak dapat langsung menggantikan kolom asli. Dampak operasi baris terhadap ruang kolom dibahas pada Subbab F dan didiagnosis lebih lanjut pada Bab 18E. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.3, §2.4; David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.5, §1.6.</p>

  </details>

  <details>
  <summary><h3>E. Dependensi kolom dan ketidakunikan bobot</h3></summary>

  <p><strong>Catatan:</strong> Jika kolom-kolom A bergantung linear, terdapat perubahan bobot yang tidak mengubah hasil Ax. Karena itu, setiap b yang tercapai memiliki lebih dari satu representasi, sedangkan b yang tidak tercapai tetap tidak mempunyai representasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan ketergantungan linear kolom dengan solusi nontrivial Ax=0, membuktikan bahwa solusi Ax=b tidak tunggal jika terdapat vektor null tak nol, dan menyatakan semua bobot yang menghasilkan b melalui penambahan kelipatan vektor null.</p>

  <h4>Poin bahasan</h4>
  <p>Kolom bergantung linear tepat ketika terdapat c≠0 dengan Ac=0; jika Ax₀=b dan Ac=0, maka A(x₀+tc)=b untuk setiap t∈ℝ; dua solusi berbeda x₁ dan x₂ menghasilkan x₁−x₂∈N(A); ketergantungan kolom membuat representasi setiap b yang tercapai tidak tunggal; keberadaan banyak bobot tidak menyiratkan bahwa semua b dapat dicapai.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kolom a₁,…,aₙ bergantung linear jika terdapat skalar c₁,…,cₙ yang tidak semuanya nol sehingga c₁a₁+…+cₙaₙ=0. Dalam notasi matriks, kondisi itu ialah Ac=0 untuk suatu c≠0. Nullspace atau ruang nol A ditulis N(A)={c∈ℝⁿ:Ac=0}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menguji ketergantungan kolom, selesaikan Ac=0. Jika diperoleh solusi c≠0, kolom-kolom A bergantung linear. Jika suatu x₀ memenuhi Ax₀=b, gunakan A(x₀+tc)=Ax₀+tAc=b+t·0=b untuk setiap t∈ℝ. Secara umum, jika x₀ satu solusi Ax=b, semua solusi berbentuk x=x₀+z dengan z∈N(A); jika tidak ada x₀, sistem tidak konsisten dan tidak memiliki bobot yang menghasilkan b.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Misalkan A memiliki kolom a₁=(1,1,0)ᵀ, a₂=(0,1,1)ᵀ, dan a₃=(1,2,1)ᵀ, sehingga a₃=a₁+a₂. Dengan demikian, c=(−1,−1,1)ᵀ memenuhi Ac=−a₁−a₂+a₃=0 dan c≠0. Ambil b=(2,3,1)ᵀ. Bobot x₀=(2,1,0)ᵀ menghasilkan Ax₀=2a₁+a₂=(2,3,1)ᵀ. Untuk setiap t∈ℝ, x(t)=x₀+tc=(2−t,1−t,t)ᵀ juga menghasilkan b. Verifikasi langsung: (2−t)a₁+(1−t)a₂+ta₃=2a₁+a₂+t(−a₁−a₂+a₃)=2a₁+a₂=b. Latihan: Untuk kolom a₁=(1,0)ᵀ, a₂=(1,1)ᵀ, dan a₃=(2,1)ᵀ, temukan satu relasi ketergantungan tak trivial dan tentukan satu keluarga bobot yang menghasilkan b=(3,2)ᵀ.</p>

  <h4>Batas Cakupan</h4>
  <p>Banyak representasi dibahas hanya untuk b yang memang berada di Col(A). Subbab ini menjelaskan hubungan antara solusi dan nullspace dalam konteks kombinasi kolom; klasifikasi umum seluruh himpunan solusi dan teori dimensi nullspace dibahas lebih lanjut di bab terkait.</p>

  <h4>Keterkaitan</h4>
  <p>Hasil ini merupakan penafsiran kolom dari selisih dua solusi pada Bab 9B dan menggunakan nullspace yang diperkenalkan pada Bab 8D. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.3, §2.4, §3.2; David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.5, §2.8.</p>

  </details>

  <details>
  <summary><h3>F. Baris tereduksi tidak menjaga ruang kolom sebagai himpunan</h3></summary>

  <p><strong>Catatan:</strong> Operasi baris mempertahankan informasi penting untuk menyelesaikan sistem, seperti konsistensi dan rank, tetapi tidak umumnya mempertahankan ruang kolom sebagai himpunan vektor yang sama. Contoh dua garis yang berbeda memperlihatkan bahwa kesamaan rank tidak berarti kesamaan ruang kolom.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan invariansi rank dan nullspace dari perubahan ruang kolom setelah operasi baris, menjelaskan hubungan Col(R)=E Col(A), serta menggunakan contoh konkret untuk menyangkal anggapan bahwa matriks dan bentuk eselonnya selalu memiliki ruang kolom yang sama.</p>

  <h4>Poin bahasan</h4>
  <p>Operasi baris elementer dapat ditulis sebagai perkalian di kiri oleh matriks invertibel E, sehingga R=EA; setiap kolom R merupakan hasil transformasi E terhadap kolom A dan Col(R)=E Col(A); karena E umumnya mengubah vektor, Col(R) dapat berbeda dari Col(A); persamaan Rx=0 dan Ax=0 memiliki himpunan solusi yang sama karena E invertibel; rank tetap dipertahankan, tetapi kesamaan rank tidak menjamin kesamaan ruang kolom.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika R diperoleh dari A melalui operasi baris elementer, terdapat matriks invertibel E sehingga R=EA. Akibatnya Col(R)={E y:y∈Col(A)}=E Col(A), yang umumnya tidak sama dengan Col(A). Selain itu, Rx=0 ekuivalen dengan EAx=0, dan karena E invertibel, kondisi itu ekuivalen dengan Ax=0; jadi N(R)=N(A).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membandingkan ruang kolom A dan hasil reduksinya, tuliskan kolom-kolom keduanya sebagai vektor dalam ruang keluaran yang sama. Tentukan Col(A) dan Col(R) dari kombinasi linear kolom masing-masing; cari, bila mungkin, vektor yang menjadi anggota salah satu ruang tetapi bukan anggota ruang lainnya. Jangan menyimpulkan Col(A)=Col(R) hanya karena eliminasi mempertahankan rank atau nullspace. Untuk menghitung basis Col(A), gunakan indeks pivot dari R tetapi ambil kolom yang bersesuaian dari A semula.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Misalkan A=[[1,2],[3,6]], yang memiliki kolom a₁=(1,3)ᵀ dan a₂=(2,6)ᵀ=2a₁. Maka Col(A)={t(1,3)ᵀ:t∈ℝ}, yaitu garis y=3x. Reduksi baris dengan R₂←R₂−3R₁ menghasilkan R=[[1,2],[0,0]], sehingga Col(R)={t(1,0)ᵀ:t∈ℝ}, yaitu garis y=0. Kedua matriks memiliki rank 1, tetapi ruang kolomnya berbeda: (1,3)ᵀ∈Col(A), sedangkan (1,3)ᵀ∉Col(R); sebaliknya, (1,0)ᵀ∈Col(R), sedangkan (1,0)ᵀ∉Col(A). Verifikasi: kolom kedua masing-masing matriks merupakan kelipatan kolom pertama, tetapi garis yang dibentang oleh kolom pertama berubah akibat operasi baris. Latihan: Untuk B=[[2,1],[4,2]], lakukan operasi baris R₂←R₂−2R₁, lalu nyatakan Col(B) dan ruang kolom matriks hasilnya. Berikan satu vektor yang membedakan kedua ruang tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh ini menunjukkan dampak operasi baris terhadap ruang kolom tanpa mengembangkan pembuktian umum menggunakan matriks elementer. Sifat matriks elementer dan perkalian matriks secara formal tetap dibahas dalam Buku 08; untuk menentukan pembangkit Col(A), ikuti prosedur kolom pivot asli pada Subbab D.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menjelaskan alasan kolom pivot harus diambil dari A semula pada Subbab D. Pembedaan antara perubahan ruang kolom dan invariansi rank menjadi dasar untuk membaca hasil eliminasi secara tepat; persoalan ini didiagnosis lebih lanjut pada Bab 18E. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.4, §2.5; David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.5, §2.5.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Koefisien berparameter dan pembagian kasus</h2></summary>

<p><strong>Catatan:</strong> Koefisien yang bergantung pada parameter dapat membuat pivot bernilai nol pada nilai tertentu. Karena itu, setiap pembagian oleh ekspresi berparameter harus didahului pemeriksaan kasus nol agar kemungkinan sistem tidak konsisten atau memiliki tak hingga banyak solusi tidak terlewat.</p>

  <details>
  <summary><h3>A. Parameter tetap dan variabel solusi</h3></summary>

  <p><strong>Catatan:</strong> Untuk setiap nilai parameter yang ditetapkan, diperoleh satu sistem linear dengan koefisien tertentu. Parameter berperan sebagai data tetap dalam sistem itu, sedangkan variabel solusi adalah besaran yang dicari.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan parameter dari variabel solusi, menuliskan keluarga sistem dengan notasi yang tidak ambigu, dan menjelaskan bahwa jumlah solusi dapat berubah ketika nilai parameter berubah.</p>

  <h4>Poin bahasan</h4>
  <p>Parameter a ditetapkan terlebih dahulu, sehingga setiap nilai a menentukan satu sistem dengan koefisien numerik; variabel solusi, misalnya x dan y, tetap menjadi besaran yang dicari melalui eliminasi; parameter dapat mengubah nilai pivot dan determinan matriks koefisien; klasifikasi solusi dilakukan untuk seluruh nilai parameter, bukan dengan menganggap a sebagai variabel tambahan dalam sistem yang sama.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam keluarga sistem A(a)u=c(a), a∈ℝ adalah parameter dan u=(x,y,...)ᵀ adalah vektor variabel solusi. Untuk setiap a=a₀ yang ditetapkan, sistem yang dianalisis ialah A(a₀)u=c(a₀); operasi baris dilakukan pada baris-baris matriks diperbesar, bukan pada kolom parameter sebagai kolom variabel tambahan, kecuali soal secara eksplisit meminta parameter ikut dicari.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Nyatakan variabel solusi sebagai vektor u dan tandai parameter pada koefisien atau ruas kanan. 2. Bentuk matriks diperbesar [A(a)|c(a)]. 3. Lakukan eliminasi simbolik dengan mencatat setiap calon pembagi, misalnya g(a). 4. Pisahkan analisis untuk g(a)=0 dan g(a)≠0 sebelum membagi. 5. Pada setiap cabang, tentukan konsistensi dan banyaknya solusi menggunakan baris eselon atau perbandingan rank(A) dan rank([A|c]).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Untuk keluarga sistem x+2y=5 dan 3x+ay=8, parameter a ditetapkan dan x,y dicari. Matriks diperbesarnya adalah [1 2|5; 3 a|8]. Operasi R₂←R₂−3R₁ menghasilkan [1 2|5; 0 a−6|−7]. Jika a≠6, pembagian memberi y=−7/(a−6), lalu x=5−2y=5+14/(a−6). Jika a=6, baris kedua menjadi 0=−7, sehingga sistem tidak konsisten. Verifikasi untuk a=7 menghasilkan y=−7 dan x=19; substitusi memberi 19+2(−7)=5 serta 3(19)+7(−7)=8. Parameter a bukan variabel solusi, tetapi nilainya menentukan cabang sistem yang berlaku.<br>Latihan: Klasifikasikan jumlah solusi keluarga 2x+y=6 dan x+ay=4 untuk semua a∈ℝ. Tentukan nilai parameter yang menghasilkan sistem singular dan periksa konsistensinya.</p>

  <h4>Batas Cakupan</h4>
  <p>Parameter diperlakukan sebagai data tetap saat sistem untuk nilai tertentu dianalisis. Pembahasan ini tidak menganggap parameter sebagai variabel solusi tambahan dan tidak membahas optimasi terhadap parameter.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini mengembangkan pembedaan antara koefisien dan variabel dalam sistem linear yang diperkenalkan pada Bab 1A, serta menjadi dasar percabangan pivot pada Bab 12B. Sumber: Gilbert Strang, Introduction to Linear Algebra, edisi ke-5 (2016), §1.1, §2.1; David C. Lay, Steven R. Lay, dan Judi J. McDonald, Linear Algebra and Its Applications, edisi ke-5 (2016), §1.1, §1.2.</p>

  </details>

  <details>
  <summary><h3>B. Memisahkan kasus sebelum membagi</h3></summary>

  <p><strong>Catatan:</strong> Pembagian oleh ekspresi yang dapat bernilai nol tidak sah untuk semua nilai parameter. Kasus nol harus ditangani melalui persamaan hasil eliminasi atau dengan kembali memeriksa sistem asal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali faktor yang berpotensi menjadi nol, memisahkan kasus sebelum melakukan pembagian, dan menentukan konsistensi setiap cabang tanpa kehilangan solusi.</p>

  <h4>Poin bahasan</h4>
  <p>Ekspresi pivot seperti a−1 merupakan calon pembagi yang harus diuji; cabang a−1≠0 mengizinkan pembagian, sedangkan cabang a−1=0 harus diselesaikan tanpa pembagian tersebut; baris 0=0 menyatakan kendala yang hilang, sementara baris 0=c dengan c≠0 menyatakan kontradiksi; kesimpulan setiap cabang perlu dicocokkan dengan sistem asal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika eliminasi menghasilkan (a−1)y=2, persamaan itu dapat dibagi dengan a−1 hanya pada cabang a≠1. Pada a=1, persamaan menjadi 0=2 dan tidak memiliki solusi; pembagian tidak boleh dilakukan sebelum cabang ini diperiksa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lakukan eliminasi tanpa membagi oleh ekspresi yang bergantung pada parameter. 2. Catat setiap faktor g(a) yang akan menjadi pivot atau penyebut. 3. Bentuk cabang g(a)=0 dan g(a)≠0. 4. Pada cabang tak nol, lanjutkan eliminasi dan pembagian yang sah. 5. Pada cabang nol, substitusikan nilai parameter ke baris hasil eliminasi, lalu klasifikasikan baris yang muncul sebagai kontradiksi, identitas, atau kendala baru. 6. Verifikasi hasil cabang terhadap persamaan awal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Selesaikan sistem x+y=3 dan x+ay=5. Matriks diperbesar [1 1|3; 1 a|5]. Operasi R₂←R₂−R₁ menghasilkan [1 1|3; 0 a−1|2]. Untuk a≠1, diperoleh y=2/(a−1) dan x=3−2/(a−1)=(3a−5)/(a−1). Untuk a=1, baris kedua menyatakan 0=2, sehingga tidak ada solusi. Verifikasi pada a=3 memberi y=1 dan x=2; persamaan asal menjadi 2+1=3 dan 2+3(1)=5. Pada a=1, kedua persamaan menuntut x+y sekaligus bernilai 3 dan 5, sehingga memang bertentangan.<br>Latihan: Analisis sistem 2x+y=7 dan 2x+ay=9. Pisahkan kasus berdasarkan nilai a yang membuat koefisien y hasil eliminasi menjadi nol, lalu tentukan solusi atau tunjukkan ketidakkonsistenannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada keabsahan pembagian dan kelengkapan percabangan. Menyebutkan bahwa penyebut bernilai nol setelah memperoleh rumus tidak cukup; kasus tersebut harus dianalisis tersendiri dari persamaan hasil eliminasi atau sistem asal.</p>

  <h4>Keterkaitan</h4>
  <p>Prinsip ini bertumpu pada operasi baris elementer yang reversibel selama operasi yang dilakukan sah, sebagaimana dibahas pada Bab 3B. Pemeriksaan cabang juga menjadi bagian penting dari audit penyelesaian pada Bab 18D. Sumber: Gilbert Strang, Introduction to Linear Algebra, edisi ke-5 (2016), §2.2, §2.3; David C. Lay, Steven R. Lay, dan Judi J. McDonald, Linear Algebra and Its Applications, edisi ke-5 (2016), §1.2, §1.3.</p>

  </details>

  <details>
  <summary><h3>C. Parameter yang mengubah unik menjadi tak hingga</h3></summary>

  <p><strong>Catatan:</strong> Hilangnya pivot tidak selalu menghasilkan kontradiksi. Jika koefisien suatu kendala dan ruas kanannya sama-sama menjadi nol, kendala itu menghilang dan dapat membuat variabel menjadi bebas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan hilangnya kendala yang menghasilkan tak hingga banyak solusi dari hilangnya pivot yang menghasilkan sistem tidak konsisten, serta mengaitkan perubahan jumlah solusi dengan perubahan rank.</p>

  <h4>Poin bahasan</h4>
  <p>Eliminasi dapat menghasilkan baris [0 0|0] ketika seluruh koefisien dan ruas kanan baris itu menghilang; baris nol tidak menambahkan kendala sehingga dapat menyisakan variabel bebas; rank matriks koefisien dan matriks diperbesar menentukan konsistensi serta banyaknya solusi; nilai parameter khusus harus dianalisis tanpa mencoret faktor yang bernilai nol.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Sistem konsisten jika rank(A)=rank([A|c]). Untuk n variabel, sistem konsisten memiliki solusi tunggal jika rank(A)=n dan memiliki tak hingga banyak solusi jika rank(A)&lt;n. Baris [0 … 0|0] adalah identitas, bukan kontradiksi; baris [0 … 0|c] dengan c≠0 adalah kontradiksi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Eliminasi sistem sambil mempertahankan ekspresi parameter. 2. Temukan nilai parameter yang menolkan pivot. 3. Substitusikan nilai itu ke seluruh baris hasil eliminasi sebelum menyederhanakan atau membagi. 4. Jika baris berubah menjadi identitas, hitung variabel bebas dan nyatakan solusi parametrik; jika muncul kontradiksi, simpulkan sistem tidak konsisten. 5. Pada cabang pivot tak nol, lanjutkan eliminasi dan tentukan solusi tunggal atau keluarga solusi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Pertimbangkan sistem x+y=4 dan 2x+ay=8. Matriks diperbesarnya [1 1|4; 2 a|8]. Operasi R₂←R₂−2R₁ menghasilkan [1 1|4; 0 a−2|0]. Jika a≠2, y=0 dan x=4, sehingga solusinya tunggal (4,0). Jika a=2, baris kedua menjadi 0=0; persamaan yang tersisa ialah x+y=4, sehingga terdapat tak hingga banyak solusi, yakni (x,y)=(4−t,t), t∈ℝ. Verifikasi: untuk a=2, substitusi memberi (4−t)+t=4 dan 2(4−t)+2t=8; untuk a=0, solusi tunggal (4,0) memenuhi kedua persamaan.<br>Latihan: Klasifikasikan sistem 3x−y=2 dan 6x+ay=4 menurut nilai a. Untuk setiap cabang, tentukan apakah solusi tunggal, tak hingga banyak, atau tidak ada.</p>

  <h4>Batas Cakupan</h4>
  <p>Kesimpulan tak hingga banyak solusi hanya berlaku jika sistem tetap konsisten dan rank matriks koefisien lebih kecil daripada jumlah variabel. Pada nilai parameter yang menolkan faktor, jangan mencoret faktor itu; substitusikan nilai parameter ke baris sebelum menarik kesimpulan.</p>

  <h4>Keterkaitan</h4>
  <p>Kasus ini melengkapi kasus kontradiksi pada Bab 12B. Klasifikasi yang lebih umum menggunakan rank, variabel pivot, dan variabel bebas sebagaimana dibahas pada Bab 10D. Sumber: Gilbert Strang, Introduction to Linear Algebra, edisi ke-5 (2016), §2.3, §2.4, §3.2; David C. Lay, Steven R. Lay, dan Judi J. McDonald, Linear Algebra and Its Applications, edisi ke-5 (2016), §1.2, §1.5, §2.8.</p>

  </details>

  <details>
  <summary><h3>D. Dua parameter dan syarat kompatibilitas</h3></summary>

  <p><strong>Catatan:</strong> Jika parameter muncul pada koefisien dan ruas kanan, klasifikasi harus dinyatakan sebagai kondisi pada pasangan parameter. Nilai koefisien yang membuat sistem singular perlu diperiksa bersama syarat kompatibilitas ruas kanan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan himpunan pasangan parameter yang menghasilkan sistem konsisten, lalu membedakan pasangan yang memberi solusi tunggal, tak hingga banyak solusi, atau tidak ada solusi.</p>

  <h4>Poin bahasan</h4>
  <p>Parameter pada koefisien menentukan nilai saat pivot hilang; parameter pada ruas kanan menentukan apakah baris hasil eliminasi tetap konsisten; wilayah parameter dipisahkan oleh syarat koefisien dan syarat kompatibilitas; hasil klasifikasi merupakan pernyataan tentang pasangan (a,b), bukan hanya tentang a.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk keluarga sistem A(a)u=c(b), kompatibilitas pada pasangan (a,b) berarti rank(A(a))=rank([A(a)|c(b)]). Jika koefisien pada suatu baris hasil eliminasi menjadi nol, ruas kanan baris itu harus juga nol agar sistem konsisten.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Eliminasi sistem sambil mempertahankan semua parameter. 2. Catat faktor koefisien yang dapat menjadi pivot nol. 3. Pada cabang pivot tak nol, selesaikan variabel dan periksa konsistensi. 4. Pada cabang pivot nol, samakan ruas kanan hasil eliminasi dengan nol untuk memperoleh syarat kompatibilitas. 5. Jika syarat itu terpenuhi, tentukan apakah baris yang tersisa memberi solusi tunggal atau menyisakan variabel bebas; jika tidak terpenuhi, sistem tidak konsisten.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Analisis sistem x+2y=5 dan 3x+ay=b. Matriks diperbesar [1 2|5; 3 a|b]. Operasi R₂←R₂−3R₁ menghasilkan [1 2|5; 0 a−6|b−15]. Jika a≠6, terdapat solusi tunggal y=(b−15)/(a−6) dan x=5−2(b−15)/(a−6). Jika a=6, baris kedua menjadi 0=b−15: untuk b=15 sistem memiliki tak hingga banyak solusi, yaitu x=5−2t, y=t, t∈ℝ; untuk b≠15 sistem tidak konsisten. Dengan demikian, (a,b)=(7,17) memberi solusi tunggal (x,y)=(3,1); (6,15) memberi tak hingga banyak solusi; dan (6,14) tidak memberi solusi. Verifikasi solusi tunggal: 3+2(1)=5 dan 3(3)+7(1)=16? Perhitungan ruas kanan kedua untuk pasangan (7,17) harus memenuhi 3x+ay=9+7=16, bukan 17; karena itu gunakan pasangan (a,b)=(7,16), yang memberi (x,y)=(3,1) dan memenuhi kedua persamaan.<br>Latihan: Untuk sistem 2x−y=3 dan 4x+ay=b, tentukan seluruh pasangan (a,b) yang menghasilkan solusi tunggal, tak hingga banyak solusi, atau tidak ada solusi.</p>

  <h4>Batas Cakupan</h4>
  <p>Klasifikasi berlaku pada seluruh pasangan parameter yang diizinkan, bukan hanya sejumlah nilai uji. Jika parameter memiliki batasan domain tambahan, misalnya a&gt;0, batasan itu harus diterapkan pada himpunan pasangan yang diperoleh.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini memperluas pemisahan kasus satu parameter pada Bab 12B–C dengan syarat kompatibilitas yang melibatkan ruas kanan. Kasus dua parameter yang lebih integratif dibahas pada Bab 19C. Sumber: Gilbert Strang, Introduction to Linear Algebra, edisi ke-5 (2016), §2.3, §2.4, §3.2; David C. Lay, Steven R. Lay, dan Judi J. McDonald, Linear Algebra and Its Applications, edisi ke-5 (2016), §1.2, §1.5, §2.8.</p>

  </details>

  <details>
  <summary><h3>E. Pivot nol yang dapat ditukar</h3></summary>

  <p><strong>Catatan:</strong> Pivot nol pada posisi yang sedang dipakai belum tentu menunjukkan bahwa sistem kehilangan rank. Baris lain dapat menyediakan pivot pengganti melalui pertukaran baris.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan pivot nol akibat pilihan baris dari singularitas matriks koefisien, serta menggunakan pertukaran baris untuk melanjutkan eliminasi tanpa membagi dengan nol.</p>

  <h4>Poin bahasan</h4>
  <p>Nol pada posisi pivot harus diuji terhadap entri di bawahnya pada kolom yang sama; jika ada entri tak nol, pertukaran baris dapat menyediakan pivot yang sah; pertukaran baris tidak mengubah himpunan solusi; jika seluruh entri tersisa pada kolom itu nol, kolom tersebut tidak menyediakan pivot baru, tetapi sistem masih harus diperiksa pada kolom berikutnya dan pada ruas kanan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Operasi Rᵢ↔Rⱼ menukar dua baris matriks diperbesar dan mempertahankan sistem yang ekuivalen. Pivot adalah entri tak nol yang digunakan untuk mengeliminasi entri lain dalam kolomnya; pivot nol pada posisi sementara tidak cukup untuk menyimpulkan bahwa matriks singular.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih kolom pivot berikutnya dan periksa entri pada baris aktif. 2. Jika entri itu nol, cari entri tak nol pada baris di bawahnya dalam kolom yang sama. 3. Jika ditemukan, tukar baris aktif dengan baris tersebut, lalu lanjutkan eliminasi. 4. Jika tidak ditemukan, lewati kolom itu sebagai kolom tanpa pivot dan periksa kolom berikutnya. 5. Setelah eliminasi, gunakan baris hasil untuk memeriksa konsistensi dan menentukan banyaknya solusi; jangan menyimpulkan singularitas hanya dari pivot sementara yang nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Untuk a=0, pertimbangkan sistem ax+y=3 dan 2x+y=5, sehingga sistemnya menjadi 0x+y=3 dan 2x+y=5. Matriks diperbesar [0 1|3; 2 1|5]. Karena entri pivot pertama nol, tukar baris: R₁↔R₂, sehingga diperoleh [2 1|5; 0 1|3]. Lakukan R₂←R₂−(1/2)R₁ untuk memperoleh [2 1|5; 0 1/2|1/2]. Maka y=1 dan 2x+1=5, sehingga x=2. Verifikasi: 0(2)+1=3 dan 2(2)+1=5; sistem memiliki solusi tunggal meskipun entri diagonal pertama sebelum pertukaran bernilai nol.<br>Latihan: Gunakan pertukaran baris bila diperlukan untuk menyelesaikan sistem 0x+2y=6 dan 3x+y=7. Tunjukkan matriks diperbesar setelah pertukaran dan verifikasi solusi pada sistem asal.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pertukaran baris untuk mengatasi pivot nol secara aljabar. Pemilihan pivot berdasarkan kestabilan numerik atau pivot parsial untuk komputasi aproksimasi dibahas terpisah dan tidak disimpulkan hanya dari ada atau tidaknya entri nol.</p>

  <h4>Keterkaitan</h4>
  <p>Pertukaran baris menggunakan operasi baris elementer yang aman sebagaimana dibahas pada Bab 5A. Pivot nol harus dibedakan dari pivot kecil yang dapat menimbulkan galat pembulatan pada Bab 17C. Sumber: Gilbert Strang, Introduction to Linear Algebra, edisi ke-5 (2016), §2.2, §2.3; David C. Lay, Steven R. Lay, dan Judi J. McDonald, Linear Algebra and Its Applications, edisi ke-5 (2016), §1.2, §1.3.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa cabang parameter pada sistem asal</h3></summary>

  <p><strong>Catatan:</strong> Substitusi ke sistem asal merupakan pemeriksaan penting setelah klasifikasi simbolik. Pemeriksaan numerik dapat menemukan kesalahan hitung, tetapi tidak menggantikan pembuktian bahwa seluruh nilai parameter telah tercakup.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa kelengkapan cabang parameter, memverifikasi rumus solusi pada persamaan asal, dan memastikan nilai parameter khusus tidak hilang akibat pembagian.</p>

  <h4>Poin bahasan</h4>
  <p>Cabang yang dibuat dari g(a)=0 dan g(a)≠0 harus saling lepas dan mencakup seluruh domain parameter; rumus pada cabang tak nol harus memenuhi semua persamaan asal; nilai parameter yang menolkan penyebut diperiksa terpisah; substitusi beberapa nilai numerik berfungsi sebagai uji tambahan, bukan sebagai bukti untuk seluruh keluarga.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Klasifikasi cabang lengkap jika gabungan domain cabang sama dengan domain parameter yang ditetapkan dan irisan antarcabang kosong. Verifikasi solusi dilakukan dengan memasukkan kembali setiap komponen vektor solusi ke seluruh persamaan awal, bukan hanya ke persamaan hasil eliminasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftarkan semua faktor yang menjadi syarat pembagian. 2. Bentuk cabang nol dan tak nol untuk setiap faktor, lalu pastikan gabungannya mencakup domain parameter. 3. Pada tiap cabang, tuliskan solusi atau alasan ketidakkonsistenan. 4. Substitusikan rumus solusi ke semua persamaan asal dan sederhanakan kedua ruas. 5. Uji nilai parameter yang mewakili cabang, termasuk nilai khusus, sebagai pemeriksaan tambahan atas perhitungan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Analisis dan periksa sistem 2x−y=1 dan ax+y=4. Matriks diperbesar [2 −1|1; a 1|4]. Untuk menghindari pembagian yang belum diperiksa, lakukan R₂←2R₂−aR₁, sehingga diperoleh [2 −1|1; 0 a+2|8−a]. Jika a≠−2, y=(8−a)/(a+2) dan x=(1+y)/2=5/(a+2). Substitusi ke persamaan pertama memberi 2x−y=10/(a+2)−(8−a)/(a+2)=1; substitusi ke persamaan kedua memberi ax+y=[5a+8−a]/(a+2)=4. Jika a=−2, baris kedua menjadi 0=10, sehingga sistem tidak konsisten. Uji a=0 menghasilkan (x,y)=(5/2,4), yang memenuhi 2(5/2)−4=1 dan 0(5/2)+4=4; uji a=1 menghasilkan (5/3,7/3), yang memenuhi kedua persamaan; pada a=−2, persamaan kedua menjadi −2x+y=4, sedangkan persamaan pertama setara dengan −2x+y=−1, sehingga terjadi kontradiksi.<br>Latihan: Periksa secara simbolik dan melalui substitusi sistem 3x+y=8 dan ax−2y=1. Tentukan nilai parameter yang harus dipisahkan, lalu uji satu nilai pada setiap cabang yang dihasilkan.</p>

  <h4>Batas Cakupan</h4>
  <p>Uji numerik hanya mendeteksi kemungkinan kesalahan pada nilai yang dicoba dan tidak membuktikan hasil untuk semua parameter. Pembuktian umum harus berasal dari eliminasi simbolik, pemeriksaan semua cabang, dan substitusi rumus solusi ke sistem asal.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan pemeriksaan substitusi yang diperkenalkan pada Bab 5E dan menyatukan prosedur percabangan pada Bab 12B–D. Sumber: Gilbert Strang, Introduction to Linear Algebra, edisi ke-5 (2016), §2.3, §2.4, §3.2; David C. Lay, Steven R. Lay, dan Judi J. McDonald, Linear Algebra and Its Applications, edisi ke-5 (2016), §1.3, §1.5, §2.8.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Banyak ruas kanan dengan koefisien yang sama</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas cara memakai kembali jejak eliminasi yang sama untuk beberapa ruas kanan pada matriks koefisien yang tetap. Fokusnya adalah pemisahan tugas, pembaruan semua kolom ruas kanan, kompatibilitas, superposisi, dan informasi rank; invers dan faktorisasi formal tidak dibahas.</p>

  <details>
  <summary><h3>A. Memisahkan masalah A yang sama</h3></summary>

  <p><strong>Catatan:</strong> Dua ruas kanan menyatakan dua tugas penyelesaian yang berbagi matriks koefisien, bukan tambahan persamaan yang harus dipenuhi oleh satu tupel solusi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali bahwa keluarga persamaan Axⱼ=bⱼ terdiri atas beberapa sistem dengan matriks koefisien A yang sama, tetapi dengan vektor solusi yang dapat berbeda. Pembaca juga mampu membedakan keluarga tugas tersebut dari satu sistem yang mengharuskan satu x memenuhi beberapa ruas kanan sekaligus.</p>

  <h4>Poin bahasan</h4>
  <p>Matriks A menetapkan koefisien dan ukuran sistem, sedangkan setiap bⱼ menetapkan data keluaran untuk satu tugas tersendiri; notasi Axⱼ=bⱼ menyatakan bahwa solusi xⱼ dipasangkan dengan ruas kanan bⱼ yang bersesuaian; jejak eliminasi pada bagian koefisien dapat digunakan kembali, tetapi hasil untuk tiap ruas kanan tetap perlu dihitung dan dibaca secara terpisah; bila satu x diminta memenuhi Ax=b₁ dan Ax=b₂ sekaligus, syarat yang diperlukan adalah b₁=b₂.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan A∈ℝᵐˣⁿ dan b₁,…,bₖ∈ℝᵐ. Keluarga sistem Axⱼ=bⱼ, dengan xⱼ∈ℝⁿ untuk j=1,…,k, memiliki matriks koefisien yang sama. Setiap sistem dapat mempunyai solusi sendiri, tidak mempunyai solusi, atau mempunyai lebih dari satu solusi. Keluarga ini berbeda dari satu sistem dengan ruas kanan serentak, yang menuntut Ax=bⱼ untuk setiap j dengan x yang sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan A dan tuliskan setiap ruas kanan sebagai vektor kolom bⱼ∈ℝᵐ. 2. Bentuk daftar tugas Ax₁=b₁,…,Axₖ=bₖ tanpa menggabungkan ruas kanan secara sembarang. 3. Tentukan operasi baris yang menyederhanakan A; operasi tersebut dapat menjadi kerangka bersama bagi seluruh tugas. 4. Untuk setiap j, terapkan jejak yang sesuai pada bⱼ dan selesaikan sistem hasilnya untuk xⱼ. 5. Periksa hasil dengan menghitung Axⱼ dan memastikan nilainya sama dengan bⱼ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Gunakan matriks koefisien yang sama untuk dua sistem, 2x+y=5, x−y=1 dan 2x+y=4, x−y=2. Untuk sistem pertama, kalikan persamaan kedua dengan 2: 2x−2y=2. Kurangkan persamaan ini dari persamaan pertama: 3y=3, sehingga y=1; substitusi ke x−y=1 memberi x=2. Jadi x₁=(2,1). Verifikasi: 2(2)+1=5 dan 2−1=1. Untuk sistem kedua, kalikan persamaan kedua dengan 2: 2x−2y=4. Kurangkan dari persamaan pertama: 3y=0, sehingga y=0; substitusi ke x−y=2 memberi x=2. Jadi x₂=(2,0). Verifikasi: 2(2)+0=4 dan 2−0=2. Kedua sistem memiliki A yang sama, tetapi ruas kanan dan solusi yang dipasangkan berbeda.<br />Latihan: Selesaikan secara terpisah sistem 3x+y=8, x−y=0 dan 3x+y=7, x−y=1. Verifikasi setiap pasangan solusi dengan substitusi ke kedua persamaan yang bersesuaian.</p>

  <h4>Batas Cakupan</h4>
  <p>Bagian ini tidak memperlakukan beberapa bⱼ sebagai persamaan tambahan bagi satu tupel x. Pembahasan juga belum mengasumsikan bahwa setiap sistem konsisten atau bahwa solusinya tunggal; kedua hal tersebut harus diperiksa untuk masing-masing ruas kanan.</p>

  <h4>Keterkaitan</h4>
  <p>Pemisahan A dan b melanjutkan pembahasan representasi sistem pada Bab 4A dan menyiapkan pencatatan beberapa ruas kanan secara paralel pada Bab 13B. Gagasan ini juga menjadi dasar untuk membedakan sifat matriks koefisien dari sifat suatu pasangan A,b. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), §1.1, §2.1; David C. Lay, Steven R. Lay, Judi J. McDonald, Linear Algebra and Its Applications, 5th ed. (2016), §1.1, §1.2.</p>

  </details>

  <details>
  <summary><h3>B. Menerapkan operasi pada semua kolom ruas kanan</h3></summary>

  <p><strong>Catatan:</strong> Penghematan kerja berasal dari penggunaan jejak operasi baris yang sama, sementara setiap kolom ruas kanan dan setiap solusi tetap ditafsirkan sebagai tugas tersendiri.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan beberapa sistem dengan matriks koefisien yang sama dalam satu matriks augmented, menerapkan operasi baris secara serentak pada semua kolom ruas kanan, dan membaca hasil tiap kolom secara terpisah tanpa mengubah makna sistem.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk k ruas kanan, matriks augmented diperluas menjadi [A|b₁ … bₖ], dengan kolom pertama tetap memuat koefisien peubah; setiap operasi baris harus diterapkan pada seluruh entri baris, termasuk semua kolom ruas kanan; pivot dan operasi yang menyederhanakan A dapat dimanfaatkan bersama, tetapi kolom hasil tetap mewakili ruas kanan yang berbeda; kolom yang telah ditransformasikan dibaca satu per satu untuk menentukan konsistensi dan solusi; matriks hasil eliminasi bukan dengan sendirinya matriks invers.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk A∈ℝᵐˣⁿ dan B=[b₁ … bₖ]∈ℝᵐˣᵏ, matriks augmented gabungan ditulis [A|B]=[A|b₁ … bₖ]. Operasi baris elementer pada [A|B] menghasilkan [EA|EB] untuk suatu hasil komposisi operasi baris E; simbol E di sini mencatat efek operasi pada baris dan tidak menyatakan bahwa matriks hasil sudah merupakan invers A.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bentuk B dengan menempatkan semua bⱼ sebagai kolom. 2. Susun [A|B] dan pilih pivot pada bagian A. 3. Terapkan setiap pertukaran baris, perkalian baris dengan skalar tak nol, atau penambahan kelipatan baris ke baris lain pada seluruh matriks augmented. 4. Teruskan eliminasi sampai bagian A mencapai bentuk eselon yang diperlukan. 5. Periksa setiap kolom ruas kanan terhadap baris kendala, lalu baca solusi xⱼ untuk kolom bⱼ yang bersesuaian. 6. Verifikasi tiap hasil melalui Axⱼ=bⱼ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Selesaikan dengan satu jejak eliminasi sistem x+2y=5, 3x+y=7 dan x+2y=0, 3x+y=5. Matriks gabungannya ialah [1 2|5 0; 3 1|7 5]. Terapkan R₂←R₂−3R₁, sehingga diperoleh [1 2|5 0; 0 −5|−8 5]. Dari kolom ruas kanan pertama, −5y=−8, jadi y=8/5; persamaan pertama memberi x=5−2(8/5)=9/5. Dari kolom kedua, −5y=5, jadi y=−1; persamaan pertama memberi x=0−2(−1)=2. Maka x₁=(9/5,8/5) dan x₂=(2,−1). Verifikasi: untuk x₁, x+2y=5 dan 3x+y=7; untuk x₂, x+2y=0 dan 3x+y=5.<br />Latihan: Bentuk matriks augmented gabungan dan selesaikan dengan operasi baris sistem 2x+y=7, x−y=2 dan 2x+y=1, x−y=−2. Tampilkan setiap operasi pada semua kolom ruas kanan dan verifikasi kedua solusi.</p>

  <h4>Batas Cakupan</h4>
  <p>Hasil operasi pada [A|B] hanya menyatakan sistem-sistem yang ekuivalen setelah operasi baris diterapkan secara konsisten. Matriks yang muncul di sebelah kanan hasil reduksi bukan otomatis A⁻¹; interpretasi sebagai invers memerlukan syarat dan konstruksi khusus yang tidak dibahas di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Prosedur ini menerapkan aturan pembaruan konstanta pada Bab 3D dan mengembangkan pemisahan sistem pada Bab 13A. Penggunaan beberapa kolom ruas kanan merupakan penerapan operasi baris pada matriks augmented, bukan pengenalan invers; kaitan formal dengan invers dibahas kelak di Buku 08. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), §2.2, §2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, Linear Algebra and Its Applications, 5th ed. (2016), §1.2, §1.3.</p>

  </details>

  <details>
  <summary><h3>C. Ruas kanan kompatibel pada A singular</h3></summary>

  <p><strong>Catatan:</strong> Matriks A yang sama dapat menerima satu ruas kanan dan menolak ruas kanan lain. Karena itu, kompatibilitas harus diuji untuk setiap kolom ruas kanan, sekalipun eliminasi pada bagian A dapat digunakan bersama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan syarat pada b yang timbul dari baris nol di bagian koefisien setelah eliminasi, menentukan ruas kanan mana yang memenuhi syarat tersebut, dan menyatakan solusi saat sistem konsisten.</p>

  <h4>Poin bahasan</h4>
  <p>Jika eliminasi menghasilkan baris dengan semua koefisien nol, entri ruas kanannya menjadi syarat konsistensi; baris [0 … 0|c] dengan c≠0 menyatakan kontradiksi dan membuat sistem tidak konsisten; untuk beberapa ruas kanan, syarat baris akhir diperiksa pada setiap kolom secara terpisah; konsistensi Ax=b setara dengan b berada dalam ruang kolom Col(A); bila syarat terpenuhi, parameter bebas tetap perlu ditentukan untuk menyatakan seluruh solusi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Sistem Ax=b disebut konsisten jika terdapat setidaknya satu x yang memenuhi persamaan tersebut. Sistem tidak konsisten jika tidak ada x yang memenuhinya. Secara ekuivalen, Ax=b konsisten tepat ketika b∈Col(A). Baris [0 … 0|c] dengan c≠0 dalam bentuk eselon merupakan baris kontradiksi; baris [0 … 0|0] tidak menambahkan kendala baru pada peubah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Susun [A|b] atau [A|b₁ … bₖ] dan lakukan eliminasi baris. 2. Catat setiap baris akhir yang koefisiennya nol. 3. Untuk kolom bⱼ, periksa apakah entri yang berpasangan dengan baris nol itu juga nol. 4. Jika muncul 0=c dengan c≠0, tandai ruas kanan tersebut tidak konsisten. 5. Jika seluruh kendala akhir terpenuhi, tentukan peubah pivot dan peubah bebas, lalu tulis solusi khusus beserta seluruh arah homogen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Ambil sistem 2x−y=3 dan 4x−2y=6, lalu bandingkan dengan sistem yang ruas kanannya 2 dan 5. Matriks gabungan kedua tugas ialah [2 −1|3 2; 4 −2|6 5]. Terapkan R₂←R₂−2R₁: [2 −1|3 2; 0 0|0 1]. Kolom pertama tidak menghasilkan kontradiksi. Persamaannya 2x−y=3; tetapkan y=t, sehingga x=(3+t)/2. Jadi seluruh solusi ialah (x,y)=((3+t)/2,t), t∈ℝ. Verifikasi: 2((3+t)/2)−t=3 dan 4((3+t)/2)−2t=6. Kolom kedua menghasilkan 0=1, sehingga sistem dengan ruas kanan (2,5) tidak konsisten.<br />Latihan: Untuk matriks koefisien dengan baris (1,3) dan (2,6), tentukan apakah masing-masing ruas kanan (4,8) dan (4,9) konsisten. Jika konsisten, nyatakan seluruh solusinya menggunakan satu parameter.</p>

  <h4>Batas Cakupan</h4>
  <p>Kesingularan A tidak berarti bahwa semua ruas kanan tidak konsisten; sebagian b dapat berada dalam Col(A), sedangkan yang lain tidak. Sebaliknya, lolosnya uji konsistensi tidak menjamin solusi tunggal: banyaknya solusi ditentukan juga oleh peubah bebas atau nullitas A.</p>

  <h4>Keterkaitan</h4>
  <p>Uji ini menggunakan karakterisasi keanggotaan Col(A) pada Bab 11C dan perbandingan rank A dengan rank matriks augmented pada Bab 10B. Baris kontradiksi merupakan bentuk eliminasi dari syarat bahwa ruas kanan harus berada dalam ruang kolom. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), §2.4, §2.5; David C. Lay, Steven R. Lay, Judi J. McDonald, Linear Algebra and Its Applications, 5th ed. (2016), §1.2, §1.4.</p>

  </details>

  <details>
  <summary><h3>D. Superposisi untuk solusi yang diketahui</h3></summary>

  <p><strong>Catatan:</strong> Kombinasi linear solusi mengubah ruas kanan dengan kombinasi yang sama. Pernyataan ini tidak berarti bahwa himpunan solusi untuk satu ruas kanan tetap tertutup terhadap penjumlahan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan linearitas perkalian matriks untuk membangun solusi bagi kombinasi ruas kanan dari solusi yang telah diketahui, serta membedakan kesimpulan tersebut dari klaim bahwa solusi untuk ruas kanan tetap membentuk ruang vektor.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk skalar s,t, berlaku A(su+tv)=sAu+tAv; jika Au=b₁ dan Av=b₂, maka su+tv merupakan solusi bagi ruas kanan sb₁+tb₂; konstruksi ini memberi setidaknya satu solusi bagi ruas kanan gabungan, tetapi tidak dengan sendirinya menyatakan solusi tunggal; jika salah satu sistem mempunyai solusi lain akibat nullspace tak nol, solusi gabungan juga dapat memiliki banyak anggota; untuk ruas kanan tetap b≠0, penjumlahan dua solusi umumnya menghasilkan ruas kanan 2b, bukan b.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan A∈ℝᵐˣⁿ, Au=b₁, Av=b₂, dan s,t∈ℝ. Karena perkalian matriks linear, A(su+tv)=sAu+tAv=sb₁+tb₂. Dengan demikian, su+tv adalah solusi bagi sistem dengan ruas kanan sb₁+tb₂. Kesimpulan ini berlaku untuk setiap pilihan solusi u dan v yang memenuhi persamaan awal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan pasangan yang diketahui memenuhi Au=b₁ dan Av=b₂. 2. Pilih koefisien skalar s dan t yang diinginkan. 3. Bentuk x=su+tv dan b=sb₁+tb₂. 4. Verifikasi dengan menghitung Ax=sAu+tAv=sb₁+tb₂=b. 5. Jika diminta seluruh solusi, tambahkan analisis nullspace; satu kombinasi yang diperoleh hanya menjamin adanya solusi, bukan selalu memberikan semua solusi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Untuk A dengan baris (1,2) dan (2,1), ambil u=(1,2) dan v=(2,−1). Hitung Au=(1+4,2+2)=(5,4) dan Av=(2−2,4−1)=(0,3). Bentuk w=2u−v=2(1,2)−(2,−1)=(0,5). Ruas kanan gabungannya ialah 2(5,4)−(0,3)=(10,5). Verifikasi langsung: Aw=(0+10,0+5)=(10,5), sehingga w memang solusi untuk ruas kanan tersebut.<br />Latihan: Untuk A dengan baris (2,1) dan (1,3), verifikasi bahwa u=(1,0) dan v=(0,2) menghasilkan ruas kanan b₁ dan b₂. Kemudian tentukan solusi bagi ruas kanan 3b₁−2b₂ dengan menggunakan kombinasi yang sama pada u dan v, lalu verifikasi hasilnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Superposisi menghubungkan solusi dengan ruas kanan yang ikut dikombinasikan. Untuk b tetap tak nol, himpunan solusi Ax=b pada umumnya bukan ruang vektor dan tidak otomatis tertutup terhadap penjumlahan atau perkalian skalar. Pembahasan ini juga tidak menyatakan bahwa semua solusi ruas kanan gabungan hanya satu.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian ini memperluas linearitas pada sistem homogen di Bab 8D dan menjelaskan mengapa penjumlahan solusi nonhomogen perlu disertai penjumlahan ruas kanan, sebagaimana peringatan pada Bab 9B. Bentuk ini juga dapat digunakan bersama pencatatan paralel pada Bab 13B. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), §1.3, §2.6; David C. Lay, Steven R. Lay, Judi J. McDonald, Linear Algebra and Its Applications, 5th ed. (2016), §1.5, §1.6.</p>

  </details>

  <details>
  <summary><h3>E. Informasi rank yang dapat dipakai ulang</h3></summary>

  <p><strong>Catatan:</strong> Nullspace dan rank ditentukan oleh A, sehingga dapat dipakai kembali untuk semua ruas kanan. Namun, konsistensi dan solusi khusus tetap bergantung pada ruas kanan yang sedang diproses.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan informasi yang hanya bergantung pada A dari informasi yang bergantung pada pasangan A,b, serta menggunakan rank dan nullitas untuk menentukan banyaknya parameter pada setiap sistem yang konsisten.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk A yang tetap, rank r=rank(A), nullspace N(A), dan nullitas n−r tidak berubah ketika ruas kanan diganti; sistem Ax=b konsisten jika dan hanya jika rank(A)=rank([A|b]); jika konsisten, setiap solusi berbentuk x=xₚ+z dengan xₚ satu solusi khusus dan z∈N(A); jumlah parameter bebas pada solusi konsisten adalah n−r, tetapi pangkal xₚ dapat berbeda untuk ruas kanan yang berbeda; solusi khusus yang ditemukan untuk satu b tidak boleh dipakai untuk b lain tanpa pemeriksaan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk A∈ℝᵐˣⁿ dengan rank r, nullitas A adalah dim N(A)=n−r. Jika Ax=b konsisten dan xₚ memenuhi persamaan tersebut, seluruh solusinya ialah xₚ+N(A)={xₚ+z:z∈N(A)}. Kriteria rank menyatakan Ax=b konsisten tepat ketika rank(A)=rank([A|b]); untuk beberapa ruas kanan, kriteria ini diperiksa pada setiap matriks augmented [A|bⱼ].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Reduksi A untuk menentukan pivot, rank r, dan peubah bebas. 2. Gunakan sistem homogen Ax=0 untuk memperoleh basis N(A), yang berlaku bagi semua ruas kanan. 3. Untuk setiap bⱼ, periksa konsistensi dengan baris akhir atau dengan membandingkan rank(A) dan rank([A|bⱼ]). 4. Jika konsisten, cari satu solusi khusus xₚ,ⱼ. 5. Tulis seluruh solusi sebagai xₚ,ⱼ+N(A), dengan n−r parameter bebas. 6. Jangan menggunakan xₚ,ⱼ untuk ruas kanan lain kecuali telah diverifikasi memenuhi persamaan yang baru.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Ambil A dengan baris (1,1,0), (0,1,1), dan (1,2,1). Baris ketiga adalah jumlah dua baris pertama, sehingga rank(A)=2 dan nullitasnya 3−2=1. Eliminasi pada [A|b] menghasilkan persamaan x+y=b₁, y+z=b₂, serta syarat ruas kanan b₃=b₁+b₂. Untuk b=(2,3,5), syarat terpenuhi. Tetapkan y=t; dari x+y=2 diperoleh x=2−t, dan dari y+z=3 diperoleh z=3−t. Jadi seluruh solusi ialah (x,y,z)=(2−t,t,3−t), t∈ℝ. Verifikasi baris ketiga: x+2y+z=(2−t)+2t+(3−t)=5. Untuk ruas kanan lain b′=(1,4,6), syarat konsistensi tidak terpenuhi karena 6≠1+4=5; akibatnya sistem tidak mempunyai solusi, meskipun A, rank(A), dan nullspace-nya tetap sama.<br />Latihan: Untuk matriks koefisien dengan baris (1,0,1), (0,1,1), dan (1,1,2), tentukan rank dan nullitasnya. Uji ruas kanan (3,2,5) dan (3,2,6); untuk setiap ruas kanan yang konsisten, tuliskan seluruh solusi dalam bentuk xₚ+N(A).</p>

  <h4>Batas Cakupan</h4>
  <p>Rank dan nullspace yang dapat dipakai ulang tidak menentukan sendiri apakah ruas kanan baru konsisten atau menentukan solusi khususnya. Setiap b tetap harus diuji, dan solusi khusus lama tidak boleh disalin untuk data baru tanpa substitusi atau eliminasi ulang.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian ini menggabungkan bentuk seluruh solusi x=xₚ+N(A) dari Bab 9C dengan uji kompatibilitas pada Bab 13C. Hubungan rank-nullitas menjelaskan mengapa jumlah parameter bebas tetap untuk semua ruas kanan yang konsisten selama A tidak berubah. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), §2.4, §3.2; David C. Lay, Steven R. Lay, Judi J. McDonald, Linear Algebra and Its Applications, 5th ed. (2016), §2.8, §2.9.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Model campuran dan neraca linear</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerjemahkan persamaan konservasi dan komposisi menjadi model linear dengan arti variabel, satuan, serta syarat fisik yang dinyatakan secara eksplisit. Setiap solusi perlu diperiksa baik sebagai hasil aljabar maupun sebagai jawaban terhadap situasi yang dimodelkan.</p>

  <details>
  <summary><h3>A. Variabel besaran dan satuan dalam model</h3></summary>

  <p><strong>Catatan:</strong> Arti besaran dan satuannya perlu ditetapkan sebelum koefisien dipilih. Dengan demikian, hasil perhitungan dapat ditafsirkan kembali dalam konteks asal dan kesalahan pencampuran satuan dapat dihindari.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendefinisikan variabel sebagai besaran terukur dengan satuan yang konsisten, mengidentifikasi koefisien yang menyatakan perbandingan atau kadar, serta membedakan besaran yang belum diketahui dari data tetap dalam model.</p>

  <h4>Poin bahasan</h4>
  <p>Tentukan apakah variabel menyatakan massa, volume, jumlah benda, atau besaran lain, dan nyatakan satuannya; samakan satuan pada semua suku yang dijumlahkan; gunakan koefisien kadar sebagai bilangan tak bersatuan atau sebagai pecahan yang konsisten dengan satuan massa; bedakan target total, kadar, dan massa zat terkandung; periksa apakah koefisien dianggap tetap selama proses pencampuran.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan x dan y menyatakan massa dua bahan dalam kilogram (kg). Jika masing-masing bahan mengandung suatu zat dengan fraksi massa c₁ dan c₂, maka c₁ dan c₂ adalah bilangan tak bersatuan, misalnya 20% ditulis 0,20. Massa zat yang berasal dari bahan pertama adalah c₁x kg, sedangkan dari bahan kedua adalah c₂y kg. Karena itu, jumlah massa zat dalam campuran adalah c₁x+c₂y kg.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penyusunan model: (1) tulis arti dan satuan setiap variabel, misalnya x kg dan y kg; (2) nyatakan besaran sasaran beserta satuannya; (3) tulis koefisien kadar sebagai pecahan desimal atau pecahan biasa, bukan sebagai bilangan persen tanpa konversi; (4) bentuk persamaan neraca dengan satuan yang cocok, misalnya x+y=M kg dan c₁x+c₂y=K kg; (5) periksa bahwa setiap suku dalam satu persamaan memiliki satuan yang sama. Jika kadar berubah terhadap jumlah bahan atau proses, persamaan linear dengan koefisien tetap mungkin tidak lagi memadai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Dua bahan memiliki kadar zat masing-masing 10% dan 40%. Tentukan massa x dan y jika massa campuran 12 kg dan massa zat di dalamnya 3 kg. Modelnya x+y=12 dan 0,1x+0,4y=3. Kalikan persamaan kedua dengan 10: x+4y=30. Kurangkan persamaan pertama dari persamaan hasil perkalian: (x+4y)−(x+y)=30−12, sehingga 3y=18 dan y=6 kg. Substitusikan ke x+y=12: x+6=12, sehingga x=6 kg. Verifikasi: 6+6=12 kg dan 0,1(6)+0,4(6)=0,6+2,4=3 kg. Jadi, campuran terdiri atas 6 kg bahan berkadar 10% dan 6 kg bahan berkadar 40%.<br />Latihan: Dua bahan berkadar 15% dan 35% dicampur hingga massanya 20 kg dan massa zatnya 5 kg. Bentuk sistem persamaan dan tentukan massa masing-masing bahan; nyatakan satuannya serta periksa kedua neraca.</p>

  <h4>Batas Cakupan</h4>
  <p>Model linear ini mengasumsikan kadar bahan diketahui dan tetap, serta massa zat dari bahan-bahan dapat dijumlahkan. Model tidak dengan sendirinya memperhitungkan reaksi kimia, penguapan, penyusutan, atau perubahan kadar selama proses. Jika proses tersebut terjadi, neraca perlu diperluas agar kehilangan atau perubahan zat ikut dimodelkan.</p>

  <h4>Keterkaitan</h4>
  <p>Penetapan variabel dan koefisien menjadi dasar model neraca pada Bab 14B, sedangkan penyelesaian persamaan mengikuti metode sistem persamaan linear pada Bab 5. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §1.1, §1.3, §2.1, §10.1; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.1, §1.2, §1.3.</p>

  </details>

  <details>
  <summary><h3>B. Neraca total dan neraca komponen</h3></summary>

  <p><strong>Catatan:</strong> Persamaan neraca total dan persamaan neraca komponen menyatakan informasi yang berbeda. Keduanya dapat menggunakan variabel yang sama, tetapi satu persamaan tidak otomatis menggantikan yang lain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan neraca total dan neraca komponen dari informasi fisik, menyatakan satuan setiap persamaan, serta menggunakan kedua kendala untuk menentukan besaran yang belum diketahui apabila informasinya cukup.</p>

  <h4>Poin bahasan</h4>
  <p>Neraca total menghubungkan jumlah massa bahan dengan massa campuran; neraca komponen menghubungkan kadar tiap bahan dengan massa zat yang ditargetkan; koefisien kadar harus dikalikan dengan massa bahan untuk memperoleh massa zat; kedua persamaan menentukan dua variabel secara tunggal hanya jika kendalanya independen; substitusi kembali memeriksa pemenuhan setiap neraca.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika x dan y adalah massa dua bahan dalam kg, M adalah massa total campuran dalam kg, c₁ dan c₂ adalah fraksi massa zat pada masing-masing bahan, dan K adalah massa zat dalam campuran dalam kg, maka neraca total ialah x+y=M dan neraca komponen ialah c₁x+c₂y=K. Neraca komponen berbeda dari persamaan kadar campuran: kadar campuran adalah K/M, jika M tidak nol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penyusunan dan penyelesaian: (1) tetapkan variabel massa x dan y; (2) tulis neraca total x+y=M; (3) tulis neraca komponen c₁x+c₂y=K; (4) susun kedua persamaan sebagai sistem, lalu gunakan eliminasi atau substitusi; (5) substitusikan solusi ke kedua persamaan semula; (6) periksa satuan dan, bila konteksnya mensyaratkan massa bahan, periksa pula x≥0 dan y≥0. Jika koefisien kadar sama, kedua persamaan mungkin bergantung atau tidak konsisten, bergantung pada nilai M dan K.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Bahan pertama berkadar 20% dan bahan kedua berkadar 60%. Campuran harus bermassa 15 kg dan mengandung 6,2 kg zat. Misalkan x dan y menyatakan massa kedua bahan dalam kg. Sistemnya x+y=15 dan 0,2x+0,6y=6,2. Kalikan persamaan kedua dengan 5: x+3y=31. Kurangkan persamaan x+y=15: (x+3y)−(x+y)=31−15, sehingga 2y=16 dan y=8 kg. Dari x+y=15 diperoleh x=7 kg. Verifikasi neraca komponen: 0,2(7)+0,6(8)=1,4+4,8=6,2 kg; neraca total: 7+8=15 kg. Jadi, massa bahan pertama 7 kg dan bahan kedua 8 kg.<br />Latihan: Campurkan bahan berkadar 10% dan 50% untuk memperoleh 18 kg campuran yang mengandung 5,4 kg zat. Tentukan massa setiap bahan dengan membentuk dan menyelesaikan kedua neraca, lalu verifikasi hasilnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Persamaan neraca berlaku berdasarkan asumsi bahwa tidak ada bahan atau komponen yang hilang maupun terbentuk selama pencampuran. Persentase harus dikonversi menjadi fraksi, misalnya 20%=0,20, sebelum digunakan untuk menghitung massa zat. Pembahasan ini tidak mencakup model dengan kehilangan bahan atau kadar yang berubah selama proses.</p>

  <h4>Keterkaitan</h4>
  <p>Penyelesaian kedua neraca menggunakan eliminasi Gauss pada Bab 5, sementara pemeriksaan nonnegativitas dan batas fisik dibahas pada Bab 14C. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1, §2.2, §2.3, §10.1; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2, §1.3, §1.4.</p>

  </details>

  <details>
  <summary><h3>C. Kelayakan fisik setelah solusi aljabar</h3></summary>

  <p><strong>Catatan:</strong> Solusi yang memenuhi persamaan secara aljabar belum tentu dapat diwujudkan secara fisik. Nilai massa negatif, misalnya, dapat menandakan bahwa target campuran tidak dapat dicapai dengan bahan yang tersedia, bukan bahwa eliminasi persamaan keliru.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan kebenaran solusi sistem persamaan linear dari kelayakan fisiknya, memeriksa batas nonnegativitas dan kendala yang diberikan, serta menjelaskan arti solusi yang tidak layak.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk massa bahan, syarat dasar adalah x≥0 dan y≥0; batas stok, misalnya x≤S, harus diuji selain persamaan neraca; solusi aljabar dapat memenuhi seluruh persamaan tetapi melanggar syarat fisik; ketidaklayakan target tidak sama dengan inkonsistensi sistem persamaan; hasil pelaporan perlu menyebutkan kendala mana yang dilanggar.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Solusi layak adalah solusi yang memenuhi sistem persamaan sekaligus seluruh syarat fisik model. Untuk dua massa bahan x dan y, syarat dasarnya x≥0 dan y≥0. Jika stok bahan pertama paling banyak S kg, syarat tambahan ialah x≤S. Sistem persamaan dapat memiliki solusi aljabar yang tunggal, tetapi solusi tersebut tidak layak terhadap satu atau beberapa syarat ini.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemeriksaan: (1) selesaikan sistem persamaan tanpa mengubah kendalanya; (2) substitusikan hasil ke setiap persamaan untuk memeriksa ketepatan aljabar; (3) periksa satuan dan domain besaran; (4) uji semua pertidaksamaan fisik, seperti x≥0, y≥0, dan x≤S; (5) simpulkan secara terpisah apakah sistem konsisten dan apakah solusinya layak. Jangan menghapus solusi negatif dari sistem lalu menyebut sistem persamaan itu salah; nyatakan bahwa solusi aljabarnya melanggar syarat fisik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Dua bahan berkadar 15% dan 45% akan digunakan untuk membuat 12 kg campuran dengan 6,6 kg zat. Misalkan x dan y adalah massa bahan dalam kg. Sistemnya x+y=12 dan 0,15x+0,45y=6,6. Kalikan persamaan kedua dengan 20: 3x+9y=132, atau setelah dibagi 3, x+3y=44. Kurangkan x+y=12 dari persamaan ini: 2y=32, sehingga y=16 kg. Substitusi ke x+y=12 memberi x=−4 kg. Verifikasi aljabar: −4+16=12 dan 0,15(−4)+0,45(16)=−0,6+7,2=6,6 kg. Jadi, sistem persamaannya konsisten dan solusinya memenuhi kedua neraca, tetapi solusi tidak layak sebagai campuran karena x<0. Dengan bahan berkadar antara 15% dan 45%, kadar sasaran 6,6/12=55% juga berada di luar rentang yang mungkin.<br />Latihan: Bahan berkadar 20% dan 50% ditargetkan membentuk 10 kg campuran dengan 3 kg zat. Tentukan solusi aljabarnya, lalu putuskan apakah solusi itu layak sebagai massa bahan nonnegatif dan jelaskan pemeriksaanmu.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan di sini hanya menyaring solusi berdasarkan batas fisik yang dinyatakan, seperti nonnegativitas dan stok. Bab ini tidak membahas pencarian solusi terbaik ketika terdapat banyak solusi layak, optimasi biaya, atau program linear dengan kendala pertidaksamaan.</p>

  <h4>Keterkaitan</h4>
  <p>Pemisahan antara konsistensi aljabar dan kelayakan fisik digunakan kembali pada model aliran di Bab 15B serta tugas Bab 19D. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.3, §2.4, §10.1, §10.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.4, §1.5, §2.8.</p>

  </details>

  <details>
  <summary><h3>D. Model produksi dengan tiga produk</h3></summary>

  <p><strong>Catatan:</strong> Model dengan tiga produk menuntut ketelitian dalam menetapkan urutan variabel, satuan, serta arti setiap koefisien. Bentuk dasarnya tetap sistem persamaan linear, dengan baris yang mewakili sumber daya dan kolom yang mewakili produk.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan kebutuhan sumber daya per unit produk ke dalam sistem tiga persamaan, menyelesaikan sistem tiga variabel, serta memeriksa bahwa setiap hasil memenuhi seluruh neraca sumber daya.</p>

  <h4>Poin bahasan</h4>
  <p>Definisikan x₁, x₂, dan x₃ sebagai jumlah setiap produk dengan urutan yang tetap; setiap baris persamaan menyatakan pemakaian satu sumber daya dan setiap kolom koefisien menyatakan kebutuhan produk terhadap sumber tersebut; ruas kanan menyatakan jumlah sumber daya yang tersedia atau yang harus tepat terpakai; eliminasi baris dapat mengurangi sistem menjadi persamaan dua variabel lalu satu variabel; solusi perlu diperiksa terhadap setiap neraca serta satuan jumlah produksi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan x₁, x₂, dan x₃ menyatakan jumlah unit produk 1, 2, dan 3. Jika sumber daya j digunakan sebanyak aⱼ₁, aⱼ₂, dan aⱼ₃ unit per unit produk, serta jumlah sumber daya j yang tepat digunakan adalah bⱼ, maka persamaan neracanya aⱼ₁x₁+aⱼ₂x₂+aⱼ₃x₃=bⱼ. Dengan tiga sumber daya, ketiga neraca membentuk sistem tiga persamaan linear.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penyusunan dan penyelesaian: (1) tulis urutan variabel produk yang sama pada semua persamaan; (2) catat kebutuhan setiap sumber daya per unit produk dengan satuan yang sesuai; (3) bentuk satu persamaan untuk setiap sumber daya; (4) tulis sistem sebagai A𝐱=𝐛, dengan 𝐱=(x₁,x₂,x₃)ᵀ; (5) gunakan operasi baris elementer pada matriks augmented [A|𝐛] hingga diperoleh bentuk eselon dan lakukan substitusi balik; (6) substitusikan solusi ke ketiga persamaan dan periksa satuan. Jika jumlah produk harus berupa unit utuh, syarat bilangan bulat perlu diperiksa terpisah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tiga produk menggunakan tiga sumber daya dengan neraca 2x+y+z=8, x+3y+2z=11, dan 3x+2y+z=11. Matriks augmented awal adalah [2 1 1|8; 1 3 2|11; 3 2 1|11]. Tukar baris pertama dan kedua: [1 3 2|11; 2 1 1|8; 3 2 1|11]. Lakukan R₂←R₂−2R₁ dan R₃←R₃−3R₁: [1 3 2|11; 0 −5 −3|−14; 0 −7 −5|−22]. Lakukan R₃←5R₃−7R₂: [1 3 2|11; 0 −5 −3|−14; 0 0 −4|−12]. Maka −4z=−12, sehingga z=3. Dari −5y−3z=−14 diperoleh −5y−9=−14, jadi y=1. Dari x+3y+2z=11 diperoleh x+3+6=11, jadi x=2. Verifikasi: 2(2)+1+3=8; 2+3(1)+2(3)=11; 3(2)+2(1)+3=11. Jadi, jumlah produk berturut-turut adalah 2, 1, dan 3 unit.<br />Latihan: Selesaikan sistem  x+2y+z=9, 2x+y+3z=13, dan 3x+y+2z=13. Tafsirkan x, y, dan z sebagai jumlah tiga produk, lalu verifikasi ketiga neraca.</p>

  <h4>Batas Cakupan</h4>
  <p>Persamaan neraca pada contoh mengasumsikan setiap sumber daya tepat habis terpakai. Jika kapasitas hanya membatasi pemakaian maksimum, bentuk yang tepat umumnya berupa pertidaksamaan, bukan persamaan. Model juga belum mencakup biaya, keuntungan, batas bilangan bulat, atau tujuan optimasi lainnya.</p>

  <h4>Keterkaitan</h4>
  <p>Model ini memperluas neraca dua variabel pada Bab 14A–B dan menggunakan eliminasi tiga variabel yang dibahas pada Bab 5C. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2, §2.3, §2.5, §10.1; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.3, §1.4, §2.5.</p>

  </details>

  <details>
  <summary><h3>E. Pengukuran redundan dan data bertentangan</h3></summary>

  <p><strong>Catatan:</strong> Pengukuran tambahan dapat menguji konsistensi model. Jika pengukuran itu merupakan akibat dari persamaan yang sudah ada, ia bersifat redundan; jika tidak kompatibel, seluruh sistem dapat menjadi tidak konsisten dan tidak memiliki solusi bersama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan informasi tambahan yang redundan dari data yang bertentangan, menguji persamaan baru terhadap solusi sistem lama, serta menjelaskan akibatnya terhadap himpunan solusi.</p>

  <h4>Poin bahasan</h4>
  <p>Persamaan redundan tidak mengubah himpunan solusi karena dipenuhi oleh setiap solusi lama; persamaan yang menyatakan besaran gabungan dapat menjadi konsekuensi linear dari neraca yang sudah ada; persamaan tambahan yang gagal dipenuhi oleh solusi lama meniadakan solusi bersama; baris berbentuk 0=0 menandakan redundansi pada reduksi baris, sedangkan 0=c dengan c≠0 menandakan inkonsistensi; data yang bertentangan tidak boleh dibuang tanpa alasan pemodelan yang dinyatakan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan S adalah himpunan solusi sistem awal. Persamaan tambahan redundan terhadap sistem itu apabila setiap anggota S memenuhinya, sehingga himpunan solusi gabungan tetap S. Persamaan tambahan bertentangan apabila tidak ada anggota S yang memenuhinya; dalam hal itu, sistem gabungan tidak memiliki solusi. Jika S kosong sejak awal, sistem awal memang sudah tidak konsisten.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemeriksaan: (1) tentukan atau uraikan himpunan solusi sistem awal; (2) substitusikan solusi umum atau solusi tunggal ke persamaan tambahan; (3) jika persamaan tambahan berlaku untuk semua solusi lama, nyatakan bahwa data itu tidak memperkecil himpunan solusi; (4) jika tidak ada solusi lama yang memenuhi persamaan tambahan, simpulkan bahwa sistem gabungan tidak konsisten; (5) untuk sistem yang direduksi, periksa apakah muncul baris [0 … 0|0] atau [0 … 0|c] dengan c≠0. Konsistensi berkaitan dengan adanya solusi bersama, bukan dengan anggapan bahwa semua data pengukuran benar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Suatu campuran memenuhi x+y=9 dan 0,2x+0,5y=3,3, dengan x dan y dalam kg. Kalikan persamaan kedua dengan 10: 2x+5y=33. Kalikan persamaan pertama dengan 2: 2x+2y=18. Kurangkan persamaan terakhir dari 2x+5y=33: 3y=15, sehingga y=5; maka x=4. Tambahkan pengukuran 3x+3y=27. Untuk solusi lama, 3(4)+3(5)=27, sehingga persamaan tambahan dipenuhi dan redundan; memang, persamaan itu adalah 3 kali x+y=9. Jika pengukuran yang tercatat adalah 3x+3y=28, solusi lama memberikan 27, bukan 28. Lebih langsung, mengalikan x+y=9 dengan 3 menghasilkan 3x+3y=27, yang bertentangan dengan 3x+3y=28; sistem gabungan tidak memiliki solusi. Verifikasi solusi sistem awal: 4+5=9 dan 0,2(4)+0,5(5)=0,8+2,5=3,3 kg.<br />Latihan: Untuk sistem x+2y=14 dan 3x−y=7, tentukan apakah persamaan tambahan 4x+5y=35 redundan. Lalu tentukan apakah menggantinya dengan 4x+5y=36 menghasilkan sistem yang konsisten.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan ini menentukan konsistensi data dalam model persamaan tepat. Ia tidak mengubah data yang bertentangan menjadi pendekatan terbaik dan tidak menentukan pengukuran mana yang harus dipercaya. Jika pengukuran memiliki galat, diperlukan model atau metode lain yang secara eksplisit mengakomodasi galat tersebut.</p>

  <h4>Keterkaitan</h4>
  <p>Pembedaan antara redundansi dan inkonsistensi berkaitan dengan eliminasi Gauss serta kriteria konsistensi dan rank pada Bab 10B, dan mendahului pemeriksaan titik tambahan pada Bab 16E. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.3, §2.4, §2.6, §3.1; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.4, §1.5, §2.9.</p>

  </details>

  <details>
  <summary><h3>F. Mengembalikan jawaban ke pertanyaan model</h3></summary>

  <p><strong>Catatan:</strong> Jawaban akhir perlu menyatakan status model dan makna besaran, bukan hanya memberikan tupel angka. Interpretasi yang lengkap menghubungkan hasil aljabar dengan satuan, neraca, serta batas fisik yang relevan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyajikan solusi dalam satuan dan konteks asal, memvalidasi seluruh kendala, membedakan nilai yang dihitung dari kesimpulan yang didukung data, serta menyatakan apakah hasilnya layak dalam situasi yang dimodelkan.</p>

  <h4>Poin bahasan</h4>
  <p>Jelaskan arti setiap nilai variabel dan satuannya; periksa kembali semua neraca dan kadar sasaran; sebutkan apakah batas nonnegativitas atau stok dipenuhi; bedakan solusi tunggal, banyak solusi, dan tidak ada solusi jika relevan; hindari menarik kesimpulan tentang biaya, mutu, atau besaran yang tidak tercakup dalam model.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jawaban model adalah interpretasi besaran dari solusi aljabar beserta satuan, validasi kendala, dan status kelayakannya. Sebagai contoh, (x,y)=(5,5) tidak lengkap jika x dan y menyatakan massa bahan; laporan yang bermakna menyebutkan massa masing-masing bahan dan memeriksa bahwa jumlah serta kandungan zat memenuhi target.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pelaporan: (1) tulis solusi untuk setiap variabel beserta satuannya; (2) hitung kembali ruas kiri setiap persamaan menggunakan solusi tersebut; (3) bandingkan hasil hitung dengan target dan cantumkan pemeriksaan utama; (4) uji seluruh syarat kelayakan, misalnya nonnegativitas dan batas stok; (5) nyatakan kesimpulan dalam kalimat yang menjawab pertanyaan asal; (6) batasi kesimpulan pada informasi yang benar-benar dimuat dalam model.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Campurkan bahan berkadar 30% dan 70% untuk memperoleh 11 kg campuran dengan 5,5 kg zat. Misalkan x dan y adalah massa bahan tersebut dalam kg. Neracanya x+y=11 dan 0,3x+0,7y=5,5. Kalikan persamaan kedua dengan 10: 3x+7y=55. Kalikan persamaan pertama dengan 3: 3x+3y=33. Kurangkan: 4y=22, sehingga y=5,5 kg. Substitusikan ke x+y=11: x=5,5 kg. Verifikasi: massa total 5,5+5,5=11 kg; massa zat 0,3(5,5)+0,7(5,5)=1,65+3,85=5,5 kg. Jadi, jawaban dalam konteks model ialah menggunakan 5,5 kg bahan berkadar 30% dan 5,5 kg bahan berkadar 70%; kedua massa nonnegatif dan kedua target terpenuhi.<br />Latihan: Bahan berkadar 25% dan 65% dicampur untuk memperoleh 16 kg campuran dengan 7,2 kg zat. Tentukan massa setiap bahan, tuliskan kesimpulan beserta satuannya, dan verifikasi neraca total serta neraca komponen.</p>

  <h4>Batas Cakupan</h4>
  <p>Interpretasi akhir hanya mendukung kesimpulan yang tercakup oleh variabel, data, dan asumsi model. Hasil perhitungan tidak memberikan informasi tambahan tentang biaya, mutu di luar kadar yang dinyatakan, ketidakpastian pengukuran, ataupun perubahan bahan selama proses.</p>

  <h4>Keterkaitan</h4>
  <p>Pelaporan ini menggabungkan verifikasi solusi pada Bab 5E, pemeriksaan kelayakan pada Bab 14C, serta audit kelengkapan interpretasi pada Bab 18F. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.3, §2.4, §10.1, §10.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.4, §1.6, §2.8.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Aliran jaringan dan persamaan simpul</h2></summary>

<p><strong>Catatan:</strong> Bab ini menggunakan hukum konservasi lokal untuk memodelkan aliran pada jaringan kecil, mengidentifikasi redundansi persamaan simpul, dan menafsirkan parameter bebas sebagai kebebasan pembagian atau sirkulasi aliran.</p>

  <details>
  <summary><h3>A. Arah aliran dan konvensi tanda</h3></summary>

  <p><strong>Catatan:</strong> Konvensi tanda harus ditetapkan sebelum persamaan dibentuk agar tanda pada neraca dapat ditelusuri secara konsisten. Nilai negatif menunjukkan bahwa arah aliran aktual berlawanan dengan orientasi acuan, bukan bahwa perhitungan aljabarnya keliru.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan orientasi sisi, membedakan aliran masuk dan keluar pada suatu simpul, serta menyusun persamaan konservasi dengan konvensi tanda yang konsisten. Pembaca juga mampu menafsirkan solusi bertanda dan membedakannya dari syarat fisik aliran satu arah.</p>

  <h4>Poin bahasan</h4>
  <p>Orientasi setiap sisi ditetapkan sebagai acuan dan tidak harus sama dengan arah aliran aktual; suplai atau permintaan pada simpul diberi tanda sesuai konvensi yang dinyatakan; untuk suatu simpul, jumlah aliran masuk ditambah suplai sama dengan jumlah aliran keluar ditambah permintaan; aliran bertanda negatif berarti arah aktual berlawanan dengan orientasi sisi yang dipilih; syarat nonnegativitas merupakan pembatas fisik tambahan, bukan bagian otomatis dari persamaan linear.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan setiap sisi berarah memiliki variabel aliran fᵢ, positif searah dengan orientasi yang ditetapkan. Pada simpul v, tetapkan bᵥ sebagai suplai bersih: bᵥ&gt;0 berarti besaran masuk ke jaringan dari luar pada simpul itu, sedangkan bᵥ&lt;0 berarti permintaan bersih dari jaringan ke luar. Dengan konvensi koefisien −1 untuk sisi yang keluar dari simpul dan +1 untuk sisi yang masuk ke simpul, neraca simpul dapat ditulis sebagai jumlah aliran masuk dikurangi jumlah aliran keluar ditambah bᵥ sama dengan nol. Nilai fᵢ&lt;0 menunjukkan arah aktual berlawanan dengan orientasi acuan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: gambar simpul dan sisi, lalu beri orientasi acuan pada setiap sisi. Langkah 2: tetapkan variabel fᵢ pada sisi i dan nyatakan satuan semua aliran secara konsisten. Langkah 3: untuk setiap simpul v, catat aliran sisi yang masuk dan keluar serta nilai suplai bersih bᵥ. Langkah 4: tulis neraca sebagai Σ<sub>i masuk v</sub>fᵢ − Σ<sub>i keluar v</sub>fᵢ + bᵥ = 0. Langkah 5: susun persamaan tersebut dalam bentuk matriks Af = −b, dengan A matriks insidensi bertanda. Jika setiap aliran wajib searah orientasinya, tambahkan syarat fᵢ≥0 dan periksa syarat itu setelah menyelesaikan persamaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Pada satu simpul, suplai dari luar sebesar 12 satuan dan aliran masuk yang sudah diketahui sebesar 4 satuan. Dua sisi berorientasi keluar dari simpul dengan aliran tak diketahui x dan y. Tentukan neracanya. Neraca masuk sama dengan keluar memberi 12+4=x+y, sehingga x+y=16. Matriks augmented-nya adalah [1 1 | 16]. Eliminasi Gauss tidak memerlukan pertukaran baris; bagi baris dengan 1 diperoleh [1 1 | 16], yaitu x=16−y. Verifikasi: untuk setiap pasangan yang memenuhi x+y=16, jumlah aliran masuk termasuk suplai adalah 16 satuan dan sama dengan jumlah aliran keluar. Jika x dan y harus nonnegatif, masih diperlukan syarat tambahan x≥0 dan y≥0. Latihan: Pada sebuah simpul, suplai luar sebesar 9 satuan dan satu aliran masuk sebesar 3 satuan diimbangi oleh dua aliran keluar p dan q. Tuliskan persamaan neracanya dan nyatakan semua pasangan solusi dalam satu parameter.</p>

  <h4>Batas Cakupan</h4>
  <p>Model ini membahas konservasi pada simpul dalam keadaan tunak dan tidak memasukkan perubahan simpanan terhadap waktu, kehilangan, atau reaksi di dalam jaringan. Jika arah fisik suatu sisi hanya mengizinkan aliran searah orientasi yang ditetapkan, syarat fᵢ≥0 harus diterapkan terpisah; solusi aljabar dengan fᵢ&lt;0 tetap sah sebagai aliran bertanda, tetapi tidak memenuhi pembatas arah tersebut.</p>

  <h4>Keterkaitan</h4>
  <p>Konvensi neraca ini melanjutkan gagasan konservasi besaran pada Bab 14A dan menyediakan persamaan simpul bagi pembahasan jaringan pada Bab 15B–15E. Representasi matriks menghubungkan model aliran dengan sistem persamaan linear dan eliminasi Gauss. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), §2.1 dan §10.1; David C. Lay, Steven R. Lay, Judi J. McDonald, Linear Algebra and Its Applications, 5th ed. (2016), §1.1 dan §1.2.</p>

  </details>

  <details>
  <summary><h3>B. Dua jalur paralel dan satu parameter</h3></summary>

  <p><strong>Catatan:</strong> Satu simpul percabangan yang mengirim aliran melalui dua jalur paralel dapat menyisakan kebebasan dalam pembagian aliran. Persamaan konservasi menentukan jumlahnya, tetapi belum tentu menentukan masing-masing aliran secara tunggal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memparameterkan keluarga solusi untuk dua aliran paralel, membedakan jumlah total yang ditentukan oleh konservasi dari pembagian yang belum ditentukan, serta menerapkan batas fisik pada parameter.</p>

  <h4>Poin bahasan</h4>
  <p>Satu persamaan konservasi dengan dua variabel umumnya memiliki satu derajat kebebasan jika kedua koefisien variabel tidak nol; parameter bebas menyatakan pilihan pembagian aliran, bukan ketidakpastian pada jumlah total; syarat aliran nonnegatif menghasilkan interval nilai parameter yang layak; dua pilihan parameter berbeda dapat sama-sama memenuhi neraca; pemilihan satu pembagian tertentu memerlukan informasi atau kriteria tambahan di luar konservasi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk dua aliran paralel x dan y yang membawa suplai total S menuju simpul tujuan, neraca adalah x+y=S. Dengan memilih x=t sebagai parameter bebas, seluruh solusi dinyatakan sebagai (x,y)=(t,S−t). Jika keduanya harus searah dan nonnegatif, syaratnya 0≤t≤S untuk S≥0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: tulis neraca pada simpul percabangan, misalnya x+y=S. Langkah 2: bentuk matriks augmented [1 1 | S]; baris tersebut sudah berada dalam bentuk eselon baris, sehingga variabel y dapat dipilih sebagai variabel bebas atau, secara ekuivalen, tetapkan x=t. Langkah 3: substitusikan parameter untuk memperoleh x=t dan y=S−t. Langkah 4: terapkan pembatas fisik secara terpisah; untuk x,y≥0 dan S≥0, peroleh 0≤t≤S. Langkah 5: verifikasi dengan menjumlahkan kembali kedua aliran dan memastikan hasilnya S.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Suplai sebesar 18 satuan dibagi ke dua jalur paralel dengan aliran x dan y. Neracanya x+y=18, dengan matriks augmented [1 1 | 18]. Karena tidak ada baris lain yang membatasi x, pilih x=t; maka y=18−t dan solusi umumnya (x,y)=(t,18−t). Jika aliran harus nonnegatif, t≥0 dan 18−t≥0, sehingga 0≤t≤18. Misalnya t=5 menghasilkan (5,13), sedangkan t=11 menghasilkan (11,7). Verifikasi: 5+13=18 dan 11+7=18; kedua pasangan memenuhi neraca serta batas nonnegativitas. Latihan: Suplai 23 satuan mengalir melalui dua jalur paralel dengan aliran u dan v. Nyatakan keluarga solusi dalam satu parameter dan tentukan interval parameter yang membuat kedua aliran nonnegatif.</p>

  <h4>Batas Cakupan</h4>
  <p>Persamaan konservasi saja tidak menentukan pembagian terbaik atau pembagian yang terjadi secara fisik apabila beberapa pembagian masih memenuhi neraca. Untuk memilih satu solusi diperlukan informasi tambahan, misalnya kapasitas jalur, hubungan tekanan dan aliran, atau fungsi tujuan. Pembahasan ini belum mencakup optimasi aliran.</p>

  <h4>Keterkaitan</h4>
  <p>Parameterisasi ini menerapkan gagasan variabel bebas dan solusi umum dari Bab 7B. Pembatas nonnegativitas menunjukkan perbedaan antara himpunan solusi persamaan linear dan himpunan solusi yang layak secara fisik, yang diterapkan lebih lanjut pada Bab 19D. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), §2.2 dan §2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, Linear Algebra and Its Applications, 5th ed. (2016), §1.2 dan §1.5.</p>

  </details>

  <details>
  <summary><h3>C. Neraca simpul yang redundan</h3></summary>

  <p><strong>Catatan:</strong> Jika semua neraca simpul dijumlahkan, setiap aliran pada sisi internal muncul sekali sebagai aliran keluar dan sekali sebagai aliran masuk, sehingga kontribusinya saling meniadakan. Akibatnya, sebagian persamaan simpul dapat bergantung secara linear pada persamaan lainnya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa penjumlahan neraca menghapus aliran internal, memeriksa redundansi melalui eliminasi baris, dan membedakan redundansi persamaan dari ketidakmungkinan sistem.</p>

  <h4>Poin bahasan</h4>
  <p>Setiap sisi internal menghubungkan dua simpul dan memiliki tanda berlawanan dalam kedua neraca; penjumlahan semua baris matriks insidensi menghasilkan baris nol; neraca global menyatakan bahwa jumlah suplai bersih seluruh jaringan harus nol dalam model keadaan tunak; redundansi tampak sebagai baris nol setelah eliminasi dan tidak mengurangi himpunan solusi; jumlah persamaan redundan bergantung pada struktur keterhubungan jaringan, sehingga tidak semua sistem jaringan memiliki pola redundansi yang sama.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk jaringan berarah dengan matriks insidensi A, kolom suatu sisi internal memiliki satu entri +1 dan satu entri −1, sedangkan entri lainnya nol. Karena itu, jumlah seluruh baris A adalah vektor nol. Jika neraca ditulis Af=b, syarat perlu bagi konsistensi adalah jumlah seluruh komponen b sama dengan nol. Suatu persamaan disebut redundan apabila dapat diperoleh sebagai kombinasi linear persamaan lain.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: tulis satu persamaan neraca bagi setiap simpul dengan konvensi tanda yang sama. Langkah 2: jumlahkan seluruh persamaan; setiap variabel sisi internal harus saling menghapus. Langkah 3: periksa apakah tersisa syarat pada suplai bersih; jika jumlah suplai bersih bukan nol, sistem tidak konsisten. Langkah 4: susun matriks augmented dan lakukan eliminasi Gauss; baris [0 … 0 | 0] menandakan persamaan yang redundant setelah eliminasi. Langkah 5: jangan menghapus baris nol sebelum memeriksa bahwa ruas kanannya juga nol, sebab baris [0 … 0 | c] dengan c≠0 menandakan konflik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tiga simpul tersusun sebagai rantai dari sumber menuju tujuan, dengan suplai 8 satuan pada simpul pertama dan permintaan 8 satuan pada simpul ketiga. Misalkan x mengalir dari simpul pertama ke simpul kedua, dan y dari simpul kedua ke simpul ketiga. Neraca ketiga simpul berturut-turut adalah x=8, y−x=0, dan −y=−8. Matriks augmented-nya [1 0 | 8; −1 1 | 0; 0 −1 | −8]. Operasi baris R₂←R₂+R₁ dan R₃←R₃+R₂ menghasilkan [1 0 | 8; 0 1 | 8; 0 0 | 0]. Jadi x=8 dan y=8; persamaan ketiga redundant setelah dua persamaan pertama diterapkan. Verifikasi: pada simpul tengah, y−x=8−8=0, dan pada tujuan, −y=−8. Latihan: Pada rantai tiga simpul, suplai 15 satuan masuk di simpul pertama dan permintaan 15 satuan keluar di simpul ketiga. Dengan aliran a dan b pada dua sisi berurutan, tuliskan ketiga neraca dan tunjukkan melalui eliminasi baris persamaan mana yang redundant.</p>

  <h4>Batas Cakupan</h4>
  <p>Penghapusan aliran internal melalui penjumlahan neraca berlaku untuk sisi yang benar-benar internal dan tercatat dengan tanda berlawanan pada kedua ujungnya. Simpulan bahwa jumlah semua neraca menghasilkan satu persamaan redundan tidak berarti semua persamaan pada setiap model jaringan selalu independen atau hanya satu persamaan yang redundan; jumlah redundansi bergantung pada jaringan dan cara persamaan disusun.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis ini memperluas penyaringan konsistensi pada Bab 14C dan memperlihatkan hubungan antara kombinasi linear baris, rank, dan redundansi. Neraca independen dapat dipilih sebelum sistem dipadukan dengan pembatas tambahan pada Bab 19D. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), §2.3, §2.4, dan §2.5; David C. Lay, Steven R. Lay, Judi J. McDonald, Linear Algebra and Its Applications, 5th ed. (2016), §1.3 dan §1.5.</p>

  </details>

  <details>
  <summary><h3>D. Ketidakseimbangan suplai sebagai sertifikat konflik</h3></summary>

  <p><strong>Catatan:</strong> Penjumlahan seluruh neraca dapat memberikan pemeriksaan global yang menunjukkan ketidakmungkinan sebelum nilai setiap aliran dihitung. Ketidakseimbangan suplai bersih merupakan sertifikat bahwa sistem persamaan tidak konsisten dalam model keadaan tunak tanpa penyimpanan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan jumlah suplai bersih untuk mendeteksi ketidakmungkinan, menjelaskan kontradiksi yang muncul pada eliminasi Gauss, dan membatasi kesimpulan tersebut pada asumsi konservasi yang digunakan.</p>

  <h4>Poin bahasan</h4>
  <p>Suplai bersih positif berarti besaran ditambahkan ke jaringan, sedangkan permintaan bersih dinyatakan negatif; konservasi keadaan tunak menuntut jumlah seluruh suplai bersih sama dengan nol; jumlah neraca menghapus semua aliran internal sehingga konflik global tidak bergantung pada nilai sisi; baris [0 … 0 | c] dengan c≠0 merupakan sertifikat aljabar ketidakkonsistenan; penyimpanan, kehilangan, atau sumber tambahan yang tidak dimodelkan dapat mengubah neraca dan harus dimasukkan sebelum menyimpulkan konflik fisik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan bᵥ adalah suplai bersih pada simpul v dengan tanda positif untuk suplai ke jaringan dan negatif untuk permintaan dari jaringan. Untuk sistem keadaan tunak tanpa penyimpanan dan kehilangan, syarat perlu konsistensi adalah Σᵥbᵥ=0. Jika jumlah ini bukan nol, penjumlahan semua persamaan simpul menghasilkan kontradiksi; dalam bentuk matriks augmented, kontradiksi itu dapat muncul sebagai baris [0 … 0 | c], dengan c≠0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: catat suplai dan permintaan pada setiap simpul dengan konvensi tanda yang konsisten. Langkah 2: tulis neraca setiap simpul dan susun sistem Af=b. Langkah 3: jumlahkan semua persamaan; kontribusi semua sisi internal harus saling menghapus. Langkah 4: hitung Σᵥbᵥ. Jika hasilnya bukan nol, simpulkan bahwa tidak ada solusi dalam model tersebut. Langkah 5: untuk sertifikat melalui eliminasi, lakukan operasi baris pada matriks augmented hingga memperoleh baris [0 … 0 | c] dengan c≠0; baris itu setara dengan pernyataan 0=c dan membuktikan inkonsistensi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Sebuah sisi menghubungkan sumber ke tujuan. Sumber memasok 11 satuan dan tujuan meminta 13 satuan. Jika x adalah aliran dari sumber menuju tujuan, persamaan simpulnya x=11 dan −x=−13. Matriks augmented-nya [1 | 11; −1 | −13]. Lakukan R₂←R₂+R₁: diperoleh [1 | 11; 0 | −2]. Baris kedua menyatakan 0=−2, sehingga sistem tidak konsisten. Secara langsung, persamaan pertama menuntut x=11, sedangkan persamaan kedua menuntut x=13. Verifikasi global: suplai bersih total adalah 11−13=−2≠0, sesuai dengan kontradiksi hasil eliminasi. Latihan: Sebuah jaringan keadaan tunak tanpa penyimpanan memiliki suplai 17 satuan di satu simpul dan permintaan 20 satuan di simpul lain. Jelaskan dengan menjumlahkan neraca mengapa tidak ada aliran yang dapat memenuhi model tersebut, lalu tuliskan bentuk baris kontradiksi yang diharapkan setelah eliminasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Kesimpulan konflik berlaku untuk model keadaan tunak yang memasukkan seluruh suplai, permintaan, kehilangan, dan pertukaran dengan lingkungan. Jika jaringan dapat menyimpan besaran, neraca harus memuat laju perubahan simpanan; jika terdapat kehilangan atau sumber yang belum dihitung, komponen tersebut harus ditambahkan. Tanpa penyesuaian itu, ketidakseimbangan dapat menunjukkan model yang tidak lengkap, bukan semata-mata keadaan fisik yang mustahil.</p>

  <h4>Keterkaitan</h4>
  <p>Pemeriksaan global ini menerapkan kombinasi persamaan dari Bab 3C dan memberi contoh sertifikat konflik yang dapat dibaca dari baris eselon, sebagai pendahulu pembahasan pada Bab 19F. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), §2.3 dan §2.4; David C. Lay, Steven R. Lay, Judi J. McDonald, Linear Algebra and Its Applications, 5th ed. (2016), §1.2 dan §1.5.</p>

  </details>

  <details>
  <summary><h3>E. Siklus dan keluarga aliran</h3></summary>

  <p><strong>Catatan:</strong> Pada siklus berarah, penambahan aliran yang sama pada setiap sisi siklus dapat mempertahankan neraca di setiap simpul. Kebebasan ini merupakan solusi homogen dan tidak menambah atau mengurangi suplai bersih dari luar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan sirkulasi pada siklus dengan solusi sistem homogen, menunjukkan bahwa solusi aliran umum merupakan gabungan solusi particular dan solusi homogen, serta mengenali batas parameter yang timbul dari syarat fisik.</p>

  <h4>Poin bahasan</h4>
  <p>Pada siklus yang orientasi sisi-sisinya searah putaran, tambahan aliran yang sama pada setiap sisi menghasilkan tambahan masuk dan keluar yang seimbang di setiap simpul; vektor tambahan tersebut berada dalam ruang nol matriks insidensi; jika ada solusi particular f₀, seluruh keluarga solusi dapat ditulis f=f₀+z dengan Az=0; satu siklus sederhana memberi satu parameter sirkulasi, sedangkan jaringan yang lebih rumit dapat memiliki beberapa arah sirkulasi independen; batas nonnegativitas dapat membatasi parameter meskipun persamaan homogen sendiri tidak membatasinya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk persamaan jaringan Af=b, solusi homogen adalah vektor z yang memenuhi Az=0. Pada siklus berarah dengan sisi yang berurutan, vektor z yang bernilai sama pada setiap sisi siklus dan nol pada sisi lain memenuhi Az=0. Jika f₀ memenuhi Af₀=b, maka f=f₀+z juga memenuhi Af=b. Vektor z menyatakan sirkulasi, yaitu perubahan aliran yang mempertahankan semua neraca simpul.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: tetapkan orientasi sisi dan tulis matriks insidensi A. Langkah 2: bentuk sistem homogen Az=0 untuk mencari perubahan aliran yang tidak mengubah suplai simpul. Langkah 3: lakukan eliminasi Gauss dan nyatakan solusi homogen dengan parameter bebas. Langkah 4: jika sistem Af=b memiliki solusi particular f₀, tulis solusi umumnya f=f₀+z. Langkah 5: verifikasi Az=0 dengan mengalikan matriks dan vektor; jika diperlukan, terapkan syarat f₀+z≥0 pada komponen-komponen aliran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tiga simpul membentuk siklus berarah dengan aliran x₁ dari simpul pertama ke kedua, x₂ dari simpul kedua ke ketiga, dan x₃ dari simpul ketiga kembali ke pertama. Tidak ada suplai atau permintaan luar, sehingga neracanya x₁−x₃=0, x₂−x₁=0, dan x₃−x₂=0. Matriks augmented-nya [1 0 −1 | 0; −1 1 0 | 0; 0 −1 1 | 0]. Lakukan R₂←R₂+R₁ dan R₃←R₃+R₂; hasilnya [1 0 −1 | 0; 0 1 −1 | 0; 0 0 0 | 0]. Maka x₁=x₃ dan x₂=x₃. Dengan t=x₃ diperoleh (x₁,x₂,x₃)=(t,t,t). Verifikasi: pada setiap simpul, aliran masuk dan keluar sama, sehingga semua neraca bernilai nol. Jika aliran harus nonnegatif, syarat tambahannya t≥0. Latihan: Empat sisi berorientasi berurutan membentuk satu siklus dengan tidak ada suplai luar. Tuliskan persamaan homogen untuk aliran pada keempat sisi dan tentukan bentuk keluarga solusi menggunakan satu parameter.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan dibatasi pada siklus kecil dan interpretasi ruang nol; tidak mencakup teori graf lengkap, kapasitas sisi, dinamika, atau optimasi aliran. Pada jaringan dengan beberapa siklus, banyaknya parameter sirkulasi ditentukan oleh hubungan linear antarbaris dan kolom matriks insidensi, sehingga tidak boleh ditentukan hanya dengan menghitung sisi secara terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Sirkulasi merupakan arah homogen sebagaimana dibahas pada Bab 8D. Jika solusi particular tersedia, keluarga seluruh aliran diperoleh dengan menambahkan elemen ruang nol, sehingga membentuk translasi seperti pada Bab 9C. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), §2.5, §2.6, dan §2.7; David C. Lay, Steven R. Lay, Judi J. McDonald, Linear Algebra and Its Applications, 5th ed. (2016), §1.5 dan §2.8.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Interpolasi sebagai pencarian koefisien linear</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedakan linearitas terhadap koefisien polinomial dari ketergantungan nonlinear terhadap titik input, serta membahas bagaimana data interpolasi berulang, kurang, atau berlebih memengaruhi konsistensi sistem.</p>

  <details>
  <summary><h3>A. Koefisien polinomial sebagai variabel</h3></summary>

  <p><strong>Catatan:</strong> Titik input dianggap sebagai data tetap. Karena itu, pangkat seperti t² menjadi bilangan yang diketahui pada setiap persamaan, sehingga persamaan tetap linear terhadap koefisien yang belum diketahui.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah informasi nilai fungsi pada titik-titik tertentu menjadi sistem persamaan linear dalam koefisien polinomial, serta menjelaskan mengapa kemunculan t² tidak membuat sistem tersebut nonlinear terhadap koefisien.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk model p(t)=a+bt+ct², variabel yang dicari ialah a, b, dan c, sedangkan setiap t yang diberikan merupakan konstanta; substitusi t=tᵢ menghasilkan persamaan a+b tᵢ+c tᵢ²=yᵢ yang linear terhadap a, b, dan c; susunan koefisien pada baris sistem ialah (1,tᵢ,tᵢ²), dengan ruas kanan yᵢ; banyak persamaan ditentukan oleh banyaknya data, tetapi banyak data saja tidak menjamin konsistensi ataupun keunikan solusi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Polinomial berderajat paling tinggi dua ditulis p(t)=a+bt+ct², dengan a,b,c∈ℝ. Data interpolasi berupa pasangan (tᵢ,yᵢ) yang menyatakan p(tᵢ)=yᵢ. Untuk titik input tetap tᵢ, persamaan kendalanya adalah a+b tᵢ+c tᵢ²=yᵢ; bentuk matriks bagi n data ialah A x=y, dengan x=(a,b,c)ᵀ dan baris ke-i pada A berupa (1,tᵢ,tᵢ²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: tetapkan bentuk model p(t)=a+bt+ct² dan nyatakan a,b,c sebagai variabel. Langkah 2: untuk setiap data (tᵢ,yᵢ), hitung bilangan tetap tᵢ². Langkah 3: susun persamaan a+b tᵢ+c tᵢ²=yᵢ. Langkah 4: kumpulkan persamaan menjadi A x=y; jangan memperlakukan tᵢ sebagai variabel yang dicari. Langkah 5: selesaikan atau klasifikasikan sistem dengan eliminasi baris, lalu periksa kembali setiap persamaan data.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Carilah koefisien p(t)=a+bt+ct² yang memenuhi p(0)=2, p(1)=5, dan p(3)=23. Substitusi data menghasilkan a=2, a+b+c=5, dan a+3b+9c=23. Matriks diperbesarnya ialah [1 0 0 | 2; 1 1 1 | 5; 1 3 9 | 23]. Operasi baris: R₂←R₂−R₁ dan R₃←R₃−R₁ menghasilkan [1 0 0 | 2; 0 1 1 | 3; 0 3 9 | 21]. Berikutnya R₃←R₃−3R₂ menghasilkan [1 0 0 | 2; 0 1 1 | 3; 0 0 6 | 12]. Maka c=2, b=1, dan a=2, sehingga p(t)=2+t+2t². Verifikasi: p(0)=2, p(1)=5, dan p(3)=2+3+18=23. Latihan: Susun dan selesaikan sistem koefisien polinomial derajat paling tinggi dua yang memenuhi p(−1)=4, p(1)=2, dan p(2)=11.</p>

  <h4>Batas Cakupan</h4>
  <p>Dalam sistem ini t bukan variabel solusi, melainkan input tetap yang digunakan untuk membentuk koefisien. Istilah “derajat paling tinggi dua” mengizinkan c=0, sehingga polinomial yang diperoleh dapat berderajat satu atau nol; bab ini tidak mengasumsikan bahwa derajatnya tepat dua.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menerapkan gagasan variabel dan persamaan linear pada koefisien, serta menjadi dasar bagi eliminasi pada Subbab B dan pembahasan konsistensi pada Subbab C–E. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), §2.2 dan §10.1; David C. Lay, Steven R. Lay, Judi J. McDonald, Linear Algebra and Its Applications, 5th ed. (2016), §1.1 dan §1.6.</p>

  </details>

  <details>
  <summary><h3>B. Menentukan polinomial derajat paling tinggi dua</h3></summary>

  <p><strong>Catatan:</strong> Setelah sistem koefisien diselesaikan, substitusi kembali ke setiap titik input asal memastikan bahwa koefisien yang ditemukan benar-benar membangun fungsi yang diminta.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan sistem koefisien dengan eliminasi baris, membaca nilai koefisien dari bentuk eselon, dan memverifikasi polinomial hasil terhadap seluruh data yang diberikan.</p>

  <h4>Poin bahasan</h4>
  <p>Urutan variabel harus ditetapkan secara konsisten, misalnya (a,b,c), agar setiap kolom matriks memiliki makna yang jelas; tiga titik input berbeda dapat menghasilkan tiga persamaan yang menentukan satu kandidat polinomial, tetapi keterbedaan titik tetap perlu disertai pemeriksaan sistem; eliminasi baris mempertahankan himpunan solusi ketika dilakukan dengan operasi baris elementer; solusi koefisien diterjemahkan kembali menjadi p(t), lalu diuji dengan evaluasi langsung pada setiap titik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk p(t)=a+bt+ct², vektor koefisiennya adalah x=(a,b,c)ᵀ. Sistem data dapat ditulis A x=y dengan baris A berbentuk (1,tᵢ,tᵢ²). Solusi tunggal x menentukan tepat satu polinomial dalam model tersebut; jika sistem tidak konsisten, tidak ada polinomial model yang memenuhi semua data, sedangkan jika terdapat variabel bebas, ada lebih dari satu polinomial yang memenuhi data.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: tulis persamaan data dalam urutan koefisien a,b,c. Langkah 2: bentuk matriks diperbesar [A|y]. Langkah 3: lakukan operasi baris elementer sampai memperoleh bentuk eselon atau bentuk eselon baris tereduksi. Langkah 4: tentukan nilai a,b,c melalui substitusi balik atau pembacaan langsung. Langkah 5: susun p(t)=a+bt+ct² dan hitung p(tᵢ) untuk setiap data; hasil harus sama dengan yᵢ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tentukan polinomial derajat paling tinggi dua yang memenuhi p(−1)=4, p(0)=1, dan p(2)=7. Substitusi memberi a−b+c=4, a=1, dan a+2b+4c=7. Dengan urutan persamaan a=1, a−b+c=4, a+2b+4c=7, matriks diperbesar ialah [1 0 0 | 1; 1 −1 1 | 4; 1 2 4 | 7]. Operasi R₂←R₂−R₁ dan R₃←R₃−R₁ menghasilkan [1 0 0 | 1; 0 −1 1 | 3; 0 2 4 | 6]. Operasi R₃←R₃+2R₂ menghasilkan [1 0 0 | 1; 0 −1 1 | 3; 0 0 6 | 12]. Jadi c=2, −b+c=3 sehingga b=−1, dan a=1. Polinomialnya p(t)=1−t+2t². Verifikasi: p(−1)=1+1+2=4, p(0)=1, dan p(2)=1−2+8=7. Latihan: Tentukan polinomial derajat paling tinggi dua yang memenuhi p(−2)=9, p(1)=3, dan p(3)=11; gunakan urutan koefisien (a,b,c) dan verifikasi ketiga nilai.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menggunakan eliminasi baris dan substitusi langsung, bukan rumus determinan Vandermonde. Keberadaan dan keunikan solusi ditentukan dari sistem yang terbentuk; pembahasan teori polinomial umum berada di luar cakupan bab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menerapkan eliminasi sistem koefisien dari Subbab A dan menyiapkan pembacaan variabel bebas pada Subbab D serta pemeriksaan data tambahan pada Subbab E. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), §2.2, §2.3, dan §10.1; David C. Lay, Steven R. Lay, Judi J. McDonald, Linear Algebra and Its Applications, 5th ed. (2016), §1.2 dan §1.5.</p>

  </details>

  <details>
  <summary><h3>C. Titik berulang dengan nilai sama atau berbeda</h3></summary>

  <p><strong>Catatan:</strong> Mengulang input dengan keluaran yang sama tidak menambahkan kendala baru. Mengulang input dengan keluaran berbeda menimbulkan kontradiksi, sebab satu fungsi tidak dapat memiliki dua nilai berbeda pada input yang sama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi kendala interpolasi yang redundan dan membedakannya dari kendala yang membuat sistem tidak konsisten, termasuk dengan membaca baris nol atau baris kontradiksi setelah eliminasi.</p>

  <h4>Poin bahasan</h4>
  <p>Dua data dengan input t₀ yang sama memberikan ruas kiri koefisien yang sama; apabila keluarannya sama, persamaan yang diulang merupakan kendala redundan; apabila keluarannya berbeda, pengurangan kedua persamaan menghasilkan 0=k dengan k≠0, sehingga sistem tidak memiliki solusi; redundansi tidak menambah jumlah informasi independen dan tidak boleh dihitung sebagai titik input baru.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap fungsi p, nilai p(t₀) tunggal. Karena itu, dua kendala p(t₀)=u dan p(t₀)=v kompatibel jika dan hanya jika u=v. Dalam bentuk koefisien a+bt₀+ct₀²=u dan a+bt₀+ct₀²=v, pengurangan persamaan menghasilkan 0=u−v.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: bandingkan input pada setiap pasangan data sebelum menghitung banyaknya titik. Langkah 2: jika input sama, bandingkan keluarannya. Langkah 3: untuk keluaran sama, pertahankan satu persamaan saja atau tandai persamaan lainnya sebagai redundan. Langkah 4: untuk keluaran berbeda, kurangkan persamaan; hasil 0=u−v dengan u−v≠0 membuktikan ketidakkonsistenan. Langkah 5: jika diperlukan, konfirmasikan kesimpulan melalui baris matriks diperbesar berbentuk [0 0 0 | k], dengan k≠0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Pertimbangkan data p(2)=5 dan p(2)=5 untuk p(t)=a+bt+ct². Persamaannya ialah a+2b+4c=5 dan a+2b+4c=5. Matriks diperbesar [1 2 4 | 5; 1 2 4 | 5] setelah operasi R₂←R₂−R₁ menjadi [1 2 4 | 5; 0 0 0 | 0]. Baris kedua adalah identitas 0=0, sehingga data kedua redundan. Jika data kedua diganti menjadi p(2)=6, maka pengurangan persamaan a+2b+4c=6 dari a+2b+4c=5 menghasilkan 0=−1; matriksnya memiliki baris [0 0 0 | 1] setelah eliminasi. Jadi data dengan keluaran berbeda tidak konsisten dan tidak ada polinomial yang memenuhinya. Latihan: Tentukan apakah pasangan data p(−3)=8 dan p(−3)=8 redundan atau tidak konsisten; lalu lakukan klasifikasi yang sama untuk pasangan p(−3)=8 dan p(−3)=10.</p>

  <h4>Batas Cakupan</h4>
  <p>Data berulang tidak boleh diperlakukan sebagai titik input independen. Pembahasan ini menguji kompatibilitas nilai pada input yang sama, bukan kesesuaian suatu polinomial dengan titik-titik input yang berbeda.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menerapkan konsep redundansi dan konsistensi sistem serta menghubungkannya dengan baris identitas dan baris kontradiksi dalam eliminasi. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), §2.2 dan §3.3; David C. Lay, Steven R. Lay, Judi J. McDonald, Linear Algebra and Its Applications, 5th ed. (2016), §1.2 dan §1.5.</p>

  </details>

  <details>
  <summary><h3>D. Terlalu sedikit titik untuk koefisien</h3></summary>

  <p><strong>Catatan:</strong> Keluarga fungsi muncul karena jumlah kendala independen belum cukup untuk menentukan semua koefisien secara tunggal, bukan karena koefisien tidak dapat diperlakukan secara linear.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali variabel bebas pada sistem koefisien, menyatakan seluruh solusi dengan parameter, dan menuliskan keluarga polinomial yang memenuhi data tanpa mengklaim keunikan yang tidak didukung sistem.</p>

  <h4>Poin bahasan</h4>
  <p>Model berderajat paling tinggi dua memiliki tiga koefisien, tetapi jumlah kendala yang lebih sedikit dapat meninggalkan satu atau lebih variabel bebas; banyaknya persamaan saja tidak cukup untuk menentukan banyaknya parameter karena persamaan mungkin bergantung satu sama lain; parameterisasi harus mencakup seluruh solusi sistem, bukan hanya memilih satu nilai khusus; setiap anggota keluarga perlu memenuhi semua data yang diberikan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Variabel bebas adalah variabel koefisien yang kolomnya tidak memuat pivot setelah eliminasi. Jika parameter bebas diberi nama s∈ℝ, maka seluruh solusi dinyatakan sebagai fungsi s. Sebagai contoh, data p(−2)=4 dan p(1)=7 untuk p(t)=a+bt+ct² menghasilkan dua kendala bagi tiga koefisien; parameterisasi harus tetap memuat semua pasangan koefisien yang memenuhi kedua kendala tersebut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: bentuk sistem A(a,b,c)ᵀ=y dari data. Langkah 2: lakukan eliminasi dan identifikasi kolom pivot serta kolom bebas. Langkah 3: beri parameter pada setiap variabel bebas. Langkah 4: nyatakan variabel pivot sebagai fungsi parameter tersebut. Langkah 5: substitusikan parameterisasi ke p(t)=a+bt+ct² dan verifikasi pada setiap titik data. Jangan menyatakan solusi tunggal apabila masih terdapat parameter bebas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Carilah seluruh polinomial p(t)=a+bt+ct² yang memenuhi p(−2)=4 dan p(1)=7. Persamaan datanya ialah a−2b+4c=4 dan a+b+c=7. Matriks diperbesar [1 −2 4 | 4; 1 1 1 | 7]. Operasi R₂←R₂−R₁ menghasilkan [1 −2 4 | 4; 0 3 −3 | 3]. Baris kedua memberi b−c=1, jadi b=1+c. Substitusi ke baris pertama memberi a−2(1+c)+4c=4, sehingga a=6−2c. Dengan c=s, s∈ℝ, seluruh keluarga ialah p(t)=6−2s+(1+s)t+st². Verifikasi: p(−2)=6−2s−2(1+s)+4s=4 dan p(1)=6−2s+1+s+s=7 untuk setiap s. Latihan: Tuliskan seluruh polinomial derajat paling tinggi dua yang memenuhi p(−1)=2 dan p(2)=8 dalam bentuk parameter bebas, lalu verifikasi kedua kendalanya.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas parameterisasi solusi pada model polinomial berderajat paling tinggi dua. Tidak boleh memilih satu anggota keluarga sebagai jawaban tunggal tanpa syarat tambahan, dan tidak dibahas pemilihan model berdasarkan kriteria di luar kendala interpolasi.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menghubungkan variabel bebas dengan bentuk seluruh solusi sistem dan menyiapkan perbandingan antara data yang kurang dan data tambahan pada Subbab E. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), §2.2, §3.2, dan §3.5; David C. Lay, Steven R. Lay, Judi J. McDonald, Linear Algebra and Its Applications, 5th ed. (2016), §1.5.</p>

  </details>

  <details>
  <summary><h3>E. Data tambahan yang menguji model derajat</h3></summary>

  <p><strong>Catatan:</strong> Titik pemeriksa menguji apakah data tambahan cocok dengan model berderajat paling tinggi dua yang telah ditentukan. Ketidakcocokan berarti model yang dibatasi tersebut tidak memenuhi seluruh data; derajat model tidak boleh dinaikkan secara diam-diam.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan polinomial kandidat untuk menguji data tambahan, membedakan data yang konsisten dari yang tidak konsisten, serta menjelaskan bahwa titik pemeriksa dapat menolak model yang telah ditetapkan.</p>

  <h4>Poin bahasan</h4>
  <p>Tiga data yang menentukan satu kandidat tidak otomatis menjamin kecocokan dengan data lain; nilai prediksi pada input tambahan dihitung dari koefisien kandidat yang sudah diperoleh; jika nilai prediksi sama dengan data tambahan, data tersebut konsisten dengan kandidat; jika berbeda, tidak ada polinomial berderajat paling tinggi dua yang memenuhi seluruh data tersebut apabila tiga data awal telah menentukan kandidat secara tunggal; hasil penolakan tidak dengan sendirinya menentukan model pengganti.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan data awal menghasilkan satu polinomial kandidat p(t)=a+bt+ct². Untuk data tambahan (t₄,y₄), uji konsistensi dilakukan dengan membandingkan p(t₄) dan y₄. Data tambahan cocok jika p(t₄)=y₄; jika tidak, kandidat tidak memenuhi himpunan data lengkap dalam model yang dipilih.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: selesaikan sistem dari data awal dan pastikan apakah kandidatnya tunggal. Langkah 2: substitusikan input tambahan t₄ ke p(t)=a+bt+ct² untuk menghitung nilai prediksi. Langkah 3: bandingkan hasil itu dengan y₄. Langkah 4: nyatakan data tambahan konsisten dengan kandidat jika p(t₄)=y₄, dan tidak konsisten jika p(t₄)≠y₄. Langkah 5: bila terdapat lebih dari satu data tambahan, ulangi pemeriksaan untuk setiap pasangan input-nilai tanpa mengubah model.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tiga data p(0)=2, p(1)=0, dan p(2)=0 menghasilkan kandidat. Dari p(0)=2 diperoleh a=2. Persamaan lainnya ialah a+b+c=0 dan a+2b+4c=0; setelah a=2 disubstitusikan, didapat b+c=−2 dan 2b+4c=−2. Kurangkan dua kali persamaan pertama dari persamaan kedua: 2c=2, sehingga c=1 dan b=−3. Jadi p(t)=2−3t+t². Untuk data tambahan pada t=4, prediksi p(4)=2−12+16=6. Data p(4)=6 konsisten dengan kandidat, sedangkan data p(4)=7 tidak konsisten karena persamaan tambahan a+4b+16c=7, setelah a=2, b=−3, dan c=1 disubstitusikan, menghasilkan 6=7. Karena tiga titik awal telah menentukan kandidat secara tunggal, tidak ada polinomial berderajat paling tinggi dua yang memenuhi keempat data pada kasus kedua. Latihan: Tentukan apakah data p(−2)=3, p(0)=−1, p(1)=0, dan p(3)=14 konsisten dengan satu polinomial berderajat paling tinggi dua; selesaikan tiga data pertama, lalu uji data keempat.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya menguji kecocokan data tambahan terhadap model berderajat paling tinggi dua yang ditetapkan. Tidak dilakukan peningkatan derajat polinomial, pemilihan model alternatif, atau regresi; setiap perubahan model harus dinyatakan secara eksplisit sebagai masalah baru.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini memanfaatkan penyelesaian sistem koefisien pada Subbab B dan memperluas pemeriksaan konsistensi ke data yang tidak digunakan untuk membentuk kandidat. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), §2.2 dan §10.1; David C. Lay, Steven R. Lay, Judi J. McDonald, Linear Algebra and Its Applications, 5th ed. (2016), §1.6.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Hitungan eksak, pembulatan, dan residu</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedakan perhitungan eksak dari perhitungan dengan data atau hasil hampiran. Fokusnya adalah menjaga makna angka selama eliminasi, menafsirkan residu dengan tepat, dan mengenali kapan suatu sistem tidak memiliki solusi eksak. Bab ini bukan pengganti analisis numerik tentang galat pembulatan, kestabilan algoritme, atau pemilihan toleransi.</p>

  <details>
  <summary><h3>A. Pecahan rasional dan persamaan eksak</h3></summary>

  <p><strong>Catatan:</strong> Sebelum menghitung, tetapkan apakah setiap angka merupakan nilai eksak atau hasil pembulatan. Angka desimal berhingga dapat menyatakan bilangan rasional eksak, sedangkan angka yang sama juga dapat dipakai sebagai hampiran terhadap nilai lain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan eliminasi dengan pecahan rasional tanpa pembulatan prematur, membedakan nilai eksak dari nilai hampiran, dan memeriksa hasil dengan substitusi ke persamaan semula.</p>

  <h4>Poin bahasan</h4>
  <p>Pecahan rasional ditulis sebagai p/q dengan p,q bilangan bulat dan q≠0, lalu direduksi dengan membagi pembilang serta penyebut oleh faktor persekutuan terbesar; desimal berhingga seperti 0,5 dapat merupakan nilai eksak yang sama dengan 1/2, sedangkan desimal berulang seperti 0,333… menyatakan 1/3; desimal berhingga 0,333 berbeda dari 1/3 jika keduanya diperlakukan sebagai bilangan eksak; pembulatan pada tahap antara dapat mengubah koefisien, solusi, atau residu sistem.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan rasional eksak adalah bilangan yang dapat ditulis p/q dengan p,q∈ℤ dan q≠0. Notasi 1/3 menyatakan nilai tepat, sedangkan 0,333 menyatakan 333/1000 jika dianggap eksak; keduanya tidak sama. Jika 0,333 digunakan sebagai hampiran untuk 1/3, selisihnya adalah 1/3−333/1000=1/3000.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan lebih dahulu status setiap data sebagai nilai eksak atau hampiran; tulis bilangan rasional dalam bentuk pecahan dan sederhanakan pecahan setelah operasi yang diperlukan; lakukan operasi baris elementer dengan aritmetika rasional, misalnya Rᵢ←Rᵢ−cRⱼ; hindari mengubah pecahan menjadi desimal selama eliminasi apabila nilai eksak diperlukan; setelah memperoleh solusi, substitusikan kembali ke persamaan semula; bulatkan hanya pada tahap akhir jika soal meminta jumlah digit tertentu, dan nyatakan aturan pembulatannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Selesaikan sistem 2x+y=1 dan x−y=1/3 dengan aritmetika eksak. Matriks augmentasinya adalah [2  1 | 1; 1  −1 | 1/3]. Tukar baris pertama dengan baris kedua: [1  −1 | 1/3; 2  1 | 1]. Lakukan R₂←R₂−2R₁: [1  −1 | 1/3; 0  3 | 1/3]. Dari baris kedua, 3y=1/3 sehingga y=1/9. Substitusikan ke baris pertama: x−1/9=1/3, jadi x=4/9. Hasilnya (x,y)=(4/9,1/9). Verifikasi: 2(4/9)+1/9=1 dan 4/9−1/9=1/3. Jika ruas kanan persamaan kedua diganti dengan 0,333 yang dianggap eksak, sistemnya berubah dan solusinya bukan lagi pasangan tersebut.<br>Latihan: Selesaikan secara eksak sistem 3u−v=2 dan u+2v=1/2. Pertahankan pecahan selama eliminasi, lalu verifikasi kedua persamaan dengan substitusi.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas aritmetika eksak dan pembedaan nilai eksak dari hampiran, bukan teknik untuk mengendalikan semua bentuk galat pembulatan pada perangkat komputasi. Desimal berhingga tidak otomatis merupakan hampiran: maknanya ditentukan oleh cara data diberikan dan konteks soal.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan operasi baris dan pemeriksaan solusi yang telah dibahas pada bab-bab sebelumnya; pembedaan nilai eksak dan hampiran menjadi dasar untuk memahami residu pada Subbab B. Sumber: Gilbert Strang, Introduction to Linear Algebra, edisi ke-5 (2016), §2.2 dan §2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, Linear Algebra and Its Applications, edisi ke-5 (2016), §1.2 dan §1.5.</p>

  </details>

  <details>
  <summary><h3>B. Residu bukan galat solusi</h3></summary>

  <p><strong>Catatan:</strong> Residu dan galat solusi adalah besaran yang berbeda. Residu berada di ruang persamaan, sedangkan galat berada di ruang variabel; karena itu, ukuran kecil pada salah satunya tidak dengan sendirinya memastikan ukuran kecil pada yang lain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung residu suatu kandidat, membedakannya dari galat terhadap solusi eksak, serta menjelaskan mengapa kedua besaran tersebut tidak boleh disamakan.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk sistem Ax=b dan kandidat x̂, residu didefinisikan sebagai r=Ax̂−b; jika solusi eksak x diketahui, galat solusi didefinisikan sebagai e=x̂−x; untuk A berukuran m×n, residu berada di ℝᵐ sedangkan galat berada di ℝⁿ; residu mengukur ketidakcocokan kandidat terhadap persamaan, sementara galat mengukur perbedaan kandidat dari solusi; penilaian besar-kecilnya residu perlu memperhatikan skala data dan tidak langsung menentukan besar-kecilnya galat.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan A∈ℝᵐˣⁿ, b∈ℝᵐ, dan x̂∈ℝⁿ. Residu kandidat adalah r=Ax̂−b∈ℝᵐ. Jika sistem memiliki solusi eksak x∈ℝⁿ, galat solusi adalah e=x̂−x∈ℝⁿ. Dengan definisi ini, berlaku r=A(x̂−x)=Ae apabila Ax=b. Residu dan galat dapat memiliki ukuran ruang yang berbeda, sehingga keduanya bukan objek yang sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan A, b, dan kandidat x̂; hitung y=Ax̂ menggunakan perkalian matriks-vektor; hitung residu r=y−b, dengan tanda yang konsisten terhadap definisi yang dipilih; jika solusi eksak x tersedia, hitung galat e=x̂−x secara terpisah; laporkan komponen dan, bila diperlukan, norma residu serta norma galat dengan menyebutkan normanya; jangan menyimpulkan besar galat hanya dari residu tanpa informasi tambahan tentang A dan skalanya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Pertimbangkan A=[2  1; 1  1], b=[5; 3], dengan solusi eksak x=[2; 1]. Ambil kandidat x̂=[2,1; 0,8]. Hitung Ax̂=[2(2,1)+0,8; 2,1+0,8]=[5; 2,9]. Maka r=Ax̂−b=[0; −0,1]. Galatnya e=x̂−x=[0,1; −0,2]. Verifikasi: Ae=[2(0,1)−0,2; 0,1−0,2]=[0; −0,1]=r. Residu memiliki dua komponen, dan pada contoh ini tidak sama dengan galatnya.<br>Latihan: Untuk A=[1  2; 3  −1], b=[4; 2], solusi eksak x=[8/7; 10/7], dan kandidat x̂=[1; 1,5], hitung residu r=Ax̂−b serta galat e=x̂−x. Periksa hubungan r=Ae.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memperkenalkan perbedaan konseptual antara residu dan galat, tetapi tidak mengembangkan analisis bilangan kondisi yang menghubungkan keduanya secara kuantitatif. Angka residu yang kecil harus ditafsirkan dengan memperhatikan skala persamaan dan konteks pengukuran.</p>

  <h4>Keterkaitan</h4>
  <p>Residu dihitung dengan operasi Ax−b, sehingga berkaitan langsung dengan pemeriksaan kandidat solusi dan perkalian matriks-vektor; pembahasan ini menjadi landasan untuk membedakan solusi eksak dari pendekatan pada Subbab E. Sumber: Gilbert Strang, Introduction to Linear Algebra, edisi ke-5 (2016), §2.4 dan §11.1; David C. Lay, Steven R. Lay, Judi J. McDonald, Linear Algebra and Its Applications, edisi ke-5 (2016), §1.4 dan §1.6.</p>

  </details>

  <details>
  <summary><h3>C. Pivot kecil dan kebutuhan pertukaran numerik</h3></summary>

  <p><strong>Catatan:</strong> Dalam aritmetika eksak, setiap pivot tak nol dapat digunakan untuk eliminasi. Pada data hampiran, pembagian oleh pivot yang sangat kecil dapat memperbesar pengaruh galat pembulatan; pertukaran baris dapat memperbaiki keadaan praktis tanpa mengubah solusi sistem.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan pivot kecil dari pivot nol, mengenali bahwa keduanya memiliki makna berbeda, dan menjelaskan alasan pertukaran baris ketika menghitung dengan data hampiran.</p>

  <h4>Poin bahasan</h4>
  <p>Pivot tak nol sah digunakan dalam eliminasi eksak, sedangkan pivot nol mengharuskan pencarian baris lain atau penataan ulang pivot; pivot kecil bukan bukti bahwa matriks singular; pembagian dengan pivot kecil dapat menghasilkan pengali eliminasi besar dan memperkuat dampak pembulatan; pertukaran baris tidak mengubah himpunan solusi; pemilihan pivot dalam komputasi numerik mempertimbangkan ukuran relatif elemen kolom, bukan sekadar apakah elemen itu nol.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pivot adalah elemen utama yang digunakan untuk meniadakan elemen lain pada kolomnya dalam suatu tahap eliminasi. Pivot kecil berarti nilai tak nol yang kecil relatif terhadap skala elemen terkait; istilah ini tidak memiliki ambang universal tanpa konteks. Pivot nol tidak dapat menjadi pembagi, sedangkan pivot kecil tetap dapat digunakan secara eksak, meskipun mungkin tidak bijaksana secara numerik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada kolom pivot k, pilih baris p dengan elemen aₚₖ sebagai calon pivot; jika aₖₖ=0, tukar baris k dengan baris yang memiliki elemen tak nol pada kolom tersebut, jika ada; jika aₖₖ tak nol tetapi kecil dibandingkan elemen lain pada kolom, pertimbangkan pertukaran baris untuk memakai elemen yang lebih besar sebagai pivot; setelah memilih pivot, hitung pengali mᵢ=aᵢₖ/aₖₖ dan lakukan Rᵢ←Rᵢ−mᵢRₖ; bandingkan ukuran pengali dan hasil antara, tetapi jangan menetapkan toleransi atau kesimpulan singularitas tanpa dasar yang sesuai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Selesaikan 0,002x+y=1 dan x+2y=4. Tanpa pertukaran, matriks augmentasinya [0,002  1 | 1; 1  2 | 4]. Pengali untuk meniadakan elemen pertama baris kedua adalah m=1/0,002=500. Hasil eliminasi R₂←R₂−500R₁ adalah [0,002  1 | 1; 0  −498 | −496], sehingga y=496/498=248/249 dan x=500/249. Dengan pertukaran baris, matriksnya menjadi [1  2 | 4; 0,002  1 | 1]. Lakukan R₂←R₂−0,002R₁, sehingga diperoleh [1  2 | 4; 0  0,996 | 0,992]. Maka y=0,992/0,996=248/249 dan x=4−2(248/249)=500/249. Kedua urutan menghasilkan solusi yang sama; pertukaran menghindari pengali sebesar 500 pada langkah pertama. Verifikasi: 0,002(500/249)+248/249=1 dan 500/249+2(248/249)=4.<br>Latihan: Untuk sistem 0,004u+v=1 dan u−v=2, tulis langkah eliminasi tanpa pertukaran dan dengan pertukaran baris, lalu bandingkan pengali yang digunakan serta solusi yang diperoleh.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menjelaskan alasan dasar pertukaran baris pada perhitungan hampiran, bukan analisis kestabilan menyeluruh atau algoritme pemilihan pivot untuk perangkat lunak. Tidak ada ambang pivot kecil yang berlaku universal; penilaiannya bergantung pada skala dan ketelitian data.</p>

  <h4>Keterkaitan</h4>
  <p>Pertukaran baris merupakan operasi baris elementer yang mempertahankan himpunan solusi; subbab ini membedakan pertimbangan numerik dalam memilih pivot dari persoalan pivot nol dan struktur pivot pada eliminasi eksak. Sumber: Gilbert Strang, Introduction to Linear Algebra, edisi ke-5 (2016), §2.2, §2.3, dan §11.1; David C. Lay, Steven R. Lay, Judi J. McDonald, Linear Algebra and Its Applications, edisi ke-5 (2016), §1.2 dan §2.8.</p>

  </details>

  <details>
  <summary><h3>D. Data hampir redundan berbeda dari data identik</h3></summary>

  <p><strong>Catatan:</strong> Dalam sistem eksak, selisih sekecil apa pun yang tidak nol tetap merupakan selisih. Keputusan untuk memperlakukan dua data sebagai setara hanya dapat dibuat dengan mempertimbangkan ketidakpastian pengukuran atau aturan toleransi yang dinyatakan secara terpisah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan persamaan yang benar-benar redundan dari persamaan yang hanya hampir merupakan kelipatan persamaan lain, serta memahami bahwa perubahan kecil pada koefisien dapat mengubah struktur dan solusi sistem.</p>

  <h4>Poin bahasan</h4>
  <p>Dua persamaan redundan secara eksak jika satu persamaan merupakan kelipatan yang tepat dari persamaan lain, termasuk ruas kanannya; koefisien yang hampir sebanding tidak membuat persamaan identik; pengurangan baris dapat menyingkap selisih tak nol yang menentukan solusi; dalam aritmetika eksak, selisih tak nol tidak boleh dibuang hanya karena kecil; pada data pengukuran, keputusan penggabungan memerlukan informasi ketidakpastian dan aturan yang dinyatakan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua baris persamaan aᵀx=c dan dᵀx=f redundan satu terhadap yang lain jika terdapat skalar λ sehingga d=λa dan f=λc. Kedekatan numerik antara d dan λa tidak sama dengan kesamaan eksak. Rank sistem eksak ditentukan oleh hubungan linear yang tepat di antara baris, bukan oleh kedekatan yang belum disertai toleransi terdefinisi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun persamaan dalam matriks augmentasi [A|b]; bandingkan baris koefisien dan ruas kanan dengan menguji apakah terdapat faktor skalar yang menghasilkan kesamaan tepat; jika dua baris tampak hampir sebanding, kalikan satu baris dengan faktor yang sesuai lalu kurangkan untuk menampilkan selisihnya; pertahankan setiap selisih tak nol dalam analisis eksak; jika angka berasal dari pengukuran, nyatakan ketidakpastian atau kriteria toleransi sebelum memutuskan bahwa selisih dapat diabaikan; periksa kembali konsistensi sistem setelah operasi baris.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Selesaikan x+z=3 dan 2x+2,002z=6,004. Matriks augmentasinya [1  1 | 3; 2  2,002 | 6,004]. Lakukan R₂←R₂−2R₁: [1  1 | 3; 0  0,002 | 0,004]. Baris kedua memberikan 0,002z=0,004, sehingga z=2. Baris pertama kemudian memberikan x=1. Jadi solusinya (x,z)=(1,2). Baris kedua bukan tepat dua kali baris pertama, sebab koefisien z dan ruas kanan memiliki selisih tak nol setelah pengurangan. Verifikasi: 1+2=3 dan 2(1)+2,002(2)=6,004.<br>Latihan: Tentukan apakah persamaan 3p−q=5 dan 6p−2,004q=10,006 saling redundan secara eksak. Kurangkan kelipatan yang sesuai dari persamaan kedua dan jelaskan kesimpulan tentang himpunan solusi sistem.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membedakan kesamaan eksak dari kedekatan numerik, tetapi tidak menetapkan toleransi untuk data hasil pengukuran. Jika data memiliki ketidakpastian, ketidakpastian tersebut harus disertakan sebelum persamaan digabungkan atau selisihnya dianggap dapat diabaikan.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini memperjelas konsep baris redundan dan operasi baris elementer; pengujian hubungan tepat di antara baris juga berkaitan dengan pivot dan rank dalam eliminasi. Sumber: Gilbert Strang, Introduction to Linear Algebra, edisi ke-5 (2016), §2.3 dan §3.2; David C. Lay, Steven R. Lay, Judi J. McDonald, Linear Algebra and Its Applications, edisi ke-5 (2016), §1.5, §2.8, dan §2.9.</p>

  </details>

  <details>
  <summary><h3>E. Ketidakcocokan data dan batas solusi eksak</h3></summary>

  <p><strong>Catatan:</strong> Mengganti tuntutan solusi eksak dengan pencarian pendekatan berarti merumuskan masalah yang berbeda. Perubahan tujuan itu harus dinyatakan secara terbuka, bukan dilakukan dengan menyebut suatu nilai kompromi sebagai solusi sistem semula.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji konsistensi sistem, menyatakan dengan tepat ketika tidak ada solusi eksak, dan membedakan kesimpulan tersebut dari pencarian pendekatan yang memerlukan tujuan tambahan.</p>

  <h4>Poin bahasan</h4>
  <p>Sistem konsisten jika terdapat sekurang-kurangnya satu vektor x yang memenuhi Ax=b; baris berbentuk [0 … 0 | c] dengan c≠0 menunjukkan kontradiksi dan berarti sistem tidak konsisten; data hampiran atau bising dapat membuat persamaan yang diberikan tidak memiliki solusi bersama secara eksak; pendekatan memerlukan kriteria yang dinyatakan, misalnya ukuran residu yang hendak diminimalkan; nilai kompromi yang tampak wajar tidak otomatis menjadi solusi sistem eksak.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Sistem Ax=b disebut konsisten jika ada x sehingga Ax=b, dan tidak konsisten jika tidak ada x yang memenuhi seluruh persamaan. Residu untuk kandidat x̂ adalah r=Ax̂−b. Masalah pendekatan menentukan x̂ menurut tujuan tambahan yang dinyatakan, misalnya meminimalkan norma residu ‖Ax̂−b‖₂; hasil pendekatan tersebut tidak harus memenuhi Ax̂=b.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bentuk matriks augmentasi [A|b] dari sistem; lakukan eliminasi menggunakan operasi baris elementer; periksa apakah muncul baris [0 … 0 | c] dengan c≠0; jika baris kontradiksi muncul, simpulkan bahwa sistem tidak memiliki solusi eksak; jika tidak muncul, tentukan solusi atau keluarga solusi sesuai variabel pivot dan variabel bebas; apabila data tidak konsisten tetapi diperlukan suatu pendekatan, nyatakan fungsi tujuan dan ukuran residu yang dipilih sebelum menyelesaikan masalah pendekatan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Periksa sistem x+y=2 dan x+y=2,3. Matriks augmentasinya [1  1 | 2; 1  1 | 2,3]. Lakukan R₂←R₂−R₁: [1  1 | 2; 0  0 | 0,3]. Baris kedua menyatakan 0=0,3, suatu kontradiksi; karena itu sistem tidak memiliki solusi eksak. Pasangan x=1, y=1 memenuhi persamaan pertama, tetapi jumlahnya 2, bukan 2,3, sehingga bukan solusi sistem. Verifikasi juga bahwa tidak ada pasangan yang dapat membuat dua ruas kiri yang sama bernilai sekaligus 2 dan 2,3.<br>Latihan: Uji konsistensi sistem 2a−b=1, 4a−2b=2, dan 6a−3b=3,5 dengan eliminasi baris. Jika tidak konsisten, tunjukkan baris yang menghasilkan kontradiksi dan jelaskan mengapa memilih satu nilai kompromi memerlukan perumusan tujuan tambahan.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membatasi pembahasan pada konsistensi dan perbedaan antara solusi eksak dengan pendekatan. Penurunan metode kuadrat terkecil, proyeksi, dan pemilihan fungsi tujuan untuk data bising memerlukan pembahasan tersendiri tentang hasil kali dalam dan pendekatan.</p>

  <h4>Keterkaitan</h4>
  <p>Kriteria konsistensi melalui baris kontradiksi mengikuti eliminasi matriks augmentasi dan berkaitan dengan ruang kolom; pembedaan solusi eksak dan pendekatan melanjutkan pembahasan residu pada Subbab B. Sumber: Gilbert Strang, Introduction to Linear Algebra, edisi ke-5 (2016), §2.4, §3.1, dan §3.2; David C. Lay, Steven R. Lay, Judi J. McDonald, Linear Algebra and Its Applications, edisi ke-5 (2016), §1.3, §1.4, dan §1.5.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Diagnosis eliminasi dan kelengkapan jawaban</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguji hasil kerja yang sengaja memuat kesalahan, bukan mencetak ulang katalog aturan dari Bab 1–17. Fokusnya ialah menemukan sumber kesalahan, memperbaiki klaim yang tidak sah, dan membedakan solusi yang benar dari jawaban yang lengkap.</p>

  <details>
  <summary><h3>A. Operasi baris yang kehilangan konstanta</h3></summary>

  <p><strong>Catatan:</strong> Audit dimulai dari langkah pertama yang tidak ekuivalen agar koreksi tidak menutupi sumber kesalahan. Setiap operasi baris harus diterapkan pada seluruh entri baris, termasuk ruas kanan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan langkah pertama dalam jejak eliminasi yang tidak ekuivalen, menjelaskan mengapa konstanta harus ikut dioperasikan, dan memperbaiki hasil tanpa mengubah sistem secara tidak sah.</p>

  <h4>Poin bahasan</h4>
  <p>Audit jejak dilakukan berurutan dari sistem awal dan membandingkan setiap baris baru dengan operasi yang dinyatakan; baris matriks diperbesar mewakili seluruh persamaan sehingga operasi pada koefisien wajib diterapkan pula pada ruas kanan; kesalahan pada konstanta dapat mengubah himpunan solusi meskipun koefisien tampak telah dieliminasi dengan benar; koreksi minimal ialah menghitung ulang baris yang pertama kali salah, lalu meneruskan eliminasi dari sistem yang telah dikoreksi; substitusi ke sistem awal digunakan untuk menguji kandidat hasil akhir.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Sistem dengan matriks koefisien \(A\), vektor peubah \(x\), dan ruas kanan \(b\) ditulis \(Ax=b\). Matriks diperbesarnya adalah \([A\mid b]\); setiap baris memuat koefisien semua peubah dan konstanta persamaan terkait. Operasi \(R_i\leftarrow R_i+cR_j\) berarti setiap entri pada baris \(i\), termasuk entri ruas kanan, diganti dengan entri lama ditambah \(c\) kali entri baris \(j\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis sistem awal sebagai matriks diperbesar \([A\mid b]\); periksa satu demi satu operasi baris yang diklaim dengan menghitung setiap entri baris hasil, termasuk entri terakhir; tandai operasi pertama yang tidak menghasilkan baris sebagaimana ditulis; hitung ulang operasi tersebut dari baris sebelum kesalahan dan ganti baris yang keliru; lanjutkan eliminasi pada matriks yang telah diperbaiki; baca solusi dan substitusikan kembali ke persamaan awal. Jika \(R_i\leftarrow R_i+cR_j\), maka untuk setiap kolom \(k\), entri baru \(r_{ik}\) harus memenuhi \(r_{ik}^{\mathrm{baru}}=r_{ik}^{\mathrm{lama}}+c\,r_{jk}\), termasuk kolom konstanta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Audit sistem \(x+y=4\), \(2x-y=2\). Matriks diperbesarnya ialah \(\begin{bmatrix}1&amp;1&amp;|&amp;4\\2&amp;-1&amp;|&amp;2\end{bmatrix}\). Dengan \(R_2\leftarrow R_2-2R_1\), hitung seluruh entri baris kedua: koefisien \(x\) menjadi \(2-2(1)=0\), koefisien \(y\) menjadi \(-1-2(1)=-3\), dan konstanta menjadi \(2-2(4)=-6\). Jadi baris yang benar ialah \([0,-3\mid-6]\), bukan \([0,-3\mid 2]\) atau baris yang membiarkan konstanta tetap. Persamaan hasilnya \(-3y=-6\), sehingga \(y=2\); dari \(x+y=4\), diperoleh \(x=2\). Verifikasi: \(2+2=4\) dan \(2(2)-2=2\).<br><strong>Latihan:</strong> Audit eliminasi pada sistem \(x+2y=7\), \(3x-y=5\) jika seseorang mengklaim \(R_2\leftarrow R_2-3R_1\) menghasilkan baris \([0,-7\mid5]\). Tentukan baris yang benar dan solusi sistem. Periksa solusi dengan substitusi ke sistem awal.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada diagnosis kesalahan ketika operasi baris diterapkan tidak lengkap, khususnya konstanta yang tertinggal. Uraian ini tidak mengulang pembuktian tiga jenis operasi baris elementer; pembaca menggunakan aturan tersebut untuk mengaudit jejak dan memeriksa solusi.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai prinsip operasi pada seluruh baris yang dibahas di Bab 3D dan verifikasi hasil terhadap sistem awal yang dibahas di Bab 5E. Diagnosis kesalahan menjadi dasar untuk membedakan transformasi yang mempertahankan himpunan solusi dari transformasi yang mengubahnya. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2 dan §2.3; David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2 dan §1.3.</p>

  </details>

  <details>
  <summary><h3>B. Variabel bebas yang dipaksa nol</h3></summary>

  <p><strong>Catatan:</strong> Satu jawaban yang benar dapat tetap gagal memenuhi tuntutan untuk menyajikan seluruh solusi. Variabel bebas harus dipertahankan sebagai parameter, kecuali memang dibatasi oleh persamaan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa satu solusi tertentu belum tentu merupakan seluruh himpunan solusi, menemukan solusi tandingan, dan menuliskan keluarga solusi dengan parameter yang mencakup semua kemungkinan.</p>

  <h4>Poin bahasan</h4>
  <p>Solusi partikular \(x_p\) hanyalah satu anggota himpunan solusi \(S\), bukan otomatis seluruh \(S\); peubah yang tidak ditentukan oleh pivot merupakan peubah bebas dan dapat mengambil nilai yang diizinkan; menetapkan peubah bebas sama dengan nol hanya memilih satu anggota keluarga, bukan membuktikan nilai lain mustahil; contoh tandingan yang memenuhi sistem cukup untuk membantah klaim bahwa solusi partikular adalah satu-satunya solusi; kelengkapan jawaban memerlukan parameterisasi yang mencakup setiap solusi sistem.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sistem konsisten \(Ax=b\), himpunan solusinya adalah \(S=\{x:Ax=b\}\). Satu vektor \(x_p\in S\) disebut solusi partikular. Jika terdapat peubah bebas, solusi umumnya dapat ditulis \(x=x_p+v\), dengan \(v\in\operatorname{Nul}(A)\); parameter pada \(v\) harus dapat mengambil semua nilai yang menghasilkan solusi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan jawaban tunggal yang diberikan ke sistem untuk menguji apakah jawaban itu memang solusi; lakukan eliminasi untuk mengidentifikasi kolom pivot dan peubah bebas; tetapkan peubah bebas sebagai parameter, misalnya \(t\in\mathbb{R}\), lalu nyatakan peubah pivot dalam parameter tersebut; uji nilai parameter berbeda untuk memperoleh solusi lain sebagai penyangkal klaim kelengkapan; nyatakan keluarga lengkap dan pastikan substitusi umumnya memenuhi semua persamaan. Untuk sistem homogen, bentuknya \(x=\sum_j t_jv_j\), dengan \(v_j\) basis ruang nol; untuk sistem tak homogen yang konsisten, bentuknya \(x=x_p+\sum_jt_jv_j\).</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pertimbangkan sistem \(2x+y=5\). Klaim bahwa solusinya hanya \((2,1)\) memang memberikan satu solusi karena \(2(2)+1=5\), tetapi tidak lengkap. Ambil \(y=t\), dengan \(t\in\mathbb{R}\). Dari \(2x+t=5\), diperoleh \(x=(5-t)/2\). Jadi seluruh keluarga solusi ialah \((x,y)=((5-t)/2,t)\), untuk setiap \(t\in\mathbb{R}\). Misalnya, \(t=3\) menghasilkan \((1,3)\), dan \(2(1)+3=5\), sehingga ada solusi berbeda dari \((2,1)\). Verifikasi umum: \(2((5-t)/2)+t=5\).<br><strong>Latihan:</strong> Tentukan seluruh solusi sistem \(3u-v=8\) dengan parameter. Jelaskan mengapa pasangan \((3,1)\) tidak dapat diklaim sebagai satu-satunya solusi.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menekankan deteksi jawaban yang tidak lengkap dan penggunaan parameter untuk mewakili semua solusi. Prosedur eliminasi untuk memperoleh bentuk umum dirujuk ke Bab 7; pembahasan di sini tidak menggantikan pembahasan tentang basis ruang nol atau geometri seluruh himpunan solusi.</p>

  <h4>Keterkaitan</h4>
  <p>Pemulihan keluarga solusi memakai prosedur pada Bab 7B–E, sedangkan gagasan solusi partikular berhubungan dengan Bab 9A. Uji kelengkapan harus membedakan satu anggota himpunan dari keseluruhan himpunan solusi. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.5 dan §3.2; David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.5 dan §2.8.</p>

  </details>

  <details>
  <summary><h3>C. Baris kontradiksi yang dibuang</h3></summary>

  <p><strong>Catatan:</strong> Baris yang tampak mengganggu justru dapat menjadi bukti bahwa semua kandidat harus ditolak. Baris kontradiksi tidak boleh dihapus untuk menyederhanakan bentuk akhir.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali persamaan kontradiktif pada bentuk eselon, menjelaskan mengapa persamaan itu membuat sistem tak konsisten, dan menolak klaim adanya solusi ketika baris tersebut dibuang.</p>

  <h4>Poin bahasan</h4>
  <p>Baris \([0\ \cdots\ 0\mid c]\) dengan \(c\ne0\) menyatakan persamaan \(0=c\) yang mustahil dipenuhi; nilai peubah bebas tidak dapat memperbaiki kontradiksi yang tidak memuat peubah; penghapusan satu baris kontradiksi mengubah sistem dan himpunan solusinya; baris \([0\ \cdots\ 0\mid0]\) berbeda karena hanya menyatakan \(0=0\) dan tidak menambah syarat; konsistensi ditentukan oleh seluruh baris hasil eliminasi, bukan hanya baris yang memuat pivot.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Sistem \(Ax=b\) konsisten jika terdapat setidaknya satu vektor \(x\) yang memenuhi semua persamaan. Baris \([0\ \cdots\ 0\mid c]\), dengan \(c\ne0\), disebut baris kontradiksi karena menyatakan \(0=c\); akibatnya himpunan solusi sistem kosong, yaitu \(S=\varnothing\). Baris \([0\ \cdots\ 0\mid0]\) bukan kontradiksi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setelah eliminasi, baca setiap baris sebagai persamaan, termasuk baris yang seluruh koefisien peubahnya nol; jika ditemukan \(0=c\) dengan \(c\ne0\), simpulkan sistem tak konsisten dan hentikan pencarian solusi; jangan menghapus baris itu atau mencoba memilih nilai peubah bebas untuk mengatasinya; jika barisnya \(0=0\), abaikan hanya sebagai syarat tambahan yang redundan, lalu analisis baris lainnya. Dalam notasi matriks, \([0\ \cdots\ 0\mid c]\) dengan \(c\ne0\) langsung membuktikan \(Ax=b\) tidak memiliki solusi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Audit sistem \(x+2y=3\), \(2x+4y=8\). Matriks diperbesarnya ialah \(\begin{bmatrix}1&amp;2&amp;|&amp;3\\2&amp;4&amp;|&amp;8\end{bmatrix}\). Terapkan \(R_2\leftarrow R_2-2R_1\): baris kedua menjadi \([0,0\mid 8-2(3)]=[0,0\mid2]\). Baris ini menyatakan \(0=2\), sehingga sistem tidak konsisten dan tidak memiliki solusi. Jika baris kontradiksi dibuang, baris pertama memang tampak seperti garis dengan satu peubah bebas, tetapi garis itu tidak memenuhi persamaan kedua. Verifikasi langsung: menggandakan persamaan pertama menghasilkan \(2x+4y=6\), yang bertentangan dengan syarat \(2x+4y=8\).<br><strong>Latihan:</strong> Eliminasi sistem \(2p-q=1\), \(4p-2q=3\). Nyatakan baris akhir yang menentukan konsistensi dan jelaskan apakah sistem mempunyai solusi.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas diagnosis kontradiksi dan konsekuensinya terhadap konsistensi. Pembahasan ini tidak menyamakan baris \([0,0\mid1]\) dengan \([0,0\mid0]\), dan tidak mengulang klasifikasi lengkap jumlah solusi pada sistem konsisten.</p>

  <h4>Keterkaitan</h4>
  <p>Pembacaan baris kontradiksi menggunakan kriteria konsistensi pada Bab 4E dan harus dilakukan sebelum menghitung jumlah peubah bebas atau parameter pada Bab 10D. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.3 dan §2.4; David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2 dan §1.5.</p>

  </details>

  <details>
  <summary><h3>D. Kasus parameter yang hilang saat pembagian</h3></summary>

  <p><strong>Catatan:</strong> Rumus yang benar pada satu cabang belum mengklasifikasi seluruh keluarga sistem berparameter. Setiap pembagian dengan ekspresi yang mengandung parameter harus disertai analisis nilai yang membuat ekspresi itu nol.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan pembagi yang bergantung pada parameter, memisahkan kasus pembagi nol dan tidak nol, serta mengembalikan kasus singular ke sistem asal sebelum menyimpulkan jumlah atau bentuk solusi.</p>

  <h4>Poin bahasan</h4>
  <p>Pembagian dengan ekspresi \(g(a)\) hanya sah pada cabang \(g(a)\ne0\); nilai \(a\) yang memenuhi \(g(a)=0\) harus dianalisis tersendiri dan tidak boleh dihilangkan; pada cabang singular, persamaan dapat menjadi redundan, kontradiktif, atau tetap menentukan solusi melalui syarat lain; rumus yang memuat penyebut hanya berlaku pada domain yang dinyatakan; klasifikasi akhir harus mencakup semua nilai parameter yang diizinkan soal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Sistem berparameter ialah sistem yang koefisien atau ruas kanannya bergantung pada parameter \(a\). Jika eliminasi menghasilkan \(g(a)u=h(a)\), maka pembagian untuk memperoleh \(u=h(a)/g(a)\) hanya sah ketika \(g(a)\ne0\). Kasus \(g(a)=0\) disebut cabang singular dan harus diperiksa pada sistem tersebut, bukan ditentukan dengan rumus yang penyebutnya nol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan eliminasi sambil mencatat setiap faktor parameter yang akan menjadi penyebut; pecah analisis menjadi cabang \(g(a)\ne0\) dan \(g(a)=0\) untuk setiap faktor relevan; pada cabang tidak nol, selesaikan sistem dengan pembagian yang sah; pada cabang nol, kembali ke baris sebelum pembagian atau langsung ke sistem awal, lalu eliminasi tanpa membagi dengan nol; uji konsistensi dan jumlah solusi pada setiap cabang; gabungkan hasil dalam klasifikasi yang menyebutkan syarat parameter secara eksplisit. Untuk sistem \(M(a)x=b(a)\), jangan menyimpulkan bahwa satu rumus berlaku pada nilai \(a\) yang membuat pivot atau determinan yang digunakan sama dengan nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Audit sistem \(x+y=2\), \(x+ay=a\). Kurangi persamaan pertama dari persamaan kedua: \((a-1)y=a-2\). Jika \(a\ne1\), pembagian sah dan \(y=(a-2)/(a-1)\); substitusi ke \(x+y=2\) memberi \(x=2-y=a/(a-1)\). Jadi pada cabang ini solusi tunggalnya ialah \(\left(a/(a-1),(a-2)/(a-1)\right)\). Jika \(a=1\), persamaan hasil pengurangan menjadi \(0\cdot y=-1\), yaitu \(0=-1\), sehingga sistem tidak konsisten. Verifikasi cabang \(a\ne1\): \(x+y=[a+(a-2)]/(a-1)=2\), dan \(x+ay=[a+a(a-2)]/(a-1)=a\). Untuk \(a=1\), persamaan awal memang \(x+y=2\) dan \(x+y=1\), yang bertentangan. Dengan demikian, rumus pada cabang \(a\ne1\) tidak boleh diperluas ke \(a=1\).<br><strong>Latihan:</strong> Klasifikasikan sistem \(r+s=3\), \(r+bs=2\) untuk semua nilai parameter \(b\). Tunjukkan secara eksplisit nilai yang membuat pembagian tidak sah dan tentukan apakah cabang itu konsisten.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada kehilangan kasus akibat pembagian dengan ekspresi berparameter. Nilai parameter yang berada di luar domain yang ditentukan oleh soal tidak perlu dianalisis; selain itu, setiap nilai dalam domain soal harus tercakup dalam klasifikasi.</p>

  <h4>Keterkaitan</h4>
  <p>Disiplin pembagian kasus melanjutkan Bab 12B–D, sedangkan pemeriksaan bahwa seluruh domain parameter telah tercakup berkaitan dengan Bab 12F. Analisis cabang singular juga menerapkan kriteria konsistensi sistem linear. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.3 dan §2.4; David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2 dan §1.5.</p>

  </details>

  <details>
  <summary><h3>E. Ruang kolom yang diambil dari matriks salah</h3></summary>

  <p><strong>Catatan:</strong> Kesalahan dalam menentukan vektor pembangkit ruang kolom dapat didiagnosis dengan menguji apakah vektor yang diklaim benar-benar berada dalam ruang kolom matriks asal. Operasi baris mempertahankan informasi pivot untuk rank, tetapi tidak mempertahankan ruang kolom sebagai himpunan vektor di ruang ambien.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan invariansi rank dari invariansi ruang kolom, menentukan indeks kolom pivot melalui bentuk eselon, dan membentuk basis ruang kolom menggunakan kolom-kolom yang bersesuaian dari matriks asal.</p>

  <h4>Poin bahasan</h4>
  <p>Operasi baris elementer mempertahankan rank dan posisi kolom pivot, tetapi umumnya mengubah vektor kolom dan ruang kolom; indeks kolom pivot dibaca dari bentuk eselon atau RREF; vektor basis \(\operatorname{Col}(A)\) harus diambil dari kolom-kolom asli \(A\) pada indeks pivot tersebut; vektor kolom pada RREF berada di ruang ambien yang sama dimensinya, tetapi belum tentu termasuk \(\operatorname{Col}(A)\); uji keanggotaan \(v\in\operatorname{Col}(A)\) dilakukan dengan memeriksa apakah \(Az=v\) konsisten.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk \(A\in\mathbb{R}^{m\times n}\), ruang kolomnya adalah \(\operatorname{Col}(A)=\{Ax:x\in\mathbb{R}^n\}\subseteq\mathbb{R}^m\). Jika indeks kolom pivot \(A\) ialah \(j_1,\ldots,j_r\), maka kolom-kolom \(A\) yang bersesuaian membentuk basis \(\operatorname{Col}(A)\). Kolom-kolom pivot pada matriks hasil reduksi digunakan untuk menemukan indeks \(j_k\), bukan langsung sebagai vektor basis ruang kolom \(A\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Reduksi \(A\) dengan operasi baris hingga bentuk eselon atau RREF; catat indeks kolom yang memuat pivot; kembali ke matriks asal \(A\) dan ambil kolom-kolom asli dengan indeks tersebut; susun kolom terpilih sebagai matriks \(B\) dan nyatakan \(\operatorname{Col}(A)=\operatorname{span}\{A_{j_1},\ldots,A_{j_r}\}\); jika suatu vektor \(v\) diklaim berada dalam ruang kolom, uji konsistensi \(Az=v\). Jangan mengganti kolom asli dengan kolom hasil reduksi kecuali telah dibuktikan bahwa vektor tersebut memang berada dalam ruang kolom asal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Ambil \(A=\begin{bmatrix}1&amp;2\\3&amp;6\end{bmatrix}\), dengan kolom \(a_1=(1,3)\) dan \(a_2=(2,6)\). Reduksi barisnya: \(R_2\leftarrow R_2-3R_1\) menghasilkan \(\begin{bmatrix}1&amp;2\\0&amp;0\end{bmatrix}\). Kolom pertama memuat pivot, sehingga indeks kolom pivot ialah 1 dan basis ruang kolom \(A\) harus diambil dari matriks asal, yaitu \(\{(1,3)\}\). Kolom pertama RREF, \((1,0)\), bukan vektor basis \(\operatorname{Col}(A)\): jika \((1,0)=c(1,3)\), koordinat pertama memaksa \(c=1\), tetapi koordinat kedua lalu memberi \(3\ne0\). Jadi \((1,0)\notin\operatorname{Col}(A)\). Verifikasi: \(a_2=2a_1\), sehingga \(\operatorname{Col}(A)=\operatorname{span}\{(1,3)\}\).<br><strong>Latihan:</strong> Untuk \(C=\begin{bmatrix}2&amp;1\\4&amp;2\\0&amp;1\end{bmatrix}\), tentukan indeks kolom pivot dan basis \(\operatorname{Col}(C)\) dari kolom asli. Jelaskan mengapa kolom RREF tidak otomatis menjadi basis ruang kolom \(C\).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas diagnosis kesalahan saat menentukan pembangkit ruang kolom dari matriks hasil reduksi. Teori umum tentang basis abstrak tidak diulang; penekanan diberikan pada pembacaan indeks pivot, pengambilan kolom asli, dan uji keanggotaan konkret.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menerapkan aturan pengambilan kolom asli pada Bab 11D serta membedakan ruang kolom matriks asal dan hasil reduksi sebagaimana ditunjukkan pada Bab 11F. Perbedaan ini penting karena rank tetap, sedangkan ruang kolom sebagai himpunan vektor dapat berubah akibat operasi baris. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.2 dan §3.3; David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.8 dan §2.9.</p>

  </details>

  <details>
  <summary><h3>F. Audit solusi dan audit kelengkapan secara terpisah</h3></summary>

  <p><strong>Catatan:</strong> Kartu pemeriksaan harus memisahkan kebenaran satu anggota, kelengkapan keluarga solusi, dan kelengkapan kasus parameter. Ketiga pertanyaan tersebut tidak dapat digantikan satu sama lain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun audit akhir yang menguji apakah kandidat memenuhi sistem, apakah keluarga yang diberikan mencakup semua solusi, dan apakah seluruh cabang parameter yang diizinkan telah dianalisis.</p>

  <h4>Poin bahasan</h4>
  <p>Uji keanggotaan dilakukan dengan substitusi setiap kandidat atau seluruh keluarga ke sistem awal; satu kandidat yang memenuhi membuktikan keberadaan solusi, tetapi tidak membuktikan kelengkapan; untuk sistem konsisten dengan \(n\) peubah dan rank \(r\), banyaknya peubah bebas adalah \(n-r\); kelengkapan keluarga dapat diperiksa dengan menunjukkan bahwa semua solusi dapat dinyatakan melalui parameter yang diberikan; pada sistem berparameter, semua nilai yang dikecualikan saat pembagian harus diperiksa sebagai cabang tersendiri.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jawaban partikular ialah satu vektor yang memenuhi \(Ax=b\), sedangkan jawaban lengkap ialah deskripsi seluruh himpunan \(S=\{x:Ax=b\}\). Jika sistem konsisten dan \(\operatorname{rank}(A)=r\) dengan \(n\) peubah, teorema rank–nullity memberi \(\dim\operatorname{Nul}(A)=n-r\); nilai ini menghitung banyaknya peubah bebas, bukan jumlah solusi sebagai bilangan hingga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa konsistensi sistem, termasuk kemungkinan baris kontradiksi; substitusikan setiap solusi yang diklaim ke persamaan awal; hitung rank \(r\) dan bandingkan jumlah peubah bebas dengan \(n-r\) jika sistem konsisten; periksa bahwa parameterisasi memenuhi sistem untuk semua nilai parameter yang dinyatakan; untuk kelengkapan, ambil solusi umum dari bentuk eselon dan tunjukkan bahwa setiap solusi sistem dapat ditulis dalam parameterisasi tersebut; jika koefisien bergantung pada parameter, buat daftar cabang nilai parameter dan verifikasi setiap cabang secara terpisah. Dengan demikian, audit anggota menjawab “apakah memenuhi?”, sedangkan audit kelengkapan menjawab “apakah semua solusi telah dicakup?”.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Audit klaim solusi \(\{(1,3)\}\) untuk sistem \(3x+y=9\). Substitusi memberi \(3(1)+3=6\ne9\), sehingga pasangan yang diklaim bahkan bukan solusi. Untuk memperoleh seluruh solusi, tetapkan \(y=t\), dengan \(t\in\mathbb{R}\). Persamaan \(3x+t=9\) memberi \(x=(9-t)/3\), sehingga keluarga solusinya ialah \(\{((9-t)/3,t):t\in\mathbb{R}\}\). Verifikasi: \(3((9-t)/3)+t=9\) untuk setiap \(t\). Sistem memiliki \(n=2\) peubah dan rank \(r=1\), sehingga \(n-r=1\) peubah bebas, sesuai dengan satu parameter \(t\).<br><strong>Latihan:</strong> Untuk sistem \(2m+n=7\), audit apakah jawaban tunggal \((m,n)=(2,3)\) memenuhi sistem dan apakah jawaban tersebut lengkap. Kemudian tuliskan keluarga solusi lengkap dengan parameter dan cocokkan jumlah parameter dengan \(n-r\).</p>

  <h4>Batas Cakupan</h4>
  <p>Kartu audit ini khusus untuk sistem persamaan linear dan tidak dimaksudkan sebagai peta administratif antarbuku atau pengganti pembahasan metode penyelesaian. Fokusnya ialah memeriksa kebenaran, kelengkapan, dan cakupan kasus secara terpisah sebelum jawaban dinyatakan selesai.</p>

  <h4>Keterkaitan</h4>
  <p>Audit anggota memanfaatkan pemeriksaan sistem pada Bab 1C; penyusunan keluarga solusi menggabungkan Bab 7E dengan penghitungan peubah bebas pada Bab 10D; pemeriksaan seluruh cabang berparameter melanjutkan Bab 12F. Kerangka ini menjadi persiapan untuk tugas integratif Bab 19. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.4, §2.5, dan §3.2; David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.5 dan §2.8.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Tugas integratif sistem linear</h2></summary>

<p><strong>Catatan:</strong> Bab ini menggabungkan klasifikasi solusi, parameter, interpretasi model, dan pemeriksaan konsistensi melalui tugas dengan keluaran yang dapat dihitung serta diverifikasi. Dalam setiap tugas, bedakan kesimpulan yang berlaku secara aljabar dari kesimpulan yang bergantung pada syarat tambahan model.</p>

  <details>
  <summary><h3>A. Sistem tinggi dengan solusi unik yang terverifikasi</h3></summary>

  <p><strong>Catatan:</strong> Dua versi data tambahan menuntut pembaca memeriksa konsistensi sebelum menyebut jawaban unik. Banyaknya persamaan yang melebihi banyaknya variabel tidak dengan sendirinya menunjukkan bahwa sistem tidak konsisten.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan sistem dengan lebih banyak persamaan daripada variabel, menguji setiap persamaan terhadap calon solusi, dan menjelaskan keunikan solusi menggunakan rank atau bentuk eselon.</p>

  <h4>Poin bahasan</h4>
  <p>Periksa apakah persamaan tambahan konsisten dengan persamaan yang telah digunakan untuk memperoleh calon solusi; nyatakan sistem sebagai Ax=b dengan m&gt;n dan bedakan jumlah persamaan dari rank matriks koefisien; gunakan rank kolom penuh, yaitu rank(A)=n, untuk menjamin paling banyak satu solusi; simpulkan bahwa sistem konsisten dengan rank(A)=n memiliki tepat satu solusi, sedangkan baris kontradiksi menunjukkan tidak ada solusi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk A berukuran m×n, rank(A) adalah banyaknya pivot dalam bentuk eselon baris. Jika m&gt;n dan rank(A)=n, kolom-kolom A bebas linear sehingga ker(A)={0}; akibatnya, sistem Ax=b memiliki paling banyak satu solusi. Jika sistem juga konsisten, solusinya tepat satu. Matriks diperbesar [A|b] dipakai untuk menguji konsistensi: baris [0 ⋯ 0|c] dengan c≠0 menunjukkan sistem tidak konsisten.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis seluruh persamaan dalam bentuk Ax=b dan bentuk matriks diperbesar [A|b]; lakukan eliminasi Gauss dengan operasi baris elementer yang mempertahankan himpunan solusi; baca setiap baris untuk mendeteksi kontradiksi; jika tidak ada kontradiksi, lakukan substitusi balik untuk memperoleh calon solusi; substitusikan calon tersebut ke setiap persamaan asal; terakhir, periksa apakah terdapat pivot pada setiap kolom variabel. Jika ada pivot pada semua kolom variabel, solusi yang telah terverifikasi adalah unik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Selesaikan dan klasifikasikan sistem x+y=4, 2x−y=2, 3x=6. Matriks diperbesarnya adalah [1 1|4; 2 −1|2; 3 0|6]. Lakukan R₂←R₂−2R₁ dan R₃←R₃−3R₁, sehingga diperoleh [1 1|4; 0 −3|−6; 0 −3|−6]. Lalu R₃←R₃−R₂ menghasilkan [1 1|4; 0 −3|−6; 0 0|0]. Baris kedua memberi y=2, lalu baris pertama memberi x=2. Verifikasi: 2+2=4, 2(2)−2=2, dan 3(2)=6. Kedua kolom variabel memiliki pivot dan tidak ada kontradiksi, sehingga solusi uniknya adalah (x,y)=(2,2). Jika persamaan ketiga diubah menjadi 3x=7, dua persamaan pertama tetap memaksa x=2; persamaan ketiga lalu menuntut 6=7. Jadi versi yang diubah tidak konsisten dan tidak memiliki solusi.</p>
  <p><strong>Latihan:</strong> (1) Tentukan konsistensi dan solusi sistem u+v=5, 2u−v=4, 3u+v=9. (2) Ubah persamaan ketiga pada soal pertama menjadi 3u+v=10, lalu tunjukkan apakah sistem tetap konsisten.</p>

  <h4>Batas Cakupan</h4>
  <p>Jangan menyimpulkan konflik hanya dari m&gt;n. Kesimpulan harus didasarkan pada eliminasi atau pemeriksaan langsung terhadap seluruh persamaan. Pembahasan ini berfokus pada konsistensi dan keunikan, bukan pada metode kuadrat terkecil untuk data yang tidak konsisten.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan sistem tinggi Bab 10C, pemeriksaan persamaan ekstra Bab 14E, dan verifikasi Bab 5E. Rank penuh kolom menghubungkan eliminasi dengan keunikan, sedangkan baris kontradiksi menghubungkannya dengan konsistensi. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), §2.2, §2.3, §2.4; David C. Lay, Steven R. Lay, Judi J. McDonald, Linear Algebra and Its Applications, 5th ed. (2016), §1.2, §1.3, §1.4.</p>

  </details>

  <details>
  <summary><h3>B. Sistem lebar dengan dua arah bebas</h3></summary>

  <p><strong>Catatan:</strong> Keluaran harus menyertakan kedua arah bebas agar kelengkapan tidak disembunyikan di balik beberapa titik contoh. Setiap nilai parameter harus menghasilkan solusi, dan setiap solusi harus dapat diperoleh dari suatu pilihan parameter.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyajikan seluruh keluarga solusi sistem dengan lebih banyak variabel daripada persamaan, menyatakan parameter bebas secara eksplisit, dan membuktikan bahwa parametrisasinya lengkap.</p>

  <h4>Poin bahasan</h4>
  <p>Bedakan variabel pivot dari variabel bebas setelah eliminasi; jumlah variabel bebas sama dengan banyak variabel dikurangi rank matriks koefisien; bentuk solusi sebagai jumlah satu solusi khusus dan kombinasi linear vektor-vektor dalam null(A); periksa bahwa arah bebas saling bebas dan memenuhi sistem homogen terkait.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sistem Ax=b dengan n variabel dan rank(A)=r, jika sistem konsisten, dimensi ruang solusi homogen ker(A) adalah n−r. Parameter s dan t disebut bebas apabila dapat dipilih secara independen di ℝ tanpa syarat tambahan. Jika ada dua parameter bebas, seluruh solusi dapat ditulis sebagai x=x₀+s v₁+t v₂, dengan Ax₀=b dan Av₁=Av₂=0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Eliminasi matriks diperbesar [A|b] hingga bentuk eselon; tentukan variabel pivot dan variabel bebas; tetapkan dua variabel bebas sebagai s,t∈ℝ; selesaikan variabel pivot dalam s dan t; tulis keluarga solusi dalam bentuk koordinat maupun vektor; verifikasi dengan mensubstitusikan bentuk tersebut ke setiap persamaan; untuk membuktikan kelengkapan, tunjukkan bahwa setiap pilihan nilai variabel bebas menentukan tepat satu nilai bagi variabel pivot.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Tentukan seluruh solusi sistem x+2z=5 dan y−w=1. Matriks diperbesarnya [1 0 2 0|5; 0 1 0 −1|1], yang sudah memiliki pivot pada kolom x dan y. Variabel z dan w bebas; tetapkan z=s dan w=t, dengan s,t∈ℝ. Persamaan pertama memberi x=5−2s, sedangkan persamaan kedua memberi y=1+t. Jadi, (x,y,z,w)=(5−2s,1+t,s,t)=(5,1,0,0)+s(−2,0,1,0)+t(0,1,0,1). Verifikasi: x+2z=(5−2s)+2s=5 dan y−w=(1+t)−t=1. Karena z dan w dapat dipilih sembarang dan menentukan x serta y secara tunggal, bentuk ini memuat semua solusi; kedua arah parameter bebas dan independen.</p>
  <p><strong>Latihan:</strong> (1) Nyatakan seluruh solusi sistem a−b+2c=3 dan d+2e=−1 dengan dua parameter bebas. (2) Tentukan rank matriks koefisien sistem tersebut dan jelaskan banyaknya parameter bebas.</p>

  <h4>Batas Cakupan</h4>
  <p>Nyatakan s,t∈ℝ secara eksplisit dan perlakukan keduanya sebagai parameter independen. Jangan menyajikan beberapa solusi contoh seolah-olah sudah mencakup seluruh keluarga. Syarat tambahan seperti nonnegativitas hanya berlaku jika dinyatakan dalam model.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan dua parameter Bab 7C, independensi arah Bab 8E, dan hitungan nullitas Bab 9F. Bentuk parametrik memperlihatkan hubungan antara variabel bebas, rank, dan dimensi ruang null. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), §2.3, §2.4, §3.2, §3.3; David C. Lay, Steven R. Lay, Judi J. McDonald, Linear Algebra and Its Applications, 5th ed. (2016), §1.2, §1.5, §2.8.</p>

  </details>

  <details>
  <summary><h3>C. Keluarga dua parameter dengan tiga jenis solusi</h3></summary>

  <p><strong>Catatan:</strong> Klasifikasi harus membagi seluruh bidang parameter menjadi wilayah saling lepas dengan status yang jelas. Kasus ketika koefisien pivot lenyap harus diperiksa langsung karena dapat menghasilkan tak hingga solusi atau tidak ada solusi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasikan seluruh nilai dua parameter, menentukan jumlah solusi pada setiap kasus, dan membuktikan bahwa cabang-cabang klasifikasi mencakup seluruh bidang parameter tanpa tumpang tindih.</p>

  <h4>Poin bahasan</h4>
  <p>Gunakan eliminasi untuk memperoleh persamaan yang memuat parameter; pisahkan kasus berdasarkan apakah koefisien variabel pivot nol atau tidak; jika koefisien pivot tidak nol, tentukan solusi tunggal; jika koefisien dan ruas kanan sama-sama nol, identifikasi variabel bebas; jika koefisien nol tetapi ruas kanan tidak nol, nyatakan kontradiksi; periksa bahwa cabang-cabang parameter saling lepas dan mencakup semua pasangan yang mungkin.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Parameter a,b∈ℝ menentukan koefisien atau ruas kanan suatu sistem. Status solusi diklasifikasikan sebagai solusi unik, tak hingga banyak solusi, atau tidak ada solusi. Setelah eliminasi, persamaan ay=b−2 memiliki solusi tunggal untuk y jika a≠0; jika a=0, konsistensi ditentukan oleh nilai ruas kanan b−2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk sistem x+y=2 dan x+(1+a)y=b, kurangi persamaan pertama dari persamaan kedua untuk memperoleh ay=b−2. Jika a≠0, hitung y=(b−2)/a lalu x=2−y. Jika a=0, persamaan hasil eliminasi menjadi 0=b−2: untuk b=2, persamaan kedua sama dengan persamaan pertama dan ada satu variabel bebas; untuk b≠2, diperoleh kontradiksi. Cabang a≠0 mencakup semua b, sedangkan pada a=0 nilai b terbagi menjadi b=2 atau b≠2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Tinjau sistem x+y=2 dan x+(1+a)y=b. Eliminasi memberi ay=b−2. Untuk (a,b)=(1,3), persamaan hasil eliminasi memberi y=1, sehingga x=1; substitusi ke persamaan kedua menghasilkan 1+2(1)=3. Untuk (a,b)=(0,2), kedua persamaan menjadi x+y=2, sehingga terdapat tak hingga solusi, misalnya (x,y)=(2−t,t), t∈ℝ. Untuk (a,b)=(0,3), eliminasi menghasilkan 0=1, sehingga tidak ada solusi. Secara umum, ketiga cabang tersebut lengkap: a≠0 memberikan satu solusi; a=0 dan b=2 memberikan tak hingga solusi; a=0 dan b≠2 tidak memberikan solusi. Cabang-cabang itu saling lepas karena a tidak mungkin sekaligus nol dan tak nol, dan untuk a=0, tepat satu dari b=2 atau b≠2 berlaku.</p>
  <p><strong>Latihan:</strong> (1) Klasifikasikan sistem x+2y=5 dan x+(2+c)y=d untuk seluruh pasangan c,d∈ℝ. (2) Tentukan jenis solusi sistem itu ketika (c,d)=(0,5), (0,8), dan (−2,1).</p>

  <h4>Batas Cakupan</h4>
  <p>Cabang parameter harus mencakup seluruh ℝ², bukan hanya beberapa pasangan contoh. Jangan membagi kasus hanya berdasarkan nilai parameter yang tampak pada data; gunakan syarat yang benar-benar diperoleh dari eliminasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan eliminasi bersyarat Bab 12B–D dan audit cakupan Bab 12F. Klasifikasi parameter mengikuti perubahan rank dan konsistensi ketika koefisien pivot berubah. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), §2.2, §2.3, §2.4; David C. Lay, Steven R. Lay, Judi J. McDonald, Linear Algebra and Its Applications, 5th ed. (2016), §1.2, §1.3, §1.4.</p>

  </details>

  <details>
  <summary><h3>D. Neraca aliran dengan larangan nilai negatif</h3></summary>

  <p><strong>Catatan:</strong> Tugas memiliki dua jawaban berbeda yang sama-sama perlu ditulis: keluarga solusi aljabar dan bagian keluarga yang layak menurut batasan nonnegativitas. Jangan mencampuradukkan semua nilai parameter real dengan nilai yang diizinkan model.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan persamaan neraca, menuliskan seluruh keluarga solusi aljabar, menerapkan syarat nonnegativitas sebagai kendala tambahan, dan membedakan keduanya secara jelas.</p>

  <h4>Poin bahasan</h4>
  <p>Terjemahkan neraca menjadi sistem linear dengan satuan atau makna variabel yang jelas; pilih parameter bebas dan ungkapkan variabel lain sebagai fungsi parameter; tentukan rentang parameter yang membuat setiap aliran tidak negatif; bedakan solusi sistem persamaan dari solusi layak model; jangan memilih satu solusi tertentu tanpa kriteria optimasi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan f₁,f₂,f₃ menyatakan laju aliran dan memenuhi f₁+f₂=12 serta f₂−f₃=5. Keluarga aljabar adalah himpunan semua tripel real yang memenuhi persamaan tersebut. Keluarga layak adalah bagian keluarga itu yang juga memenuhi f₁≥0, f₂≥0, dan f₃≥0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan f₃=t sebagai parameter bebas; dari f₂−f₃=5, peroleh f₂=5+t; substitusikan ke f₁+f₂=12 untuk memperoleh f₁=7−t. Keluarga aljabarnya adalah (f₁,f₂,f₃)=(7−t,5+t,t), t∈ℝ. Terapkan syarat f₁≥0, f₂≥0, dan f₃≥0 secara terpisah: t≤7, t≥−5, dan t≥0. Irisan ketiganya adalah 0≤t≤7.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk neraca f₁+f₂=12 dan f₂−f₃=5, tetapkan f₃=t. Persamaan kedua memberi f₂=5+t. Substitusi ke persamaan pertama memberi f₁=12−(5+t)=7−t. Maka seluruh solusi aljabar ialah (7−t,5+t,t), t∈ℝ. Pemeriksaan langsung menghasilkan (7−t)+(5+t)=12 dan (5+t)−t=5. Agar semua aliran tidak negatif, diperlukan 7−t≥0, 5+t≥0, dan t≥0; gabungannya adalah 0≤t≤7. Jadi keluarga layak ialah (7−t,5+t,t) dengan 0≤t≤7, sedangkan keluarga aljabar tetap mengizinkan semua t real.</p>
  <p><strong>Latihan:</strong> (1) Untuk sistem g₁+g₂=15 dan g₂−g₃=4, tentukan keluarga solusi aljabar serta rentang parameter yang membuat semua aliran tidak negatif. (2) Untuk sistem h₁+h₂=9 dan h₂−h₃=−2, lakukan klasifikasi yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan berhenti pada penentuan keluarga layak. Tanpa fungsi objektif atau kriteria tambahan, tidak ada dasar untuk menyebut satu nilai parameter sebagai yang terbaik. Asumsi nonnegativitas berlaku karena dinyatakan dalam model, bukan sebagai sifat otomatis setiap solusi aljabar.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan neraca Bab 15A–B, pembatasan parameter Bab 15B, dan kelayakan Bab 14C. Langkahnya memisahkan penyelesaian persamaan linear dari penerapan kendala pertidaksamaan. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), §2.3, §2.4; David C. Lay, Steven R. Lay, Judi J. McDonald, Linear Algebra and Its Applications, 5th ed. (2016), §1.1, §1.2, §1.5.</p>

  </details>

  <details>
  <summary><h3>E. Interpolasi dan satu pengukuran pemeriksa</h3></summary>

  <p><strong>Catatan:</strong> Prediksi pada titik baru dapat digunakan untuk menerima atau menolak model terhadap pengukuran tambahan tanpa menyusun ulang koefisien dari awal. Pengukuran pemeriksa menguji apakah satu polinom yang sama cocok dengan seluruh data.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan data interpolasi menjadi sistem linear untuk koefisien polinom, menyelesaikan sistem tersebut, memprediksi nilai pada titik baru, dan menentukan konsistensi model terhadap pengukuran tambahan.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk polinom berderajat paling tinggi dua, gunakan tiga koefisien yang belum diketahui; setiap pasangan data (t,p(t)) menghasilkan satu persamaan linear pada koefisien; selesaikan sistem dari data awal sebelum menguji pengukuran pemeriksa; substitusikan titik baru ke polinom yang diperoleh; jika nilai prediksi berbeda dari pengukuran eksak, sistem yang memuat semua data tidak konsisten untuk model tersebut.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ambil model p(t)=a+bt+ct², dengan a,b,c∈ℝ. Data p(tᵢ)=yᵢ menghasilkan persamaan a+btᵢ+ctᵢ²=yᵢ. Pengukuran pemeriksa pada t=t₄ konsisten dengan model jika nilai polinom yang ditentukan oleh data awal memenuhi p(t₄)=y₄.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis satu persamaan a+btᵢ+ctᵢ²=yᵢ untuk setiap titik data; susun persamaan itu sebagai sistem linear dalam a,b,c; selesaikan sistem untuk memperoleh koefisien; hitung p(t₄)=a+bt₄+ct₄²; bandingkan hasilnya dengan pengukuran y₄. Untuk data eksak, ketidaksamaan p(t₄)≠y₄ membuktikan bahwa tidak ada polinom berderajat paling tinggi dua yang memenuhi sekaligus data awal dan pengukuran pemeriksa tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Cari polinom p(t)=a+bt+ct² yang memenuhi p(0)=2, p(1)=4, dan p(2)=8. Data pertama memberi a=2. Data kedua memberi a+b+c=4, sehingga b+c=2. Data ketiga memberi a+2b+4c=8, sehingga 2b+4c=6 atau b+2c=3. Kurangkan persamaan b+c=2 dari b+2c=3 untuk memperoleh c=1, lalu b=1. Jadi p(t)=2+t+t². Prediksi pada t=3 ialah p(3)=2+3+9=14. Jika pengukuran pemeriksa menyatakan p(3)=15, model ditolak untuk seluruh data tersebut: koefisien yang dipaksa oleh tiga data awal memberi 14, bukan 15.</p>
  <p><strong>Latihan:</strong> (1) Tentukan polinom berderajat paling tinggi dua yang memenuhi q(0)=1, q(1)=3, dan q(2)=9; gunakan hasilnya untuk menguji pengukuran pemeriksa q(3)=19. (2) Untuk r(t)=a+bt+ct² dengan data r(−1)=4, r(0)=1, dan r(1)=2, tentukan prediksi r(2) dan klasifikasikan pengukuran pemeriksa r(2)=9.</p>

  <h4>Batas Cakupan</h4>
  <p>Jangan mengubah batas derajat polinom atau merata-ratakan data ketika soal meminta solusi eksak. Ketidakcocokan data tambahan berarti model berderajat paling tinggi dua yang ditentukan oleh data awal tidak memenuhi seluruh data; hal itu tidak dengan sendirinya menentukan model alternatif atau galat pengukuran.</p>

  <h4>Keterkaitan</h4>
  <p>Memadukan interpolasi Bab 16A–B dan pemeriksaan batas derajat Bab 16E. Koefisien polinom diperlakukan sebagai variabel sistem linear, sedangkan pengukuran tambahan menjadi pengujian konsistensi model yang telah ditentukan. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), §1.1, §2.2, §2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, Linear Algebra and Its Applications, 5th ed. (2016), §1.1, §1.2, §1.3.</p>

  </details>

  <details>
  <summary><h3>F. Sertifikat konflik dari kombinasi persamaan</h3></summary>

  <p><strong>Catatan:</strong> Kontradiksi dapat disajikan sebagai sertifikat singkat yang bisa diperiksa langsung tanpa harus mengulang seluruh jejak eliminasi. Sertifikat itu menunjukkan bahwa kombinasi persamaan yang diberikan mustahil dipenuhi secara bersamaan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan ketidakkonsistenan dengan membentuk kombinasi linear persamaan yang menghasilkan ruas kiri nol dan ruas kanan tak nol, serta menjelaskan mengapa sertifikat tersebut cukup untuk menyimpulkan bahwa himpunan solusi kosong.</p>

  <h4>Poin bahasan</h4>
  <p>Kalikan persamaan dengan skalar dan jumlahkan agar suku-suku pada ruas kiri saling menghapus; lakukan operasi yang sama pada ruas kanan; tunjukkan hasil berbentuk 0=c dengan c≠0; simpulkan tidak ada solusi karena setiap solusi sistem asal harus memenuhi setiap kombinasi linear persamaannya; jangan menyimpulkan independensi semua persamaan hanya dari keberadaan kontradiksi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika sistem Ax=b memiliki solusi x, maka untuk setiap vektor koefisien y, berlaku yᵀAx=yᵀb. Karena yᵀAx=(yᵀA)x, apabila suatu pilihan y menghasilkan yᵀA=0 tetapi yᵀb≠0, sistem harus memenuhi 0=yᵀb≠0, suatu kontradiksi. Vektor y tersebut memberikan sertifikat ketidakkonsistenan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Nyatakan persamaan sebagai baris-baris matriks diperbesar [A|b]; cari koefisien pengali λ₁,…,λₘ sehingga kombinasi λ₁A₁+⋯+λₘAₘ menghasilkan baris nol pada ruas kiri; hitung kombinasi ruas kanan λ₁b₁+⋯+λₘbₘ; jika hasilnya c≠0, tuliskan kontradiksi 0=c dan simpulkan S=∅. Verifikasi sertifikat dengan menunjukkan pengali yang dipakai serta hasil pada kedua ruas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Tinjau sistem x+y+z=1, x−y+z=2, dan 2x+2z=4. Jumlahkan persamaan pertama dan kedua: ruas kiri menjadi (x+y+z)+(x−y+z)=2x+2z, sedangkan ruas kanan menjadi 1+2=3. Jadi dua persamaan pertama mengharuskan 2x+2z=3. Persamaan ketiga mengharuskan 2x+2z=4. Mengurangkan persamaan hasil penjumlahan dari persamaan ketiga menghasilkan 0=1, yang mustahil. Dengan demikian, sistem tidak memiliki solusi. Sertifikatnya adalah kombinasi persamaan dengan pengali (−1,−1,1): ruas kiri menjadi 0 dan ruas kanan menjadi −1−2+4=1.</p>
  <p><strong>Latihan:</strong> (1) Buktikan bahwa sistem r+s=2, 2r−s=1, dan 3r=4 tidak konsisten dengan menyusun kombinasi linear yang menghasilkan kontradiksi. (2) Tentukan apakah sistem m+n=5, 2m+2n=10, dan m−n=1 konsisten; jika konsisten, selesaikan sistem dan jelaskan mengapa kombinasi dua persamaan pertama bukan sertifikat konflik.</p>

  <h4>Batas Cakupan</h4>
  <p>Sertifikat hanya membuktikan bahwa sistem tidak memiliki solusi. Sertifikat tersebut tidak menyatakan bahwa persamaan ketiga selalu independen atau bahwa setiap persamaan dalam sistem diperlukan untuk membentuk kontradiksi. Jangan menyamakan ketergantungan linear antarbaris dengan ketidakkonsistenan; yang menentukan kontradiksi adalah ketidakcocokan kombinasi ruas kanan.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan kombinasi reversibel Bab 3C dan makna baris kontradiksi Bab 4E; pendekatan ini berbeda dari pencarian solusi Bab 5 karena langsung memberikan bukti bahwa solusi tidak mungkin ada. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), §2.2, §2.3, §2.4; David C. Lay, Steven R. Lay, Judi J. McDonald, Linear Algebra and Its Applications, 5th ed. (2016), §1.2, §1.3, §1.4.</p>

  </details>

</details>
