<h1>Ruang Metrik Lengkap dan Penyempurnaan</h1>

<h2>Daftar Bab Buku 04</h2>

<p><strong>Batas Cakupan:</strong> kelengkapan abstrak dalam ruang metrik — barisan Cauchy, ruang lengkap, pewarisan pada subruang tertutup dan ruang produk, Teorema Irisan Cantor, ruang fungsi dan barisan lengkap, ruang Banach, Teorema Kategori Baire, keterbatasan total, ekstensi fungsi kontinu seragam, konstruksi serta ketunggalan penyempurnaan ruang metrik, dan ruang G_δ. Aksioma kelengkapan dan konstruksi bilangan real menjadi milik cabang Calculus Buku 39, serta teorema titik tetap pemetaan kontraktif menjadi milik Buku 20.</p>

<p><strong>Sumber Utama:</strong></p>
<ul>
  <li>Carothers, N. L. (2000). <em>Real Analysis</em>. Cambridge University Press. ISBN 0-521-49756-6.</li>
  <li>Copson, E. T. (1968). <em>Metric Spaces</em>. Cambridge University Press. ISBN 0-521-04722-6.</li>
  <li>Munkres, J. R. (2000). <em>Topology</em> (2nd ed.). Prentice Hall. ISBN 0-13-181629-2.</li>
  <li>Ó Searcóid, M. (2006). <em>Metric Spaces</em>. Springer London. ISBN 1-84628-369-8.</li>
  <li>Sutherland, W. A. (2009). <em>Introduction to Metric and Topological Spaces</em> (2nd ed.). Oxford University Press. ISBN 978-0-19-956308-1.</li>
</ul>

