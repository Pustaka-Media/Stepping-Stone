<h1>Kontinuitas, Limit, dan Barisan pada Ruang Metrik</h1>

<h2>Daftar Bab Buku 03</h2>

<p><strong>Batas Cakupan:</strong> kontinuitas dan limit yang didefinisikan lewat bola metrik beserta konvergensi barisan di dalamnya, mencakup barisan, subbarisan, kontinuitas titik, karakterisasi sekuensial dan prapeta terbuka, kontinuitas Lipschitz dan seragam, isometri, homeomorfisme, konvergensi seragam, serta osilasi fungsi. Sifat khusus pada garis bilangan real menjadi milik cabang Calculus Buku 39, kelengkapan ruang metrik menjadi milik Buku 04, dan padanan pada ruang topologi umum menjadi milik Buku 09.</p>

<p><strong>Sumber Utama:</strong></p>
<ul>
  <li>Carothers, N. L. (2000). <em>Real Analysis</em>. Cambridge University Press. ISBN 0-521-49756-6.</li>
  <li>Copson, E. T. (1968). <em>Metric Spaces</em>. Cambridge University Press. ISBN 0-521-04722-6.</li>
  <li>Munkres, J. R. (2000). <em>Topology</em> (2nd ed.). Prentice Hall. ISBN 0-13-181629-2.</li>
  <li>Ó Searcóid, M. (2006). <em>Metric Spaces</em>. Springer London. ISBN 1-84628-369-8.</li>
  <li>Sutherland, W. A. (2009). <em>Introduction to Metric and Topological Spaces</em> (2nd ed.). Oxford University Press. ISBN 978-0-19-956308-1.</li>
</ul>

