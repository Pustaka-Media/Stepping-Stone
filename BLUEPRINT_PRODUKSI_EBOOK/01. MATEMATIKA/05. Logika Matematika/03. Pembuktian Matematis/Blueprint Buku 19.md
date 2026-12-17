<h1>Induksi Kuat dan Definisi Rekursif</h1>

<h2>Daftar Bab Buku 19</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas prinsip induksi kuat, kesetaraannya dengan Prinsip Urutan Baik (<em>Well-Ordering Principle</em>), definisi rekursif (bilangan, barisan, himpunan, dan fungsi), induksi struktural dasar, serta kajian kasus pembagian koin dan soal cerita rekursif. Induksi matematika biasa (dasar) dibahas pada Buku 18, struktur sintaksis formula proposisi dibahas pada Buku 07, dan pemrograman rekursif tingkat lanjut berada pada cabang Ilmu Komputer.</p>

<ol>
  <li>Bab 1: Batas induksi biasa (6 subbab)</li>
  <li>Bab 2: Gagasan induksi kuat (5 subbab)</li>
  <li>Bab 3: Struktur bukti induksi kuat (5 subbab)</li>
  <li>Bab 4: Induksi kuat pada faktorisasi dan bilangan (6 subbab)</li>
  <li>Bab 5: Induksi kuat pada barisan Fibonacci (5 subbab)</li>
  <li>Bab 6: Induksi kuat pada permainan dan invarian diskret (5 subbab)</li>
  <li>Bab 7: Definisi rekursif (6 subbab)</li>
  <li>Bab 8: Barisan yang didefinisikan rekursif (5 subbab)</li>
  <li>Bab 9: Himpunan yang didefinisikan rekursif (5 subbab)</li>
  <li>Bab 10: Fungsi rekursif pada bilangan dan struktur (6 subbab)</li>
  <li>Bab 11: Membuktikan sifat definisi rekursif (5 subbab)</li>
  <li>Bab 12: Hubungan induksi kuat dan definisi rekursif (5 subbab)</li>
  <li>Bab 13: Kesalahan umum induksi kuat (6 subbab)</li>
  <li>Bab 14: Latihan induksi kuat (5 subbab)</li>
  <li>Bab 15: Latihan definisi rekursif (5 subbab)</li>
  <li>Bab 16: Membandingkan induksi biasa, kuat, dan urutan baik (6 subbab)</li>
  <li>Bab 17: Soal cerita rekursif (5 subbab)</li>
  <li>Bab 18: Kajian kasus pembagian uang koin dan prangko (5 subbab)</li>
</ol>