<details>
<summary><h2>Bab 1: Barisan Cauchy dan Intuisi Kelengkapan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas definisi barisan Cauchy, sifat-sifat dasarnya, dan perbedaan antara menjadi Cauchy dan memiliki limit di dalam ruang. Contoh di Q dan (0, 1) menunjukkan mengapa kelengkapan ruang metrik penting.</p>

  <details>
  <summary><h3>A. Definisi barisan Cauchy dalam ruang metrik (X, d)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa definisi Cauchy melalui jarak antara dua suku yang indeksnya cukup besar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menguji apakah barisan yang diberikan memenuhi kriteria Cauchy pada metrik yang ditentukan.</p>

  <h4>Poin bahasan</h4>
  <p>Syarat Cauchy mengendalikan jarak antara pasangan suku, bukan jarak suku terhadap titik limit yang telah diketahui. Pembahasan barisan dan kelengkapan ruang metrik terkait dengan kerangka ruang metrik pada Munkres (2000, §43) dan Sutherland (2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Barisan (x_n) di (X, d) disebut Cauchy jika untuk setiap ε lebih dari 0 terdapat N di bilangan asli sehingga untuk semua m, n ≥ N berlaku d(x_m, x_n) kurang dari ε.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil ε lebih dari 0. (2) Tentukan N sehingga m, n ≥ N mengakibatkan d(x_m, x_n) kurang dari ε. (3) Periksa bahwa N memenuhi syarat untuk setiap ε lebih dari 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam R dengan metrik biasa, x_n = 1/n adalah Cauchy: untuk m, n ≥ N berlaku |1/m − 1/n| ≤ 2/N, sehingga untuk setiap ε lebih dari 0 dapat dipilih N dengan 2/N kurang dari ε. Latihan: Tunjukkan bahwa x_n = 4 + 1/n adalah Cauchy di R.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membatasi pembahasan pada definisi Cauchy; Buku 01 membahas metrik dasar, Buku 02 topologi terbuka dan tertutup, Buku 03 kontinuitas dan barisan, Buku 20 titik tetap kontraktif, sedangkan Calculus Buku 39 membahas konstruksi real.</p>

  <h4>Keterkaitan</h4>
  <p>Definisi ini menjadi dasar untuk memahami kelengkapan pada bab berikutnya dan membedakan sifat barisan dari sifat ruang tempat barisan berada.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah hanya memeriksa jarak x_n terhadap x_(n+1), padahal definisi menuntut kendali atas d(x_m, x_n) untuk semua m dan n yang cukup besar.</p>
  </details>

  <details>
  <summary><h3>B. Setiap barisan konvergen selalu merupakan barisan Cauchy</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membuktikan bahwa konvergensi suatu barisan di ruang metrik mengakibatkan sifat Cauchy.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menurunkan syarat Cauchy dari definisi konvergensi menggunakan ketaksamaan segitiga.</p>

  <h4>Poin bahasan</h4>
  <p>Jika x_n menuju x, maka dua suku dengan indeks besar masing-masing berjarak kecil dari x, sehingga jarak di antara keduanya juga kecil. Implikasi ini merupakan sifat dasar barisan dalam pembahasan ruang metrik (Munkres, 2000, §21; Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Barisan (x_n) konvergen ke x di (X, d) jika untuk setiap ε lebih dari 0 terdapat N sehingga n ≥ N mengakibatkan d(x_n, x) kurang dari ε.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Untuk ε lebih dari 0, pilih N sehingga n ≥ N mengakibatkan d(x_n, x) kurang dari ε/2. (2) Jika m, n ≥ N, maka d(x_m, x_n) ≤ d(x_m, x) + d(x, x_n). (3) Akibatnya d(x_m, x_n) kurang dari ε.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di R, x_n = 3 + 1/n menuju 3. Untuk ε lebih dari 0, jika n ≥ N dan N dipilih sehingga 1/N kurang dari ε/2, maka untuk m, n ≥ N berlaku |x_m − x_n| ≤ 1/m + 1/n ≤ 2/N kurang dari ε; jadi barisan itu Cauchy. Latihan: Buktikan bahwa x_n = 5 − 2/n merupakan barisan Cauchy di R.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membuktikan satu arah implikasi; Buku 01 membahas metrik dasar, Buku 02 topologi terbuka dan tertutup, Buku 03 kontinuitas dan barisan, Buku 20 titik tetap kontraktif, sedangkan Calculus Buku 39 membahas konstruksi real.</p>

  <h4>Keterkaitan</h4>
  <p>Hasil ini menjadi pembanding bagi kelengkapan, yang menyatakan bahwa setiap barisan Cauchy di ruang tertentu juga memiliki limit di ruang itu.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah menganggap bahwa implikasi ini dapat dibalik di setiap ruang metrik, padahal barisan Cauchy belum tentu konvergen di ruang yang tidak lengkap.</p>
  </details>

  <details>
  <summary><h3>C. Keterbatasan setiap barisan Cauchy dalam sembarang ruang metrik</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menunjukkan bahwa semua suku suatu barisan Cauchy berada dalam suatu bola beradius hingga.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan keterbatasan barisan Cauchy dengan mengendalikan ekor barisan dan memeriksa sejumlah suku awal.</p>

  <h4>Poin bahasan</h4>
  <p>Pilih ambang Cauchy ε = 1 untuk memperoleh kendali seragam pada semua suku setelah indeks tertentu. Gabungan ekor yang berjarak kurang dari 1 dari satu suku tetap dan sejumlah suku awal yang berhingga menghasilkan himpunan terbatas (Carothers, 2000; Ó Searcóid, 2006).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan A di (X, d) terbatas jika terdapat p di X dan R lebih dari 0 sehingga d(a, p) ≤ R untuk setiap a di A.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pilih N sehingga m, n ≥ N mengakibatkan d(x_m, x_n) kurang dari 1. (2) Ambil p = x_N; untuk n ≥ N berlaku d(x_n, p) kurang dari 1. (3) Tetapkan R = 1 + maksimum d(x_n, p) untuk 1 ≤ n kurang dari N; jika tidak ada suku awal, ambil R = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Barisan x_n = (−1)^n di R terbatas: semua sukunya berada di antara −1 dan 1, sehingga d(x_n, 0) ≤ 1. Latihan: Tentukan satu batas atas R yang memenuhi definisi keterbatasan untuk barisan x_n = 2n/(n + 1) di R.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya menyimpulkan keterbatasan barisan Cauchy; Buku 01 membahas metrik dasar, Buku 02 topologi terbuka dan tertutup, Buku 03 kontinuitas dan barisan, Buku 20 titik tetap kontraktif, sedangkan Calculus Buku 39 membahas konstruksi real.</p>

  <h4>Keterkaitan</h4>
  <p>Keterbatasan merupakan salah satu sifat yang dapat dibandingkan dengan kriteria kekompakan, tetapi tidak dengan sendirinya menjamin konvergensi di ruang metrik sembarang.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah menyimpulkan bahwa barisan Cauchy konvergen hanya karena terbatas, padahal keterbatasan tidak menjamin adanya limit.</p>
  </details>

  <details>
  <summary><h3>D. Subbarisan konvergen dari barisan Cauchy menarik seluruh barisan</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa bahwa limit subbarisan Cauchy juga menjadi limit seluruh barisan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan konvergensi seluruh barisan dengan menggabungkan syarat Cauchy dan konvergensi suatu subbarisan.</p>

  <h4>Poin bahasan</h4>
  <p>Pilih suku subbarisan yang indeksnya cukup besar agar dekat dengan limit, lalu gunakan sifat Cauchy untuk membandingkan suku barisan mana pun pada ekornya dengan suku tersebut. Argumen ini menjelaskan peran barisan Cauchy dalam karakterisasi kelengkapan (Munkres, 2000, §43; Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbarisan (x_(n_k)) dari (x_n) memiliki indeks n_1 kurang dari n_2 kurang dari n_3 dan seterusnya; jika (x_n) Cauchy dan x_(n_k) konvergen ke x di X, maka x_n konvergen ke x.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Untuk ε lebih dari 0, pilih N sehingga m, n ≥ N mengakibatkan d(x_m, x_n) kurang dari ε/2. (2) Pilih k sehingga n_k ≥ N dan d(x_(n_k), x) kurang dari ε/2. (3) Untuk n ≥ N, d(x_n, x) ≤ d(x_n, x_(n_k)) + d(x_(n_k), x) kurang dari ε.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ambil x_n = 2 + 1/n di R dan subbarisan x_(n_k) dengan n_k = 2k. Subbarisan itu menuju 2; seluruh barisan juga menuju 2 karena |x_n − 2| = 1/n. Latihan: Untuk x_n = 7 + 1/n dan n_k = 3k, tentukan limit subbarisan dan simpulkan limit seluruh barisan.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pengaruh subbarisan konvergen pada barisan Cauchy; Buku 01 membahas metrik dasar, Buku 02 topologi terbuka dan tertutup, Buku 03 kontinuitas dan barisan, Buku 20 titik tetap kontraktif, sedangkan Calculus Buku 39 membahas konstruksi real.</p>

  <h4>Keterkaitan</h4>
  <p>Kriteria ini menghubungkan perilaku subbarisan dengan kelengkapan dan berguna ketika suatu subbarisan lebih mudah dianalisis daripada barisan asal.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah menyimpulkan seluruh barisan konvergen hanya dari adanya subbarisan konvergen tanpa memastikan bahwa barisan asal bersifat Cauchy.</p>
  </details>

  <details>
  <summary><h3>E. Contoh barisan Cauchy yang gagal konvergen di Q dan (0, 1)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memberikan contoh bahwa barisan Cauchy dapat gagal memiliki limit di dalam ruang tempat suku-sukunya berada.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengidentifikasi barisan Cauchy yang limitnya berada di luar Q atau di luar interval terbuka (0, 1).</p>

  <h4>Poin bahasan</h4>
  <p>Di Q, pemotongan desimal dari √2 membentuk barisan rasional Cauchy yang tidak mempunyai limit rasional. Di (0, 1), barisan 1/(n + 1) Cauchy tetapi limitnya 0 yang tidak termasuk ruang; contoh-contoh ini menunjukkan ketidaklengkapan (Munkres, 2000, §43; Ó Searcóid, 2006).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ruang metrik disebut lengkap jika setiap barisan Cauchy di dalamnya konvergen ke suatu titik yang juga berada di ruang tersebut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Untuk setiap n, ambil q_n sebagai pemotongan desimal √2 hingga n angka di belakang koma. (2) Karena q_n menuju √2 di R, untuk setiap ε lebih dari 0 terdapat N sehingga m, n ≥ N mengakibatkan |q_m − q_n| kurang dari ε. (3) Di (0, 1), x_n = 1/(n + 1) menuju 0 di R, tetapi 0 bukan anggota (0, 1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Barisan q_1 = 1,4; q_2 = 1,41; q_3 = 1,414; dan seterusnya terdiri atas bilangan rasional, bersifat Cauchy, dan tidak konvergen di Q karena limitnya di R adalah √2 yang irasional. Barisan 1/2, 1/3, 1/4, dan seterusnya bersifat Cauchy di (0, 1), tetapi tidak konvergen di ruang itu karena limitnya 0. Latihan: Tunjukkan bahwa y_n = 1 − 1/(n + 1) Cauchy di (0, 1), lalu tentukan apakah barisan itu konvergen di ruang tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menggunakan contoh untuk membedakan sifat Cauchy dari kelengkapan; Buku 01 membahas metrik dasar, Buku 02 topologi terbuka dan tertutup, Buku 03 kontinuitas dan barisan, Buku 20 titik tetap kontraktif, sedangkan Calculus Buku 39 membahas konstruksi real.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh-contoh ini memotivasi penyempurnaan ruang metrik dengan menambahkan limit yang belum terdapat dalam ruang asal.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah menyebut barisan tersebut tidak konvergen di ruang mana pun, padahal barisan q_n konvergen di R dan 1/(n + 1) juga konvergen di R.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Ruang Metrik Lengkap dan Contoh Dasar</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas kelengkapan melalui barisan Cauchy dan menguji sifat tersebut pada beberapa ruang metrik dasar. Perbandingan metrik Lipschitz dan metrik yang hanya ekuivalen topologis menunjukkan bahwa kelengkapan bergantung pada metrik, bukan semata-mata pada topologi.</p>

  <details>
  <summary><h3>A. Definisi formal ruang metrik lengkap (complete metric space)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menetapkan definisi kelengkapan dengan menggunakan konvergensi barisan Cauchy di dalam ruang yang sama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memeriksa apakah suatu ruang metrik lengkap dengan menguji lokasi limit setiap barisan Cauchy.</p>

  <h4>Poin bahasan</h4>
  <p>Barisan (xₙ) di ruang metrik (X,d) disebut Cauchy apabila untuk setiap ε lebih dari 0 terdapat N sehingga d(xₘ,xₙ) kurang dari ε ketika m,n ≥ N. Ruang metrik lengkap jika setiap barisan Cauchy di dalamnya konvergen ke suatu titik X (Munkres, 2000, §43; Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>(X,d) lengkap jika untuk setiap barisan (xₙ) di X, kondisi: untuk setiap ε lebih dari 0 terdapat N sehingga m,n ≥ N mengakibatkan d(xₘ,xₙ) kurang dari ε, menjamin terdapat x ∈ X dengan d(xₙ,x) menuju 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil barisan (xₙ) di X dan ε lebih dari 0. (2) Periksa apakah terdapat N sehingga m,n ≥ N mengakibatkan d(xₘ,xₙ) kurang dari ε. (3) Jika barisan itu Cauchy, cari x ∈ X sehingga d(xₙ,x) menuju 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam R dengan metrik biasa, xₙ = 2 + 1/n adalah Cauchy dan konvergen ke 2 ∈ R, sehingga contoh barisan ini memiliki limit di ruangnya. Latihan: untuk barisan xₙ = 5 − 1/n di R, tentukan limitnya dan nyatakan apakah barisan tersebut Cauchy.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membatasi pembahasan pada definisi kelengkapan, bukan metrik dasar Buku 01, teori terbuka dan tertutup Buku 02, kontinuitas dan barisan Buku 03, titik tetap kontraktif Buku 20, atau konstruksi real Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Definisi ini menjadi landasan bagi pembuktian kelengkapan ruang Euclid dan bagi teorema titik tetap pada Buku 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menganggap barisan Cauchy otomatis konvergen di X tanpa memastikan bahwa limitnya termasuk X.</p>
  </details>

  <details>
  <summary><h3>B. Kelengkapan R, R^k (metrik l_1, l_2, l_∞), dan ruang metrik diskrit</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa kelengkapan bilangan real, ruang berdimensi hingga dengan beberapa norma, dan ruang bermetrik diskrit.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menguji kelengkapan ruang-ruang tersebut dengan mereduksi kondisi Cauchy ke koordinat atau ke perilaku jarak diskrit.</p>

  <h4>Poin bahasan</h4>
  <p>Kelengkapan R mengakibatkan setiap barisan Cauchy di R^k konvergen koordinat demi koordinat, sehingga metrik yang berasal dari norma l₁, l₂, dan l∞ menghasilkan ruang lengkap. Dalam metrik diskrit, barisan Cauchy harus akhirnya konstan, sehingga konvergen di ruangnya (Munkres, 2000, §20 dan §43; Ó Searcóid, 2006).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk x,y ∈ R^k, d₁(x,y) = Σᵢ₌₁ᵏ |xᵢ − yᵢ|, d₂(x,y) = (Σᵢ₌₁ᵏ |xᵢ − yᵢ|²)^(1/2), dan d∞(x,y) = maxᵢ |xᵢ − yᵢ|; metrik diskrit δ(x,y) bernilai 0 jika x = y dan 1 jika x ≠ y.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Jika (xₙ) Cauchy dalam d∞, setiap koordinat (xₙᵢ) Cauchy di R. (2) Ambil limit koordinat xᵢ ∈ R dan bentuk x = (x₁,…,xₖ). (3) Untuk setiap ε lebih dari 0, barisan akhirnya berjarak kurang dari ε dari x dalam d₁, d₂, dan d∞.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk x = (1,2) dan y = (4,6), d₁(x,y) = 7, d₂(x,y) = 5, dan d∞(x,y) = 4. Latihan: hitung d₁, d₂, dan d∞ antara (−1,3) dan (2,−1).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membatasi pembahasan pada contoh kelengkapan, bukan metrik dasar Buku 01, teori terbuka dan tertutup Buku 02, kontinuitas dan barisan Buku 03, titik tetap kontraktif Buku 20, atau konstruksi real Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Hasil ini menjadi contoh dasar untuk memahami bagaimana kelengkapan berperilaku pada produk berhingga ruang metrik.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyamakan nilai tiga metrik pada pasangan titik, padahal ketiganya hanya mengukur jarak dengan rumus yang berbeda.</p>
  </details>

  <details>
  <summary><h3>C. Ketaklengkapan Q, himpunan irasional, dan interval terbuka (0, 1)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menunjukkan ketaklengkapan beberapa subruang R dengan membangun barisan Cauchy yang limitnya berada di luar subruang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan ketaklengkapan subruang dengan menentukan limit barisan Cauchy di ruang induk dan memeriksa keanggotaan limit tersebut.</p>

  <h4>Poin bahasan</h4>
  <p>Subruang Q tidak lengkap karena barisan rasional yang mendekati √2 merupakan barisan Cauchy dengan limit irasional. Himpunan irasional juga tidak lengkap, dan (0,1) tidak lengkap, sebab masing-masing memiliki barisan Cauchy yang limitnya di R berada di luar subruang terkait (Munkres, 2000, §16, §17, dan §43; Carothers, 2000).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk A ⊆ R dengan metrik biasa, kelengkapan berarti setiap barisan Cauchy dalam A memiliki limit yang termasuk A; metrik subruang adalah d_A(x,y) = |x − y| untuk x,y ∈ A.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil qₙ = ⌊10ⁿ√2⌋/10ⁿ ∈ Q. (2) Karena qₙ menuju √2 di R, (qₙ) Cauchy. (3) Karena √2 ∉ Q, barisan itu tidak konvergen di Q.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Barisan qₙ tersebut membuktikan Q tidak lengkap; √2 bukan anggota Q. Latihan: gunakan rₙ = ⌊10ⁿπ⌋/10ⁿ untuk menguji kelengkapan himpunan irasional dengan metrik biasa.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membatasi pembahasan pada contoh ketaklengkapan, bukan metrik dasar Buku 01, teori terbuka dan tertutup Buku 02, kontinuitas dan barisan Buku 03, titik tetap kontraktif Buku 20, atau konstruksi real Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh-contoh ini menghubungkan kelengkapan dengan teori subruang dan penutupan di R yang dibahas pada Buku 02.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyimpulkan bahwa barisan Cauchy di subruang tidak memiliki limit sama sekali, padahal limitnya dapat ada di R tetapi tidak berada di subruang.</p>
  </details>

  <details>
  <summary><h3>D. Ekuivalensi Lipschitz menjaga sifat kelengkapan ruang metrik</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membuktikan bahwa dua metrik yang saling mengendalikan secara Lipschitz menghasilkan status kelengkapan yang sama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menggunakan pertidaksamaan dua arah untuk memindahkan sifat Cauchy dan konvergensi antara dua metrik.</p>

  <h4>Poin bahasan</h4>
  <p>Jika terdapat konstanta positif a dan b sehingga a d₁(x,y) ≤ d₂(x,y) ≤ b d₁(x,y) untuk semua x,y, kedua metrik memiliki barisan Cauchy yang sama dan konvergensi yang sama. Karena itu, kelengkapan terhadap d₁ ekuivalen dengan kelengkapan terhadap d₂ (Munkres, 2000, §43; Ó Searcóid, 2006).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua metrik d₁ dan d₂ pada X ekuivalen Lipschitz jika terdapat a,b lebih dari 0 sehingga a d₁(x,y) ≤ d₂(x,y) ≤ b d₁(x,y) untuk semua x,y ∈ X.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Jika (xₙ) Cauchy terhadap d₁, gunakan d₂(xₘ,xₙ) ≤ b d₁(xₘ,xₙ) untuk memperoleh sifat Cauchy terhadap d₂. (2) Jika X lengkap terhadap d₁, barisan itu memiliki limit x dalam d₁. (3) Gunakan d₂(xₙ,x) ≤ b d₁(xₙ,x) untuk memperoleh konvergensi dalam d₂; arah sebaliknya mengikuti batas bawah a d₁ ≤ d₂.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada R², d∞(x,y) ≤ d₂(x,y) ≤ √2 d∞(x,y), sehingga kedua metrik ekuivalen Lipschitz dan kelengkapan terhadap d₂ mengikuti kelengkapan terhadap d∞. Latihan: tentukan konstanta a dan b yang memenuhi a d∞ ≤ d₁ ≤ b d∞ pada R³.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membatasi pembahasan pada ekuivalensi Lipschitz, bukan metrik dasar Buku 01, teori terbuka dan tertutup Buku 02, kontinuitas dan barisan Buku 03, titik tetap kontraktif Buku 20, atau konstruksi real Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Kriteria ini menjelaskan mengapa norma-norma pada R^k yang saling mengendalikan mempertahankan kelengkapan.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menganggap satu pertidaksamaan Lipschitz saja cukup untuk menyimpulkan ekuivalensi dan kelengkapan yang sama.</p>
  </details>

  <details>
  <summary><h3>E. Contoh dua metrik ekuivalen topologis dengan kelengkapan berbeda</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menunjukkan bahwa metrik yang menghasilkan topologi sama belum tentu memiliki status kelengkapan yang sama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membedakan ekuivalensi topologis dari ekuivalensi Lipschitz melalui contoh eksplisit pada R.</p>

  <h4>Poin bahasan</h4>
  <p>Ekuivalensi topologis hanya menyatakan bahwa kedua metrik menghasilkan himpunan terbuka yang sama, sedangkan kelengkapan bergantung pada barisan Cauchy masing-masing metrik. Metrik yang ditarik balik melalui homeomorfisme dapat menghasilkan topologi yang sama tetapi ruang tak lengkap (Munkres, 2000, §20 dan §43; Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada R, tetapkan f(x) = x/(1 + |x|) dan ρ(x,y) = |f(x) − f(y)|; karena f adalah homeomorfisme dari R ke (−1,1), ρ adalah metrik yang menghasilkan topologi biasa pada R.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil xₙ = n. (2) Karena f(n) = n/(1+n) menuju 1, barisan (xₙ) Cauchy dalam ρ. (3) Tidak ada x ∈ R dengan ρ(n,x) menuju 0, sebab hal itu mengharuskan f(x) = 1, padahal f(x) kurang dari 1 untuk setiap x ∈ R.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan metrik biasa, barisan bilangan asli xₙ = n bukan Cauchy karena |xₙ₊₁ − xₙ| = 1 dan jarak antarsuku tidak menuju 0; dengan ρ, barisan itu Cauchy tetapi tidak konvergen di R. Latihan: hitung ρ(0,2) dan ρ(0,−2).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membatasi pembahasan pada perbedaan kelengkapan untuk metrik ekuivalen topologis, bukan metrik dasar Buku 01, teori terbuka dan tertutup Buku 02, kontinuitas dan barisan Buku 03, titik tetap kontraktif Buku 20, atau konstruksi real Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh ini menyiapkan pembahasan tentang kelengkapan yang tidak bersifat topologis dan peran metrik dalam analisis.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyimpulkan bahwa dua metrik dengan topologi yang sama harus memiliki barisan Cauchy yang sama.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Subruang Tertutup dan Pewarisan Kelengkapan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas hubungan antara kelengkapan subruang dan sifat tertutupnya, dengan kelengkapan ruang ambien sebagai syarat penting untuk karakterisasi dua arah. Contoh pada interval satuan dan himpunan Cantor memperlihatkan perbedaan perilaku subruang rasional dan subruang tertutup.</p>

  <details>
  <summary><h3>A. Subruang lengkap dari ruang metrik selalu tertutup</h3></summary>

  <p><strong>Catatan:</strong> Diperiksa bahwa kelengkapan subruang memaksa setiap limit di ruang ambien dari barisan subruang tetap berada dalam subruang tersebut.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa dapat membuktikan ketertutupan subruang lengkap dengan menggunakan kelengkapan dan keunikan limit barisan.</p>

  <h4>Poin bahasan</h4>
  <p>Jika Y ⊆ X lengkap dengan metrik terinduksi, setiap barisan di Y yang konvergen di X adalah barisan Cauchy di Y dan memiliki limit di Y. Keunikan limit di X menyamakan kedua limit tersebut, sehingga Y tertutup di X; hubungan kelengkapan dan ketertutupan ini dibahas dalam konteks ruang metrik lengkap (Munkres, 2000, §43; Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Metrik terinduksi pada Y ⊆ X ialah dY(u,v) = dX(u,v) untuk u,v ∈ Y; Y lengkap berarti setiap barisan Cauchy di Y konvergen ke suatu anggota Y.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil yₙ ∈ Y dengan yₙ → x di X; (2) dari konvergensi, (yₙ) Cauchy di Y dan terdapat y ∈ Y dengan yₙ → y; (3) keunikan limit memberi x = y ∈ Y.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ambil X = ℝ dengan metrik biasa dan Y = [0,1]. Jika yₙ ∈ Y serta yₙ → x di ℝ, maka 0 ≤ x ≤ 1, sehingga x ∈ Y dan Y tertutup. Latihan: Untuk Y = {0} ∪ {1/n : n bilangan bulat positif} di ℝ, tentukan apakah Y tertutup dengan memeriksa limit barisan 1/n.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membatasi pembahasan pada ketertutupan subruang lengkap, bukan metrik dasar Buku 01, teori terbuka dan tertutup Buku 02, kontinuitas dan barisan Buku 03, titik tetap kontraktif Buku 20, atau konstruksi real Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Hasil ini menjadi arah pertama karakterisasi pada subbab C dan menggunakan pemahaman limit barisan dari Buku 03.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menganggap barisan Cauchy di Y otomatis konvergen di Y tanpa terlebih dahulu memakai asumsi bahwa Y lengkap.</p>
  </details>

  <details>
  <summary><h3>B. Subruang tertutup dari ruang metrik lengkap selalu lengkap</h3></summary>

  <p><strong>Catatan:</strong> Diperiksa bahwa barisan Cauchy dalam subruang tertutup memiliki limit di subruang apabila ruang ambiennya lengkap.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa dapat menunjukkan kelengkapan subruang tertutup dengan mengidentifikasi limit di ruang ambien dan menerapkan ketertutupan.</p>

  <h4>Poin bahasan</h4>
  <p>Misalkan X lengkap dan Y ⊆ X tertutup; setiap barisan Cauchy di Y juga Cauchy di X, sehingga konvergen di X. Karena semua sukunya berada di Y dan Y tertutup, limitnya berada di Y, sesuai karakterisasi kelengkapan melalui barisan Cauchy (Munkres, 2000, §43; Carothers, 2000).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Subruang Y ⊆ X tertutup jika setiap limit di X dari barisan anggota Y juga anggota Y; ruang X lengkap jika setiap barisan Cauchy di X konvergen di X.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil (yₙ) Cauchy di Y; (2) kelengkapan X memberi x ∈ X dengan yₙ → x; (3) ketertutupan Y memberi x ∈ Y, maka (yₙ) konvergen di Y.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam ℝ dengan metrik biasa, Y = [2,5] tertutup. Untuk barisan yₙ = 2 + 3/n, setiap suku berada di Y dan limitnya 2 ∈ Y; secara umum, kelengkapan ℝ dan ketertutupan Y menjamin setiap barisan Cauchy di Y konvergen di Y. Latihan: Di ℝ, tentukan limit barisan xₙ = 4 − 1/n dan periksa apakah limit tersebut berada di [3,4].</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pewarisan kelengkapan dari ruang ambien, bukan metrik dasar Buku 01, teori terbuka dan tertutup Buku 02, kontinuitas dan barisan Buku 03, titik tetap kontraktif Buku 20, atau konstruksi real Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Hasil ini melengkapi arah sebaliknya dari subbab A dan menjadi alat untuk membuktikan kelengkapan himpunan Cantor pada subbab D.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyimpulkan subruang tertutup pasti lengkap tanpa memastikan bahwa ruang ambiennya lengkap.</p>
  </details>

  <details>
  <summary><h3>C. Karakterisasi kelengkapan subruang Y ⊆ X lengkap: Y lengkap ⇔ Y tertutup</h3></summary>

  <p><strong>Catatan:</strong> Diperiksa karakterisasi dua arah dengan syarat eksplisit bahwa ruang ambien X lengkap.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa dapat menyatakan dan membuktikan ekuivalensi antara kelengkapan dan ketertutupan subruang dalam ruang metrik lengkap.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk ruang metrik lengkap X dan subruang Y ⊆ X, berlaku Y lengkap jika dan hanya jika Y tertutup: arah pertama mengikuti subbab A dan arah kedua mengikuti subbab B. Syarat kelengkapan X esensial untuk arah dari tertutup ke lengkap (Munkres, 2000, §43; Ó Searcóid, 2006).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika X lengkap dan Y ⊆ X memakai metrik terinduksi, maka Y lengkap ⇔ Y tertutup di X; simbol ⇔ menyatakan implikasi dalam kedua arah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Asumsikan Y lengkap; dari subbab A, Y tertutup di X; (2) asumsikan Y tertutup dan ambil X lengkap; dari subbab B, Y lengkap; (3) simpulkan Y lengkap ⇔ Y tertutup.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ambil X = ℝ dan Y = [0,2]. Karena ℝ lengkap dan [0,2] tertutup di ℝ, Y lengkap; sebaliknya, kelengkapan Y juga memastikan Y tertutup di ℝ. Latihan: Untuk Z = (0,1] sebagai subruang ℝ, tentukan apakah Z lengkap dan apakah Z tertutup di ℝ.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membatasi ekuivalensi pada ruang ambien lengkap, bukan metrik dasar Buku 01, teori terbuka dan tertutup Buku 02, kontinuitas dan barisan Buku 03, titik tetap kontraktif Buku 20, atau konstruksi real Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Karakterisasi ini merangkum subbab A dan B serta digunakan untuk membedakan subruang rasional dan himpunan Cantor pada subbab D.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menghilangkan asumsi X lengkap dan menganggap setiap subruang tertutup dari ruang metrik apa pun pasti lengkap.</p>
  </details>

  <details>
  <summary><h3>D. Contoh himpunan bagian [0, 1] ∩ Q dan himpunan Cantor di [0, 1]</h3></summary>

  <p><strong>Catatan:</strong> Dibandingkan ketidaklengkapan bilangan rasional dalam interval satuan dengan kelengkapan himpunan Cantor sebagai subruang tertutup.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa dapat menggunakan barisan Cauchy dan ketertutupan untuk mengklasifikasikan kelengkapan dua subruang konkret di [0,1].</p>

  <h4>Poin bahasan</h4>
  <p>Dengan metrik biasa, [0,1] ∩ Q tidak lengkap karena barisan bilangan rasional yang mendekati bilangan irasional dalam interval tersebut merupakan barisan Cauchy tanpa limit di [0,1] ∩ Q. Himpunan Cantor tertutup di [0,1], sehingga lengkap karena [0,1] lengkap; kriteria subruang tertutup ini mengikuti hasil kelengkapan ruang metrik (Munkres, 2000, §43; Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>[0,1] ∩ Q ialah himpunan bilangan rasional antara 0 dan 1, termasuk kedua ujung; himpunan Cantor C diperoleh dari [0,1] dengan membuang sepertiga tengah secara berulang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tetapkan α = √2/2 dan qₙ = ⌊10ⁿα⌋/10ⁿ untuk n bilangan bulat positif; (2) qₙ rasional dan |qₙ − α| ≤ 10⁻ⁿ, sehingga (qₙ) Cauchy; (3) limitnya α, yang irasional, maka [0,1] ∩ Q tidak lengkap, sedangkan C tertutup di [0,1] dan lengkap.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada konstruksi C, tahap pertama membuang (1/3,2/3), sehingga 1/3 ∈ C; karena C tertutup di [0,1] dan [0,1] lengkap, C lengkap. Untuk ketidaklengkapan [0,1] ∩ Q, barisan qₙ pada rumus di atas memiliki limit irasional √2/2 ∈ [0,1], bukan anggota [0,1] ∩ Q. Latihan: Tentukan dua suku pertama q₁ dan q₂ dari rumus tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya memakai contoh subruang interval dan himpunan Cantor, bukan metrik dasar Buku 01, teori terbuka dan tertutup Buku 02, kontinuitas dan barisan Buku 03, titik tetap kontraktif Buku 20, atau konstruksi real Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh ini menerapkan karakterisasi subbab C dan menghubungkan kelengkapan dengan konstruksi klasik himpunan Cantor.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menganggap [0,1] ∩ Q lengkap karena tertutup relatif terhadap [0,1], padahal himpunan itu tidak tertutup di [0,1].</p>
  </details>

  <details>
  <summary><h3>E. Pewarisan kelengkapan pada irisan tak hingga himpunan tertutup</h3></summary>

  <p><strong>Catatan:</strong> Diperiksa bahwa irisan sebarang, termasuk irisan tak hingga, himpunan tertutup tetap tertutup dan karenanya lengkap dalam ruang ambien lengkap.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa dapat membuktikan kelengkapan irisan tak hingga himpunan tertutup dengan memanfaatkan kestabilan ketertutupan terhadap irisan.</p>

  <h4>Poin bahasan</h4>
  <p>Jika X lengkap dan setiap Fᵢ tertutup di X, maka irisan ⋂ᵢ Fᵢ tertutup di X, sebab komplemennya merupakan gabungan himpunan terbuka. Karena subruang tertutup dari ruang lengkap adalah lengkap, irisan tersebut lengkap dengan metrik terinduksi (Munkres, 2000, §43; Ó Searcóid, 2006).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk keluarga himpunan (Fᵢ)ᵢ∈I, irisan ⋂ᵢ∈I Fᵢ ialah himpunan semua titik yang berada pada setiap Fᵢ; irisan kosong dipahami sebagai X.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Misalkan X lengkap dan setiap Fᵢ tertutup di X; (2) X ∖ (⋂ᵢ∈I Fᵢ) = ⋃ᵢ∈I (X ∖ Fᵢ), yang terbuka; (3) irisan tertutup di X, maka lengkap dengan subruang metrik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam X = ℝ, tetapkan Fₙ = [−1/n,1/n] untuk setiap n bilangan bulat positif. Irisannya adalah ⋂ₙ Fₙ = {0}, yang tertutup dan lengkap di ℝ. Latihan: Hitung ⋂ₙ₌₁³ [−1/n,1/n] dan nyatakan apakah hasilnya lengkap dalam ℝ.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membatasi pewarisan kelengkapan pada irisan himpunan tertutup dalam ruang ambien lengkap, bukan metrik dasar Buku 01, teori terbuka dan tertutup Buku 02, kontinuitas dan barisan Buku 03, titik tetap kontraktif Buku 20, atau konstruksi real Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Hasil ini memperluas prinsip subruang tertutup dari subbab B ke keluarga himpunan dan dapat dipakai dalam konstruksi himpunan tertutup seperti himpunan Cantor.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyimpulkan irisan tertutup lengkap tanpa menyebut bahwa ruang ambiennya lengkap.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Ruang Produk dan Kelengkapan Berhingga/Terhitung</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguji bagaimana kelengkapan berperilaku pada produk berhingga dan terhitung melalui metrik yang sesuai. Perhatian khusus diberikan pada konvergensi koordinat, metrik seragam, dan posisi ruang Hilbert l² dalam ruang barisan.</p>

  <details>
  <summary><h3>A. Kelengkapan ruang produk berhingga X × Y dengan metrik d_1, d_2, d_∞</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membandingkan tiga metrik produk berhingga dan menelaah pengaruh kelengkapan masing-masing faktor.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan kesetaraan kelengkapan untuk ketiga metrik produk ketika kedua faktor lengkap.</p>

  <h4>Poin bahasan</h4>
  <p>Metrik d_1, d_2, dan d_∞ pada X × Y menghasilkan topologi yang sama karena saling membatasi dengan konstanta positif, sehingga kelengkapan salah satunya setara dengan kelengkapan yang lain. Jika X dan Y lengkap, setiap barisan Cauchy pada produk memiliki barisan koordinat Cauchy yang konvergen di masing-masing faktor, lalu konvergen pada produk (Munkres, 2000, §19; Munkres, 2000, §43).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk metrik d_X pada X dan d_Y pada Y, definisikan d_1((x,y),(x',y')) = d_X(x,x') + d_Y(y,y'), d_2((x,y),(x',y')) = (d_X(x,x')² + d_Y(y,y')²)^(1/2), dan d_∞((x,y),(x',y')) = max{d_X(x,x'), d_Y(y,y')}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) d_∞ ≤ d_2 ≤ d_1; (2) d_1 ≤ 2d_∞; (3) karena d_∞ ≤ d_2 ≤ d_1 ≤ 2d_∞, ketiganya memberi kelengkapan yang sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada R² dengan metrik Euclid, barisan p_n = (1/n, 2/n) konvergen ke (0,0), sebab kedua koordinatnya konvergen dan d_2(p_n,(0,0)) = √5/n menuju nol. Latihan: Hitung d_1, d_2, dan d_∞ antara (1,−2) dan (4,2).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini tidak mengulang metrik dasar Buku 01, teori terbuka dan tertutup Buku 02, kontinuitas dan barisan Buku 03, titik tetap kontraktif Buku 20, ataupun konstruksi real Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Hasil kesetaraan metrik ini menjadi landasan untuk memahami metrik produk terhitung pada subbab B.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyimpulkan kelengkapan produk hanya dari kelengkapan satu faktor tanpa memeriksa faktor lainnya.</p>
  </details>

  <details>
  <summary><h3>B. Metrik produk terhitung pada ∏ X_n yang menjaga kelengkapan</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membangun metrik terbatas pada produk terhitung dan menghubungkan sifat Cauchy produk dengan sifat Cauchy tiap koordinat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menunjukkan bahwa produk terhitung ruang metrik lengkap tetap lengkap di bawah metrik produk berbobot yang dinyatakan.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk ruang metrik lengkap (X_n,d_n), metrik D(x,y) = Σ dari n=1 hingga tak berhingga 2^(-n) min{1,d_n(x_n,y_n)} menghasilkan topologi produk dan mempertahankan kelengkapan. Barisan Cauchy terhadap D tepat ketika setiap barisan koordinatnya Cauchy, sehingga kelengkapan tiap X_n memberi limit koordinat yang membentuk limit di produk (Munkres, 2000, §19; Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Produk terhitung ∏ X_n ialah himpunan barisan x = (x_n) dengan x_n ∈ X_n; metrik produk terbatasnya adalah D(x,y) = Σ dari n=1 hingga tak berhingga 2^(-n) min{1,d_n(x_n,y_n)}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Untuk setiap n tetap, D(x^k,x^j) ≥ 2^(-n) min{1,d_n(x_n^k,x_n^j)}; (2) kekonvergenan Cauchy koordinat pada semua n memberi kontrol pada sejumlah suku awal; (3) ekor jumlah setelah indeks N paling besar 2^(-N), sehingga D(x^k,x^j) menuju nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ambil X_n = R dengan metrik biasa dan x^(k) yang koordinat ke-n bernilai 1/n untuk n ≤ k serta nol untuk n lebih dari k. Untuk setiap n tetap, koordinat x_n^(k) akhirnya sama dengan 1/n, dan D(x^(k),x) menuju nol bagi x = (1/n). Latihan: Untuk bobot 3^(-n), hitung jumlah bobot ekor mulai n = 4.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini tidak mengulang metrik dasar Buku 01, teori terbuka dan tertutup Buku 02, kontinuitas dan barisan Buku 03, titik tetap kontraktif Buku 20, ataupun konstruksi real Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Metrik berbobot ini diterapkan langsung pada ruang semua barisan real di subbab C.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menganggap bahwa bobot positif saja cukup, padahal agar jumlah ekor terkendali bobot harus memiliki jumlah total yang konvergen.</p>
  </details>

  <details>
  <summary><h3>C. Kelengkapan ruang barisan R^ω dengan metrik produk standar</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengidentifikasi konvergensi dalam R^ω dengan konvergensi koordinat dan membuktikan kelengkapannya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menggunakan metrik produk standar untuk membuktikan bahwa R^ω lengkap.</p>

  <h4>Poin bahasan</h4>
  <p>Pada R^ω, metrik D(x,y) = Σ dari n=1 hingga tak berhingga 2^(-n) min{1,|x_n−y_n|} menginduksi topologi produk. Karena R lengkap dan setiap barisan Cauchy terhadap D Cauchy pada tiap koordinat, limit koordinatnya berada di R^ω dan barisan tersebut konvergen terhadap D (Munkres, 2000, §19; Munkres, 2000, §43).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>R^ω = ∏ dari n=1 hingga tak berhingga R adalah ruang semua barisan real x = (x_n), dengan metrik standar D(x,y) = Σ dari n=1 hingga tak berhingga 2^(-n) min{1,|x_n−y_n|}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) D(x,y) ≤ Σ dari n=1 hingga N 2^(-n) min{1,|x_n−y_n|} + 2^(-N); (2) pilih N agar 2^(-N) kecil; (3) gunakan konvergensi pada koordinat 1 sampai N untuk membuat jumlah hingga tersebut kecil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk x^(k) = (1, 1/2, …, 1/k, 0, 0, …), limit koordinatnya x = (1, 1/2, 1/3, …), dan D(x^(k),x) = Σ dari n=k+1 hingga tak berhingga 2^(-n) min{1,1/n} ≤ 2^(-k), sehingga konvergen ke nol. Latihan: Untuk y^(k) yang koordinat ke-n bernilai k jika n = 1 dan bernilai nol selainnya, tentukan apakah y^(k) Cauchy terhadap D.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini tidak mengulang metrik dasar Buku 01, teori terbuka dan tertutup Buku 02, kontinuitas dan barisan Buku 03, titik tetap kontraktif Buku 20, ataupun konstruksi real Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Karakterisasi limit koordinat dalam R^ω menjadi pembanding bagi konvergensi seragam pada subbab D.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyamakan konvergensi dalam metrik produk dengan konvergensi seragam pada semua koordinat.</p>
  </details>

  <details>
  <summary><h3>D. Perbedaan konvergensi Cauchy per koordinat vs seragam</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membedakan syarat Cauchy koordinat demi koordinat dari syarat Cauchy yang seragam terhadap indeks koordinat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menguji dengan contoh bahwa sifat Cauchy per koordinat tidak menjamin sifat Cauchy seragam.</p>

  <h4>Poin bahasan</h4>
  <p>Metrik produk terbatas mengukur koordinat melalui jumlah berbobot, sehingga Cauchy pada metrik itu ekuivalen dengan Cauchy pada setiap koordinat. Pada ruang barisan terbatas dengan metrik supremum, syarat Cauchy menuntut satu ambang indeks yang berlaku serentak bagi semua koordinat, yang lebih kuat daripada syarat koordinat demi koordinat (Munkres, 2000, §21; Ó Searcóid, 2006).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Barisan x^(k) di R^ω Cauchy per koordinat jika untuk setiap n dan setiap ε lebih dari nol terdapat K yang dapat bergantung pada n sehingga |x_n^(k)−x_n^(j)| kurang dari ε untuk k,j ≥ K; ia Cauchy seragam jika terdapat satu K yang bekerja untuk semua n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Cauchy per koordinat: untuk setiap n, lim saat k,j menuju tak berhingga |x_n^(k)−x_n^(j)| = 0; (2) Cauchy seragam: lim saat k,j menuju tak berhingga sup_n |x_n^(k)−x_n^(j)| = 0; (3) Cauchy seragam mengakibatkan Cauchy per koordinat, tetapi kebalikannya tidak berlaku.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Definisikan x_n^(k) = 1 jika n ≤ k dan x_n^(k) = 0 jika n lebih dari k. Untuk setiap n tetap, x_n^(k) akhirnya konstan 1, tetapi untuk setiap k terdapat koordinat n = k+1 dengan |x_n^(k+1)−x_n^(k)| = 1; jadi barisan ini Cauchy per koordinat, tetapi bukan Cauchy seragam. Latihan: Ganti nilai 1 pada definisi dengan 1/k untuk semua koordinat n ≤ k, lalu uji sifat Cauchy seragam.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini tidak mengulang metrik dasar Buku 01, teori terbuka dan tertutup Buku 02, kontinuitas dan barisan Buku 03, titik tetap kontraktif Buku 20, ataupun konstruksi real Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Pembedaan dua jenis Cauchy ini menjelaskan mengapa metrik produk pada subbab C tidak menuntut kontrol supremum.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah memindahkan indeks ambang yang bergantung pada koordinat menjadi satu indeks seragam tanpa pembuktian.</p>
  </details>

  <details>
  <summary><h3>E. Contoh ruang Hilbert l^2 sebagai bagian lengkap dari R^ω</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membedakan kelengkapan l² dalam norma Hilbert dari kelengkapan yang diwarisi melalui metrik produk pada R^ω.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan kelengkapan l² dalam norma dan mengenali bahwa topologi produk terinduksi tidak memberi kelengkapan pada l².</p>

  <h4>Poin bahasan</h4>
  <p>Ruang l² = {x ∈ R^ω : Σ |x_n|² bernilai hingga} lengkap terhadap norma ‖x‖₂ = (Σ |x_n|²)^(1/2), sehingga merupakan ruang Hilbert. Namun, sebagai subruang R^ω dengan metrik produk standar, l² tidak lengkap karena barisan pemotongan dari barisan (1/n) konvergen dalam metrik produk ke limit yang bukan anggota l² (Carothers, 2000; Ó Searcóid, 2006).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>l² = {x = (x_n) ∈ R^ω : Σ dari n=1 hingga tak berhingga |x_n|² kurang dari tak berhingga}; metrik normanya adalah d₂(x,y) = (Σ dari n=1 hingga tak berhingga |x_n−y_n|²)^(1/2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) ‖x−y‖₂ = (Σ |x_n−y_n|²)^(1/2); (2) untuk u^(k) = (1, 1/2, …, 1/k, 0, …), D(u^(k),u) ≤ 2^(-k), dengan u = (1/n); (3) Σ dari n=1 hingga tak berhingga |u_n|² = Σ 1/n² bernilai hingga, maka contoh ini belum menunjukkan limit di luar l²; gunakan v = (1/√n), yang memenuhi Σ |v_n|² = Σ 1/n dan tidak berada di l².</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ambil v^(k) = (1, 1/√2, …, 1/√k, 0, …) ∈ l². Barisan ini konvergen dalam metrik produk ke v = (1/√n), sebab ekor metrik paling besar 2^(-k); tetapi v bukan anggota l² karena Σ 1/n divergen, sehingga l² tidak lengkap untuk metrik produk terinduksi. Latihan: Tentukan apakah barisan w^(k) = (1, 1/2, …, 1/k, 0, …) konvergen dalam norma l².</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini tidak mengulang metrik dasar Buku 01, teori terbuka dan tertutup Buku 02, kontinuitas dan barisan Buku 03, titik tetap kontraktif Buku 20, ataupun konstruksi real Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Perbandingan dua metrik pada l² memperjelas bahwa kelengkapan bergantung pada metrik, bukan semata-mata pada himpunan dasarnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyatakan l² lengkap sebagai subruang R^ω tanpa menyebut norma yang digunakan, sebab l² tidak lengkap untuk metrik produk terinduksi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Teorema Irisan Cantor (Nested Closed Sets)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas teorema irisan Cantor untuk barisan himpunan tertutup bersarang berdiameter menuju nol, termasuk contoh penyangkal dan karakterisasi kelengkapan ruang metrik. Pembuktian menautkan kekompakan sifat tertutup dengan kekonvergenan barisan Cauchy.</p>

  <details>
  <summary><h3>A. Syarat barisan himpunan tertutup F_1 ⊇ F_2 ⊇ ... dengan diam(F_n) → 0</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan asumsi yang diperlukan agar barisan himpunan bersarang menghasilkan irisan yang tidak kosong dan berisi satu titik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menyatakan hipotesis teorema irisan Cantor dan menjelaskan peran setiap hipotesisnya.</p>

  <h4>Poin bahasan</h4>
  <p>Dalam ruang metrik lengkap, barisan himpunan tertutup tak kosong yang bersarang dan berdiameter menuju nol memiliki irisan tepat satu titik (Munkres, 2000). Ketak-kosongan setiap himpunan memungkinkan pemilihan titik, sedangkan kelengkapan dan ketertutupan menjamin limit barisan pilihan tetap berada dalam semua himpunan (Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk A tak kosong, diam(A) = sup{d(x,y): x,y ∈ A}; barisan (F_n) bersarang jika F_1 ⊇ F_2 ⊇ ...; syarat diameter menyatakan bahwa untuk setiap ε lebih dari 0 terdapat N sehingga n ≥ N mengakibatkan diam(F_n) kurang dari ε.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) F_n ≠ ∅ dan F_n tertutup untuk setiap n ∈ ℕ; (2) F_{n+1} ⊆ F_n untuk setiap n ∈ ℕ; (3) lim_{n→∞} diam(F_n) = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam ℝ dengan metrik biasa, F_n = [0, 1/n] tertutup, tak kosong, dan bersarang; diam(F_n) = 1/n menuju nol serta ⋂_{n=1}^∞ F_n = {0}. Latihan: Untuk G_n = [2, 2 + 3/n] di ℝ, tentukan diam(G_n) dan ⋂_{n=1}^∞ G_n.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini mengandalkan metrik dasar dari Buku 01 dan konsep himpunan tertutup dari Buku 02, tanpa mengulang teori kontinuitas dan barisan Buku 03, titik tetap kontraktif Buku 20, ataupun konstruksi real Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Syarat-syarat ini menjadi dasar pembuktian ketunggalan dan keberadaan titik pada Subbab B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap sifat bersarang dan diameter menuju nol saja cukup tanpa mensyaratkan setiap F_n tak kosong serta tertutup.</p>
  </details>

  <details>
  <summary><h3>B. Pembuktian ketunggalan dan keberadaan titik pada ⋂ F_n</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membuktikan keberadaan titik irisan melalui barisan Cauchy dan ketunggalannya melalui batas diameter.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan bahwa irisan barisan himpunan tertutup bersarang dengan diameter menuju nol berisi tepat satu titik.</p>

  <h4>Poin bahasan</h4>
  <p>Pilih x_n ∈ F_n; untuk m ≥ n, sifat bersarang memberi x_m ∈ F_n sehingga d(x_m,x_n) ≤ diam(F_n), dan barisan (x_n) menjadi Cauchy (Munkres, 2000). Kelengkapan menghasilkan limit x, ketertutupan setiap F_n menempatkan x di dalamnya, sedangkan diameter yang menuju nol meniadakan kemungkinan dua titik irisan berbeda (Ó Searcóid, 2006).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik p berada dalam ⋂_{n=1}^∞ F_n tepat jika p ∈ F_n untuk setiap n ∈ ℕ; barisan (x_n) Cauchy jika untuk setiap ε lebih dari 0 terdapat N sehingga m,n ≥ N mengakibatkan d(x_m,x_n) kurang dari ε.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pilih x_n ∈ F_n; jika m ≥ n, maka d(x_m,x_n) ≤ diam(F_n). (2) Kelengkapan memberi x_n → x, dan untuk setiap n, x_m ∈ F_n saat m ≥ n sehingga x ∈ F_n. (3) Jika x,y ∈ ⋂_{n=1}^∞ F_n, maka d(x,y) ≤ diam(F_n) untuk setiap n, jadi d(x,y) = 0 dan x = y.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk F_n = [0, 1/n] di ℝ, pilihan x_n = 1/n memenuhi x_n → 0; titik 0 berada dalam setiap F_n dan irisan tepat {0}. Latihan: Untuk H_n = [−1/n, 2/n] di ℝ, pilih satu x_n ∈ H_n yang konvergen dan tentukan titik irisan seluruh H_n.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memakai kelengkapan ruang metrik dan ketertutupan himpunan sebagai perangkat pembuktian, bukan mengembangkan teori barisan Buku 03 atau konstruksi bilangan real Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Argumen Cauchy pada subbab ini digunakan kembali untuk membuktikan arah konvers pada Subbab E.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuktikan ketunggalan hanya dari fakta bahwa barisan pilihan konvergen, tanpa menggunakan diameter yang menuju nol.</p>
  </details>

  <details>
  <summary><h3>C. Contoh penyangkal tanpa syarat diam(F_n) → 0</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menunjukkan bahwa ketak-kosongan dan sifat tertutup-bersarang tidak menjamin irisan tak kosong jika diameter tidak menuju nol.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membangun contoh barisan tertutup bersarang yang irisan kosong ketika syarat diameter dihilangkan.</p>

  <h4>Poin bahasan</h4>
  <p>Di ℝ, himpunan F_n = [n, ∞) tertutup, tak kosong, dan memenuhi F_{n+1} ⊆ F_n, tetapi diam(F_n) tidak menuju nol dan irisannya kosong. Contoh ini menunjukkan bahwa syarat diameter dalam teorema irisan Cantor tidak dapat dihapus begitu saja (Sutherland, 2009; Ó Searcóid, 2006).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Irisan barisan himpunan adalah ⋂_{n=1}^∞ F_n = {x: x ∈ F_n untuk setiap n ∈ ℕ}; diameter tak terbatas dinyatakan dengan diam(F_n) = ∞.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) F_n = [n, ∞), sehingga F_{n+1} ⊆ F_n dan diam(F_n) = ∞. (2) Jika x berada dalam semua F_n, maka x ≥ n untuk setiap n ∈ ℕ. (3) Tidak ada x ∈ ℝ yang memenuhi ketaksamaan tersebut, sehingga ⋂_{n=1}^∞ F_n = ∅.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ambil F_n = [n, ∞) di ℝ; misalnya F_1 = [1, ∞) dan F_2 = [2, ∞), tetapi tidak ada bilangan real yang sekurang-kurangnya sebesar setiap bilangan asli, sehingga irisannya kosong. Latihan: Untuk K_n = [3n, ∞) di ℝ, periksa sifat tertutup dan bersarangnya serta tentukan irisannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada kegagalan kesimpulan ketika syarat diameter dihilangkan, dengan prasyarat metrik dari Buku 01 dan himpunan tertutup dari Buku 02.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh ini melengkapi contoh keberhasilan pada Subbab A dan memperjelas perlunya hipotesis teorema.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa irisan barisan himpunan tertutup tak kosong yang bersarang selalu tak kosong, padahal ruang ℝ tidak kompak.</p>
  </details>

  <details>
  <summary><h3>D. Contoh penyangkal tanpa syarat ketertutupan atau tanpa kelengkapan</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memisahkan kegagalan kesimpulan akibat himpunan tidak tertutup dari kegagalan akibat ruang metrik tidak lengkap.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memberikan contoh irisan kosong ketika ketertutupan atau kelengkapan tidak dipenuhi, meskipun syarat lain tetap berlaku.</p>

  <h4>Poin bahasan</h4>
  <p>Di ℝ, F_n = (0, 1/n] bersarang dan berdiameter menuju nol, tetapi tidak tertutup dan irisannya kosong. Di ℚ dengan metrik biasa, F_n = {q ∈ ℚ: |q − √2| ≤ 1/n} tertutup relatif, tak kosong, bersarang, dan berdiameter menuju nol, tetapi irisannya kosong karena √2 bukan anggota ℚ (Carothers, 2000; Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan F tertutup dalam ruang X jika komplemennya terbuka dalam X; ruang metrik X lengkap jika setiap barisan Cauchy di X konvergen ke suatu titik X.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Untuk F_n = (0, 1/n] di ℝ, diam(F_n) = 1/n dan ⋂_{n=1}^∞ F_n = ∅. (2) Untuk G_n = {q ∈ ℚ: |q − √2| ≤ 1/n}, setiap G_n tak kosong dan tertutup relatif di ℚ. (3) Diam(G_n) ≤ 2/n, tetapi ⋂_{n=1}^∞ G_n = ∅.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada ℝ, F_n = (0, 1/n] memiliki diameter 1/n dan irisan kosong karena satu-satunya kandidat irisan, 0, tidak termasuk F_1; pada ℚ, G_n = {q ∈ ℚ: |q − √2| ≤ 1/n} tidak kosong karena bilangan rasional dapat dipilih sedekat apa pun dengan √2, tetapi irisan semua G_n kosong. Latihan: Untuk A_n = (2, 2 + 1/n] di ℝ, hitung diam(A_n) dan tentukan irisannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memakai pengertian tertutup dari Buku 02 dan kelengkapan ruang metrik, tanpa membahas konstruksi real Calculus Buku 39 atau titik tetap kontraktif Buku 20.</p>

  <h4>Keterkaitan</h4>
  <p>Kedua contoh mengisolasi hipotesis yang diperlukan dan menjadi motivasi bagi karakterisasi kelengkapan pada Subbab E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut G_n tertutup dalam ℝ, padahal yang benar adalah tertutup relatif dalam ℚ.</p>
  </details>

  <details>
  <summary><h3>E. Konvers: Teorema Irisan Cantor mencirikan kelengkapan ruang metrik</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membuktikan bahwa sifat irisan Cantor untuk semua barisan himpunan tertutup bersarang berdiameter menuju nol setara dengan kelengkapan ruang metrik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan arah konvers dengan membentuk penutup ekor dari barisan Cauchy dan menggunakan titik irisan untuk memperoleh limit.</p>

  <h4>Poin bahasan</h4>
  <p>Setiap ruang metrik lengkap memenuhi kesimpulan teorema irisan Cantor; sebaliknya, jika semua barisan himpunan tertutup tak kosong yang bersarang dan berdiameter menuju nol memiliki irisan tak kosong, ruang metrik itu lengkap (Munkres, 2000). Untuk arah balik, penutup ekor suatu barisan Cauchy membentuk himpunan tertutup bersarang dengan diameter menuju nol, dan titik irisan menjadi limit barisan tersebut (Ó Searcóid, 2006).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Sifat irisan Cantor pada X berarti setiap barisan (F_n) himpunan tertutup tak kosong di X dengan F_{n+1} ⊆ F_n dan diam(F_n) → 0 memenuhi ⋂_{n=1}^∞ F_n ≠ ∅.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil barisan Cauchy (x_k) di X dan tetapkan F_n = penutup{x_k: k ≥ n}; setiap F_n tertutup tak kosong serta F_{n+1} ⊆ F_n. (2) Untuk setiap ε lebih dari 0, pilih N sehingga d(x_j,x_k) kurang dari ε untuk j,k ≥ N; maka diam(F_N) ≤ ε. (3) Jika x ∈ ⋂_{n=1}^∞ F_n, untuk setiap ε lebih dari 0 pilih N dengan diam(F_N) kurang dari ε; karena x ∈ F_N dan x_k ∈ F_N untuk k ≥ N, diperoleh d(x,x_k) kurang dari ε, sehingga x_k → x.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada ℚ dengan metrik biasa, barisan desimal rasional x_n yang merupakan pemotongan desimal √2 pada n tempat adalah Cauchy tetapi tidak konvergen di ℚ; penutup ekornya F_n = penutup{x_k: k ≥ n} di ℚ merupakan himpunan tertutup bersarang dengan diameter menuju nol dan irisan kosong. Latihan: Gunakan pemotongan desimal π pada n tempat untuk membentuk barisan Cauchy di ℚ dan jelaskan mengapa limitnya tidak berada di ℚ.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini mencirikan kelengkapan melalui irisan himpunan dan tidak menggantikan pembahasan dasar metrik Buku 01, topologi himpunan tertutup Buku 02, barisan Buku 03, titik tetap Buku 20, atau konstruksi real Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Karakterisasi ini menghubungkan Bab 5 dengan pembahasan ruang metrik lengkap dan teorema Baire.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan diameter seluruh himpunan ekor tanpa memastikan bahwa barisan Cauchy membuat diameter penutup ekor menuju nol.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Ruang Fungsi Terbatas B(X, Y) dan C_b(X, Y)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membangun metrik seragam pada ruang fungsi terbatas dan menelaah kelengkapan serta hubungan antara konvergensi seragam dan konvergensi integral. Contoh pada interval tertutup menunjukkan bahwa kelengkapan bergantung pada metrik yang digunakan.</p>

  <details>
  <summary><h3>A. Metrik sup d_∞(f, g) pada himpunan fungsi terbatas B(X, Y)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa definisi jarak seragam pada fungsi terbatas dan sifat metriknya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa dapat menghitung jarak sup dan menjelaskan mengapa metrik itu terdefinisi pada B(X, Y).</p>

  <h4>Poin bahasan</h4>
  <p>Jika (Y, d_Y) adalah ruang metrik, fungsi f dari X ke Y terbatas apabila terdapat y₀ di Y sehingga sup d_Y(f(x), y₀) untuk x di X bernilai hingga. Metrik sup d_∞(f, g) = sup d_Y(f(x), g(x)) untuk x di X merupakan metrik pada B(X, Y) ketika X tidak kosong (Munkres, 2000, §20; Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>B(X, Y) = {f: X → Y : terdapat y₀ ∈ Y dengan supₓ∈X d_Y(f(x), y₀) kurang dari tak hingga}; d_∞(f, g) = supₓ∈X d_Y(f(x), g(x)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung d_Y(f(x), g(x)) untuk setiap x ∈ X. (2) Ambil supremum nilai-nilai tersebut. (3) Untuk Y = ℝ dan X = {1, 2}, jika f(1) = 1, f(2) = 4, g(1) = 2, g(2) = 1, maka d_∞(f, g) = max{1, 3} = 3.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada X = {1, 2} dan Y = ℝ dengan metrik biasa, fungsi f(1) = 1, f(2) = 4 dan g(1) = 2, g(2) = 1 memenuhi d_∞(f, g) = 3. Latihan: Untuk h(1) = 0, h(2) = 5 dan k(1) = 3, k(2) = 1, hitung d_∞(h, k).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini berfokus pada metrik fungsi dan bukan pengembangan metrik dasar di Buku 01, topologi terbuka dan tertutup di Buku 02, kontinuitas serta barisan di Buku 03, titik tetap kontraktif di Buku 20, atau konstruksi real di Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Metrik sup menjadi landasan untuk menguji kelengkapan ruang fungsi pada subbab berikutnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah memakai supremum jarak tanpa memastikan bahwa jarak itu hingga untuk setiap pasangan fungsi dalam ruang yang sedang dibahas.</p>
  </details>

  <details>
  <summary><h3>B. Bukti bahwa B(X, Y) lengkap jika Y lengkap</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membuktikan kelengkapan B(X, Y) dengan mengambil limit titik demi titik dari barisan Cauchy seragam.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa dapat menyusun bukti bahwa setiap barisan Cauchy dalam metrik sup memiliki limit yang tetap terbatas.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk barisan Cauchy (fₙ) di B(X, Y), setiap barisan nilai (fₙ(x)) Cauchy di Y dan karena Y lengkap, nilai tersebut memiliki limit f(x). Ketaksamaan Cauchy seragam memberi konvergensi fₙ ke f dalam metrik sup dan, dengan membandingkan f terhadap satu fungsi f_N, memastikan f terbatas (Munkres, 2000, §43; Ó Searcóid, 2006).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Barisan (fₙ) di B(X, Y) Cauchy jika untuk setiap ε lebih dari 0 terdapat N sehingga d_∞(fₙ, fₘ) kurang dari ε untuk n, m ≥ N; ruang metrik lengkap jika setiap barisan Cauchy di dalamnya konvergen ke anggota ruang itu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Untuk setiap x ∈ X, tetapkan f(x) = limₙ→∞ fₙ(x). (2) Jika n ≥ N, ambil limit m menuju tak hingga pada d_Y(fₙ(x), fₘ(x)) kurang dari ε untuk memperoleh d_Y(fₙ(x), f(x)) ≤ ε. (3) Maka d_∞(fₙ, f) ≤ ε dan f terbatas karena d_Y(f(x), y₀) ≤ d_Y(f(x), f_N(x)) + d_Y(f_N(x), y₀).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ambil X = {1, 2}, Y = ℝ, dan fₙ(1) = 1 + 1/n serta fₙ(2) = −2 + 2/n. Untuk n, m ≥ 1, d_∞(fₙ, fₘ) = 2|1/n − 1/m|, sehingga barisan konvergen seragam ke f(1) = 1 dan f(2) = −2. Latihan: Untuk gₙ(1) = 3 − 1/n dan gₙ(2) = 2 + 3/n, tentukan limit seragamnya dan nilai d_∞(gₙ, gₘ).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini membuktikan kelengkapan ruang fungsi, bukan pengembangan metrik dasar di Buku 01, topologi terbuka dan tertutup di Buku 02, kontinuitas serta barisan di Buku 03, titik tetap kontraktif di Buku 20, atau konstruksi real di Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Hasil ini menjadi induk bagi kelengkapan ruang fungsi kontinu terbatas ketika sifat kontinuitas limit diperiksa.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyimpulkan kelengkapan hanya dari keberadaan limit titik demi titik tanpa membuktikan konvergensi seragam dan keterbatasan fungsi limit.</p>
  </details>

  <details>
  <summary><h3>C. Ketertutupan C_b(X, Y) di dalam B(X, Y) melalui Teorema Limit Seragam</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menunjukkan bahwa limit seragam fungsi kontinu terbatas tetap kontinu dan dengan demikian C_b(X, Y) tertutup di B(X, Y).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa dapat menggunakan limit seragam untuk membuktikan ketertutupan C_b(X, Y) dalam metrik sup.</p>

  <h4>Poin bahasan</h4>
  <p>Teorema limit seragam menyatakan bahwa limit seragam fungsi kontinu bernilai dalam ruang metrik tetap kontinu. Karena limit metrik sup dari barisan di C_b(X, Y) juga merupakan limit seragam, limit tersebut berada di C_b(X, Y), sehingga himpunan itu tertutup di B(X, Y) (Munkres, 2000, §21; Munkres, 2000, §43).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>C_b(X, Y) = {f ∈ B(X, Y) : f kontinu}; suatu himpunan A tertutup di B(X, Y) jika setiap limit di B(X, Y) dari barisan anggota A tetap berada di A.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil fₙ ∈ C_b(X, Y) dan anggap d_∞(fₙ, f) menuju 0 untuk f ∈ B(X, Y). (2) Konvergensi dalam d_∞ berarti fₙ konvergen seragam ke f. (3) Teorema limit seragam memberi f kontinu, maka f ∈ C_b(X, Y).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada [0, 1], tetapkan fₙ(x) = x/(1 + nx). Setiap fₙ kontinu, dan 0 ≤ fₙ(x) ≤ 1/(n + 1), sehingga d_∞(fₙ, 0) = 1/(n + 1) menuju 0; limitnya adalah fungsi nol yang kontinu dan terbatas. Latihan: Untuk hₙ(x) = x²/(n + 1), hitung d_∞(hₙ, 0) pada [0, 1] dan tentukan limit seragamnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini membatasi diri pada ketertutupan melalui limit seragam, bukan metrik dasar di Buku 01, topologi terbuka dan tertutup di Buku 02, kontinuitas serta barisan di Buku 03, titik tetap kontraktif di Buku 20, atau konstruksi real di Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Ketertutupan ini bersama kelengkapan B(X, Y) menunjukkan bahwa C_b(X, Y) lengkap jika Y lengkap.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menganggap limit titik demi titik fungsi kontinu selalu kontinu tanpa memeriksa konvergensi seragam.</p>
  </details>

  <details>
  <summary><h3>D. Kelengkapan C([a, b]) terhadap metrik seragam ||f||_∞</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menerapkan kelengkapan ruang fungsi terbatas pada fungsi kontinu di interval tertutup dan terbatas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa dapat menjelaskan mengapa ruang fungsi kontinu bernilai real pada interval tertutup lengkap dalam norma seragam.</p>

  <h4>Poin bahasan</h4>
  <p>Setiap fungsi kontinu pada [a, b] terbatas, sehingga C([a, b]) merupakan C_b([a, b], ℝ). Karena ℝ lengkap dan C_b tertutup di ruang fungsi terbatas yang lengkap, norma seragam menjadikan C([a, b]) lengkap (Munkres, 2000, §43; Carothers, 2000).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>C([a, b]) = {f: [a, b] → ℝ : f kontinu}; ||f||_∞ = supₓ∈[a,b] |f(x)| dan d_∞(f, g) = ||f − g||_∞.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Setiap barisan Cauchy untuk d_∞ memiliki limit f di B([a, b], ℝ), sebab ℝ lengkap. (2) Limit seragam fungsi kontinu itu kontinu. (3) Jadi f ∈ C([a, b]) dan ||fₙ − f||_∞ menuju 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada [0, 1], fₙ(x) = x + 1/n adalah fungsi kontinu dan ||fₙ − f||_∞ = 1/n untuk f(x) = x, sehingga fₙ konvergen seragam di C([0, 1]). Latihan: Untuk gₙ(x) = 2x − 1/n pada [0, 1], tentukan limit seragam dan norma selisihnya dari limit.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini membatasi kelengkapan pada norma seragam, bukan metrik dasar di Buku 01, topologi terbuka dan tertutup di Buku 02, kontinuitas serta barisan di Buku 03, titik tetap kontraktif di Buku 20, atau konstruksi real di Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Kelengkapan ini dapat dibandingkan dengan perilaku ruang yang sama saat metrik integral L¹ digunakan.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyebut semua norma pada C([a, b]) menghasilkan kelengkapan tanpa memeriksa metrik yang dipakai.</p>
  </details>

  <details>
  <summary><h3>E. Ketaklengkapan C([a, b]) terhadap metrik integral L^1</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menggunakan barisan fungsi kontinu yang konvergen dalam metrik integral menuju fungsi tak kontinu untuk menunjukkan ketaklengkapan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa dapat membuktikan bahwa C([0, 1]) tidak lengkap terhadap jarak yang ditentukan oleh integral nilai mutlak selisih.</p>

  <h4>Poin bahasan</h4>
  <p>Pada C([0, 1]), d₁(f, g) = ∫₀¹ |f(x) − g(x)| dx merupakan metrik, tetapi limit barisan Cauchy terhadap metrik ini tidak harus kontinu. Barisan ramp fₙ(x) = min(1, nx) merupakan Cauchy dalam d₁ dan mendekati fungsi indikator yang tidak kontinu, sehingga tidak memiliki limit di C([0, 1]) (Carothers, 2000; Ó Searcóid, 2006).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>d₁(f, g) = ∫₀¹ |f(x) − g(x)| dx untuk f, g ∈ C([0, 1]); kelengkapan menuntut setiap barisan Cauchy menurut d₁ memiliki limit yang juga berada di C([0, 1]).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tetapkan fₙ(x) = min(1, nx) pada [0, 1]. (2) Untuk m ≥ n, d₁(fₙ, fₘ) = (1/n − 1/m)/2 ≤ 1/(2n), sehingga barisan Cauchy. (3) Limit titik demi titik bernilai 0 di x = 0 dan 1 untuk x lebih dari 0; galat integral terhadap limit itu adalah 1/(2n), tetapi limit tersebut tidak kontinu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk fₙ(x) = min(1, nx), jika m ≥ n, kedua fungsi sama dengan 1 pada [1/n, 1], sedangkan integrasi selisih pada [0, 1/n] memberi d₁(fₙ, fₘ) = (1/n − 1/m)/2. Maka barisan Cauchy tidak memiliki limit kontinu dalam d₁. Latihan: Untuk uₙ(x) = min(1, 2nx), hitung d₁(uₙ, u₂ₙ).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini berfokus pada ketaklengkapan untuk metrik integral, bukan metrik dasar di Buku 01, topologi terbuka dan tertutup di Buku 02, kontinuitas serta barisan di Buku 03, titik tetap kontraktif di Buku 20, atau konstruksi real di Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh ini menyiapkan perbandingan langsung antara syarat Cauchy untuk metrik sup dan metrik L¹.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menganggap limit hampir di setiap titik dari barisan Cauchy L¹ harus merupakan fungsi kontinu.</p>
  </details>

  <details>
  <summary><h3>F. Perbandingan barisan Cauchy pada metrik sup vs metrik L^1</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membandingkan kekuatan kedua metrik melalui implikasi antarsyarat Cauchy dan contoh barisan yang hanya Cauchy dalam L¹.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa dapat membuktikan bahwa kekonvergenan seragam mengakibatkan kekonvergenan L¹ pada interval terbatas, tetapi implikasi baliknya gagal.</p>

  <h4>Poin bahasan</h4>
  <p>Pada [a, b], d₁(f, g) ≤ (b − a)d_∞(f, g), sehingga setiap barisan Cauchy seragam merupakan barisan Cauchy dalam L¹. Ramp fₙ(x) = min(1, nx) pada [0, 1] Cauchy dalam L¹, tetapi bukan Cauchy seragam karena ||f₂ₙ − fₙ||_∞ = 1/2 (Munkres, 2000, §21; Carothers, 2000).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk fungsi kontinu pada [a, b], d_∞(f, g) = supₓ∈[a,b] |f(x) − g(x)| dan d₁(f, g) = ∫ₐᵇ |f(x) − g(x)| dx; barisan Cauchy dinilai menurut metrik yang dinyatakan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Karena |f(x) − g(x)| ≤ d_∞(f, g), integrasi memberi d₁(f, g) ≤ (b − a)d_∞(f, g). (2) Pada [0, 1], untuk fₙ(x) = min(1, nx), jika m ≥ n maka d₁(fₙ, fₘ) = (1/n − 1/m)/2. (3) Untuk pasangan f₂ₙ dan fₙ, d_∞(f₂ₙ, fₙ) = 1/2, sehingga barisan itu bukan Cauchy seragam.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada [0, 1], barisan fₙ(x) = min(1, nx) memenuhi d₁(fₙ, f₂ₙ) = 1/(8n), yang menuju 0, tetapi d_∞(fₙ, f₂ₙ) = 1/2 untuk setiap n. Jadi pasangan metrik tersebut membedakan perilaku Cauchy barisan ini. Latihan: Pada [0, 2], jika d_∞(p, q) = 0,3, tentukan batas atas d₁(p, q) dari ketaksamaan umum.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini terbatas pada perbandingan dua metrik fungsi, bukan metrik dasar di Buku 01, topologi terbuka dan tertutup di Buku 02, kontinuitas serta barisan di Buku 03, titik tetap kontraktif di Buku 20, atau konstruksi real di Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Perbandingan ini menjelaskan mengapa kelengkapan C([a, b]) dalam norma seragam tidak menjamin kelengkapan untuk metrik integral.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah membalik ketaksamaan d₁(f, g) ≤ (b − a)d_∞(f, g) dan menyimpulkan bahwa Cauchy dalam L¹ pasti Cauchy seragam.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Ruang Barisan Lengkap l^p, c_0, dan c</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas metrik norma pada ruang barisan, pembuktian kelengkapan melalui koordinat, serta hubungan subruang konvergen dengan ruang barisan terbatas. Contoh truncation menunjukkan bahwa c_00 tidak lengkap dalam metrik supremum.</p>

  <details>
  <summary><h3>A. Definisi ruang l^1, l^2, dan l^∞ beserta metriknya</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menetapkan ruang barisan yang jumlah nilai mutlaknya terhingga, kuadrat jumlahnya terhingga, atau nilainya terbatas, berikut metrik normanya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menguji keanggotaan barisan konkret pada l^1, l^2, dan l^∞ serta menghitung jarak yang diinduksi oleh normanya.</p>

  <h4>Poin bahasan</h4>
  <p>Norma l^1 dan l^2 dibentuk dari jumlah nilai mutlak dan jumlah kuadrat, sedangkan norma l^∞ adalah supremum nilai mutlak koordinat (Carothers, 2000). Metrik tiap ruang diperoleh sebagai norma selisih dua barisan, sesuai pembahasan metrik dan kelengkapan ruang metrik (Munkres, 2000).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk x=(x_n) dengan koordinat real, l^1={x: jumlah n≥1 |x_n| berhingga}, l^2={x: jumlah n≥1 |x_n|² berhingga}, dan l^∞={x: sup n≥1 |x_n| berhingga}; normanya masing-masing ||x||₁=jumlah n≥1 |x_n|, ||x||₂=(jumlah n≥1 |x_n|²)^(1/2), dan ||x||∞=sup n≥1 |x_n|, dengan metrik d_p(x,y)=||x−y||_p.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung jumlah |x_n| untuk menguji x di l^1; (2) hitung jumlah |x_n|² untuk menguji x di l^2; (3) cari supremum |x_n| untuk menguji x di l^∞ dan menghitung normanya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk x_n=1/2^n dengan n≥1, ||x||₁=1, ||x||₂=(1/3)^(1/2), dan ||x||∞=1/2, sehingga x berada di ketiga ruang. Latihan: Tentukan norma l^1, l^2, dan l^∞ dari y=(1, 1/2, 1/4, 0, 0, ...).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membatasi pembahasan pada definisi ruang dan metriknya; Buku 01 membahas metrik dasar, Buku 02 membahas terbuka dan tertutup, Buku 03 membahas kontinuitas dan barisan, Buku 20 membahas titik tetap kontraktif, sedangkan Calculus Buku 39 membahas konstruksi real.</p>

  <h4>Keterkaitan</h4>
  <p>Norma yang diperkenalkan menjadi dasar untuk menyatakan kekonvergenan dan kelengkapan dalam subbab berikutnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan koordinat x_n alih-alih nilai mutlaknya dapat keliru menguji keanggotaan di l^1 karena suku positif dan negatif mungkin saling meniadakan.</p>
  </details>

  <details>
  <summary><h3>B. Pembuktian kelengkapan ruang l^∞ (barisan terbatas)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membuktikan bahwa barisan Cauchy dalam norma supremum memiliki limit yang tetap terbatas dan konvergen dalam norma tersebut.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membangun limit koordinat dari barisan Cauchy di l^∞ dan membuktikan konvergensi seragamnya.</p>

  <h4>Poin bahasan</h4>
  <p>Jika (x^(k)) Cauchy dalam norma supremum, setiap barisan koordinat (x_n^(k)) Cauchy di bilangan real dan memiliki limit x_n. Batas seragam dari syarat Cauchy memastikan x terbatas serta ||x^(k)−x||∞ menuju nol, sehingga l^∞ lengkap (Munkres, 2000; Carothers, 2000).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>l^∞ adalah himpunan semua x=(x_n) dengan sup n≥1 |x_n| berhingga, bermetrik d∞(x,y)=sup n≥1 |x_n−y_n|; ruang metrik lengkap jika setiap barisan Cauchy di dalamnya konvergen ke unsur ruang itu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Dari sifat Cauchy, untuk ε lebih dari 0 pilih K sehingga k,j≥K mengakibatkan sup_n |x_n^(k)−x_n^(j)| kurang dari ε; (2) tetapkan x_n=lim_j x_n^(j), lalu ambil limit j untuk memperoleh |x_n^(k)−x_n|≤ε bagi setiap n; (3) simpulkan ||x^(k)−x||∞≤ε dan x terbatas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ambil x_n^(k)=1 jika n≤k dan x_n^(k)=0 jika n lebih dari k. Setiap x^(k) berada di l^∞, tetapi d∞(x^(k),x^(j))=1 untuk k≠j, sehingga barisan ini bukan Cauchy; sebagai contoh Cauchy, barisan konstan x^(k)=(1/3, 1/3, ...) konvergen di l^∞. Latihan: Hitung d∞ antara u=(1, 1/2, 1/4, ...) dan v=(1/2, 1/2, 1/4, ...).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membuktikan kelengkapan l^∞ tanpa membahas kelengkapan ruang fungsi; Buku 01 membahas metrik dasar, Buku 02 membahas terbuka dan tertutup, Buku 03 membahas kontinuitas dan barisan, Buku 20 membahas titik tetap kontraktif, sedangkan Calculus Buku 39 membahas konstruksi real.</p>

  <h4>Keterkaitan</h4>
  <p>Kelengkapan l^∞ menjadi ruang induk untuk mengenali c dan c_0 sebagai subruang tertutup.</p>

  <h4>Kesalahan umum</h4>
  <p>Konvergensi setiap koordinat saja tidak cukup untuk menyimpulkan konvergensi dalam l^∞ karena metriknya menuntut kendali supremum yang seragam.</p>
  </details>

  <details>
  <summary><h3>C. Pembuktian kelengkapan ruang l^1 dan l^2 melalui argumen koordinat</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menggunakan limit koordinat dan kendali jumlah norma untuk membuktikan kelengkapan l^1 dan l^2.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menerapkan argumen koordinat untuk menunjukkan bahwa limit barisan Cauchy l^1 atau l^2 tetap berada di ruang yang sama dan merupakan limit norma.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk barisan Cauchy dalam l^p dengan p=1 atau p=2, tiap koordinatnya Cauchy, sehingga terdapat limit koordinat x_n. Ketaksamaan pada jumlah hingga dan limit inferior menunjukkan x berada di l^p, lalu kendali Cauchy memberikan konvergensi norma ke x (Carothers, 2000; Ó Searcóid, 2006).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk p=1 atau p=2, l^p={x: jumlah n≥1 |x_n|^p berhingga} dengan norma ||x||_p=(jumlah n≥1 |x_n|^p)^(1/p); kelengkapan berarti setiap barisan Cauchy menurut d_p(x,y)=||x−y||_p memiliki limit dalam l^p.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Dari Cauchy norma, ambil limit koordinat x_n=lim_k x_n^(k); (2) untuk setiap N, jumlah n=1 sampai N |x_n|^p adalah limit jumlah hingga dan dibatasi seragam, maka jumlah tak hingga berhingga; (3) terapkan argumen yang sama pada x^(k)−x dan syarat Cauchy untuk memperoleh ||x^(k)−x||_p menuju nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk p=1 dan p=2, barisan x=(1/2, 1/4, 1/8, ...) berada di l^p karena jumlah n≥1 (1/2^n)^p=1/(2^p−1); khususnya normanya di l^1 adalah 1 dan di l^2 adalah 1/√3. Latihan: Hitung norma l^1 dan l^2 dari z=(1/3, 1/9, 1/27, ...).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membatasi pembuktian pada l^1 dan l^2 dengan argumen koordinat; Buku 01 membahas metrik dasar, Buku 02 membahas terbuka dan tertutup, Buku 03 membahas kontinuitas dan barisan, Buku 20 membahas titik tetap kontraktif, sedangkan Calculus Buku 39 membahas konstruksi real.</p>

  <h4>Keterkaitan</h4>
  <p>Kelengkapan l^1 dan l^2 memperluas contoh ruang lengkap di luar ruang supremum l^∞.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan jumlah tak hingga berhingga hanya dari konvergensi tiap koordinat mengabaikan kebutuhan akan batas seragam pada jumlah parsial.</p>
  </details>

  <details>
  <summary><h3>D. Subruang tertutup c (konvergen) dan c_0 (konvergen ke 0) di l^∞</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menunjukkan bahwa limit seragam dari barisan konvergen tetap konvergen dan bahwa limit tersebut mempertahankan nilai batas nol untuk c_0.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan bahwa c dan c_0 tertutup di l^∞ dengan memakai konvergensi seragam.</p>

  <h4>Poin bahasan</h4>
  <p>c terdiri atas barisan konvergen dan c_0 terdiri atas barisan yang konvergen ke nol, keduanya dipandang sebagai subruang l^∞. Limit dalam norma supremum adalah limit seragam, sehingga sifat konvergen dan nilai batas nol dipertahankan; akibatnya kedua subruang tertutup (Munkres, 2000; Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>c={x∈l^∞: lim_n x_n ada} dan c_0={x∈l^∞: lim_n x_n=0}; subruang Y tertutup di l^∞ jika setiap limit l^∞ dari barisan unsur Y juga berada di Y.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil x^(k)∈c dan x^(k) menuju x dalam norma supremum; (2) untuk ε lebih dari 0, pilih k sehingga ||x−x^(k)||∞ kurang dari ε/3, lalu pilih N sehingga |x_n^(k)−L| kurang dari ε/3 untuk n≥N; (3) ketaksamaan segitiga memberi |x_n−L| kurang dari ε untuk n≥N, dan jika x^(k)∈c_0 maka L=0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk x_n^(k)=1−1/k bagi setiap n, setiap x^(k) adalah barisan konstan di c dan d∞(x^(k),x)=1/k untuk x_n=1; limit x berada di c. Latihan: Untuk y_n^(k)=1/k bagi setiap n, tentukan limitnya dalam norma supremum dan periksa apakah limit itu berada di c_0.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas ketertutupan c dan c_0 di l^∞; Buku 01 membahas metrik dasar, Buku 02 membahas terbuka dan tertutup, Buku 03 membahas kontinuitas dan barisan, Buku 20 membahas titik tetap kontraktif, sedangkan Calculus Buku 39 membahas konstruksi real.</p>

  <h4>Keterkaitan</h4>
  <p>Karena l^∞ lengkap dan c serta c_0 tertutup di dalamnya, kedua subruang itu juga lengkap dengan metrik terinduksi.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap limit koordinat dari barisan di c_0 harus berada di c_0 tanpa memastikan konvergensi supremum mencampuradukkan konvergensi titik demi titik dengan konvergensi seragam.</p>
  </details>

  <details>
  <summary><h3>E. Ketaklengkapan subruang c_00 (barisan berdukungan hingga)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memperlihatkan bahwa barisan berdukungan hingga tidak lengkap ketika menggunakan metrik supremum yang diwarisi dari l^∞.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan ketaklengkapan c_00 dengan membangun barisan Cauchy yang limit supremumnya tidak berdukungan hingga.</p>

  <h4>Poin bahasan</h4>
  <p>c_00 memuat barisan yang hanya memiliki sejumlah berhingga koordinat tak nol dan merupakan subruang dari l^∞. Truncation barisan tak hingga memberi barisan Cauchy dalam norma supremum yang limitnya tidak berada di c_00, sehingga subruang ini tidak lengkap (Carothers, 2000; Ó Searcóid, 2006).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>c_00={x∈l^∞: terdapat N sehingga x_n=0 untuk semua n lebih dari N}, dengan metrik terinduksi d∞(x,y)=sup n≥1 |x_n−y_n|; kelengkapan c_00 dinilai terhadap metrik ini.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tetapkan a_n=1/n dan a^(k)_n=1/n jika n≤k, serta a^(k)_n=0 jika n lebih dari k; (2) untuk j≥k, ||a^(j)−a^(k)||∞=1/(k+1); (3) a^(k) menuju a dalam norma supremum karena ||a−a^(k)||∞=1/(k+1), tetapi a bukan anggota c_00.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk k=2, a^(2)=(1, 1/2, 0, 0, ...), sedangkan limitnya a=(1, 1/2, 1/3, 1/4, ...); jarak a dengan a^(2) adalah 1/3 dan secara umum jarak dengan a^(k) adalah 1/(k+1). Latihan: Hitung d∞(a^(3),a^(5)) untuk truncation barisan a_n=1/n.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membatasi ketaklengkapan pada c_00 dengan metrik supremum; Buku 01 membahas metrik dasar, Buku 02 membahas terbuka dan tertutup, Buku 03 membahas kontinuitas dan barisan, Buku 20 membahas titik tetap kontraktif, sedangkan Calculus Buku 39 membahas konstruksi real.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh ini menegaskan bahwa subruang dari ruang lengkap tidak harus lengkap jika subruang tersebut tidak tertutup.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut a^(k) konvergen dalam c_00 hanya karena semua sukunya berada di c_00 mengabaikan bahwa limitnya a memiliki dukungan tak hingga.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Ruang Banach dan Deret Konvergen Mutlak</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas kelengkapan ruang bernorma melalui barisan Cauchy dan deret yang jumlah norma sukunya konvergen. Penerapannya mencakup ruang l^1, ruang fungsi kontinu, dan ruang operator linear terbatas.</p>

  <details>
  <summary><h3>A. Definisi ruang bernorma lengkap (ruang Banach)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa hubungan antara norma, barisan Cauchy, dan keberadaan limit di dalam ruang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengenali ruang Banach dengan menguji apakah setiap barisan Cauchy dalam norma memiliki limit di ruang yang sama.</p>

  <h4>Poin bahasan</h4>
  <p>Kelengkapan ruang bernorma berarti setiap barisan Cauchy menurut metrik yang diturunkan dari normanya konvergen ke anggota ruang tersebut (Sutherland, 2009). Gagasan ini merupakan penerapan kelengkapan ruang metrik pada metrik yang berasal dari norma (Munkres, 2000, §43).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ruang bernorma (X, ||·||) disebut Banach jika untuk setiap barisan (x_n) di X yang memenuhi: untuk setiap ε lebih dari 0 terdapat N sehingga m,n ≥ N mengakibatkan ||x_m − x_n|| kurang dari ε, terdapat x di X dengan ||x_n − x|| → 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Definisikan d(x,y) = ||x − y||. (2) Barisan Cauchy dalam X memenuhi: untuk setiap ε lebih dari 0, terdapat N sehingga m,n ≥ N mengakibatkan d(x_m,x_n) kurang dari ε. (3) X Banach jika setiap barisan demikian mempunyai x di X dengan d(x_n,x) → 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: R dengan norma |·| lengkap; barisan x_n = 1/n memenuhi |x_n − 0| = 1/n → 0 dan limitnya berada di R. Latihan: Untuk barisan y_n = 2 + 1/n di R, tentukan limitnya dan nilai |y_5 − limit|.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini memakai metrik dan norma sebagai prasyarat (Buku 01 = metrik dasar; Buku 02 = terbuka/tertutup; Buku 03 = kontinuitas/barisan; Buku 20 = titik tetap kontraktif; Calculus Buku 39 = konstruksi real), tanpa mengembangkan pembuktian konstruksi bilangan real.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep ini memperluas pembahasan barisan Cauchy pada ruang metrik menjadi kelengkapan yang kompatibel dengan operasi linear.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang umum ialah menyebut ruang bernorma lengkap hanya karena setiap barisan konvergen di ruang itu memenuhi kriteria Cauchy.</p>
  </details>

  <details>
  <summary><h3>B. Uji kelengkapan melalui konvergensi deret: ∑ ||x_n|| konvergen ⇒ ∑ x_n konvergen</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa bagaimana kelengkapan ruang menjamin konvergensi deret vektor ketika deret norma sukunya konvergen.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan bahwa jumlah parsial deret vektor konvergen dengan menunjukkan bahwa jumlah parsial itu membentuk barisan Cauchy.</p>

  <h4>Poin bahasan</h4>
  <p>Jika X Banach dan ∑ ||x_n|| konvergen, maka deret jumlah parsial ∑ x_n konvergen di X karena ekor jumlah parsialnya dibatasi oleh ekor deret norma (Sutherland, 2009). Prinsip ini menggunakan kriteria Cauchy dan kelengkapan ruang metrik, bukan sekadar konvergensi setiap suku x_n ke nol (Munkres, 2000, §43).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Deret ∑ x_n di ruang bernorma X konvergen jika jumlah parsial s_N = ∑_{n=1}^N x_n konvergen dalam norma ke suatu s di X; deretnya konvergen mutlak jika deret bilangan ∑_{n=1}^∞ ||x_n|| konvergen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil m lebih dari n, sehingga ||s_m − s_n|| = ||∑_{k=n+1}^m x_k||. (2) Gunakan ||s_m − s_n|| ≤ ∑_{k=n+1}^m ||x_k||. (3) Karena ekor deret norma menuju nol, (s_N) Cauchy; kelengkapan X memberikan limit s di X.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di R, deret x_n = 1/2^n untuk n ≥ 1 memenuhi ∑_{n=1}^∞ |x_n| = 1, sehingga ∑_{n=1}^∞ x_n = 1. Latihan: Hitung jumlah deret x_n = 1/3^n untuk n ≥ 1 dan pastikan jumlah deret normanya berhingga.</p>

  <h4>Batas Cakupan</h4>
  <p>Uji ini tidak menyatakan bahwa setiap deret konvergen di ruang bernorma konvergen mutlak (Buku 01 = metrik dasar; Buku 02 = terbuka/tertutup; Buku 03 = kontinuitas/barisan; Buku 20 = titik tetap kontraktif; Calculus Buku 39 = konstruksi real).</p>

  <h4>Keterkaitan</h4>
  <p>Hasil ini menjadi alat utama untuk membuktikan kelengkapan ruang fungsi dan ruang operator pada subbab berikutnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang umum ialah mengabaikan asumsi bahwa X Banach, padahal kriteria jumlah norma yang konvergen sendiri hanya menjamin jumlah parsial Cauchy.</p>
  </details>

  <details>
  <summary><h3>C. Aplikasi uji deret mutlak pada l^1 dan C([a, b])</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa penggunaan uji deret mutlak pada ruang barisan jumlah mutlak dan ruang fungsi kontinu dengan norma supremum.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menguji konvergensi mutlak pada l^1 dan C([a, b]) menggunakan norma masing-masing.</p>

  <h4>Poin bahasan</h4>
  <p>Pada l^1, norma suatu barisan adalah jumlah nilai mutlak koordinatnya, sedangkan pada C([a,b]) norma supremumnya mengukur batas seragam fungsi pada interval tertutup terbatas (Ó Searcóid, 2006). Kelengkapan kedua ruang tersebut memungkinkan penerapan uji deret mutlak untuk memperoleh limit yang tetap berada dalam ruang terkait (Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>l^1 = {(a_k): ∑_{k=1}^∞ |a_k| kurang dari tak hingga} dengan ||a||_1 = ∑_{k=1}^∞ |a_k|; C([a,b]) adalah ruang fungsi kontinu bernilai real pada [a,b] dengan ||f||_∞ = sup_{t∈[a,b]} |f(t)|.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Untuk a di l^1, hitung ||a||_1 = ∑_{k=1}^∞ |a_k|. (2) Untuk f di C([a,b]), hitung ||f||_∞ = sup_{t∈[a,b]} |f(t)|. (3) Jika jumlah norma suku suatu deret berhingga, gunakan kelengkapan ruang terkait untuk menyimpulkan konvergensi deret di ruang itu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C([0,1]), ambil f_n(t) = t^n/3^n untuk n ≥ 1; ||f_n||_∞ = 1/3^n, sehingga jumlah norma adalah 1/2 dan deret fungsi konvergen seragam ke f(t) = t/(3 − t). Latihan: Pada l^1, tentukan norma barisan a = (1/2, 1/4, 1/8, 0, 0, …).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memakai kelengkapan l^1 dan C([a,b]) sebagai hasil ruang fungsi tertentu, bukan membahas seluruh ruang fungsi atau ruang distribusi (Buku 01 = metrik dasar; Buku 02 = terbuka/tertutup; Buku 03 = kontinuitas/barisan; Buku 20 = titik tetap kontraktif; Calculus Buku 39 = konstruksi real).</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan pada C([a,b]) berkaitan dengan konvergensi seragam fungsi yang dibahas dalam topologi metrik.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang umum ialah menganggap konvergensi titik demi titik deret fungsi sudah cukup untuk menerapkan uji deret mutlak dalam norma supremum.</p>
  </details>

  <details>
  <summary><h3>D. Kelengkapan ruang operator linear terbatas L(X, Y) jika Y Banach</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa kelengkapan ruang operator dengan norma operator saat ruang kodomainnya Banach.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan mengapa barisan Cauchy operator memiliki limit operator terbatas apabila ruang kodomain lengkap.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk ruang bernorma X dan Y, norma operator terbatas T adalah sup_{||x||≤1} ||Tx||; jika Y Banach, setiap barisan Cauchy dalam norma ini memiliki limit operator yang masih terbatas (Ó Searcóid, 2006). Bukti mengonstruksi limit pada setiap x di X dan menggunakan batas seragam norma operator untuk menunjukkan keterbatasan limit tersebut (Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>L(X,Y) adalah himpunan pemetaan linear terbatas dari X ke Y dengan ||T|| = sup_{||x||≤1} ||Tx||; T_n konvergen ke T dalam norma operator jika ||T_n − T|| → 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil barisan Cauchy (T_n) di L(X,Y); untuk setiap x di X, berlaku ||T_nx − T_mx|| ≤ ||T_n − T_m|| ||x||. (2) Kelengkapan Y memberikan T(x) = lim_{n→∞} T_nx. (3) Limit T linear dan terbatas, serta ||T_n − T|| → 0, sehingga L(X,Y) Banach.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ambil X = Y = R dan T_n(x) = (1 − 1/2^n)x untuk n ≥ 1; operator identitas I memenuhi ||T_n − I|| = 1/2^n, sehingga T_n konvergen ke I dalam norma operator. Latihan: Untuk S_n(x) = (2 + 1/3^n)x pada R, hitung ||S_n − S|| jika S(x) = 2x.</p>

  <h4>Batas Cakupan</h4>
  <p>Hasil ini mensyaratkan Y Banach dan tidak menyatakan bahwa X harus lengkap (Buku 01 = metrik dasar; Buku 02 = terbuka/tertutup; Buku 03 = kontinuitas/barisan; Buku 20 = titik tetap kontraktif; Calculus Buku 39 = konstruksi real).</p>

  <h4>Keterkaitan</h4>
  <p>Ruang operator Banach menyediakan kerangka untuk kajian operator linear dalam analisis fungsional.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang umum ialah menukar syarat kelengkapan kodomain Y dengan kelengkapan domain X dalam teorema ini.</p>
  </details>

  <details>
  <summary><h3>E. Batas cakupan terhadap analisis fungsional lanjut</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menetapkan batas pembahasan agar hasil kelengkapan tidak disamakan dengan teorema analisis fungsional yang lebih lanjut.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membedakan konsekuensi kelengkapan yang telah dibuktikan dari teorema yang memerlukan hipotesis dan perangkat tambahan.</p>

  <h4>Poin bahasan</h4>
  <p>Kelengkapan dan konvergensi deret mutlak yang dibahas di sini tidak dengan sendirinya membuktikan teorema Hahn–Banach atau prinsip pemetaan terbuka. Hasil tersebut memerlukan argumen dan asumsi tambahan yang berada di luar cakupan pembahasan metrik ini (Carothers, 2000; Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam bab ini, hasil yang dicakup adalah definisi ruang Banach, uji konvergensi deret dengan jumlah norma berhingga, contoh kelengkapan ruang tertentu, dan kelengkapan L(X,Y) ketika Y Banach.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Jika X Banach dan ∑ ||x_n|| berhingga, maka ∑ x_n konvergen di X. (2) Jika Y Banach, maka L(X,Y) Banach untuk setiap ruang bernorma X. (3) Kedua implikasi ini tidak menyimpulkan teorema Hahn–Banach atau prinsip pemetaan terbuka.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di R^2 dengan norma Euclid, v_n = (1/n, 1/n) memenuhi ||v_n|| = √2/n → 0, sehingga v_n konvergen ke (0,0); fakta ini saja tidak membuktikan teorema Hahn–Banach. Latihan: Untuk w_n = (1/n, 2/n) di R^2, hitung limit w_n dan norma ||w_n||.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini tidak membahas teorema Hahn–Banach, prinsip pemetaan terbuka, atau prinsip grafik tertutup (Buku 01 = metrik dasar; Buku 02 = terbuka/tertutup; Buku 03 = kontinuitas/barisan; Buku 20 = titik tetap kontraktif; Calculus Buku 39 = konstruksi real).</p>

  <h4>Keterkaitan</h4>
  <p>Hasil bab ini menjadi prasyarat bagi studi lanjutan tentang operator terbatas dan teorema-teorema utama analisis fungsional.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang umum ialah menyimpulkan bahwa setiap operator linear terbatas bersifat surjektif hanya karena domain dan kodomainnya Banach.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Himpunan Tak Padat di Mana-Mana dan Ruang Baire</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkaji himpunan tak padat di mana-mana, dua bentuk Teorema Kategori Baire, serta akibatnya bagi himpunan kategori pertama dan kedua. Pembuktian menggunakan kelengkapan ruang metrik melalui teorema irisan Cantor.</p>

  <details>
  <summary><h3>A. Definisi himpunan tak padat di mana-mana (nowhere dense) dan terbuka padat</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa hubungan antara interior penutupan suatu himpunan dan sifat kepadatan himpunan terbuka.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan apakah suatu himpunan tak padat di mana-mana dan apakah suatu himpunan terbuka padat.</p>

  <h4>Poin bahasan</h4>
  <p>Himpunan A disebut tak padat di mana-mana apabila penutupannya tidak memiliki interior, sedangkan himpunan G padat apabila penutupannya sama dengan seluruh ruang (Munkres, 2000, §17; Sutherland, 2009). Himpunan terbuka padat menggabungkan kedua sifat tersebut, tetapi tidak harus sama dengan seluruh ruang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam ruang topologis X, A ⊆ X tak padat di mana-mana jika int(cl(A)) = ∅; G ⊆ X padat jika cl(G) = X, dan terbuka padat jika G terbuka serta cl(G) = X.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung cl(A). (2) Periksa apakah int(cl(A)) = ∅. (3) Untuk G, periksa keterbukaan dan apakah cl(G) = X.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di R dengan metrik biasa, A = {0} tak padat di mana-mana karena cl(A) = {0} dan int({0}) = ∅; G = R \ {0} terbuka padat karena cl(G) = R. Latihan: Tentukan apakah {2} tak padat di mana-mana dalam R dan apakah R \ {2} terbuka padat.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini memakai konsep topologi yang diasumsikan dari Buku 02 tentang himpunan terbuka dan tertutup, bukan mengulang metrik dasar Buku 01, kontinuitas dan barisan Buku 03, titik tetap kontraktif Buku 20, ataupun konstruksi real Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Sifat tak padat di mana-mana menjadi dasar untuk merumuskan himpunan kategori pertama dan teorema Baire pada subbab berikutnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyamakan tak padat di mana-mana dengan himpunan yang interiornya kosong, padahal yang harus diperiksa adalah interior penutupannya.</p>
  </details>

  <details>
  <summary><h3>B. Pernyataan Teorema Kategori Baire dalam dua bentuk ekuivalen</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa dua formulasi Teorema Kategori Baire untuk ruang metrik lengkap.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menyatakan dan menghubungkan formulasi irisan terbuka padat dengan formulasi gabungan himpunan tak padat di mana-mana.</p>

  <h4>Poin bahasan</h4>
  <p>Setiap ruang metrik lengkap adalah ruang Baire: irisan terhitung himpunan terbuka padat tetap padat (Munkres, 2000, §43 dan §48). Secara ekuivalen, ruang tersebut tidak dapat ditulis sebagai gabungan terhitung himpunan tak padat di mana-mana, sebagaimana formulasi ruang Baire dalam Munkres (2000, §48).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ruang X disebut ruang Baire jika setiap irisan terhitung himpunan terbuka padat di X padat; secara ekuivalen, setiap gabungan terhitung himpunan tak padat di mana-mana memiliki interior kosong.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil himpunan terbuka padat G₁, G₂, …. (2) Dalam ruang Baire, cl(⋂ₙGₙ) = X. (3) Secara ekuivalen, jika Aₙ tak padat di mana-mana, maka int(⋃ₙAₙ) = ∅.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada R, setiap Gₙ = R \ {n} terbuka padat; irisannya adalah R \ {1, 2, 3, …}, yang padat dalam R. Latihan: Untuk n bilangan bulat positif, ambil Gₙ = R \ {1/n}; nyatakan irisan seluruh Gₙ.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menyatakan akibat kelengkapan yang relevan bagi Buku 04, tanpa mengulang metrik dasar Buku 01, topologi terbuka dan tertutup Buku 02, kontinuitas dan barisan Buku 03, titik tetap kontraktif Buku 20, atau konstruksi real Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Kedua formulasi ini menghubungkan kelengkapan ruang metrik dengan pembahasan himpunan kategori pada subbab D.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menganggap Teorema Baire menyatakan irisan terbuka padat sama dengan seluruh ruang, padahal kesimpulannya hanya bahwa irisan itu padat.</p>
  </details>

  <details>
  <summary><h3>C. Bukti Teorema Kategori Baire menggunakan Teorema Irisan Cantor</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa pembuktian kepadatan irisan terhitung himpunan terbuka padat melalui bola tertutup bersarang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membangun bola tertutup bersarang dengan diameter menuju nol dan menggunakan kelengkapan untuk memperoleh titik dalam irisan yang dimaksud.</p>

  <h4>Poin bahasan</h4>
  <p>Mulai dari sebarang himpunan terbuka tak kosong U dan himpunan terbuka padat Gₙ, bola tertutup dapat dipilih bersarang sehingga bola ke-n berada dalam U ∩ G₁ ∩ … ∩ Gₙ dan diameternya menuju nol (Munkres, 2000, §43 dan §48). Teorema irisan Cantor pada ruang lengkap menjamin bahwa bola-bola tersebut memiliki titik bersama, sehingga U beririsan dengan ⋂ₙGₙ dan irisan itu padat.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam ruang metrik lengkap, jika F₁ ⊇ F₂ ⊇ … adalah himpunan tertutup tak kosong dan diam(Fₙ) menuju nol, maka ⋂ₙFₙ berisi tepat satu titik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pilih bola tertutup B₁ di dalam U ∩ G₁ dengan jari-jari paling besar 1/2. (2) Pilih Bₙ₊₁ di dalam int(Bₙ) ∩ Gₙ₊₁ dengan jari-jari paling besar 1/2ⁿ⁺¹. (3) Teorema irisan Cantor memberi x ∈ ⋂ₙBₙ, sehingga x ∈ U ∩ ⋂ₙGₙ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam R, ambil U = (0, 1) dan Gₙ = R \ {n}; bola tertutup bersarang yang dipilih di dalam U dan menghindari titik n pada tahap ke-n memiliki titik irisan, sehingga U beririsan dengan ⋂ₙGₙ. Latihan: Dalam R, mulai dari U = (2, 3) dan Gₙ = R \ {n}; tentukan satu titik yang berada dalam U ∩ ⋂ₙGₙ.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti ini berfokus pada peran kelengkapan Buku 04, bukan mengulang metrik dasar Buku 01, keterbukaan dan ketertutupan Buku 02, kontinuitas dan barisan Buku 03, titik tetap kontraktif Buku 20, ataupun konstruksi real Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Argumen bola bersarang menerapkan teorema irisan Cantor dan menjelaskan mekanisme di balik formulasi Teorema Baire pada subbab B.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah memakai kelengkapan tanpa memastikan bola-bola tertutup bersarang dan diameternya menuju nol.</p>
  </details>

  <details>
  <summary><h3>D. Contoh himpunan kategori pertama (Q) dan kedua (R, [0, 1])</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menggolongkan bilangan rasional sebagai himpunan kategori pertama serta R dan [0, 1] sebagai himpunan kategori kedua dalam topologi relatif masing-masing.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membedakan kategori pertama dan kedua serta memverifikasi penggolongan contoh pada ruang metrik lengkap.</p>

  <h4>Poin bahasan</h4>
  <p>Q adalah gabungan terhitung singleton {q}, dan setiap singleton tersebut tak padat di mana-mana dalam R; karena itu Q berkategori pertama di R (Munkres, 2000, §48; Sutherland, 2009). Ruang R dan [0, 1] lengkap serta tak kosong, sehingga Teorema Baire memastikan keduanya bukan kategori pertama dalam dirinya sendiri.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>A ⊆ X berkategori pertama jika A merupakan gabungan terhitung himpunan tak padat di mana-mana dalam X; A berkategori kedua jika A tidak berkategori pertama dalam X.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tuliskan Q = ⋃ₙ₌₁∞{qₙ}, dengan (qₙ) suatu enumerasi Q. (2) Setiap {qₙ} tak padat di mana-mana dalam R. (3) Maka Q berkategori pertama di R, sedangkan R dan [0, 1] berkategori kedua dalam dirinya sendiri.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Enumerasi Q dapat dimulai dengan q₁ = 0, q₂ = 1, q₃ = −1, q₄ = 1/2, dan q₅ = −1/2; gabungan lima singleton pertama adalah {−1, −1/2, 0, 1/2, 1}. Latihan: Tentukan gabungan lima singleton pertama jika enumerasi dimulai dengan 0, 1, −1, 1/2, −1/2, 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Penggolongan ini menggunakan kelengkapan Buku 04 dan konsep topologi dari Buku 02, tanpa mengulang metrik dasar Buku 01, kontinuitas dan barisan Buku 03, titik tetap kontraktif Buku 20, atau konstruksi real Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh ini memperlihatkan bahwa himpunan padat seperti Q tetap dapat berkategori pertama, sementara Teorema Baire memberi kategori kedua bagi ruang lengkap.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyimpulkan bahwa Q berkategori kedua di R karena Q padat, padahal kepadatan tidak mencegah suatu himpunan menjadi kategori pertama.</p>
  </details>

  <details>
  <summary><h3>E. Aplikasi: ketakterhinggaan tak terhitung pada ruang lengkap tanpa titik terisolasi</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menggunakan Teorema Baire untuk menunjukkan bahwa ruang metrik lengkap tak kosong tanpa titik terisolasi tidak terhitung.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menyusun kontradiksi dari anggapan bahwa ruang lengkap tanpa titik terisolasi dapat dihitung.</p>

  <h4>Poin bahasan</h4>
  <p>Jika X memiliki titik terisolasi, singleton titik tersebut terbuka dan tidak tak padat di mana-mana; tanpa titik terisolasi, setiap singleton tertutup dengan interior kosong (Munkres, 2000, §17 dan §48). Andaikan X terhitung, X menjadi gabungan terhitung singleton tak padat di mana-mana, bertentangan dengan Teorema Baire karena X lengkap dan tak kosong (Munkres, 2000, §43 dan §48).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik x ∈ X disebut terisolasi jika {x} terbuka di X; ruang metrik X tanpa titik terisolasi memenuhi int({x}) = ∅ untuk setiap x ∈ X.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Andaikan X terhitung dan tak kosong, sehingga X = ⋃ₓ∈X{x}. (2) Karena tidak ada titik terisolasi, setiap {x} tak padat di mana-mana. (3) Teorema Baire melarang X menjadi gabungan terhitung himpunan tak padat di mana-mana, sehingga X tidak terhitung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>R dengan metrik biasa lengkap dan tanpa titik terisolasi; untuk setiap x ∈ R, setiap lingkungan terbuka x memuat titik selain x, sehingga R tidak terhitung menurut argumen Teorema Baire. Latihan: Periksa apakah ruang [0, 1] dengan metrik biasa memenuhi kedua hipotesis tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi ini membahas akibat kelengkapan Buku 04, bukan mengulang metrik dasar Buku 01, topologi terbuka dan tertutup Buku 02, kontinuitas dan barisan Buku 03, titik tetap kontraktif Buku 20, ataupun konstruksi real Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Hasil ini menerapkan definisi titik terisolasi dari topologi dan kriteria kategori kedua untuk memperoleh kesimpulan tentang kardinalitas ruang.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah mengabaikan syarat tak kosong atau menyimpulkan ketakterhitungan tanpa terlebih dahulu membuktikan bahwa setiap singleton tak padat di mana-mana.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Aplikasi Klasik Teorema Kategori Baire</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan teorema kategori Baire pada struktur himpunan real, fungsi kontinu, dan ruang Banach. Bab ini juga memperkenalkan kaitan teorema tersebut dengan Prinsip Keterbatasan Seragam.</p>

  <details>
  <summary><h3>A. Pembuktian himpunan irasional bukan gabungan terhitung himpunan tertutup (F_σ)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa mengapa himpunan irasional tidak dapat ditulis sebagai gabungan terhitung himpunan tertutup di R.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menggunakan argumen kategori Baire untuk membedakan representasi F_σ dari representasi G_δ.</p>

  <h4>Poin bahasan</h4>
  <p>Jika R\Q merupakan F_σ di R, maka Q menjadi G_δ, yakni irisan terhitung himpunan terbuka; argumen interval bersarang yang menghindari enumerasi Q menunjukkan bahwa Q bukan G_δ di R (Munkres, 2000, §48). Konsekuensinya, himpunan irasional bukan F_σ di R, meskipun himpunan itu merupakan irisan terhitung himpunan terbuka (Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>F_σ di R berarti himpunan yang berbentuk gabungan terhitung himpunan tertutup di R; G_δ berarti irisan terhitung himpunan terbuka di R; R\Q = {x ∈ R : x bukan anggota Q}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Andaikan R\Q = gabungan F_n untuk n ∈ N, dengan setiap F_n tertutup. (2) Maka Q = irisan (R\F_n), sehingga Q adalah G_δ. (3) Kontradiksi dengan fakta bahwa Q bukan G_δ di R.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk setiap bilangan bulat n, himpunan {n} tertutup dan berinterior kosong, sehingga Z = gabungan {n} untuk n ∈ Z merupakan F_σ; ini tidak menyatakan bahwa R\Q adalah F_σ. Latihan: Nyatakan himpunan bilangan genap sebagai gabungan terhitung himpunan tertutup, lalu tentukan apakah gabungan itu padat di R.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membatasi pembahasan pada kategori himpunan di R, bukan pengembangan metrik dasar (Buku 01), teori terbuka dan tertutup (Buku 02), kontinuitas dan barisan (Buku 03), titik tetap kontraktif (Buku 20), atau konstruksi real (Calculus Buku 39).</p>

  <h4>Keterkaitan</h4>
  <p>Hasil ini menghubungkan sifat F_σ dan G_δ dari topologi R dengan teorema kategori Baire yang dibahas dalam bab ini.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyimpulkan bahwa setiap gabungan terhitung himpunan tertutup pasti bukan seluruh R, padahal kesimpulan khusus tentang R\Q memerlukan argumen bahwa Q bukan G_δ.</p>
  </details>

  <details>
  <summary><h3>B. Keberadaan fungsi kontinu yang tidak terdiferensialkan di mana-mana (gambaran Baire)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan gambaran argumen kategori untuk memperoleh fungsi kontinu yang tidak memiliki turunan di titik mana pun.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan peran ruang fungsi lengkap dan himpunan terbuka padat dalam argumen keberadaan fungsi tersebut.</p>

  <h4>Poin bahasan</h4>
  <p>Dalam ruang Banach C([0,1]) dengan norma supremum, argumen kategori dapat menunjukkan bahwa himpunan fungsi kontinu yang tidak terdiferensialkan di mana pun merupakan residual, yaitu memuat irisan terhitung himpunan terbuka padat (Munkres, 2000, §48). Pernyataan ini merupakan gambaran teorema keberadaan dan tidak dengan sendirinya memberikan satu rumus eksplisit bagi fungsi tersebut (Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Norma supremum pada C([0,1]) didefinisikan oleh ||f||∞ = sup{|f(x)| : x ∈ [0,1]}; himpunan residual memuat irisan terhitung himpunan terbuka padat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil ruang lengkap X = C([0,1]) dengan norma ||·||∞. (2) Bentuk himpunan terbuka padat U_n yang menyatakan adanya osilasi kemiringan pada skala yang cukup kecil di sekitar setiap titik. (3) Teorema Baire memberi bahwa irisan U_n padat dan tidak kosong; anggota irisan yang dibangun dengan kondisi semua titik ini tidak terdiferensialkan di mana pun.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Fungsi f(x) = |x| kontinu pada [-1,1], tetapi tidak terdiferensialkan di x = 0 karena hasil bagi selisih dari kanan bernilai 1 dan dari kiri bernilai -1; contoh ini hanya menunjukkan kegagalan terdiferensialkan di satu titik, bukan di semua titik. Latihan: Hitung hasil bagi selisih kanan dan kiri fungsi g(x) = |x - 2| di x = 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memberi gambaran kategori bagi keberadaan fungsi, bukan metrik dasar (Buku 01), teori terbuka dan tertutup (Buku 02), teori kontinuitas dan barisan (Buku 03), titik tetap kontraktif (Buku 20), atau konstruksi real (Calculus Buku 39).</p>

  <h4>Keterkaitan</h4>
  <p>Kelengkapan ruang fungsi yang digunakan di sini menghubungkan teorema kategori Baire dengan teori ruang Banach dalam analisis fungsional.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menganggap contoh |x| sudah membuktikan keberadaan fungsi yang tidak terdiferensialkan di setiap titik, padahal contoh itu hanya gagal terdiferensialkan di satu titik.</p>
  </details>

  <details>
  <summary><h3>C. Mengapa R bukan gabungan terhitung selang tertutup berinterior kosong</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menggunakan kelengkapan R untuk menolak penutupan R oleh gabungan terhitung selang tertutup berinterior kosong.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menerapkan teorema kategori Baire untuk membuktikan bahwa suatu ruang lengkap bukan gabungan terhitung himpunan tertutup nowhere dense.</p>

  <h4>Poin bahasan</h4>
  <p>Karena R lengkap, teorema kategori Baire menyatakan bahwa R tidak dapat menjadi gabungan terhitung himpunan tertutup yang masing-masing berinterior kosong (Munkres, 2000, §§43, 48). Setiap selang tertutup berinterior kosong adalah himpunan tertutup nowhere dense, sehingga klaim tersebut langsung mengikuti (Ó Searcóid, 2006).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Selang tertutup berinterior kosong di R adalah himpunan [a,b] dengan a = b; secara umum, himpunan tertutup F nowhere dense jika interior penutupannya kosong.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Andaikan R = gabungan F_n, dengan setiap F_n tertutup dan berinterior kosong. (2) Maka setiap R\F_n terbuka dan padat di R. (3) Teorema Baire menyatakan irisan semua R\F_n padat, tetapi irisan itu sama dengan R\R = ∅, kontradiksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Setiap {n}, untuk n ∈ Z, adalah selang tertutup [n,n] berinterior kosong, dan gabungan semua {n} adalah Z, bukan R; misalnya 1/2 tidak berada di Z. Latihan: Tentukan apakah gabungan [n,n] untuk n ∈ Z memuat bilangan 3/2.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas penerapan kelengkapan R pada kategori, bukan metrik dasar (Buku 01), teori terbuka dan tertutup (Buku 02), kontinuitas dan barisan (Buku 03), titik tetap kontraktif (Buku 20), atau konstruksi real (Calculus Buku 39).</p>

  <h4>Keterkaitan</h4>
  <p>Argumen ini merupakan bentuk langsung teorema kategori Baire untuk ruang lengkap dan menjadi pola bagi penerapannya pada ruang Banach.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyamakan selang tertutup berinterior kosong dengan selang tertutup tak degenerat, padahal setiap [a,b] dengan a kurang dari b memiliki interior tidak kosong.</p>
  </details>

  <details>
  <summary><h3>D. Keterbatasan basis Hamel berhingga/terhitung pada ruang Banach tak berhingga</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membuktikan bahwa ruang Banach berdimensi tak berhingga tidak memiliki basis Hamel berhingga ataupun terhitung.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menggunakan sifat tertutup subruang berdimensi hingga dan teorema Baire untuk menolak basis Hamel terhitung.</p>

  <h4>Poin bahasan</h4>
  <p>Jika ruang Banach berdimensi tak berhingga memiliki basis Hamel terhitung, ruang itu menjadi gabungan terhitung rentang hingga dari anggota basis tersebut. Setiap rentang hingga tertutup dan berinterior kosong, sehingga gabungan itu bertentangan dengan teorema kategori Baire (Munkres, 2000, §§43, 48; Carothers, 2000).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Basis Hamel B bagi ruang vektor X adalah himpunan vektor bebas linear yang setiap x ∈ X dapat ditulis sebagai kombinasi linear hingga anggota B; span{v_1,…,v_n} adalah himpunan semua kombinasi linear hingga v_1,…,v_n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Andaikan B = {b_1,b_2,…} adalah basis Hamel bagi ruang Banach X berdimensi tak berhingga. (2) Tetapkan X_n = span{b_1,…,b_n}; setiap X_n tertutup dan berinterior kosong. (3) Karena X = gabungan X_n, teorema Baire memberi kontradiksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ruang ℓ² berdimensi tak berhingga karena vektor e_n, yang bernilai 1 pada koordinat ke-n dan 0 pada koordinat lainnya, bebas linear untuk setiap n; maka ℓ² tidak memiliki basis Hamel terhitung. Latihan: Tunjukkan bahwa e_1, e_2, e_3 bebas linear di ℓ².</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membatasi diri pada dimensi Hamel ruang Banach, bukan metrik dasar (Buku 01), teori terbuka dan tertutup (Buku 02), kontinuitas dan barisan (Buku 03), titik tetap kontraktif (Buku 20), atau konstruksi real (Calculus Buku 39).</p>

  <h4>Keterkaitan</h4>
  <p>Hasil ini membedakan basis Hamel dari basis ortonormal yang digunakan dalam analisis ruang Hilbert.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyimpulkan bahwa tidak adanya basis Hamel terhitung berarti ruang tersebut tidak mempunyai basis Hamel, padahal teorema hanya menolak basis yang berhingga atau terhitung.</p>
  </details>

  <details>
  <summary><h3>E. Pengantar hubungan Baire terhadap Prinsip Keterbatasan Seragam</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memperkenalkan cara teorema kategori Baire menghasilkan Prinsip Keterbatasan Seragam bagi keluarga operator linear kontinu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menyatakan hipotesis dan kesimpulan Prinsip Keterbatasan Seragam serta mengenali peran kelengkapan domainnya.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk keluarga operator linear kontinu T_i dari ruang Banach X ke ruang bernorma Y, keterbatasan titik demi titik, yaitu sup_i ||T_i x|| kurang dari tak hingga untuk setiap x ∈ X, mengakibatkan sup_i ||T_i|| kurang dari tak hingga. Pembuktiannya memakai himpunan tertutup E_n = {x ∈ X : sup_i ||T_i x|| ≤ n} dan teorema kategori Baire untuk memperoleh batas seragam pada suatu bola (Munkres, 2000, §48; Carothers, 2000).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Norma operator ||T|| = sup{||Tx|| : x ∈ X, ||x|| ≤ 1}; keluarga {T_i} terbatas titik demi titik jika untuk setiap x ∈ X terdapat C_x hingga dengan ||T_i x|| ≤ C_x untuk semua i.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Definisikan E_n = irisan_i {x ∈ X : ||T_i x|| ≤ n}; setiap E_n tertutup dan X = gabungan E_n. (2) Teorema Baire memberi E_n yang memuat bola B(x_0,r). (3) Untuk ||h|| ≤ r, diperoleh ||T_i h|| ≤ 2n, sehingga ||T_i|| ≤ 2n/r untuk semua i.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk X = R dan T_n(x) = x/n, berlaku sup_n |T_n(x)| = |x| untuk setiap x, sedangkan ||T_n|| = 1/n; jadi keluarga ini terbatas titik demi titik dan norma operatornya terbatas, dengan sup_n ||T_n|| = 1. Latihan: Untuk S_n(x) = x/(n+1) pada R, hitung ||S_1|| dan sup_n ||S_n||.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memperkenalkan satu aplikasi analisis fungsional, bukan metrik dasar (Buku 01), teori terbuka dan tertutup (Buku 02), kontinuitas dan barisan (Buku 03), titik tetap kontraktif (Buku 20), atau konstruksi real (Calculus Buku 39).</p>

  <h4>Keterkaitan</h4>
  <p>Prinsip Keterbatasan Seragam merupakan aplikasi teorema kategori Baire yang menjadi salah satu teorema dasar analisis fungsional.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menghilangkan asumsi bahwa domain X lengkap, padahal kelengkapan itulah yang memungkinkan penerapan teorema kategori Baire.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Keterbatasan Total dan Hubungan dengan Kekompakan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas keterbatasan total melalui jaring berhingga dan hubungannya dengan kekompakan pada ruang metrik. Perhatian khusus diberikan pada perbedaan keterbatasan biasa dan keterbatasan total di ruang berdimensi tak berhingga.</p>

  <details>
  <summary><h3>A. Definisi himpunan terbatas total (totally bounded) dan ε-net berhingga</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa definisi keterbatasan total dan cara menutup himpunan dengan bola-bola berjari-jari kecil.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan apakah suatu himpunan memiliki jaring berhingga untuk setiap skala positif.</p>

  <h4>Poin bahasan</h4>
  <p>Keterbatasan total menuntut penutupan oleh sejumlah berhingga bola terbuka berjari-jari ε untuk setiap ε positif, bukan hanya untuk satu skala tertentu. Pusat bola dapat dipilih di ruang ambien, sedangkan pusat dari himpunan itu sendiri memberi ε-net dalam arti lazim (Sutherland, 2009; Ó Searcóid, 2006).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk A bagian dari ruang metrik (X,d), A terbatas total jika untuk setiap ε positif terdapat x₁, ..., xₙ di X sehingga A ⊆ gabungan B(xᵢ,ε) untuk i dari 1 sampai n; himpunan pusat {x₁, ..., xₙ} disebut ε-net bagi A.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pilih ε positif. (2) Cari x₁, ..., xₙ sehingga untuk setiap a di A berlaku d(a,xᵢ) kurang dari ε untuk suatu i. (3) Jika pilihan berhingga itu tersedia untuk setiap ε positif, simpulkan A terbatas total.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk A = [0,1] dengan metrik biasa dan ε = 0,3, pusat 0; 0,25; 0,5; 0,75; 1 membentuk ε-net karena setiap titik interval berjarak kurang dari 0,3 dari salah satu pusat. Latihan: tentukan banyak pusat minimum dari bentuk k/4, dengan k bilangan bulat dari 0 sampai 4, yang diperlukan agar menjadi 0,26-net bagi [0,1].</p>

  <h4>Batas Cakupan</h4>
  <p>Cakupan subbab ini dibatasi pada jaring berhingga, sedangkan Buku 01 membahas metrik dasar, Buku 02 topologi terbuka dan tertutup, Buku 03 kontinuitas dan barisan, Buku 20 titik tetap kontraktif, serta Calculus Buku 39 konstruksi real.</p>

  <h4>Keterkaitan</h4>
  <p>Definisi ini menjadi alat utama untuk menghubungkan struktur ruang metrik dengan kriteria kekompakan pada subbab D.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menganggap satu penutupan berhingga untuk satu nilai ε sudah membuktikan keterbatasan total.</p>
  </details>

  <details>
  <summary><h3>B. Perbedaan terbatas biasa dengan terbatas total (contoh basis baku di l^2)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membedakan keterbatasan biasa dari keterbatasan total melalui vektor basis baku di l².</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menunjukkan bahwa himpunan terbatas belum tentu terbatas total dengan menghitung jarak antarvektor.</p>

  <h4>Poin bahasan</h4>
  <p>Setiap himpunan terbatas total dalam ruang metrik terbatas, tetapi kebalikannya tidak berlaku secara umum. Di l², vektor basis baku memiliki norma satu dan jarak antarvektor yang berbeda sama dengan akar dua, sehingga tidak dapat dicakup oleh sejumlah berhingga bola berjari-jari tertentu yang kecil (Munkres, 2000, §45; Carothers, 2000).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan A terbatas jika terdapat x₀ di X dan R positif sehingga d(a,x₀) ≤ R untuk setiap a di A; A terbatas total jika untuk setiap ε positif terdapat ε-net berhingga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk basis baku eₙ di l², ‖eₙ‖₂ = 1 dan, jika m ≠ n, ‖eₙ − eₘ‖₂² = 1² + 1² = 2, sehingga ‖eₙ − eₘ‖₂ = √2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Himpunan A = {eₙ : n bilangan asli} terbatas karena setiap elemennya berjarak 1 dari vektor nol. Himpunan ini bukan terbatas total: bola berjari-jari 0,6 tidak dapat memuat dua vektor basis berbeda karena jarak dua titik dalam bola itu kurang dari 1,2, sedangkan jarak antarvektor basis adalah √2, yang lebih dari 1,2. Latihan: hitung jarak antara e₂ dan e₇ di l².</p>

  <h4>Batas Cakupan</h4>
  <p>Cakupan subbab ini dibatasi pada perbandingan dua jenis keterbatasan, sedangkan Buku 01 membahas metrik dasar, Buku 02 topologi terbuka dan tertutup, Buku 03 kontinuitas dan barisan, Buku 20 titik tetap kontraktif, serta Calculus Buku 39 konstruksi real.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh basis baku ini menjelaskan mengapa keterbatasan biasa saja tidak cukup untuk menjamin kekompakan di ruang berdimensi tak berhingga.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyimpulkan bahwa semua himpunan terbatas dalam ruang metrik pasti terbatas total.</p>
  </details>

  <details>
  <summary><h3>C. Setiap ruang kompak bersifat lengkap dan terbatas total</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan dua konsekuensi kekompakan dalam ruang metrik, yaitu kelengkapan dan keterbatasan total.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menerapkan kekompakan untuk menyimpulkan kelengkapan dan keterbatasan total suatu ruang metrik.</p>

  <h4>Poin bahasan</h4>
  <p>Setiap ruang metrik kompak adalah lengkap, sebab setiap barisan Cauchy memiliki subbarisan konvergen dan karena itu barisan asalnya konvergen. Ruang metrik kompak juga terbatas total, karena penutupannya oleh bola berjari-jari ε memiliki subpenutup berhingga (Munkres, 2000, §43 dan §45).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ruang metrik X lengkap jika setiap barisan Cauchy di X konvergen ke titik X; X terbatas total jika untuk setiap ε positif terdapat penutup oleh berhingga banyak bola terbuka berjari-jari ε.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil barisan Cauchy di X. (2) Kekompakan memberi subbarisan konvergen ke x di X. (3) Sifat Cauchy membuat seluruh barisan konvergen ke x.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Interval [0,1] dengan metrik biasa kompak, sehingga lengkap dan terbatas total; untuk ε = 0,4, pusat 0; 0,3; 0,6; 0,9 membentuk ε-net karena setiap titik interval berjarak kurang dari 0,4 dari salah satu pusat. Latihan: berikan ε-net berhingga bagi [0,1] untuk ε = 0,2.</p>

  <h4>Batas Cakupan</h4>
  <p>Cakupan subbab ini dibatasi pada konsekuensi kekompakan metrik, sedangkan Buku 01 membahas metrik dasar, Buku 02 topologi terbuka dan tertutup, Buku 03 kontinuitas dan barisan, Buku 20 titik tetap kontraktif, serta Calculus Buku 39 konstruksi real.</p>

  <h4>Keterkaitan</h4>
  <p>Hasil ini menjadi arah perlu dari kriteria kekompakan metrik yang dibuktikan pada subbab D.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menggunakan fakta bahwa ruang kompak lengkap untuk menyimpulkan bahwa setiap ruang lengkap pasti kompak.</p>
  </details>

  <details>
  <summary><h3>D. Implikasi sebaliknya: lengkap + terbatas total ⇒ kompak sekuensial</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa kriteria yang mengubah kelengkapan dan keterbatasan total menjadi kekompakan sekuensial.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan konstruksi subbarisan Cauchy dari barisan dalam ruang metrik terbatas total.</p>

  <h4>Poin bahasan</h4>
  <p>Dalam ruang metrik terbatas total, setiap barisan memiliki subbarisan Cauchy yang diperoleh dengan penyaringan berturut-turut melalui penutup berhingga pada skala yang makin kecil. Kelengkapan membuat subbarisan Cauchy tersebut konvergen di ruang, sehingga ruang itu kompak sekuensial (Munkres, 2000, §43 dan §45; Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ruang metrik X kompak sekuensial jika setiap barisan di X memiliki subbarisan yang konvergen ke suatu titik X; jika X lengkap dan terbatas total, maka X kompak sekuensial.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tutupi X dengan bola berjari-jari 1. (2) Pilih bola yang memuat tak berhingga banyak suku barisan, lalu ulangi dengan jari-jari 1/2, 1/3, dan seterusnya. (3) Pilih indeks meningkat dari himpunan suku yang tersaring; subbarisan hasilnya Cauchy dan konvergen karena X lengkap.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk barisan xₙ = 1/n dalam [0,1], subbarisan x₂ₖ = 1/(2k) konvergen ke 0, yang berada di [0,1]. Latihan: tentukan limit subbarisan x₃ₖ dari barisan xₙ = 2 + 1/n di ruang [2,3].</p>

  <h4>Batas Cakupan</h4>
  <p>Cakupan subbab ini dibatasi pada kriteria kekompakan sekuensial metrik, sedangkan Buku 01 membahas metrik dasar, Buku 02 topologi terbuka dan tertutup, Buku 03 kontinuitas dan barisan, Buku 20 titik tetap kontraktif, serta Calculus Buku 39 konstruksi real.</p>

  <h4>Keterkaitan</h4>
  <p>Kriteria ini melengkapi implikasi dari kekompakan menuju kelengkapan dan keterbatasan total yang dibahas pada subbab C.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah mengabaikan kelengkapan, padahal subbarisan Cauchy yang terbentuk belum tentu memiliki limit di ruang tersebut.</p>
  </details>

  <details>
  <summary><h3>E. Contoh bola satuan tertutup di l^2: lengkap tetapi tidak terbatas total</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menggunakan bola satuan tertutup di l² untuk memperlihatkan ruang lengkap yang gagal terbatas total.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan kelengkapan bola satuan tertutup dan menolak keterbatasan totalnya dengan keluarga vektor berjarak seragam.</p>

  <h4>Poin bahasan</h4>
  <p>Ruang l² lengkap, dan bola satuan tertutupnya merupakan himpunan tertutup di dalam ruang tersebut, sehingga bola itu lengkap dengan metrik terbatasan. Vektor basis baku berada di bola itu dan saling berjarak √2, sehingga bola satuan tertutup tidak terbatas total (Munkres, 2000, §43 dan §45; Ó Searcóid, 2006).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Bola satuan tertutup di l² adalah B = {x di l² : ‖x‖₂ ≤ 1}; kelengkapan B berarti setiap barisan Cauchy di B memiliki limit di B.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk setiap n, ‖eₙ‖₂ = 1, sehingga eₙ di B; untuk m ≠ n, d(eₙ,eₘ) = √2. Jika B ditutup oleh bola berjari-jari 0,6, setiap bola dapat memuat paling banyak satu vektor eₙ karena 2(0,6) = 1,2 kurang dari √2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Karena l² lengkap dan B tertutup, B lengkap; tetapi B tidak terbatas total sebab ε = 0,6 tidak memungkinkan penutup berhingga, mengingat setiap bola berjari-jari 0,6 memuat paling banyak satu vektor basis dan terdapat tak berhingga banyak vektor basis. Latihan: hitung jarak e₃ dan e₈, lalu nyatakan apakah satu bola berjari-jari 0,7 dapat memuat keduanya.</p>

  <h4>Batas Cakupan</h4>
  <p>Cakupan subbab ini dibatasi pada bola satuan tertutup di l², sedangkan Buku 01 membahas metrik dasar, Buku 02 topologi terbuka dan tertutup, Buku 03 kontinuitas dan barisan, Buku 20 titik tetap kontraktif, serta Calculus Buku 39 konstruksi real.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh ini menunjukkan bahwa kelengkapan saja tidak menjamin kekompakan, sesuai kebutuhan syarat keterbatasan total dalam subbab D.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah mengira bola satuan tertutup di l² kompak hanya karena bola itu lengkap dan terbatas.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Ekstensi Fungsi Kontinu Seragam</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengembangkan fungsi kontinu seragam pada subruang padat ke seluruh ruang dan membuktikan keunikan serta kekontinuan seragam hasil ekstensi. Contoh osilasi sin(1/x) menunjukkan mengapa kontinuitas biasa tidak cukup.</p>

  <details>
  <summary><h3>A. Fungsi kontinu seragam memetakan barisan Cauchy menjadi barisan Cauchy</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa bagaimana modulus kontinuitas seragam mengendalikan jarak antara suku-suku citra barisan Cauchy.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa dapat membuktikan bahwa citra setiap barisan Cauchy tetap Cauchy di ruang kodomain.</p>

  <h4>Poin bahasan</h4>
  <p>Jika f kontinu seragam, untuk setiap ε lebih dari 0 terdapat δ lebih dari 0 sehingga jarak sumber kurang dari δ menjamin jarak citra kurang dari ε; syarat ini diterapkan pada semua pasangan suku yang indeksnya cukup besar. Hasil tersebut merupakan dasar untuk membangun ekstensi melalui limit citra barisan, selaras dengan pembahasan kontinuitas seragam dan barisan di Munkres (2000, §21) serta ruang metrik lengkap di Munkres (2000, §43).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Barisan (x_n) di X adalah Cauchy jika untuk setiap ε lebih dari 0 terdapat N sehingga d_X(x_m,x_n) kurang dari ε untuk m,n ≥ N; f : X → Y kontinu seragam jika untuk setiap ε lebih dari 0 terdapat δ lebih dari 0 sehingga d_X(x,y) kurang dari δ mengakibatkan d_Y(f(x),f(y)) kurang dari ε.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil ε lebih dari 0. (2) Pilih δ dari kontinuitas seragam f untuk ε. (3) Pilih N sehingga d_X(x_m,x_n) kurang dari δ bagi m,n ≥ N; maka d_Y(f(x_m),f(x_n)) kurang dari ε.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk f(x)=3x pada R dengan metrik biasa, barisan x_n=1+1/n memenuhi |x_m−x_n| ≤ 1/N² untuk m,n ≥ N, sehingga citranya 3+3/n adalah Cauchy. Latihan: Untuk f(x)=2x dan x_n=2−1/n, tentukan batas atas |f(x_m)−f(x_n)| bagi m,n ≥ 4.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memakai metrik yang telah dibahas di Buku 01, bukan teori terbuka dan tertutup Buku 02, teori kontinuitas dan barisan Buku 03, titik tetap kontraktif Buku 20, ataupun konstruksi real Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Implikasi ini menjadi alat utama dalam Bab 12.B untuk mendefinisikan ekstensi melalui limit di ruang kodomain lengkap.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang sering terjadi ialah menganggap kontinuitas biasa cukup untuk membawa setiap barisan Cauchy menjadi barisan Cauchy.</p>
  </details>

  <details>
  <summary><h3>B. Teorema ekstensi unik f : D → Y lengkap dari subruang padat D ⊆ X</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini merumuskan keberadaan dan keunikan ekstensi kontinu seragam ketika D padat di X dan Y lengkap.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa dapat menyatakan serta menerapkan teorema ekstensi kontinu seragam pada subruang padat.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk ruang metrik X, subruang padat D ⊆ X, ruang metrik lengkap Y, dan fungsi kontinu seragam f : D → Y, terdapat tepat satu ekstensi kontinu seragam ke X. Kelengkapan Y menjamin limit citra barisan pendekat tersedia, sedangkan kepadatan D menyediakan barisan pendekat untuk setiap titik X; prinsip kelengkapan ini dibahas dalam Munkres (2000, §43) dan Sutherland (2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>D padat di X berarti setiap bola terbuka berpusat di titik X beririsan dengan D; ekstensi f adalah fungsi f_bar : X → Y yang memenuhi f_bar(d)=f(d) untuk setiap d ∈ D.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Untuk x ∈ X, pilih d_n ∈ D dengan d_X(d_n,x) → 0. (2) Tetapkan f_bar(x)=lim f(d_n), dengan limit di Y. (3) Untuk d ∈ D, barisan konstan d_n=d memberi f_bar(d)=f(d).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ambil X=R, D=Q, Y=R, dan f(q)=q. Fungsi f kontinu seragam dan f_bar(x)=x; khususnya, untuk x=√2, limit citra barisan rasional 1,4; 1,41; 1,414; … adalah √2. Latihan: Untuk f(q)=2q pada Q, tentukan nilai f_bar(3/2).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memakai metrik dasar Buku 01, tidak mengulang topologi terbuka dan tertutup Buku 02 atau kontinuitas dan barisan Buku 03, serta tidak membahas titik tetap kontraktif Buku 20 maupun konstruksi real Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Teorema ini menghubungkan kepadatan subruang dengan kelengkapan kodomain, dua gagasan yang juga menopang konstruksi penyelesaian dalam analisis real.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan spesifik ialah menganggap kepadatan D saja cukup, padahal limit citra barisan pendekat perlu dijamin ada oleh kelengkapan Y.</p>
  </details>

  <details>
  <summary><h3>C. Pembuktian definisi f_bar(x) = lim f(d_n) tidak bergantung pada barisan</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membuktikan bahwa semua barisan di D yang menuju titik sama menghasilkan limit citra yang sama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa dapat membuktikan keterbebasan definisi f_bar dari pemilihan barisan pendekat.</p>

  <h4>Poin bahasan</h4>
  <p>Misalkan d_n dan e_n di D sama-sama menuju x ∈ X; gabungan kedua barisan tersebut saling mendekat dalam arti d_X(d_n,e_n) → 0. Kontinuitas seragam membuat jarak f(d_n) dan f(e_n) menuju 0, sehingga kedua limit citra sama di Y; argumen ini menggunakan barisan Cauchy dan kelengkapan sebagaimana dalam Munkres (2000, §43) dan Ó Searcóid (2006).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi f_bar(x)=lim f(d_n) bebas dari pilihan jika untuk setiap dua barisan (d_n) dan (e_n) di D dengan d_X(d_n,x) → 0 dan d_X(e_n,x) → 0 berlaku lim f(d_n)=lim f(e_n).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Karena d_n → x dan e_n → x, maka d_X(d_n,e_n) ≤ d_X(d_n,x)+d_X(e_n,x) → 0. (2) Untuk ε lebih dari 0, pilih δ dari kontinuitas seragam f. (3) Untuk n cukup besar, d_X(d_n,e_n) kurang dari δ, sehingga d_Y(f(d_n),f(e_n)) kurang dari ε dan limit keduanya sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada D=(0,1), f(t)=2t, dan x=1, ambil d_n=1−1/n serta e_n=1−1/(2n). Kedua barisan menuju 1 dan citranya masing-masing menuju 2, sehingga definisi ekstensi di 1 tidak berubah oleh pilihan barisan. Latihan: Untuk f(t)=3t pada D=(0,2), bandingkan limit citra d_n=2−1/n dan e_n=2−1/(3n) di titik 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian ini berangkat dari metrik dasar Buku 01, bukan uraian terbuka dan tertutup Buku 02 atau pengantar kontinuitas dan barisan Buku 03, serta tidak masuk ke titik tetap kontraktif Buku 20 atau konstruksi real Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Keterbebasan pilihan ini melengkapi konstruksi ekstensi dalam Bab 12.B dan mendahului pembuktian kontinuitas seragamnya dalam Bab 12.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang umum ialah membandingkan d_n hanya dengan x, tanpa menunjukkan bahwa dua barisan pendekat menghasilkan citra yang saling mendekat.</p>
  </details>

  <details>
  <summary><h3>D. Pelestarian sifat kontinu seragam pada hasil ekstensi f_bar</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menunjukkan bahwa ekstensi yang dibangun tetap kontinu seragam pada seluruh X.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa dapat menurunkan kontrol jarak untuk f_bar dari kontrol jarak yang dimiliki f pada D.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk ε lebih dari 0, pilih δ yang berlaku bagi f pada D; jika d_X(x,y) kurang dari δ, barisan pendekat x dan y akhirnya memiliki jarak kurang dari δ setelah toleransi dipilih dengan cukup longgar. Dengan mengambil limit citra, diperoleh d_Y(f_bar(x),f_bar(y)) ≤ ε, dan penerapan argumen dengan toleransi yang lebih kecil memberikan syarat ketat yang diperlukan; hal ini sejalan dengan pembahasan kontinuitas seragam Munkres (2000, §21) dan Ó Searcóid (2006).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>f_bar kontinu seragam pada X jika untuk setiap ε lebih dari 0 terdapat δ lebih dari 0 sehingga d_X(x,y) kurang dari δ mengakibatkan d_Y(f_bar(x),f_bar(y)) kurang dari ε untuk semua x,y ∈ X.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Untuk ε lebih dari 0, pilih δ dari kontinuitas seragam f dengan toleransi ε/3. (2) Pilih a_n,b_n ∈ D sehingga a_n → x dan b_n → y. (3) Jika d_X(x,y) kurang dari δ/3, maka untuk n cukup besar d_X(a_n,b_n) kurang dari δ; akibatnya d_Y(f(a_n),f(b_n)) kurang dari ε/3 dan setelah limit d_Y(f_bar(x),f_bar(y)) ≤ ε/3 kurang dari ε.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada D=(0,1), fungsi f(t)=t² memenuhi |f(s)−f(t)|=|s−t||s+t| ≤ 2|s−t|. Ekstensinya ke [0,1] ialah f_bar(x)=x²; dengan ε lebih dari 0 dan δ=ε/2, jarak sumber kurang dari δ menjamin jarak citra kurang dari ε. Latihan: Untuk f(t)=4t pada D=(0,1), pilih δ dalam fungsi ε agar ekstensi ke [0,1] memenuhi syarat kontinuitas seragam.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menggunakan metrik Buku 01, tidak mengulang topologi terbuka dan tertutup Buku 02 atau materi kontinuitas dan barisan Buku 03, dan tidak membahas titik tetap kontraktif Buku 20 maupun konstruksi real Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Pelestarian kontinuitas seragam memastikan ekstensi dalam Bab 12.B memenuhi sifat yang sama dengan fungsi asal.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan spesifik ialah menyimpulkan jarak citra kurang dari ε hanya dari hasil limit yang memberi batas kurang dari atau sama dengan ε tanpa memilih toleransi yang lebih kecil.</p>
  </details>

  <details>
  <summary><h3>E. Contoh kegagalan ekstensi bila f hanya kontinu biasa (sin(1/x) di (0, 1])</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menggunakan osilasi sin(1/x) untuk membedakan kontinuitas biasa dari syarat yang menjamin ekstensi kontinu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa dapat membuktikan bahwa sin(1/x) tidak memiliki ekstensi kontinu ke 0 pada domain (0,1].</p>

  <h4>Poin bahasan</h4>
  <p>Fungsi f(x)=sin(1/x) kontinu pada (0,1], tetapi nilainya berosilasi tanpa limit ketika x mendekati 0. Barisan x_n=1/(π/2+2πn) dan y_n=1/(3π/2+2πn) sama-sama menuju 0, sedangkan citranya berturut-turut 1 dan −1; kontras antara kontinuitas biasa dan seragam dibahas dalam Sutherland (2009) dan Carothers (2000).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ekstensi kontinu ke 0 memerlukan nilai L ∈ R sehingga untuk setiap ε lebih dari 0 terdapat δ lebih dari 0 dengan 0 kurang dari x kurang dari δ mengakibatkan |sin(1/x)−L| kurang dari ε.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tetapkan x_n=1/(π/2+2πn), sehingga x_n → 0 dan sin(1/x_n)=1. (2) Tetapkan y_n=1/(3π/2+2πn), sehingga y_n → 0 dan sin(1/y_n)=−1. (3) Karena kedua limit citra berbeda, limit f(x) saat x → 0 tidak ada dan ekstensi kontinu tidak mungkin.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n=1, x_1=2/(5π) memberi sin(1/x_1)=1, sedangkan y_1=2/(7π) memberi sin(1/y_1)=−1; kedua jenis titik ini mendekati 0 saat n bertambah. Latihan: Hitung x_2 dan y_2 dari rumus barisan tersebut, lalu tentukan nilai sin(1/x_2) dan sin(1/y_2).</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh ini mengandaikan metrik dasar Buku 01, tidak mengulang teori terbuka dan tertutup Buku 02 atau kontinuitas dan barisan Buku 03, serta tidak membahas titik tetap kontraktif Buku 20 ataupun konstruksi real Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh ini menjelaskan mengapa hipotesis kontinuitas seragam dalam teorema ekstensi Bab 12.B tidak dapat diganti begitu saja dengan kontinuitas biasa.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang sering terjadi ialah menyimpulkan adanya ekstensi kontinu hanya karena sin(1/x) kontinu pada setiap titik domain (0,1].</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Ide Konstruksi Penyempurnaan (Completion)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membangun ruang penyempurnaan dari kelas-kelas ekuivalensi barisan Cauchy. Fokusnya ialah keterdefinisian metrik kuosien dan pembenaman isometrik kanonik.</p>

  <details>
  <summary><h3>A. Tujuan penyempurnaan: membenamkan (X, d) secara isometrik dan padat ke ruang lengkap</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan sasaran konstruksi, yakni menempatkan ruang metrik asal sebagai subruang padat dari suatu ruang metrik lengkap.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menyatakan sifat universal dasar penyempurnaan sebagai pembenaman isometrik dengan citra padat.</p>

  <h4>Poin bahasan</h4>
  <p>Penyempurnaan ruang metrik X adalah ruang lengkap yang memuat salinan isometrik X sebagai subruang padat. Konstruksi melalui barisan Cauchy memberikan realisasi konkret gagasan kelengkapan ruang metrik (Sutherland, 2009; Ó Searcóid, 2006).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Penyempurnaan X adalah pasangan (X̂, ι), dengan X̂ ruang metrik lengkap dan ι: X → X̂ injeksi yang memenuhi d̂(ι(x), ι(y)) = d(x, y) untuk semua x, y ∈ X serta ι(X) padat di X̂.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pilih ruang metrik lengkap X̂; (2) tentukan injeksi isometrik ι: X → X̂; (3) pastikan setiap z ∈ X̂ dan setiap ε lebih dari 0 memiliki x ∈ X dengan d̂(z, ι(x)) kurang dari ε.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ruang Q dengan metrik d(p,q) = |p − q| dibenamkan ke R melalui ι(q) = q; pembenaman ini isometrik dan Q padat di R, sedangkan R lengkap. Latihan: tentukan apakah himpunan desimal berhingga dengan metrik nilai mutlak padat di R.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menetapkan sasaran penyempurnaan, bukan mengulang metrik dasar Buku 01, topik terbuka dan tertutup Buku 02, kontinuitas dan barisan Buku 03, titik tetap kontraktif Buku 20, atau konstruksi real Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Sasaran ini menjadi landasan bagi konstruksi eksplisit melalui barisan Cauchy pada subbab berikutnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Kelengkapan X̂ saja tidak cukup untuk menjadikannya penyempurnaan X apabila citra ι(X) tidak padat atau ι tidak isometrik.</p>
  </details>

  <details>
  <summary><h3>B. Hubungan ekuivalensi barisan Cauchy: (x_n) ~ (y_n) ⇔ d(x_n, y_n) → 0</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa relasi yang mengidentifikasi dua barisan Cauchy apabila jarak suku-suku yang bersesuaian menuju nol.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengenali kelas ekuivalensi barisan Cauchy dan menjelaskan mengapa relasi tersebut tidak bergantung pada pemilihan wakil.</p>

  <h4>Poin bahasan</h4>
  <p>Pada himpunan barisan Cauchy di X, tetapkan (x_n) ~ (y_n) jika d(x_n,y_n) → 0; relasi ini refleksif, simetris, dan transitif. Kelas-kelasnya menjadi unsur calon ruang penyempurnaan (Sutherland, 2009; Ó Searcóid, 2006).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk barisan Cauchy (x_n) dan (y_n) di X, definisikan (x_n) ~ (y_n) jika untuk setiap ε lebih dari 0 terdapat N sehingga n ≥ N mengakibatkan d(x_n,y_n) kurang dari ε.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) d(x_n,x_n) = 0; (2) d(x_n,y_n) = d(y_n,x_n); (3) d(x_n,z_n) ≤ d(x_n,y_n) + d(y_n,z_n), sehingga dua relasi ekuivalensi berturut-turut mengakibatkan relasi ekuivalensi ketiga.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di Q dengan metrik nilai mutlak, ambil x_n = 1 + 1/n dan y_n = 1 + 2/n; keduanya barisan Cauchy dan d(x_n,y_n) = 1/n → 0, jadi keduanya ekuivalen. Latihan: untuk u_n = 2 + 1/n dan v_n = 2 + 3/n di Q, tentukan apakah kedua barisan ekuivalen.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas identifikasi barisan Cauchy, bukan metrik dasar Buku 01, terbuka dan tertutup Buku 02, teori umum kontinuitas dan barisan Buku 03, titik tetap kontraktif Buku 20, atau konstruksi real Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Relasi ini menyediakan kelas-kelas yang menjadi domain metrik kuosien pada Subbab C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji d(x_n,y_n) → 0 hanya untuk sebagian indeks atau hanya untuk satu pasangan suku tidak membuktikan ekuivalensi barisan.</p>
  </details>

  <details>
  <summary><h3>C. Definisi metrik kuosien d_hat([(x_n)], [(y_n)]) = lim d(x_n, y_n)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mendefinisikan jarak antarkelas ekuivalensi sebagai limit jarak suku-suku bersesuaian.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung jarak dua kelas dan menjelaskan alasan nilai limitnya tidak berubah ketika wakil kelas diganti.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk dua barisan Cauchy, barisan jarak suku bersesuaian memiliki limit karena ketaksamaan segitiga membatasi selisih dua nilai jarak tersebut. Jika wakil diganti dengan barisan yang ekuivalen, limitnya tetap sama, sehingga rumus tersebut mendefinisikan fungsi pada kelas-kelas (Ó Searcóid, 2006; Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk kelas [(x_n)] dan [(y_n)] dari barisan Cauchy di X, tetapkan d̂([(x_n)],[(y_n)]) = lim ketika n menuju tak hingga dari d(x_n,y_n).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) |d(x_n,y_n) − d(x_m,y_m)| ≤ d(x_n,x_m) + d(y_n,y_m); (2) barisan d(x_n,y_n) adalah Cauchy di R; (3) d̂([(x_n)],[(y_n)]) = lim d(x_n,y_n).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di Q, ambil x_n = 1/n dan y_n = 1/2 untuk setiap n; maka d̂([(x_n)],[(y_n)]) = lim |1/n − 1/2| = 1/2. Latihan: di Q, hitung d̂ untuk kelas barisan konstan 0 dan barisan y_n = 2 + 1/n.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini merumuskan jarak antarkelas, bukan mengulang metrik dasar Buku 01, terbuka dan tertutup Buku 02, kontinuitas dan barisan Buku 03, titik tetap kontraktif Buku 20, atau konstruksi real Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Keterdefinisian rumus ini menjadi prasyarat untuk memeriksa aksioma metrik pada Subbab D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap nilai d̂ bergantung pada wakil kelas akan keliru karena perubahan wakil yang ekuivalen mengubah jarak suku bersesuaian sebesar nilai yang menuju nol.</p>
  </details>

  <details>
  <summary><h3>D. Verifikasi limit ada dan d_hat memenuhi ketiga aksioma metrik</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membuktikan keberadaan limit jarak serta sifat nonnegatif, pemisahan titik, simetri, dan ketaksamaan segitiga pada d̂.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memeriksa bahwa rumus d̂ menghasilkan metrik pada himpunan kelas ekuivalensi barisan Cauchy.</p>

  <h4>Poin bahasan</h4>
  <p>Barisan jarak d(x_n,y_n) konvergen karena ketaksamaan segitiga menunjukkan bahwa ia Cauchy di R, yang lengkap. Sifat pemisahan pada kelas mengikuti kesetaraan dengan relasi ekuivalensi, sedangkan simetri dan ketaksamaan segitiga diwarisi melalui limit (Sutherland, 2009; Ó Searcóid, 2006).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi d̂ merupakan metrik pada himpunan kelas tersebut jika d̂(A,B) ≥ 0, d̂(A,B) = 0 tepat ketika A = B, d̂(A,B) = d̂(B,A), dan d̂(A,C) ≤ d̂(A,B) + d̂(B,C).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) 0 ≤ d(x_n,y_n) dan d(x_n,y_n) memiliki limit; (2) d̂(A,B) = 0 jika dan hanya jika wakil A dan B ekuivalen; (3) ambil limit pada d(x_n,z_n) ≤ d(x_n,y_n) + d(y_n,z_n) untuk memperoleh ketaksamaan segitiga d̂.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di Q, kelas barisan x_n = 1/n sama dengan kelas barisan konstan 0 karena |1/n − 0| → 0; akibatnya jarak kedua kelas adalah 0. Untuk kelas barisan konstan 0 dan 1, jaraknya 1 dan memenuhi simetri. Latihan: hitung jarak antara kelas barisan konstan 2 dan 5 di Q.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membuktikan aksioma metrik kuosien, bukan mengulang metrik dasar Buku 01, terbuka dan tertutup Buku 02, kontinuitas dan barisan Buku 03, titik tetap kontraktif Buku 20, atau konstruksi real Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Setelah metrik kuosien terverifikasi, kelas barisan konstan dapat digunakan untuk membangun pembenaman kanonik pada Subbab E.</p>

  <h4>Kesalahan umum</h4>
  <p>Jika d̂(A,B) = 0, menyimpulkan A = B tanpa menggunakan definisi relasi ekuivalensi mengabaikan syarat pemisahan titik.</p>
  </details>

  <details>
  <summary><h3>E. Pembenaman isometrik kanonik ι(x) = [(x, x, x, ...)]</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memetakan setiap titik ruang asal ke kelas barisan konstan dan memeriksa bahwa pemetaan tersebut mempertahankan jarak.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan bahwa pemetaan kelas barisan konstan adalah injeksi isometrik dan mengenali citranya di ruang kuosien.</p>

  <h4>Poin bahasan</h4>
  <p>Setiap barisan konstan merupakan barisan Cauchy, sehingga ι(x) = [(x,x,x,...)] terdefinisi. Untuk x,y ∈ X, jarak kedua kelas konstan sama dengan d(x,y), sehingga ι adalah pembenaman isometrik (Munkres, 2000, §43; Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisikan ι: X → X̂ dengan ι(x) = [(x_n)] untuk x_n = x bagi setiap n; X̂ menyatakan himpunan kelas ekuivalensi barisan Cauchy yang dilengkapi d̂.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) d̂(ι(x),ι(y)) = lim d(x,y); (2) d̂(ι(x),ι(y)) = d(x,y); (3) jika ι(x) = ι(y), maka d(x,y) = 0 dan x = y.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di Q, ι(1/3) dan ι(2/3) adalah kelas barisan konstan, dan d̂(ι(1/3),ι(2/3)) = |1/3 − 2/3| = 1/3. Latihan: tentukan jarak antara ι(−2) dan ι(4) untuk metrik nilai mutlak di Q.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pembenaman kanonik, bukan mengulang metrik dasar Buku 01, terbuka dan tertutup Buku 02, kontinuitas dan barisan Buku 03, titik tetap kontraktif Buku 20, atau konstruksi real Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Pembenaman ini mengidentifikasi ruang asal dengan subruang ruang kuosien dan menghubungkan konstruksi abstrak dengan titik-titik semula.</p>

  <h4>Kesalahan umum</h4>
  <p>Menuliskan ι(x) sebagai kelas semua barisan Cauchy mengacaukan satu kelas khusus, yaitu kelas barisan konstan bernilai x.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Bukti Kelengkapan dan Kepadatan Penyempurnaan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membuktikan bahwa penyisipan ruang metrik ke dalam penyempurnaannya memiliki citra padat dan bahwa penyempurnaan tersebut lengkap. Lima penerapan mengidentifikasi penyempurnaan pada interval terbuka, ruang polinomial, dan ruang barisan bersuport hingga.</p>

  <details>
  <summary><h3>A. Pembuktian citra ι(X) padat di dalam X_hat</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa kepadatan citra penyisipan kanonik melalui pemilihan wakil yang mendekati suatu kelas barisan Cauchy.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan bahwa setiap bola terbuka di X_hat berpusat di suatu kelas barisan Cauchy memuat titik dari ι(X).</p>

  <h4>Poin bahasan</h4>
  <p>Untuk kelas [x_n] dan ε lebih dari nol, sifat Cauchy memberikan indeks N sehingga d(x_n,x_m) kurang dari ε untuk n,m ≥ N; karena itu [x_n] berjarak kurang dari atau sama dengan ε dari ι(x_N). Pemilihan indeks dengan toleransi lebih kecil dari ε membuktikan kepadatan ι(X) dalam X_hat (Sutherland, 2009; Ó Searcóid, 2006).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika X_hat adalah himpunan kelas ekuivalensi barisan Cauchy di X dan ι(x)=[(x,x,...)], maka ι(X) padat di X_hat berarti untuk setiap ξ ∈ X_hat dan ε lebih dari nol terdapat x ∈ X dengan d_hat(ξ,ι(x)) kurang dari ε.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil ξ=[x_n] dan ε lebih dari nol. (2) Pilih N sehingga d(x_n,x_m) kurang dari ε untuk n,m ≥ N. (3) Maka d_hat(ξ,ι(x_N)) = lim saat m menuju tak hingga d(x_N,x_m) ≤ ε.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di X=(0,1) dengan metrik biasa, kelas barisan x_n=1/2+1/(n+2) didekati oleh ι(x_8), sebab d_hat([x_n],ι( x_8))=1/10. Latihan: Untuk x_n=1/3+1/(n+3), tentukan jarak kelas [x_n] ke ι(x_7).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membuktikan kepadatan dalam penyempurnaan, bukan membahas metrik dasar Buku 01, himpunan terbuka atau tertutup Buku 02, kontinuitas atau barisan Buku 03, titik tetap kontraktif Buku 20, maupun konstruksi real Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Hasil ini menjadi pasangan dari teorema kelengkapan penyempurnaan dan menyediakan kerangka bagi identifikasi ruang fungsi serta ruang barisan yang padat.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang umum ialah menganggap setiap kelas [x_n] harus memiliki wakil konstan di X, padahal kepadatan hanya menjamin pendekatan oleh ι(x_N).</p>
  </details>

  <details>
  <summary><h3>B. Pembuktian X_hat lengkap dengan argumen diagonal barisan Cauchy</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membangun limit bagi setiap barisan Cauchy di X_hat dengan memilih titik-titik X yang semakin dekat dan mengendalikan indeks secara diagonal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menunjukkan bahwa setiap barisan Cauchy di X_hat konvergen ke suatu kelas barisan Cauchy di X.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk barisan Cauchy (ξ_n) di X_hat, kepadatan ι(X) memungkinkan pemilihan a_k ∈ X dengan d_hat(ι(a_k),ξ_{n_k}) kurang dari 2 pangkat negatif k, setelah dipilih subbarisan indeks n_k yang meningkat. Sifat Cauchy ξ_n menjadikan (a_k) Cauchy, dan kelas [a_k] menjadi limit ξ_n; argumen ini merupakan bukti kelengkapan konstruksi penyempurnaan (Munkres, 2000, §43; Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ruang metrik Y lengkap jika setiap barisan Cauchy di Y konvergen ke suatu titik Y; untuk penyempurnaan, titik limit yang dibangun adalah kelas [a_k] dengan (a_k) barisan Cauchy di X.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pilih n_k sehingga m,n ≥ n_k mengakibatkan d_hat(ξ_m,ξ_n) kurang dari 2 pangkat negatif k. (2) Pilih a_k ∈ X dengan d_hat(ι(a_k),ξ_{n_k}) kurang dari 2 pangkat negatif k. (3) Maka (a_k) Cauchy dan ξ_n konvergen ke [a_k].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam penyempurnaan Q dengan metrik biasa, ambil ξ_n=ι(q_n), dengan q_n rasional dan |q_n−√2| kurang dari 1/n. Barisan ξ_n Cauchy dan konvergen di Q_hat ke kelas rasional yang mendefinisikan √2. Latihan: Jika q_n=⌊10n√2⌋/(10n), hitung q_2 dan batas atas |q_2−√2| yang diberikan oleh pembulatan tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membuktikan kelengkapan X_hat, bukan membahas metrik dasar Buku 01, himpunan terbuka atau tertutup Buku 02, kontinuitas atau barisan Buku 03, titik tetap kontraktif Buku 20, maupun konstruksi real Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Kelengkapan yang dibuktikan di sini dipakai untuk mengenali C([0,1]) dan l^p sebagai ruang hasil penyempurnaan pada subbab berikutnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang umum ialah menyimpulkan (a_k) Cauchy hanya dari kedekatannya dengan ξ_{n_k} tanpa terlebih dahulu menggunakan sifat Cauchy ξ_n dan membuat indeks n_k meningkat.</p>
  </details>

  <details>
  <summary><h3>C. Penyempurnaan ruang (0, 1) menghasilkan [0, 1]</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengidentifikasi penyempurnaan interval terbuka dengan interval tertutup menggunakan metrik biasa dan citra identitas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan bahwa penyempurnaan (0,1) isometrik dengan [0,1] dan citra (0,1) padat di dalamnya.</p>

  <h4>Poin bahasan</h4>
  <p>Ruang [0,1] lengkap dengan metrik biasa, sedangkan (0,1) merupakan subruang padat di dalam [0,1]. Teorema keunikan penyempurnaan mengidentifikasi X_hat secara isometrik dengan [0,1], dengan penyisipan kanonik bersesuaian dengan inklusi (Munkres, 2000, §43; Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Metrik biasa pada kedua ruang ialah d(x,y)=|x−y|; penyempurnaan (0,1) adalah ruang lengkap yang memuat isometri ι((0,1)) sebagai himpunan padat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Lengkap: setiap barisan Cauchy di [0,1] konvergen di R dan limitnya tetap berada di [0,1]. (2) Padat: untuk x ∈ [0,1] dan ε lebih dari nol, pilih y ∈ (0,1) dengan |x−y| kurang dari ε. (3) Maka penyempurnaan (0,1) isometrik dengan [0,1].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Barisan x_n=1/(n+1) berada di (0,1), Cauchy, dan konvergen ke 0 di [0,1]; karena 0 tidak berada di (0,1), limit itu menambahkan titik baru pada penyempurnaan. Latihan: Untuk y_n=1−1/(n+2), tentukan limitnya di [0,1] dan jarak y_4 ke limit tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini mengidentifikasi penyempurnaan interval, bukan membahas metrik dasar Buku 01, himpunan terbuka atau tertutup Buku 02, kontinuitas atau barisan Buku 03, titik tetap kontraktif Buku 20, maupun konstruksi real Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh ini menerapkan kriteria kepadatan dan kelengkapan dari dua subbab sebelumnya pada ruang metrik konkret.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang umum ialah menyatakan 0 atau 1 termasuk ruang asal (0,1), padahal kedua titik itu hanya muncul sebagai titik batas dalam penyempurnaan.</p>
  </details>

  <details>
  <summary><h3>D. Penyempurnaan ruang polinomial P([0, 1]) terhadap metrik sup menghasilkan C([0, 1])</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menggunakan kelengkapan ruang fungsi kontinu dan teorema aproksimasi Weierstrass untuk mengidentifikasi penyempurnaan polinomial.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan bahwa polinomial padat di C([0,1]) terhadap norma sup dan bahwa ruang tersebut lengkap.</p>

  <h4>Poin bahasan</h4>
  <p>Ruang C([0,1]) lengkap terhadap norma sup karena limit seragam barisan Cauchy fungsi kontinu tetap kontinu, sedangkan teorema Weierstrass menyatakan setiap fungsi kontinu pada interval tertutup dapat dihampiri seragam oleh polinomial. Oleh sebab itu, penyempurnaan P([0,1]) terhadap metrik sup isometrik dengan C([0,1]) (Munkres, 2000, §21 dan §43; Carothers, 2000).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>P([0,1]) adalah himpunan fungsi polinomial real pada [0,1], C([0,1]) adalah himpunan fungsi kontinu real pada [0,1], dan d_sup(f,g)=sup_{x∈[0,1]}|f(x)−g(x)|.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Untuk f ∈ C([0,1]) dan ε lebih dari nol, pilih polinomial p dengan d_sup(f,p) kurang dari ε. (2) Jika (p_n) Cauchy dalam d_sup, terdapat f ∈ C([0,1]) dengan p_n konvergen seragam ke f. (3) Maka P([0,1]) padat dan C([0,1]) lengkap.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk f(x)=e^x, polinomial p_3(x)=1+x+x²/2+x³/6 memenuhi 0 ≤ e^x−p_3(x) ≤ e/24 pada 0 ≤ x ≤ 1, sehingga d_sup(f,p_3) ≤ e/24. Latihan: Hitung nilai p_3(1/2) sebagai pendekatan terhadap e^(1/2).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas penyempurnaan ruang fungsi, bukan metrik dasar Buku 01, himpunan terbuka atau tertutup Buku 02, kontinuitas atau barisan Buku 03, titik tetap kontraktif Buku 20, maupun konstruksi real Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Identifikasi ini menghubungkan teorema kelengkapan ruang fungsi dengan aproksimasi seragam yang dipelajari dalam analisis real.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang umum ialah menganggap limit seragam fungsi polinomial harus berupa polinomial, padahal limitnya dapat berupa fungsi kontinu nonpolinomial seperti e^x.</p>
  </details>

  <details>
  <summary><h3>E. Penyempurnaan c_00 terhadap norma l^p menghasilkan l^p (1 ≤ p kurang dari ∞)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membuktikan kepadatan barisan bersuport hingga di l^p dan menggunakan kelengkapan l^p untuk mengidentifikasi penyempurnaannya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan bahwa pemotongan barisan l^p menghampiri barisan semula dalam norma l^p dan menyimpulkan c_00 padat di l^p.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk 1 ≤ p kurang dari ∞, setiap x ∈ l^p memiliki ekor p-summabel yang normanya menuju nol, sehingga pemotongan koordinatnya berada di c_00 dan konvergen ke x dalam norma l^p. Karena l^p lengkap, penyempurnaan c_00 terhadap norma tersebut isometrik dengan l^p (Sutherland, 2009; Ó Searcóid, 2006).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>c_00 adalah himpunan barisan yang hanya memiliki sejumlah berhingga koordinat tak nol; l^p={x=(x_j): jumlah j=1 hingga tak hingga |x_j|^p bernilai hingga}, dengan norma ||x||_p=(jumlah j=1 hingga tak hingga |x_j|^p)^(1/p).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Untuk x ∈ l^p, definisikan x^(N)_j=x_j jika j ≤ N dan x^(N)_j=0 jika j lebih dari N. (2) Maka ||x−x^(N)||_p^p=jumlah j=N+1 hingga tak hingga |x_j|^p. (3) Ekor deret konvergen menuju nol, sehingga x^(N) konvergen ke x dalam l^p.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk p=2 dan x_j=2 pangkat −j, norma galat pemotongan setelah N koordinat memenuhi ||x−x^(N)||_2=2 pangkat −N dibagi √3; khusus N=2, galatnya 1/(4√3). Latihan: Untuk p=1 dan x_j=3 pangkat −j, hitung ||x−x^(2)||_1.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membuktikan penyempurnaan ruang barisan, bukan membahas metrik dasar Buku 01, himpunan terbuka atau tertutup Buku 02, kontinuitas atau barisan Buku 03, titik tetap kontraktif Buku 20, maupun konstruksi real Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Konstruksi melalui pemotongan koordinat sejajar dengan pendekatan polinomial seragam pada subbab sebelumnya: objek hingga mendekati unsur ruang lengkap.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang umum ialah menyamakan c_00 dengan l^p, padahal l^p juga memuat barisan bersuport tak hingga seperti x_j=2 pangkat −j untuk p=2.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Ketunggalan Penyempurnaan Hingga Isometri</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas sifat universal penyempurnaan, ketunggalannya hingga isometri, dan konstruksi alternatif melalui pembenaman Kuratowski. Pembahasan ditutup dengan penyempurnaan ℚ dan batas cakupan identifikasinya dengan ℝ.</p>

  <details>
  <summary><h3>A. Sifat universal penyempurnaan terhadap pemetaan kontinu seragam</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa perpanjangan unik pemetaan kontinu seragam dari ruang metrik ke ruang metrik lengkap.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membangun perpanjangan pemetaan kontinu seragam pada penyempurnaan dan menunjukkan keunikannya.</p>

  <h4>Poin bahasan</h4>
  <p>Jika X̂ adalah penyempurnaan X dan Y lengkap, setiap pemetaan kontinu seragam f: X → Y memiliki perpanjangan kontinu seragam f̂: X̂ → Y yang unik. Nilai f̂ pada titik di X̂ diperoleh sebagai limit citra barisan Cauchy di X yang mendekati titik tersebut (Sutherland, 2009; Ó Searcóid, 2006).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Penyempurnaan X̂ dari X terdiri atas ruang metrik lengkap X̂ dan isometri i: X → X̂ dengan i(X) rapat di X̂; perpanjangan f̂ memenuhi f̂∘i = f.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pilih xₙ di X sehingga i(xₙ) → u di X̂; (2) tetapkan f̂(u) = limₙ→∞ f(xₙ); (3) kontinuitas seragam f memastikan limit ada dan tidak bergantung pada pilihan barisan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ambil f: ℚ → ℝ dengan f(q) = 2q. Karena |f(q) − f(r)| = 2|q − r|, f kontinu seragam dan perpanjangannya pada ℝ ialah f̂(x) = 2x; untuk barisan qₙ = 1 − 1/n, berlaku f̂(1) = limₙ→∞ 2qₙ = 2. Latihan: hitung f̂(3/4) dan nilai f̂ pada limit barisan qₙ = 1/2 + 1/n.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menggunakan metrik dasar Buku 01, tidak mengulang teori terbuka dan tertutup Buku 02 atau kontinuitas dan barisan Buku 03, tidak membahas titik tetap kontraktif Buku 20, serta tidak membangun bilangan real seperti Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Sifat universal ini menjadi alat utama dalam pembuktian ketunggalan penyempurnaan pada subbab B.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyimpulkan perpanjangan ada hanya dari kelengkapan X̂, padahal kelengkapan ruang sasaran Y juga diperlukan.</p>
  </details>

  <details>
  <summary><h3>B. Bukti ketunggalan: jika X_1 dan X_2 penyempurnaan X, maka X_1 ≅ X_2 secara isometrik</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengonstruksi isometri antara dua penyempurnaan yang berimpit pada salinan rapat dari X.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membuktikan adanya isometri bijektif antara dua penyempurnaan yang mempertahankan titik-titik asal.</p>

  <h4>Poin bahasan</h4>
  <p>Identitas pada X, dipandang melalui isometri i₁: X → X₁ dan i₂: X → X₂, diperpanjang menjadi isometri F: X₁ → X₂ karena X₂ lengkap. Pemetaan serupa dari X₂ ke X₁ merupakan invers F, sehingga penyempurnaan tunggal hingga isometri yang mempertahankan salinan X (Munkres, 2000, §43; Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua penyempurnaan X₁ dan X₂ dari X isometrik relatif terhadap X jika ada isometri bijektif F: X₁ → X₂ sehingga F(i₁(x)) = i₂(x) untuk setiap x di X.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Untuk u di X₁, pilih i₁(xₙ) → u; (2) tetapkan F(u) = limₙ→∞ i₂(xₙ); (3) jarak terjaga karena d₂(i₂(xₙ), i₂(yₙ)) = d(xₙ, yₙ), dan konstruksi simetris membuktikan F surjektif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ambil X = ℚ∩[0,1], X₁ = [0,1], dan X₂ = [2,3], dengan metrik biasa serta i₂(q) = q + 2. Keduanya lengkap dan memuat salinan rapat X; F(x) = x + 2 memenuhi |F(x) − F(y)| = |x − y| dan F(i₁(q)) = i₂(q). Latihan: tentukan F(3/8) dan F(7/10).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menggunakan metrik dasar Buku 01, tidak mengulang teori terbuka dan tertutup Buku 02 atau kontinuitas dan barisan Buku 03, tidak membahas titik tetap kontraktif Buku 20, serta tidak membangun bilangan real seperti Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Hasil ini menjelaskan mengapa konstruksi kelas ekuivalensi Cauchy dan konstruksi Kuratowski pada subbab C menghasilkan objek yang sama hingga isometri.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyatakan X₁ dan X₂ identik sebagai himpunan, padahal kesimpulannya adalah adanya isometri yang mempertahankan salinan X.</p>
  </details>

  <details>
  <summary><h3>C. Konstruksi alternatif penyempurnaan via pembenaman Kuratowski ke C_b(X)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa pembenaman isometrik ruang metrik ke ruang fungsi terbatas dan pembentukan penyempurnaan sebagai penutup citra.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membuktikan pembenaman isometrik Kuratowski dan mengenali penutup citranya sebagai penyempurnaan.</p>

  <h4>Poin bahasan</h4>
  <p>Tetapkan a di X dan definisikan κ(x)(t) = d(x,t) − d(a,t); fungsi ini terbatas karena |κ(x)(t)| ≤ d(x,a), serta kontinu sebagai fungsi t. Norma supremum memberi ‖κ(x) − κ(y)‖∞ = d(x,y), sedangkan C_b(X) lengkap dengan norma tersebut, sehingga penutup κ(X) merupakan penyempurnaan X (Ó Searcóid, 2006; Carothers, 2000).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>C_b(X) adalah ruang fungsi kontinu terbatas dari X ke ℝ dengan norma ‖g‖∞ = supₜ∈X |g(t)|; pembenaman Kuratowski berbasis a ialah κ: X → C_b(X), κ(x)(t) = d(x,t) − d(a,t).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pilih a di X dan bentuk κ(x); (2) hitung ‖κ(x) − κ(y)‖∞ = supₜ |d(x,t) − d(y,t)| = d(x,y); (3) ambil penutup κ(X) di C_b(X) sebagai ruang lengkap.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk X = {0,2} dengan metrik biasa dan a = 0, κ(0) bernilai 0 pada kedua titik, sedangkan κ(2)(0) = 2 dan κ(2)(2) = 0. Maka ‖κ(2) − κ(0)‖∞ = 2 = d(2,0). Latihan: hitung norma supremum antara κ(0) dan κ(5) untuk X = {0,5} dengan basis a = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menggunakan metrik dasar Buku 01, tidak mengulang teori terbuka dan tertutup Buku 02 atau kontinuitas dan barisan Buku 03, tidak membahas titik tetap kontraktif Buku 20, serta tidak membangun bilangan real seperti Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Konstruksi ini memberi representasi penyempurnaan yang berbeda dari kelas barisan Cauchy, tetapi setara dengannya berdasarkan ketunggalan pada subbab B.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah memakai fungsi t ↦ d(x,t) tanpa mengurangi d(a,t), sehingga fungsi tersebut umumnya tidak terbatas pada X.</p>
  </details>

  <details>
  <summary><h3>D. Membandingkan metode kelas ekuivalensi Cauchy vs metode Kuratowski</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membandingkan cara merepresentasikan titik baru dan cara memperoleh metrik pada dua konstruksi penyempurnaan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membedakan objek yang dibangun oleh kedua metode dan mengaitkannya melalui isometri yang identik pada X.</p>

  <h4>Poin bahasan</h4>
  <p>Metode Cauchy menggunakan kelas ekuivalensi barisan Cauchy di X, dengan jarak antarkelas ditentukan oleh limit jarak suku-suku yang bersesuaian. Metode Kuratowski mengambil penutup citra isometrik X di C_b(X); keduanya menghasilkan penyempurnaan yang isometrik relatif terhadap X (Munkres, 2000, §43; Ó Searcóid, 2006).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua barisan Cauchy (xₙ) dan (yₙ) di X ekuivalen jika d(xₙ,yₙ) → 0; kelasnya dapat dipasangkan dengan titik limit citra κ(xₙ) dalam penutup κ(X).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Bentuk kelas [(xₙ)] dari barisan Cauchy; (2) tetapkan d̂([(xₙ)],[(yₙ)]) = limₙ→∞ d(xₙ,yₙ); (3) pasangkan [(xₙ)] dengan limₙ→∞ κ(xₙ), yang jaraknya sama dengan d̂.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di ℚ, barisan xₙ = 1 − 1/n dan yₙ = 1 − 1/(n+1) ekuivalen karena |xₙ − yₙ| = 1/(n(n+1)) → 0. Dalam metode Kuratowski berbasis 0, κ(xₙ) konvergen di penutup citra ke fungsi κ̄ dengan κ̄(0) = 1 dan κ̄(1) = 0, yang mewakili titik baru 1. Latihan: periksa apakah barisan uₙ = 1/n dan vₙ = 2/n ekuivalen di ℚ.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menggunakan metrik dasar Buku 01, tidak mengulang teori terbuka dan tertutup Buku 02 atau kontinuitas dan barisan Buku 03, tidak membahas titik tetap kontraktif Buku 20, serta tidak membangun bilangan real seperti Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Perbandingan ini menghubungkan definisi abstrak kelas Cauchy dengan representasi konkret melalui ruang fungsi.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menganggap barisan Cauchy yang berbeda selalu mewakili titik berbeda, padahal barisan yang selisih jaraknya menuju nol berada dalam kelas yang sama.</p>
  </details>

  <details>
  <summary><h3>E. Aplikasi: penyempurnaan Q secara abstrak terhadap metrik |x − y| dan batas cakupan R</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengidentifikasi penyempurnaan ℚ dengan ℝ melalui kelas barisan Cauchy dan membedakan hasil tersebut dari konstruksi bilangan real.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menjelaskan bahwa penyempurnaan metrik ℚ menghasilkan ruang isometrik dengan ℝ tanpa menganggap identifikasi itu sebagai konstruksi aksiomatik ℝ.</p>

  <h4>Poin bahasan</h4>
  <p>Dengan metrik d(p,q) = |p − q|, ℚ tidak lengkap, dan kelas barisan Cauchy rasional membentuk ruang lengkap yang memuat ℚ secara rapat. ℝ dengan metrik biasa juga lengkap dan ℚ rapat di dalamnya, sehingga ketunggalan penyempurnaan memberikan isometri yang mempertahankan setiap bilangan rasional (Munkres, 2000, §43; Carothers, 2000).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Penyempurnaan abstrak ℚ ialah ruang lengkap Q̂ dengan isometri i: ℚ → Q̂ yang citranya rapat; kesimpulan ketunggalan memberi isometri F: Q̂ → ℝ dengan F(i(q)) = q untuk setiap q di ℚ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil kelas [(qₙ)] dari barisan Cauchy rasional; (2) tetapkan F([(qₙ)]) = limₙ→∞ qₙ di ℝ; (3) berlaku d̂([(qₙ)],[(rₙ)]) = limₙ→∞ |qₙ − rₙ| = |F([(qₙ)]) − F([(rₙ)])|.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk qₙ = 1 + 1/n, kelas [(qₙ)] menentukan titik di Q̂ yang dipetakan oleh F ke 1, sebab limₙ→∞ qₙ = 1; jarak titik itu dari i(1/2) adalah |1 − 1/2| = 1/2. Latihan: tentukan citra di bawah F dari kelas barisan qₙ = 2 − 1/n dan jaraknya dari i(1).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menggunakan metrik dasar Buku 01, tidak mengulang teori terbuka dan tertutup Buku 02 atau kontinuitas dan barisan Buku 03, tidak membahas titik tetap kontraktif Buku 20, serta tidak membangun bilangan real seperti Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Aplikasi ini memakai ketunggalan pada subbab B dan membedakan hasil analisis metrik dari konstruksi real yang dibahas dalam Calculus Buku 39.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyatakan bahwa teorema penyempurnaan sendiri membangun ℝ dari awal, padahal teorema tersebut hanya mengidentifikasi suatu penyempurnaan dengan ℝ yang sudah diketahui lengkap.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Metrik Lengkap dan Ruang Poles (G_δ Sets)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas keterlengkapan sebagai sifat topologi, metrik lengkap yang kompatibel pada himpunan terbuka dan himpunan G_δ, serta ruang Poles. Contoh utama menunjukkan bahwa bilangan irasional tidak lengkap dengan metrik biasa, tetapi completely metrizable.</p>

  <details>
  <summary><h3>A. Definisi ruang dapat dilengkapi (completely metrizable) dan ruang Poles</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membedakan kelengkapan suatu metrik dari kemungkinan memberi ruang topologis metrik kompatibel yang lengkap.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan apakah suatu ruang metrizable completely metrizable dan apakah ruang itu Poles.</p>

  <h4>Poin bahasan</h4>
  <p>Metrik yang lengkap menginduksi topologi yang sama dengan topologi ruang merupakan syarat completely metrizable, meskipun metrik lain pada ruang itu mungkin tidak lengkap (Munkres, 2000, §43). Ruang Poles adalah ruang topologis yang metrizable, separabel, dan completely metrizable.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ruang topologis X completely metrizable jika terdapat metrik lengkap ρ pada X yang menginduksi topologi X; X disebut ruang Poles jika selain itu X separabel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) ρ adalah metrik lengkap pada X; (2) τρ = τ; (3) jika X separabel, maka X adalah ruang Poles.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada R, metrik ρ(x,y)=|x−y| lengkap dan menginduksi topologi biasanya, sehingga R adalah ruang Poles karena Q rapat dan terhitung. Latihan: tentukan apakah himpunan satu titik dengan metrik nol adalah ruang Poles.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan berfokus pada kelengkapan dan keterlengkapan topologis; Buku 01 membahas metrik dasar, Buku 02 topologi terbuka dan tertutup, Buku 03 kontinuitas dan barisan, Buku 20 titik tetap kontraktif, sedangkan Calculus Buku 39 membahas konstruksi real.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep ini menjadi landasan bagi teorema kategori Baire untuk ruang lengkap pada Munkres §48.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyimpulkan bahwa ruang tidak completely metrizable hanya karena satu metrik tertentu pada ruang itu tidak lengkap.</p>
  </details>

  <details>
  <summary><h3>B. Himpunan terbuka U di dalam ruang lengkap dapat diberi metrik lengkap ekuivalen</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa cara mengganti metrik pada himpunan terbuka agar topologinya tetap sama dan metriknya menjadi lengkap.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menerangkan mengapa setiap himpunan terbuka dalam ruang metrik lengkap adalah completely metrizable.</p>

  <h4>Poin bahasan</h4>
  <p>Jika X lengkap dan U terbuka di X, metrik pada U dapat diperkuat dengan suku yang mengukur kedekatan ke komplemen sehingga barisan Cauchy tidak mendekati batas U (Munkres, 2000, §43). Metrik baru menginduksi topologi subruang yang sama, tetapi kelengkapannya tidak mengharuskan metrik subruang semula lengkap.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk U terbuka dalam ruang metrik lengkap (X,d), U completely metrizable jika terdapat metrik lengkap ρ pada U yang menginduksi topologi subruang U.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tetapkan F=X\U; (2) untuk F tidak kosong, tetapkan ρ(x,y)=d(x,y)+|1/d(x,F)−1/d(y,F)|; (3) jika F kosong, ambil ρ=d.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk U=(0,1) dalam R dengan d(x,y)=|x−y|, F=R\U dan d(1/3,F)=1/3, d(1/2,F)=1/2; maka ρ(1/3,1/2)=1/6+|3−2|=7/6. Latihan: hitung ρ(1/4,3/4) untuk U=(0,1).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya mencakup metrik lengkap ekuivalen pada himpunan terbuka; Buku 01 membahas metrik dasar, Buku 02 terbuka dan tertutup, Buku 03 kontinuitas dan barisan, Buku 20 titik tetap kontraktif, sedangkan Calculus Buku 39 membahas konstruksi real.</p>

  <h4>Keterkaitan</h4>
  <p>Konstruksi ini adalah kasus dasar yang dipakai untuk membuktikan keterlengkapan topologis himpunan G_δ.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menganggap metrik subruang pada setiap himpunan terbuka otomatis lengkap.</p>
  </details>

  <details>
  <summary><h3>C. Konstruksi metrik Alexandroff d*(x, y) = d(x, y) + |1/d(x, F) − 1/d(y, F)|</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan fungsi jarak ke komplemen sebagai penghalang bagi barisan Cauchy untuk mencapai batas himpunan terbuka.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menggunakan metrik Alexandroff dan menjelaskan peran suku kebalikan jarak ke F.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk F tertutup dan U=X\F, setiap x di U memiliki d(x,F) positif; suku kebalikan jarak membuat titik yang mendekati F berjauhan dalam metrik baru (Munkres, 2000, §43). Metrik tersebut lengkap apabila d lengkap, dan menginduksi topologi subruang U.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk F=X\U tidak kosong, d(x,F)=inf{d(x,z):z∈F} dan d*(x,y)=d(x,y)+|1/d(x,F)−1/d(y,F)| bagi x,y∈U.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung r(x)=d(x,F), r(y)=d(y,F); (2) hitung s=|1/r(x)−1/r(y)|; (3) tetapkan d*(x,y)=d(x,y)+s.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk X=R, U=(0,1), x=1/3 dan y=1/2, jarak ke F=R\(0,1) masing-masing 1/3 dan 1/2, sehingga d*(x,y)=1/6+1=7/6. Latihan: hitung d*(1/5,2/5) pada U yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membatasi diri pada konstruksi metrik Alexandroff untuk komplemen tertutup; Buku 01 membahas metrik dasar, Buku 02 terbuka dan tertutup, Buku 03 kontinuitas dan barisan, Buku 20 titik tetap kontraktif, sedangkan Calculus Buku 39 membahas konstruksi real.</p>

  <h4>Keterkaitan</h4>
  <p>Metrik Alexandroff digunakan langsung dalam pembuktian bahwa himpunan terbuka dan himpunan G_δ dalam ruang lengkap completely metrizable.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah memakai rumus ini saat F kosong atau saat x berada di F, sehingga penyebutnya tidak terdefinisi.</p>
  </details>

  <details>
  <summary><h3>D. Irisan terhitung himpunan terbuka (G_δ) dalam ruang lengkap tetap completely metrizable</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa bagaimana keterbukaan terhitung dalam ruang lengkap menghasilkan metrik lengkap yang kompatibel pada irisan tersebut.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menyatakan teorema G_δ dan memahami bahwa metrik subruang awal tidak harus lengkap.</p>

  <h4>Poin bahasan</h4>
  <p>Jika X bermetrik lengkap dan A=irisan U_n untuk n=1,2,… dengan setiap U_n terbuka, maka A completely metrizable (Munkres, 2000, §43). Metrik lengkap yang kompatibel dapat dibangun dengan menggabungkan metrik awal dan ukuran yang mencegah barisan Cauchy mendekati setiap komplemen X\U_n.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan A disebut G_δ dalam X jika terdapat himpunan terbuka U_n⊆X untuk setiap bilangan bulat positif n sehingga A=irisan seluruh U_n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tuliskan A=irisan U_n; (2) tetapkan F_n=X\U_n; (3) lengkapi topologi relatif pada A dengan mengendalikan jarak ke setiap F_n.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam R, A=irisan_{n≥1}{x∈R: |x−0| lebih dari 0 dan |x−q_n| lebih dari 0 untuk setiap q_n dalam daftar rasional} dapat disederhanakan menjadi irisan_{n≥1}(R\{q_n})=R\Q, dengan (q_n) daftar Q. Latihan: tuliskan R\{0} sebagai satu irisan terhitung himpunan terbuka.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas teorema G_δ dalam ruang lengkap; Buku 01 membahas metrik dasar, Buku 02 terbuka dan tertutup, Buku 03 kontinuitas dan barisan, Buku 20 titik tetap kontraktif, sedangkan Calculus Buku 39 membahas konstruksi real.</p>

  <h4>Keterkaitan</h4>
  <p>Teorema ini menjelaskan mengapa ruang bilangan irasional merupakan ruang Poles meskipun metrik subruangnya tidak lengkap.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyimpulkan bahwa metrik subruang pada irisan G_δ selalu lengkap, padahal yang dijamin adalah adanya metrik lengkap kompatibel.</p>
  </details>

  <details>
  <summary><h3>E. Contoh himpunan irasional R \ Q sebagai ruang G_δ lengkap secara topologis</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menerapkan teorema G_δ pada himpunan irasional dan membedakan metrik biasanya dari metrik lengkap kompatibel.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menunjukkan bahwa R\Q adalah ruang Poles dan mengidentifikasi alasan metrik biasanya tidak lengkap.</p>

  <h4>Poin bahasan</h4>
  <p>Karena Q terhitung, R\Q merupakan irisan terhitung himpunan terbuka R\{q_n}, dengan (q_n) suatu enumerasi Q; teorema G_δ di ruang lengkap menyatakan bahwa ruang itu completely metrizable (Munkres, 2000, §43). Ruang tersebut separabel karena bilangan aljabar irasional merupakan himpunan terhitung yang rapat di R\Q, sehingga R\Q adalah ruang Poles.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>R\Q={x∈R: x bukan bilangan rasional}; untuk enumerasi Q={q_1,q_2,…}, berlaku R\Q=irisan_{n≥1}(R\{q_n}).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Q=gabungan_{n≥1}{q_n}; (2) R\Q=irisan_{n≥1}(R\{q_n}); (3) setiap R\{q_n} terbuka dalam R.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bilangan √2 termasuk R\Q, sedangkan barisan rasional q_n=⌊10^n√2⌋/10^n konvergen ke √2; jadi metrik biasa pada R\Q tidak lengkap, tetapi teorema G_δ menjamin adanya metrik kompatibel yang lengkap. Latihan: tentukan apakah barisan rasional ⌊10^nπ⌋/10^n memiliki limit di R\Q.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menggunakan bilangan irasional sebagai contoh teorema G_δ; Buku 01 membahas metrik dasar, Buku 02 terbuka dan tertutup, Buku 03 kontinuitas dan barisan, Buku 20 titik tetap kontraktif, sedangkan Calculus Buku 39 membahas konstruksi real.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh ini menghubungkan keterlengkapan topologis dengan separabilitas dalam definisi ruang Poles.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyebut metrik biasanya pada R\Q lengkap karena limit barisan rasional yang digunakan justru berada di luar R\Q.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Strategi Uji Kelengkapan dan Kesalahan Umum</h2></summary>

<p><strong>Catatan:</strong> Bab ini membandingkan strategi untuk membuktikan kelengkapan atau ketaklengkapan ruang metrik, sekaligus menyoroti batas antara sifat metrik dan sifat topologis. Pembahasan ditutup dengan jembatan konseptual menuju teorema titik tetap Banach.</p>

  <details>
  <summary><h3>A. Peta keputusan: subruang tertutup, Cantor, produk, atau ekstensi</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa cara memilih kriteria kelengkapan berdasarkan bentuk ruang dan informasi yang tersedia.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan apakah bukti kelengkapan lebih tepat memakai subruang tertutup, teorema Cantor, produk, atau penyelesaian.</p>

  <h4>Poin bahasan</h4>
  <p>Jika X lengkap dan A tertutup dalam X, maka A lengkap dengan metrik terinduksi; sebaliknya, subruang lengkap A tertutup dalam X. Teorema irisan Cantor menyatakan bahwa irisan himpunan tertutup tak kosong yang bersarang dengan diameter menuju nol adalah satu titik dalam ruang lengkap (Munkres, 2000, §43; Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Metrik terinduksi pada A ⊆ X ialah d_A(a,b) = d(a,b) untuk a,b ∈ A; diameter E ialah diam(E) = sup{d(x,y): x,y ∈ E).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Periksa apakah ruang merupakan subruang tertutup dari ruang lengkap. (2) Jika tersedia himpunan tertutup bersarang, hitung batas diameter irisannya. (3) Untuk produk berhingga, periksa kelengkapan setiap faktor dengan metrik produk.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada R dengan metrik biasa, A = [0,1] tertutup sehingga lengkap; himpunan F_n = [0,1/n] bersarang, tertutup, dan diam(F_n) = 1/n, sehingga irisan semua F_n adalah {0}. Latihan: Tentukan irisan semua G_n = [2, 2 + 1/n] dan hitung diam(G_5).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memakai metrik dasar dari Buku 01, konsep terbuka dan tertutup dari Buku 02, kontinuitas dan barisan dari Buku 03, bukan teori titik tetap kontraktif Buku 20 atau konstruksi real Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Kriteria subruang tertutup menghubungkan kelengkapan dalam bab ini dengan pembahasan himpunan tertutup pada Buku 02.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan teorema subruang tertutup tanpa memastikan bahwa ruang induknya lengkap tidak membuktikan kelengkapan subruang.</p>
  </details>

  <details>
  <summary><h3>B. Memilih barisan Cauchy penyangkal untuk membuktikan ketaklengkapan</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa cara membangun barisan Cauchy yang tidak memiliki limit di dalam ruang yang sedang diuji.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan ketaklengkapan dengan memilih barisan Cauchy dan menunjukkan bahwa kandidat limitnya berada di luar ruang.</p>

  <h4>Poin bahasan</h4>
  <p>Satu barisan Cauchy tanpa limit dalam X cukup untuk membuktikan bahwa X tidak lengkap. Dalam ruang metrik, kelengkapan berarti setiap barisan Cauchy memiliki limit di ruang itu (Munkres, 2000, §43; Ó Searcóid, 2006).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Barisan (x_n) di X Cauchy jika untuk setiap ε lebih dari 0 terdapat N sehingga d(x_m,x_n) kurang dari ε untuk semua m,n ≥ N; X lengkap jika setiap barisan Cauchy di X konvergen ke suatu titik X.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pilih (x_n) ⊆ X yang diduga mendekati titik batas yang tidak termasuk X. (2) Buktikan bahwa untuk setiap ε lebih dari 0, jarak d(x_m,x_n) kurang dari ε saat m,n cukup besar. (3) Andaikan x_n konvergen ke x ∈ X, lalu gunakan ketunggalan limit atau sifat ruang untuk memperoleh kontradiksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di Q dengan metrik biasa, x_n = 1 + 1/n adalah Cauchy dan konvergen di R ke 1, yang justru termasuk Q; jadi contoh itu tidak menegasikan kelengkapan Q. Sebagai gantinya, ambil x_n sebagai pendekatan desimal rasional berhingga ke √2: barisan itu Cauchy di Q dan tidak memiliki limit di Q. Latihan: Tunjukkan bahwa x_n = 1/n di ruang (0,1) merupakan barisan Cauchy yang tidak konvergen di ruang tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini mengandalkan metrik dasar Buku 01, konsep terbuka dan tertutup Buku 02, serta barisan Buku 03, tanpa membahas titik tetap kontraktif Buku 20 atau konstruksi real Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Barisan Cauchy penyangkal menjadi pasangan metode pembuktian dengan kriteria kelengkapan yang digunakan dalam Bab 17A.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan barisan pendekatan √2 sebagai penyangkal di Q tanpa menjelaskan bahwa limitnya bukan bilangan rasional membuat alasan ketaklengkapan tidak lengkap.</p>
  </details>

  <details>
  <summary><h3>C. Membedakan kelengkapan metrik dari sifat topologis murni</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa mengapa kelengkapan bergantung pada metrik, meskipun beberapa metrik dapat menghasilkan topologi yang sama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membedakan kelengkapan suatu metrik dari sifat yang hanya ditentukan oleh topologi ruang.</p>

  <h4>Poin bahasan</h4>
  <p>Kelengkapan bukan sifat topologis murni karena metrik-metrik yang menghasilkan topologi sama dapat berbeda dalam kelengkapan. Pada R, metrik biasa lengkap, sedangkan metrik d(x,y) = |f(x) − f(y)| dengan f(x) = arctan x menghasilkan topologi biasa tetapi tidak lengkap (Munkres, 2000, §20, §43; Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua metrik d dan ρ pada X setara secara topologis jika keduanya menghasilkan himpunan terbuka yang sama; kelengkapan dinilai terhadap masing-masing metrik, bukan hanya terhadap topologi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tetapkan f(x) = arctan x untuk x ∈ R. (2) Definisikan ρ(x,y) = |f(x) − f(y)|. (3) Ambil x_n = n; maka (x_n) Cauchy terhadap ρ, tetapi tidak memiliki limit dalam R terhadap ρ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk x_n = n, berlaku ρ(x_m,x_n) = |arctan m − arctan n| yang menuju nol seragam saat m,n menuju tak hingga, sehingga barisan Cauchy; jika x_n konvergen terhadap ρ ke x ∈ R, maka arctan x_n konvergen ke arctan x, padahal arctan n menuju π/2 dan π/2 bukan arctan dari bilangan real mana pun. Latihan: Periksa apakah barisan x_n = −n Cauchy terhadap metrik ρ tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menggunakan metrik dasar Buku 01, topologi dari Buku 02, dan barisan Buku 03; ia tidak mengembangkan titik tetap kontraktif Buku 20 atau konstruksi real Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Perbedaan antara metrik dan topologi ini menjelaskan mengapa ekuivalensi topologis saja tidak cukup untuk memindahkan kesimpulan kelengkapan.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa dua metrik yang menghasilkan topologi sama harus sama-sama lengkap adalah keliru.</p>
  </details>

  <details>
  <summary><h3>D. Kesalahan klasik: mengira barisan d(x_n, x_{n+1}) → 0 selalu Cauchy</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa perbedaan antara jarak antarsuku berurutan yang mengecil dan syarat Cauchy yang mengendalikan semua pasangan suku.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menguji klaim keliru tersebut dengan membedakan kontrol jarak lokal dari kontrol jarak ekor barisan.</p>

  <h4>Poin bahasan</h4>
  <p>Syarat Cauchy mengharuskan d(x_m,x_n) kecil untuk setiap m,n yang cukup besar, bukan hanya untuk pasangan berurutan. Barisan jumlah parsial harmonik di R memiliki jarak antarsuku berurutan menuju nol tetapi tidak Cauchy karena tidak terbatas (Munkres, 2000, §21, §43; Carothers, 2000).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk barisan (x_n), kondisi d(x_n,x_{n+1}) → 0 hanya membatasi jarak suku berurutan; kondisi Cauchy menuntut bahwa untuk setiap ε lebih dari 0 terdapat N sehingga d(x_m,x_n) kurang dari ε bagi semua m,n ≥ N.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tetapkan x_n = Σ_{k=1}^n 1/k di R. (2) Hitung |x_{n+1} − x_n| = 1/(n+1), yang menuju nol. (3) Untuk setiap N, x_{2N} − x_N = Σ_{k=N+1}^{2N} 1/k ≥ 1/2, sehingga barisan bukan Cauchy.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada barisan x_n = Σ_{k=1}^n 1/k, jarak antarsuku berurutan ialah 1/(n+1) dan menuju nol, tetapi x_{2N} − x_N ≥ N/(2N) = 1/2 untuk setiap N; jadi syarat Cauchy gagal. Latihan: Untuk y_n = √n, hitung |y_{n+1} − y_n| dan tentukan apakah (y_n) Cauchy di R.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memakai metrik dasar Buku 01, konsep barisan Buku 03, dan kelengkapan Buku 17, bukan titik tetap kontraktif Buku 20 atau konstruksi real Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh ini memperjelas syarat barisan Cauchy yang menjadi dasar pembuktian kelengkapan dan ketaklengkapan.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa (x_n) Cauchy hanya dari d(x_n,x_{n+1}) → 0 mengabaikan jarak antara suku-suku yang tidak berurutan.</p>
  </details>

  <details>
  <summary><h3>E. Pengantar jembatan menuju teorema titik tetap Banach (Buku 20)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa bagaimana kelengkapan menjamin limit iterasi dalam argumen titik tetap kontraktif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan peran kelengkapan dalam membuktikan bahwa iterasi kontraksi menuju titik tetap.</p>

  <h4>Poin bahasan</h4>
  <p>Jika T adalah kontraksi pada ruang metrik lengkap, iterasi x_{n+1} = T(x_n) membentuk barisan Cauchy dan konvergen di ruang tersebut. Kekonvergenan saja belum menghasilkan titik tetap tanpa kesinambungan T, yang dipenuhi oleh setiap kontraksi (Munkres, 2000, §43; Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemetaan T: X → X adalah kontraksi jika terdapat q dengan 0 ≤ q kurang dari 1 sehingga d(Tx,Ty) ≤ q d(x,y) untuk semua x,y ∈ X.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tetapkan x_{n+1} = T(x_n). (2) Gunakan d(x_n,x_{n+1}) ≤ q^n d(x_0,x_1) untuk mengendalikan ekor dengan deret geometri. (3) Dari kelengkapan, peroleh x_n → p; kesinambungan T memberi T(p) = p.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada R, tetapkan T(x) = x/2 + 1 dan x_0 = 0; iterasinya memenuhi x_n = 2(1 − 2^(−n)), sehingga x_n menuju 2 dan T(2) = 2. Latihan: Untuk S(x) = x/3 + 2 pada R dan x_0 = 0, hitung x_1, x_2, dan titik tetap S.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memakai metrik dasar Buku 01, himpunan tertutup Buku 02, barisan Buku 03, dan kelengkapan bab ini sebagai prasyarat; pembuktian penuh titik tetap kontraktif ditempatkan di Buku 20, sedangkan konstruksi real dibahas di Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Bab ini menyiapkan peran kelengkapan yang akan digunakan secara sistematis dalam teorema titik tetap Banach pada Buku 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap kontraksi pada ruang yang tidak lengkap selalu memiliki titik tetap mengabaikan kemungkinan limit iterasi berada di luar ruang.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Sintesis Kelengkapan dan Batas Cakupan</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum kriteria kelengkapan, contoh kanonik, dan peran ruang lengkap dalam analisis serta topologi. Bab ini juga menandai topik yang dikembangkan dalam buku lain agar pembuktian tidak menggandakan cakupan buku terkait.</p>

  <details>
  <summary><h3>A. Ringkasan ekuivalensi Cauchy, irisan Cantor, dan deret mutlak di Banach</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa hubungan kriteria kelengkapan melalui barisan Cauchy, himpunan tertutup bersarang, dan deret yang jumlah norma sukunya konvergen.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menyatakan kriteria kelengkapan dan menerapkannya untuk memastikan konvergensi barisan Cauchy atau deret mutlak.</p>

  <h4>Poin bahasan</h4>
  <p>Dalam ruang metrik, kelengkapan berarti setiap barisan Cauchy konvergen di ruang itu; kriteria irisan Cantor memerlukan himpunan tertutup tak kosong bersarang dengan diameter menuju nol. Dalam ruang Banach, jika jumlah norma suku suatu deret terbatas, deret vektornya konvergen, sedangkan kebalikan kedua kriteria tersebut memerlukan hipotesis yang sesuai (Munkres, 2000; Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Barisan (xₙ) di (X,d) disebut Cauchy jika untuk setiap ε lebih dari 0 ada N sehingga m,n ≥ N mengakibatkan d(xₘ,xₙ) kurang dari ε; X lengkap jika setiap barisan Cauchy di X mempunyai limit di X.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Cauchy: untuk setiap ε lebih dari 0, ada N sehingga m,n ≥ N mengakibatkan d(xₘ,xₙ) kurang dari ε; (2) Cantor: F₁ ⊇ F₂ ⊇ ⋯, setiap Fₙ tertutup tak kosong, dan diam(Fₙ) menuju 0 mengakibatkan irisan semua Fₙ berisi tepat satu titik dalam ruang lengkap; (3) Jika Σ‖xₙ‖ konvergen di Banach, maka Σxₙ konvergen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di ℝ dengan metrik biasa, Fₙ = [0, 1/n] tertutup, bersarang, dan berdiameter 1/n yang menuju 0; irisannya adalah {0}. Latihan: Tentukan irisan keluarga Fₙ = [2, 2 + 1/n] untuk n bilangan bulat positif.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini memakai metrik dasar Buku 01, konsep terbuka dan tertutup Buku 02, serta kontinuitas dan barisan Buku 03; titik tetap kontraktif dibahas di Buku 20 dan konstruksi real di Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Kriteria-kriteria ini menghubungkan sifat barisan dan himpunan tertutup dengan keberadaan limit yang diperlukan dalam analisis real.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan kriteria Cantor tanpa memastikan setiap himpunan tertutup dan tidak kosong dapat menghasilkan kesimpulan kelengkapan yang tidak sah.</p>
  </details>

  <details>
  <summary><h3>B. Daftar contoh kanonik ruang lengkap versus tak lengkap</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguji kelengkapan pada ruang bilangan dan subruang metrik yang menjadi contoh standar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membedakan kelengkapan ruang dari kelengkapan subruangnya dengan memeriksa barisan Cauchy yang relevan.</p>

  <h4>Poin bahasan</h4>
  <p>Ruang ℝ dengan metrik biasa lengkap, dan setiap ruang metrik kompak lengkap. Sebaliknya, ℚ dengan metrik biasa tak lengkap karena terdapat barisan rasional Cauchy yang limitnya irasional, sedangkan subruang terbuka tak kosong dari ℝ umumnya tidak lengkap dengan metrik warisan (Munkres, 2000; Ó Searcóid, 2006).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Metrik warisan pada A ⊆ X adalah pembatasan d ke A × A; kelengkapan A dinilai terhadap barisan Cauchy dalam metrik tersebut, bukan terhadap barisan yang Cauchy hanya di ruang induk.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Di ℚ, pilih qₙ sebagai pendekatan desimal terpotong ke √2 dengan n angka di belakang koma; (2) berlaku |qₘ − qₙ| ≤ 10 pangkat minus n untuk m ≥ n; (3) barisan itu Cauchy di ℚ, tetapi tidak memiliki limit di ℚ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ambil qₙ = ⌊10ⁿ√2⌋/10ⁿ; qₙ rasional dan barisan ini Cauchy karena |qₘ − qₙ| ≤ 10 pangkat minus n untuk m ≥ n, tetapi limitnya √2 yang bukan anggota ℚ. Latihan: Berikan barisan rasional Cauchy lain yang limitnya bukan bilangan rasional.</p>

  <h4>Batas Cakupan</h4>
  <p>Uji contoh ini mengandaikan metrik dasar Buku 01, topologi subruang Buku 02, dan barisan Buku 03; konstruksi bilangan real dirujuk ke Calculus Buku 39, sedangkan titik tetap kontraktif ke Buku 20.</p>

  <h4>Keterkaitan</h4>
  <p>Perbandingan ℝ, ℚ, dan subruangnya memberi model konkret bagi proses penyempurnaan ruang metrik.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa subruang dari ruang lengkap pasti lengkap mengabaikan kemungkinan limit barisan Cauchy berada di luar subruang.</p>
  </details>

  <details>
  <summary><h3>C. Rujukan batas cakupan ke Calculus Buku 39 (konstruksi bilangan real)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membatasi pembahasan konstruksi ℝ dan menjelaskan kaitannya dengan kelengkapan ℚ.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan mengapa konstruksi bilangan real menjadi dasar bagi contoh ruang lengkap tanpa mengulang konstruksi tersebut.</p>

  <h4>Poin bahasan</h4>
  <p>Dengan metrik biasa, ℚ tidak lengkap, sementara ℝ lengkap; salah satu cara memahami hubungan ini adalah melalui penyempurnaan ℚ. Konstruksi bilangan real dari kelas ekuivalensi barisan Cauchy atau dari potongan Dedekind berada di luar pembuktian bab ini dan dirujuk ke Calculus Buku 39 (Munkres, 2000; Carothers, 2000).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Penyempurnaan ruang metrik X adalah ruang lengkap yang memuat salinan isometrik X sebagai subruang rapat; setiap titik penyempurnaan dapat dipandang sebagai kelas ekuivalensi barisan Cauchy di X.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil barisan Cauchy (qₙ) di ℚ; (2) identifikasi dua barisan jika jarak suku-suku bersesuaian menuju 0; (3) kelas [qₙ] menjadi titik penyempurnaan dan dapat mewakili limit irasional.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Barisan qₙ = ⌊10ⁿ√2⌋/10ⁿ menentukan kelas Cauchy di ℚ yang mewakili √2 dalam penyempurnaan ℚ. Latihan: Nyatakan bilangan real yang diwakili kelas barisan rasional qₙ = ⌊10ⁿπ⌋/10ⁿ.</p>

  <h4>Batas Cakupan</h4>
  <p>Konstruksi real dirujuk ke Calculus Buku 39; Buku 01 membahas metrik dasar, Buku 02 membahas terbuka dan tertutup, Buku 03 membahas kontinuitas dan barisan, sedangkan Buku 20 membahas titik tetap kontraktif.</p>

  <h4>Keterkaitan</h4>
  <p>Penyempurnaan ℚ menjelaskan mengapa limit Cauchy yang hilang dari ℚ tersedia di ℝ.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan kelas barisan Cauchy dengan satu barisan tertentu mengabaikan relasi ekuivalensi yang mendefinisikan titik penyempurnaan.</p>
  </details>

  <details>
  <summary><h3>D. Rujukan batas cakupan ke Buku 20 (pemetaan kontraktif &amp; titik tetap)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengisolasi penggunaan kelengkapan dalam teorema titik tetap untuk pemetaan kontraktif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengenali hipotesis kelengkapan dan kontraksi yang menjamin keberadaan serta ketunggalan titik tetap.</p>

  <h4>Poin bahasan</h4>
  <p>Teorema titik tetap Banach menyatakan bahwa pemetaan kontraktif dari ruang metrik lengkap tak kosong ke dirinya mempunyai tepat satu titik tetap. Pembuktian melalui iterasi dan estimasi jarak geometris dirujuk ke Buku 20, sementara bab ini menekankan bahwa kelengkapan menyediakan limit iterasi di dalam ruang (Munkres, 2000; Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemetaan T: X → X kontraktif jika terdapat k dengan 0 ≤ k kurang dari 1 sehingga d(Tx,Ty) ≤ k d(x,y) untuk semua x,y di X; titik tetap adalah p ∈ X dengan T(p) = p.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pilih x₀ ∈ X dan tetapkan xₙ₊₁ = T(xₙ); (2) berlaku d(xₙ₊₁,xₙ) ≤ kⁿd(x₁,x₀); (3) kelengkapan memberi limit p bagi iterasi, lalu kekontinuan T memberi T(p) = p.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada X = ℝ, T(x) = x/2 kontraktif dengan k = 1/2 dan titik tetapnya p = 0, sebab x = x/2 tepat ketika x = 0. Latihan: Untuk T(x) = x/3 + 2 pada ℝ, tentukan konstanta kontraksi dan titik tetapnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Teorema titik tetap dan pembuktiannya menjadi cakupan Buku 20; Buku 01 membahas metrik dasar, Buku 02 terbuka dan tertutup, Buku 03 kontinuitas dan barisan, serta Calculus Buku 39 konstruksi real.</p>

  <h4>Keterkaitan</h4>
  <p>Teorema ini menunjukkan bahwa kelengkapan bukan sekadar sifat abstrak, melainkan hipotesis untuk menjamin solusi persamaan T(p) = p.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan keberadaan titik tetap hanya dari kontraksi tanpa mensyaratkan kelengkapan ruang dapat keliru.</p>
  </details>

  <details>
  <summary><h3>E. Daftar periksa akhir sifat kelengkapan dan penyempurnaan</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa hipotesis yang harus diverifikasi saat menguji kelengkapan atau menggunakan penyempurnaan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menyusun pemeriksaan singkat atas barisan Cauchy, limit dalam ruang, dan kepadatan subruang.</p>

  <h4>Poin bahasan</h4>
  <p>Kelengkapan harus diuji dengan barisan Cauchy dalam metrik ruang yang sedang dibahas, lalu dipastikan limitnya berada di ruang itu. Penyempurnaan melengkapi kekurangan limit tanpa mengubah jarak pada salinan isometrik ruang asal (Munkres, 2000; Ó Searcóid, 2006).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Subruang A rapat di X jika setiap bola terbuka berpusat di titik X beririsan dengan A; penyematan isometrik i: A → X memenuhi d(i(a),i(b)) = d(a,b) untuk semua a,b ∈ A.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tetapkan ruang dan metrik yang diuji; (2) ambil barisan Cauchy sembarang dan uji keberadaan limit di ruang itu; (3) untuk penyempurnaan, verifikasi kelengkapan, kepadatan citra, dan pelestarian jarak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>ℚ rapat di ℝ karena setiap interval terbuka tak kosong memuat bilangan rasional, dan ℝ lengkap dengan metrik biasa; karena itu ℝ adalah model penyempurnaan ℚ. Latihan: Periksa apakah himpunan bilangan bulat ℤ rapat di ℝ dengan metrik biasa.</p>

  <h4>Batas Cakupan</h4>
  <p>Daftar periksa ini menggunakan metrik dasar Buku 01, topologi subruang Buku 02, barisan Buku 03, titik tetap Buku 20, dan konstruksi real Calculus Buku 39 sebagai rujukan batas cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Pemeriksaan ini menyatukan teknik pembuktian kelengkapan dengan konsep penyempurnaan yang mendasari konstruksi ℝ.</p>

  <h4>Kesalahan umum</h4>
  <p>Memeriksa hanya beberapa barisan Cauchy tertentu tidak membuktikan kelengkapan, yang menuntut kesimpulan untuk setiap barisan Cauchy.</p>
  </details>

  <details>
  <summary><h3>F. Pemetaan peran ruang lengkap dalam analisis real dan topologi lanjutan</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memetakan fungsi kelengkapan dalam pembuktian analisis dan hasil topologi yang lebih lanjut.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengidentifikasi peran kelengkapan dalam konvergensi deret, teorema titik tetap, dan teorema kategori Baire.</p>

  <h4>Poin bahasan</h4>
  <p>Kelengkapan menjamin bahwa limit barisan Cauchy dan deret yang memenuhi syarat tertentu tetap berada di ruang, sehingga mendukung argumen analisis. Ruang metrik lengkap juga menjadi lingkungan penting bagi teorema kategori Baire dan teorema titik tetap Banach (Munkres, 2000; Carothers, 2000).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ruang Baire adalah ruang topologis tempat irisan terhitung himpunan terbuka rapat tetap rapat; setiap ruang metrik lengkap merupakan ruang Baire.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Untuk setiap n ≥ 1, ambil Uₙ terbuka dan rapat dalam X; (2) pada ruang metrik lengkap, irisan semua Uₙ rapat; (3) akibatnya, setiap himpunan terbuka tak kosong beririsan dengan irisan tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>ℝ lengkap, sehingga teorema Baire menyatakan irisan terhitung himpunan terbuka rapat di ℝ tetap rapat; contohnya, irisan semua himpunan ℝ tanpa titik rasional tetap rapat karena himpunan irrasonal rapat di ℝ. Latihan: Berikan satu bilangan irasional dalam interval terbuka (0, 1).</p>

  <h4>Batas Cakupan</h4>
  <p>Penerapan ini memakai metrik dasar Buku 01, terbuka dan tertutup Buku 02, kontinuitas dan barisan Buku 03, titik tetap Buku 20, serta konstruksi real Calculus Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Kelengkapan menghubungkan analisis konvergensi dengan struktur topologis seperti sifat Baire dan hasil titik tetap.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan teorema Baire pada ruang metrik yang belum terbukti lengkap tanpa memeriksa hipotesis dapat menggugurkan kesimpulan kerapatan.</p>
  </details>

</details>