<details>
<summary><h2>Bab 1: Intuisi Kedekatan dan Konvergensi Barisan</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan konvergensi barisan melalui jarak dan menelaah akibat dasar serta contoh pada beberapa metrik. Perhatian dibatasi pada barisan, tanpa mengembangkan teori kelengkapan atau topologi umum.</p>

  <details>
  <summary><h3>A. Definisi barisan konvergen dalam ruang metrik (X, d)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa makna konvergensi sebagai jarak yang menuju nol terhadap suatu titik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menguji apakah suatu barisan dalam ruang metrik konvergen ke titik yang diberikan dengan kriteria epsilon.</p>

  <h4>Poin bahasan</h4>
  <p>Barisan (x_n) konvergen ke x jika untuk setiap ε lebih dari 0 terdapat N sehingga n ≥ N mengakibatkan d(x_n, x) kurang dari ε. Pengertian ini merumuskan konvergensi dalam bahasa metrik tanpa bergantung pada operasi aljabar pada X (Munkres, 2000, §21; Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>(x_n) → x jika dan hanya jika untuk setiap ε lebih dari 0 terdapat N ∈ ℕ sehingga untuk semua n ≥ N, d(x_n, x) kurang dari ε.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tetapkan ε lebih dari 0; (2) cari N sehingga d(x_n, x) kurang dari ε untuk setiap n ≥ N; (3) simpulkan x_n → x.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada ℝ dengan metrik biasa, x_n = 1/n konvergen ke 0 karena untuk ε lebih dari 0, setiap n ≥ N dengan N bilangan bulat positif yang lebih besar dari 1/ε memenuhi |1/n − 0| kurang dari ε. Latihan: tentukan apakah y_n = 3 + 2/n konvergen di ℝ dan, jika ya, tentukan limitnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Cakupan subbab ini mengandaikan metrik dasar dari Buku 01, tidak membahas himpunan terbuka atau tertutup dari Buku 02, kelengkapan dari Buku 04, topologi umum dari Buku 09, ataupun teori garis bilangan real pada Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Kriteria ini menjadi dasar pembahasan ketunggalan limit pada subbab B dan contoh ruang metrik pada subbab E.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyimpulkan konvergensi hanya dari beberapa suku awal, padahal syaratnya harus berlaku untuk semua indeks setelah suatu N.</p>
  </details>

  <details>
  <summary><h3>B. Ketunggalan limit barisan melalui ketaksamaan segitiga</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membuktikan bahwa suatu barisan dalam ruang metrik tidak dapat mempunyai dua limit berbeda.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menggunakan ketaksamaan segitiga untuk membuktikan ketunggalan limit barisan.</p>

  <h4>Poin bahasan</h4>
  <p>Andaikan x_n → x dan x_n → y; ketaksamaan segitiga memberi d(x, y) ≤ d(x, x_n) + d(x_n, y). Kedua suku di ruas kanan dapat dibuat sekecil yang dikehendaki untuk indeks yang cukup besar, sehingga d(x, y) = 0 dan x = y (Munkres, 2000, §21; Ó Searcóid, 2006).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika x_n → x dan x_n → y dalam (X, d), maka x = y; sebab d(x, y) ≤ d(x, x_n) + d(x_n, y) untuk setiap n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil ε lebih dari 0 dan pilih indeks n yang memenuhi d(x_n, x) kurang dari ε/2 serta d(x_n, y) kurang dari ε/2; (2) gunakan d(x, y) ≤ d(x, x_n) + d(x_n, y) kurang dari ε; (3) karena hal ini berlaku untuk setiap ε lebih dari 0, d(x, y) = 0 dan x = y.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk x_n = 2 + 1/n di ℝ, jika x_n konvergen ke 2 dan juga ke 3, ketaksamaan segitiga akan memberi 1 = |2 − 3| ≤ |2 − x_n| + |x_n − 3|, sedangkan kedua suku di ruas kanan menuju 0; ini mustahil, sehingga kedua klaim limit tidak dapat benar sekaligus. Latihan: gunakan ketaksamaan segitiga untuk menunjukkan bahwa limit barisan z_n = 5 − 1/n tidak mungkin sekaligus 5 dan 4.</p>

  <h4>Batas Cakupan</h4>
  <p>Cakupan subbab ini mengandaikan metrik dasar dari Buku 01, tidak membahas himpunan terbuka atau tertutup dari Buku 02, kelengkapan dari Buku 04, topologi umum dari Buku 09, ataupun teori garis bilangan real pada Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Ketunggalan limit mendukung penggunaan notasi limit tunggal dalam pembahasan konvergensi di seluruh buku.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menganggap ketaksamaan segitiga saja membuktikan dua titik sama tanpa terlebih dahulu memakai konvergensi untuk membuat kedua jarak menuju nol.</p>
  </details>

  <details>
  <summary><h3>C. Keterbatasan setiap barisan konvergen dalam (X, d)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menunjukkan bahwa semua suku barisan konvergen berada dalam suatu bola terbuka berjari-jari hingga.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membangun batas bagi barisan konvergen dengan memisahkan suku awal dan suku ekor.</p>

  <h4>Poin bahasan</h4>
  <p>Jika x_n → x, terdapat N sehingga d(x_n, x) kurang dari 1 untuk setiap n ≥ N. Suku-suku sebelum N berjumlah hingga, sehingga jarak mereka dari x mempunyai maksimum; gabungan kedua bagian itu menunjukkan barisan terbatas (Munkres, 2000, §21; Carothers, 2000).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Barisan (x_n) terbatas jika terdapat a ∈ X dan R lebih dari 0 sehingga d(x_n, a) ≤ R untuk setiap n ∈ ℕ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pilih N sehingga d(x_n, x) kurang dari 1 untuk setiap n ≥ N; (2) tetapkan R = maks{1, d(x_1, x), …, d(x_{N−1}, x)}; (3) maka d(x_n, x) ≤ R untuk setiap n.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk x_n = 1/n di ℝ, semua suku memenuhi |x_n − 0| ≤ 1, sehingga barisan terbatas dengan pusat 0 dan jari-jari 1. Latihan: tentukan pusat dan suatu jari-jari hingga yang membatasi barisan w_n = 4 + 1/n di ℝ.</p>

  <h4>Batas Cakupan</h4>
  <p>Cakupan subbab ini mengandaikan metrik dasar dari Buku 01, tidak membahas himpunan terbuka atau tertutup dari Buku 02, kelengkapan dari Buku 04, topologi umum dari Buku 09, ataupun teori garis bilangan real pada Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Sifat ini menjadi salah satu uji awal ketika membandingkan perilaku barisan konvergen dan barisan yang tidak konvergen.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyatakan bahwa suku ekor yang terbatas sudah cukup tanpa memperhitungkan suku-suku awal yang jumlahnya hingga.</p>
  </details>

  <details>
  <summary><h3>D. Ekuivalensi d(x_n, x) → 0 di R dengan konvergensi koordinat di R^k</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menghubungkan konvergensi dalam metrik Euclidean dengan konvergensi setiap koordinat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan kedua arah ekuivalensi antara konvergensi metrik dan konvergensi koordinat di ℝ^k.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk metrik Euclidean pada ℝ^k, d(x_n, x)² adalah jumlah kuadrat selisih koordinat, sehingga konvergensi metrik mengakibatkan setiap selisih koordinat menuju 0. Sebaliknya, jika setiap koordinat konvergen, jumlah hingga kuadrat selisih koordinat juga menuju 0 (Munkres, 2000, §20–§21; Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk x_n = (x_{n,1}, …, x_{n,k}) dan x = (x_1, …, x_k) dalam ℝ^k dengan metrik Euclidean, x_n → x jika dan hanya jika x_{n,j} → x_j untuk setiap j ∈ {1, …, k}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Jika d(x_n, x) → 0, maka |x_{n,j} − x_j| ≤ d(x_n, x) untuk setiap j; (2) jika setiap koordinat konvergen, maka d(x_n, x)² = Σ_{j=1}^k |x_{n,j} − x_j|² → 0; (3) karena jarak tidak negatif, d(x_n, x) → 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di ℝ² dengan metrik Euclidean, x_n = (1/n, 2/n) konvergen ke (0, 0), sebab d(x_n, (0, 0)) = √5/n yang menuju 0 dan kedua koordinatnya juga menuju 0. Latihan: periksa konvergensi u_n = (1 + 1/n, 3 − 2/n) di ℝ² dan tentukan limitnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Cakupan subbab ini mengandaikan metrik dasar dari Buku 01, tidak membahas himpunan terbuka atau tertutup dari Buku 02, kelengkapan dari Buku 04, topologi umum dari Buku 09, ataupun teori garis bilangan real pada Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Hasil ini memungkinkan persoalan konvergensi di ruang berdimensi hingga diperiksa melalui koordinat real.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah memakai ekuivalensi ini pada metrik yang tidak dinyatakan sebagai metrik Euclidean.</p>
  </details>

  <details>
  <summary><h3>E. Contoh barisan konvergen pada ruang diskrit dan ruang sup</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membandingkan konvergensi pada metrik diskrit dan metrik sup dengan contoh konkret.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan konvergensi barisan dengan menerapkan definisi jarak pada metrik diskrit dan metrik sup.</p>

  <h4>Poin bahasan</h4>
  <p>Dalam metrik diskrit, jarak dua titik berbeda selalu 1, sehingga konvergensi ke suatu titik terjadi tepat ketika barisan akhirnya sama dengan titik itu. Pada ℝ² dengan metrik sup, jarak adalah maksimum nilai mutlak selisih koordinat, sehingga konvergensi setara dengan konvergensi setiap koordinat (Munkres, 2000, §20–§21; Copson, 1968).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Metrik diskrit pada X diberikan oleh d(x, y) = 0 jika x = y dan d(x, y) = 1 jika x ≠ y; metrik sup pada ℝ² diberikan oleh d∞((a, b), (c, e)) = maks{|a − c|, |b − e|}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Untuk metrik diskrit dan 0 kurang dari ε ≤ 1, syarat d(x_n, x) kurang dari ε mengharuskan x_n = x; (2) karena itu x_n → x tepat ketika terdapat N sehingga x_n = x untuk setiap n ≥ N; (3) pada metrik sup, d∞((a_n, b_n), (a, b)) → 0 tepat ketika |a_n − a| → 0 dan |b_n − b| → 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada X = {0, 1} dengan metrik diskrit, barisan x_n = 0 untuk n genap dan x_n = 1 untuk n ganjil tidak konvergen karena tidak akhirnya konstan. Pada ℝ² dengan metrik sup, y_n = (1/n, 2/n) konvergen ke (0, 0) karena d∞(y_n, (0, 0)) = 2/n. Latihan: tentukan apakah barisan 1, 1, 1, 0, 1, 1, … yang semua suku setelah suku keempat bernilai 1 konvergen dalam metrik diskrit, dan tentukan limitnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Cakupan subbab ini mengandaikan metrik dasar dari Buku 01, tidak membahas himpunan terbuka atau tertutup dari Buku 02, kelengkapan dari Buku 04, topologi umum dari Buku 09, ataupun teori garis bilangan real pada Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh ini memperlihatkan bahwa bentuk metrik menentukan perilaku konvergensi, meskipun objek yang digunakan sama-sama berupa barisan.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah mengira bahwa barisan dalam ruang diskrit dapat konvergen tanpa akhirnya tetap sama dengan limitnya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Subbarisan dan Sifat Konvergensi Lanjutan</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkaji cara memilih suku berindeks menaik dari suatu barisan dan hubungan konvergensinya dengan barisan asal. Pembahasan juga mencakup ketidakbergantungan konvergensi pada sejumlah suku awal serta contoh pada dua metrik di R².</p>

  <details>
  <summary><h3>A. Definisi subbarisan dan indeks menaik ketat</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa syarat indeks yang menghasilkan subbarisan dari suatu barisan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengidentifikasi subbarisan dengan memeriksa apakah indeksnya bilangan asli yang naik secara ketat.</p>

  <h4>Poin bahasan</h4>
  <p>Subbarisan diperoleh dengan memilih suku-suku barisan asal menurut indeks yang meningkat secara ketat. Pemilihan tersebut tidak mengubah urutan suku yang terpilih (Munkres, 2000, §21).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk barisan (x_n) dengan indeks n dalam N, subbarisan adalah barisan (x_{n_k}) dengan n_k dalam N dan n_k kurang dari n_{k+1} untuk setiap k dalam N.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pilih n_1 dalam N; (2) pilih n_{k+1} dalam N sehingga n_{k+1} lebih dari n_k; (3) bentuk subbarisan y_k = x_{n_k}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk x_n = n dan n_k = 2k, diperoleh subbarisan x_{n_k} = 2k, yaitu 2, 4, 6, 8, .... Latihan: Tuliskan empat suku pertama subbarisan x_n = n² dengan indeks n_k = 3k.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membatasi pembahasan pada pemilihan indeks barisan, sedangkan Buku 01 membahas metrik dasar, Buku 02 himpunan terbuka dan tertutup, Buku 04 kelengkapan, Buku 09 topologi umum, dan Calculus Buku 39 garis bilangan real.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep subbarisan menjadi alat untuk menguji konvergensi dan kelanjutan pembahasan barisan dalam ruang metrik.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap indeks berulang, seperti 2, 2, 3, sebagai indeks subbarisan keliru karena indeksnya tidak meningkat secara ketat.</p>
  </details>

  <details>
  <summary><h3>B. Setiap subbarisan dari barisan konvergen memiliki limit sama</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguji bahwa pemilihan indeks menaik tidak mengubah limit barisan konvergen.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan konvergensi subbarisan menuju limit barisan asal menggunakan definisi metrik.</p>

  <h4>Poin bahasan</h4>
  <p>Jika x_n konvergen ke x, setiap subbarisan x_{n_k} juga konvergen ke x karena indeks n_k meningkat dan karenanya akhirnya melampaui setiap ambang indeks. Sifat ini berlaku pada ruang metrik, sebagaimana pembahasan konvergensi barisan dalam Munkres (Munkres, 2000, §21).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Barisan (x_n) konvergen ke x jika untuk setiap ε lebih dari 0 terdapat N dalam N sehingga d(x_n, x) kurang dari ε untuk semua n ≥ N.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Andaikan x_n → x; untuk ε lebih dari 0 pilih N sehingga n ≥ N mengakibatkan d(x_n, x) kurang dari ε; karena n_k ≥ k, untuk k ≥ N berlaku d(x_{n_k}, x) kurang dari ε.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada R dengan metrik d(a,b) = |a − b|, barisan x_n = 1/n konvergen ke 0. Subbarisan x_{2k} = 1/(2k) juga konvergen ke 0 karena untuk ε = 0,01, k ≥ 50 memberikan 1/(2k) ≤ 0,01. Latihan: Tentukan indeks k terkecil yang menjamin 1/(3k) kurang dari 0,02.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membatasi hasil pada subbarisan barisan konvergen, sedangkan Buku 01 membahas metrik dasar, Buku 02 himpunan terbuka dan tertutup, Buku 04 kelengkapan, Buku 09 topologi umum, dan Calculus Buku 39 garis bilangan real.</p>

  <h4>Keterkaitan</h4>
  <p>Hasil ini mendukung kriteria pada subbab C, yang menggunakan limit subbarisan untuk menolak konvergensi barisan asal.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira subbarisan konvergen ke limit berbeda dari barisan asal bertentangan dengan sifat bahwa semua subbarisan barisan konvergen memiliki limit yang sama.</p>
  </details>

  <details>
  <summary><h3>C. Kriteria divergensi dengan dua subbarisan berlimit berbeda</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menggunakan dua limit subbarisan yang berbeda untuk menyimpulkan bahwa barisan asal tidak konvergen.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan divergensi dengan membangun dua subbarisan yang limitnya berbeda.</p>

  <h4>Poin bahasan</h4>
  <p>Dalam ruang metrik, jika dua subbarisan dari satu barisan memiliki limit yang berbeda, barisan asal tidak mungkin konvergen. Kesimpulan ini merupakan kontraposisi dari sifat pewarisan limit kepada setiap subbarisan (Munkres, 2000, §21).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Barisan (x_n) divergen jika tidak terdapat x dalam ruang metrik sehingga untuk setiap ε lebih dari 0, d(x_n, x) kurang dari ε untuk semua n yang cukup besar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika x_{n_k} → a dan x_{m_j} → b dengan a ≠ b, maka (x_n) tidak konvergen; sebab andaian x_n → x akan mengharuskan a = x dan b = x, sehingga a = b, suatu kontradiksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada R, tetapkan x_n = (−1)^n. Subbarisan x_{2k} = 1 berlimit 1, sedangkan x_{2k−1} = −1 berlimit −1; karena 1 ≠ −1, barisan tersebut divergen. Latihan: Untuk x_n = cos(nπ), tentukan limit subbarisan berindeks genap dan ganjil, lalu simpulkan konvergensinya.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membatasi kriteria pada dua subbarisan dengan limit berbeda, sedangkan Buku 01 membahas metrik dasar, Buku 02 himpunan terbuka dan tertutup, Buku 04 kelengkapan, Buku 09 topologi umum, dan Calculus Buku 39 garis bilangan real.</p>

  <h4>Keterkaitan</h4>
  <p>Kriteria ini memakai hasil subbab B dan berguna untuk menganalisis contoh barisan bolak-balik pada subbab E.</p>

  <h4>Kesalahan umum</h4>
  <p>Dua subbarisan yang berbeda sebagai barisan belum cukup membuktikan divergensi; yang diperlukan ialah limitnya ada dan berbeda.</p>
  </details>

  <details>
  <summary><h3>D. Konvergensi ekor barisan dan kebebasan dari suku awal hingga</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa bahwa perubahan pada sejumlah berhingga suku awal tidak memengaruhi konvergensi maupun limit.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan kesetaraan konvergensi dua barisan yang sukunya sama mulai suatu indeks tertentu.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi konvergensi hanya mensyaratkan perilaku suku-suku untuk indeks yang cukup besar, sehingga perubahan berhingga pada suku awal tidak mengubah limit. Prinsip ini sejalan dengan definisi konvergensi barisan pada ruang metrik (Munkres, 2000, §21).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ekor barisan mulai indeks N adalah barisan (x_n) untuk n ≥ N; dua barisan (x_n) dan (y_n) memiliki ekor yang sama jika terdapat N dalam N sehingga x_n = y_n untuk setiap n ≥ N.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Misalkan x_n = y_n untuk n ≥ N; (2) jika x_n → x, ambil ambang indeks konvergensi M untuk ε; (3) untuk y_n gunakan indeks max(M,N), sehingga y_n → x; argumen sebaliknya sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tetapkan x_1 = 100, x_2 = −20, dan x_n = 1/n untuk n ≥ 3. Untuk ε = 0,01, semua n ≥ 101 memenuhi |x_n − 0| kurang dari 0,01; jadi x_n → 0 meskipun dua suku awalnya besar. Latihan: Jika y_1 = 7 dan y_n = 2/n untuk n ≥ 2, tentukan indeks terkecil N yang menjamin |y_n| kurang dari 0,05 untuk semua n ≥ N.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membatasi pembahasan pada perubahan berhingga suku awal, sedangkan Buku 01 membahas metrik dasar, Buku 02 himpunan terbuka dan tertutup, Buku 04 kelengkapan, Buku 09 topologi umum, dan Calculus Buku 39 garis bilangan real.</p>

  <h4>Keterkaitan</h4>
  <p>Kebebasan dari suku awal hingga memudahkan penggunaan hasil konvergensi ketika barisan hanya diketahui memiliki bentuk sederhana setelah indeks tertentu.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa perubahan pada tak berhingga banyak suku tidak berpengaruh hanya dari prinsip perubahan berhingga suku awal adalah tidak sah.</p>
  </details>

  <details>
  <summary><h3>E. Contoh barisan bolak-balik pada metrik Euklides dan metrik l_1</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membandingkan konvergensi subbarisan bolak-balik dalam R² dengan dua metrik yang berbeda.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung limit subbarisan dan menguji konvergensi barisan pada metrik Euklides serta metrik l_1.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk barisan titik di R², konvergensi dapat diuji memakai jarak Euklides atau jarak l_1 sesuai metrik yang ditetapkan. Dua subbarisan dengan limit berbeda meniadakan konvergensi dalam masing-masing metrik (Munkres, 2000, §21).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk u = (u_1,u_2) dan v = (v_1,v_2) dalam R², d_2(u,v) = √((u_1−v_1)² + (u_2−v_2)²) dan d_1(u,v) = |u_1−v_1| + |u_2−v_2|.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil x_n = ((−1)^n,(−1)^n); untuk k dalam N, x_{2k} = (1,1) dan x_{2k−1} = (−1,−1); jarak kedua limit adalah d_2((1,1),(−1,−1)) = 2√2 dan d_1((1,1),(−1,−1)) = 4.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Barisan x_n = ((−1)^n,(−1)^n) memiliki subbarisan genap konstan di (1,1) dan subbarisan ganjil konstan di (−1,−1). Karena kedua titik itu berbeda, barisan tidak konvergen baik untuk d_2 maupun d_1; jarak antartitik limit masing-masing adalah 2√2 dan 4. Latihan: Untuk z_n = ((−1)^n,0), hitung jarak antara dua limit subbarisannya menurut d_2 dan d_1.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membatasi contoh pada barisan di R² dengan metrik Euklides dan l_1, sedangkan Buku 01 membahas metrik dasar, Buku 02 himpunan terbuka dan tertutup, Buku 04 kelengkapan, Buku 09 topologi umum, dan Calculus Buku 39 garis bilangan real.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh ini menerapkan kriteria divergensi subbab C dan memperlihatkan bagaimana rumus jarak menentukan nilai jarak tanpa mengubah kesimpulan divergensinya.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung jarak Euklides sebagai jumlah nilai mutlak koordinat, atau jarak l_1 sebagai akar jumlah kuadrat selisih koordinat, mencampuradukkan kedua metrik.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Aljabar Limit pada Ruang Bernorma dan Koordinat</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas operasi pada limit barisan, perilaku fungsi jarak, konvergensi di ruang produk, serta perbandingan metrik koordinat. Hasil-hasilnya digunakan untuk menghubungkan perhitungan koordinat dengan konvergensi dalam ruang metrik.</p>

  <details>
  <summary><h3>A. Operasi penjumlahan dan perkalian skalar barisan di R^k</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa bahwa penjumlahan dan perkalian skalar mempertahankan limit barisan di R^k.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan limit kombinasi linear dua barisan konvergen di R^k.</p>

  <h4>Poin bahasan</h4>
  <p>Konvergensi dalam metrik Euclid pada R^k setara dengan konvergensi tiap koordinat, sehingga operasi koordinat dapat digunakan untuk menghitung limit barisan. Jika x_n → x dan y_n → y, maka x_n + y_n → x + y, dan untuk skalar c berlaku cx_n → cx (Munkres, 2000; Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk x_n = (x_n1, …, x_nk) dan x = (x_1, …, x_k) di R^k, x_n → x berarti untuk setiap i dari 1 sampai k berlaku x_ni → x_i; operasi vektor didefinisikan oleh (x_n + y_n)i = x_ni + y_ni dan (cx_n)i = c x_ni.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Jika x_n → x dan y_n → y, maka untuk setiap i berlaku x_ni + y_ni → x_i + y_i; (2) Jika x_n → x dan c ∈ R, maka untuk setiap i berlaku c x_ni → c x_i; (3) Akibatnya x_n + y_n → x + y dan cx_n → cx.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di R², jika x_n = (2 + 1/n, 3 − 2/n) dan y_n = (−1 + 2/n, 4 + 1/n), maka x_n → (2, 3), y_n → (−1, 4), dan 2x_n + y_n → (3, 10). Latihan: tentukan limit 3(1 + 2/n, −2 + 1/n) − (2 − 1/n, 5 + 3/n).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memakai metrik dasar dari Buku 01, tidak mengembangkan teori himpunan terbuka dan tertutup dari Buku 02, kelengkapan dari Buku 04, topologi umum dari Buku 09, ataupun garis bilangan real dalam Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Aturan operasi limit ini menjadi dasar untuk menilai konvergensi koordinat pada ruang produk di Subbab D.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah mengalikan dua vektor koordinat demi koordinat lalu menganggap hasilnya sebagai perkalian skalar, padahal operasi yang dibahas di sini adalah penjumlahan vektor dan perkalian dengan skalar.</p>
  </details>

  <details>
  <summary><h3>B. Sifat jarak d(x_n, y_n) → d(x, y) oleh ketaksamaan segitiga terbalik</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa kontinuitas fungsi jarak terhadap perubahan kedua titiknya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan konvergensi jarak antara dua barisan dari konvergensi masing-masing barisan.</p>

  <h4>Poin bahasan</h4>
  <p>Ketaksamaan segitiga terbalik memberi batas |d(x_n,y_n) − d(x,y)| ≤ d(x_n,x) + d(y_n,y). Jika kedua ruas jarak di sebelah kanan menuju nol, jarak antartitik pada ruas kiri juga konvergen ke d(x,y) (Munkres, 2000; Ó Searcóid, 2006).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam ruang metrik (X,d), apabila x_n → x dan y_n → y, maka konvergensi jarak yang dimaksud adalah barisan bilangan real d(x_n,y_n) → d(x,y).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) |d(x_n,y_n) − d(x,y_n)| ≤ d(x_n,x); (2) |d(x,y_n) − d(x,y)| ≤ d(y_n,y); (3) Dengan ketaksamaan segitiga, |d(x_n,y_n) − d(x,y)| ≤ d(x_n,x) + d(y_n,y) → 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di R dengan d(u,v)=|u−v|, ambil x_n = 1 + 1/n dan y_n = 4 − 1/n; maka d(x_n,y_n) = 3 − 2/n → 3 = d(1,4). Latihan: untuk x_n = −2 + 3/n dan y_n = 1 + 1/n di R, hitung limit d(x_n,y_n).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memakai metrik dasar dari Buku 01, tidak mengembangkan teori himpunan terbuka dan tertutup dari Buku 02, kelengkapan dari Buku 04, topologi umum dari Buku 09, ataupun garis bilangan real dalam Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Hasil ini mendukung analisis konvergensi koordinat dan produk yang dibahas pada Subbab D dan E.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyimpulkan d(x_n,y_n) → d(x,y) hanya dari x_n → x tanpa memeriksa bahwa y_n juga konvergen ke y.</p>
  </details>

  <details>
  <summary><h3>C. Limit jarak titik ke himpunan d(x_n, A) → d(x, A)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa kestabilan jarak dari titik yang berubah terhadap suatu himpunan tetap.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan bahwa fungsi jarak ke himpunan tak kosong berubah paling banyak sebesar jarak antara titik-titiknya.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk A tak kosong, jarak titik ke himpunan d(x,A) didefinisikan sebagai infimum jarak d(x,a) untuk a ∈ A. Ketaksamaan segitiga terbalik menghasilkan |d(x_n,A) − d(x,A)| ≤ d(x_n,x), sehingga x_n → x mengakibatkan d(x_n,A) → d(x,A) (Munkres, 2000; Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk A ⊆ X tak kosong, d(x,A) = inf{d(x,a) : a ∈ A}; jika x_n → x, maka d(x_n,A) → d(x,A).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Untuk setiap a ∈ A, d(x_n,a) ≤ d(x_n,x) + d(x,a), sehingga d(x_n,A) ≤ d(x_n,x) + d(x,A); (2) Dengan menukar x_n dan x diperoleh d(x,A) ≤ d(x_n,x) + d(x_n,A); (3) Maka |d(x_n,A) − d(x,A)| ≤ d(x_n,x) → 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di R dengan A = {0}, d(x,A)=|x|; untuk x_n = 2 + 1/n, diperoleh d(x_n,A)=2 + 1/n → 2=d(2,A). Latihan: di R, ambil A={3} dan x_n=1−2/n; tentukan limit d(x_n,A).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memakai metrik dasar dari Buku 01, tidak mengembangkan teori himpunan terbuka dan tertutup dari Buku 02, kelengkapan dari Buku 04, topologi umum dari Buku 09, ataupun garis bilangan real dalam Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Fungsi jarak ke himpunan menghubungkan konvergensi titik dengan pembahasan himpunan tertutup dalam Buku 02.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menganggap infimum d(x,A) selalu dicapai oleh suatu a ∈ A, padahal pencapaian itu tidak dijamin tanpa syarat tambahan.</p>
  </details>

  <details>
  <summary><h3>D. Konvergensi barisan dalam ruang produk X × Y</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa hubungan konvergensi pada ruang produk dengan konvergensi tiap komponen.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menguji konvergensi barisan di X × Y melalui kedua proyeksi koordinatnya.</p>

  <h4>Poin bahasan</h4>
  <p>Dalam topologi produk pada X × Y, suatu barisan konvergen jika dan hanya jika kedua barisan komponennya konvergen pada ruang masing-masing. Untuk metrik produk d((x,y),(u,v)) = max{d_X(x,u), d_Y(y,v)}, syarat ini langsung mengikuti definisi konvergensi metrik (Munkres, 2000; Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada X × Y dengan metrik d((x,y),(u,v)) = max{d_X(x,u), d_Y(y,v)}, berlaku (x_n,y_n) → (x,y) jika dan hanya jika x_n → x di X dan y_n → y di Y.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) d((x_n,y_n),(x,y)) = max{d_X(x_n,x), d_Y(y_n,y)}; (2) Jika jarak produk menuju nol, masing-masing jarak komponen menuju nol; (3) Jika kedua jarak komponen menuju nol, nilai maksimum keduanya juga menuju nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di R × R dengan metrik maksimum, jika x_n=1/n dan y_n=2/n, maka d((x_n,y_n),(0,0))=max{1/n,2/n}=2/n → 0. Latihan: hitung limit jarak produk maksimum untuk (x_n,y_n)=(3/n,1/n²) terhadap (0,0).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memakai metrik dasar dari Buku 01, tidak mengembangkan teori himpunan terbuka dan tertutup dari Buku 02, kelengkapan dari Buku 04, topologi umum dari Buku 09, ataupun garis bilangan real dalam Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Karakterisasi komponen ini menjadi landasan untuk membandingkan metrik koordinat pada Subbab E.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyimpulkan konvergensi pasangan hanya dari konvergensi komponen pertama tanpa memeriksa komponen kedua.</p>
  </details>

  <details>
  <summary><h3>E. Pembanding kecepatan konvergensi pada metrik sup versus l_1</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membandingkan besar galat koordinat dengan metrik sup dan metrik l_1 di R^k.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memperoleh batas galat antara kedua metrik dan menyimpulkan kesetaraan konvergensi di dimensi hingga.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk v ∈ R^k, norma sup tidak melebihi norma l_1, sedangkan norma l_1 tidak melebihi k kali norma sup. Karena itu, kedua metrik menghasilkan konvergensi yang sama di R^k, meskipun nilai galat numeriknya dapat berbeda (Munkres, 2000; Carothers, 2000).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk v=(v_1,…,v_k) ∈ R^k, tetapkan ||v||∞ = max_i |v_i| dan ||v||_1 = Σ_i |v_i|; metrik terkait ialah d∞(u,v)=||u−v||∞ dan d_1(u,v)=||u−v||_1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) ||v||∞ ≤ ||v||_1; (2) ||v||_1 ≤ k||v||∞; (3) Untuk barisan x_n dan x di R^k, d∞(x_n,x) → 0 jika dan hanya jika d_1(x_n,x) → 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk v=(1/4,−1/2,1/8) di R³, ||v||∞=1/2 dan ||v||_1=7/8; batas 1/2 ≤ 7/8 ≤ 3/2 terpenuhi. Latihan: untuk w=(−2/5,1/10,3/5,−1/5), hitung ||w||∞ dan ||w||_1 serta periksa kedua batas untuk k=4.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memakai metrik dasar dari Buku 01, tidak mengembangkan teori himpunan terbuka dan tertutup dari Buku 02, kelengkapan dari Buku 04, topologi umum dari Buku 09, ataupun garis bilangan real dalam Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Perbandingan ini memperjelas mengapa pilihan metrik koordinat yang berbeda tetap memberi konvergensi sama di R^k.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menganggap laju galat numerik pada norma sup dan norma l_1 selalu sama, padahal yang dijamin adalah batas perbandingan dan kesetaraan konvergensi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Kontinuitas Titik Secara Epsilon-Delta</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas kontinuitas fungsi di satu titik melalui definisi epsilon-delta dan formulasi bola terbuka. Contoh dan prosedur pembuktian menekankan pemilihan δ yang sesuai dengan ε serta titik yang diperiksa.</p>

  <details>
  <summary><h3>A. Definisi formal kontinuitas f : (X, d_X) → (Y, d_Y) di titik x_0</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa definisi kontinuitas di titik x_0 menggunakan jarak pada domain dan kodomain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menyatakan dan menerapkan kuantor epsilon-delta untuk menguji kontinuitas fungsi di titik yang ditentukan.</p>

  <h4>Poin bahasan</h4>
  <p>Fungsi f kontinu di x_0 apabila untuk setiap ε lebih dari 0 terdapat δ lebih dari 0 sehingga d_X(x,x_0) kurang dari δ mengakibatkan d_Y(f(x),f(x_0)) kurang dari ε. Definisi ini menggunakan metrik masing-masing ruang dan merupakan kriteria kontinuitas pada ruang metrik (Munkres, 2000, §18; Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>f kontinu di x_0 ∈ X jika dan hanya jika untuk setiap ε lebih dari 0 terdapat δ lebih dari 0 sehingga untuk setiap x ∈ X, d_X(x,x_0) kurang dari δ mengakibatkan d_Y(f(x),f(x_0)) kurang dari ε.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tetapkan ε lebih dari 0; (2) pilih δ lebih dari 0; (3) buktikan bahwa d_X(x,x_0) kurang dari δ mengakibatkan d_Y(f(x),f(x_0)) kurang dari ε.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk f(x)=2x pada R bermetrik biasa dan x_0=1, jika ε=0,4, pilihan δ=0,2 memberi |f(x)−f(1)|=2|x−1| kurang dari 0,4 saat |x−1| kurang dari 0,2. Latihan: tentukan δ yang memadai untuk f(x)=3x−2 di x_0=2 ketika ε=0,6.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini mengasumsikan metrik dasar dari Buku 01, tidak mengembangkan teori himpunan terbuka dan tertutup dari Buku 02, kelengkapan dari Buku 04, topologi umum dari Buku 09, atau kajian garis bilangan real pada Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Definisi ini menjadi landasan bagi formulasi bola terbuka pada Subbab B dan metode pembuktian pada Subbab F.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah memilih δ sebelum menetapkan ε atau membalik urutan kuantor sehingga δ tidak lagi boleh bergantung pada ε.</p>
  </details>

  <details>
  <summary><h3>B. Formulasi bola terbuka: f(B_X(x_0, δ)) ⊆ B_Y(f(x_0), ε)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menyatakan kontinuitas di titik melalui citra bola di domain yang termuat dalam bola di kodomain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menerjemahkan syarat epsilon-delta menjadi inklusi bola terbuka dengan pusat dan jari-jari yang tepat.</p>

  <h4>Poin bahasan</h4>
  <p>Bola terbuka bermeterik didefinisikan oleh syarat jarak kurang dari jari-jari, sehingga syarat epsilon-delta setara dengan inklusi citra bola domain ke bola kodomain. Formulasi ini menyatakan kontinuitas lokal dalam bahasa topologi metrik (Munkres, 2000, §§18, 20).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>B_X(x_0,δ) = {x ∈ X : d_X(x,x_0) kurang dari δ} dan B_Y(f(x_0),ε) = {y ∈ Y : d_Y(y,f(x_0)) kurang dari ε}; kontinuitas di x_0 berarti untuk setiap ε lebih dari 0 terdapat δ lebih dari 0 dengan f(B_X(x_0,δ)) ⊆ B_Y(f(x_0),ε).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk f(x)=3x+1 pada R bermetrik biasa, f(B_R(2,δ)) ⊆ B_R(7,ε) dijamin oleh δ=ε/3, sebab |f(x)−7|=3|x−2|.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ambil ε=0,9 dan δ=0,3 untuk f(x)=3x+1 dengan pusat x_0=2; setiap x dalam B_R(2,0,3) memenuhi |f(x)−7| kurang dari 0,9, sehingga inklusi bola berlaku. Latihan: untuk f(x)=−2x+5 dengan pusat x_0=1 dan ε=0,8, tentukan δ yang membuat inklusi tersebut berlaku.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini mengasumsikan metrik dasar dari Buku 01, tidak mengembangkan teori himpunan terbuka dan tertutup dari Buku 02, kelengkapan dari Buku 04, topologi umum dari Buku 09, atau kajian garis bilangan real pada Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Inklusi bola ini menghubungkan definisi titik pada Subbab A dengan konsep topologi metrik yang dibahas dalam Buku 02.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menukar bola domain dan bola kodomain atau menggunakan pusat f(x_0) pada bola di domain.</p>
  </details>

  <details>
  <summary><h3>C. Ketergantungan δ terhadap ε dan titik x_0</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan bagaimana pilihan δ dapat bergantung pada ε dan lokasi titik kontinuitas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan apakah suatu pilihan δ memenuhi kuantor definisi ketika ε atau x_0 berubah.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi mengizinkan δ bergantung pada ε dan x_0, tetapi δ harus bekerja untuk semua x yang memenuhi syarat jarak di sekitar x_0. Untuk fungsi tertentu, pilihan δ dapat seragam terhadap x_0, sedangkan untuk fungsi lain pilihan yang memadai dapat berubah menurut titik (Munkres, 2000, §18; Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pilihan δ = δ(ε,x_0) berarti δ ditentukan setelah ε dan x_0 diberikan; syaratnya δ lebih dari 0 dan d_X(x,x_0) kurang dari δ mengakibatkan d_Y(f(x),f(x_0)) kurang dari ε untuk setiap x ∈ X.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk f(x)=x² pada R dan x_0 tertentu, pilih δ = min(1, ε/(2|x_0|+1)); jika |x−x_0| kurang dari δ, maka |x²−x_0²| = |x−x_0||x+x_0| kurang dari δ(2|x_0|+1) dan tidak melebihi ε.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk f(x)=x², x_0=2, dan ε=0,5, pilihan δ=min(1,0,5/5)=0,1; jika |x−2| kurang dari 0,1, maka |x²−4|=|x−2||x+2| kurang dari 0,1×5=0,5. Latihan: untuk f(x)=x², x_0=3, dan ε=0,4, hitung δ dari rumus pada subbab ini.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini mengasumsikan metrik dasar dari Buku 01, tidak mengembangkan teori himpunan terbuka dan tertutup dari Buku 02, kelengkapan dari Buku 04, topologi umum dari Buku 09, atau kajian garis bilangan real pada Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Ketergantungan pilihan δ menjadi pertimbangan utama saat menyusun pembuktian sistematis pada Subbab F.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menganggap δ harus selalu sama untuk semua ε dan semua x_0, padahal definisi hanya mensyaratkan keberadaan δ setelah ε dan x_0 ditetapkan.</p>
  </details>

  <details>
  <summary><h3>D. Kontinuitas fungsi konstan dan fungsi identitas pada sembarang metrik</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa kontinuitas fungsi konstan dan identitas tanpa membatasi ruang pada metrik tertentu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan kontinuitas kedua jenis fungsi tersebut langsung dari aksioma jarak.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk fungsi konstan, jarak antara nilai fungsi dan nilai di titik acuan selalu nol, sedangkan fungsi identitas mempertahankan jarak. Karena itu fungsi konstan kontinu untuk metrik apa pun pada domain dan kodomainnya, dan identitas kontinu pada ruang bermetrik yang sama (Munkres, 2000, §18; Ó Searcóid, 2006).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika c ∈ Y, fungsi konstan f(x)=c memenuhi d_Y(f(x),f(x_0))=0; fungsi identitas id_X:X→X, id_X(x)=x, memenuhi d_X(id_X(x),id_X(x_0))=d_X(x,x_0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk fungsi konstan, ambil δ=1 untuk setiap ε lebih dari 0; untuk identitas, ambil δ=ε, sehingga syarat jarak pada domain langsung menjadi syarat jarak pada kodomain.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada X={a,b} dengan d(a,b)=5, fungsi konstan f:X→R bernilai 7 memiliki jarak keluaran 0 untuk kedua titik, sedangkan id_X kontinu karena d(id_X(a),id_X(b))=5=d(a,b). Latihan: pada X={p,q} dengan d(p,q)=3, tentukan δ=ε untuk identitas ketika ε=1,2.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini mengasumsikan metrik dasar dari Buku 01, tidak mengembangkan teori himpunan terbuka dan tertutup dari Buku 02, kelengkapan dari Buku 04, topologi umum dari Buku 09, atau kajian garis bilangan real pada Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Kedua pembuktian ini memberikan kasus dasar untuk membandingkan fungsi umum pada Subbab A dan Subbab F.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyatakan bahwa fungsi identitas kontinu antara dua ruang berbeda tanpa memastikan metrik kodomain sama dengan metrik domain.</p>
  </details>

  <details>
  <summary><h3>E. Fungsi kontinu dari ruang metrik diskrit ke sembarang ruang metrik</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menunjukkan bahwa setiap fungsi dengan domain bermetrik diskrit kontinu di setiap titik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menggunakan sifat bola satu titik pada metrik diskrit untuk membuktikan kontinuitas fungsi sebarang.</p>

  <h4>Poin bahasan</h4>
  <p>Dalam metrik diskrit, jarak dua titik berbeda bernilai 1, sehingga bola berpusat di x_0 dengan jari-jari 1/2 hanya memuat x_0. Untuk setiap ε lebih dari 0, bola domain tersebut memastikan citra semua titik di dalamnya sama dengan f(x_0), sehingga fungsi ke ruang metrik mana pun kontinu (Munkres, 2000, §§18, 20; Copson, 1968).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Metrik diskrit pada X diberikan oleh d_X(x,y)=0 jika x=y dan d_X(x,y)=1 jika x ≠ y; untuk setiap fungsi f:X→Y dan x_0∈X, f kontinu di x_0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk setiap ε lebih dari 0, pilih δ=1/2; jika d_X(x,x_0) kurang dari δ, maka x=x_0, sehingga d_Y(f(x),f(x_0))=0 kurang dari ε.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ambil X={a,b} dengan metrik diskrit dan Y=R bermetrik biasa, serta f(a)=2 dan f(b)=100; pada x_0=a, pilihan δ=1/2 bekerja untuk ε=0,01 karena bola domain hanya berisi a. Latihan: gunakan δ=1/2 untuk memeriksa kontinuitas fungsi g pada X={p,q,r} dengan nilai g(p)=−4, g(q)=0, dan g(r)=9 di titik q ketika ε=0,2.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini mengasumsikan metrik dasar dari Buku 01, tidak mengembangkan teori himpunan terbuka dan tertutup dari Buku 02, kelengkapan dari Buku 04, topologi umum dari Buku 09, atau kajian garis bilangan real pada Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Sifat ini merupakan penerapan langsung definisi epsilon-delta dari Subbab A pada contoh metrik khusus.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menganggap kontinuitas tersebut bergantung pada jarak antarnilai di Y, padahal bola domain yang hanya berisi x_0 sudah mencukupi.</p>
  </details>

  <details>
  <summary><h3>F. Langkah sistematis pembuktian kontinuitas dengan metode δ(ε)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menyusun urutan kerja pembuktian dari target keluaran menuju pilihan δ dan verifikasi akhir.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menghasilkan pembuktian epsilon-delta yang menunjukkan secara eksplisit hubungan antara δ dan ε.</p>

  <h4>Poin bahasan</h4>
  <p>Pembuktian dimulai dengan mengambil ε lebih dari 0, lalu memilih δ yang menjamin jarak keluaran memenuhi batas yang diminta ketika jarak masukan kurang dari δ. Untuk fungsi kuadrat, pemfaktoran selisih dan pembatasan salah satu faktor dapat menghasilkan δ eksplisit (Munkres, 2000, §18; Carothers, 2000).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pembuktian dengan metode δ(ε) harus menunjukkan bahwa untuk setiap ε lebih dari 0 terdapat δ lebih dari 0 sehingga seluruh x ∈ X dengan d_X(x,x_0) kurang dari δ memenuhi d_Y(f(x),f(x_0)) kurang dari ε.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil ε lebih dari 0; (2) tetapkan δ=min(1,ε/5); (3) untuk f(x)=x² di x_0=2, gunakan |x−2| kurang dari δ sehingga |x+2| kurang dari 5 dan |x²−4| kurang dari 5δ, yang tidak melebihi ε.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk f(x)=x² di x_0=2 dan ε=0,5, δ=min(1,0,1)=0,1; apabila |x−2| kurang dari 0,1, maka |x+2| kurang dari 5 dan |x²−4| kurang dari 0,5. Latihan: untuk f(x)=x² di x_0=1 dan ε=0,3, hitung δ dengan pola δ=min(1,ε/3) dan verifikasi batas keluaran.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini mengasumsikan metrik dasar dari Buku 01, tidak mengembangkan teori himpunan terbuka dan tertutup dari Buku 02, kelengkapan dari Buku 04, topologi umum dari Buku 09, atau kajian garis bilangan real pada Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Langkah pembuktian ini menggabungkan definisi pada Subbab A dan analisis ketergantungan δ pada Subbab C.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menggunakan batas |x+2| kurang dari 5 tanpa terlebih dahulu memastikan |x−2| kurang dari 1.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Karakterisasi Sekuensial Kontinuitas</h2></summary>

<p><strong>Catatan:</strong> Bab ini membuktikan kesetaraan definisi ε-δ dan kriteria sekuensial untuk kontinuitas pada ruang metrik. Kriteria tersebut digunakan untuk membangun barisan penyangkal dan membandingkan pemeriksaan kontinuitas melalui jarak.</p>

  <details>
  <summary><h3>A. Ekuivalensi definisi ε-δ dan x_n → x_0 ⇒ f(x_n) → f(x_0)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa kesetaraan kontinuitas di titik dengan pelestarian limit barisan yang menuju titik tersebut.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menyatakan kriteria sekuensial kontinuitas untuk fungsi antara dua ruang metrik dan menerapkannya pada barisan tertentu.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk ruang metrik X dan Y, fungsi f kontinu di x_0 jika dan hanya jika setiap barisan (x_n) di X yang konvergen ke x_0 menghasilkan barisan (f(x_n)) yang konvergen ke f(x_0). Kriteria ini menghubungkan definisi lingkungan metrik dengan perilaku barisan (Munkres, 2000, §21; Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk x_0 ∈ X, f kontinu di x_0 berarti untuk setiap ε lebih dari 0 terdapat δ lebih dari 0 sehingga d_X(x,x_0) kurang dari δ mengakibatkan d_Y(f(x),f(x_0)) kurang dari ε; secara ekuivalen, untuk setiap barisan (x_n) dengan x_n → x_0 berlaku f(x_n) → f(x_0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil x_n = 1 + 1/n, sehingga x_n → 1. (2) Untuk f(x) = x², f(x_n) = 1 + 2/n + 1/n². (3) Karena 2/n + 1/n² → 0, diperoleh f(x_n) → 1 = f(1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk f(x) = x² pada R, barisan x_n = 1 + 1/n memenuhi x_n → 1 dan f(x_n) = 1 + 2/n + 1/n² → 1 = f(1). Latihan: Ambil g(x) = 2x + 3 dan barisan y_n = 4 + 1/n; tentukan limit y_n dan g(y_n).</p>

  <h4>Batas Cakupan</h4>
  <p>Bab ini menggunakan konsep ruang metrik dari Buku 01, tidak mengulang teori himpunan terbuka dan tertutup Buku 02, tidak membahas kelengkapan Buku 04, tidak menggeneralisasi ke topologi umum Buku 09, dan tidak menggantikan pembahasan garis bilangan real pada Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Kriteria ini menjadi alat dasar bagi pembahasan limit fungsi dan kontinuitas pada bab-bab berikutnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang umum ialah memeriksa hanya satu barisan yang menuju x_0 lalu menyimpulkan bahwa f kontinu, padahal kriteria menuntut hasil untuk setiap barisan demikian.</p>
  </details>

  <details>
  <summary><h3>B. Pembuktian arah ε-δ ke sekuensial secara langsung</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa bagaimana pilihan δ dari kontinuitas ε-δ memaksa citra setiap barisan konvergen memiliki limit yang tepat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menggunakan satu δ yang sesuai untuk ε tetap guna membuktikan konvergensi citra suatu barisan.</p>

  <h4>Poin bahasan</h4>
  <p>Andaikan f kontinu di x_0 dan x_n → x_0; untuk setiap ε lebih dari 0, pilih δ lebih dari 0 sesuai definisi kontinuitas. Karena akhirnya d_X(x_n,x_0) kurang dari δ, akhirnya d_Y(f(x_n),f(x_0)) kurang dari ε, sehingga f(x_n) → f(x_0) (Munkres, 2000, §21).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Konvergensi x_n → x_0 berarti untuk setiap δ lebih dari 0 terdapat N sehingga n ≥ N mengakibatkan d_X(x_n,x_0) kurang dari δ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tetapkan ε lebih dari 0. (2) Pilih δ lebih dari 0 sehingga d_X(x,x_0) kurang dari δ mengakibatkan d_Y(f(x),f(x_0)) kurang dari ε. (3) Pilih N sehingga n ≥ N mengakibatkan d_X(x_n,x_0) kurang dari δ; maka d_Y(f(x_n),f(x_0)) kurang dari ε.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk f(x) = 3x + 1 di R dan x_0 = 2, jika |x − 2| kurang dari δ = ε/3, maka |f(x) − 7| = 3|x − 2| kurang dari ε. Barisan x_n = 2 + 1/n menghasilkan f(x_n) = 7 + 3/n → 7. Latihan: Untuk h(x) = 5x − 2 di x_0 = 1, tentukan δ yang menjamin |h(x) − 3| kurang dari 0,2.</p>

  <h4>Batas Cakupan</h4>
  <p>Bab ini menggunakan konsep ruang metrik dari Buku 01, tidak mengulang teori himpunan terbuka dan tertutup Buku 02, tidak membahas kelengkapan Buku 04, tidak menggeneralisasi ke topologi umum Buku 09, dan tidak menggantikan pembahasan garis bilangan real pada Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Pembuktian langsung ini melengkapi definisi kontinuitas ε-δ yang diperkenalkan dalam pembahasan kontinuitas fungsi.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang umum ialah memilih δ bergantung pada n, padahal untuk ε yang telah ditetapkan kontinuitas menyediakan satu δ yang berlaku bagi semua suku.</p>
  </details>

  <details>
  <summary><h3>C. Pembuktian arah sekuensial ke ε-δ melalui kontradiksi</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa pembuktian bahwa kegagalan kontinuitas ε-δ menghasilkan barisan penyangkal yang melanggar kriteria sekuensial.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membangun barisan yang mendekati x_0 tetapi citranya tetap berjarak dari f(x_0) sekurang-kurangnya sebesar suatu ε tetap.</p>

  <h4>Poin bahasan</h4>
  <p>Jika f tidak kontinu di x_0, terdapat ε_0 lebih dari 0 sehingga untuk setiap δ lebih dari 0 ada x dengan d_X(x,x_0) kurang dari δ tetapi d_Y(f(x),f(x_0)) sekurang-kurangnya ε_0. Dengan mengambil δ = 1/n diperoleh barisan x_n → x_0 yang citranya tidak konvergen ke f(x_0), bertentangan dengan kriteria sekuensial (Munkres, 2000, §21; Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Penyangkal kontinuitas di x_0 adalah ε_0 lebih dari 0 sehingga untuk setiap δ lebih dari 0 terdapat x ∈ X dengan d_X(x,x_0) kurang dari δ dan d_Y(f(x),f(x_0)) ≥ ε_0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Andaikan kriteria sekuensial berlaku tetapi f tidak kontinu di x_0. (2) Ambil ε_0 sebagai penyangkal dan, untuk tiap n ≥ 1, pilih x_n dengan d_X(x_n,x_0) kurang dari 1/n serta d_Y(f(x_n),f(x_0)) ≥ ε_0. (3) Maka x_n → x_0 tetapi f(x_n) tidak menuju f(x_0), suatu kontradiksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Definisikan f(0) = 0 dan f(x) = 1 untuk x ≠ 0. Barisan x_n = 1/n menuju 0, tetapi f(x_n) = 1 untuk setiap n, sehingga f(x_n) tidak menuju f(0) dan f tidak kontinu di 0. Latihan: Untuk q(0) = 0 dan q(x) = 2 jika x ≠ 0, buat barisan penyangkal di 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Bab ini menggunakan konsep ruang metrik dari Buku 01, tidak mengulang teori himpunan terbuka dan tertutup Buku 02, tidak membahas kelengkapan Buku 04, tidak menggeneralisasi ke topologi umum Buku 09, dan tidak menggantikan pembahasan garis bilangan real pada Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Konstruksi ini menjadi dasar uji sekuensial untuk menunjukkan ketakkontinuan dalam analisis real dan ruang metrik.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang umum ialah hanya memperoleh x_n → x_0 tanpa memastikan bahwa jarak d_Y(f(x_n),f(x_0)) tetap sekurang-kurangnya ε_0.</p>
  </details>

  <details>
  <summary><h3>D. Uji ketakkontinuan dengan barisan penyangkal konkret</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa cara membuktikan ketakkontinuan dengan memilih barisan tertentu yang citranya gagal menuju nilai fungsi di titik yang dituju.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memilih dan memverifikasi barisan konkret sebagai saksi ketakkontinuan di suatu titik.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk membuktikan f tidak kontinu di x_0, cukup menemukan satu barisan x_n → x_0 yang citranya tidak konvergen ke f(x_0). Kriteria sekuensial karena itu mengubah pembuktian ketakkontinuan menjadi pemeriksaan limit barisan yang terpilih (Munkres, 2000, §18, §21).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Barisan penyangkal bagi kontinuitas f di x_0 ialah barisan (x_n) dengan x_n → x_0 tetapi f(x_n) tidak → f(x_0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tetapkan titik x_0 dan hitung f(x_0). (2) Pilih x_n yang menuju x_0 dan hitung f(x_n). (3) Tunjukkan bahwa terdapat ε_0 lebih dari 0 sehingga untuk setiap N ada n ≥ N dengan d_Y(f(x_n),f(x_0)) ≥ ε_0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Definisikan f(0) = 0 dan f(x) = sin(1/x) untuk x ≠ 0. Untuk x_n = 1/(π/2 + 2πn), berlaku x_n → 0 dan f(x_n) = 1 untuk setiap n, sehingga f(x_n) tidak menuju f(0) = 0. Latihan: Untuk r(0) = 0 dan r(x) = cos(1/x) jika x ≠ 0, pilih barisan yang membuktikan r tidak kontinu di 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Bab ini menggunakan konsep ruang metrik dari Buku 01, tidak mengulang teori himpunan terbuka dan tertutup Buku 02, tidak membahas kelengkapan Buku 04, tidak menggeneralisasi ke topologi umum Buku 09, dan tidak menggantikan pembahasan garis bilangan real pada Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Teknik barisan penyangkal berkaitan dengan penggunaan kriteria sekuensial dalam membedakan kontinuitas dan ketakkontinuan fungsi.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang umum ialah menyimpulkan ketakkontinuan hanya karena citra satu barisan tidak konvergen, tanpa memastikan bahwa barisan asal benar-benar menuju titik yang diuji.</p>
  </details>

  <details>
  <summary><h3>E. Contoh perbandingan uji ε-δ dan uji sekuensial pada fungsi jarak</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membandingkan pembuktian kontinuitas fungsi jarak melalui estimasi ε-δ dan melalui perilaku barisan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan kontinuitas fungsi jarak dengan ketaksamaan segitiga dan memverifikasinya menggunakan kriteria sekuensial.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk titik tetap a dalam ruang metrik X, fungsi jarak f(x) = d_X(x,a) memenuhi |f(x) − f(y)| ≤ d_X(x,y), sehingga kontinu di setiap titik. Estimasi ini memberi bukti ε-δ langsung, sedangkan kriteria sekuensial memberi bukti dengan mengambil limit kedua ruas ketaksamaan (Munkres, 2000, §20, §21; Ó Searcóid, 2006).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi jarak terhadap a ∈ X adalah f: X → R yang didefinisikan oleh f(x) = d_X(x,a); untuk semua x,y ∈ X berlaku |f(x) − f(y)| ≤ d_X(x,y).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Untuk bukti ε-δ, tetapkan x_0 ∈ X dan pilih δ = ε. (2) Jika d_X(x,x_0) kurang dari δ, maka |f(x) − f(x_0)| ≤ d_X(x,x_0) kurang dari ε. (3) Jika x_n → x_0, maka |f(x_n) − f(x_0)| ≤ d_X(x_n,x_0) → 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada R dengan metrik biasa, ambil a = 2 sehingga f(x) = |x − 2|. Di x_0 = 2, pilihan δ = ε memberi |f(x) − f(2)| = |x − 2| kurang dari ε; untuk x_n = 2 + 3/n, diperoleh f(x_n) = 3/n → 0 = f(2). Latihan: Untuk fungsi g(x) = |x + 1| dan x_0 = 0, tentukan δ dalam bukti ε-δ dan hitung limit g(1/n).</p>

  <h4>Batas Cakupan</h4>
  <p>Bab ini menggunakan konsep ruang metrik dari Buku 01, tidak mengulang teori himpunan terbuka dan tertutup Buku 02, tidak membahas kelengkapan Buku 04, tidak menggeneralisasi ke topologi umum Buku 09, dan tidak menggantikan pembahasan garis bilangan real pada Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Fungsi jarak menghubungkan kontinuitas dengan ketaksamaan segitiga yang digunakan dalam studi dasar ruang metrik.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang umum ialah menggunakan ketaksamaan |d_X(x,a) − d_X(x_0,a)| ≤ d_X(x,x_0) tanpa menyebut bahwa ketaksamaan itu berasal dari ketaksamaan segitiga.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Karakterisasi Topologis Melalui Prapeta</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas cara mengenali kontinuitas melalui prapeta himpunan terbuka dan tertutup, serta melalui kriteria barisan. Dibahas pula batas hubungan prapeta dengan operasi penutupan.</p>

  <details>
  <summary><h3>A. Prapeta himpunan terbuka oleh fungsi kontinu tetap terbuka</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menelaah karakterisasi kontinuitas melalui prapeta himpunan terbuka.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan bahwa prapeta setiap himpunan terbuka di ruang kodomain terbuka di ruang domain.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk fungsi kontinu f dari ruang metrik X ke Y, prapeta setiap himpunan terbuka U di Y merupakan himpunan terbuka di X. Kriteria ini merupakan bentuk topologis kontinuitas dan berlaku tanpa syarat bahwa f harus surjektif (Munkres, 2000, §18; Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Prapeta U oleh f adalah f⁻¹(U) = {x ∈ X: f(x) ∈ U}; kontinuitas f berarti f⁻¹(U) terbuka di X untuk setiap U terbuka di Y.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil U terbuka di Y. (2) Bentuk f⁻¹(U) = {x ∈ X: f(x) ∈ U}. (3) Jika f kontinu, f⁻¹(U) terbuka di X.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk f: ℝ → ℝ dengan f(x) = 2x dan U = (1, 5), diperoleh f⁻¹(U) = (1/2, 5/2), yang terbuka di ℝ. Latihan: Tentukan f⁻¹((2, 8)) untuk f(x) = 3x + 1 pada ℝ.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini tidak mengulang metrik dasar Buku 01 atau teori himpunan terbuka dan tertutup Buku 02, tidak mengembangkan kelengkapan Buku 04 maupun topologi umum Buku 09, dan tidak menggantikan kajian garis bilangan real pada Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Kriteria prapeta terbuka menjadi dasar bagi ekuivalensi definisi kontinuitas pada Subbab C.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyimpulkan bahwa f(U) terbuka untuk setiap U terbuka, padahal kontinuitas menjamin keterbukaan prapeta, bukan keterbukaan citra.</p>
  </details>

  <details>
  <summary><h3>B. Prapeta himpunan tertutup oleh fungsi kontinu tetap tertutup</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menurunkan kriteria kontinuitas melalui prapeta himpunan tertutup.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan bahwa kontinuitas mempertahankan sifat tertutup ketika diterapkan pada prapeta.</p>

  <h4>Poin bahasan</h4>
  <p>Jika f kontinu dan F tertutup di Y, maka f⁻¹(F) tertutup di X karena komplemennya adalah prapeta himpunan terbuka Y ∖ F. Sebaliknya, jika prapeta setiap himpunan tertutup di Y tertutup di X, maka f kontinu (Munkres, 2000, §18; Ó Searcóid, 2006).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk F ⊆ Y, berlaku X ∖ f⁻¹(F) = f⁻¹(Y ∖ F); karena itu, f kontinu jika dan hanya jika prapeta setiap himpunan tertutup di Y tertutup di X.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil F tertutup di Y. (2) Y ∖ F terbuka dan f⁻¹(Y ∖ F) terbuka di X. (3) Karena X ∖ f⁻¹(F) = f⁻¹(Y ∖ F), himpunan f⁻¹(F) tertutup di X.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk f(x) = x² pada ℝ dan F = {4}, diperoleh f⁻¹(F) = {−2, 2}, himpunan tertutup di ℝ. Latihan: Tentukan prapeta [1, 9] oleh f(x) = 2x − 1 pada ℝ.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini tidak mengulang metrik dasar Buku 01 atau teori himpunan terbuka dan tertutup Buku 02, tidak mengembangkan kelengkapan Buku 04 maupun topologi umum Buku 09, dan tidak menggantikan kajian garis bilangan real pada Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Karakterisasi tertutup ini ekuivalen dengan karakterisasi terbuka pada Subbab A dan dapat digunakan untuk menguji kontinuitas.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyatakan bahwa citra himpunan tertutup oleh fungsi kontinu selalu tertutup, padahal sifat yang dijamin adalah ketertutupan prapetanya.</p>
  </details>

  <details>
  <summary><h3>C. Ekuivalensi tiga definisi kontinuitas global dalam ruang metrik</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menghubungkan definisi epsilon-delta, kriteria prapeta terbuka, dan kriteria barisan untuk kontinuitas di seluruh domain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menunjukkan kesetaraan tiga kriteria kontinuitas global bagi fungsi antara dua ruang metrik.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk f: X → Y antara ruang metrik, kontinuitas di setiap titik ekuivalen dengan prapeta himpunan terbuka yang terbuka dan dengan pelestarian konvergensi barisan. Kriteria epsilon-delta berlaku pada setiap x ∈ X dengan pilihan δ yang dapat bergantung pada x dan ε (Munkres, 2000, §§18, 21; Carothers, 2000).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiga kriteria ekuivalen: (i) untuk setiap x ∈ X dan ε lebih dari 0, ada δ lebih dari 0 sehingga dX(x, y) kurang dari δ mengakibatkan dY(f(x), f(y)) kurang dari ε; (ii) prapeta setiap himpunan terbuka di Y terbuka di X; (iii) jika xn → x di X, maka f(xn) → f(x) di Y.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Uji epsilon-delta pada setiap x ∈ X. (2) Uji apakah f⁻¹(U) terbuka untuk setiap U terbuka di Y. (3) Uji apakah xn → x selalu mengakibatkan f(xn) → f(x); ketiga uji ekuivalen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk f(x) = 2x + 1 pada ℝ, jika ε lebih dari 0, pilih δ = ε/2; dari |x − y| kurang dari δ diperoleh |f(x) − f(y)| = 2|x − y| kurang dari ε. Latihan: Untuk f(x) = 3x, tentukan pilihan δ dalam fungsi ε yang membuktikan kontinuitas pada ℝ.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini tidak mengulang metrik dasar Buku 01 atau teori himpunan terbuka dan tertutup Buku 02, tidak mengembangkan kelengkapan Buku 04 maupun topologi umum Buku 09, dan tidak menggantikan kajian garis bilangan real pada Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Ekuivalensi ini menyatukan kriteria prapeta pada Subbab A dan B dengan kriteria barisan yang dibahas dalam teori ruang metrik.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menggunakan kriteria barisan untuk menyimpulkan kontinuitas tanpa memastikan bahwa semua barisan konvergen di domain memenuhi implikasi tersebut.</p>
  </details>

  <details>
  <summary><h3>D. Contoh peta kontinu yang tidak memetakan terbuka menjadi terbuka</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membedakan kontinuitas dari sifat memetakan himpunan terbuka ke himpunan terbuka.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memeriksa secara langsung bahwa suatu fungsi kontinu belum tentu merupakan peta terbuka.</p>

  <h4>Poin bahasan</h4>
  <p>Kontinuitas mengatur prapeta himpunan terbuka, sedangkan peta terbuka harus mengirim setiap himpunan terbuka di domain ke himpunan terbuka di kodomain. Fungsi f(x) = x² pada ℝ kontinu, tetapi citra himpunan terbuka (−1, 1) adalah [0, 1), yang tidak terbuka di ℝ (Munkres, 2000, §§18, 20; Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi f: X → Y disebut peta terbuka jika f(U) terbuka di Y untuk setiap U terbuka di X; sifat ini berbeda dari kontinuitas, yang mensyaratkan f⁻¹(V) terbuka di X untuk setiap V terbuka di Y.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil f: ℝ → ℝ, f(x) = x². (2) Pilih U = (−1, 1), terbuka di ℝ. (3) Hitung f(U) = [0, 1), yang tidak terbuka di ℝ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Fungsi f(x) = x² kontinu karena merupakan polinom, tetapi f((−1, 1)) = [0, 1); titik 0 tidak memiliki lingkungan terbuka yang seluruhnya termuat dalam [0, 1). Latihan: Untuk g(x) = x² pada ℝ, tentukan citra himpunan terbuka (1, 3) dan putuskan apakah citra itu terbuka.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini tidak mengulang metrik dasar Buku 01 atau teori himpunan terbuka dan tertutup Buku 02, tidak mengembangkan kelengkapan Buku 04 maupun topologi umum Buku 09, dan tidak menggantikan kajian garis bilangan real pada Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh ini memperjelas perbedaan antara prapeta pada Subbab A dan citra langsung suatu himpunan terbuka.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menganggap kontinuitas menjamin citra setiap himpunan terbuka terbuka, seperti terbantahkan oleh citra [0, 1) pada contoh.</p>
  </details>

  <details>
  <summary><h3>E. Hubungan prapeta penutup cl(f⁻¹(B)) ⊆ f⁻¹(cl(B))</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membuktikan inklusi antara penutupan prapeta dan prapeta penutupan untuk fungsi kontinu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan inklusi tersebut dan mengenali keadaan ketika inklusi bersifat ketat.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk f kontinu dan B ⊆ Y, berlaku cl(f⁻¹(B)) ⊆ f⁻¹(cl(B)), sebab f⁻¹(cl(B)) tertutup dan memuat f⁻¹(B). Kesamaan tidak selalu berlaku, sehingga inklusi ini tidak boleh diganti dengan identitas tanpa syarat tambahan (Munkres, 2000, §§17–18; Ó Searcóid, 2006).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>cl(A) menyatakan penutupan A dalam ruang yang memuat A; untuk f: X → Y kontinu dan B ⊆ Y, cl(f⁻¹(B)) ⊆ f⁻¹(cl(B)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Karena B ⊆ cl(B), berlaku f⁻¹(B) ⊆ f⁻¹(cl(B)). (2) Karena f kontinu dan cl(B) tertutup, f⁻¹(cl(B)) tertutup di X. (3) Maka cl(f⁻¹(B)) ⊆ f⁻¹(cl(B)).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ambil f(x) = x² pada ℝ dan B = (−1, 0). Maka f⁻¹(B) = ∅ sehingga cl(f⁻¹(B)) = ∅, sedangkan cl(B) = [−1, 0] dan f⁻¹(cl(B)) = {0}; inklusinya ketat. Latihan: Untuk f(x) = x² dan B = (1, 4), hitung kedua sisi inklusi tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini tidak mengulang metrik dasar Buku 01 atau teori himpunan terbuka dan tertutup Buku 02, tidak mengembangkan kelengkapan Buku 04 maupun topologi umum Buku 09, dan tidak menggantikan kajian garis bilangan real pada Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Inklusi ini menggunakan karakterisasi prapeta himpunan tertutup pada Subbab B dan konsep titik limit dalam pembahasan ruang metrik.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah membalik arah inklusi atau menyatakan kesamaan selalu berlaku tanpa memeriksa struktur fungsi dan himpunan B.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Limit Fungsi di Titik Limit</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas limit fungsi pada titik limit daerah asal, termasuk definisi metrik, ketunggalan, dan karakterisasi melalui barisan. Hubungan limit dengan kontinuitas serta contoh kegagalan limit di R² melengkapi pembahasan.</p>

  <details>
  <summary><h3>A. Definisi lim_{x→a} f(x) = L untuk a titik limit daerah asal</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa definisi ε–δ limit fungsi antara dua ruang metrik ketika a merupakan titik limit daerah asal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan dan menerapkan definisi limit fungsi dengan metrik pada daerah asal dan kodomain.</p>

  <h4>Poin bahasan</h4>
  <p>Limit ditentukan oleh perilaku f(x) saat x mendekati a dengan x berbeda dari a, sehingga nilai f(a) tidak menjadi syarat definisinya. Definisi ε–δ untuk fungsi pada ruang metrik memperluas pembahasan limit dan kontinuitas dalam topologi metrik (Munkres, 2000, §20; Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan (X,d_X) dan (Y,d_Y) ruang metrik, D ⊆ X, a titik limit D, dan f: D → Y. Pernyataan lim_{x→a} f(x) = L berarti untuk setiap ε lebih dari 0 terdapat δ lebih dari 0 sehingga untuk setiap x ∈ D, jika 0 kurang dari d_X(x,a) dan d_X(x,a) kurang dari δ, maka d_Y(f(x),L) kurang dari ε.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pilih ε lebih dari 0; (2) tentukan δ lebih dari 0; (3) buktikan bahwa x ∈ D dan 0 kurang dari d_X(x,a) kurang dari δ mengakibatkan d_Y(f(x),L) kurang dari ε.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk f(x)=x² pada D=R, limit f(x) saat x menuju 2 adalah 4: jika |x−2| kurang dari δ dan δ ≤ 1, maka |x+2| kurang dari 5; dengan δ=min(1, ε/5), diperoleh |x²−4|=|x−2||x+2| kurang dari ε. Latihan: tentukan limit x² saat x menuju 3 dengan pembuktian ε–δ.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menggunakan metrik dasar dari Buku 01, tidak mengembangkan teori himpunan terbuka dan tertutup Buku 02, kelengkapan Buku 04, topologi umum Buku 09, atau limit pada garis bilangan real dalam Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Definisi ini menjadi landasan untuk kontinuitas pada Subbab D dan terkait dengan topologi metrik pada Buku 03.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang umum ialah memasukkan x=a dalam syarat limit, padahal definisi hanya menguji x di daerah asal yang berbeda dari a.</p>
  </details>

  <details>
  <summary><h3>B. Ketunggalan limit fungsi dan ketidakbergantungan terhadap nilai f(a)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa alasan limit fungsi paling banyak satu dan tidak ditentukan oleh nilai fungsi tepat di titik pendekatan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan ketunggalan limit dan menjelaskan pengaruh perubahan nilai fungsi di titik a.</p>

  <h4>Poin bahasan</h4>
  <p>Jika dua nilai diklaim sebagai limit pada titik yang sama, ketaksamaan segitiga dan pilihan ε yang cukup kecil memaksa keduanya berjarak nol. Definisi limit mengabaikan nilai fungsi di a karena syaratnya hanya melibatkan x yang berbeda dari a (Munkres, 2000, §21; Carothers, 2000).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan notasi Subbab A, limit L bersifat tunggal: jika lim_{x→a} f(x)=L dan lim_{x→a} f(x)=M, maka L=M. Mengubah f(a), jika a ∈ D, tanpa mengubah nilai f(x) untuk x ∈ D dan x ≠ a tidak mengubah limit di a.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Andaikan L dan M keduanya limit; (2) untuk setiap ε lebih dari 0, pilih δ yang memenuhi syarat bagi L dan M; (3) gunakan d_Y(L,M) ≤ d_Y(L,f(x))+d_Y(f(x),M) untuk memperoleh d_Y(L,M) kurang dari 2ε, lalu ambil ε sekecil yang diperlukan sehingga L=M.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Definisikan f:R→R dengan f(x)=x untuk x ≠ 0 dan f(0)=7. Saat x menuju 0, |f(x)−0|=|x|, sehingga limitnya 0 meskipun f(0)=7; ketunggalan memastikan tidak ada nilai limit lain. Latihan: untuk g(x)=2x jika x ≠ 1 dan g(1)=−4, tentukan limit g saat x menuju 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menggunakan metrik dasar dari Buku 01, tidak mengembangkan teori himpunan terbuka dan tertutup Buku 02, kelengkapan Buku 04, topologi umum Buku 09, atau limit pada garis bilangan real dalam Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Ketunggalan limit mendukung karakterisasi barisan pada Subbab C dan pembahasan kontinuitas pada Subbab D.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan spesifik ialah menyimpulkan limit sama dengan f(a), meskipun perubahan f(a) saja tidak memengaruhi limit.</p>
  </details>

  <details>
  <summary><h3>C. Karakterisasi barisan untuk limit fungsi (x_n ≠ a, x_n → a)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa kesetaraan definisi limit fungsi dengan perilaku citra setiap barisan yang mendekati a tanpa mengambil nilai a.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji limit fungsi menggunakan barisan di daerah asal yang konvergen ke titik pendekatan.</p>

  <h4>Poin bahasan</h4>
  <p>Limit f(x) saat x menuju a sama dengan L jika dan hanya jika setiap barisan (x_n) di D dengan x_n ≠ a dan x_n → a memenuhi f(x_n) → L. Karakterisasi barisan mengubah persoalan limit menjadi konvergensi barisan dalam ruang metrik (Munkres, 2000, §21; Ó Searcóid, 2006).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk a titik limit D, lim_{x→a} f(x)=L jika dan hanya jika untuk setiap barisan (x_n) di D yang memenuhi x_n ≠ a untuk setiap n dan x_n → a, berlaku f(x_n) → L.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil barisan (x_n) ⊆ D dengan x_n ≠ a; (2) pastikan d_X(x_n,a) → 0; (3) uji apakah d_Y(f(x_n),L) → 0 untuk setiap barisan demikian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk f(x)=x² pada R dan a=2, setiap barisan x_n ≠ 2 dengan x_n → 2 memenuhi f(x_n)−4=(x_n−2)(x_n+2) → 0, sebab x_n+2 → 4; jadi f(x_n) → 4. Latihan: uji limit f(x)=3x−1 saat x menuju 2 menggunakan barisan x_n=2+1/n.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menggunakan metrik dasar dari Buku 01, tidak mengembangkan teori himpunan terbuka dan tertutup Buku 02, kelengkapan Buku 04, topologi umum Buku 09, atau limit pada garis bilangan real dalam Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Karakterisasi barisan ini menjadi alat untuk memeriksa kontinuitas pada Subbab D dan kegagalan limit pada Subbab E.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang umum ialah menguji hanya satu barisan menuju a lalu menganggap hasilnya cukup untuk membuktikan limit.</p>
  </details>

  <details>
  <summary><h3>D. Hubungan kontinuitas di a dengan lim_{x→a} f(x) = f(a)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa kesetaraan kontinuitas di a dengan keberadaan limit yang sama dengan nilai fungsi di titik tersebut.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kontinuitas di a dengan membandingkan limit fungsi dan nilai f(a).</p>

  <h4>Poin bahasan</h4>
  <p>Untuk a ∈ D, f kontinu di a tepat ketika lim_{x→a} f(x)=f(a), atau secara langsung ketika masukan yang cukup dekat dengan a menghasilkan keluaran yang cukup dekat dengan f(a). Kriteria ini menghubungkan definisi kontinuitas dengan limit metrik (Munkres, 2000, §18; Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan a ∈ D. Fungsi f kontinu di a jika untuk setiap ε lebih dari 0 terdapat δ lebih dari 0 sehingga untuk setiap x ∈ D, d_X(x,a) kurang dari δ mengakibatkan d_Y(f(x),f(a)) kurang dari ε. Jika a juga titik limit D, syarat ini setara dengan lim_{x→a} f(x)=f(a).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pastikan a ∈ D; (2) hitung atau tentukan lim_{x→a} f(x); (3) bandingkan hasilnya dengan f(a): f kontinu di a tepat ketika keduanya sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ambil f(x)=x² untuk x ∈ R dan a=3. Limitnya 9 karena |x²−9|=|x−3||x+3|, dan f(3)=9; maka f kontinu di 3. Latihan: tentukan apakah h(x)=x+2 untuk x ≠ 1 dan h(1)=0 kontinu di 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menggunakan metrik dasar dari Buku 01, tidak mengembangkan teori himpunan terbuka dan tertutup Buku 02, kelengkapan Buku 04, topologi umum Buku 09, atau limit pada garis bilangan real dalam Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Kriteria ini menghubungkan limit fungsi dengan kontinuitas yang dibahas dalam Buku 03 dan menjadi dasar analisis contoh pada Subbab E.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan spesifik ialah menyatakan f kontinu di a hanya karena limitnya ada, tanpa memeriksa kesamaan limit dengan f(a).</p>
  </details>

  <details>
  <summary><h3>E. Contoh kegagalan limit fungsi di titik (0, 0) pada R^2</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa ketidakadaan limit melalui dua lintasan yang menghasilkan nilai pendekatan berbeda.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa limit fungsi dua variabel tidak ada dengan membandingkan dua barisan menuju titik yang sama.</p>

  <h4>Poin bahasan</h4>
  <p>Jika limit di (0,0) ada, setiap barisan titik daerah asal yang berbeda dari (0,0) dan konvergen ke titik itu harus menghasilkan barisan nilai fungsi dengan limit yang sama. Dua lintasan dengan nilai limit berbeda cukup untuk menolak keberadaan limit (Munkres, 2000, §21; Copson, 1968).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk D ⊆ R² dan f:D→R, pernyataan lim_{(x,y)→(0,0)}f(x,y)=L mensyaratkan bahwa bagi setiap ε lebih dari 0 terdapat δ lebih dari 0 sehingga (x,y) ∈ D dan 0 kurang dari √(x²+y²) kurang dari δ mengakibatkan |f(x,y)−L| kurang dari ε.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pilih lintasan γ₁(t) menuju (0,0); (2) hitung limit f(γ₁(t)); (3) pilih lintasan γ₂(t) menuju (0,0) dan bandingkan limit f(γ₂(t)); nilai berbeda berarti limit di (0,0) tidak ada.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk f(x,y)=xy/(x²+y²) pada R² selain (0,0), sepanjang (x,y)=(t,0) nilainya 0, sedangkan sepanjang (x,y)=(t,t) nilainya 1/2 untuk t ≠ 0; kedua lintasan menuju (0,0), jadi limit tidak ada. Latihan: periksa apakah limit (x,y) menuju (0,0) untuk f(x,y)=x²y/(x⁴+y²) ada dengan membandingkan lintasan y=0 dan y=x².</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menggunakan metrik dasar dari Buku 01, tidak mengembangkan teori himpunan terbuka dan tertutup Buku 02, kelengkapan Buku 04, topologi umum Buku 09, atau limit pada garis bilangan real dalam Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Pengujian melalui lintasan menerapkan karakterisasi barisan pada Subbab C untuk fungsi bernilai real dengan daerah asal di R².</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menganggap kesamaan nilai pada satu atau beberapa lintasan membuktikan limit ada; lintasan dengan nilai berbeda justru membuktikan limit tidak ada.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Komposisi, Pembatasan, dan Fungsi Koordinat</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas kestabilan kontinuitas terhadap komposisi dan pembatasan, serta penggunaan fungsi koordinat pada ruang produk. Bab ini juga menguraikan syarat penempelan dua fungsi kontinu pada himpunan tertutup.</p>

  <details>
  <summary><h3>A. Komposisi dua fungsi kontinu tetap kontinu</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa bahwa komposisi fungsi kontinu tetap kontinu pada titik yang bersesuaian.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan kontinuitas komposisi dengan menggunakan definisi kontinuitas melalui prabayangan himpunan terbuka.</p>

  <h4>Poin bahasan</h4>
  <p>Jika f: X → Y kontinu dan g: Y → Z kontinu, maka untuk setiap himpunan terbuka V di Z, prabayangan komposisinya memenuhi (g ∘ f)⁻¹(V) = f⁻¹(g⁻¹(V)). Karena g⁻¹(V) terbuka di Y dan f kontinu, prabayangan tersebut terbuka di X, sehingga g ∘ f kontinu (Munkres, 2000, §18; Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Komposisi g ∘ f: X → Z didefinisikan oleh (g ∘ f)(x) = g(f(x)) untuk setiap x ∈ X; fungsi ini kontinu jika prabayangan setiap himpunan terbuka di Z terbuka di X.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil V terbuka di Z; (2) hitung (g ∘ f)⁻¹(V) = f⁻¹(g⁻¹(V)); (3) gunakan kontinuitas g lalu f untuk memperoleh himpunan terbuka di X.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ambil f(x) = x + 1 dan g(y) = 2y pada R dengan metrik biasa; keduanya kontinu dan (g ∘ f)(x) = 2x + 2, sehingga (g ∘ f)(3) = 8. Latihan: Untuk f(x) = 3x − 1 dan g(y) = y², hitung (g ∘ f)(2).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini memakai metrik dasar dari Buku 01 dan konsep himpunan terbuka atau tertutup dari Buku 02, tidak membahas kelengkapan pada Buku 04 atau topologi umum pada Buku 09, dan tidak mengembangkan kalkulus garis bilangan real pada Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Hasil ini menjadi dasar untuk memahami kontinuitas fungsi koordinat dan fungsi yang dibentuk melalui beberapa tahap pemetaan.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyimpulkan komposisi kontinu hanya dari kontinuitas salah satu fungsi, padahal kedua fungsi harus kontinu pada domain yang relevan.</p>
  </details>

  <details>
  <summary><h3>B. Pembatasan (restriction) f|_A pada subruang metrik A ⊆ X</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa kontinuitas fungsi yang domainnya dibatasi pada subruang metrik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menunjukkan bahwa pembatasan fungsi kontinu tetap kontinu dengan menggunakan topologi subruang pada A.</p>

  <h4>Poin bahasan</h4>
  <p>Jika f: X → Y kontinu dan A ⊆ X dibekali metrik subruang, maka pembatasan f|_A: A → Y kontinu. Untuk setiap V terbuka di Y berlaku (f|_A)⁻¹(V) = A ∩ f⁻¹(V), yang terbuka dalam A menurut topologi subruang (Munkres, 2000, §§16, 18; Ó Searcóid, 2006).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pembatasan f|_A adalah fungsi dari A ke Y dengan f|_A(a) = f(a) untuk setiap a ∈ A; himpunan U terbuka di A jika terdapat himpunan terbuka O di X sehingga U = A ∩ O.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil V terbuka di Y; (2) gunakan (f|_A)⁻¹(V) = A ∩ f⁻¹(V); (3) karena f⁻¹(V) terbuka di X, irisan itu terbuka dalam A.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk f(x) = x² pada R dan A = [1, 3] dengan metrik subruang, pembatasan f|_A kontinu dan f|_A(2) = 4. Latihan: Untuk h(x) = 2x + 1 dan A = [−2, 0], hitung h|_A(−1).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini memakai metrik dasar dari Buku 01 dan konsep himpunan terbuka atau tertutup dari Buku 02, tidak membahas kelengkapan pada Buku 04 atau topologi umum pada Buku 09, dan tidak mengembangkan kalkulus garis bilangan real pada Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Pembatasan menyediakan cara untuk mengkaji fungsi pada bagian tertentu dari ruang tanpa mengubah nilai fungsinya.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menganggap himpunan terbuka di A harus terbuka di X, padahal himpunan itu hanya perlu berbentuk A ∩ O untuk O terbuka di X.</p>
  </details>

  <details>
  <summary><h3>C. Kontinuitas fungsi proyeksi π_i dari ruang produk X × Y</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa kontinuitas fungsi yang mengambil satu koordinat dari pasangan pada ruang produk.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan kontinuitas proyeksi dengan menggunakan basis topologi produk.</p>

  <h4>Poin bahasan</h4>
  <p>Pada topologi produk X × Y, proyeksi π₁: X × Y → X dan π₂: X × Y → Y kontinu. Untuk himpunan terbuka U di X, berlaku π₁⁻¹(U) = U × Y, yang terbuka dalam topologi produk; argumen serupa berlaku untuk π₂ (Munkres, 2000, §19; Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Proyeksi pertama dan kedua didefinisikan oleh π₁(x, y) = x dan π₂(x, y) = y; topologi produk memiliki basis himpunan U × V dengan U terbuka di X dan V terbuka di Y.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil U terbuka di X; (2) hitung π₁⁻¹(U) = U × Y; (3) karena Y terbuka dalam dirinya sendiri, U × Y terbuka di X × Y.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada R × R dengan topologi produk, π₁(2, 5) = 2 dan π₂(2, 5) = 5; untuk U = (0, 3), berlaku π₁⁻¹(U) = (0, 3) × R, himpunan terbuka di R × R. Latihan: Hitung π₂(−4, 7) dan tuliskan prabayangan π₂ dari interval (1, 3).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini memakai metrik dasar dari Buku 01 dan konsep himpunan terbuka atau tertutup dari Buku 02, tidak membahas kelengkapan pada Buku 04 atau topologi umum pada Buku 09, dan tidak mengembangkan kalkulus garis bilangan real pada Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Kontinuitas proyeksi mendasari karakterisasi kontinuitas fungsi bernilai pasangan melalui kedua fungsi komponennya.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menulis π₁⁻¹(U) = U × V untuk satu V tertentu, padahal prabayangannya adalah U × Y.</p>
  </details>

  <details>
  <summary><h3>D. Karakterisasi kontinuitas f : Z → X × Y lewat fungsi komponen</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa kapan fungsi bernilai dalam ruang produk kontinu berdasarkan kontinuitas setiap koordinatnya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan kesetaraan antara kontinuitas fungsi ke ruang produk dan kontinuitas kedua fungsi komponennya.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk f: Z → X × Y, definisikan f₁ = π₁ ∘ f dan f₂ = π₂ ∘ f; maka f kontinu jika dan hanya jika f₁ dan f₂ kontinu. Arah dari f ke komponennya mengikuti kontinuitas proyeksi, sedangkan arah sebaliknya diperoleh dari prabayangan basis U × V, yaitu f₁⁻¹(U) ∩ f₂⁻¹(V) (Munkres, 2000, §19; Ó Searcóid, 2006).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi komponen f₁: Z → X dan f₂: Z → Y ditentukan oleh f₁(z) = π₁(f(z)) dan f₂(z) = π₂(f(z)); berlaku f(z) = (f₁(z), f₂(z)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tulis f(z) = (f₁(z), f₂(z)); (2) untuk basis U × V, hitung f⁻¹(U × V) = f₁⁻¹(U) ∩ f₂⁻¹(V); (3) jika f₁ dan f₂ kontinu, irisan itu terbuka di Z.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ambil f: R → R × R dengan f(t) = (t², 3t); komponennya f₁(t) = t² dan f₂(t) = 3t kontinu, sehingga f kontinu, serta f(2) = (4, 6). Latihan: Untuk q(t) = (t + 2, t² − 1), hitung q(−1).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini memakai metrik dasar dari Buku 01 dan konsep himpunan terbuka atau tertutup dari Buku 02, tidak membahas kelengkapan pada Buku 04 atau topologi umum pada Buku 09, dan tidak mengembangkan kalkulus garis bilangan real pada Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Karakterisasi ini memperluas penggunaan proyeksi dari pengambilan koordinat menjadi pengujian kontinuitas fungsi bernilai pasangan.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah membuktikan kontinuitas hanya untuk satu fungsi komponen, padahal kedua komponen harus kontinu.</p>
  </details>

  <details>
  <summary><h3>E. Penempelan (pasting lemma) pada dua himpunan tertutup</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa syarat agar dua fungsi kontinu pada himpunan tertutup dapat digabung menjadi satu fungsi kontinu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memverifikasi kontinuitas fungsi hasil tempelan dengan memeriksa penutupan domain dan kesesuaian nilai pada irisan.</p>

  <h4>Poin bahasan</h4>
  <p>Jika A dan B tertutup di X, X = A ∪ B, fungsi f_A: A → Y dan f_B: B → Y kontinu, serta f_A(x) = f_B(x) pada A ∩ B, maka fungsi gabungan f: X → Y yang sesuai dengan masing-masing fungsi kontinu. Untuk himpunan tertutup C di Y, f⁻¹(C) adalah gabungan dua himpunan tertutup relatif, masing-masing tertutup di X karena A dan B tertutup (Munkres, 2000, §18; Copson, 1968).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan A ∪ B = X dan f_A|_(A ∩ B) = f_B|_(A ∩ B), fungsi tempelan f didefinisikan oleh f(x) = f_A(x) jika x ∈ A dan f(x) = f_B(x) jika x ∈ B.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Periksa A ∪ B = X dan A serta B tertutup di X; (2) pastikan f_A(x) = f_B(x) untuk setiap x ∈ A ∩ B; (3) tetapkan f(x) sesuai bagian domainnya dan simpulkan f kontinu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada X = [−1, 1], ambil A = [−1, 0], B = [0, 1], f_A(x) = x² dan f_B(x) = x; kedua himpunan tertutup, keduanya menutupi X, dan nilainya sama-sama 0 di titik irisan 0, sehingga fungsi tempelan kontinu serta f(−1) = 1 dan f(1) = 1. Latihan: Ganti f_A(x) dengan x + 1 dan f_B(x) dengan 1 − x pada domain yang sama; periksa kesesuaian di irisan dan hitung nilai fungsi tempelan di −1.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini memakai metrik dasar dari Buku 01 dan konsep himpunan terbuka atau tertutup dari Buku 02, tidak membahas kelengkapan pada Buku 04 atau topologi umum pada Buku 09, dan tidak mengembangkan kalkulus garis bilangan real pada Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Lemma penempelan menggunakan kontinuitas pada subruang dan sifat himpunan tertutup untuk menyusun fungsi kontinu dari beberapa bagian domain.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah mengabaikan syarat kesesuaian pada A ∩ B sehingga aturan tempelan tidak mendefinisikan fungsi tunggal.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Fungsi Jarak dan Metrik sebagai Pemetaan Kontinu</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkaji fungsi bernilai real yang dibangun dari metrik, termasuk fungsi jarak ke titik atau himpunan dan pemetaan metrik pada produk. Sifat-sifat tersebut digunakan untuk mengenali himpunan tertutup dan memisahkan himpunan tertutup yang saling lepas.</p>

  <details>
  <summary><h3>A. Kontinuitas fungsi x ↦ d(x, p) untuk titik tetap p</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa kontinuitas fungsi jarak dari variabel x ke suatu titik tetap p.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa dapat membuktikan bahwa fungsi jarak ke titik tetap bersifat kontinu dengan menggunakan ketaksamaan segitiga.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk p tetap, fungsi x ↦ d(x, p) memenuhi |d(x, p) − d(y, p)| ≤ d(x, y), sehingga merupakan fungsi 1-Lipschitz dan kontinu. Argumen ini memakai ketaksamaan segitiga dalam metrik dan menghubungkan metrik dengan topologi yang diinduksinya (Munkres, 2000, §20; Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk p ∈ X, tetapkan f_p: X → R dengan f_p(x) = d(x, p); fungsi ini kontinu sebab untuk setiap x, y ∈ X berlaku |f_p(x) − f_p(y)| ≤ d(x, y).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) d(x, p) ≤ d(x, y) + d(y, p); (2) d(y, p) ≤ d(y, x) + d(x, p); (3) |d(x, p) − d(y, p)| ≤ d(x, y).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada R dengan metrik biasa dan p = 2, f_p(−1) = |−1 − 2| = 3, sedangkan f_p(1) = |1 − 2| = 1; selisih nilai fungsi 2 sama dengan jarak antara −1 dan 1. Latihan: Untuk p = 3, hitung f_p(−2) dan f_p(4), lalu periksa ketaksamaan Lipschitz untuk kedua masukan tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada fungsi jarak dalam ruang metrik, bukan pengembangan metrik dasar Buku 01, teori himpunan terbuka dan tertutup Buku 02, kelengkapan Buku 04, topologi umum Buku 09, atau garis bilangan real Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Hasil ini menjadi dasar bagi fungsi jarak ke himpunan pada Subbab B dan pemetaan metrik pada Subbab C.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menganggap d(x, p) selalu sama dengan d(y, p), padahal yang dijamin adalah selisih kedua nilai itu tidak melebihi d(x, y).</p>
  </details>

  <details>
  <summary><h3>B. Kontinuitas fungsi jarak titik ke himpunan x ↦ d(x, A)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa kontinuitas fungsi yang mengukur jarak suatu titik ke himpunan tak kosong.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa dapat menurunkan sifat Lipschitz fungsi jarak ke himpunan dari ketaksamaan segitiga dan definisi infimum.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk A ⊆ X yang tidak kosong, d(x, A) didefinisikan sebagai infimum jarak d(x, a) untuk a ∈ A dan memenuhi |d(x, A) − d(y, A)| ≤ d(x, y). Karena itu, fungsi jarak ke A kontinu, sekalipun A tidak tertutup (Munkres, 2000, §20; Ó Searcóid, 2006).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk A ⊆ X dengan A ≠ ∅, tetapkan d(x, A) = inf{d(x, a): a ∈ A} untuk setiap x ∈ X; fungsi x ↦ d(x, A) memenuhi |d(x, A) − d(y, A)| ≤ d(x, y).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Untuk setiap a ∈ A, d(x, A) ≤ d(x, a) ≤ d(x, y) + d(y, a); (2) ambil infimum terhadap a untuk memperoleh d(x, A) ≤ d(x, y) + d(y, A); (3) tukar x dan y sehingga |d(x, A) − d(y, A)| ≤ d(x, y).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada R dengan metrik biasa dan A = {0, 4}, diperoleh d(1, A) = 1 dan d(3, A) = 1; selisih kedua nilai fungsi adalah 0, tidak melebihi d(1, 3) = 2. Latihan: Untuk A = {−2, 5}, hitung d(1, A) dan d(4, A), lalu bandingkan selisihnya dengan d(1, 4).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada fungsi jarak dalam ruang metrik, bukan pengembangan metrik dasar Buku 01, teori himpunan terbuka dan tertutup Buku 02, kelengkapan Buku 04, topologi umum Buku 09, atau garis bilangan real Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Fungsi ini dipakai pada Subbab E untuk membangun pemisahan kontinu antara himpunan tertutup yang saling lepas.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah mengganti infimum dengan minimum tanpa memastikan bahwa jarak terdekat benar-benar dicapai oleh suatu anggota A.</p>
  </details>

  <details>
  <summary><h3>C. Metrik d : X × X → R kontinu terhadap metrik produk</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membuktikan kontinuitas pemetaan yang mengirim pasangan titik ke jarak antara keduanya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa dapat membuktikan kontinuitas d dengan membandingkan perubahan nilai jarak terhadap metrik produk pada X × X.</p>

  <h4>Poin bahasan</h4>
  <p>Pada X × X dengan metrik produk D((x, y), (u, v)) = d(x, u) + d(y, v), berlaku |d(x, y) − d(u, v)| ≤ D((x, y), (u, v)). Dengan demikian, pemetaan d kontinu terhadap topologi produk yang diinduksi metrik-metrik tersebut (Munkres, 2000, §§19–20; Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk ruang metrik (X, d), tetapkan D((x, y), (u, v)) = d(x, u) + d(y, v) pada X × X; pemetaan d: X × X → R, dengan d(x, y) sebagai nilainya, kontinu terhadap metrik D dan metrik biasa pada R.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) d(x, y) ≤ d(x, u) + d(u, v) + d(v, y); (2) d(u, v) ≤ d(u, x) + d(x, y) + d(y, v); (3) |d(x, y) − d(u, v)| ≤ d(x, u) + d(y, v) = D((x, y), (u, v)).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada R dengan metrik biasa, untuk (x, y) = (1, 5) dan (u, v) = (2, 4), diperoleh d(x, y) = 4, d(u, v) = 2, dan D((x, y), (u, v)) = 2; selisih nilai d tepat 2. Latihan: Bandingkan d(−1, 3) dan d(0, 2) dengan jarak produk D antara pasangan (−1, 3) dan (0, 2).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada fungsi jarak dalam ruang metrik, bukan pengembangan metrik dasar Buku 01, teori himpunan terbuka dan tertutup Buku 02, kelengkapan Buku 04, topologi umum Buku 09, atau garis bilangan real Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Kontinuitas pemetaan metrik menyediakan cara serentak untuk mengendalikan perubahan jarak pada kedua koordinat.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menggunakan d(x, u) saja sebagai kendali perubahan d(x, y), padahal perubahan koordinat kedua juga harus diperhitungkan.</p>
  </details>

  <details>
  <summary><h3>D. Himpunan nol fungsi kontinu f⁻¹({0}) selalu tertutup</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa mengapa prabayang singleton tertutup pada R melalui fungsi kontinu dari ruang metrik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa dapat membuktikan ketertutupan himpunan nol fungsi real kontinu menggunakan sifat prabayang himpunan tertutup.</p>

  <h4>Poin bahasan</h4>
  <p>Singleton {0} tertutup dalam R dengan metrik biasa, sehingga untuk f: X → R yang kontinu, f⁻¹({0}) tertutup di X. Hasil ini juga mengikuti dari f⁻¹({0}) = {x ∈ X: f(x) = 0} dan kontinuitas f (Munkres, 2000, §§17–18; Carothers, 2000).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk f: X → R, himpunan nol f adalah f⁻¹({0}) = {x ∈ X: f(x) = 0}; jika f kontinu dan R memakai metrik biasa, himpunan ini tertutup di X.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) f⁻¹({0}) = {x ∈ X: f(x) = 0}; (2) R tanpa {0} terbuka; (3) X tanpa f⁻¹({0}) = f⁻¹(R tanpa {0}) terbuka, sehingga f⁻¹({0}) tertutup.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk f: R → R dengan f(x) = x² − 4, himpunan nolnya adalah {−2, 2}, sebab x² − 4 = 0 tepat ketika x = −2 atau x = 2; himpunan berhingga ini tertutup di R. Latihan: Tentukan himpunan nol f(x) = x² − 9 dan nyatakan apakah himpunan itu tertutup di R.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada fungsi jarak dalam ruang metrik, bukan pengembangan metrik dasar Buku 01, teori himpunan terbuka dan tertutup Buku 02, kelengkapan Buku 04, topologi umum Buku 09, atau garis bilangan real Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Hasil ini mengubah sifat fungsi kontinu menjadi kesimpulan ketertutupan himpunan, seperti yang dimanfaatkan dalam Subbab E.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyimpulkan bahwa setiap himpunan tertutup merupakan himpunan nol fungsi kontinu tanpa membangun fungsi yang sesuai.</p>
  </details>

  <details>
  <summary><h3>E. Aplikasi pemisahan himpunan melalui fungsi kontinu jarak</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membangun fungsi kontinu yang mengambil nilai berbeda pada dua himpunan tertutup yang saling lepas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa dapat membentuk fungsi kontinu bernilai antara 0 dan 1 yang memisahkan dua himpunan tertutup tak kosong dan saling lepas dalam ruang metrik.</p>

  <h4>Poin bahasan</h4>
  <p>Jika A dan B adalah himpunan tertutup tak kosong yang saling lepas dalam X, fungsi f(x) = d(x, A) dibagi dengan d(x, A) + d(x, B) kontinu karena penyebutnya positif untuk setiap x ∈ X. Fungsi tersebut bernilai 0 pada A dan 1 pada B, berdasarkan kontinuitas fungsi jarak ke himpunan (Munkres, 2000, §§20, 23; Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk A, B ⊆ X yang tertutup, tak kosong, dan saling lepas, tetapkan f(x) = d(x, A) / (d(x, A) + d(x, B)); penyebut positif untuk setiap x ∈ X, f kontinu, f(x) = 0 untuk x ∈ A, dan f(x) = 1 untuk x ∈ B.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Jika d(x, A) = 0, ketertutupan A memberi x ∈ A; jika d(x, B) = 0, ketertutupan B memberi x ∈ B; karena A dan B saling lepas, kedua jarak tidak dapat serentak nol. (2) Tetapkan f(x) = d(x, A) / (d(x, A) + d(x, B)). (3) Untuk x ∈ A, f(x) = 0; untuk x ∈ B, f(x) = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada R, ambil A = {0} dan B = {2}. Fungsi f(x) = |x| / (|x| + |x − 2|) kontinu, f(0) = 0, f(2) = 1, dan f(1) = 1/2. Latihan: Untuk A = {−1} dan B = {3}, hitung f(0) menggunakan rumus pemisahan jarak tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada fungsi jarak dalam ruang metrik, bukan pengembangan metrik dasar Buku 01, teori himpunan terbuka dan tertutup Buku 02, kelengkapan Buku 04, topologi umum Buku 09, atau garis bilangan real Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Konstruksi ini menerapkan kontinuitas fungsi jarak ke himpunan dari Subbab B dan ketertutupan himpunan nol dari Subbab D.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah mengabaikan syarat kedua himpunan tertutup, padahal syarat itu diperlukan agar jarak nol ke suatu himpunan mengharuskan titik berada di dalamnya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Kontinuitas Lipschitz dan Hölder</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas batas perubahan nilai fungsi pada ruang metrik melalui syarat Lipschitz dan Hölder, serta membedakan sifat-sifat tersebut dari kontinuitas biasa. Pembahasan juga mencakup pemetaan kontraktif, pemetaan tak-ekspansif, dan contoh fungsi kontinu yang bukan Lipschitz.</p>

  <details>
  <summary><h3>A. Definisi fungsi Lipschitz dan konstanta Lipschitz L ≥ 0</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa batas seragam perubahan jarak antara citra dua titik oleh suatu fungsi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menguji apakah suatu fungsi Lipschitz dan menentukan konstanta Lipschitz yang memenuhi definisinya.</p>

  <h4>Poin bahasan</h4>
  <p>Syarat Lipschitz membatasi jarak citra oleh kelipatan tetap dari jarak antartitik di domain, sehingga konstanta yang memenuhi syarat tersebut tidak bergantung pada pasangan titik yang dipilih (Sutherland, 2009). Dalam ruang metrik, syarat ini mengimplikasikan kontinuitas, tetapi tidak semua fungsi kontinu memenuhi batas Lipschitz (Munkres, 2000).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk ruang metrik (X, d_X) dan (Y, d_Y), fungsi f: X → Y disebut Lipschitz jika terdapat L ≥ 0 sehingga untuk setiap x, y ∈ X berlaku d_Y(f(x), f(y)) ≤ L d_X(x, y). Setiap L yang memenuhi syarat itu disebut konstanta Lipschitz bagi f.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pilih sembarang x, y ∈ X; (2) hitung d_Y(f(x), f(y)) dan d_X(x, y); (3) periksa apakah d_Y(f(x), f(y)) ≤ L d_X(x, y) berlaku untuk semua pasangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk f(x) = 3x pada R dengan metrik biasa, |f(x) − f(y)| = 3|x − y|, sehingga L = 3 adalah konstanta Lipschitz. Latihan: tentukan konstanta Lipschitz untuk g(x) = 5x pada R.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menggunakan konsep metrik dasar dari Buku 01, tidak mengembangkan teori himpunan terbuka dan tertutup Buku 02, kelengkapan Buku 04, topologi umum Buku 09, atau garis bilangan real dalam Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Syarat Lipschitz memperkuat kontinuitas yang dibahas dalam bab tentang fungsi kontinu pada ruang metrik.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah memeriksa ketaksamaan hanya untuk beberapa pasangan titik lalu menyimpulkan bahwa konstanta tersebut berlaku untuk seluruh domain.</p>
  </details>

  <details>
  <summary><h3>B. Pembuktian setiap fungsi Lipschitz bersifat kontinu seragam</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menurunkan kontinuitas seragam langsung dari ketaksamaan Lipschitz.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan kontinuitas seragam suatu fungsi Lipschitz dengan memilih parameter δ yang sesuai untuk setiap ε.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk ε positif, pilihan δ = ε/L bekerja ketika L positif karena jarak citra yang kurang dari Lδ menjadi kurang dari ε; jika L = 0, fungsi bernilai konstan pada domainnya (Sutherland, 2009). Argumen ini menghasilkan satu δ untuk semua titik domain, sesuai definisi kontinuitas seragam pada ruang metrik (Munkres, 2000).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi f: X → Y antara ruang metrik disebut kontinu seragam jika untuk setiap ε lebih dari 0 terdapat δ lebih dari 0 sehingga untuk semua x, y ∈ X, d_X(x, y) kurang dari δ mengakibatkan d_Y(f(x), f(y)) kurang dari ε.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil ε lebih dari 0; (2) jika L lebih dari 0, pilih δ = ε/L, sedangkan jika L = 0, pilih δ = 1; (3) gunakan d_Y(f(x), f(y)) ≤ Ld_X(x, y) untuk memperoleh d_Y(f(x), f(y)) kurang dari ε.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk f(x) = 2x pada R, konstanta L = 2 berlaku; bagi ε = 0,4, pilihan δ = 0,2 memastikan |x − y| kurang dari δ menghasilkan |f(x) − f(y)| kurang dari 0,4. Latihan: untuk h(x) = 4x dan ε = 0,6, tentukan pilihan δ berdasarkan konstanta Lipschitz h.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menggunakan konsep metrik dasar dari Buku 01, tidak mengembangkan teori himpunan terbuka dan tertutup Buku 02, kelengkapan Buku 04, topologi umum Buku 09, atau garis bilangan real dalam Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Hasil ini menghubungkan batas Lipschitz dengan bab tentang kontinuitas seragam dan sifat fungsi pada ruang metrik.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah memilih δ yang bergantung pada titik x, padahal pembuktian kontinuitas seragam menuntut δ yang sama untuk seluruh domain.</p>
  </details>

  <details>
  <summary><h3>C. Fungsi Hölder dengan eksponen 0 kurang dari α kurang dari 1</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa batas perubahan fungsi yang mengikuti pangkat jarak dengan eksponen di antara nol dan satu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menguji syarat Hölder dan membedakannya dari syarat Lipschitz pada domain tertentu.</p>

  <h4>Poin bahasan</h4>
  <p>Fungsi Hölder ber-eksponen α memenuhi batas d_Y(f(x), f(y)) ≤ C d_X(x, y)^α untuk suatu C positif dan seluruh pasangan titik domain (Ó Searcóid, 2006). Untuk jarak domain yang tidak lebih dari satu dan 0 kurang dari α kurang dari 1, syarat Lipschitz dengan konstanta L juga memberikan syarat Hölder dengan C = L (Carothers, 2000).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk 0 kurang dari α kurang dari 1, fungsi f: X → Y disebut Hölder ber-eksponen α jika terdapat C ≥ 0 sehingga untuk semua x, y ∈ X berlaku d_Y(f(x), f(y)) ≤ C(d_X(x, y))^α.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tetapkan eksponen α dengan 0 kurang dari α kurang dari 1; (2) bandingkan d_Y(f(x), f(y)) dengan (d_X(x, y))^α; (3) cari satu C ≥ 0 yang membuat ketaksamaan berlaku untuk semua x, y ∈ X.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada [0, 1], f(x) = √x memenuhi |√x − √y| ≤ √|x − y|, sehingga Hölder dengan α = 1/2 dan C = 1; ketaksamaan ini diperoleh dengan mengasumsikan x ≥ y lalu menguadratkan kedua ruas taknegatif. Latihan: untuk p(x) = x^(1/3) pada [0, 1], uji apakah batas Hölder dengan α = 1/3 dan C = 1 berlaku.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menggunakan konsep metrik dasar dari Buku 01, tidak mengembangkan teori himpunan terbuka dan tertutup Buku 02, kelengkapan Buku 04, topologi umum Buku 09, atau garis bilangan real dalam Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Kondisi Hölder memperluas pengukuran keteraturan fungsi yang diperkenalkan pada subbab Lipschitz.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah menganggap setiap fungsi Hölder ber-eksponen kurang dari satu otomatis Lipschitz, padahal pangkat jarak yang lebih kecil dapat mengizinkan perubahan fungsi yang lebih besar saat jarak mendekati nol.</p>
  </details>

  <details>
  <summary><h3>D. Pemetaan kontraktif (L kurang dari 1) dan tak-ekspansif (L ≤ 1)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membandingkan pemetaan yang menyusutkan jarak dengan pemetaan yang tidak memperbesar jarak.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengklasifikasikan pemetaan berdasarkan konstanta Lipschitz dan membedakan kontraktif dari tak-ekspansif.</p>

  <h4>Poin bahasan</h4>
  <p>Pemetaan kontraktif memiliki konstanta Lipschitz L dengan 0 ≤ L kurang dari 1, sehingga jarak antara setiap dua citra paling besar sebesar faktor L dari jarak asal (Sutherland, 2009). Pemetaan tak-ekspansif memenuhi batas dengan L ≤ 1 dan karena itu tidak memperbesar jarak antartitik (Munkres, 2000).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemetaan f: X → X disebut kontraktif jika terdapat L dengan 0 ≤ L kurang dari 1 sehingga d(f(x), f(y)) ≤ Ld(x, y) untuk semua x, y ∈ X. Pemetaan tersebut disebut tak-ekspansif jika ketaksamaan yang sama berlaku dengan L = 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tentukan batas d(f(x), f(y)) ≤ Ld(x, y); (2) jika 0 ≤ L kurang dari 1, klasifikasikan f sebagai kontraktif; (3) jika L ≤ 1, klasifikasikan f sebagai tak-ekspansif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk f(x) = x/3 pada R, |f(x) − f(y)| = |x − y|/3, sehingga f kontraktif dengan L = 1/3 dan juga tak-ekspansif. Latihan: klasifikasikan q(x) = −2x/5 pada R serta tentukan konstanta Lipschitznya.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menggunakan konsep metrik dasar dari Buku 01, tidak mengembangkan teori himpunan terbuka dan tertutup Buku 02, kelengkapan Buku 04, topologi umum Buku 09, atau garis bilangan real dalam Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Pembedaan kontraktif dan tak-ekspansif menjadi persiapan untuk hasil titik tetap dalam pembahasan ruang metrik lengkap.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah menyatakan pemetaan dengan L = 1 sebagai kontraktif, meskipun pemetaan itu tak-ekspansif.</p>
  </details>

  <details>
  <summary><h3>E. Contoh fungsi kontinu yang bukan Lipschitz (akar kuadrat di [0, 1])</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menggunakan fungsi akar kuadrat untuk memisahkan kontinuitas dari sifat Lipschitz.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan bahwa fungsi akar kuadrat kontinu pada [0, 1] tetapi tidak memiliki konstanta Lipschitz pada interval tersebut.</p>

  <h4>Poin bahasan</h4>
  <p>Fungsi akar kuadrat kontinu pada [0, 1], tetapi selisih nilai dekat titik nol tidak dapat dibatasi oleh konstanta tetap kali selisih input (Munkres, 2000). Dengan membandingkan titik 0 dan t untuk t positif, rasio selisih nilai terhadap selisih input menjadi 1/√t dan tidak terbatas saat t mendekati nol (Carothers, 2000).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi f: [0, 1] → R yang didefinisikan oleh f(x) = √x kontinu pada [0, 1], tetapi bukan Lipschitz di sana jika tidak ada L ≥ 0 yang memenuhi |f(x) − f(y)| ≤ L|x − y| untuk semua x, y ∈ [0, 1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil t dengan 0 kurang dari t ≤ 1; (2) hitung |f(t) − f(0)|/|t − 0| = √t/t = 1/√t; (3) saat t mendekati nol, rasio itu tidak terbatas, sehingga tidak ada konstanta Lipschitz yang berlaku.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada t = 0,01, rasio |√t − √0|/|t − 0| = 0,1/0,01 = 10; rasio ini dapat dibuat lebih besar tanpa batas dengan memilih t yang lebih dekat ke nol, sehingga f bukan Lipschitz. Latihan: hitung rasio yang sama untuk t = 0,0001.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menggunakan konsep metrik dasar dari Buku 01, tidak mengembangkan teori himpunan terbuka dan tertutup Buku 02, kelengkapan Buku 04, topologi umum Buku 09, atau garis bilangan real dalam Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh ini menguji perbedaan antara kontinuitas biasa dan batas perubahan Lipschitz yang diperkenalkan pada subbab sebelumnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah menyimpulkan bahwa fungsi bukan Lipschitz hanya dari kemiringan yang besar pada satu pasangan titik, bukan dari pembuktian bahwa rasio selisih tidak terbatas.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Kontinuitas Seragam (Uniform Continuity)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkaji kuantor dalam kontinuitas seragam, cara menguji kegagalannya, serta kaitannya dengan barisan Cauchy dan kondisi Lipschitz. Contoh pada domain tak kompak memperlihatkan bahwa kontinuitas titik demi titik tidak selalu seragam.</p>

  <details>
  <summary><h3>A. Definisi kontinuitas seragam: δ hanya bergantung pada ε</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa definisi kontinuitas seragam pada dua ruang metrik dan peran ketergantungan δ pada ε saja.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa dapat menuliskan definisi kontinuitas seragam untuk fungsi antara ruang metrik serta mengenali kuantor yang menentukan pilihan δ.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk setiap ε positif harus ada δ positif yang berlaku serentak bagi semua pasangan titik domain yang berjarak kurang dari δ. Pilihan δ boleh bergantung pada ε dan fungsi, tetapi tidak boleh bergantung pada titik tertentu (Sutherland, 2009; Ó Searcóid, 2006).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan (X, d_X) dan (Y, d_Y) ruang metrik serta f: X → Y. Fungsi f kontinu seragam jika untuk setiap ε positif terdapat δ positif sehingga untuk semua x, y anggota X, d_X(x,y) kurang dari δ mengakibatkan d_Y(f(x),f(y)) kurang dari ε.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tetapkan ε positif; (2) pilih δ positif tanpa menentukan titik x; (3) pastikan bagi semua x, y anggota X bahwa d_X(x,y) kurang dari δ mengakibatkan d_Y(f(x),f(y)) kurang dari ε.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk f(x)=3x+1 pada R dengan metrik biasa, ambil δ=ε/3; jika nilai mutlak x−y kurang dari δ, maka nilai mutlak f(x)−f(y)=3|x−y| kurang dari ε. Latihan: tentukan pilihan δ dalam ε agar f(x)=−4x+2 memenuhi definisi kontinuitas seragam pada R.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini tidak mengulang metrik dasar pada Buku 01, teori himpunan terbuka dan tertutup pada Buku 02, kelengkapan pada Buku 04, topologi umum pada Buku 09, ataupun pembahasan garis bilangan real pada Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Definisi ini menjadi dasar pembahasan kriteria barisan pada subbab C dan pelestarian sifat Cauchy pada subbab E.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang umum ialah memilih δ yang bergantung pada x, padahal kontinuitas seragam menuntut satu δ yang berlaku untuk seluruh domain.</p>
  </details>

  <details>
  <summary><h3>B. Perbedaan urutan kuantor dengan kontinuitas titik biasa</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membandingkan urutan kuantor pada kontinuitas titik demi titik dan kontinuitas seragam.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa dapat membedakan kedua definisi dengan menuliskan letak kuantor atas titik domain dan parameter δ.</p>

  <h4>Poin bahasan</h4>
  <p>Kontinuitas titik demi titik di x₀ membolehkan δ bergantung pada ε dan x₀, sedangkan kontinuitas seragam mengharuskan δ berlaku bagi semua titik domain sekaligus. Perbedaan ini tampak pada urutan kuantor, bukan pada bentuk implikasi jarak dalam definisi (Munkres, 2000, §21; Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kontinuitas titik demi titik pada setiap x₀ anggota X berarti untuk setiap ε positif dan setiap x₀ anggota X terdapat δ positif sehingga bagi semua x anggota X, d_X(x,x₀) kurang dari δ mengakibatkan d_Y(f(x),f(x₀)) kurang dari ε. Kontinuitas seragam berarti untuk setiap ε positif terdapat δ positif sehingga untuk semua x, y anggota X, d_X(x,y) kurang dari δ mengakibatkan d_Y(f(x),f(y)) kurang dari ε.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Titik demi titik: untuk setiap x₀, pilih δ=δ(ε,x₀); (2) seragam: pilih δ=δ(ε); (3) pada kedua kasus, gunakan implikasi jarak yang tercantum dalam definisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada (0,1), fungsi f(x)=1/x kontinu titik demi titik karena untuk setiap x₀ anggota (0,1), fungsi ini kontinu di x₀; tetapi fungsi itu tidak kontinu seragam, sebagaimana ditunjukkan oleh x_n=1/n dan y_n=1/(n+1). Jarak kedua input menuju nol, sedangkan |f(x_n)−f(y_n)|=1. Latihan: untuk f(x)=x² pada R, tuliskan pilihan δ yang bergantung pada x₀ untuk membuktikan kontinuitas di x₀.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini tidak mengulang metrik dasar pada Buku 01, teori himpunan terbuka dan tertutup pada Buku 02, kelengkapan pada Buku 04, topologi umum pada Buku 09, ataupun pembahasan garis bilangan real pada Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Perbedaan kuantor ini menjelaskan mengapa contoh pada subbab D kontinu titik demi titik tetapi gagal kontinu seragam.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang umum ialah menganggap δ yang boleh berubah menurut titik x₀ sudah memenuhi definisi kontinuitas seragam.</p>
  </details>

  <details>
  <summary><h3>C. Uji kegagalan kontinuitas seragam menggunakan dua barisan x_n, y_n</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa kriteria barisan yang dapat membuktikan bahwa suatu fungsi tidak kontinu seragam.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa dapat menyusun dua barisan dalam domain yang jaraknya menuju nol sementara jarak citranya tidak menuju nol.</p>

  <h4>Poin bahasan</h4>
  <p>Jika ada dua barisan (x_n) dan (y_n) di domain dengan d_X(x_n,y_n) menuju nol, tetapi jarak d_Y(f(x_n),f(y_n)) tidak menuju nol, maka f tidak kontinu seragam. Kriteria ini merupakan kontraposisi dari definisi kontinuitas seragam yang diterapkan pada barisan (Munkres, 2000, §21; Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi f tidak kontinu seragam jika terdapat ε₀ positif dan dua barisan (x_n), (y_n) di X sehingga d_X(x_n,y_n) menuju nol, tetapi untuk setiap N terdapat n lebih dari atau sama dengan N dengan d_Y(f(x_n),f(y_n)) lebih dari atau sama dengan ε₀.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tentukan x_n dan y_n di X; (2) hitung d_X(x_n,y_n) dan buktikan limitnya nol; (3) cari ε₀ positif yang menjadi batas bawah d_Y(f(x_n),f(y_n)) untuk tak hingga banyak indeks n.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk f(x)=1/x pada (0,1), ambil x_n=1/n dan y_n=1/(n+1) untuk n bilangan asli lebih dari atau sama dengan 2. Jarak input adalah 1/(n(n+1)) menuju nol, sedangkan |f(x_n)−f(y_n)|=1 untuk setiap n, sehingga f tidak kontinu seragam. Latihan: gunakan kriteria dua barisan untuk menguji f(x)=x² pada R dengan x_n=n dan y_n=n+1/n.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini tidak mengulang metrik dasar pada Buku 01, teori himpunan terbuka dan tertutup pada Buku 02, kelengkapan pada Buku 04, topologi umum pada Buku 09, ataupun pembahasan garis bilangan real pada Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Kriteria barisan ini menyediakan metode pembuktian kegagalan yang digunakan pada contoh fungsi di subbab D.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang umum ialah hanya menunjukkan jarak input menuju nol tanpa membuktikan bahwa jarak citra gagal menuju nol.</p>
  </details>

  <details>
  <summary><h3>D. Contoh f(x) = x^2 dan f(x) = 1/x pada selang tak kompak</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguji kontinuitas seragam fungsi kuadrat pada R dan fungsi resiprokal pada (0,1).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa dapat membedakan kegagalan kontinuitas seragam akibat pertumbuhan fungsi dan akibat kedekatan domain pada titik batas yang tidak disertakan.</p>

  <h4>Poin bahasan</h4>
  <p>Fungsi f(x)=x² kontinu pada R tetapi tidak kontinu seragam karena perubahan nilai dapat membesar pada titik yang menjauh tanpa batas. Fungsi f(x)=1/x kontinu pada (0,1) tetapi tidak kontinu seragam karena nilai fungsi membesar saat input mendekati nol (Munkres, 2000, §21; Carothers, 2000).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada R dengan metrik biasa, f(x)=x² tidak kontinu seragam. Pada (0,1) dengan metrik biasa, g(x)=1/x tidak kontinu seragam.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Untuk f, ambil x_n=n dan y_n=n+1/n; (2) jarak inputnya 1/n menuju nol, sedangkan |f(y_n)−f(x_n)|=2+1/n² lebih dari atau sama dengan 2; (3) untuk g pada (0,1), ambil x_n=1/n dan y_n=1/(n+1), sehingga jarak citranya tepat 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada n=10 untuk f(x)=x², x_10=10 dan y_10=10,1 memiliki jarak input 0,1, sedangkan jarak citranya 2,01; untuk g(x)=1/x, x_10=0,1 dan y_10=1/11 memiliki jarak input 1/110, sedangkan jarak citranya 1. Latihan: untuk f(x)=x², hitung jarak citra bagi x_4=4 dan y_4=4,25, lalu bandingkan dengan jarak inputnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini tidak mengulang metrik dasar pada Buku 01, teori himpunan terbuka dan tertutup pada Buku 02, kelengkapan pada Buku 04, topologi umum pada Buku 09, ataupun pembahasan garis bilangan real pada Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh ini menerapkan kriteria dua barisan pada subbab C dan mempersiapkan pembahasan hubungan kekompakan domain dengan kontinuitas seragam.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang umum ialah menyimpulkan bahwa kekontinuan pada setiap titik sudah cukup untuk menjamin kontinuitas seragam pada domain tak kompak.</p>
  </details>

  <details>
  <summary><h3>E. Pelestarian sifat Cauchy oleh fungsi kontinu seragam</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa mengapa fungsi kontinu seragam mengirim setiap barisan Cauchy di domain menjadi barisan Cauchy di kodomain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa dapat membuktikan sifat pelestarian Cauchy dengan menerapkan definisi kontinuitas seragam pada dua suku barisan.</p>

  <h4>Poin bahasan</h4>
  <p>Jika (x_n) merupakan barisan Cauchy di X dan f kontinu seragam pada X, maka (f(x_n)) merupakan barisan Cauchy di Y. Pembuktian langsung memilih δ dari ε, lalu memakai sifat Cauchy untuk memperoleh indeks yang berlaku bagi semua pasangan suku (Munkres, 2000, §43; Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Barisan (x_n) di X adalah Cauchy jika untuk setiap ε positif terdapat N sehingga untuk semua m,n lebih dari atau sama dengan N, d_X(x_m,x_n) kurang dari ε. Fungsi f mengawetkan barisan Cauchy jika setiap barisan Cauchy di X dipetakan menjadi barisan Cauchy di Y.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tetapkan ε positif di Y dan pilih δ positif dari kontinuitas seragam f; (2) pilih N sehingga m,n lebih dari atau sama dengan N mengakibatkan d_X(x_m,x_n) kurang dari δ; (3) simpulkan d_Y(f(x_m),f(x_n)) kurang dari ε.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk barisan Cauchy x_n=1/n di (0,1] dan f(x)=2x+3, berlaku |f(x_m)−f(x_n)|=2|1/m−1/n|; karena (1/n) Cauchy, barisan (2/n+3) juga Cauchy. Latihan: untuk x_n=2+1/n dan f(x)=−3x+1, tentukan jarak |f(x_6)−f(x_9)|.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini tidak mengulang metrik dasar pada Buku 01, teori himpunan terbuka dan tertutup pada Buku 02, kelengkapan pada Buku 04, topologi umum pada Buku 09, ataupun pembahasan garis bilangan real pada Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Hasil ini menjadi alat penting dalam kajian ruang metrik lengkap yang dibahas pada Buku 04.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang umum ialah menyimpulkan bahwa setiap fungsi kontinu titik demi titik mengawetkan barisan Cauchy tanpa memeriksa kontinuitas seragam.</p>
  </details>

  <details>
  <summary><h3>F. Pembandingan langsung Lipschitz, seragam, dan kontinu titik</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membandingkan implikasi antara kekontinuan Lipschitz, kontinuitas seragam, dan kontinuitas titik demi titik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa dapat menggunakan implikasi antarkelas fungsi serta contoh tandingan untuk menilai apakah suatu fungsi memenuhi masing-masing sifat.</p>

  <h4>Poin bahasan</h4>
  <p>Jika terdapat konstanta L positif sehingga d_Y(f(x),f(y)) kurang dari atau sama dengan L d_X(x,y) untuk semua x,y, maka f Lipschitz, kontinu seragam, dan kontinu titik demi titik. Implikasi sebaliknya tidak berlaku secara umum, sebagaimana ditunjukkan fungsi akar pada [0,1], yang kontinu seragam tetapi bukan Lipschitz (Ó Searcóid, 2006; Carothers, 2000).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi f Lipschitz jika terdapat L positif sehingga untuk semua x,y di X berlaku d_Y(f(x),f(y)) kurang dari atau sama dengan L d_X(x,y). Fungsi kontinu seragam memenuhi definisi subbab A, sedangkan fungsi kontinu titik demi titik memenuhi definisi lokal pada setiap titik domain.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Lipschitz dengan konstanta L mengakibatkan kontinuitas seragam dengan δ=ε/L; (2) kontinuitas seragam mengakibatkan kontinuitas titik demi titik dengan memilih δ yang sama pada setiap titik; (3) implikasi balik diuji dengan contoh tandingan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada [0,1], f(x)=akar(x) memenuhi |akar(x)−akar(y)| kurang dari atau sama dengan akar(|x−y|), sehingga pilihan δ=ε² membuktikan kontinuitas seragam. Fungsi ini bukan Lipschitz karena untuk y=0 dan x positif, rasio |akar(x)−akar(0)|/|x−0|=1/akar(x) tidak terbatas saat x mendekati nol. Latihan: tentukan konstanta Lipschitz untuk f(x)=5x−2 pada R.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini tidak mengulang metrik dasar pada Buku 01, teori himpunan terbuka dan tertutup pada Buku 02, kelengkapan pada Buku 04, topologi umum pada Buku 09, ataupun pembahasan garis bilangan real pada Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Perbandingan ini merangkum definisi subbab A dan menunjukkan bahwa contoh tandingan dari subbab D termasuk dalam pembedaan sifat-sifat kontinuitas.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang umum ialah menyamakan kontinuitas seragam dengan kondisi Lipschitz, padahal fungsi akar pada [0,1] kontinu seragam tetapi bukan Lipschitz.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Isometri dan Ekuivalensi Geometris</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas pemetaan yang mempertahankan jarak dan konsekuensinya bagi kesamaan geometris ruang metrik. Pembahasan membedakan isometri surjektif, pembenaman isometrik, dan homeomorfisme.</p>

  <details>
  <summary><h3>A. Definisi isometri dan sifat injektif otomatis dari pengawetan jarak</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa definisi isometri dan alasan pengawetan jarak memaksa pemetaan menjadi injektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menguji apakah suatu pemetaan mempertahankan jarak dan membuktikan sifat injektifnya.</p>

  <h4>Poin bahasan</h4>
  <p>Isometri antara ruang metrik adalah pemetaan yang mempertahankan jarak setiap pasangan titik, tanpa syarat surjektif. Jika dua titik memiliki citra yang sama, pengawetan jarak membuat jarak keduanya nol, sehingga keduanya sama (Sutherland, 2009; Ó Searcóid, 2006).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk ruang metrik (X,dX) dan (Y,dY), pemetaan f:X→Y disebut isometri jika dY(f(x),f(x'))=dX(x,x') untuk semua x,x'∈X; syarat ini mengakibatkan f injektif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Andaikan f(x)=f(x'). (2) Maka dX(x,x')=dY(f(x),f(x'))=0. (3) Karena dX metrik, x=x'.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk f:R→R dengan f(x)=2x, jarak citra dua titik 1 dan 4 adalah |f(4)−f(1)|=|8−2|=6, sedangkan jarak asalnya 3; jadi f bukan isometri. Latihan: tentukan apakah g:R→R dengan g(x)=x+5 merupakan isometri dengan menghitung jarak citra 2 dan 7.</p>

  <h4>Batas Cakupan</h4>
  <p>Cakupan bab ini tidak menggantikan Buku 01 tentang metrik dasar, Buku 02 tentang himpunan terbuka dan tertutup, Buku 04 tentang kelengkapan, Buku 09 tentang topologi umum, atau Calculus Buku 39 tentang garis bilangan real.</p>

  <h4>Keterkaitan</h4>
  <p>Sifat injektif ini menjadi dasar untuk memahami isometri surjektif sebagai pemetaan yang memiliki invers pengawet jarak.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyimpulkan isometri harus surjektif, padahal definisi pengawetan jarak hanya menjamin injektivitas.</p>
  </details>

  <details>
  <summary><h3>B. Isometri surjektif sebagai isomorfisme ruang metrik</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa bagaimana surjektivitas melengkapi pengawetan jarak menjadi kesetaraan metrik melalui pemetaan bijektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan bahwa invers isometri surjektif juga mempertahankan jarak.</p>

  <h4>Poin bahasan</h4>
  <p>Isometri surjektif adalah bijeksi yang mempertahankan seluruh jarak, sehingga inversnya juga mempertahankan jarak dan kedua ruang setara sebagai ruang metrik. Isometri bersifat kontinu karena jarak citra sama dengan jarak asal (Munkres, 2000, §18 dan §20; Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemetaan f:X→Y disebut isometri surjektif jika f injektif, f(X)=Y, dan dY(f(x),f(x'))=dX(x,x') untuk semua x,x'∈X; akibatnya dX(f⁻¹(y),f⁻¹(y'))=dY(y,y') untuk semua y,y'∈Y.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil y,y'∈Y. (2) Tulis x=f⁻¹(y) dan x'=f⁻¹(y'). (3) Maka dX(f⁻¹(y),f⁻¹(y'))=dY(y,y').</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pemetaan f:R→R yang diberikan oleh f(x)=x+3 bersifat surjektif dan d(f(2), f(7)) = |10 − 5| = 5 = |7 − 2|; inversnya f⁻¹(y)=y−3 juga mempertahankan jarak. Latihan: periksa apakah h:R→R, h(x)=−x+4, merupakan isometri surjektif dengan menghitung jarak citra 1 dan 6 serta menentukan inversnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Cakupan bab ini tidak menggantikan Buku 01 tentang metrik dasar, Buku 02 tentang himpunan terbuka dan tertutup, Buku 04 tentang kelengkapan, Buku 09 tentang topologi umum, atau Calculus Buku 39 tentang garis bilangan real.</p>

  <h4>Keterkaitan</h4>
  <p>Isometri surjektif merupakan bentuk kesetaraan yang lebih kuat daripada kesetaraan topologis yang dibahas melalui homeomorfisme.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menganggap pengawetan jarak saja menjamin surjektivitas, padahal citra pemetaan dapat hanya menjadi bagian dari ruang tujuan.</p>
  </details>

  <details>
  <summary><h3>C. Contoh isometri di R^2: translasi, rotasi, dan refleksi</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa pengawetan jarak oleh translasi, rotasi, dan refleksi pada bidang Euclid.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memverifikasi isometri bidang melalui rumus koordinat dan perhitungan jarak.</p>

  <h4>Poin bahasan</h4>
  <p>Translasi, rotasi berpusat di titik asal, dan refleksi terhadap garis melalui titik asal mempertahankan jarak Euclid di R². Ketiganya merupakan transformasi bijektif, sehingga masing-masing merupakan isometri surjektif (Munkres, 2000, §20; Ó Searcóid, 2006).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jarak Euclid pada R² diberikan oleh d((x₁,x₂),(y₁,y₂))=√((x₁−y₁)²+(x₂−y₂)²); transformasi bidang T adalah isometri jika d(T(p),T(q))=d(p,q) untuk semua p,q∈R².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Translasi: Tₐ(x,y)=(x+a₁,y+a₂). (2) Rotasi sudut θ: Rθ(x,y)=(x cos θ−y sin θ,x sin θ+y cos θ). (3) Refleksi terhadap sumbu-x: S(x,y)=(x,−y).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rotasi 90° berlawanan arah jarum jam membawa p=(3,4) ke R₉₀(p)=(−4,3); jarak p dari (0,0) adalah √(9+16)=5 dan jarak citranya juga √(16+9)=5. Latihan: hitung bayangan titik (2,−1) oleh translasi T(x,y)=(x+3,y+4), lalu hitung jarak bayangannya dari (0,0).</p>

  <h4>Batas Cakupan</h4>
  <p>Cakupan bab ini tidak menggantikan Buku 01 tentang metrik dasar, Buku 02 tentang himpunan terbuka dan tertutup, Buku 04 tentang kelengkapan, Buku 09 tentang topologi umum, atau Calculus Buku 39 tentang garis bilangan real.</p>

  <h4>Keterkaitan</h4>
  <p>Transformasi bidang ini memberi contoh konkret bagi definisi isometri dan isometri surjektif pada subbab sebelumnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menganggap setiap transformasi linear mempertahankan jarak, padahal sifat itu memerlukan kondisi khusus pada transformasinya.</p>
  </details>

  <details>
  <summary><h3>D. Pembenaman isometrik (isometric embedding) antar ruang metrik</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa pemetaan pengawet jarak yang citranya mungkin hanya merupakan bagian ruang tujuan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membedakan pembenaman isometrik dari isometri surjektif dengan memeriksa citra pemetaan.</p>

  <h4>Poin bahasan</h4>
  <p>Pembenaman isometrik mempertahankan jarak pada seluruh pasangan titik domain dan, karena itu, bersifat injektif, tetapi tidak harus surjektif. Citra pembenaman dengan metrik terinduksi isometrik terhadap domain (Sutherland, 2009; Ó Searcóid, 2006).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemetaan f:(X,dX)→(Y,dY) disebut pembenaman isometrik jika dY(f(x),f(x'))=dX(x,x') untuk semua x,x'∈X; syarat ini membuat f:X→f(X) bijektif dan pengawet jarak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Bentuk citra f(X)={f(x):x∈X}. (2) Berikan f(X) metrik terinduksi dY. (3) Untuk semua x,x'∈X, dY(f(x),f(x'))=dX(x,x').</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pemetaan i:R→R² dengan i(t)=(t,0) memenuhi dR²(i(1),i(4))=√((4−1)²+0²)=3=dR(1,4), tetapi tidak surjektif karena (0,1) tidak berada dalam citranya. Latihan: periksa apakah j:R→R², j(t)=(0,t), merupakan pembenaman isometrik, lalu sebutkan satu titik di luar citranya.</p>

  <h4>Batas Cakupan</h4>
  <p>Cakupan bab ini tidak menggantikan Buku 01 tentang metrik dasar, Buku 02 tentang himpunan terbuka dan tertutup, Buku 04 tentang kelengkapan, Buku 09 tentang topologi umum, atau Calculus Buku 39 tentang garis bilangan real.</p>

  <h4>Keterkaitan</h4>
  <p>Pembenaman isometrik menghubungkan ruang metrik dengan subruang citranya, sebagaimana gagasan topologi subruang dibahas dalam Munkres.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyamakan pembenaman isometrik dengan isometri surjektif tanpa memeriksa apakah citranya seluruh ruang tujuan.</p>
  </details>

  <details>
  <summary><h3>E. Perbedaan isometri dengan homeomorfisme metrik</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa perbedaan antara kesamaan jarak dan kesetaraan topologis yang ditentukan oleh kontinuitas dua arah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengenali homeomorfisme yang tidak mempertahankan jarak dan menjelaskan perbedaannya dari isometri.</p>

  <h4>Poin bahasan</h4>
  <p>Isometri mempertahankan nilai setiap jarak, sedangkan homeomorfisme hanya mensyaratkan bijektivitas, kontinuitas, dan kontinuitas invers. Setiap isometri surjektif adalah homeomorfisme, tetapi homeomorfisme tidak harus menjadi isometri (Munkres, 2000, §18 dan §20; Carothers, 2000).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemetaan f:X→Y adalah homeomorfisme jika f bijektif, f kontinu, dan f⁻¹ kontinu; f adalah isometri surjektif jika selain bijektif juga memenuhi dY(f(x),f(x'))=dX(x,x') untuk semua x,x'∈X.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Untuk isometri surjektif, dY(f(x),f(x'))=dX(x,x'). (2) Untuk homeomorfisme, kontinuitas berarti untuk setiap ε lebih dari 0 terdapat δ lebih dari 0 sehingga dX(x,x') kurang dari δ mengakibatkan dY(f(x),f(x')) kurang dari ε. (3) Kontinuitas f⁻¹ juga harus berlaku.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pemetaan f:R→R dengan f(x)=2x adalah homeomorfisme karena bijektif, kontinu, dan memiliki invers kontinu f⁻¹(y)=y/2; namun d(f(0),f(1))=2 ≠ 1=d(0,1), sehingga bukan isometri. Latihan: tentukan apakah g:R→R, g(x)=x³, merupakan homeomorfisme dan apakah g mempertahankan jarak antara 0 dan 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Cakupan bab ini tidak menggantikan Buku 01 tentang metrik dasar, Buku 02 tentang himpunan terbuka dan tertutup, Buku 04 tentang kelengkapan, Buku 09 tentang topologi umum, atau Calculus Buku 39 tentang garis bilangan real.</p>

  <h4>Keterkaitan</h4>
  <p>Pembedaan ini melengkapi pembahasan kontinuitas dan topologi metrik dalam Munkres §18 dan §20.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyimpulkan bahwa homeomorfisme mempertahankan jarak, padahal ia hanya mempertahankan struktur topologis.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Homeomorfisme dan Invarian Topologis</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkaji homeomorfisme sebagai kesetaraan struktur topologis dan menelaah beberapa sifat yang dipertahankan oleh pemetaan tersebut. Contoh-contohnya berpusat pada ruang metrik, termasuk hubungan antara metrik ekuivalen dan topologi yang diinduksinya.</p>

  <details>
  <summary><h3>A. Definisi homeomorfisme: bijeksi kontinu berinvers kontinu</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa syarat pemetaan bijektif agar menjadi kesetaraan topologis antara dua ruang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa dapat menguji apakah suatu bijeksi kontinu memiliki invers kontinu dan menyimpulkan apakah pemetaan itu homeomorfisme.</p>

  <h4>Poin bahasan</h4>
  <p>Homeomorfisme f dari X ke Y adalah bijeksi kontinu yang inversnya juga kontinu, sehingga kedua ruang memiliki struktur topologis yang sama hingga pemetaan tersebut (Munkres, 2000, §18; Sutherland, 2009). Pada ruang metrik, kontinuitas kedua arah dapat diperiksa melalui definisi epsilon-delta pada metrik masing-masing (Ó Searcóid, 2006).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk ruang metrik (X,dX) dan (Y,dY), bijeksi f:X→Y disebut homeomorfisme jika f kontinu dan f⁻¹:Y→X kontinu; jika demikian, X dan Y homeomorfik, ditulis X≅Y.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Periksa bahwa f:X→Y bijektif. (2) Periksa bahwa untuk setiap x∈X dan ε lebih dari 0, terdapat δ lebih dari 0 sehingga dX(x,u) kurang dari δ mengakibatkan dY(f(x),f(u)) kurang dari ε. (3) Lakukan pemeriksaan kontinuitas yang sama untuk f⁻¹.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada X=Y=ℝ dengan metrik biasa, f(x)=2x+1 bijektif dan kontinu, sedangkan f⁻¹(y)=(y−1)/2 juga kontinu; jadi f homeomorfisme. Latihan: Tentukan apakah f(x)=x³ merupakan homeomorfisme dari ℝ ke ℝ.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini menggunakan metrik dasar dari Buku 01 dan konsep himpunan terbuka serta tertutup dari Buku 02, sedangkan kelengkapan dibahas di Buku 04, topologi umum di Buku 09, dan garis bilangan real di Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Kriteria ini menjadi dasar pembahasan invarian topologis pada subbab E dan menghubungkan kontinuitas metrik dengan topologi umum di Buku 09.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang sering terjadi ialah menganggap bijeksi kontinu otomatis homeomorfisme tanpa memeriksa kontinuitas inversnya.</p>
  </details>

  <details>
  <summary><h3>B. Contoh bijeksi kontinu yang inversnya tidak kontinu</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguji perbedaan antara kontinuitas suatu bijeksi dan kontinuitas pemetaan inversnya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa dapat menunjukkan kegagalan kontinuitas invers dengan membangun barisan yang konvergen pada kodomain tetapi citra inversnya tidak konvergen.</p>

  <h4>Poin bahasan</h4>
  <p>Bijeksi kontinu tidak selalu merupakan homeomorfisme jika ruang asal dan kodomain tidak memenuhi syarat tambahan yang menjamin invers kontinu (Munkres, 2000, §18; Sutherland, 2009). Contoh pada lingkaran memperlihatkan kegagalan tersebut melalui perilaku barisan yang mendekati satu titik pada kodomain (Ó Searcóid, 2006).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Bijeksi kontinu f:X→Y bukan homeomorfisme jika terdapat y∈Y sehingga f⁻¹ tidak kontinu di y; ekuivalen dengan adanya barisan yn∈Y yang konvergen ke y tetapi f⁻¹(yn) tidak konvergen ke f⁻¹(y), untuk ruang metrik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil f:[0,2π)→S¹ dengan f(t)=(cos t,sin t), dengan S¹={(u,v)∈ℝ²:u²+v²=1}. (2) Untuk n bilangan bulat positif, tetapkan yn=f(2π−1/n); maka yn→(1,0). (3) Namun f⁻¹(yn)=2π−1/n tidak konvergen ke f⁻¹(1,0)=0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pemetaan f(t)=(cos t,sin t) dari [0,2π) ke lingkaran satuan adalah bijeksi kontinu, tetapi inversnya tidak kontinu di (1,0), sebagaimana ditunjukkan oleh barisan pada rumus. Latihan: Gunakan tn=2π−1/(2n) untuk memeriksa apakah f(tn)→(1,0) sementara tn tidak konvergen ke 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini menggunakan metrik dasar dari Buku 01 dan konsep himpunan terbuka serta tertutup dari Buku 02, sedangkan kelengkapan dibahas di Buku 04, topologi umum di Buku 09, dan garis bilangan real di Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh ini melengkapi kriteria homeomorfisme pada subbab A dan menyiapkan penggunaan sifat invarian pada subbab E.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan spesifik yang perlu dihindari ialah menyatakan f⁻¹(yn) tidak konvergen tanpa membandingkan limit yn dengan nilai f⁻¹ di titik limitnya.</p>
  </details>

  <details>
  <summary><h3>C. Homeomorfisme antara selang terbuka (a, b) dan seluruh R</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membangun pemetaan eksplisit yang menghubungkan setiap selang terbuka terbatas dengan garis real.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa dapat menuliskan pemetaan bijektif dari (a,b) ke ℝ beserta inversnya dan memeriksa kontinuitas keduanya.</p>

  <h4>Poin bahasan</h4>
  <p>Pemetaan tan yang dipusatkan dan diskalakan memberi bijeksi kontinu dari selang terbuka terbatas (a,b) ke ℝ, dengan invers yang dinyatakan menggunakan arctan (Munkres, 2000, §18; Sutherland, 2009). Pemeriksaan kontinuitas kedua arah menunjukkan bahwa bentuk interval tersebut tidak mengubah tipe topologisnya dibandingkan ℝ.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk bilangan real a kurang dari b, tetapkan f:(a,b)→ℝ dengan f(x)=tan(π((x−a)/(b−a)−1/2)); pemetaan inversnya adalah f⁻¹(y)=a+(b−a)(1/2+arctan(y)/π).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Definisikan t=(x−a)/(b−a), sehingga 0 kurang dari t dan t kurang dari 1. (2) Hitung f(x)=tan(π(t−1/2)). (3) Untuk y∈ℝ, hitung x=a+(b−a)(1/2+arctan(y)/π).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk a=0, b=1, dan x=1/4, diperoleh f(x)=tan(−π/4)=−1; inversnya memberi f⁻¹(−1)=1/4. Latihan: Untuk a=2, b=6, hitung f(4) dan tentukan f⁻¹(0).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini menggunakan metrik dasar dari Buku 01 dan konsep himpunan terbuka serta tertutup dari Buku 02, sedangkan kelengkapan dibahas di Buku 04, topologi umum di Buku 09, dan garis bilangan real di Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Konstruksi ini menggunakan kontinuitas dan invers dari subbab A serta memberi contoh konkret kesamaan tipe topologis antara interval dan ℝ.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang umum ialah memakai tan pada kedua titik ujung interval, padahal domainnya hanya interval terbuka dan pemetaan menuju tak hingga saat mendekati ujung.</p>
  </details>

  <details>
  <summary><h3>D. Ekuivalensi metrik melalui peta identitas sebagai homeomorfisme</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengaitkan kesamaan topologi yang diinduksi dua metrik dengan homeomorfisme identitas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa dapat menggunakan kontinuitas identitas dalam kedua arah untuk membuktikan bahwa dua metrik pada himpunan yang sama ekuivalen secara topologis.</p>

  <h4>Poin bahasan</h4>
  <p>Dua metrik pada himpunan yang sama menginduksi topologi yang sama tepat ketika peta identitas di antara ruang metrik tersebut merupakan homeomorfisme (Munkres, 2000, §20; Ó Searcóid, 2006). Metrik d dan metrik yang dipotong pada nilai 1 memberikan contoh metrik berbeda dengan topologi yang sama.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Metrik d₁ dan d₂ pada X disebut ekuivalen secara topologis jika identitas id:(X,d₁)→(X,d₂) dan inversnya id:(X,d₂)→(X,d₁) kontinu; ekuivalen dengan kedua metrik menginduksi keluarga himpunan terbuka yang sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tetapkan d₁(x,y)=|x−y| pada ℝ. (2) Tetapkan d₂(x,y)=min{|x−y|,1}. (3) Karena d₂≤d₁ dan untuk 0 kurang dari ε kurang dari 1 berlaku d₁(x,y) kurang dari ε jika d₂(x,y) kurang dari ε, kedua identitas kontinu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada ℝ, d₁(0,3)=3 sedangkan d₂(0,3)=1; kedua metrik tetap menginduksi topologi biasa karena identitas kontinu dalam kedua arah. Latihan: Hitung d₂(2, 2,4) dan d₂(2, 4) untuk metrik d₂ di atas.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini menggunakan metrik dasar dari Buku 01 dan konsep himpunan terbuka serta tertutup dari Buku 02, sedangkan kelengkapan dibahas di Buku 04, topologi umum di Buku 09, dan garis bilangan real di Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini memperluas pembahasan topologi metrik di Buku 01 dan menerapkan kriteria homeomorfisme dari subbab A.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang sering muncul ialah menyamakan ekuivalensi metrik secara topologis dengan kesamaan nilai jarak untuk setiap pasangan titik.</p>
  </details>

  <details>
  <summary><h3>E. Sifat terbuka, tertutup, dan titik limit sebagai invarian homeomorfisme</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa bagaimana homeomorfisme membawa himpunan terbuka, himpunan tertutup, dan titik limit ke objek sejenis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa dapat membuktikan bahwa homeomorfisme mempertahankan keterbukaan, ketertutupan, dan himpunan titik limit.</p>

  <h4>Poin bahasan</h4>
  <p>Homeomorfisme membawa himpunan terbuka ke himpunan terbuka dan himpunan tertutup ke himpunan tertutup, karena pemetaan dan inversnya kontinu (Munkres, 2000, §§16–18). Untuk setiap A⊆X, homeomorfisme f juga memenuhi f(A′)=(f(A))′, dengan A′ menyatakan himpunan titik limit A (Munkres, 2000, §17).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk A⊆X, titik x∈X adalah titik limit A jika setiap bola terbuka berpusat di x dan berjari-jari positif memuat titik A selain x; himpunan semua titik tersebut ditulis A′. Jika f:X→Y homeomorfisme, maka f(A′)=(f(A))′.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil homeomorfisme f:X→Y dan himpunan A⊆X. (2) Gunakan kontinuitas f untuk memperoleh bahwa citra himpunan terbuka terbuka, dengan kontinuitas f⁻¹. (3) Terapkan karakterisasi titik limit melalui bola terbuka untuk memperoleh f(A′)=(f(A))′.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ambil f(x)=x+1 pada ℝ dan A={1/n:n bilangan bulat positif}; titik limit A adalah {0}, sedangkan f(A)={1+1/n:n bilangan bulat positif} memiliki himpunan titik limit {1}=f({0}). Latihan: Untuk B={2+1/n:n bilangan bulat positif}, tentukan B′ dan (f(B))′.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini menggunakan metrik dasar dari Buku 01 dan konsep himpunan terbuka serta tertutup dari Buku 02, sedangkan kelengkapan dibahas di Buku 04, topologi umum di Buku 09, dan garis bilangan real di Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Sifat-sifat ini menggunakan topologi yang diinduksi metrik dan menjadi dasar untuk membandingkan ruang melalui homeomorfisme pada topologi umum di Buku 09.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan spesifik ialah menyimpulkan bahwa setiap pemetaan kontinu membawa himpunan tertutup ke himpunan tertutup, padahal kesimpulan tersebut memerlukan homeomorfisme atau syarat tambahan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Peta Terbuka, Peta Tertutup, dan Imersi</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkaji peta yang mempertahankan keterbukaan atau ketertutupan himpunan, serta kaitannya dengan homeomorfisme dan penutupan citra. Contoh-contoh pada ruang Euclid memperlihatkan bahwa sifat-sifat tersebut berbeda dan tidak saling mengimplikasikan tanpa syarat tambahan.</p>

  <details>
  <summary><h3>A. Definisi peta terbuka (open map) dan peta tertutup (closed map)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membedakan peta terbuka dan peta tertutup melalui perilaku citra himpunan terbuka dan tertutup.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menguji apakah suatu fungsi memenuhi definisi peta terbuka atau peta tertutup pada ruang metrik yang diberikan.</p>

  <h4>Poin bahasan</h4>
  <p>Sifat terbuka dan tertutup ditentukan oleh citra himpunan, bukan oleh kontinuitas fungsi itu sendiri. Kontinuitas, sebaliknya, mensyaratkan prapeta himpunan terbuka terbuka (Munkres, 2000; Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk ruang metrik X dan Y, fungsi f: X → Y disebut peta terbuka jika f(U) terbuka di Y untuk setiap U terbuka di X, dan disebut peta tertutup jika f(F) tertutup di Y untuk setiap F tertutup di X.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil U terbuka di X, lalu periksa apakah f(U) terbuka di Y. (2) Ambil F tertutup di X, lalu periksa apakah f(F) tertutup di Y.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk fungsi identitas id: R → R, setiap himpunan terbuka U memenuhi id(U) = U dan setiap himpunan tertutup F memenuhi id(F) = F; jadi id terbuka dan tertutup. Latihan: Untuk id: R → R, tentukan apakah citra himpunan [1, 3) terbuka atau tertutup di R.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan bertumpu pada Buku 01 untuk metrik dasar dan Buku 02 untuk himpunan terbuka atau tertutup, tanpa mengembangkan topologi umum Buku 09, kelengkapan Buku 04, atau garis bilangan real pada Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Definisi ini menjadi alat untuk kriteria homeomorfisme pada Subbab D dan hubungan penutupan citra pada Subbab E.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah menyamakan peta terbuka dengan fungsi kontinu, padahal peta terbuka menguji citra himpunan terbuka sedangkan kontinuitas menguji prapeta himpunan terbuka.</p>
  </details>

  <details>
  <summary><h3>B. Proyeksi R^2 → R sebagai peta terbuka namun bukan tertutup</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa proyeksi koordinat pertama dan menunjukkan bahwa keterbukaan citra tidak menjamin ketertutupan citra.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan keterbukaan proyeksi koordinat dan memberikan himpunan tertutup yang citranya tidak tertutup.</p>

  <h4>Poin bahasan</h4>
  <p>Proyeksi koordinat dari hasil kali dua ruang metrik ke salah satu faktornya merupakan peta terbuka untuk topologi hasil kali. Namun, proyeksi tersebut tidak harus membawa himpunan tertutup ke himpunan tertutup (Munkres, 2000; Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisikan π: R² → R dengan π(x, y) = x; peta ini terbuka jika π(U) terbuka untuk setiap U terbuka di R², dan tertutup jika π(F) tertutup untuk setiap F tertutup di R².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Untuk U terbuka dan (x, y) di U, pilih r lebih dari 0 sehingga bola B((x, y), r) termuat dalam U. (2) Jika |t − x| kurang dari r, maka (t, y) berada dalam bola itu, sehingga t berada dalam π(U); jadi π(U) terbuka. (3) Untuk F = {(x, y) di R²: xy = 1}, berlaku π(F) = R tanpa {0}, yang tidak tertutup.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Himpunan F = {(x, y) di R²: xy = 1} tertutup karena merupakan prapeta himpunan tertutup {1} oleh fungsi kontinu (x, y) ↦ xy, tetapi π(F) = R tanpa {0}, yang tidak tertutup karena barisan 1/n di dalam π(F) konvergen ke 0. Latihan: Tentukan π(F) untuk F = {(x, y) di R²: x² + y² = 1}, lalu tentukan apakah citra itu tertutup.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan menggunakan metrik dasar Buku 01 dan himpunan terbuka atau tertutup Buku 02, bukan teori topologi umum Buku 09, kelengkapan Buku 04, atau materi garis bilangan real pada Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh proyeksi ini melengkapi kriteria pada Subbab D dengan memperlihatkan bahwa peta terbuka tidak otomatis menjadi peta tertutup.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah menganggap citra himpunan tertutup oleh proyeksi selalu tertutup hanya karena proyeksi merupakan peta kontinu.</p>
  </details>

  <details>
  <summary><h3>C. Contoh peta kontinu tertutup namun bukan terbuka</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menggunakan fungsi kuadrat pada R untuk memisahkan sifat kontinu, tertutup, dan terbuka.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan bahwa fungsi kuadrat x ↦ x² pada R kontinu dan tertutup, tetapi tidak terbuka.</p>

  <h4>Poin bahasan</h4>
  <p>Kontinuitas fungsi tidak dengan sendirinya menjamin sifat terbuka, sedangkan peta tertutup ditentukan dengan menguji citra setiap himpunan tertutup. Fungsi kontinu pada ruang metrik dapat dikaji melalui prapeta himpunan tertutup, tetapi sifat tertutup memerlukan pemeriksaan citra (Munkres, 2000; Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ambil f: R → R dengan f(x) = x²; sifat tertutup berarti f(F) tertutup untuk setiap F tertutup di R, sedangkan sifat terbuka berarti f(U) terbuka untuk setiap U terbuka di R.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Jika F tertutup dan y_n = f(x_n) berada di f(F) serta y_n → y, maka x_n di F dan |x_n| = √y_n ≤ √(sup_n y_n) ketika barisan y_n terbatas. (2) Dari barisan x_n yang terbatas, ambil subbarisan konvergen ke x; karena F tertutup, x berada di F, dan kontinuitas memberi f(x) = y. (3) Untuk U = (−1, 1), diperoleh f(U) = [0, 1), yang tidak terbuka di R.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Fungsi f(x) = x² kontinu. Untuk setiap F tertutup, bila barisan f(x_n) di f(F) konvergen ke y, maka y ≥ 0 dan, setelah memilih tanda bagi akar √y_n, barisan prapetanya dapat dipilih dalam F dan konvergen ke √y; akibatnya √y berada di F dan y berada di f(F), sehingga f(F) tertutup. Akan tetapi, f((−1, 1)) = [0, 1), jadi f bukan peta terbuka. Latihan: Hitung citra f((−2, 0)) dan tentukan apakah citra itu terbuka di R.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan mengandalkan metrik dasar Buku 01 serta himpunan terbuka atau tertutup Buku 02, dan tidak mengembangkan kelengkapan Buku 04, topologi umum Buku 09, atau garis bilangan real pada Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh ini menjadi pembanding langsung bagi proyeksi pada Subbab B dan menjelaskan mengapa syarat terbuka atau tertutup pada Subbab D merupakan alternatif yang berbeda.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah menyimpulkan bahwa f(x) = x² terbuka karena kontinu, padahal citra (−1, 1) adalah [0, 1), yang tidak terbuka di R.</p>
  </details>

  <details>
  <summary><h3>D. Kriteria homeomorfisme: bijeksi kontinu sekaligus terbuka atau tertutup</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini merumuskan syarat yang menjamin bahwa bijeksi kontinu memiliki invers kontinu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menggunakan keterbukaan atau ketertutupan bijeksi kontinu untuk membuktikan bahwa fungsi tersebut merupakan homeomorfisme.</p>

  <h4>Poin bahasan</h4>
  <p>Fungsi bijektif kontinu merupakan homeomorfisme tepat ketika inversnya kontinu. Jika fungsi bijektif itu terbuka atau tertutup, prapeta himpunan terbuka oleh invers terbuka, sehingga invers kontinu (Munkres, 2000; Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi f: X → Y disebut homeomorfisme jika f bijektif, kontinu, dan invers f⁻¹: Y → X kontinu; bijeksi kontinu yang terbuka atau tertutup memenuhi syarat tersebut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil V terbuka di X. (2) Jika f terbuka, maka f(V) = (f⁻¹)⁻¹(V) terbuka di Y, sehingga f⁻¹ kontinu. (3) Jika f tertutup, untuk setiap F tertutup di X, f(F) tertutup di Y; karena bijektif, (f⁻¹)⁻¹(F) = f(F), sehingga f⁻¹ kontinu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Fungsi f: R → (0, ∞) yang didefinisikan oleh f(x) = eˣ merupakan bijeksi kontinu dengan invers f⁻¹(y) = ln y yang kontinu; jadi f adalah homeomorfisme. Latihan: Untuk f: R → R yang didefinisikan oleh f(x) = x³, tuliskan inversnya dan tentukan apakah f merupakan homeomorfisme.</p>

  <h4>Batas Cakupan</h4>
  <p>Kriteria ini menggunakan metrik dasar Buku 01 dan konsep himpunan terbuka atau tertutup Buku 02, tanpa menggantikan pembahasan topologi umum Buku 09, kelengkapan Buku 04, atau garis bilangan real pada Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Kriteria ini menyatukan definisi pada Subbab A dengan contoh peta terbuka dan tertutup pada Subbab B serta C.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah menganggap setiap bijeksi kontinu sebagai homeomorfisme tanpa membuktikan kontinuitas inversnya atau syarat tambahan seperti keterbukaan.</p>
  </details>

  <details>
  <summary><h3>E. Hubungan citra f(cl(A)) dan cl(f(A)) pada peta kontinu tertutup</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membandingkan citra penutupan suatu himpunan dengan penutupan citranya untuk fungsi kontinu dan tertutup.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan inklusi antara f(cl(A)) dan cl(f(A)), lalu menentukan kapan keduanya sama.</p>

  <h4>Poin bahasan</h4>
  <p>Kontinuitas memberi f(cl(A)) ⊆ cl(f(A)), sedangkan sifat tertutup memberi cl(f(A)) ⊆ f(cl(A)) karena cl(A) tertutup dan f(cl(A)) merupakan himpunan tertutup yang memuat f(A). Karena itu, untuk fungsi kontinu sekaligus tertutup berlaku kesamaan (Munkres, 2000; Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk A ⊆ X, cl(A) menyatakan penutupan A; jika f: X → Y kontinu dan tertutup, maka f(cl(A)) = cl(f(A)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Dari A ⊆ cl(A), diperoleh f(A) ⊆ f(cl(A)). (2) Karena f kontinu, f(cl(A)) ⊆ cl(f(A)). (3) Karena cl(A) tertutup dan f tertutup, f(cl(A)) tertutup; sebab memuat f(A), berlaku cl(f(A)) ⊆ f(cl(A)), sehingga kedua himpunan sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ambil f: R → R dengan f(x) = x² dan A = (0, 1). Maka cl(A) = [0, 1], f(cl(A)) = [0, 1], f(A) = (0, 1), dan cl(f(A)) = [0, 1]; kedua ruas sama. Latihan: Untuk f(x) = x² dan A = (1, 2), hitung f(cl(A)) dan cl(f(A)).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan memakai metrik dasar Buku 01 dan himpunan tertutup Buku 02, tanpa memperluasnya menjadi teori topologi umum Buku 09, kelengkapan Buku 04, atau kajian garis bilangan real pada Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Kesamaan ini menggabungkan kontinuitas dari pembahasan fungsi pada Subbab D dengan sifat peta tertutup yang dicontohkan pada Subbab C.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah membalik inklusi kontinuitas menjadi cl(f(A)) ⊆ f(cl(A)) tanpa menggunakan sifat tertutup f.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Konvergensi Titik demi Titik vs Seragam</h2></summary>

<p><strong>Catatan:</strong> Bab ini membandingkan konvergensi titik demi titik dengan konvergensi seragam untuk barisan fungsi bernilai dalam ruang metrik. Perhatian khusus diberikan pada metrik supremum, pengujian konvergensi seragam, dan kemungkinan limit titik demi titik gagal kontinu.</p>

  <details>
  <summary><h3>A. Barisan fungsi f_n : X → Y dan metrik sup d_∞(f, g)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa ruang fungsi yang dilengkapi metrik supremum dan syarat keterbatasan yang membuat metrik tersebut bernilai hingga.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan kapan metrik supremum terdefinisi hingga dan menghitung jarak antara dua fungsi terbatas.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk fungsi terbatas f, g : X → Y, metrik supremum dibentuk dari supremum jarak nilai-nilai fungsi pada semua titik X. Metrik ini mengukur galat maksimum seragam, berbeda dari pengukuran galat pada satu titik (Munkres, 2000, §21; Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika (Y, d_Y) ruang metrik dan f, g : X → Y terbatas terhadap jarak, definisikan d_∞(f, g) = sup_{x ∈ X} d_Y(f(x), g(x)), dengan syarat supremum tersebut hingga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tentukan d_Y(f(x), g(x)) untuk x ∈ X; (2) ambil supremum nilai-nilai tersebut; (3) periksa bahwa hasilnya hingga.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk X = {0, 1, 2}, Y = ℝ dengan d_Y(a, b) = |a − b|, serta f(x) = x dan g(x) = 2x, jarak pada ketiga titik adalah 0, 1, dan 2, sehingga d_∞(f, g) = 2. Latihan: Hitung d_∞ untuk X = {1, 2, 3}, f(x) = x², dan g(x) = 2x.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memakai metrik dasar dari Buku 01, tidak mengembangkan teori himpunan terbuka atau tertutup dari Buku 02, kelengkapan dari Buku 04, topologi umum dari Buku 09, maupun teori garis bilangan real pada Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Metrik supremum menjadi alat utama pada subbab C dan D untuk menyatakan konvergensi seragam.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyebut d_∞ sebagai metrik bernilai hingga tanpa memastikan supremum jarak fungsi terbatas.</p>
  </details>

  <details>
  <summary><h3>B. Definisi konvergensi titik demi titik (pointwise) beserta contoh f_n(x) = x^n</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa definisi konvergensi titik demi titik dan menentukan limit barisan x^n pada interval tertutup satuan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan limit titik demi titik dengan menetapkan titik x sebelum memilih indeks N.</p>

  <h4>Poin bahasan</h4>
  <p>Konvergensi titik demi titik mengizinkan indeks N bergantung pada titik x yang dipilih. Untuk f_n(x) = x^n pada [0, 1], limitnya bernilai 0 saat 0 ≤ x kurang dari 1 dan bernilai 1 saat x = 1 (Munkres, 2000, §21; Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Barisan f_n : X → Y konvergen titik demi titik ke f : X → Y jika untuk setiap x ∈ X dan setiap ε lebih dari 0 terdapat N ∈ ℕ sehingga n ≥ N mengakibatkan d_Y(f_n(x), f(x)) kurang dari ε.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tetapkan x ∈ [0, 1]; (2) jika x kurang dari 1, gunakan lim_{n→∞} x^n = 0; (3) jika x = 1, gunakan f_n(1) = 1 untuk setiap n.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada X = [0, 1], f_n(x) = x^n konvergen titik demi titik ke f(x) = 0 untuk 0 ≤ x kurang dari 1 dan f(1) = 1; khususnya, f_n(1/2) = (1/2)^n menuju 0, sedangkan f_n(1) = 1. Latihan: Tentukan limit titik demi titik dari g_n(x) = x^(2n) pada [0, 1].</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memakai metrik dasar dari Buku 01, tidak mengembangkan teori himpunan terbuka atau tertutup dari Buku 02, kelengkapan dari Buku 04, topologi umum dari Buku 09, maupun teori garis bilangan real pada Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Limit yang diperoleh di sini menjadi pembanding langsung bagi pengujian konvergensi seragam pada subbab D dan E.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menganggap x^n menuju 0 untuk semua x ∈ [0, 1], padahal nilainya selalu 1 pada x = 1.</p>
  </details>

  <details>
  <summary><h3>C. Definisi konvergensi seragam melalui norma/metrik sup</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa definisi konvergensi seragam sebagai batas jarak supremum antara fungsi-fungsi dalam barisan dan fungsi limit.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membedakan kuantor konvergensi seragam dari kuantor konvergensi titik demi titik.</p>

  <h4>Poin bahasan</h4>
  <p>Konvergensi seragam menuntut satu indeks N yang berlaku bagi seluruh x ∈ X untuk setiap ε yang diberikan. Jika fungsi-fungsi bernilai real dan selisihnya terbatas, syarat tersebut ekuivalen dengan konvergensi dalam metrik supremum (Munkres, 2000, §21; Ó Searcóid, 2006).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Barisan f_n : X → Y konvergen seragam ke f : X → Y jika untuk setiap ε lebih dari 0 terdapat N ∈ ℕ sehingga untuk semua n ≥ N dan semua x ∈ X berlaku d_Y(f_n(x), f(x)) kurang dari ε; untuk fungsi bernilai real, ini ekuivalen dengan d_∞(f_n, f) → 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pilih ε lebih dari 0; (2) cari N yang tidak bergantung pada x; (3) buktikan bahwa n ≥ N mengakibatkan d_Y(f_n(x), f(x)) kurang dari ε untuk setiap x ∈ X.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada X = [0, 1], h_n(x) = x/n konvergen seragam ke h(x) = 0 karena sup_{x ∈ [0,1]} |h_n(x) − h(x)| = 1/n, yang menuju 0. Latihan: Untuk X = [0, 2], tentukan apakah u_n(x) = 3x/n konvergen seragam ke 0 dan hitung supremum galatnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memakai metrik dasar dari Buku 01, tidak mengembangkan teori himpunan terbuka atau tertutup dari Buku 02, kelengkapan dari Buku 04, topologi umum dari Buku 09, maupun teori garis bilangan real pada Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Konvergensi seragam menghubungkan metrik supremum pada subbab A dengan uji supremum eksplisit pada subbab D.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah membolehkan N bergantung pada x, padahal ketergantungan itu hanya diperbolehkan dalam konvergensi titik demi titik.</p>
  </details>

  <details>
  <summary><h3>D. Uji supremum sup_{x ∈ X} d_Y(f_n(x), f(x)) → 0</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa penggunaan supremum galat untuk membuktikan atau menyangkal konvergensi seragam.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung atau membatasi supremum galat dan menyimpulkan konvergensi seragam dari perilakunya.</p>

  <h4>Poin bahasan</h4>
  <p>Uji supremum menyatakan bahwa konvergensi seragam berlaku tepat ketika supremum galat terhadap limit menuju 0. Supremum tidak harus dicapai oleh suatu titik X, sehingga nilai batas atas terkecil tetap harus ditentukan dengan tepat (Munkres, 2000, §21; Carothers, 2000).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk barisan f_n : X → Y dan f : X → Y, uji supremum adalah syarat lim_{n→∞} sup_{x ∈ X} d_Y(f_n(x), f(x)) = 0, dengan supremum hingga untuk setiap n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Bentuk e_n(x) = d_Y(f_n(x), f(x)); (2) tentukan E_n = sup_{x ∈ X} e_n(x); (3) periksa apakah E_n → 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk f_n(x) = x / (1 + nx) pada [0, 1] dengan limit titik demi titik f(x) = 0, fungsi e_n(x) = x / (1 + nx) naik monoton pada [0, 1] sehingga E_n = sup_{x ∈ [0,1]} e_n(x) = e_n(1) = 1 / (1 + n) → 0; maka f_n konvergen seragam ke 0. Latihan: hitung E_n = sup_{x ∈ [0,1]} |x^n (1 − x)| untuk n ≥ 1 dan tentukan apakah barisan tersebut konvergen seragam ke 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memakai metrik dasar dari Buku 01, tidak mengembangkan teori himpunan terbuka atau tertutup dari Buku 02, kelengkapan dari Buku 04, topologi umum dari Buku 09, maupun teori garis bilangan real pada Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Uji ini menerapkan definisi metrik supremum dari subbab A pada konvergensi seragam yang didefinisikan di subbab C.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah mengganti supremum atas seluruh X dengan nilai galat di satu titik pilihan.</p>
  </details>

  <details>
  <summary><h3>E. Contoh barisan fungsi kontinu berlimit diskontinu secara titik demi titik</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa kegagalan kekontinuan limit titik demi titik melalui barisan fungsi pangkat pada interval satuan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menunjukkan bahwa kekontinuan setiap fungsi dalam barisan tidak menjamin kekontinuan limit titik demi titik.</p>

  <h4>Poin bahasan</h4>
  <p>Setiap f_n(x) = x^n kontinu pada [0, 1], tetapi limit titik demi titiknya bernilai 0 pada [0, 1) dan 1 di titik 1, sehingga diskontinu di titik 1. Teorema limit seragam untuk fungsi kontinu tidak berlaku pada konvergensi titik demi titik saja (Munkres, 2000, §21; Copson, 1968).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi f : [0, 1] → ℝ yang diberikan oleh f(x) = 0 jika 0 ≤ x kurang dari 1 dan f(1) = 1 adalah limit titik demi titik dari f_n(x) = x^n, serta tidak kontinu di x = 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Untuk setiap n, f_n(x) = x^n kontinu pada [0, 1]; (2) untuk x kurang dari 1, lim_{n→∞} x^n = 0, sedangkan lim_{n→∞} 1^n = 1; (3) lim_{x→1, x kurang dari 1} f(x) = 0 ≠ f(1) = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 3, f_3(x) = x³ kontinu pada [0, 1], sedangkan limit titik demi titik barisannya memenuhi f(1) = 1 dan f(0,9) = 0; nilai f(x) = 0 untuk setiap x kurang dari 1 menunjukkan diskontinuitas di 1. Latihan: Tentukan fungsi limit titik demi titik dari w_n(x) = x^(3n) pada [0, 1] dan lokasi diskontinuitasnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memakai metrik dasar dari Buku 01, tidak mengembangkan teori himpunan terbuka atau tertutup dari Buku 02, kelengkapan dari Buku 04, topologi umum dari Buku 09, maupun teori garis bilangan real pada Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh ini melengkapi uji supremum subbab D dengan menunjukkan mengapa konvergensi seragam penting bagi pelestarian kekontinuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyimpulkan limit titik demi titik pasti kontinu hanya karena setiap fungsi dalam barisan kontinu.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Teorema Limit Seragam (Uniform Limit Theorem)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas kestabilan kekontinuan terhadap limit seragam, penerapan uji-M pada deret fungsi, dan metrik seragam pada ruang fungsi. Contoh tandingan menunjukkan bahwa konvergensi titik demi titik saja tidak menjamin kekontinuan limit.</p>

  <details>
  <summary><h3>A. Bukti ε/3 bahwa limit seragam barisan fungsi kontinu tetap kontinu</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membuktikan bahwa limit seragam barisan fungsi kontinu bernilai dalam ruang metrik tetap kontinu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memilih indeks barisan dan lingkungan titik agar galat total fungsi limit kurang dari ε.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk setiap x₀ dan ε lebih dari nol, kontinuitas f_N mengendalikan selisih f_N(x) dan f_N(x₀), sedangkan konvergensi seragam mengendalikan kedua galat antara f dan f_N dengan batas ε/3. Ketaksamaan segitiga kemudian membuktikan kontinuitas f di x₀ (Munkres, 2000, §21; Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Barisan f_n: X → Y konvergen seragam ke f jika untuk setiap ε lebih dari nol terdapat N sehingga n ≥ N mengakibatkan d_Y(f_n(x), f(x)) kurang dari ε untuk setiap x ∈ X.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pilih N sehingga d_Y(f_N(x), f(x)) kurang dari ε/3 untuk semua x; (2) pilih δ sehingga d_X(x, x₀) kurang dari δ mengakibatkan d_Y(f_N(x), f_N(x₀)) kurang dari ε/3; (3) jumlah tiga galat memberi d_Y(f(x), f(x₀)) kurang dari ε.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada X = [0,1], misalkan f_n(x) = x + 1/n dan f(x) = x. Galat seragamnya adalah supₓ |f_n(x) − f(x)| = 1/n, yang menuju nol, dan f kontinu. Latihan: Untuk g_n(x) = 2x + 1/n pada [0,1], tentukan galat seragam antara g_n dan limitnya ketika n = 4.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memakai metrik dasar dari Buku 01 dan tidak mengembangkan teori himpunan terbuka atau tertutup Buku 02, kelengkapan Buku 04, topologi umum Buku 09, ataupun teori garis bilangan real Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Hasil ini menjadi dasar bagi subbab B tentang limit jumlah parsial deret fungsi.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah mengendalikan hanya satu galat ε/3 dan mengabaikan dua galat lain pada ketaksamaan segitiga.</p>
  </details>

  <details>
  <summary><h3>B. Aplikasi pada deret fungsi melalui uji-M Weierstrass dasar</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menggunakan batas suku-suku deret untuk memperoleh konvergensi seragam dan kontinuitas jumlahnya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menerapkan uji-M dengan batas numerik yang dapat dijumlahkan dan menyimpulkan kontinuitas jumlah deret.</p>

  <h4>Poin bahasan</h4>
  <p>Jika |u_n(x)| ≤ M_n untuk semua x dan jumlah M_n konvergen, deret fungsi konvergen seragam karena ekor jumlahnya dibatasi oleh ekor deret bilangan M_n. Jika setiap u_n kontinu, jumlah seragam tersebut kontinu menurut teorema limit seragam (Munkres, 2000, §21; Carothers, 2000).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Deret fungsi Σu_n konvergen seragam pada X jika barisan jumlah parsial S_N(x) = Σ dari n = 1 sampai N u_n(x) konvergen seragam pada X.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pastikan |u_n(x)| ≤ M_n untuk setiap x; (2) pastikan ΣM_n konvergen; (3) gunakan |Σ dari n = N+1 sampai m u_n(x)| ≤ Σ dari n = N+1 sampai m M_n untuk menyimpulkan konvergensi seragam.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada [0,1], ambil u_n(x) = xⁿ/2ⁿ. Karena |u_n(x)| ≤ 1/2ⁿ dan Σ dari n = 1 sampai tak hingga 1/2ⁿ = 1, deret konvergen seragam; jumlahnya x/(2 − x), yang bernilai 1 saat x = 1. Latihan: Untuk v_n(x) = xⁿ/3ⁿ pada [0,1], hitung batas ekor Σ dari n = 3 sampai tak hingga 1/3ⁿ.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada uji-M dasar, bukan teori deret fungsi yang lebih luas, dan tetap membedakan materi Buku 01, Buku 02, Buku 04, Buku 09, serta Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Uji-M menghubungkan kriteria numerik konvergensi dengan teorema limit seragam pada subbab A.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyatakan uji-M berlaku hanya karena setiap suku memiliki batas, tanpa memastikan bahwa deret batas M_n konvergen.</p>
  </details>

  <details>
  <summary><h3>C. Kegagalan teorema bila konvergensi hanya titik demi titik</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memperlihatkan bahwa limit titik demi titik fungsi kontinu dapat tidak kontinu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memeriksa limit titik demi titik suatu barisan dan mengidentifikasi titik diskontinuitas limitnya.</p>

  <h4>Poin bahasan</h4>
  <p>Konvergensi titik demi titik hanya mengharuskan konvergensi pada setiap titik secara terpisah, sehingga tidak memberi satu indeks yang berlaku serentak pada seluruh domain. Barisan fungsi kontinu xⁿ pada [0,1] memiliki limit yang tidak kontinu, menunjukkan perlunya hipotesis konvergensi seragam (Munkres, 2000, §21; Ó Searcóid, 2006).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Barisan f_n konvergen titik demi titik ke f pada X jika untuk setiap x ∈ X dan setiap ε lebih dari nol terdapat N yang boleh bergantung pada x sehingga n ≥ N mengakibatkan d_Y(f_n(x), f(x)) kurang dari ε.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tetapkan f_n(x) = xⁿ pada [0,1]; (2) untuk 0 ≤ x kurang dari 1, limitnya 0, sedangkan pada x = 1 limitnya 1; (3) fungsi limit bernilai 0 pada [0,1) dan 1 di 1, sehingga tidak kontinu di 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 2, f₂(1/2) = 1/4 dan f₂(1) = 1; secara umum limitnya f(x) = 0 jika 0 ≤ x kurang dari 1 dan f(1) = 1, yang diskontinu di 1. Latihan: Untuk h_n(x) = xⁿ pada [0,1], hitung h₃(1/2) dan tentukan limit titik demi titik h_n(1/2).</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh ini membatasi pembahasan pada barisan fungsi di interval dan tidak menggantikan metrik dasar Buku 01, himpunan terbuka atau tertutup Buku 02, kelengkapan Buku 04, topologi umum Buku 09, atau garis bilangan real Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh ini menjelaskan mengapa asumsi konvergensi seragam pada teorema subbab A tidak dapat dihilangkan.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menganggap limit titik demi titik fungsi kontinu selalu kontinu karena setiap anggota barisan kontinu.</p>
  </details>

  <details>
  <summary><h3>D. Ketertutupan himpunan fungsi kontinu terbatas C_b(X, Y) terhadap d_∞</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menunjukkan bahwa limit seragam fungsi kontinu terbatas tetap berada dalam kelas tersebut apabila ruang sasaran lengkap.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan ketertutupan C_b(X, Y) dalam ruang fungsi terbatas dengan metrik supremum saat Y lengkap.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk fungsi terbatas, d_∞(f,g) = supₓ d_Y(f(x),g(x)) merupakan metrik seragam, dan konvergensi terhadapnya berarti konvergensi seragam. Jika Y lengkap, barisan Cauchy seragam memiliki limit bernilai di Y; limit seragam fungsi kontinu tetap kontinu dan terbatas (Munkres, 2000, §21 dan §43; Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>C_b(X,Y) = {f: X → Y | f kontinu dan terbatas}; d_∞(f,g) = supₓ∈X d_Y(f(x),g(x)), dengan Y lengkap dan X tidak kosong.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil (f_n) dalam C_b(X,Y) yang konvergen terhadap d_∞ ke f; (2) d_∞(f_n,f) menuju nol, sehingga f_n konvergen seragam ke f; (3) teorema limit seragam memberi kekontinuan f, dan d_Y(f(x),y₀) ≤ d_Y(f(x),f_N(x)) + d_Y(f_N(x),y₀) memberi keterbatasan f untuk suatu y₀ ∈ Y.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada X = [0,1] dan Y = ℝ, fungsi konstan f_n(x) = 1/n berada dalam C_b(X,ℝ), dengan d_∞(f_n,0) = 1/n; limit nol juga kontinu dan terbatas. Latihan: Untuk p_n(x) = 2 − 1/n pada [0,1], hitung d_∞(p₃,2).</p>

  <h4>Batas Cakupan</h4>
  <p>Ketertutupan ini dibahas dalam kerangka ruang metrik, terpisah dari metrik dasar Buku 01, himpunan terbuka atau tertutup Buku 02, teori kelengkapan Buku 04, topologi umum Buku 09, dan garis bilangan real Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Ketertutupan ini menggunakan teorema limit seragam dan prasyarat kelengkapan yang dikembangkan lebih lanjut dalam Buku 04.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah mengabaikan kelengkapan Y, padahal tanpa kelengkapan limit barisan Cauchy fungsi dapat tidak bernilai di Y.</p>
  </details>

  <details>
  <summary><h3>E. Pengantar metrik seragam pada ruang fungsi kontinu C([0,1])</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memperkenalkan jarak supremum untuk membandingkan fungsi kontinu pada interval tertutup.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung jarak seragam dua fungsi dan menafsirkan konvergensi terhadap metrik tersebut.</p>

  <h4>Poin bahasan</h4>
  <p>Pada C([0,1]), metrik seragam d_∞(f,g) = supₓ∈[0,1] |f(x) − g(x)| mengukur galat maksimum pada seluruh interval. Konvergensi terhadap metrik ini setara dengan konvergensi seragam, sehingga struktur metrik ruang fungsi langsung merekam jenis konvergensi yang dibahas pada §21 (Munkres, 2000, §21; Copson, 1968).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>C([0,1]) adalah himpunan fungsi kontinu bernilai real pada [0,1], dengan d_∞(f,g) = supₓ∈[0,1] |f(x) − g(x)|.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Bentuk fungsi galat q(x) = |f(x) − g(x)|; (2) tentukan nilai maksimum q pada [0,1]; (3) nilai maksimum itu sama dengan d_∞(f,g).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk f(x) = x dan g(x) = x², d_∞(f,g) = maxₓ∈[0,1] x(1 − x) = 1/4, karena maksimum tercapai di x = 1/2. Latihan: Untuk r(x) = 2x dan s(x) = x pada [0,1], hitung d_∞(r,s).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar ini membatasi diri pada metrik seragam di C([0,1]) dan tidak menguraikan metrik dasar Buku 01, himpunan terbuka atau tertutup Buku 02, kelengkapan Buku 04, topologi umum Buku 09, ataupun Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Metrik ini memberi bahasa ruang fungsi untuk menyatakan konvergensi seragam pada subbab A dan B.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menghitung selisih fungsi pada satu titik saja lalu menyatakannya sebagai supremum pada seluruh interval.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Kontinuitas Pemetaan Linear di Ruang Bernorma</h2></summary>

<p><strong>Catatan:</strong> Bab ini menghubungkan kontinuitas pemetaan linear dengan keterbatasan dan norma operator. Contoh-contohnya menunjukkan perbedaan perilaku operator pada ruang fungsi dan pada domain berdimensi hingga.</p>

  <details>
  <summary><h3>A. Ekuivalensi kontinuitas di nol, kontinuitas global, dan keterbatasan</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa kesetaraan tiga sifat untuk pemetaan linear antarruang bernorma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan bahwa kontinuitas di nol, kontinuitas di setiap titik, dan keterbatasan merupakan sifat yang ekuivalen.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk pemetaan linear T dari ruang bernorma X ke ruang bernorma Y, kontinuitas di nol ekuivalen dengan adanya konstanta C hingga sehingga norma Tx tidak melebihi C kali norma x. Keterbatasan tersebut juga menjamin kontinuitas di setiap titik melalui hubungan T(x+h)−Tx=Th (Sutherland, 2009; Munkres, 2000, §18).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>T disebut terbatas jika terdapat C≥0 sehingga ||Tx||≤C||x|| untuk setiap x∈X; T kontinu di nol jika untuk setiap ε lebih dari 0 terdapat δ lebih dari 0 sehingga ||x|| kurang dari δ mengakibatkan ||Tx|| kurang dari ε.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Kontinu di nol mengakibatkan terbatas: pilih δ untuk ε=1; (2) jika x≠0, terapkan syarat pada δx/(2||x||), sehingga ||Tx||≤(2/δ)||x||; (3) jika ||Tx||≤C||x||, maka ||T(x+h)−Tx||≤C||h||.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk T:R²→R dengan T(x,y)=2x−y dan norma Euclidean, ketaksamaan Cauchy–Schwarz memberi |T(x,y)|≤√5√(x²+y²), dengan kesamaan pada (x,y)=(2/√5,−1/√5); jadi T kontinu. Latihan: tentukan konstanta keterbatasan terkecil untuk S(x,y)=x+2y dengan norma Euclidean.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini memakai ruang bernorma, bukan pengembangan metrik dasar Buku 01, teori himpunan terbuka dan tertutup Buku 02, kelengkapan Buku 04, topologi umum Buku 09, ataupun garis bilangan real dalam Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Ekuivalensi ini menjadi dasar pendefinisian norma operator pada Subbab B.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menganggap linearitas saja menjamin kontinuitas, padahal hal itu tidak berlaku untuk domain berdimensi tak hingga.</p>
  </details>

  <details>
  <summary><h3>B. Norma operator ||T|| = sup_{||x|| ≤ 1} ||Tx||</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji norma operator sebagai ukuran keterbatasan pemetaan linear.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung norma operator pada contoh hingga dimensi dan menafsirkan supremumnya sebagai batas keluaran pada bola satuan.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk T terbatas, norma operator adalah supremum norma Tx pada bola satuan domain dan merupakan konstanta keterbatasan terkecil bagi T. Norma ini memenuhi ||Tx||≤||T||||x|| dan mengukur pengaruh maksimum T terhadap norma vektor masukan (Sutherland, 2009; Ó Searcóid, 2006).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>||T||=sup{||Tx||:x∈X, ||x||≤1}; jika supremum ini hingga, T disebut operator terbatas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Batasi x pada ||x||≤1; (2) hitung atau batasi ||Tx|| pada himpunan itu; (3) ambil supremum untuk memperoleh ||T||.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk T:R²→R, T(x,y)=3x+4y dengan norma Euclidean, Cauchy–Schwarz memberi |T(x,y)|≤5√(x²+y²), dan kesamaan tercapai pada (3/5,4/5); maka ||T||=5. Latihan: hitung norma operator S(x,y)=5x+12y dari R² Euclidean ke R.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini memakai ruang bernorma, bukan pengembangan metrik dasar Buku 01, teori himpunan terbuka dan tertutup Buku 02, kelengkapan Buku 04, topologi umum Buku 09, ataupun garis bilangan real dalam Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Norma operator memberi batas langsung bagi nilai fungsional evaluasi yang dibahas pada Subbab C.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah memakai supremum pada bola satuan terbuka tanpa memeriksa bahwa supremum itu tetap sama dengan nilai pada bola satuan tertutup.</p>
  </details>

  <details>
  <summary><h3>C. Contoh fungsional linear kontinu: evaluasi titik pada C([0,1])</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menilai kontinuitas fungsional yang mengambil nilai fungsi pada suatu titik tetap.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan keterbatasan fungsional evaluasi dan menentukan norma operatornya pada ruang fungsi kontinu.</p>

  <h4>Poin bahasan</h4>
  <p>Pada C([0,1]) dengan norma supremum, fungsional evaluasi di titik a mengirim f ke f(a) dan memenuhi |f(a)|≤||f||∞. Fungsi konstan bernilai satu mencapai batas tersebut, sehingga norma fungsionalnya tepat satu (Sutherland, 2009; Munkres, 2000, §18 dan §20).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk a∈[0,1], definisikan δₐ:C([0,1])→R dengan δₐ(f)=f(a), dan ||f||∞=sup{|f(t)|:t∈[0,1]}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) |δₐ(f)|=|f(a)|; (2) |f(a)|≤sup{|f(t)|:t∈[0,1]}=||f||∞; (3) untuk f(t)=1, diperoleh |δₐ(f)|=||f||∞=1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ambil a=1/2 dan f(t)=t²; maka δₐ(f)=1/4, sedangkan ||f||∞=1 dan ||δₐ||=1. Latihan: untuk a=1/3 dan g(t)=2t+1, hitung δₐ(g) dan ||g||∞.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini memakai ruang bernorma, bukan pengembangan metrik dasar Buku 01, teori himpunan terbuka dan tertutup Buku 02, kelengkapan Buku 04, topologi umum Buku 09, ataupun garis bilangan real dalam Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh ini menerapkan norma operator dari Subbab B pada ruang fungsi kontinu.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyimpulkan norma evaluasi kurang dari satu hanya karena nilai fungsi tertentu di titik evaluasi kecil.</p>
  </details>

  <details>
  <summary><h3>D. Contoh pemetaan linear tak kontinu: operator turunan di ruang polinomial</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menunjukkan bahwa operator turunan pada polinomial dapat tak terbatas terhadap norma supremum.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan ketidakkontinuan operator turunan dengan barisan polinomial yang normanya tetap tetapi norma turunannya tak terbatas.</p>

  <h4>Poin bahasan</h4>
  <p>Pada ruang polinomial dengan norma supremum di [0,1], operator turunan bersifat linear, tetapi keterbatasannya gagal. Polinomial t pangkat n memiliki norma satu, sementara norma turunannya n, sehingga norma hasil tidak mempunyai batas seragam (Carothers, 2000; Ó Searcóid, 2006).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada P, ruang semua polinomial real di [0,1] dengan ||p||∞=sup{|p(t)|:t∈[0,1]}, definisikan D:P→P dengan Dp=p′; operator ini terbatas jika terdapat C≥0 sehingga ||p′||∞≤C||p||∞ untuk setiap p∈P.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pilih pₙ(t)=tⁿ untuk n bilangan bulat positif; (2) ||pₙ||∞=1; (3) ||Dpₙ||∞=||nt pangkat (n−1)||∞=n, sehingga tidak ada C hingga yang memenuhi batas keterbatasan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk p₄(t)=t⁴, diperoleh ||p₄||∞=1 dan Dp₄(t)=4t³ dengan ||Dp₄||∞=4; secara umum, nilai norma turunan pₙ menjadi n. Latihan: hitung ||p₆||∞ dan ||Dp₆||∞ untuk p₆(t)=t⁶.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini memakai ruang bernorma, bukan pengembangan metrik dasar Buku 01, teori himpunan terbuka dan tertutup Buku 02, kelengkapan Buku 04, topologi umum Buku 09, ataupun garis bilangan real dalam Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh ini menegaskan kontras dengan Subbab E, tempat domain berdimensi hingga menjamin keterbatasan setiap pemetaan linear.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menganggap operator turunan terbatas karena setiap polinomial individual memiliki turunan polinomial.</p>
  </details>

  <details>
  <summary><h3>E. Keterbatasan otomatis transformasi linear berdomain dimensi hingga</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan alasan setiap pemetaan linear dari domain berdimensi hingga ke ruang bernorma bersifat terbatas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memakai basis domain dan ketaksamaan norma untuk membuktikan keterbatasan transformasi linear berdimensi hingga.</p>

  <h4>Poin bahasan</h4>
  <p>Jika domain berdimensi hingga, pilih basis dan tulis setiap vektor sebagai kombinasi linear basis tersebut; kekontinuan norma koordinat menjamin norma koefisien dikendalikan oleh norma vektor. Ketaksamaan segitiga kemudian memberi batas bagi norma citra, tanpa mensyaratkan kodomain berdimensi hingga (Sutherland, 2009; Carothers, 2000).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan X berdimensi hingga dengan basis e₁,…,eₙ dan Y ruang bernorma; pemetaan linear T:X→Y terbatas jika terdapat C≥0 sehingga ||Tx||≤C||x|| untuk setiap x∈X.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tulis x=∑ᵢ₌₁ⁿ aᵢeᵢ; (2) gunakan ||Tx||≤∑ᵢ₌₁ⁿ|aᵢ|||Teᵢ||; (3) keterbatasan koordinat terhadap ||x|| memberi suatu C hingga sehingga ||Tx||≤C||x||.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk T:R²→R, T(x,y)=2x−3y dengan norma l₁ pada R², berlaku |T(x,y)|≤2|x|+3|y|≤3(|x|+|y|), sehingga T terbatas dengan norma operator 3; kesamaan tercapai pada (0,1). Latihan: tentukan norma operator S(x,y)=4x−y dari R² bernorma l₁ ke R bernorma biasa.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini memakai ruang bernorma, bukan pengembangan metrik dasar Buku 01, teori himpunan terbuka dan tertutup Buku 02, kelengkapan Buku 04, topologi umum Buku 09, ataupun garis bilangan real dalam Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Hasil ini menjelaskan mengapa contoh operator tak terbatas pada Subbab D memerlukan domain berdimensi tak hingga.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah mengira hasil ini juga menjamin setiap pemetaan linear berdomain berdimensi tak hingga terbatas.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kontinuitas pada Ruang Produk dan Subruang</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedakan kontinuitas terpisah dari kontinuitas serentak, lalu menggunakan proyeksi produk dan kerapatan subruang untuk menguji pemetaan serta ekstensi kontinu. Ekstensi dibahas dengan syarat keseragaman dan kelengkapan yang diperlukan agar limitnya terdefinisi.</p>

  <details>
  <summary><h3>A. Kontinuitas terpisah vs kontinuitas serentak pada X × Y</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membandingkan kontinuitas pada tiap variabel secara sendiri-sendiri dengan kontinuitas terhadap pasangan variabel.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa dapat membedakan kedua jenis kontinuitas melalui definisi lingkungan dan uji lintasan.</p>

  <h4>Poin bahasan</h4>
  <p>Kontinuitas terpisah di (a,b) berarti irisan tiap pemetaan satu variabel kontinu pada titik terkait, sedangkan kontinuitas serentak mensyaratkan satu kendali untuk perubahan kedua koordinat sekaligus. Kontinuitas serentak mengakibatkan kontinuitas terpisah, tetapi arah sebaliknya tidak berlaku (Munkres, 2000, §18; Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk f: X × Y → Z, kontinuitas terpisah di (a,b) berarti x ↦ f(x,b) kontinu di a dan y ↦ f(a,y) kontinu di b; kontinuitas serentak berarti untuk setiap ε lebih dari 0 terdapat δ lebih dari 0 sehingga dX(x,a) kurang dari δ dan dY(y,b) kurang dari δ mengakibatkan dZ(f(x,y),f(a,b)) kurang dari ε.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Kontinuitas terpisah: f_b(x)=f(x,b) kontinu di a dan f_a(y)=f(a,y) kontinu di b. (2) Kontinuitas serentak: dX(x,a) kurang dari δ dan dY(y,b) kurang dari δ mengakibatkan dZ(f(x,y),f(a,b)) kurang dari ε. (3) Kontinuitas serentak mengakibatkan kontinuitas terpisah dengan menetapkan salah satu koordinat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk f(x, y) = xy pada R², di (1, 2) ketika |x − 1| kurang dari 1 berlaku |x| kurang dari 2 sehingga |xy − 2| = |x(y − 2) + 2(x − 1)| ≤ |x||y − 2| + 2|x − 1| kurang dari 2|y − 2| + 2|x − 1|; maka pilihan δ = min(1, ε/4) memberi 2|y − 2| + 2|x − 1| kurang dari 4δ ≤ ε dan membuktikan kontinuitas di (1, 2). Latihan: Untuk f(x,y)=x+y di (2,3), tentukan δ sebagai fungsi ε dengan batasan |x−2| kurang dari δ dan |y−3| kurang dari δ.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini memakai Buku 01 untuk metrik dasar dan Buku 02 untuk himpunan terbuka serta tertutup, tanpa mengembangkan topologi umum pada Buku 09 atau kalkulus garis bilangan real pada Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Pembedaan ini menyiapkan penggunaan kriteria komponen pada ruang produk di Subbab C.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menganggap kontinuitas pada setiap irisan koordinat sudah menjamin kontinuitas serentak.</p>
  </details>

  <details>
  <summary><h3>B. Contoh fungsi R^2 → R kontinu terpisah tetapi tak kontinu di (0, 0)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa fungsi konkret yang kontinu pada tiap irisan koordinat tetapi gagal kontinu di titik asal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa dapat membuktikan kontinuitas terpisah dan ketakkontinuan serentak dengan lintasan yang sesuai.</p>

  <h4>Poin bahasan</h4>
  <p>Fungsi yang kontinu pada setiap garis koordinat melalui titik asal belum tentu kontinu sebagai pemetaan pada ruang produk. Kriteria barisan untuk topologi metrik menunjukkan kegagalan kontinuitas jika terdapat barisan menuju titik tersebut yang nilai fungsinya tidak menuju nilai di titik itu (Munkres, 2000, §21; Ó Searcóid, 2006).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tetapkan f: R² → R dengan f(x,y)=xy/(x²+y²) jika (x,y) ≠ (0,0), dan f(0,0)=0; kontinuitas terpisah berarti setiap pembatasan f pada garis horizontal atau vertikal kontinu sebagai fungsi satu variabel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Untuk y tetap tidak nol, lim x→0 f(x,y)=0; untuk y=0, irisan bernilai 0. (2) Untuk x tetap tidak nol, lim y→0 f(x,y)=0; untuk x=0, irisan bernilai 0. (3) Sepanjang (t,t), f(t,t)=1/2 untuk t ≠ 0, sehingga limit lintasan itu bukan f(0,0).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada barisan (1/n,1/n), yang menuju (0,0), nilai f selalu 1/2, padahal f(0,0)=0; jadi f tidak kontinu di (0,0), meskipun kedua irisan koordinat kontinu di sana. Latihan: Untuk fungsi g(x,y)=x²y/(x⁴+y²) jika (x,y) ≠ (0,0), dan g(0,0)=0, hitung nilai g(t,t²) untuk t ≠ 0 dan simpulkan apakah g kontinu di asal.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memakai metrik dasar Buku 01 dan konsep himpunan tertutup Buku 02 hanya sebagai latar, tanpa membahas kelengkapan Buku 04, topologi umum Buku 09, atau kalkulus garis bilangan real pada Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh ini menjelaskan mengapa kriteria komponen pada Subbab C mensyaratkan kontinuitas terhadap pasangan koordinat.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menguji hanya irisan horizontal dan vertikal lalu menyimpulkan kontinuitas di asal.</p>
  </details>

  <details>
  <summary><h3>C. Sifat universal ruang produk untuk pemetaan f = (f_1, f_2)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguji kontinuitas pemetaan bernilai produk melalui kontinuitas setiap komponen koordinatnya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa dapat membuktikan ekuivalensi kontinuitas pemetaan ke produk dan kontinuitas seluruh komponennya.</p>

  <h4>Poin bahasan</h4>
  <p>Pemetaan ke ruang produk kontinu tepat ketika seluruh pemetaan komponennya kontinu, karena proyeksi koordinat kontinu dan basis topologi produk dibentuk dari kendala pada koordinat. Untuk dua faktor, sifat ini mengubah pemeriksaan pemetaan pasangan menjadi dua pemeriksaan skalar atau komponen (Munkres, 2000, §19; Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk ruang metrik X, Y₁, Y₂ dan pemetaan f: X → Y₁ × Y₂, tulis f(x)=(f₁(x),f₂(x)), dengan f₁=π₁∘f dan f₂=π₂∘f; f kontinu jika dan hanya jika f₁ serta f₂ kontinu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Definisikan π₁(y₁,y₂)=y₁ dan π₂(y₁,y₂)=y₂. (2) Jika f kontinu, maka fᵢ=πᵢ∘f kontinu untuk i=1,2. (3) Jika f₁ dan f₂ kontinu, prapeta setiap himpunan terbuka basis U₁ × U₂ adalah f₁⁻¹(U₁) ∩ f₂⁻¹(U₂), yang terbuka.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk f: R → R² dengan f(t)=(t²,3t), kedua komponen kontinu sehingga f kontinu; f(2)=(4,6). Latihan: Untuk h(t)=(2t+1,t²−1), hitung h(−2) dan nyatakan dua komponen yang dipakai untuk memeriksa kontinuitasnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini menggunakan metrik dasar Buku 01 dan himpunan terbuka Buku 02, sedangkan kelengkapan Buku 04, topologi umum Buku 09, serta kalkulus garis bilangan real pada Calculus Buku 39 tetap di luar cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Kriteria komponen ini menjadi perangkat untuk memeriksa pemetaan yang melibatkan subruang pada Subbab D dan E.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah memeriksa satu komponen saja dan menganggap itu cukup untuk kontinuitas ke produk.</p>
  </details>

  <details>
  <summary><h3>D. Ekstensi fungsi kontinu dari subruang padat (ringkas via limit barisan)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membangun ekstensi kontinu dari subruang padat dengan limit barisan, disertai syarat seragam dan kelengkapan kodomain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa dapat menentukan nilai ekstensi melalui pendekatan barisan dan menjelaskan mengapa hasilnya tidak bergantung pada barisan yang dipilih.</p>

  <h4>Poin bahasan</h4>
  <p>Kontinuitas saja pada subruang padat tidak menjamin adanya ekstensi kontinu; keseragaman kontinu dan kelengkapan kodomain menyediakan limit yang diperlukan. Untuk setiap titik di ruang asal, nilai ekstensi ditetapkan sebagai limit citra barisan dari subruang yang mendekati titik itu (Munkres, 2000, §43; Carothers, 2000).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan A padat dalam ruang metrik X, Y ruang metrik lengkap, dan f: A → Y kontinu seragam; ekstensi F: X → Y memenuhi F|A=f dan, untuk setiap x∈X, F(x)=lim f(aₙ) bagi barisan aₙ∈A dengan aₙ→x.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pilih barisan (aₙ) di A dengan aₙ→x. (2) Kontinuitas seragam membuat (f(aₙ)) barisan Cauchy, sehingga memiliki limit di Y. (3) Kontinuitas seragam juga memastikan dua pilihan barisan menuju x memberi limit yang sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ambil A=Q, X=R, Y=R, dan f(q)=q; f kontinu seragam, dan untuk aₙ=⌊10ⁿx⌋/10ⁿ berlaku |aₙ−x| kurang dari 10⁻ⁿ, sehingga F(x)=lim aₙ=x. Latihan: Untuk x=3/8, hitung a₁ dan a₂ dengan rumus tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memakai metrik dasar Buku 01 dan himpunan padat sebagai latar Buku 02, tetapi tidak mengembangkan teori kelengkapan Buku 04, topologi umum Buku 09, atau kalkulus garis bilangan real pada Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Keunikan nilai limit pada konstruksi ini berkaitan langsung dengan argumen keunikan ekstensi pada Subbab E.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyatakan setiap fungsi kontinu pada subruang padat dapat diperluas, padahal syarat kontinuitas seragam dan kelengkapan kodomain berperan penting.</p>
  </details>

  <details>
  <summary><h3>E. Ketunggalan ekstensi kontinu jika dua fungsi sepakat di himpunan padat</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membuktikan bahwa dua fungsi kontinu yang sepakat pada himpunan padat harus sepakat pada seluruh domain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa dapat menggunakan barisan dari himpunan padat untuk membuktikan keunikan ekstensi kontinu.</p>

  <h4>Poin bahasan</h4>
  <p>Jika dua pemetaan kontinu dari ruang metrik ke ruang metrik sepakat pada himpunan padat, kontinuitas dan limit barisan memaksa nilainya sepakat di setiap titik domain. Argumen ini memberi keunikan ekstensi, bukan dengan sendirinya keberadaan ekstensi (Munkres, 2000, §21; Ó Searcóid, 2006).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan A padat dalam ruang metrik X, Y ruang metrik, dan F,G: X → Y kontinu; jika F(a)=G(a) untuk setiap a∈A, maka F(x)=G(x) untuk setiap x∈X.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Untuk x∈X, pilih barisan aₙ∈A dengan aₙ→x. (2) Karena F(aₙ)=G(aₙ), limit kedua barisan citra sama. (3) Kontinuitas memberi F(aₙ)→F(x) dan G(aₙ)→G(x), sehingga F(x)=G(x).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada X=[0,1] dan A=Q∩[0,1], fungsi F(x)=x² dan G(x)=x² sepakat di A dan di seluruh X; khususnya F(1/2)=G(1/2)=1/4. Latihan: Jika F(x)=3x+2 dan G(x)=mx+2 kontinu pada [0,1] serta sepakat di Q∩[0,1], tentukan m.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan memakai metrik dasar Buku 01 dan kepadatan dalam konteks himpunan Buku 02, tanpa memasuki kelengkapan Buku 04, topologi umum Buku 09, atau kalkulus garis bilangan real pada Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Hasil ini melengkapi konstruksi ekstensi melalui limit barisan pada Subbab D dengan menjamin bahwa ekstensi kontinu yang ada hanya satu.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyimpulkan keunikan dari kesepakatan pada himpunan yang tidak padat, sebab nilai fungsi di luar himpunan itu belum tentu ditentukan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 19: Diskontinuitas dan Himpunan Titik Kontinuitas</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengukur perubahan nilai fungsi di sekitar suatu titik melalui osilasi dan menghubungkan ukuran tersebut dengan kontinuitas. Pembahasan berakhir dengan deskripsi himpunan titik kontinuitas sebagai irisan terhitung himpunan terbuka.</p>

  <details>
  <summary><h3>A. Osilasi fungsi ω(f, x_0) pada bola berpusat x_0</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa cara mengukur rentang nilai fungsi pada lingkungan metrik yang menyusut menuju titik tertentu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa dapat menghitung osilasi fungsi di suatu titik dari supremum selisih nilai pada bola-bola di sekitar titik tersebut.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk fungsi bernilai real, osilasi lokal diperoleh dengan mengambil infimum rentang nilai fungsi pada bola berpusat di titik yang ditinjau. Penggunaan lingkungan metrik untuk menguji perilaku lokal fungsi berkaitan dengan pembahasan kontinuitas dan barisan dalam topologi metrik (Munkres, 2000, §21; Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan (X,d) ruang metrik, A bagian dari X, dan f:A→ℝ. Untuk x₀∈A dan r lebih dari 0, tetapkan Ω(f,x₀,r)=sup{|f(y)−f(z)|: y,z∈A dan d(y,x₀) kurang dari r dan d(z,x₀) kurang dari r}. Osilasi f di x₀ adalah ω(f,x₀)=inf{Ω(f,x₀,r): r lebih dari 0}, dengan nilai supremum atau infimum diperbolehkan bernilai tak hingga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pilih r lebih dari 0 dan bentuk A∩B(x₀,r). (2) Hitung atau estimasi Ω(f,x₀,r) sebagai supremum |f(y)−f(z)| untuk y,z dalam bola tersebut. (3) Ambil infimum Ω(f,x₀,r) atas semua r lebih dari 0 untuk memperoleh ω(f,x₀).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk f(x)=x² pada ℝ dan x₀=0, pada bola dengan jari-jari r berlaku |y²−z²| kurang dari r², dan supremumnya adalah r²; karena infimum r² untuk r lebih dari 0 adalah 0, maka ω(f,0)=0. Latihan: tentukan ω(f,2) untuk f(x)=3x+1 pada ℝ.</p>

  <h4>Batas Cakupan</h4>
  <p>Buku 01 membahas metrik dasar; Buku 02 membahas himpunan terbuka dan tertutup; Buku 04 membahas kelengkapan; Buku 09 membahas topologi umum; Calculus Buku 39 membahas garis bilangan real.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep ini menyiapkan kriteria kontinuitas pada subbab B dan menggunakan bola yang dipelajari dalam ruang metrik.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil nilai |f(y)−f(x₀)| saja tidak selalu memberikan osilasi, sebab definisi membandingkan setiap pasangan nilai f(y) dan f(z) dalam bola.</p>
  </details>

  <details>
  <summary><h3>B. Kriteria: f kontinu di x_0 jika dan hanya jika ω(f, x_0) = 0</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membuktikan kesetaraan antara kontinuitas di titik dan lenyapnya osilasi di titik itu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa dapat menggunakan definisi kontinuitas dan osilasi untuk membuktikan kedua arah kriteria pada ruang metrik.</p>

  <h4>Poin bahasan</h4>
  <p>Jika f kontinu di x₀, semua nilai f pada bola yang cukup kecil berada sedekat yang dikehendaki terhadap f(x₀), sehingga rentang nilainya menyusut menuju nol. Sebaliknya, osilasi nol memaksa nilai f(y) mendekati f(x₀) saat y mendekati x₀, sesuai kerangka kontinuitas pada topologi metrik (Munkres, 2000, §18 dan §21; Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk f:A→ℝ dengan A bagian dari ruang metrik X dan x₀∈A, f kontinu di x₀ jika untuk setiap ε lebih dari 0 terdapat δ lebih dari 0 sehingga d(x,x₀) kurang dari δ dan x∈A mengakibatkan |f(x)−f(x₀)| kurang dari ε. Kriterianya adalah f kontinu di x₀ jika dan hanya jika ω(f,x₀)=0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Jika f kontinu di x₀, pilih δ sehingga setiap nilai f pada B(x₀,δ)∩A berjarak kurang dari ε/2 dari f(x₀). (2) Untuk y,z dalam bola itu, |f(y)−f(z)| kurang dari ε, sehingga ω(f,x₀) kurang dari atau sama dengan ε untuk setiap ε lebih dari 0. (3) Jika ω(f,x₀)=0, untuk setiap ε lebih dari 0 pilih r sehingga Ω(f,x₀,r) kurang dari ε; karena x₀ berada dalam bola itu, |f(x)−f(x₀)| kurang dari ε.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk f(x)=|x| pada ℝ dan x₀=0, jika |y| kurang dari r dan |z| kurang dari r, maka ||y|−|z|| kurang dari r; supremum rentangnya adalah r, sehingga ω(f,0)=inf_{r lebih dari 0} r=0 dan f kontinu di 0. Latihan: gunakan kriteria osilasi untuk menentukan apakah f(x)=x² kontinu di x₀=3.</p>

  <h4>Batas Cakupan</h4>
  <p>Buku 01 membahas metrik dasar; Buku 02 membahas himpunan terbuka dan tertutup; Buku 04 membahas kelengkapan; Buku 09 membahas topologi umum; Calculus Buku 39 membahas garis bilangan real.</p>

  <h4>Keterkaitan</h4>
  <p>Kriteria ini menjadi alat utama untuk menentukan himpunan titik kontinuitas pada subbab C sampai E.</p>

  <h4>Kesalahan umum</h4>
  <p>Dari ω(f,x₀)=0 tidak boleh disimpulkan bahwa f konstan pada suatu bola; yang dijamin hanya bahwa rentang nilainya dapat dibuat sekecil yang dikehendaki.</p>
  </details>

  <details>
  <summary><h3>C. Contoh fungsi Dirichlet dan fungsi Thomae (popcorn) di [0, 1]</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membandingkan fungsi yang tidak kontinu di mana pun dengan fungsi yang kontinu tepat pada bilangan irasional dalam interval [0,1].</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa dapat menentukan osilasi dan himpunan titik kontinuitas kedua fungsi pada [0,1].</p>

  <h4>Poin bahasan</h4>
  <p>Fungsi Dirichlet bernilai satu pada bilangan rasional dan nol pada bilangan irasional, sehingga setiap lingkungan relatif di [0,1] memuat kedua jenis bilangan dan osilasinya selalu satu. Untuk fungsi Thomae, nilai pada p/q dalam bentuk paling sederhana adalah 1/q, sedangkan nilai pada bilangan irasional adalah nol; analisis titik rasional dan irasional menghasilkan himpunan kontinuitas yang berbeda (Munkres, 2000, §17 dan §21; Carothers, 2000).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada [0,1], fungsi Dirichlet D ditentukan oleh D(x)=1 jika x rasional dan D(x)=0 jika x irasional. Fungsi Thomae T ditentukan oleh T(x)=1/q jika x=p/q rasional dalam bentuk paling sederhana dengan q bilangan bulat positif, serta T(x)=0 jika x irasional.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Untuk setiap x∈[0,1] dan r lebih dari 0, bola relatif B(x,r)∩[0,1] memuat bilangan rasional dan irasional, sehingga ω(D,x)=1. (2) Jika x irasional, untuk setiap ε lebih dari 0 hanya ada berhingga banyak bilangan rasional p/q di [0,1] dengan 1/q lebih dari atau sama dengan ε. (3) Karena bilangan rasional tersebut dapat dihindari dalam lingkungan cukup kecil dari x, ω(T,x)=0; jika x=p/q dalam bentuk paling sederhana, ω(T,x)=1/q.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada x=1/2, fungsi Dirichlet memiliki osilasi 1; fungsi Thomae bernilai 1/2 dan memiliki osilasi 1/2. Pada x=√2/2, yang irasional dan berada di [0,1], fungsi Thomae memiliki osilasi 0. Latihan: tentukan nilai dan osilasi fungsi Thomae di x=2/3.</p>

  <h4>Batas Cakupan</h4>
  <p>Buku 01 membahas metrik dasar; Buku 02 membahas himpunan terbuka dan tertutup; Buku 04 membahas kelengkapan; Buku 09 membahas topologi umum; Calculus Buku 39 membahas garis bilangan real.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh ini menerapkan kriteria osilasi pada subbab B dan memperlihatkan bentuk himpunan titik kontinuitas yang dibahas pada subbab E.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada fungsi Thomae, penyebut q harus berasal dari pecahan p/q yang sudah disederhanakan; memakai penyebut pecahan yang belum sederhana dapat menghasilkan nilai fungsi yang keliru.</p>
  </details>

  <details>
  <summary><h3>D. Keterbukaan himpunan {x : ω(f, x) kurang dari ε}</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menunjukkan bahwa titik-titik dengan osilasi kurang dari ambang positif membentuk himpunan terbuka relatif pada domain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa dapat membuktikan keterbukaan himpunan tingkat osilasi menggunakan bola dan definisi osilasi.</p>

  <h4>Poin bahasan</h4>
  <p>Jika ω(f,x) kurang dari ε, terdapat bola berpusat di x yang rentang nilai f-nya kurang dari ε. Setiap titik yang cukup dekat dengan x memiliki bola lingkungan yang lebih kecil dan termuat dalam bola semula, sehingga osilasinya juga kurang dari ε; argumen ini sejalan dengan penggunaan himpunan terbuka dalam topologi metrik (Munkres, 2000, §18 dan §20; Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk f:A→ℝ, dengan A bagian dari ruang metrik X, dan ε lebih dari 0, definisikan Uε={x∈A: ω(f,x) kurang dari ε}. Keterbukaan Uε dimaksudkan dalam topologi relatif pada A.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil x∈Uε dan pilih η sehingga ω(f,x) kurang dari η dan η kurang dari ε. (2) Dari definisi infimum, pilih r lebih dari 0 dengan Ω(f,x,r) kurang dari η. (3) Jika y∈A dan d(y,x) kurang dari r/2, bola B(y,r/2)∩A termuat dalam B(x,r)∩A, sehingga ω(f,y) kurang dari atau sama dengan Ω(f,x,r), maka y∈Uε.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk f(x)=x pada A=ℝ, setiap bola memiliki rentang nilai dengan supremum 2r, sehingga ω(f,x)=0 untuk semua x dan U₁=ℝ, yang terbuka. Latihan: untuk f(x)=0 jika x kurang dari 0 dan f(x)=1 jika x lebih dari atau sama dengan 0, tentukan U₁ pada ℝ.</p>

  <h4>Batas Cakupan</h4>
  <p>Buku 01 membahas metrik dasar; Buku 02 membahas himpunan terbuka dan tertutup; Buku 04 membahas kelengkapan; Buku 09 membahas topologi umum; Calculus Buku 39 membahas garis bilangan real.</p>

  <h4>Keterkaitan</h4>
  <p>Keterbukaan himpunan tingkat osilasi menjadi bahan untuk menyatakan himpunan titik kontinuitas sebagai irisan terhitung pada subbab E.</p>

  <h4>Kesalahan umum</h4>
  <p>Keterbukaan Uε adalah keterbukaan relatif terhadap domain A, bukan selalu keterbukaan dalam seluruh ruang X.</p>
  </details>

  <details>
  <summary><h3>E. Bentuk himpunan titik kontinuitas sebagai irisan terhitung himpunan terbuka</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menyatakan himpunan titik kontinuitas sebagai irisan terhitung himpunan tingkat osilasi yang terbuka.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa dapat menurunkan representasi Gδ untuk himpunan titik kontinuitas dari kriteria osilasi dan keterbukaan himpunan tingkat.</p>

  <h4>Poin bahasan</h4>
  <p>Berdasarkan kriteria osilasi, titik kontinuitas tepat merupakan titik dengan osilasi nol, yang setara dengan memiliki osilasi kurang dari 1/n untuk setiap bilangan bulat positif n. Karena setiap himpunan tingkat tersebut terbuka relatif pada domain, himpunan titik kontinuitas merupakan irisan terhitung himpunan terbuka, sebagaimana konsep himpunan terbuka dalam topologi (Munkres, 2000, §18 dan §20; Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk f:A→ℝ, himpunan titik kontinuitasnya adalah C(f)={x∈A: f kontinu di x}. Dengan ω(f,x) sebagai osilasi, berlaku C(f)=irisan untuk n=1 sampai tak hingga dari Uₙ, dengan Uₙ={x∈A: ω(f,x) kurang dari 1/n}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Kriteria kontinuitas memberi C(f)={x∈A: ω(f,x)=0}. (2) Karena ω(f,x) tidak negatif, ω(f,x)=0 jika dan hanya jika ω(f,x) kurang dari 1/n untuk setiap bilangan bulat positif n. (3) Maka C(f)=irisan_{n=1}^{∞} Uₙ, dan setiap Uₙ terbuka relatif pada A.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk fungsi Dirichlet pada [0,1], ω(D,x)=1 di setiap titik, sehingga Uₙ kosong untuk setiap n≥1 dan C(D)=irisan_{n=1}^{∞}Uₙ=kosong. Latihan: nyatakan himpunan titik kontinuitas fungsi Thomae pada [0,1] sebagai himpunan bilangan dalam domainnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Buku 01 membahas metrik dasar; Buku 02 membahas himpunan terbuka dan tertutup; Buku 04 membahas kelengkapan; Buku 09 membahas topologi umum; Calculus Buku 39 membahas garis bilangan real.</p>

  <h4>Keterkaitan</h4>
  <p>Representasi ini menghubungkan kontinuitas fungsi dengan konstruksi himpunan terbuka dan memberi konteks bagi pembahasan ruang Baire pada materi lanjutan.</p>

  <h4>Kesalahan umum</h4>
  <p>Irisan terhitung himpunan terbuka tidak selalu terbuka, sehingga representasi ini tidak membenarkan kesimpulan bahwa himpunan titik kontinuitas pasti terbuka.</p>
  </details>

</details>

<details>
<summary><h2>Bab 20: Strategi Pembuktian dan Peta Keterkaitan Cabang</h2></summary>

<p><strong>Catatan:</strong> Bab ini membandingkan strategi pembuktian kontinuitas, limit, dan kontinuitas seragam serta menempatkan konsep-konsep tersebut dalam peta keterkaitan buku. Pembahasan berakhir pada batas menuju kelengkapan, kalkulus, dan topologi umum.</p>

  <details>
  <summary><h3>A. Peta keputusan memilih bukti ε-δ, sekuensial, atau prapeta terbuka</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa kapan bukti berbasis ε-δ, barisan, atau prapeta terbuka paling sesuai untuk membuktikan kontinuitas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memilih dan menerapkan kriteria kontinuitas yang sesuai dengan data fungsi dan ruang metrik yang diberikan.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk fungsi antara ruang metrik, kontinuitas di titik dapat diuji dengan ε-δ atau dengan kekekalan limit barisan, sedangkan kontinuitas pada seluruh domain dapat diuji melalui prapeta himpunan terbuka. Kriteria-kriteria ini dibahas dalam kajian kontinuitas dan topologi metrik (Munkres, 2000; Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan f:(X,d)→(Y,ρ) dan a∈X; f kontinu di a jika untuk setiap ε lebih dari 0 terdapat δ lebih dari 0 sehingga d(x,a) kurang dari δ mengakibatkan ρ(f(x),f(a)) kurang dari ε.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pilih kriteria sesuai sasaran: titik, barisan, atau seluruh domain. (2) Untuk ε-δ, tetapkan ε lebih dari 0 dan cari δ lebih dari 0. (3) Untuk uji sekuensial, buktikan bahwa xₙ→a mengakibatkan f(xₙ)→f(a).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk f(x)=3x+1 pada R, jika ε lebih dari 0 dipilih δ=ε/3, maka |x−a| kurang dari δ memberikan |f(x)−f(a)|=3|x−a| kurang dari ε. Latihan: tentukan pilihan δ yang menjamin kontinuitas f(x)=2x−5 di a=4 untuk ε=0,2.</p>

  <h4>Batas Cakupan</h4>
  <p>Buku 01 membahas metrik dasar, Buku 02 membahas himpunan terbuka dan tertutup, Buku 04 membahas kelengkapan, Buku 09 membahas topologi umum, dan Calculus Buku 39 membahas garis bilangan real.</p>

  <h4>Keterkaitan</h4>
  <p>Kriteria sekuensial menghubungkan kontinuitas pada Bab 21 Munkres dengan studi barisan dan limit pada bab-bab sebelumnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan uji sekuensial tanpa memastikan bahwa barisan yang dipakai konvergen ke titik dalam domain dapat menghasilkan kesimpulan yang tidak sah.</p>
  </details>

  <details>
  <summary><h3>B. Pola umum menyangkal kontinuitas seragam dan limit fungsi</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa strategi kontradiksi berbasis pasangan titik dan barisan untuk menguji kontinuitas seragam serta konvergensi fungsi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menyusun saksi berupa pasangan titik atau barisan untuk membuktikan kegagalan kontinuitas seragam maupun konvergensi seragam.</p>

  <h4>Poin bahasan</h4>
  <p>Negasi kontinuitas seragam menuntut satu ε positif yang tetap berlaku untuk setiap δ positif, sementara jarak pasangan titik dibuat kurang dari δ tetapi jarak citranya tidak kurang dari ε. Perbedaan konvergensi titik demi titik dan konvergensi seragam berkaitan dengan teorema limit seragam pada topologi metrik (Munkres, 2000; Ó Searcóid, 2006).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>F:X→Y tidak kontinu seragam jika terdapat ε₀ lebih dari 0 sehingga untuk setiap δ lebih dari 0 terdapat x,y∈X dengan d(x,y) kurang dari δ dan ρ(F(x),F(y))≥ε₀; fₙ→f seragam jika untuk setiap ε lebih dari 0 terdapat N sehingga n≥N mengakibatkan ρ(fₙ(x),f(x)) kurang dari ε untuk semua x∈X.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tetapkan ε₀ lebih dari 0. (2) Untuk δₙ=1/n, pilih xₙ,yₙ dengan d(xₙ,yₙ) kurang dari 1/n. (3) Tunjukkan bahwa ρ(F(xₙ),F(yₙ))≥ε₀ untuk setiap n.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada X=[0,1], fungsi fₙ(x)=x/n memenuhi supₓ∈X |fₙ(x)−0|=1/n, sehingga fₙ konvergen seragam ke fungsi nol. Latihan: hitung supₓ∈[0,1] |x²/(n+1)−0| dan tentukan apakah barisan fungsi tersebut konvergen seragam.</p>

  <h4>Batas Cakupan</h4>
  <p>Buku 01 membahas metrik dasar, Buku 02 membahas himpunan terbuka dan tertutup, Buku 04 membahas kelengkapan, Buku 09 membahas topologi umum, dan Calculus Buku 39 membahas garis bilangan real.</p>

  <h4>Keterkaitan</h4>
  <p>Pola pasangan titik melengkapi kriteria kontinuitas seragam, sedangkan supremum galat menghubungkan subbab ini dengan teorema limit seragam.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuktikan bahwa setiap titik memiliki δ yang mungkin bergantung pada titik lalu menyimpulkan kontinuitas seragam adalah kekeliruan karena δ seragam harus berlaku di seluruh domain.</p>
  </details>

  <details>
  <summary><h3>C. Kesalahan klasik: menukar δ dengan ε atau mengabaikan domain subruang</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa urutan kuantor pada definisi kontinuitas dan pengaruh domain subruang terhadap pengujian limit.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membedakan peran ε dan δ serta membatasi semua titik uji pada domain fungsi yang sebenarnya.</p>

  <h4>Poin bahasan</h4>
  <p>Dalam definisi kontinuitas, ε ditetapkan terlebih dahulu dan δ dipilih sesudahnya, sehingga δ boleh bergantung pada ε dan titik yang ditinjau. Jika domain berupa subruang, lingkungan dan barisan uji harus diambil relatif terhadap subruang tersebut (Munkres, 2000; Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk A⊆X, metrik subruang pada A adalah d_A(x,y)=d(x,y) untuk x,y∈A; kontinuitas f:A→Y di a∈A menggunakan syarat d_A(x,a) kurang dari δ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tetapkan ε lebih dari 0. (2) Pilih δ lebih dari 0 setelah ε diketahui. (3) Periksa implikasi hanya untuk x∈A yang memenuhi d_A(x,a) kurang dari δ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ambil A=(0,1) dengan metrik biasa dan f(x)=1/x. Fungsi ini kontinu di setiap a∈A karena untuk |x−a| kurang dari a/2 berlaku |1/x−1/a|=|x−a|/(|x|a)≤2|x−a|/a², sehingga δ=min(a/2, εa²/2) memadai. Latihan: cari δ untuk ε=0,1 pada a=1/2 dengan batas tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Buku 01 membahas metrik dasar, Buku 02 membahas himpunan terbuka dan tertutup, Buku 04 membahas kelengkapan, Buku 09 membahas topologi umum, dan Calculus Buku 39 membahas garis bilangan real.</p>

  <h4>Keterkaitan</h4>
  <p>Metrik subruang menjadi penghubung langsung antara kontinuitas relatif dan pembahasan topologi subruang.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap 0 sebagai titik domain bagi f(x)=1/x pada (0,1) lalu menuntut kontinuitas di 0 mengabaikan bahwa 0 bukan anggota domain.</p>
  </details>

  <details>
  <summary><h3>D. Batas cakupan menuju Buku 04 (kelengkapan) dan Calculus Buku 39</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa perbedaan antara persoalan limit dan kontinuitas dengan persoalan kelengkapan ruang metrik serta limit real dalam kalkulus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengenali kapan argumen memerlukan kelengkapan dan kapan persoalan lebih tepat diteruskan ke analisis pada garis real.</p>

  <h4>Poin bahasan</h4>
  <p>Suatu ruang metrik lengkap jika setiap barisan Cauchy di dalamnya konvergen ke titik ruang itu, sifat yang tidak mengikuti hanya dari kontinuitas. Teori ruang metrik lengkap dibahas tersendiri, sedangkan kajian limit fungsi pada garis real beririsan dengan analisis real (Munkres, 2000; Carothers, 2000).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Barisan (xₙ) di (X,d) adalah Cauchy jika untuk setiap ε lebih dari 0 terdapat N sehingga m,n≥N mengakibatkan d(xₘ,xₙ) kurang dari ε; ruang X lengkap jika setiap barisan Cauchy di X konvergen di X.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Periksa apakah barisan yang digunakan Cauchy. (2) Tentukan apakah ruangnya lengkap. (3) Jika lengkap, simpulkan konvergensi ke suatu titik ruang; jika tidak, jangan mengasumsikan titik limit berada di ruang itu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Barisan rasional xₙ=⌊10ⁿ√2⌋/10ⁿ adalah Cauchy dalam Q karena |xₙ−√2| kurang dari 10⁻ⁿ, tetapi tidak konvergen di Q: jika limitnya q∈Q, konvergensi dalam R memaksakan q=√2, yang irasional. Latihan: gunakan xₙ=⌊10ⁿ√3⌋/10ⁿ untuk memeriksa apakah barisan tersebut Cauchy dalam Q dan konvergen di Q.</p>

  <h4>Batas Cakupan</h4>
  <p>Buku 01 membahas metrik dasar, Buku 02 membahas himpunan terbuka dan tertutup, Buku 04 membahas kelengkapan, Buku 09 membahas topologi umum, dan Calculus Buku 39 membahas garis bilangan real.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh barisan Cauchy di Q memotivasi kajian kelengkapan pada Buku 04, sedangkan limit realnya menjadi penghubung ke Calculus Buku 39.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa setiap barisan Cauchy di Q konvergen di Q mencampuradukkan kelengkapan Q dengan kelengkapan R.</p>
  </details>

  <details>
  <summary><h3>E. Sintesis kontinuitas, barisan, isometri, dan homeomorfisme metrik</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa bagaimana sifat isometri menghubungkan jarak, kontinuitas, dan kesetaraan topologis dua ruang metrik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menurunkan kontinuitas dan homeomorfisme dari pelestarian jarak oleh suatu pemetaan bijektif.</p>

  <h4>Poin bahasan</h4>
  <p>Isometri mempertahankan jarak, sehingga kontinu dan membawa barisan konvergen ke barisan dengan limit citra yang sesuai. Isometri bijektif memiliki invers kontinu dan karenanya merupakan homeomorfisme (Munkres, 2000; Ó Searcóid, 2006).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemetaan f:(X,d)→(Y,ρ) adalah isometri jika ρ(f(x),f(y))=d(x,y) untuk semua x,y∈X; homeomorfisme adalah bijeksi kontinu yang inversnya juga kontinu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Dari identitas jarak, ρ(f(x),f(a))=d(x,a). (2) Untuk ε lebih dari 0, ambil δ=ε. (3) Jika f bijektif, identitas jarak juga berlaku bagi f⁻¹.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pemetaan f:R→R yang didefinisikan oleh f(x)=x+3 memenuhi |f(x)−f(y)|=|x−y| dan bijektif dengan invers f⁻¹(y)=y−3; maka f adalah isometri dan homeomorfisme. Latihan: buktikan atau sangkal bahwa g(x)=−2x pada R adalah isometri.</p>

  <h4>Batas Cakupan</h4>
  <p>Buku 01 membahas metrik dasar, Buku 02 membahas himpunan terbuka dan tertutup, Buku 04 membahas kelengkapan, Buku 09 membahas topologi umum, dan Calculus Buku 39 membahas garis bilangan real.</p>

  <h4>Keterkaitan</h4>
  <p>Isometri menyatukan pembahasan kontinuitas pada ruang metrik dengan gagasan kesetaraan ruang melalui homeomorfisme.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa setiap pemetaan kontinu adalah isometri mengabaikan bahwa kontinuitas tidak mengharuskan jarak antarcitra sama dengan jarak asal.</p>
  </details>

  <details>
  <summary><h3>F. Ringkasan hubungan prapeta terbuka ke ruang topologi umum (Buku 09)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa bagaimana kriteria kontinuitas melalui prapeta terbuka beralih dari ruang metrik ke ruang topologi umum.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menyatakan kontinuitas tanpa memakai jarak ketika domain dan kodomain hanya dibekali topologi.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk ruang topologi, pemetaan kontinu tepat ketika prapeta setiap himpunan terbuka di kodomain terbuka di domain. Rumusan ini memperluas kriteria kontinuitas ruang metrik dan menjadi dasar pembahasan fungsi kontinu dalam topologi umum (Munkres, 2000; Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika X dan Y ruang topologi, f:X→Y kontinu jika untuk setiap himpunan terbuka V⊆Y, prapetanya f⁻¹(V)={x∈X:f(x)∈V} terbuka di X.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil himpunan terbuka V di Y. (2) Bentuk f⁻¹(V). (3) Buktikan f⁻¹(V) terbuka di X untuk setiap V tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk identitas id:R→R dengan topologi biasa, id⁻¹((2,5))=(2,5), yang terbuka di R; kriteria yang sama berlaku bagi setiap himpunan terbuka di R, sehingga id kontinu. Latihan: tentukan prapeta interval (−1,2) oleh f(x)=2x+1 pada R dan periksa keterbukaannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Buku 01 membahas metrik dasar, Buku 02 membahas himpunan terbuka dan tertutup, Buku 04 membahas kelengkapan, Buku 09 membahas topologi umum, dan Calculus Buku 39 membahas garis bilangan real.</p>

  <h4>Keterkaitan</h4>
  <p>Kriteria prapeta terbuka membawa kontinuitas metrik ke Buku 09 tanpa mensyaratkan adanya fungsi jarak.</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji hanya prapeta satu himpunan terbuka tertentu tidak cukup untuk membuktikan kontinuitas karena definisi mensyaratkan semua himpunan terbuka di kodomain.</p>
  </details>

</details>