<details>
<summary><h2>Bab 1: Batas induksi biasa</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan keadaan ketika pembuktian induksi biasa tidak langsung cocok dengan ketergantungan suatu masalah. Fokusnya ialah mengenali kebutuhan akan informasi dari beberapa indeks sebelumnya, bukan mengembangkan teori induksi kuat secara lengkap.</p>
  <details>
  <summary><h3>A. Mengapa hipotesis satu langkah P(k) tidak selalu cukup</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan bentuk logis induksi biasa dari jenis informasi yang mungkin diperlukan pada langkah induksi. Perhatian utamanya ialah ketergantungan pada nilai selain indeks tepat sebelumnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali bahwa hipotesis $P(k)$ hanya menyediakan klaim pada satu indeks, sehingga belum tentu dapat membenarkan klaim pada $k+1$.</p>
  <h4>Poin bahasan</h4><ul><li>Langkah induksi biasa mengasumsikan $P(k)$ untuk membuktikan $P(k+1)$.</li><li>Rumus yang mengacu pada beberapa indeks dapat memerlukan beberapa klaim terdahulu.</li><li>Kegagalan penggunaan hipotesis bukan bukti bahwa pernyataan yang hendak dibuktikan salah.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk pernyataan $P(n)$ pada bilangan bulat $n\ge n_0$, induksi biasa memakai basis $P(n_0)$ dan implikasi $P(k)\Rightarrow P(k+1)$. Hipotesis induksi pada langkah itu hanya menyatakan $P(k)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa bentuk objek pada indeks $k+1$. Jika rumusnya bergantung pada indeks yang lebih kecil dari $k$, tentukan apakah informasi tersebut dapat diturunkan dari $P(k)$; jika tidak, ubah strategi pembuktian atau gunakan prinsip yang sesuai. Kerangka ini sejalan dengan pembahasan induksi Hammack (2018), Bab 10, dan Lehman, Leighton, dan Meyer (2015), §5.2–5.3.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk $a_0=2$ dan $a_1=3$, tetapkan $a_n=a_{n-1}+a_{n-2}$. Diperoleh $a_2=3+2=5$, $a_3=5+3=8$, dan $a_4=8+5=13$. Menghitung $a_3$ memerlukan $a_2$ dan $a_1$ secara serentak, bukan hanya data $a_2$ tanpa informasi suku sebelumnya.</li><li><strong>Latihan 1:</strong> Jelaskan informasi terdahulu yang diperlukan untuk menghitung $a_4$.</li><li><strong>Latihan 2:</strong> Bedakan masalah pada hipotesis induksi dari kesalahan aritmetika.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membuktikan teorema induksi kuat atau membahas algoritme rekursif.</p>
  <h4>Keterkaitan</h4><p>Pembahasan mengantar ke induksi kuat pada Lehman, Leighton, dan Meyer (2015), §5.2–5.3, serta Levin (2021), bagian *Induction*.</p>
  <h4>Kesalahan umum</h4><p>Menganggap bahwa mengetahui $P(k)$ otomatis memberi semua klaim $P(j)$ untuk $j&lt;k$. Kesimpulan tersebut memerlukan argumen tambahan.</p>
  </details>
  <details>
  <summary><h3>B. Kasus barisan rekursif berketergantungan dua suku</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memperlihatkan mengapa barisan yang didefinisikan dari dua suku sebelumnya biasanya memerlukan lebih dari satu kasus dasar. Contohnya berfungsi sebagai pemeriksaan struktur ketergantungan, bukan sebagai pengantar teori barisan yang luas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan jumlah kasus dasar yang dibutuhkan ketika definisi rekursif memakai dua suku terdahulu.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi rekursif harus menyediakan nilai awal bagi semua indeks yang dirujuk.</li><li>Langkah pembuktian perlu mencocokkan hipotesis dengan ketergantungan definisi.</li><li>Kasus dasar tambahan mencegah langkah awal memakai suku yang belum didefinisikan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Misalkan barisan memenuhi $u_{n+2}=u_{n+1}+u_n$ untuk $n\ge0$. Untuk menentukan suku-sukunya, diperlukan nilai $u_0$ dan $u_1$; untuk pembuktian sifat umum, hipotesis dapat memuat kedua indeks terdahulu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan indeks awal, tulis secara eksplisit seluruh indeks yang dirujuk, lalu pilih basis dan hipotesis yang mencakup indeks tersebut. Definisi dan fungsi rekursif pada bilangan bulat nonnegatif dibahas oleh Lehman, Leighton, dan Meyer (2015), Bab 6, §6.3; pembahasan umum relasi rekurensi juga tersedia dalam Levin (2021), bagian *Solving Recurrence Relations*.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Ambil $u_0=1$, $u_1=4$, dan $u_{n+2}=u_{n+1}+u_n$. Maka $u_2=4+1=5$, $u_3=5+4=9$, dan $u_4=9+5=14$. Untuk memperoleh $u_4$, dipakai dua suku sebelumnya.</li><li><strong>Latihan 1:</strong> Dengan data yang sama, hitung $u_5$.</li><li><strong>Latihan 2:</strong> Nyatakan dua kasus dasar untuk klaim yang berlaku mulai $n=0$.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas rumus tertutup, pertumbuhan asimtotik, atau pemrograman rekursif.</p>
  <h4>Keterkaitan</h4><p>Topik ini menghubungkan induksi dengan definisi rekursif, tetapi tetap berbeda dari pembuktian struktur formula proposisi dalam Buku 07.</p>
  <h4>Kesalahan umum</h4><p>Memulai langkah pembuktian pada indeks yang membuat salah satu suku terdahulu belum tercakup dalam basis atau hipotesis.</p>
  </details>
  <details>
  <summary><h3>C. Contoh faktorisasi bilangan bulat yang melompati k</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggunakan faktorisasi untuk menunjukkan bahwa pemecahan objek berukuran $k+1$ dapat menghasilkan bagian yang lebih kecil dan tidak sama dengan $k$. Contoh tersebut menjelaskan ketidakcocokan hipotesis satu langkah dengan kebutuhan pembuktian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa klaim mengenai semua bilangan bulat dapat memerlukan informasi pada indeks yang lebih kecil, bukan hanya indeks tepat sebelumnya.</p>
  <h4>Poin bahasan</h4><ul><li>Faktorisasi dapat menghasilkan faktor yang jauh lebih kecil daripada bilangan semula.</li><li>Hipotesis $P(k)$ sendiri tidak menyatakan $P(j)$ untuk setiap $j&lt;k$.</li><li>Argumen perlu menghubungkan faktor-faktor dengan rentang indeks yang benar.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Ambil $P(n)$ sebagai pernyataan bahwa $n\ge2$ dapat ditulis sebagai hasil kali bilangan prima. Untuk membuktikan $P(n)$ melalui faktorisasi, faktor-faktor komposit yang muncul perlu memiliki faktorisasi prima.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $n$ bukan prima, tulis $n=ab$ dengan $1&lt;a,b&lt;n$. Untuk meneruskan argumen, diperlukan kebenaran klaim pada faktor yang lebih kecil. Prinsip ini berkaitan dengan pembuktian melalui induksi kuat pada Lehman, Leighton, dan Meyer (2015), §5.2–5.3, serta Hammack (2018), Bab 10.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk $n=12$, pilih $12=3\cdot4$. Bilangan $3$ prima, sedangkan $4=2\cdot2$, sehingga $12=2\cdot2\cdot3$. Mengembangkan faktor $4$ memakai informasi tentang $4$, bukan semata-mata pernyataan pada indeks $11$.</li><li><strong>Latihan 1:</strong> Faktorkan $18$ menjadi hasil kali bilangan prima.</li><li><strong>Latihan 2:</strong> Untuk $n=20=4\cdot5$, tentukan faktor mana yang masih perlu diuraikan.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membuktikan keunikan faktorisasi prima dan tidak mengembangkan teorema aritmetika dasar. Rujukan: Lehman, Leighton, &amp; Meyer (2015), <em>Mathematics for Computer Science</em>, §5.2; Hammack (2018), <em>Book of Proof</em>, Bab 10.</p>
  <h4>Keterkaitan</h4><p>Contoh ini memotivasi penggunaan induksi kuat, yang memperbolehkan pemakaian semua klaim pada indeks lebih kecil.</p>
  <h4>Kesalahan umum</h4><p>Menganggap fakta bahwa $a,b&lt;n$ membuat $P(a)$ dan $P(b)$ tersedia dari hipotesis $P(n-1)$ tanpa pembuktian atau asumsi yang lebih luas.</p>
  </details>
  <details>
  <summary><h3>D. Membandingkan jangkauan P(k) dan himpunan P(n0..k)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan asumsi tunggal pada langkah induksi biasa dari kumpulan asumsi pada induksi kuat. Perbandingan dinyatakan secara logis agar jangkauan masing-masing hipotesis tidak tertukar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca dengan tepat perbedaan antara mengasumsikan $P(k)$ saja dan mengasumsikan semua klaim dari indeks awal hingga $k$.</p>
  <h4>Poin bahasan</h4><ul><li>Induksi biasa menggunakan satu pernyataan sebagai hipotesis langkah.</li><li>Induksi kuat menggunakan rentang pernyataan terdahulu.</li><li>Keduanya dapat membuktikan kesimpulan yang sama apabila langkah pembuktiannya sesuai.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk indeks awal $n_0$, notasi $P(n_0..k)$ berarti konjungsi $P(n_0)\land P(n_0+1)\land\cdots\land P(k)$. Ini berbeda dari satu pernyataan $P(k)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan bentuk implikasi yang hendak dibuktikan: induksi biasa memakai $P(k)\Rightarrow P(k+1)$; bentuk kuat memakai $(P(n_0)\land\cdots\land P(k))\Rightarrow P(k+1)$. Perbedaan ini dibahas pada Lehman, Leighton, dan Meyer (2015), §5.2–5.3, serta Hammack (2018), Bab 10.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Misalkan $P(n)$ menyatakan $n\ge0$. Untuk $k=3$ dan $n_0=0$, $P(k)$ hanya menyatakan $3\ge0$, sedangkan $P(0..3)$ memuat empat klaim: $0\ge0$, $1\ge0$, $2\ge0$, dan $3\ge0$. Kedua bentuk memiliki jangkauan asumsi berbeda.</li><li><strong>Latihan 1:</strong> Tuliskan isi $P(2..5)$ sebagai konjungsi.</li><li><strong>Latihan 2:</strong> Nyatakan hipotesis induksi biasa untuk langkah dari $k=6$ ke $k+1$.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas ekuivalensi formal berbagai prinsip induksi atau pembuktian melalui keterurutan baik.</p>
  <h4>Keterkaitan</h4><p>Lehman, Leighton, dan Meyer (2015), Bab 2, membahas prinsip keterurutan baik; hubungan lebih lanjut dengan induksi kuat berada di luar uraian perbandingan dasar ini.</p>
  <h4>Kesalahan umum</h4><p>Membaca notasi $P(n_0..k)$ sebagai satu klaim pada $k$, padahal notasi itu mencakup setiap indeks dalam rentang tersebut.</p>
  </details>
  <details>
  <summary><h3>E. Mengidentifikasi kebutuhan banyak kasus dasar sekaligus</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memberi cara praktis untuk mengenali jumlah kasus dasar dari indeks yang dirujuk dalam definisi atau langkah pembuktian. Kasus dasar berganda dibahas sebagai kebutuhan logis, bukan sebagai aturan bahwa semua bukti harus memiliki jumlah basis yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kapan lebih dari satu nilai awal harus diperiksa sebelum pola pembuktian dapat berjalan.</p>
  <h4>Poin bahasan</h4><ul><li>Indeks awal menentukan titik mulai pembuktian.</li><li>Rentang ketergantungan menentukan banyaknya nilai terdahulu yang perlu dijamin.</li><li>Kasus dasar dan langkah induksi harus mencakup indeks tanpa celah.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika langkah untuk membuktikan $P(n)$ merujuk pada $P(n-1)$ dan $P(n-2)$, maka pembuktian yang dimulai pada $n_0$ umumnya memerlukan basis pada $n_0$ dan $n_0+1$, lalu langkah untuk indeks berikutnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftarkan indeks yang dibutuhkan oleh langkah, tentukan nilai terkecil yang mungkin dirujuk, lalu verifikasi kasus awal sampai langkah dapat diterapkan tanpa keluar dari rentang yang telah dibuktikan. Lehman, Leighton, dan Meyer (2015), §5.2–5.3, membahas bentuk induksi yang memakai himpunan klaim terdahulu; Levin (2021), bagian *Induction*, juga menguraikan pola pembuktian induktif.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Definisikan $v_0=2$, $v_1=7$, dan $v_n=v_{n-1}+v_{n-2}$. Maka $v_2=7+2=9$ dan $v_3=9+7=16$. Untuk memulai pola dari $n=2$, kedua basis, $v_0$ dan $v_1$, sudah tersedia.</li><li><strong>Latihan 1:</strong> Hitung $v_4$.</li><li><strong>Latihan 2:</strong> Jelaskan mengapa satu nilai awal tidak cukup untuk mendefinisikan seluruh barisan ini.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak menurunkan rumus umum jumlah basis untuk setiap jenis relasi rekurensi.</p>
  <h4>Keterkaitan</h4><p>Definisi rekursif dibahas pula oleh Lehman, Leighton, dan Meyer (2015), Bab 6, §6.1 dan §6.3, dengan konteks yang lebih luas daripada induksi dasar.</p>
  <h4>Kesalahan umum</h4><p>Memeriksa basis pertama saja, lalu menggunakan langkah yang membutuhkan nilai awal kedua yang belum diperiksa.</p>
  </details>
  <details>
  <summary><h3>F. Batas cakupan terhadap Buku 18 (induksi matematika dasar)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan batas materi bab dalam rangkaian buku. Tujuannya ialah memisahkan pengenalan keterbatasan induksi satu langkah dari pembahasan lengkap induksi dasar, struktur formula, dan pemrograman rekursif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan materi yang menjadi prasyarat atau kelanjutan, tanpa mengulang cakupan Buku 18 maupun mengambil materi dari buku lain.</p>
  <h4>Poin bahasan</h4><ul><li>Buku 18 menempatkan pembahasan induksi matematika dasar.</li><li>Struktur formula proposisi termasuk cakupan Buku 07.</li><li>Rekursi tingkat lanjut dalam pemrograman termasuk cabang Ilmu Komputer.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Dalam bab ini, “batas induksi biasa” berarti keterbatasan informasi hipotesis tunggal $P(k)$ untuk langkah tertentu, bukan penolakan terhadap validitas prinsip induksi biasa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kerangka dasar basis dan langkah untuk masalah yang memang menghubungkan $P(k)$ dengan $P(k+1)$. Jika dependensi memerlukan indeks lain, nyatakan kebutuhan itu secara eksplisit dan rujuk pembahasan induksi kuat atau rekursi yang relevan. Rujukan pokoknya ialah Hammack (2018), Bab 10; Lehman, Leighton, dan Meyer (2015), Bab 2, §5.2–5.3, Bab 6 §6.1 dan §6.3; serta Levin (2021), bagian *Induction* dan *Solving Recurrence Relations*.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk $w_0=3$ dan $w_{n+1}=w_n+4$, diperoleh $w_1=3+4=7$ dan $w_2=7+4=11$. Perhitungan berurutan ini hanya memerlukan suku sebelumnya, sehingga sesuai dengan pola satu langkah.</li><li><strong>Latihan 1:</strong> Hitung $w_3$.</li><li><strong>Latihan 2:</strong> Tentukan apakah definisi $x_{n+2}=x_{n+1}+x_n$ memiliki pola ketergantungan yang sama.</li></ul>
  <h4>Batas Cakupan</h4><p>Bab ini tidak menggantikan Buku 18, membahas konstruksi formula proposisi Buku 07, atau mengajarkan pemrograman rekursif tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Pembaca dapat memakai rujukan induksi dan rekursi yang disebutkan untuk memperdalam teknik sesuai kebutuhan materi berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan contoh ketergantungan beberapa suku dengan bukti bahwa induksi matematika dasar tidak sah. Yang perlu disesuaikan ialah bentuk hipotesis dan strategi pembuktian.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Gagasan induksi kuat</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas bentuk induksi kuat, pemilihan basis, dan hubungannya dengan Prinsip Urutan Baik. Pembahasan dibatasi pada pembuktian atas bilangan bulat, bukan induksi struktural atas formula atau pemrograman rekursif tingkat lanjut.</p>
  <details>
  <summary><h3>A. Pernyataan formal Prinsip Induksi Kuat pada bilangan bulat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merumuskan induksi kuat untuk membuktikan pernyataan pada semua bilangan bulat mulai dari suatu batas awal. Fokusnya adalah ketergantungan langkah induksi pada seluruh kasus sebelumnya, bukan hanya kasus tepat sebelumnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami syarat yang cukup untuk menyimpulkan bahwa suatu predikat berlaku bagi setiap bilangan bulat dalam rentang yang dimulai pada $n_0$.</p>
  <h4>Poin bahasan</h4><ul><li>Predikat dan batas awal.</li><li>Asumsi semua kasus terdahulu.</li><li>Kesimpulan untuk kasus berikutnya.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Misalkan $P(n)$ suatu pernyataan untuk bilangan bulat $n\ge n_0$. Prinsip Induksi Kuat menyatakan bahwa jika $P(n_0)$ benar dan, untuk setiap $k\ge n_0$, kebenaran $P(j)$ bagi semua $n_0\le j\le k$ mengakibatkan $P(k+1)$, maka $P(n)$ benar untuk semua $n\ge n_0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis basis, nyatakan hipotesis induksi untuk seluruh indeks dari $n_0$ sampai $k$, lalu gunakan hipotesis tersebut untuk membuktikan $P(k+1)$. Lehman, Leighton, dan Meyer (2015), §5.2–5.3, serta Hammack (2018), Bab 10, membahas pola pembuktian induksi ini.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Buktikan setiap bilangan bulat $n\ge2$ adalah hasil kali bilangan prima atau dirinya prima. Untuk $n=24$, tulis $24=4\cdot6$, lalu uraikan menjadi $24=(2\cdot2)\cdot(2\cdot3)=2^3\cdot3$; pembuktian umum memakai induksi kuat: jika $n$ komposit, tulis $n=ab$ dengan $2\le a,b&lt;n$, lalu terapkan hipotesis pada kedua faktor.</li><li><strong>Latihan 1:</strong> Buktikan setiap bilangan bulat $n\ge2$ memiliki faktor prima.</li><li><strong>Latihan 2:</strong> Nyatakan basis dan hipotesis induksi kuat untuk pernyataan tentang jumlah pembagi positif $n$.</li></ul>
  <h4>Batas Cakupan</h4><p>Faktorisasi di sini hanya digunakan untuk menjelaskan struktur bukti, bukan untuk mengembangkan teori bilangan prima.</p>
  <h4>Keterkaitan</h4><p>Levin (2021), bagian *Induction*, menyajikan induksi dalam konteks matematika diskret; induksi dasar juga dibahas dalam Buku 18.</p>
  <h4>Kesalahan umum</h4><p>Jangan menganggap hipotesis hanya menyatakan $P(k)$. Dalam induksi kuat, asumsi yang tersedia mencakup seluruh indeks terdahulu yang berada dalam rentang.</p>
  </details>
  <details>
  <summary><h3>B. Peran langkah dasar tunggal vs langkah dasar ganda</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan bahwa banyaknya kasus dasar bergantung pada aturan peralihan yang digunakan. Contoh bilangan Fibonacci memperlihatkan mengapa satu kasus dasar kadang tidak cukup untuk memulai pembuktian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan jumlah basis yang diperlukan agar langkah induksi mencakup kasus pertama yang hendak dibuktikan.</p>
  <h4>Poin bahasan</h4><ul><li>Hubungan antara indeks dan aturan rekurensi.</li><li>Basis tunggal untuk ketergantungan satu langkah.</li><li>Basis ganda untuk ketergantungan dua langkah.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Definisikan barisan Fibonacci dengan $F_0=0$, $F_1=1$, dan $F_n=F_{n-1}+F_{n-2}$ untuk $n\ge2$. Dua nilai awal dibutuhkan karena rumus untuk suku berikutnya merujuk pada dua suku sebelumnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan sifat $P(n)$ memakai aturan dua langkah, buktikan basis pada dua indeks awal yang sesuai. Pada langkah induksi, asumsikan sifat benar bagi indeks terdahulu yang diperlukan, lalu gunakan aturan rekurensi. Levin (2021), bagian *Induction* dan *Solving Recurrence Relations*, membahas konteks induksi dan rekurensi.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Dengan nilai awal tersebut, $F_2=F_1+F_0=1+0=1$, $F_3=F_2+F_1=1+1=2$, dan $F_4=F_3+F_2=2+1=3$. Untuk menunjukkan $F_n\ge1$ bagi $n\ge1$, periksa $F_1=1$ dan $F_2=1$; untuk $n\ge3$, jumlah dua suku positif sebelumnya juga positif.</li><li><strong>Latihan 1:</strong> Hitung $F_5$ dan tunjukkan nilai mana yang diperlukan untuk memperolehnya.</li><li><strong>Latihan 2:</strong> Untuk aturan $a_n=a_{n-1}+2$, tentukan apakah pembuktian sifatnya memerlukan satu atau dua basis.</li></ul>
  <h4>Batas Cakupan</h4><p>Rekurensi dipakai untuk memperjelas kebutuhan basis, bukan untuk membahas teknik umum penyelesaian persamaan rekurensi.</p>
  <h4>Keterkaitan</h4><p>Lehman, Leighton, dan Meyer (2015), §5.2–5.3, menjelaskan induksi kuat; Levin (2021) menghubungkannya dengan rekurensi.</p>
  <h4>Kesalahan umum</h4><p>Jangan memilih jumlah basis hanya berdasarkan kebiasaan. Cocokkan basis dengan indeks terendah yang dibutuhkan oleh aturan peralihan.</p>
  </details>
  <details>
  <summary><h3>C. Ilustrasi representasi bilangan dengan keping 3 dan 5</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggunakan keping bernilai 3 dan 5 untuk memperlihatkan induksi kuat dalam masalah representasi bilangan. Pembuktian menentukan ambang mulai kapan semua bilangan bulat dapat dibentuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan induksi kuat untuk membuktikan keberadaan representasi sebagai jumlah keping bernilai tetap.</p>
  <h4>Poin bahasan</h4><ul><li>Representasi sebagai kombinasi bilangan bulat tak negatif.</li><li>Penentuan basis berurutan.</li><li>Pengurangan nilai keping untuk langkah induksi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Bilangan $n$ dapat dibentuk dengan keping 3 dan 5 jika terdapat bilangan bulat tak negatif $a,b$ sehingga $n=3a+5b$. Keping boleh digunakan berulang kali.</p>
  <h4>Rumus &amp; prosedur</h4><p>Buktikan bahwa setiap $n\ge8$ dapat dibentuk. Basisnya ialah $8=3+5$, $9=3+3+3$, dan $10=5+5$. Untuk $n\ge11$, hipotesis induksi memberi representasi bagi $n-3\ge8$; tambahkan satu keping 3. Prinsip ini sejalan dengan pembahasan induksi kuat dalam Lehman, Leighton, dan Meyer (2015), §5.2–5.3.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk $n=14$, gunakan $14=3+3+3+5$, yaitu tiga keping 3 dan satu keping 5.</li><li><strong>Latihan 1:</strong> Tulis representasi 17 sebagai jumlah keping 3 dan 5.</li><li><strong>Latihan 2:</strong> Periksa apakah 7 dapat dibentuk, dan jelaskan alasannya.</li></ul>
  <h4>Batas Cakupan</h4><p>Argumen ini hanya membuktikan keberadaan representasi mulai dari 8, bukan menentukan representasi dengan jumlah keping minimum.</p>
  <h4>Keterkaitan</h4><p>Contoh ini menunjukkan bahwa langkah induksi dapat mengurangi bilangan beberapa satuan, sehingga memerlukan rentang kasus terdahulu, bukan semata-mata kasus sebelumnya.</p>
  <h4>Kesalahan umum</h4><p>Jangan menghilangkan pemeriksaan 8, 9, dan 10. Ketiganya memastikan bahwa pengurangan 3 pada langkah induksi tetap berakhir pada bilangan yang sudah tercakup.</p>
  </details>
  <details>
  <summary><h3>D. Kesetaraan logis dengan Prinsip Urutan Baik (Well-Ordering)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan hubungan antara induksi kuat dan Prinsip Urutan Baik pada bilangan bulat tak negatif. Hubungan tersebut dapat dipahami melalui argumen kasus tandingan terkecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa induksi kuat dan Prinsip Urutan Baik memberikan daya pembuktian yang setara.</p>
  <h4>Poin bahasan</h4><ul><li>Setiap himpunan tak kosong bilangan bulat tak negatif memiliki anggota terkecil.</li><li>Kontradiksi dari kasus tandingan terkecil.</li><li>Konversi gagasan induksi menjadi argumen keterurutan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Prinsip Urutan Baik menyatakan bahwa setiap himpunan tak kosong bilangan bulat tak negatif mempunyai elemen terkecil. Untuk suatu predikat $P(n)$, kasus tandingan ialah indeks $n$ yang membuat $P(n)$ salah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Andaikan basis dan langkah induksi kuat berlaku, tetapi ada kasus tandingan. Pilih kasus tandingan terkecil $m$. Karena basis benar, $m$ bukan indeks basis. Semua indeks yang lebih kecil memenuhi $P$, sehingga langkah induksi membuktikan $P(m)$, kontradiksi. Sebaliknya, bila Prinsip Urutan Baik berlaku, himpunan kasus tandingan yang tidak kosong memiliki elemen terkecil; argumen yang sama menghasilkan kontradiksi. Lehman, Leighton, dan Meyer (2015), Bab 2, membahas Prinsip Urutan Baik, sedangkan §5.2–5.3 membahas induksi kuat.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk pernyataan “setiap $n\ge4$ dapat ditulis sebagai jumlah bilangan 1 dan 4”, kasus $n=6$ memiliki representasi $6=1+1+4$. Dalam argumen kasus terkecil, jika 6 dianggap kasus tandingan, indeks terdahulu yang relevan, termasuk 5, harus diperiksa sebelum langkah pengurangan diterapkan.</li><li><strong>Latihan 1:</strong> Rumuskan kontradiksi yang timbul jika kasus tandingan terkecil melebihi batas basis.</li><li><strong>Latihan 2:</strong> Jelaskan mengapa himpunan kosong tidak memiliki kasus tandingan terkecil.</li></ul>
  <h4>Batas Cakupan</h4><p>Uraian ini membahas kesetaraan pada bilangan bulat tak negatif, bukan generalisasi ke semua himpunan terurut.</p>
  <h4>Keterkaitan</h4><p>Prinsip Urutan Baik memberi bentuk alternatif bagi pembuktian induksi yang dijelaskan dalam sumber MIT 6.042J.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyebut kasus terkecil tanpa memastikan bahwa himpunan kasus tandingan tidak kosong dan seluruh indeksnya berada dalam domain yang memiliki Prinsip Urutan Baik.</p>
  </details>
  <details>
  <summary><h3>E. Menentukan himpunan basis minimal dari aturan reduksi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas cara memilih basis dari aturan yang mereduksi indeks menjadi beberapa indeks lebih kecil. Istilah minimal merujuk pada basis yang diperlukan oleh aturan yang ditetapkan, bukan pada klaim bahwa tidak ada skema pembuktian lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kasus awal yang tidak dapat dijangkau oleh aturan reduksi dan memastikan setiap langkah berakhir pada kasus tersebut.</p>
  <h4>Poin bahasan</h4><ul><li>Indeks yang dapat direduksi.</li><li>Kasus awal yang tersisa.</li><li>Kecukupan dan minimalitas relatif terhadap aturan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Misalkan predikat $P(n)$ hendak dibuktikan untuk $n\ge0$, dengan aturan bahwa untuk $n\ge3$, kasus $P(n)$ mengikuti dari $P(n-2)$ dan $P(n-3)$. Indeks yang nilainya di bawah 3 tidak dapat diproses oleh aturan itu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil basis $P(0)$, $P(1)$, dan $P(2)$. Untuk setiap $n\ge3$, kedua indeks $n-2$ dan $n-3$ tidak negatif serta lebih kecil dari $n$. Induksi kuat kemudian membuktikan semua kasus. Lehman, Leighton, dan Meyer (2015), Bab 6, khususnya §6.1 dan §6.3, membahas definisi rekursif dan fungsi rekursif pada bilangan bulat tak negatif; prinsip pemilihan basis di sini tetap dibatasi pada pembuktian induksi.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk $n=5$, aturan merujuk pada indeks $3$ dan $2$. Indeks 3, pada gilirannya, merujuk pada 1 dan 0. Jadi semua nilai yang diperlukan berada dalam rantai yang berakhir pada basis $0,1,2$.</li><li><strong>Latihan 1:</strong> Untuk aturan yang berlaku bagi $n\ge4$ dan merujuk pada $n-1$ serta $n-4$, tentukan basis yang aman pada domain $n\ge0$.</li><li><strong>Latihan 2:</strong> Jelaskan mengapa basis $P(0)$ saja belum cukup bagi aturan pada subbab ini.</li></ul>
  <h4>Batas Cakupan</h4><p>Pembahasan tidak mencakup konstruksi program rekursif atau analisis terminasi algoritma tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Pemilihan basis berkaitan langsung dengan panjang reduksi terbesar dan batas awal aturan, sementara induksi dasar dibahas dalam Buku 18.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyatakan basis minimal secara mutlak. Nyatakan selalu aturan reduksi dan domain yang menjadi dasar penilaian minimalitas tersebut.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Struktur bukti induksi kuat</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara menyusun bukti induksi kuat, mulai dari penetapan predikat dan indeks awal hingga pemeriksaan setiap langkah reduksi. Pembahasan dibatasi pada struktur bukti; induksi dasar dibahas dalam Buku 18, sedangkan struktur formula proposisi dan pemrograman rekursif tingkat lanjut berada di luar cakupan buku ini.</p>
  <details>
  <summary><h3>A. Merumuskan predikat P(n) dan indeks awal n0 secara tegas</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menekankan ketepatan pernyataan yang hendak dibuktikan dan penentuan indeks awal yang sesuai. Pemilihan keduanya menentukan dasar serta rentang sah bagi langkah induktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menyatakan predikat $P(n)$ dengan jelas serta menetapkan bilangan bulat awal $n_0$ yang membuat klaim bermakna dan dapat menjadi dasar bukti.</p>
  <h4>Poin bahasan</h4><ul><li>Menentukan domain indeks, biasanya bilangan bulat.</li><li>Membedakan klaim umum dari kasus dasar.</li><li>Memastikan setiap kuantor dan syarat dalam predikat dinyatakan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Predikat $P(n)$ ialah pernyataan yang nilai kebenarannya bergantung pada indeks $n$. Indeks awal $n_0$ menandai bilangan terkecil dalam rentang yang hendak dibuktikan, sehingga sasaran bukti adalah $P(n)$ untuk setiap $n\ge n_0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tuliskan dahulu klaim sebagai “untuk setiap bilangan bulat $n\ge n_0$, berlaku $P(n)$”. Periksa bahwa rumus dalam $P(n)$ terdefinisi pada $n_0$, lalu buktikan kasus dasar sebelum merumuskan hipotesis induksi. Penetapan indeks awal dan perumusan klaim merupakan bagian penting dari pembuktian induksi dalam Hammack (2018), Bab 10.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Klaim $P(n): 1+2+\cdots+n=n(n+1)/2$ dimulai pada $n_0=1$. Untuk kasus dasar, $1=1(2)/2=1$.</li><li><strong>Latihan 1:</strong> Rumuskan predikat dan indeks awal untuk klaim bahwa $n^2\ge n$ bagi bilangan bulat positif.</li><li><strong>Latihan 2:</strong> Tentukan apakah klaim $2^n\ge n+1$ dapat dimulai dari $n_0=0$, lalu periksa kasus dasarnya.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak mengembangkan teknik induksi dasar secara lengkap. Materi induksi dasar dirujuk ke Buku 18.</p>
  <h4>Keterkaitan</h4><p>Lehman, Leighton, dan Meyer (2015), *Mathematics for Computer Science*, §5.2–5.3, membahas induksi dan induksi kuat; Hammack (2018), Bab 10, mengulas induksi matematis.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah tidak menyebutkan domain $n$, memilih indeks awal yang tidak membuat ekspresi terdefinisi, atau menulis klaim tanpa kuantor yang jelas.</p>
  </details>
  <details>
  <summary><h3>B. Menyusun hipotesis induksi kuat untuk seluruh m dengan n0 &lt;= m &lt;= k</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan bentuk hipotesis induksi kuat sebagai kumpulan asumsi untuk semua indeks sebelumnya dalam rentang yang relevan. Rentang tersebut harus ditulis eksplisit agar penggunaannya dapat diperiksa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membedakan hipotesis induksi biasa dari hipotesis induksi kuat dan menggunakan hipotesis yang terakhir secara tepat.</p>
  <h4>Poin bahasan</h4><ul><li>Menuliskan asumsi untuk setiap $m$ dalam rentang.</li><li>Menghubungkan rentang asumsi dengan sasaran $P(k+1)$.</li><li>Menggunakan satu atau lebih kasus terdahulu sesuai kebutuhan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk membuktikan $P(n)$ bagi setiap $n\ge n_0$, hipotesis induksi kuat pada tahap $k$ menyatakan bahwa $P(m)$ berlaku untuk semua bilangan bulat $m$ dengan $n_0\le m\le k$. Sasaran tahap itu ialah membuktikan $P(k+1)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Nyatakan asumsi sebagai “andaikan $P(m)$ benar untuk setiap $m$ dengan $n_0\le m\le k$”. Kemudian, tanpa menganggap kesimpulan $P(k+1)$, turunkan kesimpulan tersebut dari asumsi dan definisi masalah. Bentuk hipotesis ini sejalan dengan pembahasan induksi kuat dalam Lehman, Leighton, dan Meyer (2015), §5.3.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Setiap jumlah bulat $n\ge18$ dapat dibayar dengan perangko bernilai 4 dan 7. Kasus awal: $18=7+7+4$, $19=7+4+4+4$, $20=4+4+4+4+4$, dan $21=7+7+7$. Untuk $n=25$, pemecahan $25=4+21$ memakai kasus terdahulu $21$.</li><li><strong>Latihan 1:</strong> Tuliskan hipotesis kuat pada tahap $k=24$ untuk klaim perangko tersebut.</li><li><strong>Latihan 2:</strong> Jelaskan mengapa asumsi hanya $P(k)$ belum tentu cukup ketika reduksi menghasilkan indeks lebih kecil dari $k$.</li></ul>
  <h4>Batas Cakupan</h4><p>Contoh ini memperkenalkan bentuk hipotesis, tetapi belum membuktikan langkah induktif untuk seluruh nilai berikutnya.</p>
  <h4>Keterkaitan</h4><p>Lehman, Leighton, dan Meyer (2015), §5.2–5.3, menjelaskan prinsip urutan baik serta induksi kuat sebagai metode pembuktian.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyatakan bahwa hanya $P(k)$ yang diasumsikan jika argumen memerlukan $P(j)$ untuk suatu $j&lt;k$. Jangan pula memasukkan $P(k+1)$ ke dalam hipotesis.</p>
  </details>
  <details>
  <summary><h3>C. Membuktikan langkah induktif P(k+1) dengan pemecahan kasus</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memusatkan perhatian pada strategi membuktikan kasus berikutnya dengan memecahnya menjadi kasus yang lebih kecil. Pemecahan harus menghasilkan indeks yang tercakup dalam hipotesis kuat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu memilih pemecahan kasus yang sesuai dengan struktur klaim dan menautkan setiap bagian pemecahan dengan hipotesis induksi.</p>
  <h4>Poin bahasan</h4><ul><li>Mengidentifikasi alasan pemecahan kasus diperlukan.</li><li>Memilih objek atau indeks yang lebih kecil.</li><li>Menjelaskan bagaimana hasil pada kasus kecil membentuk kasus sasaran.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Langkah induktif kuat membuktikan $P(k+1)$ dengan mengandaikan $P(m)$ untuk semua $n_0\le m\le k$. Pemecahan kasus ialah penguraian sasaran menjadi satu atau beberapa bagian yang memungkinkan penerapan asumsi tersebut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil objek yang memenuhi sasaran $k+1$. Pisahkan kasus sederhana, lalu uraikan kasus lainnya menjadi bagian berukuran lebih kecil. Buktikan setiap indeks yang muncul memenuhi rentang hipotesis, terapkan asumsi terkait, dan simpulkan $P(k+1)$. Metode induksi kuat dan contoh pembuktian bilangan dibahas dalam Lehman, Leighton, dan Meyer (2015), §5.3.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk klaim bahwa setiap bilangan bulat $n\ge2$ merupakan hasil kali bilangan prima, ambil $n=84$. Karena $84=2\cdot42$ dan $42=2\cdot3\cdot7$, diperoleh $84=2\cdot2\cdot3\cdot7$, hasil kali bilangan prima. Dalam bukti umum, jika $n$ bukan prima, tulis $n=ab$ dengan $2\le a,b&lt;n$.</li><li><strong>Latihan 1:</strong> Uraikan $45$ menjadi hasil kali bilangan prima melalui pemecahan faktor.</li><li><strong>Latihan 2:</strong> Jelaskan mengapa bilangan prima menjadi kasus langsung dalam klaim tersebut.</li></ul>
  <h4>Batas Cakupan</h4><p>Contoh digunakan untuk menunjukkan bentuk reduksi, bukan untuk membahas teorema aritmetika secara lebih luas.</p>
  <h4>Keterkaitan</h4><p>Lehman, Leighton, dan Meyer (2015), §5.3, menyajikan induksi kuat; Levin (2021), bagian *Induction*, membahas penerapan induksi pada argumen matematis diskret.</p>
  <h4>Kesalahan umum</h4><p>Jangan menguraikan sasaran menjadi faktor yang sama dengan sasaran atau lebih besar darinya. Hal itu tidak memberi indeks terdahulu yang dapat digunakan.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi lengkap bahwa seluruh cabang reduksi masuk rentang hipotesis</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pemeriksaan formal atas setiap indeks yang dihasilkan oleh reduksi. Keabsahan langkah induktif bergantung pada bukti bahwa semua indeks tersebut berada dalam rentang hipotesis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu memverifikasi batas bawah dan batas atas indeks pada setiap cabang reduksi sebelum menggunakan hipotesis induksi.</p>
  <h4>Poin bahasan</h4><ul><li>Memeriksa bahwa indeks hasil reduksi tidak kurang dari $n_0$.</li><li>Memeriksa bahwa indeks tersebut tidak melampaui $k$.</li><li>Menangani kasus kecil yang tidak mengikuti pola reduksi umum.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pada tahap sasaran $P(k+1)$, rentang hipotesis ialah $[n_0,k]$ untuk indeks bulat. Setiap indeks $r$ yang digunakan harus memenuhi $n_0\le r\le k$; pemeriksaan ini berlaku pada semua cabang argumen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap cabang, tuliskan relasi reduksi dan batas indeks secara terpisah. Jika $r=(k+1)-c$ dengan $c\ge1$, batas atas $r\le k$ langsung terpenuhi; batas bawah tetap harus dibuktikan dari syarat kasus. Jika satu batas gagal, tangani nilai terkait sebagai kasus dasar tambahan.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada pembuktian perangko bernilai 4 dan 7, untuk $n\ge22$ gunakan $n=4+(n-4)$. Indeks terdahulu memenuhi $18\le n-4\le k$ saat sasaran $n=k+1$: batas bawah berasal dari $n\ge22$, sedangkan batas atasnya ialah $n-4=k-3\le k$.</li><li><strong>Latihan 1:</strong> Jika reduksi menghasilkan $r=n-7$ dan sasaran $n=k+1$, tentukan syarat pada $n$ agar $r\le k$.</li><li><strong>Latihan 2:</strong> Periksa apakah indeks $r=(k+1)/2$ masuk rentang hipotesis ketika $k\ge3$ dan $n_0=2$.</li></ul>
  <h4>Batas Cakupan</h4><p>Pemeriksaan ini berfokus pada kelayakan indeks, bukan pada pemilihan strategi reduksi yang paling efisien.</p>
  <h4>Keterkaitan</h4><p>Prinsip urutan baik pada Lehman, Leighton, dan Meyer (2015), Bab 2, mendukung penalaran bahwa kasus lebih kecil dapat digunakan secara teratur.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah memeriksa hanya satu cabang, mengabaikan batas bawah, atau menganggap bahwa setiap indeks yang lebih kecil otomatis berada di atas $n_0$.</p>
  </details>
  <details>
  <summary><h3>E. Templat penulisan bukti induksi kuat yang rapi dan terukur</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merangkum urutan penulisan bukti agar asumsi, kasus dasar, reduksi, dan kesimpulan mudah diaudit. Templat yang konsisten membantu menunjukkan secara terbuka ketergantungan setiap langkah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menyusun bukti induksi kuat yang lengkap, teratur, dan menyatakan penggunaan hipotesis secara eksplisit.</p>
  <h4>Poin bahasan</h4><ul><li>Menulis klaim dan kasus dasar.</li><li>Menyatakan hipotesis kuat dengan rentang indeks.</li><li>Menutup bukti dengan kesimpulan yang sesuai dengan kuantor awal.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Templat bukti induksi kuat terdiri atas pernyataan klaim $P(n)$ untuk $n\ge n_0$, pembuktian kasus awal, dan langkah induktif yang mengasumsikan semua $P(m)$ pada rentang $n_0\le m\le k$ untuk membuktikan $P(k+1)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun bukti dalam urutan berikut: nyatakan klaim; buktikan kasus dasar yang diperlukan; ambil $k\ge n_0$; andaikan $P(m)$ berlaku untuk setiap $n_0\le m\le k$; buktikan $P(k+1)$ dengan mencatat asumsi yang dipakai; lalu simpulkan klaim untuk semua $n\ge n_0$. Untuk beberapa kasus dasar, cantumkan semuanya sebelum langkah induktif.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Klaim setiap bilangan bulat $n\ge2$ dapat ditulis sebagai jumlah beberapa bilangan berpangkat dua yang berbeda. Untuk $n=19$, diperoleh $19=16+2+1$, dengan $16=2^4$, $2=2^1$, dan $1=2^0$.</li><li><strong>Latihan 1:</strong> Tulis pembuka bukti induksi kuat untuk klaim representasi tersebut dengan indeks awal $2$.</li><li><strong>Latihan 2:</strong> Buat templat langkah induktif yang menyebutkan secara eksplisit indeks setiap kasus terdahulu yang digunakan.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini memberikan kerangka penulisan, bukan pembahasan algoritme untuk mencari representasi atau pemrograman rekursif tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Lehman, Leighton, dan Meyer (2015), Bab 6, khususnya §6.1 dan §6.3, membahas definisi rekursif dan fungsi rekursif pada bilangan bulat nonnegatif. Levin (2021) membahas induksi serta penyelesaian relasi rekurensi; pembahasan tersebut terkait, tetapi bukan pengganti templat bukti ini.</p>
  <h4>Kesalahan umum</h4><p>Hindari menghilangkan kasus dasar, memakai hipotesis tanpa menyebut indeksnya, atau menutup bukti tanpa kembali pada klaim untuk seluruh $n\ge n_0$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Induksi kuat pada faktorisasi dan bilangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggunakan induksi kuat untuk membuktikan hasil tentang faktorisasi prima, keterbagian, dan representasi bilangan. Pembahasan berfokus pada struktur bukti dan pemeriksaan langkah reduksi, bukan pada teori bilangan yang lebih lanjut.</p>
  <details>
  <summary><h3>A. Eksistensi faktorisasi prima untuk setiap $n \ge 2$</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membuktikan bahwa setiap bilangan bulat yang sekurang-kurangnya 2 dapat ditulis sebagai hasil kali bilangan prima. Fokusnya adalah eksistensi, bukan keunikan susunan faktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami penggunaan induksi kuat untuk membangun faktorisasi prima bagi setiap bilangan bulat $n \ge 2$.</p>
  <h4>Poin bahasan</h4><ul><li>Kasus dasar $n=2$.</li><li>Pemisahan kasus bilangan prima dan bilangan komposit.</li><li>Penerapan hipotesis induksi pada faktor yang lebih kecil.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Bilangan prima adalah bilangan bulat lebih besar dari 1 yang hanya memiliki pembagi positif 1 dan dirinya sendiri. Bilangan komposit adalah bilangan bulat lebih besar dari 1 yang bukan prima.</p>
  <h4>Rumus &amp; prosedur</h4><p>Andaikan pernyataan berlaku untuk semua bilangan bulat dari 2 sampai $n-1$. Jika $n$ prima, faktorisasi sudah diperoleh. Jika $n$ komposit, terdapat $a,b$ dengan $n=ab$ dan $2 \le a,b<n$; faktorkan $a$ dan $b$ menggunakan hipotesis induksi, lalu gabungkan hasilnya. Pola ini sejalan dengan pembahasan induksi kuat pada Lehman, Leighton, dan Meyer (2015), §5.2–5.3, serta Hammack (2018), Bab 10.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> $18=2\cdot9=2\cdot3\cdot3$, sehingga 18 merupakan hasil kali bilangan prima.</li><li><strong>Latihan 1:</strong> Buktikan bahwa 35 memiliki faktorisasi prima dengan menerapkan pemisahan kasus tersebut.</li><li><strong>Latihan 2:</strong> Jelaskan mengapa faktor komposit dapat terus diuraikan hingga seluruh faktor menjadi prima.</li></ul>
  <h4>Batas Cakupan</h4><p>Keunikan faktorisasi tidak dibuktikan di sini. Pembahasan juga tidak mencakup algoritme faktorisasi untuk bilangan besar.</p>
  <h4>Keterkaitan</h4><p>Hasil ini memakai prinsip induksi kuat; hubungan induksi dengan prinsip urutan baik dibahas Lehman, Leighton, dan Meyer (2015), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Jangan menerapkan hipotesis induksi kepada $n$ sendiri. Hipotesis hanya tersedia untuk bilangan yang lebih kecil daripada $n$.</p>
  </details>
  <details>
  <summary><h3>B. Bukti bahwa setiap bilangan bulat $\ge 2$ habis dibagi minimal satu prima</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membuktikan keberadaan pembagi prima, yang merupakan konsekuensi langsung dari faktorisasi prima. Perhatian utama ialah membedakan faktor prima dari faktor yang sekadar lebih kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun bukti induksi kuat bahwa setiap bilangan bulat $n \ge 2$ memiliki pembagi yang prima.</p>
  <h4>Poin bahasan</h4><ul><li>Kasus ketika $n$ sendiri prima.</li><li>Kasus ketika $n$ komposit.</li><li>Pewarisan pembagi prima dari faktor yang lebih kecil.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Bilangan prima $p$ membagi $n$ apabila terdapat bilangan bulat $k$ sehingga $n=pk$. Notasi $p\mid n$ menyatakan bahwa $p$ membagi $n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan induksi kuat pada $n \ge 2$. Jika $n$ prima, maka $n\mid n$. Jika $n$ komposit, tulis $n=ab$ dengan $2 \le a<n$. Berdasarkan hipotesis induksi, ada prima $p$ yang membagi $a$; karena $a\mid n$, diperoleh $p\mid n$. Argumen ini merupakan penerapan ringkas induksi pada bilangan bulat, sejalan dengan Hammack (2018), Bab 10, dan pembahasan induksi kuat Lehman, Leighton, dan Meyer (2015), §5.2–5.3.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> $26=2\cdot13$, sehingga 2 adalah bilangan prima yang membagi 26.</li><li><strong>Latihan 1:</strong> Tentukan pembagi prima dari 39 dan verifikasi keterbagiannya.</li><li><strong>Latihan 2:</strong> Lengkapi bukti induksi untuk $n=2$ dan jelaskan mengapa $n$ komposit memiliki faktor $a$ dengan $2 \le a<n$.</li></ul>
  <h4>Batas Cakupan</h4><p>Bukti ini tidak menentukan banyaknya pembagi prima atau pangkat kemunculannya. Pembuktian keunikan faktorisasi juga berada di luar cakupan. Rujukan: Lehman, Leighton, &amp; Meyer (2015), <em>Mathematics for Computer Science</em>, §5.2; Hammack (2018), <em>Book of Proof</em>, Bab 10.</p>
  <h4>Keterkaitan</h4><p>Hasil ini dapat diturunkan dari eksistensi faktorisasi prima, tetapi bukti langsung memperlihatkan bagaimana induksi kuat bekerja pada faktor proper.</p>
  <h4>Kesalahan umum</h4><p>Untuk kasus komposit, jangan menyatakan bahwa $n$ sendiri prima. Ambil faktor yang lebih kecil, lalu gunakan hipotesis induksi pada faktor itu.</p>
  </details>
  <details>
  <summary><h3>C. Membedakan eksistensi dan ketunggalan faktorisasi prima</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan dua klaim yang sering tercampur: adanya faktorisasi prima dan keunikan faktorisasi tersebut. Bukti induksi pada subbab ini menetapkan eksistensi saja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali cakupan kesimpulan induksi kuat dan memahami informasi tambahan yang diperlukan untuk menyatakan keunikan.</p>
  <h4>Poin bahasan</h4><ul><li>Makna eksistensi sebagai adanya suatu representasi.</li><li>Makna ketunggalan sebagai kesetaraan semua representasi.</li><li>Peran teorema bahwa prima yang membagi hasil kali membagi salah satu faktor.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Eksistensi menyatakan bahwa terdapat faktorisasi prima untuk $n$. Ketunggalan menyatakan bahwa faktorisasi itu unik hingga urutan faktor. Secara formal, urutan hasil kali tidak dianggap membedakan faktorisasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Induksi kuat pada $n$ membangun satu faktorisasi dengan memecah bilangan komposit menjadi faktor lebih kecil. Untuk membuktikan ketunggalan, diperlukan argumen tambahan: jika prima $p$ membagi hasil kali prima di sisi lain, sifat pembagi prima memastikan $p$ sama dengan salah satu faktor di sisi itu. Faktor yang sama dapat dicoret, lalu argumen diteruskan. Rujukan tentang induksi pada faktorisasi terdapat pada Lehman, Leighton, dan Meyer (2015), §5.2–5.3; prinsip pembuktian induksinya juga dibahas Hammack (2018), Bab 10.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> $30=2\cdot3\cdot5$ menunjukkan satu faktorisasi prima. Menulisnya sebagai $5\cdot2\cdot3$ hanya mengubah urutan, bukan faktorisasi hingga urutan.</li><li><strong>Latihan 1:</strong> Nyatakan klaim eksistensi untuk 42 dengan menuliskan satu faktorisasi primanya.</li><li><strong>Latihan 2:</strong> Jelaskan mengapa menemukan satu faktorisasi untuk suatu bilangan belum membuktikan keunikannya.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak memberikan bukti lengkap teorema dasar aritmetika. Fokusnya adalah mengenali batas kesimpulan dari bukti eksistensi.</p>
  <h4>Keterkaitan</h4><p>Induksi kuat membangun objek berdasarkan objek yang lebih kecil; pembuktian keunikan memerlukan sifat keterbagian tambahan, bukan induksi eksistensi semata.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan keunikan hanya karena prosedur pemfaktoran yang dicoba menghasilkan jawaban yang sama. Perlu bukti bahwa semua kemungkinan faktorisasi cocok.</p>
  </details>
  <details>
  <summary><h3>D. Dekomposisi biner: setiap $n \ge 1$ sebagai jumlah pangkat 2 berbeda</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membuktikan bahwa setiap bilangan bulat positif dapat dinyatakan sebagai jumlah pangkat 2 yang berbeda. Bukti menggunakan induksi kuat dan pembagian dengan 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun representasi biner dengan argumen induksi yang menjamin tidak ada pangkat 2 yang digunakan lebih dari sekali.</p>
  <h4>Poin bahasan</h4><ul><li>Kasus dasar untuk $n=1$.</li><li>Pemisahan bilangan genap dan ganjil.</li><li>Pengangkatan pangkat 2 pada representasi hasil bagi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pangkat 2 adalah bilangan berbentuk $2^j$ dengan bilangan bulat $j\ge0$. Jumlah pangkat 2 berbeda berarti setiap nilai $2^j$ muncul paling banyak satu kali.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $n=1$, gunakan $1=2^0$. Andaikan klaim berlaku bagi semua bilangan positif yang lebih kecil daripada $n$. Jika $n=2m$, uraikan $m$ menggunakan hipotesis induksi lalu kalikan setiap suku dengan 2; pangkat yang dihasilkan tetap berbeda. Jika $n=2m+1$, uraikan $m$ lalu kalikan suku-sukunya dengan 2 dan tambahkan $2^0$. Semua suku hasil pengalian genap, sehingga berbeda dari 1. Pendekatan definisi rekursif dan fungsi pada bilangan nonnegatif berkaitan dengan Lehman, Leighton, dan Meyer (2015), Bab 6, §6.1 dan §6.3.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> $13=8+4+1=2^3+2^2+2^0$, dengan ketiga pangkat berbeda.</li><li><strong>Latihan 1:</strong> Uraikan 22 sebagai jumlah pangkat 2 berbeda.</li><li><strong>Latihan 2:</strong> Jelaskan mengapa langkah untuk bilangan ganjil tidak mengulang suku $2^0$.</li></ul>
  <h4>Batas Cakupan</h4><p>Keunikan representasi biner tidak dibuktikan secara terpisah. Subbab ini juga tidak membahas operasi aritmetika biner atau implementasi komputer.</p>
  <h4>Keterkaitan</h4><p>Pembuktian ini memperlihatkan induksi kuat pada bilangan dan gagasan definisi rekursif yang dibahas dalam Lehman, Leighton, dan Meyer (2015), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Dalam kasus ganjil, pastikan hasil kali 2 terhadap setiap suku menghasilkan pangkat positif, sehingga penambahan 1 tetap memberikan pangkat yang berbeda.</p>
  </details>
  <details>
  <summary><h3>E. Latihan pembuktian keterbagian dengan indeks lompatan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini melatih induksi pada indeks yang bertambah lebih dari satu atau mengikuti pola tertentu. Contohnya menggunakan keterbagian selisih pangkat, dengan basis yang dipilih sesuai struktur indeks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun bukti keterbagian ketika langkah induksi menghubungkan indeks $k$ dengan indeks $k+1$, sementara sifat yang diinginkan berlaku pada indeks tertentu.</p>
  <h4>Poin bahasan</h4><ul><li>Memilih pernyataan induksi yang sesuai.</li><li>Menggunakan pemfaktoran untuk mempertahankan pembagi.</li><li>Menangani indeks genap melalui parameter baru.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Notasi $a\mid b$ berarti $b$ merupakan kelipatan bulat dari $a$. Indeks lompatan merujuk pada pembuktian yang bergerak melalui suburutan indeks, misalnya indeks genap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan $3\mid(4^k-1)$ bagi $k\ge1$, gunakan $4\equiv1\pmod 3$. Secara induktif, $4^{k+1}-1=4(4^k-1)+3$; jika $3$ membagi $4^k-1$, maka $3$ membagi ruas kanan. Untuk pola indeks genap, tetapkan $k=2j$ dan buktikan pernyataan terhadap $j$, bukan dengan menganggap semua indeks berurutan tercakup. Levin (2021), bagian *Induction* dan *Solving Recurrence Relations*, membahas penggunaan induksi dan relasi untuk menata argumen bertahap.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk $k=3$, $4^3-1=64-1=63=3\cdot21$.</li><li><strong>Latihan 1:</strong> Buktikan dengan induksi bahwa $5\mid(6^k-1)$ untuk setiap $k\ge1$.</li><li><strong>Latihan 2:</strong> Buktikan bahwa $8\mid(9^{2j}-1)$ untuk setiap $j\ge1$ dengan memilih parameter indeks secara tepat.</li></ul>
  <h4>Batas Cakupan</h4><p>Pembahasan terbatas pada pola keterbagian sederhana. Kongruensi lanjutan dan teorema struktur bilangan tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Relasi antara suku berturutan menghubungkan induksi dengan definisi rekursif; lihat Lehman, Leighton, dan Meyer (2015), Bab 6, §6.1 dan §6.3.</p>
  <h4>Kesalahan umum</h4><p>Jangan membuktikan kasus genap saja lalu mengklaim hasil berlaku untuk semua indeks. Nyatakan dengan tepat himpunan indeks yang sedang dibuktikan.</p>
  </details>
  <details>
  <summary><h3>F. Audit langkah reduksi pembagi sejati agar selalu di bawah $n$</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa syarat kunci dalam induksi kuat pada faktorisasi: setiap bilangan yang menjadi masukan hipotesis induksi harus benar-benar lebih kecil daripada $n$. Audit ini mencegah penggunaan hipotesis secara melingkar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan reduksi dari bilangan komposit menuju faktor yang lebih kecil sah secara logis.</p>
  <h4>Poin bahasan</h4><ul><li>Arti pembagi sejati untuk bilangan yang sedang difaktorkan.</li><li>Hubungan faktor dengan hasil kali.</li><li>Pemeriksaan batas bawah dan batas atas faktor.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk bilangan bulat $n>1$, pembagi sejati positif adalah pembagi positif selain 1 dan $n$. Jika $n=ab$ dan $a,b>1$, kedua faktor disebut faktor nontrivial.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $n=ab$ dengan $a,b>1$, maka $b\ge2$, sehingga $a= n/b\le n/2<n$. Demikian pula, $a\ge2$ memberi $b=n/a\le n/2<n$. Karena itu, kedua faktor berada di antara 2 dan $n-1$, tepat dalam rentang hipotesis induksi kuat. Prinsip pemilihan bilangan terkecil yang gagal, terkait prinsip urutan baik, dapat dibandingkan dengan Lehman, Leighton, dan Meyer (2015), Bab 2.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk $n=42$, pilih $a=6$ dan $b=7$. Keduanya lebih besar dari 1 dan lebih kecil dari 42, serta $6\cdot7=42$.</li><li><strong>Latihan 1:</strong> Audit faktor $a=5$ dan $b=11$ untuk $n=55$ dengan memeriksa semua pertidaksamaan yang diperlukan.</li><li><strong>Latihan 2:</strong> Jelaskan mengapa pemisahan $n=1\cdot n$ tidak memberi reduksi yang sah.</li></ul>
  <h4>Batas Cakupan</h4><p>Audit ini berlaku untuk reduksi melalui faktor bilangan bulat positif. Reduksi pada struktur matematika lain dapat memerlukan ukuran atau urutan yang berbeda. Rujukan: Lehman, Leighton, &amp; Meyer (2015), <em>Mathematics for Computer Science</em>, §5.2–5.3; Levin (2021), <em>Discrete Mathematics: An Open Introduction</em>, Bagian <em>Induction</em>.</p>
  <h4>Keterkaitan</h4><p>Langkah ini menopang bukti eksistensi faktorisasi pada subbab A dan setiap induksi kuat yang menguraikan objek menjadi bagian lebih kecil.</p>
  <h4>Kesalahan umum</h4><p>Jangan hanya menyebut faktor sebagai “lebih kecil” tanpa memeriksa syarat faktor lain lebih besar dari 1. Kasus faktor 1 tidak menghasilkan reduksi kedua yang diperlukan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Induksi kuat pada barisan Fibonacci</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggunakan induksi kuat untuk membuktikan sifat pertumbuhan dan keterbagian barisan Fibonacci. Pembahasan dibatasi pada definisi rekursif, beberapa sifat dasar, dan ketelitian dalam memilih kasus dasar, bukan pada penyelesaian umum relasi rekurensi.</p>
  <details>
  <summary><h3>A. Definisi rekursif dua suku awal F0=0, F1=1 dan sifat monoton</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan definisi Fibonacci dan menurunkan sifat monoton dari relasinya. Fokusnya adalah sifat barisan, bukan teknik mencari rumus eksplisit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bagaimana dua nilai awal dan satu aturan rekursif menentukan seluruh suku barisan Fibonacci, serta membuktikan bahwa barisan tersebut tidak menurun.</p>
  <h4>Poin bahasan</h4><ul><li>Nilai awal $F_0=0$ dan $F_1=1$.</li><li>Aturan $F_{n+2}=F_{n+1}+F_n$ untuk $n\geq 0$.</li><li>Sifat $F_{n+1}\geq F_n$ untuk $n\geq 0$.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Barisan Fibonacci adalah barisan $(F_n)_{n\geq 0}$ yang ditentukan oleh $F_0=0$, $F_1=1$, dan $F_{n+2}=F_{n+1}+F_n$. Indeksnya merupakan bilangan bulat taknegatif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan sifat monoton, gunakan $F_{n+1}-F_n=F_{n-1}\geq 0$ ketika $n\geq 1$, karena setiap suku taknegatif. Untuk $n=0$, periksa langsung $F_1\geq F_0$. Bahkan, $F_{n+1}>F_n$ jika $n\geq 2$, sebab $F_{n-1}>0$.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> $F_2=1$, $F_3=2$, dan $F_4=3$, sehingga $F_2&lt;F_3&lt;F_4$.</li><li><strong>Latihan 1:</strong> Hitung $F_5$ dan $F_6$ dari relasi rekursif.</li><li><strong>Latihan 2:</strong> Buktikan bahwa $F_{n+1}>F_n$ untuk setiap $n\geq 2$.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas rumus tertutup Fibonacci atau sifat asimtotik barisan.</p>
  <h4>Keterkaitan</h4><p>Definisi rekursif dan pembuktian induktif dibahas dalam Lehman, Leighton, dan Meyer (2015), Bab 6, §6.1 dan §6.3; lihat pula Hammack (2018), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Jangan menganggap pertambahan selalu ketat sejak indeks pertama: $F_1=F_2=1$. Pastikan pula relasi rekursif hanya diterapkan pada indeks yang memenuhi syaratnya.</p>
  </details>
  <details>
  <summary><h3>B. Batas atas pertumbuhan eksponensial F_n &lt; 2^n untuk n &gt;= 1</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membuktikan batas atas sederhana bagi suku Fibonacci menggunakan induksi kuat. Batas tersebut menunjukkan bahwa pertumbuhan barisan tidak melampaui pangkat dua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa $F_n&lt;2^n$ untuk setiap bilangan bulat $n\geq 1$ dengan memanfaatkan dua suku sebelumnya.</p>
  <h4>Poin bahasan</h4><ul><li>Pernyataan yang dibuktikan berlaku untuk semua indeks positif.</li><li>Kasus dasar harus mencakup indeks 1 dan 2.</li><li>Langkah induksi memakai hipotesis pada indeks sebelumnya.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>$F_n$ menyatakan suku ke-$n$ Fibonacci. Induksi kuat mengizinkan penggunaan seluruh pernyataan terdahulu yang indeksnya memenuhi syarat, termasuk untuk $F_{n-1}$ dan $F_{n-2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kasus dasar: $F_1=1&lt;2$ dan $F_2=1&lt;4$. Untuk $n\geq 3$, andaikan $F_j&lt;2^j$ bagi setiap $1\leq j&lt;n$. Maka $F_n=F_{n-1}+F_{n-2}&lt;2^{n-1}+2^{n-2}=3\cdot 2^{n-2}&lt;2^n$. Jadi pernyataan berlaku untuk semua $n\geq 1$.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> $F_6=8$, sedangkan $2^6=64$, sehingga $F_6&lt;2^6$.</li><li><strong>Latihan 1:</strong> Verifikasi ketaksamaan untuk $n=3$ dan $n=4$.</li><li><strong>Latihan 2:</strong> Tuliskan alasan bahwa $3\cdot 2^{n-2}&lt;2^n$ untuk $n\geq 3$.</li></ul>
  <h4>Batas Cakupan</h4><p>Batas ini bukan perkiraan paling tajam dan tidak menentukan nilai limit rasio suku berurutan.</p>
  <h4>Keterkaitan</h4><p>Teknik induksi kuat dan struktur hipotesisnya sejalan dengan Lehman, Leighton, dan Meyer (2015), §5.2–5.3, serta Hammack (2018), Bab 10. Pembahasan induksi juga terdapat pada Levin (2021), bagian *Induction*.</p>
  <h4>Kesalahan umum</h4><p>Memeriksa hanya satu kasus dasar tidak cukup karena langkah rekursif memakai dua indeks terdahulu. Jangan pula mengganti ketaksamaan ketat dengan kesimpulan yang tidak didukung langkah induksi.</p>
  </details>
  <details>
  <summary><h3>C. Batas bawah rasio emas F_n &gt;= phi^(n-2) untuk n &gt;= 2</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membuktikan batas bawah Fibonacci yang melibatkan rasio emas. Pembuktian hanya memakai identitas aljabar untuk $\phi$ dan relasi rekursif, bukan rumus eksplisit barisan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa $F_n\geq \phi^{n-2}$ untuk seluruh $n\geq 2$, dengan $\phi=(1+\sqrt{5})/2$.</p>
  <h4>Poin bahasan</h4><ul><li>Identitas $\phi^2=\phi+1$.</li><li>Dua kasus dasar untuk memulai induksi kuat.</li><li>Penggabungan batas bawah bagi dua suku sebelumnya.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Bilangan $\phi=(1+\sqrt{5})/2$ adalah rasio emas dan memenuhi $\phi&gt;1$ serta $\phi^2=\phi+1$. Eksponen $n-2$ bernilai taknegatif pada domain yang dinyatakan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $n=2$, $F_2=1=\phi^0$. Untuk $n=3$, $F_3=2\geq\phi$, sebab $\phi&lt;2$. Ambil $n\geq 4$ dan andaikan batas berlaku bagi indeks terdahulu yang relevan. Maka $F_n=F_{n-1}+F_{n-2}\geq\phi^{n-3}+\phi^{n-4}=\phi^{n-4}(\phi+1)=\phi^{n-2}$. Ini membuktikan klaim dengan induksi kuat.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk $n=5$, $F_5=5$ dan $\phi^3=2\phi+1=2+\sqrt{5}\approx 4{,}236$, sehingga $F_5\geq\phi^3$.</li><li><strong>Latihan 1:</strong> Buktikan $\phi&lt;2$ dari definisi $\phi$.</li><li><strong>Latihan 2:</strong> Terapkan langkah induksi untuk memperoleh batas bagi $F_6$.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak menurunkan rumus Binet ataupun membahas galat pendekatan suku Fibonacci.</p>
  <h4>Keterkaitan</h4><p>Induksi kuat dibahas oleh Lehman, Leighton, dan Meyer (2015), §5.2–5.3, serta Hammack (2018), Bab 10. Levin (2021), bagian *Solving Recurrence Relations*, memberi konteks lebih lanjut tentang relasi rekurensi.</p>
  <h4>Kesalahan umum</h4><p>Jangan memulai induksi pada $n=1$, sebab eksponen yang dinyatakan dan batas tersebut tidak mencakup kasus itu. Periksa pula bahwa dua kasus dasar benar sebelum menggunakan hipotesis induksi.</p>
  </details>
  <details>
  <summary><h3>D. Identitas keterbagian Fibonacci: F_{3k} genap dan kasus sisa bagi 3</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengklasifikasikan paritas suku Fibonacci berdasarkan indeks modulo 3. Fokus pembuktian adalah pola sisa, bukan keterbagian oleh bilangan lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa $F_{3k}$ genap, sedangkan $F_{3k+1}$ dan $F_{3k+2}$ ganjil untuk setiap $k\geq 0$.</p>
  <h4>Poin bahasan</h4><ul><li>Perhitungan paritas dilakukan modulo 2.</li><li>Pasangan nilai awal menghasilkan pola tiga suku.</li><li>Relasi rekursif mempertahankan klasifikasi menurut indeks modulo 3.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Bilangan genap memiliki sisa 0 modulo 2 dan bilangan ganjil memiliki sisa 1. Notasi $3k+r$ mengelompokkan indeks menurut sisa $r$ saat dibagi 3, dengan $r\in\{0,1,2\}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Basisnya adalah $(F_0,F_1,F_2)=(0,1,1)$, dengan pola genap, ganjil, ganjil. Jika suatu blok tiga suku mempunyai pola tersebut, relasi $F_{n+3}=2F_{n+1}+F_n$ menunjukkan bahwa $F_{n+3}$ mempunyai paritas yang sama dengan $F_n$. Karena itu pola berulang setiap tiga indeks, sehingga klasifikasi berlaku untuk semua $k\geq 0$.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk $k=3$, $F_9=34$ genap, sementara $F_{10}=55$ dan $F_{11}=89$ ganjil.</li><li><strong>Latihan 1:</strong> Tunjukkan dari relasi rekursif bahwa $F_{n+3}=2F_{n+1}+F_n$.</li><li><strong>Latihan 2:</strong> Tentukan paritas $F_{24}$ dan $F_{26}$ tanpa menghitung nilainya.</li></ul>
  <h4>Batas Cakupan</h4><p>Hasil ini hanya mengklasifikasikan paritas berdasarkan indeks modulo 3, bukan faktor prima umum dari suku Fibonacci.</p>
  <h4>Keterkaitan</h4><p>Definisi rekursif dan fungsi rekursif pada bilangan bulat taknegatif dibahas oleh Lehman, Leighton, dan Meyer (2015), Bab 6, §6.1 dan §6.3. Metode induksi yang mendasarinya juga tercakup dalam Hammack (2018), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan pola tak terbatas hanya dari beberapa suku awal tanpa alasan induktif atau relasi yang menjamin pengulangan. Bedakan pula paritas suku dari paritas indeksnya.</p>
  </details>
  <details>
  <summary><h3>E. Audit jumlah kasus dasar pada pembuktian sifat Fibonacci</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengaudit kecukupan kasus dasar dengan menautkannya pada banyaknya indeks terdahulu yang dipakai dalam langkah induksi. Pembahasan berpusat pada ketelitian pembuktian, bukan pada sifat baru barisan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kapan pembuktian sifat Fibonacci memerlukan satu atau lebih kasus dasar, serta mengenali kegagalan akibat basis yang tidak mencakup semua prasyarat.</p>
  <h4>Poin bahasan</h4><ul><li>Periksa indeks yang muncul pada langkah induksi.</li><li>Mulai basis pada batas bawah domain pernyataan.</li><li>Pastikan setiap hipotesis yang dipakai telah tersedia.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kasus dasar adalah verifikasi langsung atas beberapa indeks awal. Pada relasi orde dua, nilai $F_n$ ditentukan oleh $F_{n-1}$ dan $F_{n-2}$, sehingga langkah induksi biasanya memerlukan dua pernyataan terdahulu yang sesuai.</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit suatu bukti dengan menuliskan indeks yang dipakai pada langkah induksi, menentukan indeks terkecil tempat langkah itu sah, lalu memeriksa semua indeks sebelum titik tersebut. Untuk klaim $F_n&lt;2^n$ pada $n\geq 1$, langkah memakai $n-1$ dan $n-2$; verifikasi $n=1$ dan $n=2$ menyediakan awal yang diperlukan untuk menerapkan langkah bagi $n\geq 3$.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Dalam pembuktian $F_n&lt;2^n$, basis $n=1,2$ benar karena $1&lt;2$ dan $1&lt;4$; langkah pertama, $n=3$, memakai $F_2=1$ dan $F_1=1$, sehingga $F_3=2&lt;8$.</li><li><strong>Latihan 1:</strong> Jelaskan mengapa basis $n=1$ saja belum mendukung langkah yang memakai $n-2$.</li><li><strong>Latihan 2:</strong> Audit banyaknya kasus dasar untuk suatu klaim yang langkahnya memakai tiga indeks sebelumnya.</li></ul>
  <h4>Batas Cakupan</h4><p>Audit ini membahas induksi pada sifat Fibonacci, bukan induksi struktural atas formula proposisi atau pemrograman rekursif tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Prinsip penentuan basis dan langkah induksi dijelaskan dalam Lehman, Leighton, dan Meyer (2015), Bab 2 dan §5.2–5.3, serta Hammack (2018), Bab 10. Levin (2021), bagian *Induction*, juga membahas struktur pembuktian induktif.</p>
  <h4>Kesalahan umum</h4><p>Jangan menentukan jumlah basis hanya dari kebiasaan. Jumlahnya harus mengikuti prasyarat langkah induksi dan domain klaim; nilai awal definisi rekursif juga tidak otomatis menjadi seluruh kasus dasar yang dibutuhkan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Induksi kuat pada permainan dan invarian diskret</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggunakan induksi kuat dan invarian untuk membuktikan sifat permainan diskret, termasuk jumlah hasil pemecahan dan strategi menang-kalah. Cakupan dibatasi pada permainan berhingga dengan aturan yang dinyatakan jelas, tanpa membahas analisis strategi tingkat lanjut.</p>
  <details>
  <summary><h3>A. Permainan pemecahan tumpukan batu: jumlah hasil kali selalu C(n,2)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membuktikan bahwa jumlah hasil kali pada seluruh pemecahan tumpukan tidak bergantung pada urutan langkah. Bukti mengaitkan setiap hasil kali dengan pasangan batu yang dipisahkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa pemecahan tumpukan berisi $n$ batu menjadi tumpukan satuan selalu menghasilkan jumlah hasil kali yang sama.</p>
  <h4>Poin bahasan</h4><ul><li>Setiap langkah membagi satu tumpukan menjadi dua tumpukan tak kosong.</li><li>Hasil kali ukuran kedua tumpukan dihitung pada langkah tersebut.</li><li>Jumlah hasil kali terkait dengan banyaknya pasangan batu.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Misalkan $S(n)$ adalah jumlah seluruh hasil kali ukuran dua tumpukan yang muncul saat tumpukan awal berisi $n$ batu dipecah hingga tersisa tumpukan satuan. Untuk $n=1$, tidak ada langkah pemecahan, sehingga $S(1)=0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika langkah pertama membagi $n$ menjadi $a$ dan $b$, dengan $a+b=n$, maka $S(n)=ab+S(a)+S(b)$. Secara kombinatorial, $ab$ menghitung pasangan yang anggotanya berada pada dua bagian berbeda. Setiap pasangan batu terhitung tepat sekali, yakni ketika pertama kali terpisah. Karena ada $\binom{n}{2}$ pasangan, diperoleh $S(n)=\binom{n}{2}$.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk $n=7$, pecah berturut-turut $7\to2+5$, $2\to1+1$, $5\to1+4$, $4\to2+2$, lalu kedua tumpukan berukuran $2$ masing-masing menjadi $1+1$. Jumlah hasil kali ialah $10+1+4+4+1+1=21=\binom{7}{2}$.</li><li><strong>Latihan 1:</strong> Buktikan rumus dengan induksi kuat atas $n$.</li><li><strong>Latihan 2:</strong> Hitung jumlah untuk tumpukan berisi $9$ batu tanpa menentukan urutan pemecahan.</li></ul>
  <h4>Batas Cakupan</h4><p>Pembahasan menganggap setiap pemecahan membagi tumpukan menjadi dua bagian tak kosong dan proses berakhir pada satuan. Tidak dibahas pemecahan yang mengubah atau menghilangkan batu.</p>
  <h4>Keterkaitan</h4><p>Argumen memakai pengelompokan pasangan dan induksi kuat, sejalan dengan Lehman, Leighton, dan Meyer (2015), §5.2–5.3, serta Hammack (2018), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Jangan menghitung hanya hasil kali pada satu cabang pemecahan. Semua langkah pada kedua cabang harus dijumlahkan, dan setiap pasangan batu harus dihitung tepat sekali.</p>
  </details>
  <details>
  <summary><h3>B. Permainan pengambilan koin 1-2-3: strategi menang posisi kelipatan 4</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengklasifikasikan posisi dalam permainan mengambil satu, dua, atau tiga koin. Strategi didasarkan pada pengembalian jumlah koin ke kelipatan empat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan strategi menang ketika pemain yang mengambil koin terakhir dinyatakan menang.</p>
  <h4>Poin bahasan</h4><ul><li>Aturan langkah membatasi pengambilan pada satu sampai tiga koin.</li><li>Posisi dengan nol koin adalah posisi kalah bagi pemain yang akan melangkah.</li><li>Kelipatan empat dapat dipertahankan sebagai posisi yang diteruskan lawan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Nyatakan $W(n)$ sebagai posisi menang bagi pemain yang akan melangkah saat tersisa $n$ koin, dan $L(n)$ sebagai posisi kalah. Pemain boleh mengambil $1$, $2$, atau $3$ koin, tetapi tidak lebih dari jumlah yang tersisa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Posisi $0$ kalah. Untuk $n&gt;0$, posisi menang jika terdapat langkah legal menuju posisi kalah; selain itu, posisinya kalah. Dari kelipatan positif $4$, setiap langkah menyisakan satu, dua, atau tiga koin, semuanya posisi menang. Dari jumlah bukan kelipatan empat, pemain dapat mengambil sisa pembagian $n$ oleh $4$, yaitu satu, dua, atau tiga koin, sehingga menyisakan kelipatan empat. Ini memberi strategi induktif untuk jumlah berapa pun.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Dengan $17$ koin, pemain pertama mengambil $1$ dan menyisakan $16$. Setelah lawan mengambil $r$ koin, dengan $r\in\{1,2,3\}$, pemain mengambil $4-r$. Setiap pasangan giliran mengambil tepat $4$ koin; setelah empat pasangan, seluruh $17$ koin telah diambil dan pemain pertama mengambil koin terakhir.</li><li><strong>Latihan 1:</strong> Tentukan langkah pertama yang tepat untuk $23$ koin.</li><li><strong>Latihan 2:</strong> Buktikan bahwa posisi $20$ kalah bagi pemain yang akan melangkah.</li></ul>
  <h4>Batas Cakupan</h4><p>Kesimpulan bergantung pada aturan bahwa pengambilan terakhir menang dan setiap jumlah satu sampai tiga selalu tersedia jika tidak melampaui sisa koin. Aturan variasi tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Penggolongan posisi memakai definisi rekursif dan induksi kuat, sebagaimana pembahasan induksi dalam Hammack (2018), Bab 10, serta Lehman, Leighton, dan Meyer (2015), §5.2–5.3.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyebut kelipatan empat sebagai posisi menang bagi pemain yang akan melangkah. Justru pemain tersebut akan menyerahkan posisi bukan kelipatan empat kepada lawan.</p>
  </details>
  <details>
  <summary><h3>C. Pemotongan cokelat m x n menjadi kotak satuan: selalu mn - 1 potong</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membuktikan jumlah potongan yang diperlukan untuk memisahkan setiap kotak satuan dari satu batang cokelat persegi panjang. Setiap potongan harus membelah satu bagian menjadi dua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung banyak potongan tanpa bergantung pada urutan pemotongan atau arah potongan.</p>
  <h4>Poin bahasan</h4><ul><li>Batang awal terdiri atas $mn$ kotak satuan yang saling tersambung.</li><li>Setiap potongan penuh membagi tepat satu bagian yang sedang dipegang.</li><li>Jumlah bagian bertambah satu pada setiap potongan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Batang cokelat berukuran $m\times n$ memiliki $mn$ kotak satuan. Potongan yang dihitung adalah garis lurus penuh pada satu bagian, sehingga bagian itu terbelah menjadi dua; potongan tidak dilakukan pada beberapa bagian yang ditumpuk.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulanya ada satu bagian. Setelah $k$ potongan, terdapat $k+1$ bagian, sebab setiap langkah menambah jumlah bagian tepat satu. Ketika seluruh kotak satuan terpisah, jumlah bagian adalah $mn$. Maka $k+1=mn$, sehingga $k=mn-1$. Bukti ini juga dapat dilihat secara induktif: jika sebuah susunan memiliki $q$ kotak, pemotongan yang memisahkan satu bagian menjadi dua menambah satu pada banyak bagian; proses harus berakhir dengan $q$ bagian.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk batang $4\times6$, ada $24$ kotak satuan. Diperlukan $24-1=23$ potongan, baik potongan dilakukan lebih dahulu sepanjang satu arah maupun arah lainnya.</li><li><strong>Latihan 1:</strong> Hitung jumlah potongan bagi batang $3\times8$ dan jelaskan alasan urutan tidak berpengaruh.</li><li><strong>Latihan 2:</strong> Nyatakan asumsi yang gagal jika satu potongan dapat membelah beberapa bagian yang ditumpuk sekaligus.</li></ul>
  <h4>Batas Cakupan</h4><p>Model menganggap pemotongan sempurna dan satu bagian dipotong pada satu waktu. Efek ketebalan, kerusakan, dan penumpukan bagian tidak termasuk.</p>
  <h4>Keterkaitan</h4><p>Perhitungan ini merupakan invarian jumlah bagian yang berubah secara teratur. Metode induksi dan penalaran diskret terkait dengan Lehman, Leighton, dan Meyer (2015), Bab 2 tentang prinsip keterurutan baik.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan jumlah potongan dengan jumlah kotak. Potongan pertama menghasilkan dua bagian, sehingga jumlah potongan selalu satu kurang daripada jumlah bagian akhir.</p>
  </details>
  <details>
  <summary><h3>D. Penentuan posisi menang-kalah (P-position vs N-position) secara induktif</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memberikan prosedur untuk menggolongkan posisi permainan berhingga sebagai posisi kalah atau menang. Contoh memakai permainan mengambil satu atau empat benda dari satu tumpukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan definisi rekursif posisi kalah dan menang, lalu menggunakan induksi kuat untuk memeriksa klasifikasi.</p>
  <h4>Poin bahasan</h4><ul><li>Posisi kalah tidak memiliki langkah menuju posisi kalah.</li><li>Posisi menang memiliki setidaknya satu langkah menuju posisi kalah.</li><li>Aturan langkah menentukan pola klasifikasi, bukan ukuran tumpukan saja.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>P-position</em> adalah posisi kalah bagi pemain yang akan melangkah dengan permainan sempurna; <em>N-position</em> adalah posisi menang. Pada permainan ini, dari tumpukan berisi $n$ benda, pemain boleh mengambil satu atau empat benda, selama jumlah itu tersedia. Posisi kosong adalah <em>P-position</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Secara induktif, $n$ adalah <em>P-position</em> jika semua posisi yang dapat dicapai adalah <em>N-position</em>; jika sedikitnya satu posisi yang dapat dicapai adalah <em>P-position</em>, maka $n$ adalah <em>N-position</em>. Karena setiap langkah mengurangi $n$, klasifikasi dapat dihitung dari nilai lebih kecil. Untuk aturan ambil $\{1,4\}$ ini, himpunan <em>P-position</em> adalah $n\equiv 0,2 \pmod{5}$ (yaitu $0,2,5,7,10,12,\ldots$), sedangkan <em>N-position</em> adalah $n\equiv 1,3,4 \pmod{5}$ (yaitu $1,3,4,6,8,9,11,\ldots$). Dari $n\equiv 0\pmod{5}$, mengambil $1$ atau $4$ menghasilkan $n-1\equiv 4$ atau $n-4\equiv 1\pmod{5}$ (keduanya <em>N-position</em>). Dari $n\equiv 2\pmod{5}$, mengambil $1$ atau $4$ menghasilkan $n-1\equiv 1$ atau $n-4\equiv 3\pmod{5}$ (keduanya <em>N-position</em>). Sebaliknya, setiap <em>N-position</em> selalu memiliki langkah ke <em>P-position</em>: dari $1,4\pmod{5}$ ambil $1$ atau $4$ menuju $0\pmod{5}$; dari $3\pmod{5}$ ambil $1$ menuju $2\pmod{5}$.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Dari $13$ benda ($13\equiv 3\pmod{5}$), mengambil satu menyisakan $12$ ($12\equiv 2\pmod{5}$). Karena $12$ adalah <em>P-position</em>, maka $13$ adalah <em>N-position</em>.</li><li><strong>Latihan 1:</strong> Klasifikasikan posisi $10$ dengan memeriksa kedua langkah legal ($10\to 9$ dan $10\to 6$).</li><li><strong>Latihan 2:</strong> Buktikan dengan induksi kuat bahwa setiap $n\equiv 0,2\pmod{5}$ merupakan <em>P-position</em> untuk aturan ambil $\{1,4\}$.</li></ul>
  <h4>Batas Cakupan</h4><p>Hasil berlaku untuk permainan satu tumpukan, dua pilihan pengambilan, dan pemain yang mengambil benda terakhir menang. Permainan gabungan beberapa tumpukan tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Definisi rekursif dan pembuktian dengan induksi kuat berkaitan dengan Lehman, Leighton, dan Meyer (2015), §5.2–5.3, serta Hammack (2018), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Jangan menggolongkan posisi hanya dari satu langkah yang tersedia. Untuk membuktikan posisi kalah, semua langkah legal harus berakhir pada posisi menang.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa bahwa setiap langkah permainan benar-benar memperkecil ukuran</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menekankan pemeriksaan ukuran yang menurun sebagai dasar pembuktian bahwa permainan berakhir. Ukuran harus berupa bilangan bulat tak negatif yang turun pada setiap langkah legal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan bahwa induksi kuat dan klasifikasi rekursif tidak diterapkan pada permainan yang dapat berlangsung tanpa akhir.</p>
  <h4>Poin bahasan</h4><ul><li>Tentukan ukuran posisi sebelum menyusun pembuktian.</li><li>Buktikan penurunan ketat pada setiap langkah legal.</li><li>Gunakan batas bawah nol untuk menolak rangkaian langkah tak berhingga.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Ukuran posisi adalah fungsi $\mu$ yang memetakan setiap posisi ke bilangan bulat tak negatif. Syarat terminasi yang digunakan di sini ialah $\mu(y)&lt;\mu(x)$ untuk setiap langkah legal dari posisi $x$ ke posisi $y$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa tiga hal: ukuran terdefinisi untuk semua posisi yang relevan, tidak negatif, dan berkurang ketat pada setiap langkah. Jika ketiga syarat berlaku, permainan tidak dapat memiliki rangkaian langkah tak berhingga, sebab bilangan bulat tak negatif tidak dapat terus menurun. Dengan demikian, pembuktian induksi kuat atas $\mu$ memiliki kasus dasar dan hanya bergantung pada nilai yang lebih kecil.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Dalam permainan mengambil dua atau lima benda dari tumpukan berisi $14$, gunakan $\mu(n)=n$. Urutan pengambilan $5,2,5,2$ memberi ukuran $14\to9\to7\to2\to0$; setiap langkah legal mengurangi ukuran, dan permainan berakhir setelah empat langkah.</li><li><strong>Latihan 1:</strong> Untuk permainan mengambil satu atau tiga benda, tunjukkan bahwa ukuran tumpukan memenuhi syarat penurunan.</li><li><strong>Latihan 2:</strong> Berikan contoh ukuran yang tidak memadai jika suatu langkah dapat mempertahankan nilai ukuran.</li></ul>
  <h4>Batas Cakupan</h4><p>Ukuran yang dibahas bernilai bilangan bulat tak negatif. Untuk permainan dengan langkah yang tidak menurunkan ukuran semacam ini, diperlukan argumen terminasi lain yang tidak dikembangkan di sini.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan ini mendasari induksi kuat dan prinsip keterurutan baik dalam Lehman, Leighton, dan Meyer (2015), Bab 2 dan §5.2–5.3. Definisi rekursif juga dibahas pada Bab 6, §6.1 dan §6.3.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan terminasi hanya karena beberapa urutan contoh berakhir. Bukti harus mencakup setiap langkah legal dan menunjukkan penurunan ketat yang berlaku umum.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Definisi rekursif</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara mendefinisikan himpunan dan fungsi melalui klausa basis serta aturan rekursif, termasuk syarat agar hasilnya tepat dan tidak ambigu. Pembahasan dibatasi pada pengertian dan contoh dasar; pembuktian induksi dasar dibahas dalam Buku 18, struktur formula proposisi dalam Buku 07, dan pemrograman rekursif tingkat lanjut berada di luar cakupan.</p>
  <details>
  <summary><h3>A. Dua komponen wajib: klausa basis dan klausa konstruktor</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memperkenalkan dua komponen utama definisi rekursif: objek awal dan aturan untuk membentuk objek baru. Contoh difokuskan pada himpunan bilangan yang dibangun bertahap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali peran klausa basis dan klausa konstruktor dalam suatu definisi rekursif.</p>
  <h4>Poin bahasan</h4><ul><li>Klausa basis menetapkan objek awal.</li><li>Klausa konstruktor menghasilkan objek baru dari objek yang telah tersedia.</li><li>Aturan harus menyebut objek dan operasi secara jelas.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Misalkan $S$ adalah himpunan yang memuat $0$ dan memenuhi aturan bahwa jika $n\in S$, maka $n+3\in S$. Angka $0$ merupakan basis, sedangkan aturan penambahan $3$ merupakan konstruktor. Definisi ini mengikuti pola definisi rekursif yang dibahas Lehman, Leighton, dan Meyer (2015), Bab 6, §6.1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari basis, lalu terapkan konstruktor berulang kali: $0$, $0+3$, $(0+3)+3$, dan seterusnya. Setiap penerapan harus menggunakan anggota yang sudah diperoleh.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Dari basis $0$, dua penerapan konstruktor menghasilkan $0+3=3$, lalu $3+3=6$. Jadi, $6\in S$.</li><li><strong>Latihan 1:</strong> Tuliskan tiga anggota pertama yang diperoleh dari basis sebelum $0$ ditambah $3$.</li><li><strong>Latihan 2:</strong> Jika konstruktornya mengubah $n$ menjadi $n+4$, tentukan anggota kedua setelah basis $1$.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini belum membahas pembuktian induksi ataupun definisi fungsi rekursif yang kompleks.</p>
  <h4>Keterkaitan</h4><p>Lehman, Leighton, dan Meyer (2015), Bab 6, §6.1, membahas definisi rekursif dan induksi struktural; Hammack (2018), Bab 10, membahas induksi matematis yang terkait dengan penalaran atas konstruksi bertahap.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah menyebut aturan pembentukan tanpa memberikan basis, atau menganggap bahwa satu penerapan konstruktor menghasilkan seluruh anggota himpunan.</p>
  </details>
  <details>
  <summary><h3>B. Klausa eksklusi (minimalitas) agar tidak ada elemen asing</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan mengapa basis dan konstruktor saja perlu dilengkapi klausa yang membatasi keanggotaan. Tujuannya ialah memastikan bahwa himpunan hanya berisi objek yang benar-benar dapat dibangun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami fungsi klausa eksklusi dalam menjadikan definisi rekursif sebagai definisi himpunan terkecil yang memenuhi aturan.</p>
  <h4>Poin bahasan</h4><ul><li>Penutupan terhadap konstruktor tidak selalu menentukan satu himpunan unik.</li><li>Himpunan yang memenuhi aturan dapat memuat anggota tambahan.</li><li>Klausa minimalitas mengecualikan anggota yang tidak dapat dibangun dari basis.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk basis $0$ dan konstruktor $n\mapsto n+2$, aturan penutupan menyatakan bahwa $0\in S$ dan $n\in S$ mengakibatkan $n+2\in S$. Klausa eksklusi menyatakan bahwa tidak ada anggota $S$ selain yang diperoleh melalui sejumlah penerapan aturan tersebut. Dengan demikian, $S$ adalah himpunan terkecil yang memuat basis dan tertutup terhadap konstruktor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bangun himpunan dari basis secara berulang, kemudian tafsirkan klausa minimalitas sebagai larangan memasukkan anggota yang tidak dihasilkan proses itu. Bentuk yang diperoleh adalah $S=\{2k\mid k\in\mathbb{Z},\,k\geq 0\}$.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Dengan basis $0$, dua penerapan aturan menghasilkan $0+2=2$ dan $2+2=4$. Jadi, $4\in S$, sedangkan $3\notin S$ karena tidak dapat diperoleh dari basis dengan penambahan $2$.</li><li><strong>Latihan 1:</strong> Tentukan apakah $8$ termasuk dalam himpunan tersebut dan jelaskan jumlah penerapannya.</li><li><strong>Latihan 2:</strong> Untuk basis $1$ dan konstruktor $n\mapsto n+5$, sebutkan tiga anggota yang dibangun.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak menguraikan teori formal tentang irisan semua himpunan tertutup, tetapi menggunakan gagasan himpunan terkecil secara operasional.</p>
  <h4>Keterkaitan</h4><p>Gagasan pembentukan bertahap dan aturan keanggotaan ini sejalan dengan pembahasan definisi rekursif dalam Lehman, Leighton, dan Meyer (2015), Bab 6, §6.1. Prinsip keterurutan baik dalam Bab 2 mendukung penalaran tentang tahap pembangunan.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan minimalitas dapat membuat himpunan yang lebih besar, misalnya seluruh bilangan bulat, dianggap sebagai jawaban meskipun memuat unsur yang tidak pernah dibangun dari basis.</p>
  </details>
  <details>
  <summary><h3>C. Menguji definisi yang terdefinisi baik (well-definedness)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan keberadaan aturan dari kepastian hasilnya. Pemeriksaan berpusat pada apakah setiap objek yang dibangun memiliki makna yang konsisten dan tidak bergantung pada pilihan representasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa apakah definisi rekursif menghasilkan objek yang sah dan nilai yang tidak ambigu.</p>
  <h4>Poin bahasan</h4><ul><li>Basis harus sah sebagai objek awal.</li><li>Setiap konstruktor harus menerima masukan yang sesuai dan menghasilkan objek dalam domain yang dituju.</li><li>Jika objek dapat dibangun melalui beberapa cara, hasil definisi fungsi harus sama.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Definisi disebut terdefinisi baik apabila aturan rekursif memberikan makna yang konsisten bagi objek dalam domainnya. Untuk fungsi, pemeriksaan penting ialah memastikan bahwa semua jalur pembentukan objek menghasilkan nilai fungsi yang sama. Dalam definisi fungsi atas bilangan nonnegatif, bentuk rekursif perlu menetapkan nilai awal dan aturan transisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa domain basis, kecocokan keluaran konstruktor, kemajuan menuju kasus yang lebih kecil, dan konsistensi bila terdapat beberapa representasi. Untuk rekursi pada bilangan, pastikan argumen aturan berkurang hingga mencapai kasus basis. Lehman, Leighton, dan Meyer (2015), Bab 6, §6.3, membahas fungsi rekursif pada bilangan bulat nonnegatif.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Definisikan $f(0)=2$ dan $f(n+1)=f(n)+3$. Maka $f(1)=2+3=5$ dan $f(2)=5+3=8$. Setiap nilai ditentukan tunggal oleh nilai sebelumnya.</li><li><strong>Latihan 1:</strong> Hitung $f(3)$ untuk definisi tersebut.</li><li><strong>Latihan 2:</strong> Jelaskan masalah pada aturan yang menetapkan $g(0)=1$ dan $g(n)=g(n)+2$.</li></ul>
  <h4>Batas Cakupan</h4><p>Pembahasan ini merupakan pemeriksaan dasar, bukan teori lengkap tentang fungsi rekursif atau bukti formal keunikan.</p>
  <h4>Keterkaitan</h4><p>Levin (2021), bagian *Induction*, menghubungkan konstruksi bertahap dengan pembuktian; bagian *Solving Recurrence Relations* membahas hubungan rekursi dan pencarian bentuk nilai.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menganggap bahwa adanya rumus rekursif otomatis menjamin nilai tunggal, padahal basis, domain, atau arah ketergantungan dapat tidak ditentukan dengan benar.</p>
  </details>
  <details>
  <summary><h3>D. Membaca urutan evaluasi definisi rekursif dari atas ke bawah</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menunjukkan cara membaca aturan rekursif sebagai rantai evaluasi yang berakhir pada basis. Urutan tersebut membantu mencegah penggunaan nilai yang belum didefinisikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan nilai rekursif secara berurutan sampai mencapai kasus awal.</p>
  <h4>Poin bahasan</h4><ul><li>Nilai pada indeks lebih besar bergantung pada nilai sebelumnya.</li><li>Evaluasi bergerak menuju basis, lalu hasil disusun kembali.</li><li>Notasi aturan harus dibaca sesuai indeks yang ditetapkan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Misalkan $a_0=c$ dan $a_{n+1}=a_n+d$ untuk setiap $n\geq 0$. Untuk mencari $a_k$, telusuri aturan menuju indeks yang lebih kecil sampai mencapai $a_0$, kemudian hitung nilai secara berurutan. Ini merupakan evaluasi definisi, bukan dengan sendirinya pembuktian umum tentang semua indeks.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat nilai awal, terapkan aturan tepat satu kali untuk memperoleh setiap suku berikutnya, dan periksa indeks di setiap langkah. Bentuk tertutup yang mungkin ditemukan kemudian perlu dibuktikan secara terpisah jika digunakan untuk semua indeks.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk $a_0=4$ dan $a_{n+1}=2a_n+1$, diperoleh $a_1=2(4)+1=9$, lalu $a_2=2(9)+1=19$.</li><li><strong>Latihan 1:</strong> Lanjutkan perhitungan untuk menentukan $a_3$.</li><li><strong>Latihan 2:</strong> Jika $b_0=3$ dan $b_{n+1}=b_n-2$, hitung $b_1$ dan $b_2$.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi diri pada evaluasi beberapa nilai; analisis efisiensi algoritma rekursif tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Rekursi pada bilangan nonnegatif dibahas oleh Lehman, Leighton, dan Meyer (2015), Bab 6, §6.3. Levin (2021), bagian *Solving Recurrence Relations*, memperluas kajian dari evaluasi menuju penyelesaian relasi.</p>
  <h4>Kesalahan umum</h4><p>Jangan melompati basis atau mengganti nilai indeks secara keliru. Misalnya, aturan bagi $a_{n+1}$ tidak boleh langsung diterapkan sebagai aturan bagi $a_n$ tanpa penyesuaian indeks.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan definisi rekursif dan definisi eksplisit tertutup</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan penyajian objek melalui aturan bertahap dengan penyajian langsung menggunakan indeks. Kedua bentuk dapat mendeskripsikan urutan yang sama, tetapi memiliki kegunaan yang berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan definisi rekursif dari definisi eksplisit dan mengenali cara memeriksa kesetaraannya.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi rekursif menggunakan satu atau lebih nilai sebelumnya.</li><li>Definisi eksplisit memberikan nilai langsung berdasarkan indeks.</li><li>Kesetaraan kedua bentuk memerlukan alasan, bukan kemiripan beberapa suku awal saja.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Definisi rekursif suatu urutan menetapkan suku awal dan aturan untuk mendapatkan suku berikutnya. Definisi eksplisit, atau bentuk tertutup, menyatakan suku ke-$n$ secara langsung sebagai fungsi $n$. Sebagian urutan mempunyai kedua bentuk, tetapi tidak semua relasi mudah diubah menjadi bentuk tertutup sederhana.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membandingkan bentuk, hitung beberapa suku dari aturan rekursif dan substitusikan indeks yang sama ke rumus eksplisit. Setelah pola teridentifikasi, verifikasi kesetaraan untuk semua indeks dengan argumen matematis yang sesuai. Hammack (2018), Bab 10, menyajikan induksi matematis yang dapat digunakan untuk pembuktian semacam itu.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk $u_0=2$ dan $u_{n+1}=u_n+4$, diperoleh $u_1=6$ dan $u_2=10$. Rumus eksplisitnya $u_n=2+4n$ memberikan $u_2=2+4(2)=10$.</li><li><strong>Latihan 1:</strong> Gunakan kedua bentuk untuk menghitung $u_4$.</li><li><strong>Latihan 2:</strong> Tentukan apakah $v_n=3n+1$ cocok dengan basis $v_0=1$ dan aturan $v_{n+1}=v_n+3$.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas metode umum untuk menyelesaikan semua jenis relasi rekurensi.</p>
  <h4>Keterkaitan</h4><p>Levin (2021), bagian *Solving Recurrence Relations*, membahas pencarian bentuk eksplisit. Pembuktian kesetaraan dapat dihubungkan dengan induksi, sebagaimana dibahas Hammack (2018), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Beberapa suku awal yang cocok belum membuktikan bahwa dua definisi selalu setara. Pemeriksaan umum tetap diperlukan.</p>
  </details>
  <details>
  <summary><h3>F. Kesalahan sirkularitas dan basis yang hilang pada definisi rekursif</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengidentifikasi dua cacat yang membuat definisi tidak dapat dijalankan secara semestinya: aturan yang merujuk pada dirinya sendiri tanpa kemajuan dan aturan tanpa kasus basis. Contoh digunakan untuk menunjukkan akibatnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali definisi yang sirkular atau tidak memiliki dasar penghentian.</p>
  <h4>Poin bahasan</h4><ul><li>Rujukan rekursif harus mengarah ke objek yang lebih sederhana atau nilai sebelumnya.</li><li>Basis menyediakan titik awal yang tidak memerlukan evaluasi ulang.</li><li>Ketidakjelasan basis dapat menyebabkan tidak ada nilai atau banyak tafsir.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Definisi sirkular terjadi apabila penetapan suatu objek hanya mengulang kebutuhan untuk mengetahui objek yang sama, tanpa aturan yang mengurangi masalah. Definisi rekursif pada bilangan biasanya harus menetapkan nilai untuk indeks awal, misalnya $n=0$, serta aturan yang menghubungkan indeks berikutnya dengan indeks sebelumnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji setiap aturan dengan menanyakan apakah evaluasi dapat bergerak menuju kasus yang telah ditetapkan. Jika semua cabang tetap merujuk ke nilai yang belum diketahui, definisi tidak memberikan prosedur evaluasi. Prinsip keterurutan baik yang dibahas Lehman, Leighton, dan Meyer (2015), Bab 2, mendukung gagasan bahwa penurunan indeks nonnegatif tidak dapat berlangsung tanpa batas.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Aturan $c_n=c_{n+1}+2$ untuk semua $n\geq 0$ tidak menetapkan suku awal. Jika secara terpisah diberikan $c_2=10$, maka aturan menghasilkan $c_1=12$ dan $c_0=14$; tanpa nilai awal, nilai-nilai itu tidak tunggal.</li><li><strong>Latihan 1:</strong> Jelaskan mengapa aturan $x_n=x_n+1$ tidak dapat menentukan nilai $x_n$.</li><li><strong>Latihan 2:</strong> Tambahkan basis yang sesuai untuk aturan $y_{n+1}=y_n+6$.</li></ul>
  <h4>Batas Cakupan</h4><p>Contoh ini tidak membahas penyelesaian umum sistem relasi atau analisis konvergensi.</p>
  <h4>Keterkaitan</h4><p>Hammack (2018), Bab 10, membahas penalaran induktif yang bergantung pada kasus awal. Lehman, Leighton, dan Meyer (2015), Bab 2, menjelaskan prinsip keterurutan baik sebagai dasar penalaran pada bilangan bulat nonnegatif.</p>
  <h4>Kesalahan umum</h4><p>Jangan menganggap bahwa adanya simbol rekursif sudah menjamin definisi lengkap. Tanpa basis atau langkah yang benar-benar mendekati basis, evaluasi dapat berputar atau tetap tidak ditentukan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Barisan yang didefinisikan rekursif</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara membaca, menetapkan, dan menggunakan relasi rekurensi untuk menentukan suku barisan. Pembahasan dibatasi pada rekurensi orde satu dan dua, verifikasi rumus tertutup, serta dua contoh klasik; teknik penyelesaian rekurensi tingkat lanjut tidak dibahas.</p>
  <details>
  <summary><h3>A. Menentukan syarat awal pada relasi rekurensi orde 1 dan orde 2</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan mengapa relasi rekurensi harus disertai syarat awal. Fokusnya adalah menentukan indeks awal yang diperlukan untuk menghitung suku-suku berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa dapat mengenali orde suatu relasi rekurensi dan menetapkan banyaknya syarat awal yang cukup untuk menentukan barisan secara tunggal.</p>
  <h4>Poin bahasan</h4><ul><li>Orde ditentukan oleh jarak indeks terbesar yang muncul dalam relasi.</li><li>Rekurensi orde satu umumnya memerlukan satu nilai awal.</li><li>Rekurensi orde dua umumnya memerlukan dua nilai awal berindeks berurutan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Relasi rekurensi menentukan suku barisan dari satu atau lebih suku sebelumnya. Untuk $n\geq 1$, relasi $a_n=f(a_{n-1})$ berorde satu; untuk $n\geq 2$, relasi $b_n=g(b_{n-1},b_{n-2})$ berorde dua. Syarat awal menetapkan nilai suku pada indeks dasar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan dahulu indeks pertama tempat aturan berlaku, lalu berikan nilai awal yang diperlukan. Substitusikan nilai secara berurutan; jangan menghitung suku sebelum semua suku yang dirujuk tersedia. Periksa pula apakah indeks dimulai dari nol atau satu.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Jika $a_0=4$ dan $a_n=3a_{n-1}-2$ untuk $n\geq1$, maka $a_1=10$ dan $a_2=28$.</li><li><strong>Latihan 1:</strong> Untuk $b_0=1$, $b_1=3$, dan $b_n=2b_{n-1}+b_{n-2}$, hitung $b_2$ dan $b_3$.</li><li><strong>Latihan 2:</strong> Tentukan syarat awal yang diperlukan bagi rekurensi orde dua yang berlaku mulai $n=2$.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas pembuktian induksi dasar secara lengkap, yang menjadi materi Buku 18, maupun rekurensi berdimensi lebih tinggi.</p>
  <h4>Keterkaitan</h4><p>Penekanan pada definisi rekursif selaras dengan Lehman, Leighton, dan Meyer (2015), Bab 6, §6.1 dan §6.3, serta Levin (2021), bagian <em>Induction</em>. Hammack (2018), Bab 10, memberi landasan induksi yang lebih luas.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan lazim ialah menganggap aturan saja menentukan barisan, mengabaikan nilai awal, atau memakai indeks yang tidak sesuai dengan titik mulai rekurensi.</p>
  </details>
  <details>
  <summary><h3>B. Barisan aritmetika dan geometri sebagai bentuk rekursif orde 1</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyajikan barisan aritmetika dan geometri melalui perubahan tetap dari satu suku ke suku berikutnya. Perhatian diberikan pada hubungan antara parameter rekursif dan nilai suku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa dapat menuliskan barisan aritmetika dan geometri sebagai rekurensi orde satu serta menghitung suku tertentu secara berurutan.</p>
  <h4>Poin bahasan</h4><ul><li>Barisan aritmetika memiliki beda tetap.</li><li>Barisan geometri memiliki rasio tetap.</li><li>Suku awal dan parameter perubahan bersama-sama menentukan barisan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Barisan aritmetika memenuhi $a_n=a_{n-1}+d$, dengan beda tetap $d$. Barisan geometri memenuhi $g_n=rg_{n-1}$, dengan rasio tetap $r$. Jika indeks dimulai dari nol, nilai $a_0$ atau $g_0$ menjadi syarat awal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menghitung suku ke-$n$, ulangi penambahan $d$ atau perkalian dengan $r$ sebanyak $n$ langkah dari suku awal. Bentuk tertutup yang bersesuaian ialah $a_n=a_0+nd$ dan $g_n=g_0r^n$; keduanya dapat diperiksa dengan substitusi pada rekurensi.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Jika $a_0=7$ dan $a_n=a_{n-1}+4$, maka $a_5=7+5(4)=27$. Jika $g_0=3$ dan $g_n=2g_{n-1}$, maka $g_4=3\cdot2^4=48$.</li><li><strong>Latihan 1:</strong> Diberikan $u_0=-2$ dan $u_n=u_{n-1}+5$. Hitung $u_3$.</li><li><strong>Latihan 2:</strong> Diberikan $v_0=6$ dan $v_n=\frac12v_{n-1}$. Hitung $v_3$.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas deret tak hingga, konvergensi, atau penerapan rekurensi dalam algoritma pemrograman.</p>
  <h4>Keterkaitan</h4><p>Representasi rekursif fungsi bilangan bulat nonnegatif dibahas dalam Lehman, Leighton, dan Meyer (2015), Bab 6, §6.3. Untuk konteks induksi dan barisan, rujuk Hammack (2018), Bab 10, serta Levin (2021), bagian <em>Induction</em>.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan beda dengan rasio. Periksa pula pangkat pada bentuk geometri: dari indeks nol ke indeks $n$ terdapat $n$ kali perkalian, bukan $n-1$.</p>
  </details>
  <details>
  <summary><h3>C. Relasi rekurensi orde 2: menghitung lima suku awal dan pola beda</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini melatih penghitungan suku awal pada rekurensi orde dua dan pengamatan beda antarsuku. Pola yang ditemukan digunakan untuk membuat dugaan, bukan dianggap sebagai bukti umum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa dapat menghitung lima suku awal dari dua syarat awal dan mendeskripsikan pola numerik sederhana yang muncul.</p>
  <h4>Poin bahasan</h4><ul><li>Setiap suku baru dapat bergantung pada dua suku sebelumnya.</li><li>Penghitungan dilakukan berurutan mulai dari indeks tempat aturan berlaku.</li><li>Beda berurutan dapat membantu mengenali pola, tetapi tidak membuktikan rumus.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rekurensi orde dua berbentuk umum $x_n=F(x_{n-1},x_{n-2})$ dan memerlukan dua nilai awal. Beda berurutan didefinisikan sebagai $\Delta x_n=x_n-x_{n-1}$ untuk indeks yang sesuai.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tuliskan kedua nilai awal, lalu terapkan aturan untuk menghasilkan suku ketiga, keempat, dan kelima. Setelah itu hitung beda antar-suku berturutan. Pastikan setiap suku baru menggunakan tepat nilai-nilai yang dirujuk oleh relasi.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk $x_0=1$, $x_1=2$, dan $x_n=x_{n-1}+2x_{n-2}$, diperoleh $x_2=4$, $x_3=8$, dan $x_4=16$. Lima suku awal ialah $1,2,4,8,16$; bedanya berturut-turut $1,2,4,8$.</li><li><strong>Latihan 1:</strong> Jika $y_0=2$, $y_1=1$, dan $y_n=3y_{n-1}-y_{n-2}$, hitung $y_2,y_3,y_4$.</li><li><strong>Latihan 2:</strong> Untuk barisan latihan pertama, hitung tiga beda berurutan dan nyatakan apakah semuanya sama.</li></ul>
  <h4>Batas Cakupan</h4><p>Pola beda hanya dipakai untuk eksplorasi awal; klasifikasi lengkap rekurensi linear dan penyelesaian persamaan karakteristik berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Penalaran dari pola menuju pembuktian berkaitan dengan prinsip induksi kuat dalam Lehman, Leighton, dan Meyer (2015), §5.2–5.3, serta Hammack (2018), Bab 10. Levin (2021) membahas induksi dan penyelesaian rekurensi dalam bagian yang berjudul <em>Induction</em> dan <em>Solving Recurrence Relations</em>.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menghilangkan salah satu syarat awal, salah menyubstitusikan indeks, atau menyimpulkan bahwa pola beberapa beda pasti berlanjut tanpa pembuktian.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi rumus tertutup terhadap relasi rekurensi dengan induksi kuat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan cara menguji rumus tertutup dengan syarat awal dan relasi rekurensi. Induksi kuat dipakai untuk menunjukkan bahwa rumus berlaku bagi semua indeks dalam domain yang ditetapkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa dapat menyusun verifikasi induksi kuat untuk rumus tertutup barisan yang memenuhi rekurensi orde dua.</p>
  <h4>Poin bahasan</h4><ul><li>Periksa rumus pada setiap syarat awal.</li><li>Nyatakan hipotesis induksi untuk suku-suku yang diperlukan.</li><li>Gunakan relasi untuk membuktikan rumus pada indeks berikutnya.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rumus tertutup menyatakan suku langsung sebagai fungsi indeks, tanpa menghitung semua suku sebelumnya. Dalam induksi kuat, hipotesis induksi mengasumsikan pernyataan berlaku untuk seluruh indeks sebelumnya yang diperlukan dalam langkah pembuktian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi nilai awal, lalu andaikan rumus benar untuk indeks hingga $n-1$. Substitusikan rumus yang sesuai ke dalam rekurensi untuk memperoleh bentuk tertutup pada $n$. Untuk rekurensi orde dua, gunakan hipotesis pada $n-1$ dan $n-2$.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Misalkan $d_0=2$, $d_1=5$, dan $d_n=5d_{n-1}-6d_{n-2}$ untuk $n\geq2$. Rumus $d_n=2^n+3^n$ memenuhi nilai awal, sebab menghasilkan $2$ dan $5$. Jika berlaku untuk $n-1$ dan $n-2$, maka $d_n=5(2^{n-1}+3^{n-1})-6(2^{n-2}+3^{n-2})=2^n+3^n$. Jadi $d_4=16+81=97$.</li><li><strong>Latihan 1:</strong> Verifikasi dengan induksi kuat bahwa $e_n=3^n$ memenuhi $e_0=1$ dan $e_n=3e_{n-1}$.</li><li><strong>Latihan 2:</strong> Periksa apakah $f_n=2^n$ memenuhi $f_0=1$, $f_1=2$, dan $f_n=3f_{n-1}-2f_{n-2}$.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini memverifikasi rumus yang sudah diajukan; metode menemukan rumus tertutup secara umum tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Induksi kuat dirujuk secara spesifik dalam Lehman, Leighton, dan Meyer (2015), Bab 2 tentang <em>Well Ordering Principle</em> dan §5.2–5.3 tentang <em>Strong Induction</em>. Bandingkan dengan Hammack (2018), Bab 10, dan Levin (2021), bagian <em>Induction</em>.</p>
  <h4>Kesalahan umum</h4><p>Jangan hanya menunjukkan bahwa rumus cocok untuk beberapa suku awal. Verifikasi harus mencakup nilai dasar dan langkah induksi yang benar-benar memakai relasi yang diberikan.</p>
  </details>
  <details>
  <summary><h3>E. Studi barisan Lucas dan Menara Hanoi (T_n = 2T_{n-1} + 1)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memperkenalkan barisan Lucas sebagai rekurensi orde dua dan model jumlah langkah Menara Hanoi sebagai rekurensi orde satu. Kedua contoh menunjukkan bagaimana syarat awal menentukan makna serta nilai barisan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa dapat menghitung suku awal barisan Lucas dan mengembangkan relasi Menara Hanoi untuk sejumlah cakram kecil.</p>
  <h4>Poin bahasan</h4><ul><li>Barisan Lucas memakai dua syarat awal dan menjumlahkan dua suku sebelumnya.</li><li>Relasi Hanoi menggandakan langkah submasalah dan menambahkan satu perpindahan cakram terbesar.</li><li>Indeks serta kondisi dasar harus sesuai dengan definisi masalah.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Barisan Lucas didefinisikan oleh $L_0=2$, $L_1=1$, dan $L_n=L_{n-1}+L_{n-2}$ untuk $n\geq2$. Untuk Menara Hanoi, $T_n$ menyatakan jumlah perpindahan minimum bagi $n$ cakram, dengan $T_0=0$ dan $T_n=2T_{n-1}+1$ untuk $n\geq1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung barisan Lucas dengan menjumlahkan dua suku terakhir. Untuk Hanoi, hitung $T_n$ dari kondisi dasar dengan menerapkan relasi sekali pada setiap kenaikan indeks; pada model ini, setiap perpindahan merupakan satu langkah.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Barisan Lucas dimulai $2,1,3,4,7,11$, sehingga $L_5=7+4=11$. Untuk Hanoi, $T_1=1$, $T_2=3$, $T_3=7$, dan $T_4=15$.</li><li><strong>Latihan 1:</strong> Hitung $L_6$ dan $L_7$.</li><li><strong>Latihan 2:</strong> Gunakan relasi untuk menghitung $T_5$.</li></ul>
  <h4>Batas Cakupan</h4><p>Pembahasan tidak mencakup struktur formula proposisi, yang termasuk Buku 07, ataupun rancangan pemrograman rekursif tingkat lanjut dalam cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Definisi rekursif dan fungsi pada bilangan bulat nonnegatif berkaitan dengan Lehman, Leighton, dan Meyer (2015), Bab 6, §6.1 dan §6.3. Untuk penyelesaian rekurensi, rujuk Levin (2021), bagian <em>Solving Recurrence Relations</em>.</p>
  <h4>Kesalahan umum</h4><p>Jangan menukar syarat awal Lucas dengan Fibonacci. Pada Hanoi, jangan melupakan suku tambahan $1$ yang mewakili perpindahan cakram terbesar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Himpunan yang didefinisikan rekursif</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara membangun himpunan melalui aturan dasar dan aturan pembentukan, lalu menalar keanggotaan anggotanya. Cakupan dibatasi pada definisi rekursif elementer dan pohon derivasi, bukan induksi dasar secara menyeluruh, struktur formula proposisi, ataupun pemrograman rekursif tingkat lanjut.</p>
  <details>
  <summary><h3>A. Konstruksi himpunan bilangan asli N dengan 0 dan fungsi suksesor</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memperkenalkan bilangan asli yang dimulai dari nol melalui unsur dasar dan fungsi suksesor. Perhatian diberikan pada aturan pembentukan, bukan pada seluruh sifat aritmetika bilangan asli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bagaimana suatu himpunan bilangan dapat dibangun secara bertahap menggunakan aturan rekursif.</p>
  <h4>Poin bahasan</h4><ul><li>Unsur dasar $0$.</li><li>Fungsi suksesor $S$.</li><li>Ketertutupan dan aturan pembentukan terkecil.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Definisikan $N$ sebagai himpunan terkecil yang memenuhi $0\in N$ dan, untuk setiap $n\in N$, berlaku $S(n)\in N$. Fungsi suksesor ditetapkan oleh $S(n)=n+1$. Kata “terkecil” berarti bahwa $N$ tidak memuat unsur selain yang dihasilkan dengan menerapkan aturan tersebut berhingga kali.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari $0$, kemudian terapkan $S$ berulang kali: $0,S(0),S(S(0)),\ldots$. Dengan identifikasi numerik, tahap-tahap itu berturut-turut adalah $0,1,2,\ldots$. Definisi rekursif menyatakan cara membangun unsur, sedangkan prinsip *well-ordering* dan induksi dapat digunakan untuk membuktikan sifat semua unsur.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Karena $S(0)=1$, $S(1)=2$, dan $S(2)=3$, maka tiga penerapan suksesor pada $0$ menghasilkan $3$.</li><li><strong>Latihan 1:</strong> Nyatakan $5$ menggunakan $S$ dan $0$.</li><li><strong>Latihan 2:</strong> Jelaskan mengapa aturan pembentukan tidak memasukkan bilangan negatif.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membuktikan seluruh aksioma bilangan asli ataupun membahas konstruksi bilangan bulat, rasional, dan real.</p>
  <h4>Keterkaitan</h4><p>Lehman, Leighton, dan Meyer (2015), *Mathematics for Computer Science*, Bab 2 membahas *Well Ordering Principle*; Bab 6 §6.1 membahas definisi rekursif dan induksi struktural. Induksi dasar dibahas lebih luas dalam Buku 18.</p>
  <h4>Kesalahan umum</h4><p>Menyebut beberapa unsur awal saja tidak cukup untuk mendefinisikan $N$: aturan harus menyatakan bahwa setiap hasil suksesor tetap berada dalam himpunan dan bahwa tidak ada unsur lain yang ditambahkan.</p>
  </details>
  <details>
  <summary><h3>B. Himpunan string biner A* dan alfabet melalui konkatenasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mendefinisikan string hingga dari sebuah alfabet menggunakan konkatenasi. Contoh utama memakai alfabet biner, tanpa membahas bahasa formal atau mesin pemroses string secara mendalam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana himpunan semua string hingga dibentuk dari string kosong dan simbol alfabet.</p>
  <h4>Poin bahasan</h4><ul><li>Alfabet sebagai himpunan simbol.</li><li>String kosong dan panjang string.</li><li>Konkatenasi sebagai operasi penggabungan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk alfabet $A$, himpunan $A^*$ didefinisikan sebagai himpunan terkecil yang memuat string kosong $\varepsilon$ dan memenuhi: jika $w\in A^*$ serta $a\in A$, maka $wa\in A^*$. Konkatenasi menyambungkan simbol atau string secara berurutan. Panjang string $w$ ditulis $|w|$, dengan $|\varepsilon|=0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil alfabet biner $A=\{0,1\}$. Mulai dari $\varepsilon$, lalu tambahkan satu simbol alfabet pada ujung string yang telah terbentuk. Setelah $k$ penambahan, diperoleh string dengan panjang $k$. Aturan ini memastikan semua unsur berhingga di $A^*$ dapat dibangun.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk $A=\{0,1\}$, konkatenasi $\varepsilon$, $1$, $0$, dan $1$ menghasilkan string $101$, dengan panjang $|101|=3$.</li><li><strong>Latihan 1:</strong> Bentuk string $001$ dari $\varepsilon$ melalui konkatenasi simbol.</li><li><strong>Latihan 2:</strong> Tuliskan dua unsur berbeda di $A^*$ yang panjangnya $2$.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak mengkaji ekspresi reguler, automata, atau sifat bahasa formal selain pembentukan string.</p>
  <h4>Keterkaitan</h4><p>Lehman, Leighton, dan Meyer (2015), Bab 6 §6.1, membahas definisi rekursif dan induksi struktural. Gagasan ini menjadi dasar untuk mendefinisikan objek sintaktis lain secara rekursif.</p>
  <h4>Kesalahan umum</h4><p>String kosong $\varepsilon$ bukan simbol alfabet, meskipun merupakan unsur $A^*$. Konkatenasi juga berurutan: umumnya $uv$ berbeda dari $vu$.</p>
  </details>
  <details>
  <summary><h3>C. String tanda kurung seimbang (RecMatch) dari basis string kosong</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mendefinisikan string tanda kurung seimbang melalui basis string kosong dan aturan pembentukan. Definisi tersebut memungkinkan pembuktian sifat struktur tanpa mengandalkan pemeriksaan kasus informal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan aturan rekursif untuk mengenali dan membangun string tanda kurung seimbang.</p>
  <h4>Poin bahasan</h4><ul><li>Basis berupa string kosong.</li><li>Penambahan pasangan kurung luar.</li><li>Konkatenasi dua string yang sudah seimbang.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Definisikan $\mathrm{RecMatch}$ sebagai himpunan terkecil yang memenuhi aturan berikut: $\varepsilon\in\mathrm{RecMatch}$; jika $w\in\mathrm{RecMatch}$, maka $(w)\in\mathrm{RecMatch}$; dan jika $u,v\in\mathrm{RecMatch}$, maka $uv\in\mathrm{RecMatch}$. Simbol kurung yang dipakai adalah `(` dan `)`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bangun anggota mulai dari $\varepsilon$, dengan membungkus anggota yang telah terbentuk menggunakan satu pasangan kurung atau menggabungkan dua anggota. Setiap langkah mempertahankan keseimbangan. Untuk menguji kandidat, periksa apakah ada urutan penerapan aturan yang menghasilkan seluruh string tersebut.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Dari $\varepsilon$, aturan pembungkusan menghasilkan `()`. Membungkus `()` menghasilkan `(())`; menggabungkan `()` dengan `()` juga menghasilkan `()()`. Masing-masing memiliki dua pasang kurung.</li><li><strong>Latihan 1:</strong> Turunkan `(()())` menggunakan aturan rekursif.</li><li><strong>Latihan 2:</strong> Tentukan apakah `())(` termasuk $\mathrm{RecMatch}$ dan jelaskan alasannya.</li></ul>
  <h4>Batas Cakupan</h4><p>Himpunan ini hanya menggunakan satu jenis pasangan kurung. Variasi banyak jenis kurung dan algoritma pengenalan tidak menjadi pembahasan.</p>
  <h4>Keterkaitan</h4><p>Lehman, Leighton, dan Meyer (2015), Bab 6 §6.1, membahas definisi rekursif serta penalaran struktural. Contoh ini menerapkan prinsip tersebut pada string yang dibangun dari aturan sintaktis.</p>
  <h4>Kesalahan umum</h4><p>Memiliki jumlah kurung buka dan tutup yang sama belum cukup untuk menjamin keseimbangan; urutan simbol juga harus memungkinkan setiap awalan memiliki jumlah kurung buka sekurang-kurangnya sebanyak kurung tutup.</p>
  </details>
  <details>
  <summary><h3>D. Ekspresi aritmetika (Aexp) dan himpunan pohon biner berakar</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memperlihatkan pembentukan ekspresi aritmetika dan pohon biner berakar melalui aturan rekursif. Fokusnya adalah struktur objek, bukan evaluasi simbolik atau algoritma pemrosesan pohon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi basis dan operasi pembentuk dalam definisi rekursif ekspresi serta pohon.</p>
  <h4>Poin bahasan</h4><ul><li>Bilangan sebagai ekspresi dasar.</li><li>Operator biner sebagai pembentuk ekspresi.</li><li>Daun dan simpul internal pohon biner.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk bilangan bulat sebagai konstanta, definisikan $\mathrm{Aexp}$ sebagai himpunan terkecil yang memuat setiap konstanta $n$ dan memenuhi: jika $e_1,e_2\in\mathrm{Aexp}$, maka $(e_1+e_2)$ dan $(e_1\times e_2)$ termasuk $\mathrm{Aexp}$. Pohon biner berakar dapat didefinisikan dengan daun berlabel sebagai basis dan simpul internal berlabel yang menggabungkan tepat dua pohon.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bangun ekspresi dari konstanta, lalu terapkan operator pada dua ekspresi yang telah terbentuk. Untuk pohon, mulai dari daun; setiap simpul baru memiliki anak kiri dan anak kanan yang masing-masing berupa pohon. Struktur ekspresi dapat direpresentasikan sebagai pohon dengan operator pada simpul internal.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Ekspresi $(3+4)\times2$ bernilai $7\times2=14$. Pohon ekspresinya memiliki akar $\times$, anak kiri berakar $+$ dengan daun $3$ dan $4$, serta anak kanan berupa daun $2$.</li><li><strong>Latihan 1:</strong> Tuliskan aturan pembentukan bagi ekspresi $5\times(2+1)$.</li><li><strong>Latihan 2:</strong> Gambarkan pohon biner dengan akar berlabel $+$ dan daun $6$ serta $8$.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas sintaks formula proposisi, yang termasuk cakupan Buku 07, ataupun teknik pemrograman pohon tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Lehman, Leighton, dan Meyer (2015), Bab 6 §6.1, membahas definisi rekursif dan induksi struktural; §6.3 membahas fungsi rekursif pada bilangan bulat taknegatif.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tanda kurung dapat membuat struktur ekspresi ambigu. Pada pohon biner, setiap simpul internal harus memiliki tepat dua anak, bukan sekadar paling banyak dua.</p>
  </details>
  <details>
  <summary><h3>E. Membuktikan keanggotaan dan non-keanggotaan elemen dengan pohon derivasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggunakan pohon derivasi untuk menunjukkan bagaimana suatu objek dihasilkan oleh aturan rekursif. Pembuktian non-keanggotaan dilakukan dengan menguji syarat yang wajib dipenuhi semua hasil konstruksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan bukti keanggotaan melalui derivasi dari bukti non-keanggotaan melalui sifat invarian.</p>
  <h4>Poin bahasan</h4><ul><li>Pohon derivasi dan aturan pada simpul.</li><li>Keanggotaan melalui konstruksi berhingga.</li><li>Non-keanggotaan melalui pelanggaran sifat perlu.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pohon derivasi mencatat penerapan aturan pembentukan: daun mewakili basis, sedangkan simpul internal mewakili aturan yang diterapkan pada objek anak. Jika setiap langkah pembentukan mengikuti definisi, akar pohon menyatakan objek yang terbukti menjadi anggota. Sebaliknya, sifat invarian adalah sifat yang dipertahankan semua aturan pembentukan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk keanggotaan, telusuri konstruksi dari basis hingga objek sasaran dan catat setiap aturan. Untuk non-keanggotaan, pilih sifat yang berlaku bagi basis, lalu buktikan bahwa semua aturan mempertahankannya. Jika objek sasaran melanggar sifat tersebut, objek itu bukan anggota.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Dalam $\mathrm{RecMatch}$, $\varepsilon$ menghasilkan `()`, kemudian dua salinan `()` dikonkatenasikan menjadi `()()`. String `())` bukan anggota: string seimbang harus memiliki jumlah kurung buka sama dengan jumlah kurung tutup, sedangkan `())` memiliki satu kurung buka dan dua kurung tutup.</li><li><strong>Latihan 1:</strong> Buat pohon derivasi untuk `(())`.</li><li><strong>Latihan 2:</strong> Gunakan jumlah simbol untuk menguji apakah `010` dapat berada di $\{0,1\}^*$.</li></ul>
  <h4>Batas Cakupan</h4><p>Metode ini dibatasi pada derivasi berhingga dan invarian sederhana; tidak mencakup prosedur otomatis untuk semua tata bahasa.</p>
  <h4>Keterkaitan</h4><p>Lehman, Leighton, dan Meyer (2015), Bab 6 §6.1, membahas induksi struktural; Hammack (2018), *Book of Proof*, edisi ketiga, Bab 10 membahas induksi matematis. Levin (2021), *Discrete Mathematics: An Open Introduction*, edisi ketiga, membahas induksi dan penyelesaian relasi rekurensi.</p>
  <h4>Kesalahan umum</h4><p>Pohon yang tampak meyakinkan bukan bukti jika salah satu simpul tidak sesuai dengan aturan definisi. Untuk non-keanggotaan, satu contoh gagal konstruksi belum cukup tanpa alasan bahwa semua kemungkinan konstruksi melestarikan sifat yang dilanggar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Fungsi rekursif pada bilangan dan struktur</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan definisi fungsi melalui kasus dasar dan pemanggilan pada argumen yang lebih kecil, baik untuk bilangan maupun struktur hingga. Pembahasan dibatasi pada evaluasi, jejak panggilan, koefisien binomial, dan syarat terminasi; pembuktian induksi dasar, formula proposisi, serta pemrograman rekursif tingkat lanjut berada di luar cakupan.</p>
  <details>
  <summary><h3>A. Definisi bertingkat fungsi faktorial dan eksponensial bulat nonnegatif</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menunjukkan cara mendefinisikan faktorial dan perpangkatan dengan kasus dasar serta aturan rekursif. Argumen kedua eksponensial dianggap bilangan bulat nonnegatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bagaimana nilai fungsi pada argumen yang lebih besar ditentukan dari nilai sebelumnya.</p>
  <h4>Poin bahasan</h4><ul><li>Kasus dasar pada nol.</li><li>Aturan faktorial bertingkat.</li><li>Aturan eksponensial untuk pangkat nonnegatif.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk $n\in\mathbb{N}_0$, faktorial ditentukan oleh $0!=1$ dan $(n+1)!=(n+1)n!$. Untuk bilangan bulat $a$, tetapkan $a^0=1$ dan $a^{n+1}=a\cdot a^n$; definisi ini juga berlaku ketika $a=0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari kasus dasar, lalu terapkan aturan berulang kali sampai argumen mencapai nol. Setiap langkah mengalikan nilai sebelumnya dengan faktor yang ditentukan oleh argumen.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> $4!=4\cdot3\cdot2\cdot1=24$, sedangkan $2^5=2\cdot2^4=32$.</li><li><strong>Latihan 1:</strong> Hitung $5!$ dengan aturan rekursif.</li><li><strong>Latihan 2:</strong> Hitung $3^4$ menggunakan definisi bertingkat.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas faktorial untuk argumen bukan bilangan bulat nonnegatif ataupun analisis efisiensi algoritma.</p>
  <h4>Keterkaitan</h4><p>Definisi rekursif fungsi bilangan dibahas dalam Lehman, Leighton, dan Meyer (2015), Bab 6, §6.3, *Recursive Functions on Nonnegative Integers*.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah menetapkan $0!=0$ atau menganggap $a^0=0$. Kedua kasus dasar di sini bernilai satu.</p>
  </details>
  <details>
  <summary><h3>B. Fungsi jumlah parsial S(n) dan panjang string |s| pada A*</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan rekursi pada bilangan dengan rekursi pada string hingga. Kasus dasar dan pengurangan ukuran string dinyatakan secara eksplisit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jumlah parsial dan memahami definisi rekursif panjang string.</p>
  <h4>Poin bahasan</h4><ul><li>Penjumlahan bilangan dari nol sampai $n$.</li><li>String kosong sebagai kasus dasar.</li><li>Penghapusan satu simbol dari string tak kosong.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk $n\in\mathbb{N}_0$, definisikan $S(0)=0$ dan $S(n+1)=S(n)+(n+1)$. Jika $A$ adalah alfabet, $A^*$ menyatakan himpunan semua string hingga atas $A$, termasuk string kosong $\varepsilon$. Panjang string ditulis $|s|$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap langkah pembentukan $S$ menambahkan bilangan berikutnya. Untuk string, tetapkan $|\varepsilon|=0$ dan $|sa|=|s|+1$ untuk $s\in A^*$ serta simbol $a\in A$.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> $S(4)=S(3)+4=6+4=10$. Untuk $s=\text{“batu”}$, panjangnya $|s|=4$ simbol.</li><li><strong>Latihan 1:</strong> Hitung $S(6)$ dengan aturan rekursif.</li><li><strong>Latihan 2:</strong> Tentukan panjang string $\text{“awan”}$ atas alfabet huruf.</li></ul>
  <h4>Batas Cakupan</h4><p>String yang dibahas selalu hingga; tidak dibahas string tak hingga atau operasi bahasa formal yang lebih luas.</p>
  <h4>Keterkaitan</h4><p>Rekursi pada bilangan dan definisi rekursif struktur dijelaskan dalam Lehman, Leighton, dan Meyer (2015), Bab 6, §6.1 dan §6.3.</p>
  <h4>Kesalahan umum</h4><p>Jangan menghitung string kosong sebagai satu simbol. Dalam definisi panjang, panjangnya nol.</p>
  </details>
  <details>
  <summary><h3>C. Fungsi evaluasi eval(e, n) untuk ekspresi aritmetika sederhana</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merumuskan evaluasi ekspresi sebagai fungsi rekursif atas pohon sintaks hingga. Bentuk ekspresi dibatasi pada konstanta, variabel, penjumlahan, dan perkalian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan struktur ekspresi dengan aturan evaluasi yang ditentukan berdasarkan bentuknya.</p>
  <h4>Poin bahasan</h4><ul><li>Kasus konstanta dan variabel.</li><li>Evaluasi simpul operasi dari anak-anaknya.</li><li>Evaluasi relatif terhadap nilai variabel.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Ekspresi $e$ dibangun dari konstanta bilangan bulat $c$, variabel $x$, serta bentuk $e_1+e_2$ dan $e_1e_2$. Untuk nilai variabel $n$, definisikan $\operatorname{eval}(c,n)=c$, $\operatorname{eval}(x,n)=n$, $\operatorname{eval}(e_1+e_2,n)=\operatorname{eval}(e_1,n)+\operatorname{eval}(e_2,n)$, dan $\operatorname{eval}(e_1e_2,n)=\operatorname{eval}(e_1,n)\operatorname{eval}(e_2,n)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kenali bentuk terluar ekspresi, evaluasi anak-anaknya terlebih dahulu, lalu terapkan operasi pada hasilnya. Prosedur berhenti pada konstanta atau variabel.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk $e=(x+3)\cdot 2$ dan $n=4$, diperoleh $\operatorname{eval}(e,4)=(4+3)\cdot2=14$.</li><li><strong>Latihan 1:</strong> Hitung $\operatorname{eval}(x\cdot(x+1),3)$.</li><li><strong>Latihan 2:</strong> Hitung $\operatorname{eval}((x+2)+5,1)$.</li></ul>
  <h4>Batas Cakupan</h4><p>Tidak dibahas pengurangan, pembagian, variabel majemuk, atau formula proposisi.</p>
  <h4>Keterkaitan</h4><p>Definisi dan induksi struktural dibahas dalam Lehman, Leighton, dan Meyer (2015), Bab 6, §6.1, *Recursive Definitions and Structural Induction*.</p>
  <h4>Kesalahan umum</h4><p>Jangan mengganti variabel dengan nilai sebelum memperhatikan struktur operasi dan tanda kurung ekspresi.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung jejak panggilan rekursif (recursion trace) secara manual</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini melatih pencatatan urutan pemanggilan dan pengembalian nilai. Contoh menggunakan fungsi jumlah parsial agar setiap langkah dapat diperiksa langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun jejak rekursi yang memperlihatkan pemanggilan, kasus dasar, dan perhitungan saat nilai dikembalikan.</p>
  <h4>Poin bahasan</h4><ul><li>Ekspansi dari pemanggilan awal.</li><li>Pencapaian kasus dasar.</li><li>Evaluasi balik dari pemanggilan terdalam.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jejak rekursif adalah urutan pemanggilan fungsi beserta nilai yang dikembalikan. Gunakan definisi $S(0)=0$ dan $S(n)=S(n-1)+n$ untuk $n&gt;0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tuliskan setiap pemanggilan baru sampai argumennya mencapai nol. Setelah itu, substitusikan nilai kembali satu per satu ke pemanggilan sebelumnya.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Jejak untuk $S(3)$ ialah $S(3)\to S(2)+3\to S(1)+2+3\to S(0)+1+2+3$. Karena $S(0)=0$, nilai kembaliannya $0+1+2+3=6$.</li><li><strong>Latihan 1:</strong> Buat jejak pemanggilan untuk $S(2)$ dan hitung hasilnya.</li><li><strong>Latihan 2:</strong> Catat urutan argumen saat menghitung $4!$ dari definisi rekursif.</li></ul>
  <h4>Batas Cakupan</h4><p>Jejak manual ini tidak membahas tumpukan program, penggunaan memori, atau optimasi implementasi.</p>
  <h4>Keterkaitan</h4><p>Contoh fungsi rekursif bilangan dapat dibandingkan dengan Lehman, Leighton, dan Meyer (2015), Bab 6, §6.3.</p>
  <h4>Kesalahan umum</h4><p>Jangan menjumlahkan nilai sebelum mencapai kasus dasar; nilai pemanggilan terdalam harus ditentukan lebih dahulu.</p>
  </details>
  <details>
  <summary><h3>E. Fungsi rekursif berganda: koefisien binomial lewat identitas Pascal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memperkenalkan definisi yang menggunakan dua pemanggilan rekursif untuk menghitung koefisien binomial. Kasus tepi memastikan aturan berlaku pada segitiga Pascal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami rekursi berganda dan menghitung koefisien binomial melalui identitas Pascal.</p>
  <h4>Poin bahasan</h4><ul><li>Kasus tepi ketika $k=0$ atau $k=n$.</li><li>Penjumlahan dua nilai sebelumnya.</li><li>Perhitungan bertahap dalam segitiga Pascal.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk $0\leq k\leq n$, tetapkan $\binom{n}{0}=\binom{n}{n}=1$. Jika $0&lt;k&lt;n$, definisikan $\binom{n}{k}=\binom{n-1}{k-1}+\binom{n-1}{k}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kasus tepi untuk mengakhiri pemanggilan. Untuk pasangan di bagian dalam, hitung kedua koefisien pada baris sebelumnya lalu jumlahkan.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> $\binom{5}{2}=\binom{4}{1}+\binom{4}{2}=4+6=10$.</li><li><strong>Latihan 1:</strong> Hitung $\binom{6}{2}$ menggunakan identitas Pascal.</li><li><strong>Latihan 2:</strong> Hitung $\binom{5}{3}$ dengan aturan rekursif dan kasus tepi.</li></ul>
  <h4>Batas Cakupan</h4><p>Tidak dibahas pembuktian kombinatorial identitas Pascal atau metode komputasi yang menghindari penghitungan berulang.</p>
  <h4>Keterkaitan</h4><p>Levin (2021), *Discrete Mathematics: An Open Introduction*, edisi ketiga, bagian *Induction*, membahas pola segitiga Pascal dalam konteks induksi.</p>
  <h4>Kesalahan umum</h4><p>Jangan menerapkan aturan untuk bagian dalam pada kasus tepi; kasus tepi bernilai satu menurut definisi.</p>
  </details>
  <details>
  <summary><h3>F. Syarat terminasi: setiap pemanggilan harus menurunkan ukuran argumen</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan ukuran yang menurun sebagai cara menunjukkan bahwa pemanggilan rekursif mencapai kasus dasar. Cakupannya ialah fungsi pada bilangan nonnegatif dan struktur hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali hubungan antara penurunan ukuran argumen dan terminasi rekursi.</p>
  <h4>Poin bahasan</h4><ul><li>Ukuran sebagai bilangan bulat nonnegatif.</li><li>Penurunan ketat pada setiap pemanggilan.</li><li>Kasus dasar yang mengakhiri proses.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Ukuran argumen adalah nilai nonnegatif yang terkait dengan masukan, misalnya $n$ untuk bilangan atau panjang $|s|$ untuk string. Syarat cukup yang digunakan di sini ialah setiap pemanggilan rekursif menurunkan ukuran tersebut setidaknya satu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika ukuran awal $m$ dan setiap langkah menghasilkan ukuran yang lebih kecil, rangkaian ukuran tidak dapat terus menurun dalam bilangan bulat nonnegatif. Karena itu, proses mencapai ukuran nol atau kasus dasar lain yang telah ditentukan.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk panjang string awal $|s|=3$, pemanggilan yang menghapus satu simbol menghasilkan ukuran $3\to2\to1\to0$; setelah tiga penghapusan, tersisa string kosong.</li><li><strong>Latihan 1:</strong> Periksa apakah aturan $f(n)=f(n-2)+1$ untuk $n\geq2$ selalu mencapai kasus dasar $n&lt;2$ pada semua $n\in\mathbb{N}_0$.</li><li><strong>Latihan 2:</strong> Sebutkan ukuran yang menurun ketika definisi panjang string memanggil dirinya pada awalan string.</li></ul>
  <h4>Batas Cakupan</h4><p>Penurunan ukuran memberi argumen terminasi untuk pola yang dibahas, bukan analisis waktu atau pembuktian terminasi program umum.</p>
  <h4>Keterkaitan</h4><p>Prinsip keterurutan baik dibahas dalam Lehman, Leighton, dan Meyer (2015), Bab 2, *Well Ordering Principle*. Hammack (2018), *Book of Proof*, edisi ketiga, Bab 10, *Mathematical Induction*, memberi konteks induksi pada bilangan.</p>
  <h4>Kesalahan umum</h4><p>Ukuran yang hanya tidak bertambah belum tentu cukup untuk terminasi; pastikan ukurannya turun ketat dan tidak negatif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Membuktikan sifat definisi rekursif</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara membuktikan sifat objek yang dibangun melalui konstruktor rekursif, termasuk panjang string dan keseimbangan tanda kurung. Pembahasan dibatasi pada prinsip pembuktian dan contoh matematis; induksi dasar dibahas dalam Buku 18, sedangkan struktur formula proposisi dan pemrograman rekursif tingkat lanjut berada di luar cakupan.</p>
  <details>
  <summary><h3>A. Prinsip induksi struktural pada tipe data rekursif</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merumuskan induksi struktural sebagai metode pembuktian bagi objek yang didefinisikan melalui konstruktor. Perhatian diberikan pada kewajiban memeriksa setiap konstruktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa pembuktian sifat objek rekursif mengikuti bentuk definisinya, bukan semata-mata urutan bilangan.</p>
  <h4>Poin bahasan</h4><ul><li>Kasus dasar untuk setiap konstruktor tanpa argumen rekursif.</li><li>Kasus induktif untuk setiap konstruktor yang memakai objek lebih kecil.</li><li>Penerapan hipotesis induksi pada seluruh argumen rekursif.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Tipe data rekursif ditentukan oleh konstruktor-konstruktor yang membentuk elemennya. Induksi struktural membuktikan predikat $P(x)$ dengan menunjukkan bahwa predikat berlaku pada setiap kasus dasar, lalu bahwa setiap konstruktor mempertahankan $P$ apabila $P$ berlaku pada argumen rekursifnya. Prinsip ini dibahas dalam Lehman, Leighton, dan Meyer (2015), Bab 6, §6.1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk tiap konstruktor $C(x_1,\ldots,x_k)$, buktikan implikasi $P(x_1)\land\cdots\land P(x_k)\Rightarrow P(C(x_1,\ldots,x_k))$. Jika $k=0$, buktikan langsung $P(C())$. Ulangi pemeriksaan untuk semua konstruktor.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada pohon biner daun tunggal, jumlah daun adalah $1$. Jika simpul gabung memiliki dua anak dengan masing-masing $3$ dan $2$ daun, jumlah daunnya $3+2=5$.</li><li><strong>Latihan 1:</strong> Rumuskan kasus dasar dan kasus induktif untuk pohon berdaun.</li><li><strong>Latihan 2:</strong> Jelaskan mengapa satu hipotesis induksi tidak cukup bagi konstruktor bercabang dua.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak mengembangkan teori pohon atau induksi atas formula proposisi. Induksi dasar atas bilangan dibahas dalam Buku 18.</p>
  <h4>Keterkaitan</h4><p>Kerangka ini menjadi dasar pembuktian aditivitas panjang string dan sifat elemen RecMatch. Rujukan terkait ialah Lehman, Leighton, dan Meyer (2015), Bab 6, §6.1.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah memeriksa hanya satu konstruktor, atau memakai hipotesis induksi tanpa memastikan bahwa objek yang dirujuk memang argumen rekursif yang lebih kecil.</p>
  </details>
  <details>
  <summary><h3>B. Membuktikan sifat aditivitas panjang string |s concat t| = |s| + |t|</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membuktikan bahwa panjang konkatenasi dua string sama dengan jumlah panjang masing-masing string. Bukti dilakukan dengan induksi struktural pada string pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan definisi rekursif panjang string untuk membuktikan sifat aditif konkatenasi.</p>
  <h4>Poin bahasan</h4><ul><li>String kosong sebagai kasus dasar.</li><li>Penambahan satu simbol sebagai langkah induktif.</li><li>Peran string kedua yang dipertahankan tetap.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Misalkan string dibentuk dari string kosong $\epsilon$ dan operasi penambahan simbol di kanan. Panjang didefinisikan oleh $|\epsilon|=0$ dan $|sa|=|s|+1$ untuk simbol $a$. Konkatenasi ditulis $s\mathbin{\mathrm{concat}}t$; definisinya memenuhi $\epsilon\mathbin{\mathrm{concat}}t=t$ dan $(sa)\mathbin{\mathrm{concat}}t=(s\mathbin{\mathrm{concat}}t)a$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan sembarang $t$ dan induksikan pada $s$. Untuk $s=\epsilon$, diperoleh $|\epsilon\mathbin{\mathrm{concat}}t|=|t|=0+|t|$. Andaikan sifat berlaku untuk $s$. Maka $|(sa)\mathbin{\mathrm{concat}}t|=|(s\mathbin{\mathrm{concat}}t)a|=|s\mathbin{\mathrm{concat}}t|+1=|s|+|t|+1=|sa|+|t|$. Jadi sifat berlaku untuk semua $s$.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Jika $s=\text{“kucing”}$ dan $t=\text{“biru”}$, panjangnya $6$ dan $4$, sehingga panjang konkatenasi “kucingbiru” ialah $10=6+4$.</li><li><strong>Latihan 1:</strong> Buktikan sifat tersebut dengan induksi pada $t$.</li><li><strong>Latihan 2:</strong> Hitung panjang konkatenasi string sepanjang $7$ dan $9$ simbol.</li></ul>
  <h4>Batas Cakupan</h4><p>Bukti ini mengasumsikan definisi string dan konkatenasi di atas. Pembahasan struktur formula proposisi tidak termasuk cakupan; lihat Buku 07.</p>
  <h4>Keterkaitan</h4><p>Contoh ini menerapkan induksi struktural sebagaimana dibahas Lehman, Leighton, dan Meyer (2015), Bab 6, §6.1, serta definisi fungsi rekursif pada bilangan nonnegatif di §6.3.</p>
  <h4>Kesalahan umum</h4><p>Jangan menganggap konkatenasi menambah satu simbol saja. Langkah induktif menambahkan satu simbol pada string pertama, sementara string kedua tetap utuh.</p>
  </details>
  <details>
  <summary><h3>C. Membuktikan ketidaksamaan faktorial n! &gt;= 2^(n-1) untuk n &gt;= 1</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membuktikan batas bawah faktorial melalui induksi pada bilangan bulat positif. Bentuk induksinya mengikuti pembahasan induksi kuat dan relasi rekurensi, bukan induksi struktural atas string.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa pertumbuhan faktorial memenuhi ketidaksamaan yang dinyatakan untuk setiap $n\geq1$.</p>
  <h4>Poin bahasan</h4><ul><li>Memeriksa nilai awal.</li><li>Menggunakan rumus faktorial rekursif.</li><li>Menjaga arah ketidaksamaan saat mengalikan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk bilangan bulat $n\geq1$, faktorial didefinisikan oleh $1!=1$ dan $(n+1)!=(n+1)n!$. Pangkat $2^{n-1}$ menjadi batas pembanding. Bentuk pembuktian induksi dan pentingnya memeriksa kasus awal dijelaskan dalam Hammack (2018), Bab 10, serta Levin (2021), bagian *Induction*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kasus awal: $1!=1=2^0$. Andaikan $n!\geq2^{n-1}$ untuk suatu $n\geq1$. Karena $n+1\geq2$, diperoleh $(n+1)!\,=(n+1)n!\geq2\cdot2^{n-1}=2^n$. Ini tepat merupakan klaim untuk $n+1$, sehingga induksi membuktikan pernyataan bagi semua $n\geq1$.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk $n=5$, $5!=120$ dan $2^{5-1}=16$, sehingga $120\geq16$.</li><li><strong>Latihan 1:</strong> Periksa ketidaksamaan untuk $n=3$ dengan menghitung kedua ruas.</li><li><strong>Latihan 2:</strong> Tulis langkah induktif dengan indeks $n+1$ secara lengkap.</li></ul>
  <h4>Batas Cakupan</h4><p>Bukti ini tidak mencari batas paling tajam dan tidak membahas aproksimasi asimtotik faktorial.</p>
  <h4>Keterkaitan</h4><p>Struktur langkahnya memperlihatkan penggunaan rumus rekursif, selaras dengan Levin (2021), bagian *Solving Recurrence Relations*. Prinsip induksi kuat juga dibahas Lehman, Leighton, dan Meyer (2015), §5.2–5.3.</p>
  <h4>Kesalahan umum</h4><p>Jangan mengubah $n+1\geq2$ menjadi ketaksamaan yang arahnya salah. Pengalian mempertahankan arah karena semua faktor yang digunakan bernilai positif.</p>
  </details>
  <details>
  <summary><h3>D. Membuktikan keseimbangan tanda kurung pada setiap elemen RecMatch</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membuktikan bahwa setiap objek dalam kelas rekursif RecMatch memiliki jumlah tanda kurung buka dan tutup yang sama. Bukti memeriksa konstruktor kelas tersebut satu demi satu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa aturan pembentukan RecMatch selalu menghasilkan urutan tanda kurung yang seimbang dalam jumlah.</p>
  <h4>Poin bahasan</h4><ul><li>Kasus dasar berupa string kosong.</li><li>Konstruktor pembungkus menambahkan satu tanda dari tiap jenis.</li><li>Konstruktor konkatenasi menjumlahkan banyaknya tanda.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Anggap RecMatch dibangun dari $\epsilon$, operasi pembungkus $w\mapsto(\,w\,)$, dan konkatenasi $u\mathbin{\mathrm{concat}}v$. Definisikan $O(w)$ sebagai banyaknya tanda kurung buka dan $C(w)$ sebagai banyaknya tanda kurung tutup. Klaimnya ialah $O(w)=C(w)$ untuk setiap $w\in\mathrm{RecMatch}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada $\epsilon$, kedua hitungan bernilai nol. Jika $O(w)=C(w)$, maka $O((w))=O(w)+1$ dan $C((w))=C(w)+1$, sehingga tetap sama. Jika sifat berlaku pada $u$ dan $v$, maka $O(u\mathbin{\mathrm{concat}}v)=O(u)+O(v)=C(u)+C(v)=C(u\mathbin{\mathrm{concat}}v)$. Dengan induksi struktural, klaim terbukti.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk $w=\text{“(()())”}$, hitungan tanda buka ialah $3$ dan tanda tutup ialah $3$.</li><li><strong>Latihan 1:</strong> Buktikan bahwa pembungkus mempertahankan kesamaan jumlah tanda.</li><li><strong>Latihan 2:</strong> Hitung $O$ dan $C$ bagi konkatenasi “()” dan “(())”.</li></ul>
  <h4>Batas Cakupan</h4><p>Kesamaan jumlah tidak membuktikan bahwa setiap prefiks memiliki jumlah buka sekurang-kurangnya jumlah tutup. Sifat prefiks itu memerlukan argumen tersendiri.</p>
  <h4>Keterkaitan</h4><p>Bukti mengikuti induksi struktural pada definisi rekursif, sebagaimana dibahas Lehman, Leighton, dan Meyer (2015), Bab 6, §6.1.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan bahwa kesamaan jumlah saja menjamin urutan tanda kurung valid. Misalnya, “)(” memiliki satu tanda buka dan satu tanda tutup, tetapi bukan pasangan seimbang menurut urutan prefiks.</p>
  </details>
  <details>
  <summary><h3>E. Menghindari klaim tak berbukti pada kasus konstruktor majemuk</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menekankan bahwa setiap kasus konstruktor majemuk harus diturunkan dari hipotesis induksi yang sesuai. Contoh berfokus pada penjumlahan ukuran, bukan pada pengembangan algoritme rekursif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah lompatan logis ketika satu konstruktor membentuk objek baru dari beberapa argumen rekursif.</p>
  <h4>Poin bahasan</h4><ul><li>Menuliskan hipotesis bagi setiap argumen rekursif.</li><li>Menghubungkan definisi konstruktor dengan definisi sifat.</li><li>Menghindari anggapan bahwa hasil gabungan mengikuti sifat tanpa bukti.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Misalkan objek dibentuk oleh konstruktor majemuk $J(u,v)$, yang memiliki dua argumen rekursif. Untuk membuktikan sifat $P(J(u,v))$, hipotesis induksi yang tersedia adalah $P(u)$ dan $P(v)$, dengan asumsi masing-masing argumen telah dibangun lebih dahulu. Tidak cukup hanya menyatakan bahwa sifat “jelas tetap berlaku”.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uraikan definisi secara eksplisit. Jika ukuran memenuhi $m(J(u,v))=m(u)+m(v)$ dan hipotesis memberi $m(u)=a$ serta $m(v)=b$, simpulkan $m(J(u,v))=a+b$. Bila sifat melibatkan predikat lain, tunjukkan langkah yang memakai kedua hipotesis, bukan salah satunya saja. Prinsip ini sejalan dengan pemeriksaan setiap kasus induktif pada Lehman, Leighton, dan Meyer (2015), Bab 6, §6.1.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Jika $m(u)=4$ dan $m(v)=7$, maka ukuran hasil gabungan menurut definisi tersebut ialah $m(J(u,v))=4+7=11$.</li><li><strong>Latihan 1:</strong> Tuliskan hipotesis induksi untuk konstruktor dengan tiga argumen rekursif.</li><li><strong>Latihan 2:</strong> Identifikasi langkah yang hilang jika bukti hanya mengutip $P(u)$ untuk menyimpulkan $P(J(u,v))$.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas desain program rekursif atau analisis kompleksitasnya; topik tersebut termasuk cabang Ilmu Komputer tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Ketelitian pada kasus konstruktor melengkapi prinsip induksi struktural dan mencegah pembuktian yang hanya memeriksa kasus dasar. Untuk induksi bilangan, lihat Hammack (2018), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyebut sifat hasil gabungan “jelas” tanpa mengaitkan definisi konstruktor dengan hipotesis untuk setiap komponennya. Klaim tanpa rantai alasan bukan langkah pembuktian.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Hubungan induksi kuat dan definisi rekursif</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan bagaimana bentuk definisi rekursif membantu menentukan hipotesis induksi yang diperlukan untuk membuktikan sifat suatu objek. Pembahasan dibatasi pada hubungan konseptual dan contoh diskret, bukan pemrograman rekursif tingkat lanjut.</p>
  <details>
  <summary><h3>A. Definisi rekursif sebagai cetak biru hipotesis induksi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan aturan pembentukan objek dengan kebutuhan langkah induksi. Perhatian utamanya ialah menentukan unsur terdahulu yang harus dicakup oleh hipotesis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan cara membaca definisi rekursif untuk merancang pembuktian induktif yang sesuai.</p>
  <h4>Poin bahasan</h4><ul><li>Kasus dasar menetapkan nilai awal.</li><li>Aturan rekursif menunjukkan nilai atau objek yang menjadi prasyarat.</li><li>Hipotesis induksi harus mencakup prasyarat yang benar-benar digunakan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Definisi rekursif menetapkan objek awal dan aturan untuk membentuk objek berikutnya. Contohnya, tetapkan $a_0=2$ dan $a_n=a_{n-1}+3$ untuk $n\geq1$. Untuk membuktikan rumus eksplisit, hipotesis induksi menyatakan sifat pada indeks sebelumnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Duga rumus umum dari beberapa nilai, buktikan pada kasus dasar, lalu andaikan rumus berlaku untuk $n-1$. Substitusikan hipotesis itu ke aturan rekursif dan sederhanakan.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Dari definisi tersebut, $a_1=5$, $a_2=8$, dan $a_4=14$. Nilai-nilai ini mendukung dugaan $a_n=3n+2$. Jika $a_{n-1}=3(n-1)+2$, maka $a_n=a_{n-1}+3=3n+2$; kasus dasar $a_0=2$ sesuai.</li><li><strong>Latihan 1:</strong> Untuk $c_0=4$ dan $c_n=c_{n-1}+5$, duga rumus eksplisit $c_n$.</li><li><strong>Latihan 2:</strong> Jelaskan mengapa aturan yang menggunakan dua nilai terdahulu memerlukan hipotesis yang berbeda.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas optimasi algoritma atau implementasi rekursif. Definisi rekursif dan induksi struktural dibahas dalam Lehman, Leighton, dan Meyer (2015), Bab 6, §6.1 dan §6.3.</p>
  <h4>Keterkaitan</h4><p>Gagasan ini melengkapi induksi dasar dalam Hammack (2018), Bab 10, serta bagian *Induction* pada Levin (2021).</p>
  <h4>Kesalahan umum</h4><p>Kesalahan yang lazim ialah memakai hipotesis hanya untuk indeks saat ini, padahal aturan rekursif membutuhkan lebih dari satu objek terdahulu.</p>
  </details>
  <details>
  <summary><h3>B. Pemetaan ukuran (height/length) untuk mengubah induksi struktural ke induksi kuat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menunjukkan bahwa ukuran objek dapat mengubah pembuktian atas struktur menjadi pembuktian berdasarkan bilangan bulat. Ukuran harus turun pada setiap bagian yang lebih kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami peran ukuran, seperti panjang atau tinggi, dalam menghubungkan induksi struktural dengan induksi kuat.</p>
  <h4>Poin bahasan</h4><ul><li>Objek dibangun dari komponen yang lebih sederhana.</li><li>Ukuran memberi urutan kemajuan yang terhingga.</li><li>Induksi kuat mencakup semua ukuran komponen yang lebih kecil.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Induksi struktural membuktikan sifat untuk objek yang dibangun melalui aturan pembentukan. Jika ukuran objek $T$ ditulis $|T|$, setiap komponen yang lebih sederhana harus memiliki ukuran lebih kecil daripada $|T|$ agar argumen dapat dipindahkan ke induksi kuat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kelompokkan objek menurut ukuran bilangan bulat. Buktikan sifat untuk ukuran dasar, lalu untuk ukuran $m$ gunakan sifat bagi semua ukuran yang lebih kecil yang dibutuhkan oleh aturan pembentukan.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Dalam pohon biner penuh, setiap simpul internal memiliki dua anak. Jika pohon memiliki $L$ daun dan $I$ simpul internal, pembentukan dengan menggabungkan dua pohon memberi $L=L_1+L_2$ dan $I=I_1+I_2+1$. Dengan asumsi $I_1=L_1-1$ dan $I_2=L_2-1$, diperoleh $I=L-1$. Untuk pohon dengan $L=3$, jumlah simpul internalnya $I=2$.</li><li><strong>Latihan 1:</strong> Tentukan ukuran yang sesuai untuk membuktikan sifat pada pohon yang dibangun secara rekursif.</li><li><strong>Latihan 2:</strong> Jelaskan mengapa tinggi pohon tidak selalu cukup untuk membedakan jumlah simpulnya.</li></ul>
  <h4>Batas Cakupan</h4><p>Pembahasan hanya menggunakan ukuran untuk penalaran matematis, bukan analisis kompleksitas program. Rujukan utama ialah Lehman, Leighton, dan Meyer (2015), Bab 6, §6.1.</p>
  <h4>Keterkaitan</h4><p>Induksi kuat dan prinsip keterurutan baik dibahas dalam Lehman, Leighton, dan Meyer (2015), Bab 2 dan §5.2–5.3.</p>
  <h4>Kesalahan umum</h4><p>Jangan menganggap setiap ukuran yang dipilih otomatis sesuai. Ukuran harus turun secara ketat pada komponen yang dipakai dalam langkah pembuktian.</p>
  </details>
  <details>
  <summary><h3>C. Barisan dengan ketergantungan multi-langkah dan indeks pembuktian</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas barisan yang nilai berikutnya bergantung pada beberapa suku terdahulu. Indeks awal dan jumlah hipotesis harus diselaraskan dengan aturan rekursifnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang pembuktian induktif untuk relasi rekursif yang memakai lebih dari satu suku sebelumnya.</p>
  <h4>Poin bahasan</h4><ul><li>Relasi rekursif menentukan banyaknya nilai terdahulu yang dibutuhkan.</li><li>Kasus dasar dapat mencakup beberapa indeks.</li><li>Induksi kuat memudahkan penggunaan seluruh nilai pada rentang yang relevan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Relasi $u_n=f(u_{n-1},u_{n-2})$ memiliki ketergantungan dua langkah. Pembuktian dapat memakai induksi kuat pada $n$, dengan hipotesis bahwa sifat berlaku untuk semua indeks dari awal hingga $n-1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan semua nilai awal yang diperlukan, rumuskan sifat yang diduga, kemudian buktikan kasus dasar. Pada langkah induksi, pastikan hipotesis mencakup setiap indeks yang dirujuk oleh relasi.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Definisikan $F_0=0$, $F_1=1$, dan $F_n=F_{n-1}+F_{n-2}$ untuk $n\geq2$. Perhitungannya memberi $F_2=1$, $F_3=2$, $F_4=3$, $F_5=5$, dan $F_6=8$. Untuk membuktikan sifat rumus, langkah pada indeks $n$ harus dapat memakai sifat untuk $n-1$ dan $n-2$.</li><li><strong>Latihan 1:</strong> Hitung $F_7$ dan tunjukkan dua nilai terdahulu yang digunakan.</li><li><strong>Latihan 2:</strong> Untuk relasi yang memakai tiga suku terdahulu, tentukan banyak kasus dasar yang diperlukan.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak mengembangkan teknik penyelesaian umum untuk relasi rekurensi. Levin (2021), edisi ketiga, membahas induksi dan penyelesaian relasi rekurensi pada bagian yang bersesuaian.</p>
  <h4>Keterkaitan</h4><p>Induksi kuat sebagai metode pembuktian juga dibahas dalam Lehman, Leighton, dan Meyer (2015), §5.2–5.3.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah memulai langkah induksi sebelum semua nilai awal yang diperlukan telah ditetapkan.</p>
  </details>
  <details>
  <summary><h3>D. Kapan induksi biasa, induksi kuat, atau induksi struktural paling alami</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan tiga bentuk induksi berdasarkan bentuk objek dan ketergantungan dalam argumen. Ketiganya memiliki landasan logis yang berkaitan, tetapi masing-masing dapat membuat pembuktian lebih jelas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih bentuk induksi yang paling langsung sesuai dengan pernyataan yang akan dibuktikan.</p>
  <h4>Poin bahasan</h4><ul><li>Induksi biasa cocok saat satu kasus sebelumnya cukup.</li><li>Induksi kuat cocok saat beberapa kasus terdahulu mungkin diperlukan.</li><li>Induksi struktural cocok saat objek memiliki aturan pembentukan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Induksi biasa memakai asumsi pada $n$ untuk membuktikan $n+1$. Induksi kuat mengasumsikan sifat bagi semua indeks sampai $n$. Induksi struktural mengikuti kasus dasar dan aturan pembentukan objek.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa terlebih dahulu apa yang harus digunakan pada langkah pembuktian. Pilih bentuk induksi yang menampung kebutuhan tersebut tanpa menambah kerumitan yang tidak diperlukan.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pernyataan $3\mid(n^3-n)$ alami dibuktikan dengan induksi biasa karena perubahan satu langkah dapat dihitung langsung. Untuk $n=5$, nilainya $5^3-5=125-5=120=3\cdot40$, sehingga habis dibagi $3$.</li><li><strong>Latihan 1:</strong> Tentukan bentuk induksi yang sesuai untuk membuktikan sifat yang bergantung pada dua indeks sebelumnya.</li><li><strong>Latihan 2:</strong> Pilih bentuk induksi untuk sifat objek yang didefinisikan melalui aturan pembentukan pohon.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak menguraikan seluruh kesetaraan formal antara skema induksi. Untuk induksi kuat, lihat Lehman, Leighton, dan Meyer (2015), §5.2–5.3; untuk induksi matematika, lihat Hammack (2018), Bab 10.</p>
  <h4>Keterkaitan</h4><p>Induksi struktural terkait dengan definisi rekursif pada Lehman, Leighton, dan Meyer (2015), Bab 6, §6.1.</p>
  <h4>Kesalahan umum</h4><p>Jangan menganggap induksi kuat selalu lebih baik. Bentuk yang paling alami ialah bentuk yang mengikuti kebutuhan bukti secara langsung.</p>
  </details>
  <details>
  <summary><h3>E. Sintesis alur: definisi -&gt; dugaan -&gt; verifikasi induktif</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merangkum alur kerja dari membaca definisi rekursif hingga memverifikasi rumus yang diduga. Penekanan diberikan pada pemeriksaan kasus dasar dan kesesuaian langkah induksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan definisi rekursif sebagai titik awal untuk merumuskan dan membuktikan dugaan.</p>
  <h4>Poin bahasan</h4><ul><li>Hitung beberapa nilai awal dengan cermat.</li><li>Rumuskan dugaan yang sesuai dengan pola nilai.</li><li>Verifikasi dugaan memakai bentuk induksi yang memenuhi aturan rekursif.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Misalkan $b_0=1$ dan $b_n=2b_{n-1}+1$ untuk $n\geq1$. Nilai-nilai awal dapat dipakai untuk menyusun dugaan, tetapi pembuktian umum tetap memerlukan induksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari definisi, hitung kasus awal, duga bentuk eksplisit, lalu buktikan kasus dasar dan langkah induksi. Substitusi ke relasi rekursif menjadi penghubung utama dalam verifikasi.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Dari definisi diperoleh $b_1=3$, $b_2=7$, $b_3=15$, dan $b_4=31$. Dugaan $b_n=2^{n+1}-1$ sesuai untuk $n=0$. Jika berlaku pada $n-1$, maka $b_n=2(2^n-1)+1=2^{n+1}-1$; khususnya $b_4=31$.</li><li><strong>Latihan 1:</strong> Hitung $b_5$ menggunakan relasi rekursif, lalu periksa hasilnya dengan rumus dugaan.</li><li><strong>Latihan 2:</strong> Jelaskan fungsi kasus dasar dalam membuktikan dugaan tersebut.</li></ul>
  <h4>Batas Cakupan</h4><p>Alur ini berfokus pada pembuktian sifat barisan, bukan penerapan rekursi dalam perangkat lunak. Rujukan terkait meliputi Lehman, Leighton, dan Meyer (2015), §6.3.</p>
  <h4>Keterkaitan</h4><p>Urutan dugaan dan verifikasi selaras dengan pembahasan induksi dalam Hammack (2018), Bab 10, serta Levin (2021), bagian *Induction*.</p>
  <h4>Kesalahan umum</h4><p>Beberapa nilai awal yang cocok belum membuktikan rumus untuk semua indeks. Verifikasi harus mencakup kasus dasar dan langkah induksi yang sah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Kesalahan umum induksi kuat</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kekeliruan dalam merumuskan basis, hipotesis, domain, dan transisi pada induksi kuat. Pembahasan dibatasi pada audit bukti diskret, bukan pengantar induksi dasar atau pemrograman rekursif tingkat lanjut.</p>
  <details>
  <summary><h3>A. Langkah dasar kurang: lubang induksi pada k+1 = 2 atau 3</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan mengapa basis induksi harus mencakup semua nilai awal yang diperlukan oleh transisi. Contoh berfokus pada celah ketika langkah hanya dimulai dari nilai yang terlalu besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali nilai awal yang tidak dijangkau oleh langkah induksi kuat dan memperbaiki basisnya.</p>
  <h4>Poin bahasan</h4><ul><li>Hipotesis kuat mencakup nilai dari basis sampai indeks sebelum indeks sasaran.</li><li>Langkah yang dimulai pada $k=2$ pertama kali menyimpulkan pernyataan untuk $n=3$.</li><li>Basis harus mengisi seluruh celah sebelum transisi berlaku.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk membuktikan $P(n)$ bagi $n\geq n_0$, bentuk induksi kuat mengandaikan $P(j)$ untuk setiap $n_0\leq j\leq k$, lalu menyimpulkan $P(k+1)$. Jika langkah hanya berlaku untuk $k\geq 2$, langkah itu tidak membuktikan kasus $P(2)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan dahulu indeks pertama yang dapat dihasilkan oleh langkah. Buktikan secara langsung semua kasus dari $n_0$ sampai satu kurang dari indeks tersebut, lalu jalankan transisi dan pastikan setiap rujukan memenuhi hipotesis.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk $P(n): n\leq 2n$, basis $P(1)$ benar karena $1\leq2$. Aturan yang hanya membolehkan penyimpulan dari $k\geq2$ baru menghasilkan $P(3)$, sehingga $P(2)$ tetap belum terbukti. Tambahkan basis $P(2)$, yakni $2\leq4$.</li><li><strong>Latihan 1:</strong> Jika transisi berlaku untuk $k\geq3$, tentukan semua basis minimum saat mulai dari $n_0=1$.</li><li><strong>Latihan 2:</strong> Periksa apakah basis $P(1)$ cukup jika transisi hanya berlaku untuk $k\geq2$.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini mengaudit kelengkapan basis, bukan membahas semua variasi induksi dasar yang menjadi materi Buku 18.</p>
  <h4>Keterkaitan</h4><p>Lehman, Leighton, dan Meyer (2015), *Mathematics for Computer Science*, §5.2–5.3, membahas induksi kuat dan pemilihan basis; Hammack (2018), *Book of Proof*, edisi ketiga, Bab 10, membahas induksi matematis.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kata “kuat” dapat menggantikan basis yang hilang. Hipotesis kuat hanya menyediakan pernyataan yang telah diasumsikan benar, bukan mengisi kasus yang belum dibuktikan.</p>
  </details>
  <details>
  <summary><h3>B. Asumsi induksi terlalu lemah atau tercampur dengan klaim yang hendak dibuktikan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan hipotesis yang cukup kuat dari klaim yang berputar-putar. Contoh menunjukkan bahwa pembesaran klaim dapat membuat transisi sederhana, asalkan klaim tambahan benar-benar dibuktikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun hipotesis induksi yang menyediakan informasi memadai tanpa mengasumsikan kesimpulan pada indeks yang sedang dibuktikan.</p>
  <h4>Poin bahasan</h4><ul><li>Hipotesis harus ditulis pada indeks yang lebih kecil daripada sasaran.</li><li>Klaim tambahan boleh dipakai jika ikut dibuktikan.</li><li>Asumsi yang memuat kesimpulan sasaran membuat argumen melingkar.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Dalam langkah induksi kuat untuk sasaran $P(k+1)$, asumsi yang sah berbentuk $P(j)$ bagi indeks terdahulu yang tercakup, bukan $P(k+1)$ itu sendiri. Penguatan klaim mengganti $P(n)$ dengan pernyataan lebih kuat $Q(n)$ yang mengimplikasikan $P(n)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis secara eksplisit rentang indeks yang diasumsikan. Jika transisi membutuhkan fakta tambahan, rumuskan $Q(n)$, buktikan seluruh basis $Q$, lalu turunkan $Q(k+1)$ dari asumsi $Q(j)$ yang sah.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Klaim $P(n): \sum_{i=1}^{n}\frac{1}{i^2}&lt;2$ ($n\geq1$) sulit langsung diteruskan, sehingga diperkuat menjadi $Q(n): \sum_{i=1}^{n}\frac{1}{i^2}\leq2-\frac{1}{n}$. Basis $n=1$ memberi $1\leq2-1=1$ (benar). Jika $Q(k)$ benar, maka untuk $k+1$: $\sum_{i=1}^{k+1}\frac{1}{i^2}\leq2-\frac{1}{k}+\frac{1}{(k+1)^2}&lt;2-\frac{1}{k}+\frac{1}{k(k+1)}=2-\frac{1}{k+1}$, yang mengimplikasikan $Q(k+1)$ sekaligus $P(k+1)$.</li><li><strong>Latihan 1:</strong> Nyatakan asumsi yang sah untuk membuktikan $P(k+1)$ dengan induksi kuat.</li><li><strong>Latihan 2:</strong> Jelaskan mengapa mengasumsikan $P(k+1)$ tidak membuktikan $P(k+1)$.</li></ul>
  <h4>Batas Cakupan</h4><p>Penguatan klaim dibahas sebatas teknik pembuktian induktif; tidak mencakup strategi pembuktian umum di luar induksi.</p>
  <h4>Keterkaitan</h4><p>Lehman, Leighton, dan Meyer (2015), §5.2–5.3, menguraikan hipotesis induksi kuat. Hammack (2018), Bab 10, memberi kerangka induksi matematis yang relevan untuk memeriksa ketergantungan asumsi.</p>
  <h4>Kesalahan umum</h4><p>Menyebut suatu pernyataan sebagai “hipotesis induksi” tanpa memeriksa indeksnya. Asumsi yang mencakup sasaran atau lebih besar daripada sasaran tidak dapat dipakai sebagai bukti langkah tersebut.</p>
  </details>
  <details>
  <summary><h3>C. Kasus semua kuda berwarna sama: celah pemisahan himpunan saat transisi n=1 ke n=2</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengaudit argumen klasik tentang kesamaan warna dalam kelompok kuda. Fokusnya adalah irisan dua himpunan yang tidak kosong untuk kelompok berukuran setidaknya dua, tetapi kosong pada transisi pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan tepatnya kegagalan langkah induksi yang tampak meyakinkan pada argumen semua kuda berwarna sama.</p>
  <h4>Poin bahasan</h4><ul><li>Pisahkan kelompok berukuran $n+1$ menjadi dua kelompok berukuran $n$.</li><li>Kesamaan warna dapat diteruskan hanya jika kedua kelompok beririsan.</li><li>Pada $n=1$, irisan yang diperlukan tidak berisi kuda.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk kelompok $H$ berukuran $n+1$, pilih dua kuda berbeda $a$ dan $b$. Kelompok $H\setminus\{a\}$ dan $H\setminus\{b\}$ masing-masing berukuran $n$, sedangkan irisan keduanya berukuran $n-1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Induksi memerlukan basis yang benar dan transisi yang berlaku pada setiap ukuran yang dituju. Jika transisi bergantung pada irisan tak kosong, syaratnya ialah $n-1\geq1$, atau $n\geq2$; karena itu, transisi tersebut tidak menjangkau kelompok berukuran dua dari basis satu.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Ambil $H=\{a,b\}$, sehingga $n=1$. Dua kelompok yang dibentuk ialah $\{b\}$ dan $\{a\}$; irisan keduanya $\varnothing$ berukuran $0$. Maka kesamaan warna di dalam masing-masing kelompok tunggal tidak membandingkan warna $a$ dengan warna $b$.</li><li><strong>Latihan 1:</strong> Hitung ukuran irisan dua kelompok hasil penghapusan untuk $|H|=5$.</li><li><strong>Latihan 2:</strong> Tunjukkan mengapa irisan tak kosong ketika $|H|=3$.</li></ul>
  <h4>Batas Cakupan</h4><p>Analisis ini membahas satu cacat logis pada argumen tersebut, bukan teori pewarnaan atau prinsip ekstremal.</p>
  <h4>Keterkaitan</h4><p>Hammack (2018), *Book of Proof*, edisi ketiga, Bab 10, membahas penalaran induktif. Lehman, Leighton, dan Meyer (2015), §5.2–5.3, memberi kerangka untuk memeriksa transisi induksi kuat.</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua kelompok berukuran $n$ selalu beririsan. Ukuran irisan pada konstruksi ini bergantung pada $n$ dan menjadi nol tepat pada langkah bermasalah.</p>
  </details>
  <details>
  <summary><h3>D. Pembuktian rekursif yang memakai nilai di luar domain definisi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa apakah setiap pemanggilan rekursif merujuk pada nilai yang memang didefinisikan. Perhatian diberikan pada indeks negatif dan indeks di luar domain fungsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan pembuktian definisi rekursif tidak memakai objek yang tidak termasuk domainnya.</p>
  <h4>Poin bahasan</h4><ul><li>Domain fungsi harus dinyatakan sebelum relasi rekursif digunakan.</li><li>Setiap argumen rekursif harus berada dalam domain dan bergerak menuju basis.</li><li>Kasus batas perlu diperiksa secara langsung.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Misalkan $f:\mathbb{N}_0\to\mathbb{N}_0$ didefinisikan oleh $f(0)=1$ dan $f(n)=f(n-1)+n$ untuk $n\geq1$. Nilai $f(t)$ hanya dapat dipakai jika $t\in\mathbb{N}_0$ dan definisinya telah menjangkau $t$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa domain fungsi, syarat indeks pada setiap aturan, dan penurunan indeks menuju basis. Untuk membuktikan rumus eksplisit, gunakan basis $n=0$, lalu substitusikan relasi rekursif hanya pada $n\geq1$.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Definisi di atas memberi $f(1)=f(0)+1=2$, $f(2)=f(1)+2=4$, dan $f(3)=f(2)+3=7$. Jadi rumus $f(n)=1+n(n+1)/2$ memberi $f(3)=1+6=7$. Menggunakan $f(-1)$ untuk menghitung $f(0)$ tidak sah karena $-1\notin\mathbb{N}_0$.</li><li><strong>Latihan 1:</strong> Hitung $f(4)$ dengan relasi rekursif.</li><li><strong>Latihan 2:</strong> Tentukan apakah aturan $g(n)=g(n-2)+1$ untuk $n\geq1$ sudah mendefinisikan $g(1)$ dari basis $g(0)$.</li></ul>
  <h4>Batas Cakupan</h4><p>Fokusnya validitas domain pada definisi rekursif elementer, bukan perancangan algoritma rekursif tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Lehman, Leighton, dan Meyer (2015), Bab 6, §6.1 tentang definisi rekursif dan induksi struktural serta §6.3 tentang fungsi rekursif pada bilangan bulat nonnegatif, membahas dasar yang relevan. Levin (2021), *Discrete Mathematics: An Open Introduction*, edisi ketiga, bagian *Induction* dan *Solving Recurrence Relations*, terkait dengan pembuktian dan relasi rekursif.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan aturan rekursif pada indeks yang tidak memenuhi syaratnya, atau menganggap basis menjangkau indeks di luar domain. Kedua kekeliruan itu membuat suatu nilai tidak terdefinisi.</p>
  </details>
  <details>
  <summary><h3>E. Latihan audit bukti cacat pada klaim palsu 2^n = 2 untuk semua n</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini melatih pemeriksaan klaim universal yang jelas salah melalui nilai konkret dan struktur induksi. Klaim digunakan sebagai latihan audit, bukan sebagai teorema yang harus dibuktikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan pemeriksaan kasus dan analisis langkah induksi untuk menemukan cacat dalam bukti klaim palsu.</p>
  <h4>Poin bahasan</h4><ul><li>Klaim “untuk semua $n$” gugur oleh satu contoh penyangkal.</li><li>Basis yang benar tidak menjamin transisi yang benar.</li><li>Operasi pada kedua ruas harus mempertahankan kesetaraan secara sah.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Misalkan $P(n)$ menyatakan $2^n=2$ untuk $n\geq1$. Pernyataan universal tersebut berarti setiap bilangan bulat dalam domain memenuhi persamaan. Untuk membantahnya, cukup tunjukkan satu indeks dengan ruas kiri dan kanan berbeda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji nilai awal, hitung satu nilai berikutnya, lalu periksa langkah induksi dengan menuliskan asumsi dan kesimpulan secara terpisah. Jangan menerima manipulasi aljabar tanpa memastikan operasi yang dilakukan pada kedua ruas mempertahankan kesetaraan.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk $n=2$, diperoleh $2^2=4$, sedangkan ruas kanan tetap $2$. Karena $4\neq2$, klaim itu salah. Bahkan $n=1$ memberi basis benar, tetapi tidak menyelamatkan klaim universal.</li><li><strong>Latihan 1:</strong> Periksa nilai kedua ruas pada $n=3$.</li><li><strong>Latihan 2:</strong> Jelaskan mengapa verifikasi satu basis tidak membuktikan seluruh nilai $n$.</li></ul>
  <h4>Batas Cakupan</h4><p>Latihan ini membahas audit logika dan aritmetika dasar, bukan teknik menyelesaikan persamaan eksponensial.</p>
  <h4>Keterkaitan</h4><p>Hammack (2018), *Book of Proof*, edisi ketiga, Bab 10, menyediakan konteks induksi matematis untuk memeriksa basis dan langkah. Lehman, Leighton, dan Meyer (2015), §5.2–5.3, membahas struktur induksi kuat.</p>
  <h4>Kesalahan umum</h4><p>Menganggap bentuk aljabar yang tampak konsisten sebagai bukti. Pada klaim universal, satu perhitungan yang bertentangan sudah cukup untuk menolaknya.</p>
  </details>
  <details>
  <summary><h3>F. Daftar periksa pra-publikasi untuk setiap bukti induksi kuat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyatukan pemeriksaan praktis sebelum bukti induksi kuat diterbitkan. Daftar periksa mencakup domain, basis, hipotesis, transisi, dan ketepatan contoh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan prosedur audit ringkas untuk menilai apakah setiap bagian bukti lengkap dan dapat diverifikasi.</p>
  <h4>Poin bahasan</h4><ul><li>Tetapkan domain dan kasus awal secara eksplisit.</li><li>Pastikan asumsi mencakup semua indeks yang dipakai dalam transisi.</li><li>Periksa hitungan, notasi, dan batas klaim sebelum publikasi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Bukti induksi kuat untuk $P(n)$ pada $n\geq n_0$ memerlukan basis yang cukup, lalu untuk setiap $k\geq n_0$ menggunakan semua pernyataan $P(j)$ dengan $n_0\leq j\leq k$ untuk membuktikan $P(k+1)$. Setiap rujukan di dalam langkah harus termasuk rentang tersebut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit berurutan: nyatakan domain; buktikan basis; tulis hipotesis dengan rentang indeks; identifikasi setiap indeks yang dipakai; tunjukkan transisi; simpulkan kuantor yang tepat. Hitung ulang contoh numerik dan pastikan tidak ada nilai di luar domain.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk $n\geq1$, klaim $1^2+2^2+\cdots+n^2=n(n+1)(2n+1)/6$ memiliki basis $n=1$: kedua ruas bernilai $1$. Pada transisi, jumlah hingga $k+1$ ialah $k(k+1)(2k+1)/6+(k+1)^2=(k+1)(k+2)(2k+3)/6$, sesuai rumus untuk $k+1$.</li><li><strong>Latihan 1:</strong> Audit apakah basis $n=1$ memadai jika transisi baru berlaku untuk $k\geq2$.</li><li><strong>Latihan 2:</strong> Periksa setiap indeks yang dipakai dalam langkah induksi suatu bukti pilihan.</li></ul>
  <h4>Batas Cakupan</h4><p>Daftar ini untuk induksi kuat dan contoh elementer; induksi dasar diperdalam dalam Buku 18, sedangkan struktur formula proposisi termasuk Buku 07.</p>
  <h4>Keterkaitan</h4><p>Lehman, Leighton, dan Meyer (2015), Bab 2 tentang *Well Ordering Principle*, §5.2–5.3, serta Bab 6 §6.1 dan §6.3, menyediakan rujukan untuk prinsip keterurutan, induksi kuat, dan definisi rekursif. Levin (2021), edisi ketiga, bagian *Induction* dan *Solving Recurrence Relations*, juga relevan.</p>
  <h4>Kesalahan umum</h4><p>Menerbitkan bukti setelah hanya memeriksa ide utama. Ketidakjelasan domain, basis yang kurang, atau indeks yang tidak sah tetap merupakan cacat walaupun kesimpulan yang dimaksud benar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan induksi kuat</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih penggunaan induksi kuat ketika suatu langkah bergantung pada beberapa kasus sebelumnya atau pada struktur yang lebih kecil. Pembahasan dibatasi pada latihan pembuktian dan pemilihan ukuran induksi, bukan induksi dasar secara menyeluruh, struktur formula proposisi, ataupun pemrograman rekursif tingkat lanjut.</p>
  <details>
  <summary><h3>A. Latihan bilangan dan keterbagian</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggunakan induksi kuat untuk menelaah pemisahan faktor dua dan faktor ganjil. Fokusnya adalah keberadaan dan keunikan bentuk tersebut, bukan teori faktorisasi prima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bahwa setiap bilangan bulat positif dapat ditulis secara unik sebagai $n=2^a b$, dengan $a\geq 0$ dan $b$ ganjil.</p>
  <h4>Poin bahasan</h4><ul><li>Membagi berulang kali dengan dua selama hasilnya genap.</li><li>Menggunakan bilangan yang lebih kecil sebagai kasus sebelumnya.</li><li>Membedakan keberadaan dari keunikan representasi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Bilangan ganjil adalah bilangan bulat yang tidak habis dibagi dua. Untuk $n\geq 1$, $a$ menyatakan banyaknya pembagian berturut-turut dengan dua sebelum diperoleh bilangan ganjil $b$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Basis $n=1$ berlaku dengan $a=0$ dan $b=1$. Jika $n$ ganjil, ambil $a=0,b=n$. Jika $n$ genap, tulis $n=2m$ dengan $m<n$, lalu terapkan hipotesis induksi kuat pada $m$. Keunikan mengikuti dari faktor dua terbesar yang membagi $n$.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> $360=2\cdot180=2^2\cdot90=2^3\cdot45$, sehingga $a=3$ dan $b=45$.</li><li><strong>Latihan 1:</strong> Tentukan $a$ dan $b$ untuk $n=840$.</li><li><strong>Latihan 2:</strong> Buktikan bahwa jika $n=2^a b=2^c d$ dan $b,d$ ganjil, maka $a=c$ dan $b=d$.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas algoritma faktorisasi atau faktorisasi prima.</p>
  <h4>Keterkaitan</h4><p>Lehman, Leighton, dan Meyer (2015), Bab 2 tentang prinsip urutan baik serta §5.2–5.3, memberi landasan induksi kuat. Hammack (2018), Bab 10, membahas induksi matematis.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyatakan keunikan hanya berdasarkan proses pembagian; jelaskan mengapa pangkat terbesar dua yang membagi $n$ menentukan $a$.</p>
  </details>
  <details>
  <summary><h3>B. Latihan barisan rekursif</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membuktikan batas atas bagi barisan yang setiap sukunya bergantung pada tiga suku sebelumnya. Induksi kuat diperlukan karena hipotesis mencakup beberapa indeks terdahulu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa barisan rekursif tertentu tidak tumbuh lebih cepat daripada batas eksponensial yang dipilih.</p>
  <h4>Poin bahasan</h4><ul><li>Menetapkan kasus awal yang cukup.</li><li>Menerapkan hipotesis pada tiga indeks sebelumnya.</li><li>Membandingkan jumlah batas dengan batas yang dituju.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Misalkan $a_0=1$, $a_1=1$, $a_2=2$, dan $a_n=a_{n-1}+a_{n-2}+a_{n-3}$ untuk $n\geq3$. Suku-suku barisan ini tidak negatif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Buktikan $a_n\leq2^n$. Ketiga kasus awal memenuhi klaim. Untuk $n\geq3$, andaikan klaim benar bagi semua indeks dari $0$ sampai $n-1$. Maka $a_n\leq2^{n-1}+2^{n-2}+2^{n-3}=\frac{7}{8}2^n\leq2^n$.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> $a_3=2+1+1=4$, $a_4=4+2+1=7$, dan $a_5=7+4+2=13$, sehingga $a_5\leq2^5=32$.</li><li><strong>Latihan 1:</strong> Hitung $a_6$ dan verifikasi batas $a_6\leq2^6$.</li><li><strong>Latihan 2:</strong> Buktikan bahwa $a_n\leq2^n$ tetap berlaku jika $a_2$ diganti dengan $1$, sementara dua nilai awal lainnya tetap.</li></ul>
  <h4>Batas Cakupan</h4><p>Yang dibuktikan hanya batas atas, bukan rumus tertutup atau laju pertumbuhan asimtotik.</p>
  <h4>Keterkaitan</h4><p>Lehman, Leighton, dan Meyer (2015), Bab 6 §6.3, membahas fungsi rekursif pada bilangan bulat taknegatif. Levin (2021), edisi ketiga, bagian *Solving Recurrence Relations*, terkait dengan analisis barisan rekursif.</p>
  <h4>Kesalahan umum</h4><p>Jangan memakai hipotesis hanya untuk $a_{n-1}$; langkah rekursif juga memerlukan batas bagi $a_{n-2}$ dan $a_{n-3}$.</p>
  </details>
  <details>
  <summary><h3>C. Latihan geometri diskret: triangulasi poligon konveks bersisi n</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggunakan pemecahan poligon menjadi dua poligon yang lebih kecil untuk membuktikan jumlah segitiga dalam triangulasi. Argumen berlaku bagi poligon konveks dengan triangulasi melalui diagonal yang tidak berpotongan di bagian dalam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa setiap triangulasi poligon konveks bersisi $n\geq3$ terdiri atas $n-2$ segitiga.</p>
  <h4>Poin bahasan</h4><ul><li>Memilih sebuah diagonal yang membagi poligon.</li><li>Menghitung sisi pada kedua poligon hasil pembagian.</li><li>Menggabungkan hitungan segitiga dengan hipotesis induksi kuat.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Triangulasi adalah pembagian poligon menjadi segitiga oleh diagonal-diagonal interior yang tidak saling berpotongan. Misalkan $T(n)$ menyatakan banyaknya segitiga dalam triangulasi poligon konveks bersisi $n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $n=3$, berlaku $T(3)=1=3-2$. Jika suatu diagonal membagi poligon menjadi poligon bersisi $r$ dan $s$, maka $r,s\geq3$, $r,s<n$, dan $r+s=n+2$. Dengan induksi kuat, $T(n)=(r-2)+(s-2)=n-2$.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Heptagon dapat dibagi oleh sebuah diagonal menjadi segiempat dan pentagon. Jumlah segitiganya $(4-2)+(5-2)=2+3=5=7-2$.</li><li><strong>Latihan 1:</strong> Gunakan pemisahan menjadi segitiga dan segienam untuk menghitung jumlah segitiga pada oktagon.</li><li><strong>Latihan 2:</strong> Jelaskan mengapa kedua poligon hasil pemisahan memiliki jumlah sisi kurang dari $n$.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membuktikan keberadaan triangulasi atau membahas poligon tak konveks.</p>
  <h4>Keterkaitan</h4><p>Induksi kuat bekerja karena ukuran submasalah, yaitu jumlah sisi, berkurang. Lehman, Leighton, dan Meyer (2015), §5.2–5.3, membahas penggunaan hipotesis untuk seluruh kasus yang lebih kecil.</p>
  <h4>Kesalahan umum</h4><p>Jangan menganggap kedua poligon hasil pembagian memiliki jumlah sisi yang jumlahnya $n$; diagonal menjadi sisi pada keduanya, sehingga $r+s=n+2$.</p>
  </details>
  <details>
  <summary><h3>D. Pembahasan sistematis strategi pemilihan ukuran induksi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan ukuran induksi yang mungkin dipakai untuk membuktikan pernyataan rekursif. Ukuran yang baik harus selalu berkurang pada setiap pemanggilan atau submasalah yang digunakan dalam langkah pembuktian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih parameter induksi yang membuat semua kasus yang dirujuk dalam langkah induksi lebih kecil daripada kasus yang sedang dibuktikan.</p>
  <h4>Poin bahasan</h4><ul><li>Menentukan besaran yang berubah pada langkah rekursif.</li><li>Memeriksa setiap argumen yang muncul dalam definisi.</li><li>Memastikan ukuran merupakan bilangan bulat taknegatif dan berkurang ketat.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Ukuran induksi adalah parameter bilangan bulat yang mengurutkan kasus. Untuk fungsi rekursif pada bilangan bulat positif, pilihan alami sering kali adalah masukan $n$, asalkan semua masukan rekursif lebih kecil dari $n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftarkan seluruh ketergantungan rekursif, usulkan ukuran, lalu verifikasi bahwa ukuran setiap ketergantungan kurang dari ukuran kasus saat ini. Jika klaim melibatkan beberapa masukan, ukuran dapat berupa jumlah masukan atau parameter lain yang terbukti berkurang.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Definisikan $f(1)=0$ dan $f(n)=f(\lfloor n/2\rfloor)+1$ untuk $n\geq2$. Dengan ukuran $n$, diperoleh $f(8)=f(4)+1=f(2)+2=f(1)+3=3$, sebab setiap argumen rekursif lebih kecil.</li><li><strong>Latihan 1:</strong> Untuk $n=10$, tuliskan rantai argumen rekursif sampai mencapai $1$.</li><li><strong>Latihan 2:</strong> Tentukan apakah ukuran $n$ memadai jika definisi melibatkan $f(n-1)$ dan $f(n-2)$.</li></ul>
  <h4>Batas Cakupan</h4><p>Contoh hanya memperkenalkan pemilihan ukuran untuk pembuktian; analisis efisiensi program berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Lehman, Leighton, dan Meyer (2015), Bab 6 §6.1 dan §6.3, membahas definisi rekursif serta fungsi rekursif. Levin (2021), edisi ketiga, bagian *Induction*, terkait dengan penataan kasus pembuktian.</p>
  <h4>Kesalahan umum</h4><p>Jangan memilih ukuran berdasarkan kemudahan notasi saja; ukuran harus benar-benar berkurang pada setiap kasus yang dipakai.</p>
  </details>
  <details>
  <summary><h3>E. Latihan mandiri: menulis ulang bukti cacat menjadi sah</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini melatih pemeriksaan basis, cakupan hipotesis, dan langkah induksi pada klaim tentang representasi bilangan. Perbaikan harus menutup celah logis, bukan sekadar menambahkan pernyataan bahwa langkahnya serupa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun bukti induksi kuat yang membuktikan bahwa setiap bilangan bulat $n\geq12$ dapat ditulis sebagai $4x+5y$ untuk bilangan bulat taknegatif $x,y$.</p>
  <h4>Poin bahasan</h4><ul><li>Menyediakan beberapa kasus awal berurutan.</li><li>Mengurangi indeks sebesar empat pada langkah induksi.</li><li>Menunjukkan bahwa koefisien hasil representasi tetap taknegatif.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pernyataan $P(n)$ berarti terdapat $x,y\geq0$ sehingga $n=4x+5y$. Bukti cacat yang perlu diperbaiki adalah: “Andaikan $P(n)$ benar; maka $P(n+1)$ benar dengan menambahkan satu,” tanpa menjelaskan bilangan apa yang ditambahkan atau apakah hasilnya kelipatan empat atau lima.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kasus $12,13,14,15$, lalu andaikan $P(k)$ benar untuk semua $12\leq k\leq n$. Untuk $n\geq15$, bilangan $n+1-4=n-3$ memenuhi $12\leq n-3\leq n$, sehingga hipotesis memberi representasi bagi $n-3$. Tambahkan satu kelompok $4$.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> $23=15+8=3\cdot5+2\cdot4$, sehingga $x=2$ dan $y=3$.</li><li><strong>Latihan 1:</strong> Tulis representasi $26$ dalam bentuk $4x+5y$ dengan $x,y\geq0$.</li><li><strong>Latihan 2:</strong> Identifikasi celah pada bukti cacat dan tulis ulang bukti lengkap, termasuk keempat kasus awal.</li></ul>
  <h4>Batas Cakupan</h4><p>Latihan ini tidak membahas representasi dengan himpunan penyebut lain atau bilangan bulat negatif.</p>
  <h4>Keterkaitan</h4><p>Hammack (2018), edisi ketiga, Bab 10, membahas induksi matematis. Lehman, Leighton, dan Meyer (2015), §5.2–5.3, menjelaskan penggunaan induksi kuat; Levin (2021), edisi ketiga, bagian *Induction*, memberi konteks pembuktian induktif.</p>
  <h4>Kesalahan umum</h4><p>Jangan memulai langkah induksi sebelum seluruh kasus awal yang diperlukan tersedia. Pastikan pula indeks yang dirujuk, $n-3$, berada dalam rentang hipotesis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Latihan definisi rekursif</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih penerapan dan pemeriksaan definisi rekursif pada bilangan, string, pohon, dan spesifikasi sederhana. Pembahasan berfokus pada latihan terarah, bukan pengembangan teori induksi dasar atau pemrograman rekursif tingkat lanjut.</p>
  <details>
  <summary><h3>A. Latihan fungsi aritmetika rekursif (GCD Euclid versi pengurangan dan modulo)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan dua definisi rekursif untuk mencari faktor persekutuan terbesar. Perhatian diberikan pada keadaan dasar dan perubahan argumen pada setiap langkah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa dapat menelusuri algoritme Euclid versi pengurangan dan modulo serta menjelaskan mengapa keduanya mempertahankan faktor persekutuan terbesar.</p>
  <h4>Poin bahasan</h4><ul><li>Keadaan dasar ketika kedua bilangan sama.</li><li>Pengurangan bilangan yang lebih kecil dari bilangan yang lebih besar.</li><li>Pembagian dengan sisa pada definisi modulo.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk bilangan bulat positif, tetapkan $G(a,a)=a$. Jika $a&gt;b$, definisikan $G(a,b)=G(a-b,b)$; jika $b&gt;a$, definisikan $G(a,b)=G(a,b-a)$. Versi modulo menetapkan $M(a,0)=a$ dan, untuk $b&gt;0$, $M(a,b)=M(b,a\bmod b)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Versi pengurangan mengurangi argumen yang lebih besar sampai keduanya sama. Versi modulo mengganti pasangan dengan pembagi dan sisa. Kesamaan himpunan faktor persekutuan sebelum dan sesudah tiap langkah memastikan nilai akhirnya tetap merupakan GCD.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> $G(48,18)=G(30,18)=G(12,18)=G(12,6)=G(6,6)=6$. Dengan modulo, $M(48,18)=M(18,12)=M(12,6)=M(6,0)=6$.</li><li><strong>Latihan 1:</strong> Hitung $G(35,15)$ dengan pengurangan berulang dan catat semua pasangan.</li><li><strong>Latihan 2:</strong> Hitung $M(91,28)$ dengan menunjukkan hasil bagi dan sisa pada setiap langkah.</li></ul>
  <h4>Batas Cakupan</h4><p>Latihan ini membahas bilangan bulat positif dan bukan analisis kompleksitas menyeluruh atau implementasi perangkat lunak.</p>
  <h4>Keterkaitan</h4><p>Definisi rekursif dan fungsi rekursif pada bilangan taknegatif dibahas dalam Lehman, Leighton, dan Meyer (2015), Bab 6, §6.1 dan §6.3. Prinsip induksi terkait dirangkum dalam Hammack (2018), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah menukar urutan argumen tanpa menyatakan alasannya, berhenti sebelum sisa menjadi nol, atau menganggap hasil bagi sebagai sisa.</p>
  </details>
  <details>
  <summary><h3>B. Latihan himpunan string (palindrom biner dan kelipatan 3 di biner)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggunakan aturan rekursif untuk mengenali dua jenis string biner. Latihan membedakan konstruksi string palindrom dari penghitungan nilai posisi digit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa dapat menyusun dan menguji aturan rekursif untuk string, serta menelusuri perubahan nilai biner ketika digit ditambahkan.</p>
  <h4>Poin bahasan</h4><ul><li>Aturan dasar dan aturan pembentukan palindrom.</li><li>Konvensi representasi biner tanpa nol di depan.</li><li>Perubahan nilai saat digit ditambahkan di sebelah kanan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Palindrom biner dapat dibentuk dari $\epsilon$, $0$, dan $1$ dengan aturan: jika $w$ palindrom, maka $0w0$ dan $1w1$ palindrom. Untuk string digit $w$ dengan nilai $v(w)$, berlaku $v(\epsilon)=0$ dan $v(wb)=2v(w)+b$, dengan $b\in\{0,1\}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menguji palindrom, periksa apakah string dapat dikupas dari pasangan digit luar yang sama hingga mencapai string dasar. Untuk kelipatan tiga, hitung nilai secara bertahap memakai aturan $2v+b$, lalu periksa apakah sisanya saat dibagi tiga adalah nol.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> String $10101$ adalah palindrom karena digit luarnya sama dan bagian tengah $010$ juga palindrom. Nilainya dihitung sebagai $1,2,5,10,21$ melalui pembaruan berurutan; jadi $10101_2=21$, yang habis dibagi $3$.</li><li><strong>Latihan 1:</strong> Tentukan apakah $11011$ palindrom dengan menunjukkan pengupasan pasangan digit.</li><li><strong>Latihan 2:</strong> Uji apakah $10010_2$ merupakan kelipatan $3$ dengan aturan nilai rekursif.</li></ul>
  <h4>Batas Cakupan</h4><p>String dibatasi pada alfabet biner. Pembahasan tidak mencakup struktur formula proposisi, yang termasuk lingkup Buku 07.</p>
  <h4>Keterkaitan</h4><p>Lehman, Leighton, dan Meyer (2015), Bab 6, §6.1, membahas definisi rekursif dan induksi struktural. Levin (2021), edisi ketiga, bagian *Induction*, memberi konteks untuk pembuktian sifat objek yang dibangun bertahap.</p>
  <h4>Kesalahan umum</h4><p>Jangan menganggap setiap string yang berakhir dengan digit tertentu sebagai kelipatan tiga. Perhatikan pula bahwa aturan palindrom harus mempertahankan digit luar yang sama.</p>
  </details>
  <details>
  <summary><h3>C. Latihan pohon dan ekspresi (menghitung jumlah daun dan operator)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini melatih penghitungan pada pohon biner dan ekspresi aritmetika yang dibentuk secara rekursif. Setiap aturan menghitung objek berdasarkan komponen langsungnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa dapat mendefinisikan jumlah daun pohon dan jumlah operator ekspresi, lalu menghitungnya secara sistematis dari struktur objek.</p>
  <h4>Poin bahasan</h4><ul><li>Kasus dasar untuk daun dan operand.</li><li>Penggabungan nilai dua anak pada simpul internal.</li><li>Perbedaan jumlah simpul, daun, dan operator.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk pohon biner penuh, definisikan $L(T)=1$ jika $T$ hanya terdiri atas satu daun, dan $L(T)=L(T_1)+L(T_2)$ jika akarnya memiliki anak $T_1,T_2$. Untuk ekspresi biner, definisikan $O(x)=0$ bagi operand $x$, dan $O((E_1\circ E_2))=1+O(E_1)+O(E_2)$ bagi operator biner $\circ$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari subobjek terkecil. Pada setiap simpul internal, jumlahkan hasil untuk kedua anak; pada ekspresi, tambahkan satu untuk operator yang menggabungkan kedua subekspresi. Perhitungan berakhir ketika seluruh cabang mencapai kasus dasar.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk $((2+5)\times(8-3))$, masing-masing operand memiliki nilai operator nol. Maka $O(2+5)=1$, $O(8-3)=1$, dan jumlah keseluruhan $O=1+1+1=3$.</li><li><strong>Latihan 1:</strong> Hitung jumlah daun pohon yang akarnya memiliki satu daun kiri dan anak kanan bercabang menjadi dua daun.</li><li><strong>Latihan 2:</strong> Hitung jumlah operator pada $((a-b)+(c\times d))$ menggunakan definisi rekursif.</li></ul>
  <h4>Batas Cakupan</h4><p>Pohon yang dibahas ialah pohon biner berhingga, dan ekspresi hanya memakai operator biner. Tidak dibahas evaluasi ekspresi atau optimasi pohon.</p>
  <h4>Keterkaitan</h4><p>Lehman, Leighton, dan Meyer (2015), Bab 6, §6.1, membahas definisi rekursif serta induksi struktural yang sesuai untuk pohon dan ekspresi.</p>
  <h4>Kesalahan umum</h4><p>Jangan menghitung operand sebagai operator. Pada pohon, pastikan setiap daun dihitung satu kali dan setiap simpul internal ditangani melalui kedua anaknya.</p>
  </details>
  <details>
  <summary><h3>D. Pembahasan verifikasi keunikan dan terminasi tiap definisi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas cara memastikan aturan rekursif menghasilkan tepat satu nilai dan berhenti untuk setiap masukan yang diizinkan. Argumen yang digunakan bergantung pada ukuran atau struktur objek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa dapat mengidentifikasi kasus dasar, aturan rekursif, ukuran yang menurun, dan alasan bahwa nilai hasil tidak ambigu.</p>
  <h4>Poin bahasan</h4><ul><li>Ukuran masukan sebagai ukuran kemajuan menuju kasus dasar.</li><li>Keberadaan nilai melalui terminasi.</li><li>Keunikan nilai melalui struktur aturan dan induksi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Definisi rekursif menentukan fungsi secara baik jika setiap masukan dalam domain memperoleh tepat satu nilai. Terminasi dapat ditunjukkan dengan ukuran bernilai bulat taknegatif yang turun ketat pada setiap pemanggilan dan tidak dapat turun tanpa batas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk argumen numerik, periksa bahwa setiap langkah menuju nilai lebih kecil hingga kasus dasar. Untuk objek struktural, tunjukkan bahwa rekursi hanya diterapkan pada subobjek yang lebih sederhana. Kemudian buktikan keunikan dengan induksi pada ukuran tersebut: nilai dasar tunggal, lalu aturan menentukan nilai berikutnya dari nilai submasalah yang telah unik.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Definisikan $F(0)=5$ dan $F(n)=F(n-1)+4$ untuk $n&gt;0$. Ukuran $n$ turun satu setiap langkah; $F(3)=F(2)+4=F(1)+8=F(0)+12=17$. Nilainya unik karena tiap langkah hanya menunjuk satu argumen sebelumnya.</li><li><strong>Latihan 1:</strong> Periksa terminasi aturan $H(n)=H(n-2)+1$ untuk $n\geq2$, dengan kasus dasar $H(0)$ dan $H(1)$.</li><li><strong>Latihan 2:</strong> Jelaskan mengapa aturan yang memberi dua nilai berbeda untuk masukan dasar tidak menentukan fungsi unik.</li></ul>
  <h4>Batas Cakupan</h4><p>Pembahasan ini tidak menguraikan pembuktian formal untuk semua jenis struktur data atau analisis efisiensi algoritme.</p>
  <h4>Keterkaitan</h4><p>Lehman, Leighton, dan Meyer (2015), Bab 2, membahas *Well Ordering Principle*, sedangkan §5.2–5.3 membahas induksi kuat. Hammack (2018), Bab 10, dan Levin (2021), bagian *Induction*, memberi landasan pembuktian induktif.</p>
  <h4>Kesalahan umum</h4><p>Menunjukkan bahwa ukuran berkurang saja belum cukup jika tidak ada batas bawah atau aturan dasar yang dapat dicapai. Keberadaan nilai dan keunikannya juga merupakan dua klaim yang perlu dibedakan.</p>
  </details>
  <details>
  <summary><h3>E. Latihan merancang spesifikasi rekursif dari deskripsi verbal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengubah deskripsi verbal menjadi spesifikasi rekursif yang lengkap dan dapat diuji. Fokusnya ialah memilih domain, kasus dasar, dan aturan yang mencerminkan maksud deskripsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa dapat menyusun definisi rekursif dari instruksi verbal, menetapkan domain masukan, dan menguji definisi dengan contoh serta kasus batas.</p>
  <h4>Poin bahasan</h4><ul><li>Menentukan objek dan nilai yang hendak dihitung.</li><li>Menerjemahkan operasi verbal menjadi aturan rekursif.</li><li>Menguji konsistensi kasus dasar dan langkah rekursif.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Misalkan deskripsi menyatakan bahwa biaya membuat menara dari $n$ balok adalah biaya satu balok ditambah biaya menara berukuran $n-1$. Definisikan $C(n)$ sebagai biaya total untuk $n$ balok, dengan domain bilangan bulat taknegatif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika biaya satu balok adalah dua satuan dan menara kosong tidak memerlukan biaya, spesifikasinya ialah $C(0)=0$ dan $C(n)=C(n-1)+2$ untuk $n&gt;0$. Untuk merancang spesifikasi lain, terjemahkan frasa tentang objek terkecil menjadi kasus dasar, lalu nyatakan bagaimana satu objek baru membentuk objek lebih besar.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk empat balok, $C(4)=C(3)+2=C(2)+4=C(1)+6=C(0)+8=8$ satuan biaya.</li><li><strong>Latihan 1:</strong> Rancang definisi rekursif untuk jumlah ubin pada baris yang setiap tahapnya menambahkan tiga ubin, dengan baris kosong bernilai nol.</li><li><strong>Latihan 2:</strong> Terjemahkan deskripsi “jumlah cap pada surat bertambah satu setiap kali satu surat ditambahkan” menjadi definisi rekursif, termasuk domainnya.</li></ul>
  <h4>Batas Cakupan</h4><p>Spesifikasi dibatasi pada contoh elementer dengan satu langkah rekursif. Pemrograman rekursif tingkat lanjut termasuk cabang Ilmu Komputer, bukan cakupan latihan ini.</p>
  <h4>Keterkaitan</h4><p>Levin (2021), edisi ketiga, bagian *Solving Recurrence Relations*, terkait dengan hubungan rekursif. Lehman, Leighton, dan Meyer (2015), Bab 6, §6.3, membahas fungsi rekursif pada bilangan taknegatif.</p>
  <h4>Kesalahan umum</h4><p>Deskripsi verbal yang tidak menyebut nilai awal dapat menghasilkan spesifikasi yang belum lengkap. Pastikan pula bahwa aturan rekursif tidak merujuk pada ukuran yang sama atau lebih besar tanpa alasan terminasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Membandingkan induksi biasa, kuat, dan urutan baik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan struktur logis induksi biasa, induksi kuat, dan prinsip urutan baik sebagai cara membuktikan pernyataan tentang bilangan bulat. Pembahasan berfokus pada pemilihan dan keterbacaan metode, bukan pengembangan materi induksi dasar, struktur formula proposisi, atau pemrograman rekursif tingkat lanjut.</p>
  <details>
  <summary><h3>A. Perbandingan struktur logis $P(k)\Rightarrow P(k+1)$ vs. $(\forall m\leq k,\ P(m))\Rightarrow P(k+1)$</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan perbedaan asumsi yang tersedia pada langkah induksi biasa dan kuat. Keduanya tetap memerlukan kasus dasar yang sesuai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali bentuk implikasi yang harus dibuktikan pada setiap langkah induksi.</p>
  <h4>Poin bahasan</h4><ul><li>Induksi biasa menggunakan satu hipotesis, yaitu $P(k)$.</li><li>Induksi kuat menggunakan seluruh hipotesis sebelumnya, yaitu $P(0),\ldots,P(k)$.</li><li>Kedua metode menyimpulkan pernyataan untuk bilangan berikutnya.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Misalkan $P(n)$ adalah pernyataan untuk $n\geq 0$. Bentuk biasa membuktikan $P(0)$ dan $P(k)\Rightarrow P(k+1)$; bentuk kuat membuktikan $P(0)$ dan $(\forall m\leq k,\ P(m))\Rightarrow P(k+1)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada kedua metode, pastikan kasus dasar mencakup seluruh nilai awal yang diperlukan. Kemudian buktikan implikasi langkah untuk setiap $k$ dalam domain.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk $P(n): 2^n\geq n+1$, kasus dasar memberi $1\geq1$. Jika $2^k\geq k+1$, maka $2^{k+1}\geq2k+2\geq k+2$ untuk $k\geq0$, sehingga induksi biasa berlaku.</li><li><strong>Latihan 1:</strong> Tuliskan hipotesis induksi kuat untuk membuktikan pernyataan tentang setiap bilangan bulat positif.</li><li><strong>Latihan 2:</strong> Jelaskan mengapa satu kasus dasar cukup dalam contoh di atas.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini membandingkan bentuk logis, bukan membuktikan kesetaraan teoretis kedua metode secara umum.</p>
  <h4>Keterkaitan</h4><p>Perumusan ini mengikuti pembahasan induksi kuat dalam Lehman, Leighton, dan Meyer (2015), §5.2–5.3, serta induksi dalam Hammack (2018), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Jangan memakai $P(k)$ saja ketika argumen memerlukan kasus lebih kecil yang berbeda dari $k$.</p>
  </details>
  <details>
  <summary><h3>B. Satu pernyataan dibuktikan dua cara: induksi biasa vs induksi kuat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membuktikan satu identitas dengan dua bentuk induksi. Perbandingan menunjukkan bahwa bukti kuat dapat memuat informasi lebih banyak daripada yang diperlukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mempraktikkan dua pembuktian yang sah untuk pernyataan yang sama.</p>
  <h4>Poin bahasan</h4><ul><li>Menetapkan kasus dasar.</li><li>Menggunakan hipotesis induksi biasa secara langsung.</li><li>Menggunakan hipotesis kuat dengan memilih satu kasus tertentu.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Ambil $P(n): 1+3+\cdots +(2n-1)=n^2$ untuk $n\geq1$. Jumlah tersebut memuat $n$ bilangan ganjil pertama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk induksi biasa, tambahkan suku berikutnya, $2(k+1)-1=2k+1$. Untuk induksi kuat, asumsikan $P(m)$ benar bagi semua $1\leq m\leq k$, lalu gunakan kasus $m=k$ untuk mendapatkan langkah yang sama.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada $n=4$, jumlahnya $1+3+5+7=16=4^2$. Secara biasa, dari jumlah $k^2$ diperoleh $k^2+2k+1=(k+1)^2$. Secara kuat, hipotesis mencakup $P(k)$, sehingga perhitungan identik membuktikan $P(k+1)$.</li><li><strong>Latihan 1:</strong> Tulis kasus dasar dan langkah induksi biasa secara lengkap.</li><li><strong>Latihan 2:</strong> Nyatakan secara eksplisit hipotesis kuat yang dipakai dalam pembuktian identitas tersebut.</li></ul>
  <h4>Batas Cakupan</h4><p>Contoh ini tidak membahas rumus jumlah umum selain identitas yang dinyatakan.</p>
  <h4>Keterkaitan</h4><p>Contoh induksi aritmetis sejalan dengan Hammack (2018), Bab 10, dan materi induksi dalam Levin (2021), bagian *Induction*.</p>
  <h4>Kesalahan umum</h4><p>Dalam bukti kuat, jangan menganggap semua hipotesis sebelumnya wajib digunakan; satu hipotesis yang relevan sudah cukup.</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan dengan bukti lewat elemen penyangkal terkecil (WOP)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memperlihatkan cara prinsip urutan baik mengubah dugaan kegagalan menjadi kontradiksi. Contohnya menggunakan faktorisasi bilangan bulat positif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami hubungan antara induksi dan argumen yang memilih elemen penyangkal terkecil.</p>
  <h4>Poin bahasan</h4><ul><li>Himpunan bilangan bulat positif tak kosong memiliki anggota terkecil.</li><li>Elemen terkecil yang gagal dapat dibandingkan dengan bilangan yang lebih kecil.</li><li>Kontradiksi meniadakan kemungkinan adanya kegagalan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Prinsip urutan baik (*Well-Ordering Principle*, WOP) menyatakan bahwa setiap himpunan tak kosong bilangan bulat positif mempunyai elemen terkecil. Sebuah elemen penyangkal adalah nilai yang membuat pernyataan target salah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Andaikan ada bilangan bulat $n\geq2$ yang tidak memiliki pembagi prima. Pilih penyangkal terkecil. Jika $n$ bukan prima, maka $n=ab$ dengan $1<a<n$ dan $1<b<n$; faktor yang lebih kecil harus memiliki pembagi prima, yang juga membagi $n$.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk $n=21$, pembagi prima ditemukan melalui $21=3\cdot7$. Secara umum, argumen penyangkal terkecil di atas membuktikan setiap bilangan bulat $n\geq2$ memiliki pembagi prima: bilangan prima adalah pembagi dirinya sendiri, sedangkan bilangan komposit memiliki faktor lebih kecil.</li><li><strong>Latihan 1:</strong> Jelaskan mengapa faktor $a$ pada faktorisasi komposit memenuhi $1<a<n$.</li><li><strong>Latihan 2:</strong> Tunjukkan bahwa setiap bilangan prima merupakan pembagi prima dirinya sendiri.</li></ul>
  <h4>Batas Cakupan</h4><p>Argumen ini membuktikan keberadaan pembagi prima, bukan keunikan faktorisasi prima.</p>
  <h4>Keterkaitan</h4><p>WOP dibahas dalam Lehman, Leighton, dan Meyer (2015), Bab 2; kaitannya dengan induksi dapat dibandingkan dengan Hammack (2018), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyebut faktor $1$ sebagai faktor prima; gunakan faktor yang lebih besar dari satu.</p>
  </details>
  <details>
  <summary><h3>D. Efisiensi notasi dan keterbacaan bukti bagi pembaca tingkat dasar</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menimbang banyaknya hipotesis yang ditulis terhadap kemudahan mengikuti argumen. Pemilihan notasi sebaiknya membantu pembaca melihat kebutuhan logis bukti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis bukti induksi yang ringkas tanpa menyembunyikan langkah penting.</p>
  <h4>Poin bahasan</h4><ul><li>Induksi biasa sering lebih singkat jika satu kasus sebelumnya mencukupi.</li><li>Induksi kuat sesuai ketika langkah bergantung pada beberapa nilai terdahulu.</li><li>Nyatakan domain dan hipotesis secara eksplisit.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Notasi $P(k)$ menamai proposisi pada indeks $k$. Pada induksi kuat, frasa “anggap $P(m)$ benar untuk semua $m\leq k$” menyatakan asumsi kumulatif, bukan kesimpulan yang sudah dibuktikan untuk langkah berikutnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulailah dengan mendefinisikan $P(n)$ dan rentang $n$. Tulis kasus dasar, lalu satu kalimat hipotesis yang tepat. Akhiri dengan menyebut alasan bahwa langkah berlaku bagi setiap indeks yang diizinkan.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk membuktikan $1+3+5+\cdots+(2n-1)=n^2$, pada $n=5$ jumlahnya $1+3+5+7+9=25=5^2$. Langkah biasa dari $k^2$ memberi $k^2+(2k+1)=(k+1)^2$.</li><li><strong>Latihan 1:</strong> Tulis ulang langkah contoh dengan menyatakan hipotesis induksi secara jelas.</li><li><strong>Latihan 2:</strong> Identifikasi bagian notasi yang dapat dihilangkan tanpa mengurangi ketepatan.</li></ul>
  <h4>Batas Cakupan</h4><p>Fokusnya adalah keterbacaan bukti elementer, bukan teori gaya penulisan akademik secara menyeluruh.</p>
  <h4>Keterkaitan</h4><p>Levin (2021), bagian *Induction*, dan Hammack (2018), Bab 10, menyediakan konteks untuk penulisan bukti induksi.</p>
  <h4>Kesalahan umum</h4><p>Jangan menulis “jelas dengan induksi” tanpa menunjukkan kasus dasar dan perubahan dari $k$ ke $k+1$.</p>
  </details>
  <details>
  <summary><h3>E. Studi konversi: mengapa induksi kuat sebenarnya tidak lebih kuat secara teoretis</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengubah pembuktian induksi kuat menjadi induksi biasa melalui proposisi kumulatif. Konversi tersebut menjelaskan kesetaraan daya pembuktian pada bilangan bulat berurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa bentuk kuat dapat disimulasikan menggunakan induksi biasa.</p>
  <h4>Poin bahasan</h4><ul><li>Gabungkan semua pernyataan terdahulu dalam satu proposisi.</li><li>Buktikan proposisi kumulatif secara biasa.</li><li>Pulihkan pernyataan target dari gabungan tersebut.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk keluarga pernyataan $P(n)$, definisikan $Q(k): \forall m\leq k,\ P(m)$. Proposisi $Q(k)$ merangkum semua kasus hingga indeks $k$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Buktikan $Q(0)$ sebagai kasus dasar. Jika $Q(k)$ berlaku, hipotesis langkah induksi kuat untuk $P(k+1)$ memberikan $P(k+1)$; bersama $Q(k)$, hasil ini memberi $Q(k+1)$. Maka induksi biasa membuktikan semua $Q(k)$, sehingga setiap $P(k)$ berlaku.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Misalkan untuk $n\geq2$, $P(n)$ menyatakan $n\geq2$. Maka $Q(2)$ memuat $P(0)$ hingga $P(2)$, sehingga domain harus ditetapkan tepat. Untuk domain $n\geq2$, gunakan $Q(k):\forall m,\ 2\leq m\leq k,\ P(m)$. Jika $P(k+1)$ mengikuti hipotesis kuat, maka $Q(k+1)$ berlaku; misalnya $P(3)$ benar karena $3\geq2$.</li><li><strong>Latihan 1:</strong> Tulis kasus dasar yang sesuai untuk definisi $Q(k)$ pada domain $n\geq2$.</li><li><strong>Latihan 2:</strong> Jelaskan bagaimana $Q(k+1)$ mencakup kasus baru.</li></ul>
  <h4>Batas Cakupan</h4><p>Konversi ini membahas induksi atas bilangan bulat berurutan, bukan induksi struktural pada semua objek matematika.</p>
  <h4>Keterkaitan</h4><p>Hubungan induksi biasa dan kuat dibahas dalam Lehman, Leighton, dan Meyer (2015), §5.2–5.3, serta Hammack (2018), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Jangan mendefinisikan $Q(k)$ dengan rentang yang memasukkan nilai di luar domain pernyataan $P$.</p>
  </details>
  <details>
  <summary><h3>F. Panduan keputusan memilih metode pembuktian pada soal baru</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menawarkan pertanyaan praktis untuk memilih metode berdasarkan bentuk ketergantungan dalam langkah bukti. Contoh faktorisasi memperlihatkan alasan memilih hipotesis yang mencakup semua kasus lebih kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih metode pembuktian yang paling langsung tanpa mengorbankan ketepatan.</p>
  <h4>Poin bahasan</h4><ul><li>Gunakan induksi biasa jika kasus $k$ cukup untuk membuktikan kasus berikutnya.</li><li>Gunakan induksi kuat jika argumen memerlukan nilai terdahulu yang bervariasi.</li><li>Pertimbangkan WOP jika kontradiksi dari penyangkal terkecil lebih alami.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Metode pembuktian adalah kerangka logis untuk menunjukkan bahwa semua indeks dalam domain memenuhi suatu proposisi. Pilihan metode tidak mengubah kebenaran klaim.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tanyakan: apakah langkah dari $k$ ke $k+1$ memakai hanya $P(k)$? Jika ya, induksi biasa sering memadai. Apakah ukuran masalah berkurang ke beberapa nilai yang tidak harus sama dengan $k$? Pertimbangkan induksi kuat. Apakah kegagalan memiliki anggota terkecil yang menghasilkan kontradiksi? Pertimbangkan WOP.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk $n=36$, faktorisasi $36=2\cdot18=2\cdot2\cdot9=2^2\cdot3^2$ menunjukkan bahwa pemecahan bilangan komposit dapat memakai faktor lebih kecil yang berbeda dari $n-1$. Karena itu, induksi kuat merupakan pilihan alami untuk membuktikan setiap bilangan bulat $n\geq2$ dapat ditulis sebagai hasil kali bilangan prima.</li><li><strong>Latihan 1:</strong> Pilih metode untuk membuktikan jumlah dua bilangan genap selalu genap, lalu jelaskan pilihan Anda.</li><li><strong>Latihan 2:</strong> Tentukan apakah argumen tentang faktor suatu bilangan memerlukan satu hipotesis atau banyak hipotesis sebelumnya.</li></ul>
  <h4>Batas Cakupan</h4><p>Panduan ini bersifat heuristik; beberapa soal dapat dibuktikan dengan lebih dari satu metode.</p>
  <h4>Keterkaitan</h4><p>Contoh faktorisasi berkaitan dengan induksi kuat pada Lehman, Leighton, dan Meyer (2015), §5.2–5.3; prosedur rekursif pada bilangan dibahas dalam §6.3.</p>
  <h4>Kesalahan umum</h4><p>Jangan memilih induksi kuat hanya karena tampak lebih umum; pilih berdasarkan hipotesis yang benar-benar diperlukan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Soal cerita rekursif</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penerjemahan cerita sederhana menjadi relasi rekurensi, penetapan nilai awal, dan pemeriksaan hasil untuk kasus kecil. Pembahasan dibatasi pada model diskret dasar, bukan pembuktian induksi formal atau perancangan algoritma rekursif tingkat lanjut.</p>
  <details>
  <summary><h3>A. Pemodelan ubin domino 2 x n menjadi relasi Fibonacci</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memodelkan banyak cara menutup papan berukuran $2 \times n$ dengan domino identik berukuran $2 \times 1$. Fokusnya ialah mengelompokkan susunan berdasarkan penempatan domino pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan relasi rekurensi dari struktur susunan ubin dan memahami hubungan model ini dengan barisan Fibonacci.</p>
  <h4>Poin bahasan</h4><ul><li>Orientasi domino dan ukuran papan.</li><li>Pemisahan berdasarkan ubin pada ujung papan.</li><li>Nilai awal untuk papan kosong dan papan satu kolom.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Misalkan $D_n$ menyatakan banyak cara menutup papan $2 \times n$ tanpa celah atau tumpang tindih. Domino dapat dipasang tegak menutup satu kolom atau mendatar berpasangan menutup dua kolom.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika kolom pertama ditutup satu domino tegak, tersisa papan $2 \times (n-1)$. Jika dua domino mendatar menutup dua kolom pertama, tersisa papan $2 \times (n-2)$. Maka $D_n=D_{n-1}+D_{n-2}$ untuk $n\geq 2$, dengan $D_0=1$ dan $D_1=1$. Nilai $D_0=1$ menghitung satu cara untuk papan kosong, yaitu tidak memasang ubin apa pun.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk papan $2 \times 5$, diperoleh $D_2=2$, $D_3=3$, $D_4=5$, lalu $D_5=5+3=8$ cara.</li><li><strong>Latihan 1:</strong> Hitung $D_6$ dengan relasi yang sama.</li><li><strong>Latihan 2:</strong> Jelaskan mengapa dua domino mendatar harus dipasang berpasangan.</li></ul>
  <h4>Batas Cakupan</h4><p>Model menganggap papan persegi panjang utuh dan domino tidak dapat dipotong. Tidak dibahas papan dengan lubang, ubin berbeda, ataupun rumus tertutup barisan Fibonacci.</p>
  <h4>Keterkaitan</h4><p>Pemodelan ini menerapkan gagasan definisi rekursif pada bilangan bulat taknegatif dalam Lehman, Leighton, dan Meyer (2015), Bab 6, khususnya §6.1 dan §6.3. Hubungan barisan dan relasi rekurensi juga terkait dengan bagian *Solving Recurrence Relations* pada Levin (2021).</p>
  <h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah menghitung dua domino mendatar sebagai pilihan yang berdiri sendiri, padahal keduanya diperlukan untuk menutup lebar papan. Kesalahan lain ialah menetapkan $D_0=0$, sehingga perhitungan awal tidak konsisten dengan interpretasi papan kosong.</p>
  </details>
  <details>
  <summary><h3>B. Masalah jabat tangan, tangga langkah 1-2, dan pertumbuhan populasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan tiga cerita yang menghasilkan model rekurensi berbeda. Perbandingan menekankan bahwa bentuk relasi harus diturunkan dari aturan cerita, bukan dipilih hanya karena tampak mirip dengan contoh yang dikenal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali pola pertambahan kumulatif, pilihan langkah, dan pertumbuhan dengan faktor tetap.</p>
  <h4>Poin bahasan</h4><ul><li>Jabat tangan dihitung dengan menambahkan satu peserta.</li><li>Tangga dengan langkah satu atau dua anak tangga.</li><li>Populasi dengan kelipatan tetap setiap periode.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk jabat tangan, $H_n$ ialah jumlah pasangan di antara $n$ orang jika setiap pasangan berjabat tangan sekali. Untuk tangga, $T_n$ ialah banyak urutan langkah berukuran satu atau dua yang mencapai anak tangga ke-$n$. Untuk populasi, $P_t$ ialah jumlah individu pada periode $t$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Penambahan orang ke-$n$ menghasilkan $n-1$ jabat tangan baru, sehingga $H_n=H_{n-1}+n-1$. Untuk tangga, langkah terakhir berukuran satu atau dua, sehingga $T_n=T_{n-1}+T_{n-2}$. Jika setiap individu menghasilkan dua individu baru per periode dan seluruhnya bertahan, ukuran populasi menjadi tiga kali lipat: $P_{t+1}=3P_t$.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Enam orang menghasilkan $H_6=H_5+5=10+5=15$ jabat tangan.</li><li><strong>Latihan 1:</strong> Hitung banyak urutan untuk menaiki tujuh anak tangga dengan langkah satu atau dua.</li><li><strong>Latihan 2:</strong> Jika populasi awal empat individu mengikuti aturan penggandaan individu dan kelangsungan hidup tersebut selama dua periode, hitung $P_2$.</li></ul>
  <h4>Batas Cakupan</h4><p>Model jabat tangan menganggap setiap pasangan bertemu. Model tangga tidak membatasi urutan atau arah selain langkah yang dinyatakan. Model populasi mengabaikan kematian, keterbatasan sumber daya, dan variasi jumlah keturunan.</p>
  <h4>Keterkaitan</h4><p>Ketiga model menggambarkan penerapan definisi rekursif fungsi pada bilangan taknegatif, sebagaimana dibahas dalam Lehman, Leighton, dan Meyer (2015), Bab 6, §6.3. Pembentukan relasi juga selaras dengan pembahasan induksi dalam Hammack (2018), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan jumlah pasangan dengan jumlah orang, atau menganggap urutan langkah sebagai himpunan tanpa urutan. Pada model populasi, faktor pertumbuhan harus mencerminkan apakah individu lama tetap hidup dan apakah jumlah keturunan dihitung per individu.</p>
  </details>
  <details>
  <summary><h3>C. Menyusun nilai awal dari konteks cerita (termasuk n=0 atau n=1)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menunjukkan bahwa nilai awal berasal dari makna indeks dalam cerita, bukan dari kebiasaan menebak beberapa angka pertama. Kasus $n=0$ perlu ditafsirkan secara eksplisit agar relasi dapat digunakan tanpa pertentangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan nilai awal yang konsisten dengan satuan, keadaan mula-mula, dan aturan perubahan pada soal.</p>
  <h4>Poin bahasan</h4><ul><li>Menentukan apa yang dihitung pada indeks nol.</li><li>Membedakan keadaan mula-mula dari satu langkah perubahan.</li><li>Memastikan jumlah nilai awal cukup untuk relasi rekurensi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Indeks $n$ menyatakan jumlah tahap, periode, atau ukuran masukan sesuai konteks. Nilai awal adalah nilai fungsi pada indeks terkecil yang digunakan, misalnya $R_0$ atau $R_1$; maknanya harus ditulis sebelum perhitungan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk relasi orde dua, seperti $R_n=R_{n-1}+R_{n-2}$, umumnya diperlukan dua nilai awal. Tetapkan titik mula cerita, terjemahkan ke indeks, lalu hitung keadaan awal secara langsung. Jika satu periode mengubah jumlah dengan faktor $q$, model $R_{n+1}=qR_n$ dimulai dari nilai yang diketahui pada periode nol atau satu, sesuai definisi soal.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Sebuah tangki kosong pada awal pengamatan, lalu menerima 7 liter air setiap menit. Jika $V_n$ adalah volume tambahan setelah $n$ menit, maka $V_0=0$ dan $V_n=V_{n-1}+7$; akibatnya $V_3=21$ liter.</li><li><strong>Latihan 1:</strong> Sebuah tanaman memiliki 5 daun pada awal pengamatan dan bertambah 2 daun setiap pekan. Nyatakan nilai awal serta relasinya.</li><li><strong>Latihan 2:</strong> Jelaskan nilai yang harus ditetapkan untuk menghitung relasi orde dua yang dimulai pada $n=2$.</li></ul>
  <h4>Batas Cakupan</h4><p>Contoh menganggap laju penambahan tetap dan tidak membahas perubahan laju atau batas fisik tangki. Penetapan nilai awal tidak dengan sendirinya membuktikan bahwa model cocok untuk semua keadaan nyata.</p>
  <h4>Keterkaitan</h4><p>Perhatian pada definisi fungsi rekursif berkaitan dengan Lehman, Leighton, dan Meyer (2015), Bab 6, §6.1 dan §6.3. Prinsip penalaran dari kasus awal juga dibahas dalam Hammack (2018), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan yang kerap muncul ialah menyamakan “awal pengamatan” dengan satu periode yang telah berlalu, atau memberi nilai nol pada kasus kosong tanpa memeriksa arti besaran. Untuk relasi orde dua, satu nilai awal saja biasanya tidak cukup.</p>
  </details>
  <details>
  <summary><h3>D. Validasi hasil rekursif dengan enumerasi langsung untuk n kecil</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggunakan pemeriksaan langsung pada ukuran kecil untuk menguji konsistensi model. Enumerasi membantu menemukan kesalahan relasi atau nilai awal, tetapi bukan pengganti pembuktian untuk seluruh ukuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa apakah keluaran rekurensi sesuai dengan semua kemungkinan yang dapat didaftar pada kasus kecil.</p>
  <h4>Poin bahasan</h4><ul><li>Menetapkan objek yang dienumerasi.</li><li>Menghindari hitung ganda dan kemungkinan yang terlewat.</li><li>Membandingkan hasil enumerasi dengan nilai rekurensi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Enumerasi langsung berarti menyusun daftar lengkap kemungkinan yang memenuhi aturan untuk suatu ukuran tertentu. Notasi $S_n$ dapat digunakan untuk banyak susunan yang sah pada ukuran $n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan aturan dan ukuran kecil, tulis setiap susunan yang sah tepat satu kali, hitung jumlahnya, lalu bandingkan dengan nilai yang diperoleh dari relasi. Untuk tangga langkah satu atau dua, susunan dapat ditulis sebagai urutan angka 1 dan 2 yang jumlahnya sama dengan tinggi tangga.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk empat anak tangga, susunan sah ialah $1+1+1+1$, $1+1+2$, $1+2+1$, $2+1+1$, dan $2+2$. Jumlahnya 5, sesuai $T_4=T_3+T_2=3+2=5$.</li><li><strong>Latihan 1:</strong> Daftarkan semua urutan langkah untuk tiga anak tangga dan bandingkan dengan rekurensi.</li><li><strong>Latihan 2:</strong> Periksa banyak cara membentuk jumlah 4 dari bilangan 1 dan 2 jika urutan dianggap penting.</li></ul>
  <h4>Batas Cakupan</h4><p>Enumerasi manual hanya praktis untuk ukuran kecil. Kesesuaian pada beberapa kasus tidak membuktikan kebenaran umum, dan ruang kemungkinan yang besar dapat membuat daftar rentan terhadap kelalaian.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan ini mendukung pemahaman struktur rekurensi yang dibahas dalam Levin (2021), bagian *Induction* dan *Solving Recurrence Relations*. Pembuktian formal dengan induksi matematis dibahas terpisah oleh Hammack (2018), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Jangan menganggap daftar lengkap hanya karena beberapa susunan pertama telah ditemukan. Periksa pula apakah urutan memang membedakan hasil: pada tangga, urutan langkah berbeda menghasilkan susunan berbeda.</p>
  </details>
  <details>
  <summary><h3>E. Mengenali asumsi tersembunyi pada batas kapasitas soal cerita</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengidentifikasi asumsi kapasitas yang dapat membatasi penerapan relasi sederhana. Model rekurensi perlu disesuaikan ketika sumber daya, jumlah peserta, atau aturan interaksi membatasi kemungkinan yang sah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan relasi matematis yang benar di bawah asumsi tertentu dari model yang sesuai dengan keadaan nyata.</p>
  <h4>Poin bahasan</h4><ul><li>Kapasitas maksimum dan ketersediaan sumber daya.</li><li>Batas jumlah interaksi atau pilihan yang diizinkan.</li><li>Perubahan aturan ketika batas tercapai.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Batas kapasitas ialah nilai maksimum yang dapat ditampung atau digunakan oleh sistem. Misalkan $C$ menyatakan kapasitas dan $X_n$ menyatakan jumlah objek atau interaksi pada tahap ke-$n$; aturan perubahan dapat berbeda saat $X_n$ mencapai $C$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulailah dengan menuliskan aturan tanpa batas, kemudian identifikasi batas yang dinyatakan atau tersirat dalam cerita. Jika jumlah tidak boleh melebihi $C$, model sederhana dapat memerlukan pembatasan, misalnya $X_{n+1}=\min(C,X_n+r)$ untuk penambahan tetap $r$. Pastikan batas tersebut memang sesuai dengan konteks dan satuan.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Sebuah wadah berkapasitas 20 liter berisi 17 liter, lalu menerima 4 liter. Dengan batas kapasitas, volume akhirnya $\min(20,17+4)=20$ liter, bukan 21 liter.</li><li><strong>Latihan 1:</strong> Kursi bus berkapasitas 32 orang. Nyatakan jumlah penumpang setelah tiga kedatangan masing-masing 9 orang jika bus mula-mula kosong.</li><li><strong>Latihan 2:</strong> Sebutkan asumsi yang diperlukan agar model populasi dengan faktor tetap tetap masuk akal selama beberapa periode.</li></ul>
  <h4>Batas Cakupan</h4><p>Model kapasitas sederhana tidak membahas antrean, kehilangan, waktu tunggu, atau pembagian sumber daya. Untuk situasi yang melibatkan keadaan saling bergantung, satu variabel rekurensi mungkin tidak memadai.</p>
  <h4>Keterkaitan</h4><p>Kepekaan terhadap definisi dan asumsi membantu membangun relasi rekursif yang bermakna, selaras dengan pembahasan definisi rekursif dalam Lehman, Leighton, dan Meyer (2015), Bab 6. Pembahasan ini tetap berada pada pemodelan matematika diskret dasar.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah meneruskan rumus tanpa batas setelah kapasitas tercapai, atau menganggap batas yang tidak disebutkan sebagai fakta. Nyatakan asumsi secara terbuka dan periksa apakah aturan perubahan tetap berlaku pada setiap tahap.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus pembagian uang koin dan prangko</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji representasi nilai uang sebagai jumlah koin, dengan perhatian pada pembuktian bahwa semua nilai di atas ambang tertentu dapat dibentuk. Cakupannya meliputi contoh koin berdenominasi tertentu dan pengantar hasil umum untuk dua denominasi yang relatif prima.</p>
  <details>
  <summary><h3>A. Masalah prangko Frobenius: setiap nilai $n \ge 8$ sen dari koin 3 dan 5</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membuktikan bahwa setiap nilai bulat sekurang-kurangnya 8 sen dapat dinyatakan sebagai jumlah koin 3 sen dan 5 sen. Nilai yang lebih kecil diperiksa untuk memahami mengapa batas 8 diperlukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa untuk setiap bilangan bulat $n \ge 8$, terdapat bilangan bulat tak negatif $a,b$ sehingga $n=3a+5b$.</p>
  <h4>Poin bahasan</h4><ul><li>Arti representasi sebagai jumlah koin.</li><li>Pemeriksaan nilai awal.</li><li>Perluasan representasi dengan menambah koin.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Bilangan $a$ dan $b$ menyatakan banyaknya koin 3 sen dan 5 sen. Keduanya harus bilangan bulat tak negatif; persamaan $n=3a+5b$ menyatakan bahwa nilai $n$ dapat dibentuk.</p>
  <h4>Rumus &amp; prosedur</h4><p>Nilai awal $8=3+5$, $9=3+3+3$, dan $10=5+5$ dapat dibentuk. Untuk nilai berikutnya, andaikan $n \ge 8$ telah terbentuk. Karena $n+3$ dapat diperoleh dengan menambahkan satu koin 3 sen, induksi dengan langkah 3 mencakup semua nilai yang kongruen dengan 8, 9, atau 10 modulo 3. Ketiga kelas itu mencakup semua bilangan bulat.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> $23=3(1)+5(4)=23$, sehingga 23 sen terbentuk dari satu koin 3 sen dan empat koin 5 sen.</li><li><strong>Latihan 1:</strong> Nyatakan 14 sen menggunakan koin 3 dan 5 sen.</li><li><strong>Latihan 2:</strong> Buktikan bahwa 7 sen tidak dapat dibentuk dari koin tersebut.</li></ul>
  <h4>Batas Cakupan</h4><p>Pembahasan menganggap jumlah koin tidak terbatas dan nilai setiap koin tetap; biaya transaksi atau ketersediaan fisik koin tidak dikaji.</p>
  <h4>Keterkaitan</h4><p>Argumen ini memperkenalkan induksi melalui beberapa nilai awal. Kerangka induksi dan prinsip keterurutan dibahas dalam Lehman, Leighton, dan Meyer (2015), Bab 2 dan §5.2–5.3; lihat pula Hammack (2018), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menguji beberapa nilai awal saja belum membuktikan pernyataan untuk semua nilai. Langkah induksi harus menjelaskan bagaimana representasi sebelumnya menghasilkan representasi berikutnya.</p>
  </details>
  <details>
  <summary><h3>B. Variasi koin 4 dan 7 sen: menemukan batas ambang terkecil (18 sen)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan bahwa 18 sen adalah nilai terkecil sehingga setiap nilai bulat yang lebih besar atau sama dengannya dapat dibentuk dari koin 4 dan 7 sen. Pembuktian memisahkan kelengkapan semua nilai mulai dari ambang tersebut dari ketidakmungkinan nilai sebelumnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa semua nilai bulat $n \ge 18$ dapat ditulis sebagai $4a+7b$, dengan $a,b$ bilangan bulat tak negatif, dan bahwa ambang 18 tidak dapat diperkecil.</p>
  <h4>Poin bahasan</h4><ul><li>Menentukan beberapa nilai awal berurutan.</li><li>Meneruskan representasi dengan koin 4 sen.</li><li>Memeriksa kegagalan tepat sebelum ambang.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Representasi yang sah berbentuk $n=4a+7b$, dengan $a,b \ge 0$ dan keduanya bilangan bulat. Ambang adalah nilai terkecil $N$ yang membuat setiap bilangan bulat mulai dari $N$ dapat direpresentasikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Empat nilai berurutan awal memiliki representasi yang sah: $18=7+7+4$, $19=7+4+4+4$, $20=4+4+4+4+4$, dan $21=7+7+7$. Dari setiap representasi bagi $n$, penambahan satu koin 4 sen membentuk $n+4$. Maka empat kelas residu modulo 4 terus tercakup. Nilai 17 tidak terbentuk: untuk $b=0,1,2$, sisa 17, 10, dan 3 bukan kelipatan 4; jika $b\ge3$, nilai koin 7 saja melebihi 17.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> $26=7(2)+4(3)=14+12=26$ sen.</li><li><strong>Latihan 1:</strong> Tunjukkan representasi 22 sen menggunakan koin 4 dan 7 sen.</li><li><strong>Latihan 2:</strong> Periksa apakah 16 sen dapat dibentuk dan jelaskan alasannya.</li></ul>
  <h4>Batas Cakupan</h4><p>Hasil ini berlaku untuk koin 4 dan 7 sen saja, tanpa batas jumlah koin. Hasil tersebut tidak menyatakan bahwa setiap pasangan denominasi memiliki ambang yang sama.</p>
  <h4>Keterkaitan</h4><p>Penggunaan beberapa basis berurutan adalah bentuk induksi kuat. Prinsip dan penerapannya berkaitan dengan Lehman, Leighton, dan Meyer (2015), §5.2–5.3, serta Hammack (2018), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan bahwa nilai 17 mustahil hanya karena gagal ditemukan melalui pencarian terbatas. Periksa semua kemungkinan banyak koin 7 sen dan sisa yang harus dibentuk oleh koin 4 sen.</p>
  </details>
  <details>
  <summary><h3>C. Pembuktian induksi kuat dengan basis berurutan sepanjang koin terkecil</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan mengapa induksi kuat dengan beberapa basis berurutan berguna untuk membuktikan keterbentukan nilai uang. Contoh menggunakan koin 3 dan 7 sen agar ukuran langkah dan jumlah basis terlihat jelas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan induksi kuat untuk membuktikan bahwa semua nilai mulai dari suatu ambang dapat dibentuk apabila sejumlah nilai awal berurutan telah tersedia.</p>
  <h4>Poin bahasan</h4><ul><li>Hipotesis untuk semua nilai terdahulu yang memenuhi syarat.</li><li>Panjang rentang basis yang terkait dengan denominasi terkecil.</li><li>Penambahan satu koin untuk memperoleh nilai berikutnya.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk koin 3 dan 7 sen, tulis $n=3a+7b$, dengan $a,b$ bilangan bulat tak negatif. Induksi kuat mengandaikan pernyataan benar bagi semua bilangan bulat dari awal hingga $n$, bukan hanya bagi nilai tepat sebelum $n+1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk koin 3 dan 7 sen, bilangan Frobenius pasangan ini adalah $3(7)-3-7=11$ (nilai terbesar yang gagal dibentuk), sehingga seluruh nilai bulat $n\ge12$ dapat dibentuk. Rentang basis berurutan sepanjang denominasi terkecil (3 nilai) adalah 12, 13, dan 14 sen: $12=3(4)$, $13=7+3(2)$, dan $14=7(2)$. Untuk setiap $n\ge15$, langkah induksi kuat mereduksi sasaran menjadi $n-3\ge12$ (yang tercakup hipotesis induksi) lalu menambahkan satu koin 3 sen.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> $32=7(2)+3(6)=14+18=32$ sen.</li><li><strong>Latihan 1:</strong> Verifikasi representasi untuk 12, 13, dan 14 sen dari koin 3 dan 7 sen, serta buktikan secara eksplisit mengapa 11 sen mustahil dibentuk.</li><li><strong>Latihan 2:</strong> Tulis langkah induksi kuat yang menghasilkan representasi 20 sen dari nilai sebelumnya.</li></ul>
  <h4>Batas Cakupan</h4><p>Contoh ini menunjukkan skema pembuktian, bukan rumus ambang umum untuk semua pasangan koin. Penentuan ambang harus didukung pemeriksaan basis yang sah.</p>
  <h4>Keterkaitan</h4><p>Induksi kuat dan prinsip keterurutan dibahas oleh Lehman, Leighton, dan Meyer (2015), Bab 2 serta §5.2–5.3. Definisi rekursif dan induksi struktural merupakan topik terkait dalam Bab 6, tetapi tidak menjadi sasaran bab ini.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan penting ialah menerima rentang basis tanpa memeriksa setiap nilainya. Pada koin 3 dan 7 sen, menguji rentang 11, 12, dan 13 akan gagal karena 11 sen mustahil dibentuk dari kombinasi tak negatif 3 dan 7; seluruh nilai dalam rentang basis (12, 13, dan 14) wajib diverifikasi satu per satu.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan metode kasus reduksi vs induksi biasa pada koin</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan pembuktian melalui reduksi ke kelas-kelas kasus dengan induksi biasa satu langkah. Kedua metode dapat membuktikan keterbentukan nilai, tetapi asumsi dan langkahnya harus sesuai dengan denominasi yang tersedia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih bentuk pembuktian yang tepat untuk menunjukkan bahwa nilai uang dalam rentang tertentu dapat dibentuk dari koin.</p>
  <h4>Poin bahasan</h4><ul><li>Kasus berdasarkan sisa pembagian.</li><li>Induksi biasa dengan langkah tetap.</li><li>Kecocokan basis dengan operasi penambahan koin.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika denominasi terkecil adalah $d$, penambahan satu koin terkecil mengubah nilai $n$ menjadi $n+d$. Induksi biasa satu langkah biasanya menghubungkan $n$ dengan $n+1$; reduksi kasus dapat mengelompokkan nilai menurut sisa modulo $d$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk koin 3 dan 5 sen, basis 8, 9, dan 10 mencakup tiga sisa modulo 3. Masing-masing nilai dapat diteruskan dengan menambahkan 3 sen. Ini menyerupai tiga rantai induksi biasa, satu untuk setiap kelas residu. Namun, langkah tunggal dari $n$ ke $n+1$ tidak sah dengan sekadar menambahkan koin 3 sen. Pilihan lain ialah induksi kuat: untuk $n\ge11$, nilai $n-3\ge8$ telah tercakup, sehingga satu koin 3 sen menghasilkan $n$.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> $29=3(3)+5(4)=9+20=29$ sen, menunjukkan kombinasi yang mengikuti bentuk representasi koin 3 dan 5 sen.</li><li><strong>Latihan 1:</strong> Kelompokkan 20 sampai 25 menurut sisa modulo 3.</li><li><strong>Latihan 2:</strong> Jelaskan mengapa menambahkan satu koin 3 sen bukan langkah dari $n$ ke $n+1$.</li></ul>
  <h4>Batas Cakupan</h4><p>Perbandingan dibatasi pada pembuktian keterbentukan nilai; efisiensi algoritme untuk mencari kombinasi koin tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Lehman, Leighton, dan Meyer (2015), §5.2–5.3, membahas induksi kuat. Levin (2021), bagian *Induction*, juga menjadi rujukan untuk membedakan bentuk argumen induktif.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan langkah induksi dengan perubahan nilai yang tidak dapat dihasilkan oleh koin. Tentukan terlebih dahulu apakah langkahnya menambah satu unit, satu denominasi, atau memakai nilai terdahulu melalui induksi kuat.</p>
  </details>
  <details>
  <summary><h3>E. Generalisasi dan batas kajian: pengantar Teorema Chicken McNugget</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memperkenalkan hubungan antara pasangan denominasi relatif prima dan nilai terbesar yang tidak dapat dibentuk. Hasil tersebut memberi konteks umum, tetapi pembuktian lengkap dan perluasannya berada di luar kajian kasus utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali pernyataan Teorema Chicken McNugget untuk dua bilangan bulat positif yang relatif prima serta memahami batas penggunaannya.</p>
  <h4>Poin bahasan</h4><ul><li>Syarat relatif prima.</li><li>Rumus nilai terbesar yang tidak terwakili.</li><li>Perbedaan antara hasil dua denominasi dan kasus lebih banyak denominasi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Dua bilangan positif $a$ dan $b$ relatif prima jika $\gcd(a,b)=1$. Nilai yang dapat dibentuk ialah $ax+by$, dengan $x,y$ bilangan bulat tak negatif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Teorema menyatakan bahwa nilai terbesar yang tidak dapat ditulis sebagai $ax+by$ adalah $ab-a-b$, jika $a$ dan $b$ relatif prima. Untuk 4 dan 9, nilai tersebut ialah $4(9)-4-9=23$. Nilai 23 tidak terwakili: jika $y=0,1,2$, sisa setelah mengurangi $9y$ berturut-turut 23, 14, dan 5, tidak satu pun kelipatan 4; untuk $y\ge3$, nilai $9y$ melebihi 23. Setelah batas ini, teorema menjamin semua nilai lebih besar dapat dibentuk.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> $35=4(2)+9(3)=8+27=35$; pasangan 4 dan 9 memenuhi syarat relatif prima.</li><li><strong>Latihan 1:</strong> Hitung nilai terbesar yang tidak terwakili untuk pasangan 5 dan 8.</li><li><strong>Latihan 2:</strong> Jelaskan mengapa rumus tersebut tidak langsung berlaku bagi pasangan 6 dan 9.</li></ul>
  <h4>Batas Cakupan</h4><p>Rumus hanya dinyatakan untuk dua denominasi yang relatif prima. Kasus lebih dari dua denominasi dan bukti umum teorema tidak dikembangkan di sini.</p>
  <h4>Keterkaitan</h4><p>Levin (2021), bagian *Solving Recurrence Relations*, memberi konteks bagi kajian diskret terkait, sedangkan bagian *Induction* mendukung pembuktian bertahap. Definisi rekursif fungsi bilangan bulat dibahas terpisah oleh Lehman, Leighton, dan Meyer (2015), §6.1 dan §6.3.</p>
  <h4>Kesalahan umum</h4><p>Jangan menerapkan rumus tanpa memeriksa bahwa kedua denominasi relatif prima. Pasangan yang memiliki pembagi bersama tidak dapat membentuk nilai yang bukan kelipatan pembagi tersebut.</p>
  </details>
</details>

<h2>Daftar Pustaka Utama</h2>

<ol>
  <li>Lehman, E., Leighton, F. T., &amp; Meyer, A. R. (2015). <em>Mathematics for Computer Science</em> (MIT 6.042J, Spring 2015), Bab 2 (<em>The Well Ordering Principle</em>), Bagian 5.2–5.3 (<em>Strong Induction</em>), dan Bab 6 (<em>Recursive Data Types</em>: §6.1 <em>Recursive Definitions and Structural Induction</em>, §6.3 <em>Recursive Functions on Nonnegative Integers</em>). Massachusetts Institute of Technology OpenCourseWare. <a href="https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/mit6_042js15_textbook.pdf">https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/mit6_042js15_textbook.pdf</a></li>
  <li>Hammack, R. (2018). <em>Book of Proof</em> (edisi ke-3), Bab 10 (<em>Mathematical Induction</em>, termasuk induksi kuat dan bukti dengan contoh penyangkal terkecil). Virginia Commonwealth University. <a href="https://richardhammack.github.io/BookOfProof/Main.pdf">https://richardhammack.github.io/BookOfProof/Main.pdf</a></li>
  <li>Levin, O. (2021). <em>Discrete Mathematics: An Open Introduction</em> (edisi ke-3), Bagian <em>Induction</em> (<a href="https://discrete.openmathbooks.org/dmoi3/sec_seq-induction.html">https://discrete.openmathbooks.org/dmoi3/sec_seq-induction.html</a>) dan Bagian <em>Solving Recurrence Relations</em> (<a href="https://math.oscarlevin.com/discrete-book/sec_recurrence.html">https://math.oscarlevin.com/discrete-book/sec_recurrence.html</a>). University of Northern Colorado.</li>
</ol>
