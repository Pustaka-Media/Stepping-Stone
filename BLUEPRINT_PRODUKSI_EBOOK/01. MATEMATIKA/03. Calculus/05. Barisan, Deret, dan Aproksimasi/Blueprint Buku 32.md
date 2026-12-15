<h1>Deret Taylor dan Maclaurin</h1>

<p><strong>Catatan:</strong> Batas: deret Taylor dan Maclaurin beserta koefisien turunan, pengembangan fungsi dasar, deret binomial, ekspansi pada pusat sembarang, sisa Lagrange, batas galat, syarat kesetaraan fungsi dengan deretnya, serta aplikasi perhitungan nilai dan limit; deret pangkat umum beserta radius dan operasinya dibangun pada Buku 31, metode numerik praktis menjadi milik Buku 33, deret Fourier menjadi milik Buku 34, dan landasan formal kekonvergenan menjadi milik Buku 39.</p>

<h2>Daftar Bab Buku 32</h2>

<p><strong>Batas Cakupan:</strong> Buku ini menuntaskan gagasan aproksimasi yang dimulai dari deret pangkat. Rangkaiannya meliputi gagasan Taylor dari garis singgung ke orde tinggi, rumus koefisien Taylor dan Maclaurin, pengembangan eksponen dan trigonometri, deret logaritma dan pangkat pecah, deret binomial, ekspansi pada pusat sembarang, sisa Lagrange, pemilihan orde, syarat fungsi analitik, contoh fungsi tandingan, perhitungan limit, deret komposisi, dua bab latihan, kesalahan umum, peta keputusan, tinjauan terpadu, aplikasi numerik, latihan lintas topik, serta studi kasus pemilihan orde.</p>

<details>
<summary><h2>Bab 1: Gagasan Taylor: Dari Garis Singgung ke Aproksimasi Orde Tinggi</h2></summary>

<p><strong>Batas bab:</strong> Bab ini hanya membangun gagasan. Rumus koefisien, sisa, dan batas galat dibahas pada Bab 2 dan Bab 7.</p>

<p><strong>Catatan:</strong> Bab ini menjelaskan mengapa aproksimasi linear perlu ditingkatkan ordonya, lalu memperkenalkan gagasan polinomial yang menyesuaikan turunan fungsi di satu titik.</p>

  <details>
  <summary><h3>A. Aproksimasi linear dan batasnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan apa yang dicapai aproksimasi linear dan di mana ia meleset.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Garis singgung di pusat</li>
    <li>Cocok sampai turunan pertama</li>
    <li>Meleset jauh dari pusat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aproksimasi linear menyesuaikan nilai fungsi dan turunan pertamanya di satu titik. Karena hanya memuat dua informasi, ketelitiannya menurun cepat ketika titik menjauh dari pusat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aproksimasi linear di sekitar pusat $a$ diberikan oleh $T_1(x) = f(a) + f'(a)(x - a)$.</p>
<ol>
<li>Tentukan titik pusat $a$ yang nilai $f(a)$ dan $f'(a)$ mudah dihitung.</li>
<li>Susun polinomial linear $T_1(x) = f(a) + f'(a)(x - a)$.</li>
<li>Hitung $T_1(x)$ pada titik sasaran dekat $a$ serta titik yang lebih jauh, lalu bandingkan galatnya terhadap nilai acuan $f(x)$.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $f(x) = \sqrt{1+x}$ di $a=0$, $T_1(x) = 1 + \frac{x}{2}$. Di $x = 0,1$, $T_1(0,1) = 1,05$ sedangkan nilai aslinya $\sqrt{1,1} \approx 1,04881$ (galat $\approx 0,00119$).<br/><strong>Latihan:</strong> Hitung $T_1(0,5)$ untuk $\sqrt{1+x}$ dan bandingkan dengan $\sqrt{1,5} \approx 1,22474$.<br/><strong>Kunci:</strong> $T_1(0,5) = 1 + 0,25 = 1,25$, sehingga galatnya $|1,25 - 1,22474| \approx 0,02526$ (sekitar 21 kali lebih besar daripada galat di $x = 0,1$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menurunkan rumus galat aproksimasi linear; galat dibahas pada Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan garis singgung kalkulus dasar dan menjadi titik tolak seluruh Buku 32. Sumber: Paul's Online Math Notes, <em>Calculus II — Taylor Series</em>, gagasan aproksimasi bertingkat lebih baik.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap garis singgung tetap teliti jauh dari titik singgungnya.</p>

  </details>

  <details>
  <summary><h3>B. Menambah kesesuaian turunan kedua</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa penambahan suku kuadrat memperbaiki ketelitian aproksimasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku kuadratik</li>
    <li>Kesesuaian turunan kedua</li>
    <li>Perbaikan nilai</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menambahkan suku berpangkat dua memungkinkan polinomial menyesuaikan turunan kedua fungsi di pusat. Hasilnya lebih teliti daripada garis singgung pada titik yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Polinomial kuadratik Taylor di pusat $a$ adalah $T_2(x) = f(a) + f'(a)(x - a) + \frac{f''(a)}{2!}(x - a)^2$.</p>
<ol>
<li>Hitung $f(a)$, $f'(a)$, dan $f''(a)$ di pusat $a$.</li>
<li>Susun $T_2(x)$ dengan membagi $f''(a)$ oleh $2! = 2$.</li>
<li>Evaluasi $T_2(x)$ di titik uji untuk melihat pengurangan galat dibanding $T_1(x)$.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $\sqrt{1+x}$ di $a=0$, $T_2(x) = 1 + \frac{x}{2} - \frac{x^2}{8}$. Di $x = 0,1$, $T_2(0,1) = 1,04875$, sangat dekat ke nilai acuan $1,04881$ (galat $\approx 0,00006$).<br/><strong>Latihan:</strong> Hitung $T_2(0,2)$ untuk $\sqrt{1+x}$ dan bandingkan dengan $\sqrt{1,2} \approx 1,095445$.<br/><strong>Kunci:</strong> $T_2(0,2) = 1 + 0,1 - \frac{0,04}{8} = 1,095$, dengan galat $\approx 0,000445$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan orde; pemilihan orde menjadi isi Bab 8 dan Bab 20.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi alasan keberadaan suku orde tinggi. Sumber: MIT OpenCourseWare 18.01SC, <em>Notes: Taylor Series</em>, contoh aproksimasi linear dan kuadratik.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan suku kuadratik tanpa menyesuaikan turunan keduanya di pusat.</p>

  </details>

  <details>
  <summary><h3>C. Pola umum: menyesuaikan turunan sampai orde n</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan pola umum polinomial yang menyesuaikan turunan sampai orde ke-n.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesesuaian sampai orde n</li>
    <li>Banyak syarat</li>
    <li>Derajat polinomial</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Polinomial berderajat n memiliki n + 1 koefisien, sehingga dapat menyesuaikan nilai fungsi dan n turunannya di pusat. Inilah gagasan dasar polinomial Taylor.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat pencocokan turunan ke-$k$ di pusat $a$ menghasilkan koefisien $c_k = \frac{f^{(k)}(a)}{k!}$ sehingga $T_n^{(k)}(a) = f^{(k)}(a)$ untuk $k = 0, 1, \dots, n$.</p>
<ol>
<li>Hitung turunan berurutan $f^{(k)}(x)$ hingga orde $n$.</li>
<li>Evaluasi setiap turunan di pusat $x = a$.</li>
<li>Bagi setiap nilai $f^{(k)}(a)$ dengan $k!$ untuk memperoleh koefisien $(x-a)^k$.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $f(x) = \sqrt{1+x}$ di $a=0$, $f'''(x) = \frac{3}{8}(1+x)^{-5/2}$ sehingga $f'''(0) = \frac{3}{8}$ dan koefisien kubiknya $c_3 = \frac{3/8}{3!} = \frac{1}{16}$.<br/><strong>Latihan:</strong> Tentukan turunan keempat di $0$ dan koefisien orde empat $c_4$ untuk $f(x) = \sqrt{1+x}$.<br/><strong>Kunci:</strong> $f^{(4)}(x) = -\frac{15}{16}(1+x)^{-7/2}$, sehingga $f^{(4)}(0) = -\frac{15}{16}$ dan $c_4 = \frac{-15/16}{24} = -\frac{5}{128}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut pembuktian keunikan polinomial; keunikan dipakai dari Buku 31 Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menyiapkan rumus koefisien pada Bab 2. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §11.10 aproksimasi dengan polinomial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyusun polinomial berderajat n tanpa memeriksa jumlah koefisien yang tersedia.</p>

  </details>

  <details>
  <summary><h3>D. Mengapa pusat dipilih di titik yang mudah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih pusat aproksimasi berdasarkan kemudahan perhitungan turunan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan mudah dihitung</li>
    <li>Titik yang dekat dengan sasaran</li>
    <li>Pusat nol sebagai pilihan umum</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pusat dipilih agar turunan fungsi di titik itu mudah dihitung dan agar titik yang ingin dihampiri tidak terlalu jauh. Pusat nol menjadi pilihan umum karena menyederhanakan bentuk suku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemilihan pusat $a$ meminimalkan jarak $|x - a|$ sekaligus memastikan $f^{(k)}(a)$ terdefinisi dan mudah dihitung secara eksak.</p>
<ol>
<li>Identifikasi titik sasaran $x$ yang ingin dihampiri.</li>
<li>Daftar calon titik pusat $a$ di dekat $x$ yang nilai fungsi dan turunannya eksak atau sederhana.</li>
<li>Pilih $a$ dengan jarak $|x - a|$ terkecil agar laju konvergensi suku $(x-a)^k$ cepat.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk menghampiri $\sqrt{1,1}$ atau $\sqrt{4,1}$, pusat $a = 1$ (atau $a = 4$) dipilih karena $\sqrt{1} = 1$ dan seluruh turunannya berupa bilangan rasional sederhana.<br/><strong>Latihan:</strong> Tentukan pusat $a$ yang paling tepat untuk menghampiri $\ln(1,02)$ dan jelaskan alasannya.<br/><strong>Kunci:</strong> Pilih pusat $a = 1$ karena $\ln(1) = 0$, turunan $\ln x$ di $x=1$ bernilai bilangan bulat/rasional sederhana ($1, -1, 2, -6, \dots$), dan jarak $|1,02 - 1| = 0,02$ sangat kecil.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan pusat yang dioptimalkan secara numerik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan menjadi pertimbangan praktis pada Bab 20. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §6.3 aproksimasi polinomial.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih pusat jauh dari sasaran sehingga banyak suku diperlukan.</p>

  </details>

  <details>
  <summary><h3>E. Dari aproksimasi ke deret</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bagaimana aproksimasi berorde naik berujung pada deret Taylor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Polinomial orde n</li>
    <li>Penambahan suku</li>
    <li>Batas menuju deret</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila orde polinomial dinaikkan terus, diperoleh barisan polinomial yang mendekati fungsi. Limit barisan itu adalah deret Taylor fungsi tersebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Barisan polinomial Taylor $T_n(x) = \sum_{k=0}^{n} \frac{f^{(k)}(a)}{k!}(x - a)^k$ menuju deret takhingga $\sum_{k=0}^{\infty} \frac{f^{(k)}(a)}{k!}(x - a)^k$ ketika $n \to \infty$.</p>
<ol>
<li>Susun polinomial $T_1(x), T_2(x), T_3(x)$ secara bertahap dengan menambahkan satu suku baru per orde.</li>
<li>Amati pola umum suku ke-$k$ dari koefisien yang terbentuk.</li>
<li>Tuliskan bentuk takhingga menggunakan notasi sigma $\sum_{k=0}^{\infty}$.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $\sqrt{1+x}$ di pusat $0$, $T_3(x) = 1 + \frac{x}{2} - \frac{x^2}{8} + \frac{x^3}{16}$.<br/><strong>Latihan:</strong> Tuliskan polinomial Taylor $T_4(x)$ untuk $\sqrt{1+x}$ di pusat $0$.<br/><strong>Kunci:</strong> $T_4(x) = 1 + \frac{x}{2} - \frac{x^2}{8} + \frac{x^3}{16} - \frac{5x^4}{128}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membuktikan bahwa deretnya mewakili fungsi; syarat itu dibahas pada Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 1 dan menyambung ke rumus koefisien Bab 2. Sumber: Paul's Online Math Notes, <em>Calculus II — Taylor Series</em>, gagasan aproksimasi bertingkat lebih baik.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan deretnya mewakili fungsi di semua titik tanpa memeriksa sisa.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Rumus Deret Taylor dan Maclaurin (Koefisien Turunan ke-n)</h2></summary>

<p><strong>Batas bab:</strong> Rumus ini memberi syarat perlu bagi koefisien deret Taylor. Pemenuhan syarat itu belum menjamin deretnya mewakili fungsi; pertanyaan itu dibahas pada Bab 9.</p>

<p><strong>Catatan:</strong> Bab ini menurunkan rumus koefisien dengan menurunkan deret pangkat berulang lalu mengevaluasinya di pusat, dan memperkenalkan nama khusus Maclaurin untuk pusat nol.</p>

  <details>
  <summary><h3>A. Penurunan koefisien langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan rumus koefisien lewat penurunan berulang dan evaluasi di pusat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan pertama di pusat</li>
    <li>Turunan kedua di pusat</li>
    <li>Pola faktorial</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menurunkan deret sekali lalu mengevaluasi di pusat memberi c_1, menurunkan dua kali memberi 2c_2, dan seterusnya. Pola faktorial inilah yang menghasilkan pembagi k!.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika $f(x) = \sum_{k=0}^{\infty} c_k (x - a)^k$, menurunkan $k$ kali lalu mengevaluasi di $x = a$ memberikan $f^{(k)}(a) = k!\,c_k$, sehingga $c_k = \frac{f^{(k)}(a)}{k!}$.</p>
<ol>
<li>Tuliskan deret pangkat $f(x) = c_0 + c_1(x-a) + c_2(x-a)^2 + c_3(x-a)^3 + \dots$</li>
<li>Turunkan deret suku demi suku sebanyak $k$ kali.</li>
<li>Substitusikan $x = a$ agar semua suku berpangkat $(x-a)$ lenyap, menyisakan $k!\,c_k = f^{(k)}(a)$.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $f(x) = \frac{1}{1-x}$ di $a=0$, $f''(0) = 2$ dan $f'''(0) = 6$, sehingga $c_2 = \frac{2}{2!} = 1$ dan $c_3 = \frac{6}{3!} = 1$.<br/><strong>Latihan:</strong> Turunkan rumus koefisien $c_4$ dengan menurunkan deret empat kali dan mengevaluasinya di $x = a$.<br/><strong>Kunci:</strong> Turunan keempat dari $c_4(x-a)^4$ adalah $4 \cdot 3 \cdot 2 \cdot 1\,c_4 = 24c_4$; substitusi $x = a$ menghasilkan $f^{(4)}(a) = 24c_4$, sehingga $c_4 = \frac{f^{(4)}(a)}{4!}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membuktikan bahwa rumus ini satu-satunya; keunikan dipakai dari Buku 31 Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan gagasan aproksimasi Bab 1 dan menjadi inti bab ini. Sumber: Paul's Online Math Notes, <em>Calculus II — Taylor Series</em>, rumus koefisien dan contoh pertama.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan pembagi faktorial karena hanya mengandalkan nilai turunan.</p>

  </details>

  <details>
  <summary><h3>B. Rumus Taylor di pusat a</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan deret Taylor fungsi pada pusat sembarang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk (x − a)^k</li>
    <li>Koefisien f^{(k)}(a)/k!</li>
    <li>Penulisan sigma</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret Taylor fungsi f di pusat a berbentuk ∑ f^{(k)}(a)(x − a)^k/k!. Pusat a menentukan bentuk pangkatnya, sedangkan fungsi menentukan koefisiennya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Deret Taylor fungsi $f$ di pusat $a$ didefinisikan sebagai $\sum_{k=0}^{\infty} \frac{f^{(k)}(a)}{k!}(x - a)^k$.</p>
<ol>
<li>Hitung turunan ke-$k$ dari $f(x)$ di titik $x = a$ untuk $k = 0, 1, 2, \dots$</li>
<li>Substitusikan $f^{(k)}(a)$ ke rumus koefisien $\frac{f^{(k)}(a)}{k!}$.</li>
<li>Tuliskan deret dalam pangkat $(x - a)^k$.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $f(x) = \frac{1}{x}$ di $a = 1$, $f^{(k)}(1) = (-1)^k k!$, sehingga $c_k = (-1)^k$ dan deretnya $\sum_{k=0}^{\infty} (-1)^k (x - 1)^k$.<br/><strong>Latihan:</strong> Tentukan tiga koefisien pertama ($c_0, c_1, c_2$) deret Taylor $f(x) = \sqrt{x}$ di pusat $a = 4$.<br/><strong>Kunci:</strong> $f(4) = 2 \Rightarrow c_0 = 2$; $f'(4) = \frac{1}{4} \Rightarrow c_1 = \frac{1}{4}$; $f''(4) = -\frac{1}{32} \Rightarrow c_2 = \frac{-1/32}{2!} = -\frac{1}{64}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pusat yang membuat fungsi tidak terdefinisi; kasus itu dihindari.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi rumus baku seluruh bab berikutnya. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §11.10 rumus deret Taylor dan Maclaurin.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan pangkat x^k padahal pusatnya bukan nol.</p>

  </details>

  <details>
  <summary><h3>C. Deret Maclaurin sebagai kasus pusat nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan deret Maclaurin dan menyebutnya sebagai kasus khusus deret Taylor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pusat nol</li>
    <li>Bentuk ∑ f^{(k)}(0) x^k/k!</li>
    <li>Penamaan Maclaurin</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret Maclaurin adalah deret Taylor dengan pusat nol. Namanya berbeda karena sering dipakai tersendiri, tetapi rumusnya identik dengan rumus Taylor pada a = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Deret Maclaurin adalah kasus khusus deret Taylor dengan $a = 0$, yaitu $\sum_{k=0}^{\infty} \frac{f^{(k)}(0)}{k!} x^k$.</p>
<ol>
<li>Tetapkan pusat $a = 0$.</li>
<li>Hitung nilai $f(0), f'(0), f''(0), \dots$</li>
<li>Susun suku $\frac{f^{(k)}(0)}{k!} x^k$ secara berurutan.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $f(x) = e^x$, semua turunan di $0$ bernilai $1$, sehingga deret Maclaurin-nya $\sum_{k=0}^{\infty} \frac{x^k}{k!}$.<br/><strong>Latihan:</strong> Tuliskan deret Maclaurin untuk $f(x) = \frac{1}{1+x}$ sampai empat suku pertama (hingga $x^3$).<br/><strong>Kunci:</strong> $f(0)=1, f'(0)=-1, f''(0)=2, f'''(0)=-6$, sehingga $T_3(x) = 1 - x + x^2 - x^3$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membedakan keduanya secara konseptual; perbedaannya hanya pada nama dan pusat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi bentuk yang paling sering dipakai. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §6.3 rumus koefisien Taylor.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut deret berpusat di 2 sebagai deret Maclaurin.</p>

  </details>

  <details>
  <summary><h3>D. Polinomial Taylor dan sukunya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan polinomial Taylor berorde n dan menyebut suku terakhirnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi T_n(x)</li>
    <li>Suku ke-n</li>
    <li>Hubungan dengan deret</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Polinomial Taylor T_n memuat suku sampai orde n, yaitu potongan deret Taylor setelah suku ke-n. Suku berikutnya menentukan besarnya sisa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Polinomial Taylor berderajat $n$ adalah jumlah parsial $T_n(x) = \sum_{k=0}^{n} \frac{f^{(k)}(a)}{k!}(x - a)^k$, dengan suku pertama sisa berupa suku berindeks $k = n+1$ (bila tak nol).</p>
<ol>
<li>Tuliskan deret Taylor di pusat $a$.</li>
<li>Potong deret tepat setelah pangkat $(x-a)^n$ untuk memperoleh $T_n(x)$.</li>
<li>Identifikasi suku tak nol pertama setelah $T_n(x)$ sebagai indikator suku sisa awal.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $e^x$ di $a=0$, $T_3(x) = 1 + x + \frac{x^2}{2} + \frac{x^3}{6}$ dan suku pertama sisanya adalah $\frac{x^4}{24}$.<br/><strong>Latihan:</strong> Tuliskan polinomial Maclaurin $T_4(x)$ untuk $f(x) = \cos x$ beserta suku tak nol pertama setelahnya.<br/><strong>Kunci:</strong> $T_4(x) = 1 - \frac{x^2}{2} + \frac{x^4}{24}$, dan suku tak nol pertama setelah $T_4(x)$ adalah $-\frac{x^6}{720}$ (karena koefisien $x^5$ bernilai $0$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas taksiran sisa; batas sisa dibahas pada Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi acuan pada aproksimasi Bab 8. Sumber: MIT OpenCourseWare 18.01SC, <em>Notes: Taylor Series</em>, penurunan koefisien lewat turunan berulang.</p>
  <h4>Kesalahan umum</h4>
  <p>Memotong deret pada suku yang salah lalu menyebutnya T_n.</p>

  </details>

  <details>
  <summary><h3>E. Kesalahan penulisan rumus yang lazim</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa penulisan rumus Taylor dan menemukan kekeliruan yang sering muncul.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktorial yang terlewat</li>
    <li>Pangkat yang tidak sesuai pusat</li>
    <li>Indeks awal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kekeliruan tersering adalah melupakan faktorial, menulis x^k untuk pusat bukan nol, dan memulai indeks dari 1 padahal suku pertama berindeks 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap suku deret Taylor wajib memuat tiga komponen lengkap: turunan $f^{(k)}(a)$, pembagi $k!$, dan pangkat $(x - a)^k$ dengan indeks awal $k = 0$.</p>
<ol>
<li>Periksa keberadaan pembagi faktorial $k!$ pada setiap suku berderajat $k \ge 2$.</li>
<li>Pastikan pangkat ditulis sebagai $(x - a)^k$, bukan $x^k$ jika $a \neq 0$.</li>
<li>Cocokkan dua suku awal dengan $f(a) + f'(a)(x - a)$.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Penulisan $\sum_{k=0}^{\infty} f^{(k)}(a)(x - a)^k$ tanpa $k!$ keliru karena untuk $f(x) = e^x$ di $a=0$ akan menghasilkan $c_2 = 1$ padahal seharusnya $c_2 = \frac{1}{2}$.<br/><strong>Latihan:</strong> Perbaiki penulisan keliru $\cos x = 1 - x^2 + x^4 - \dots$ di pusat $0$.<br/><strong>Kunci:</strong> Penulisan yang benar menyertakan faktorial pada penyebut: $\cos x = 1 - \frac{x^2}{2!} + \frac{x^4}{4!} - \dots = \sum_{k=0}^{\infty} (-1)^k \frac{x^{2k}}{(2k)!}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut pemeriksaan formal; pemeriksaan koefisien pertama sudah menangkap banyak kekeliruan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 2 dan menyambung ke pengembangan fungsi dasar Bab 3. Sumber: Paul's Online Math Notes, <em>Calculus II — Taylor Series</em>, rumus koefisien dan contoh pertama.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa rumus dengan satu suku saja sehingga kekeliruan pada suku lain lolos.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Mengembangkan Fungsi Dasar: e pangkat x, sin, dan cos</h2></summary>

<p><strong>Batas bab:</strong> Rumus yang diperoleh berlaku untuk semua bilangan real, tetapi bukti keberlakuannya ditunda sampai Bab 9. Di sini deretnya dibangun lewat pola koefisien.</p>

<p><strong>Catatan:</strong> Bab ini mengembangkan tiga fungsi dasar yang turunannya berpola sederhana, sehingga deret Maclaurinnnya dapat ditulis dengan rumus umum.</p>

  <details>
  <summary><h3>A. Deret Maclaurin e pangkat x</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan deret Maclaurin e^x dan menyebutkan pola koefisiennya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Semua turunan sama</li>
    <li>Koefisien 1/k!</li>
    <li>Berlaku untuk semua x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi e^x memiliki semua turunan sama dengan e^x sehingga nilainya di pusat nol selalu 1. Koefisiennya karena itu 1/k! dan deretnya berlaku untuk semua x.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Deret Maclaurin fungsi eksponensial adalah $e^x = \sum_{k=0}^{\infty} \frac{x^k}{k!} = 1 + x + \frac{x^2}{2!} + \frac{x^3}{3!} + \dots$, berlaku untuk semua $x \in \mathbb{R}$.</p>
<ol>
<li>Gunakan fakta bahwa $\frac{d^k}{dx^k}(e^x) = e^x$, sehingga $f^{(k)}(0) = 1$ untuk setiap $k \ge 0$.</li>
<li>Substitusikan ke rumus Maclaurin untuk memperoleh $\frac{x^k}{k!}$.</li>
<li>Jumlahkan hingga orde yang diinginkan pada nilai $x$ yang diberikan.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Di $x = 1$, $T_3(1) = 1 + 1 + \frac{1}{2} + \frac{1}{6} \approx 2,66667$ (4 suku) dan $T_4(1) = T_3(1) + \frac{1}{24} \approx 2,70833$ (5 suku).<br/><strong>Latihan:</strong> Hitung pendekatan $e^1$ menggunakan enam suku pertama ($T_5(1)$) sampai lima angka di belakang koma.<br/><strong>Kunci:</strong> $T_5(1) = 2,708333 + \frac{1}{120} = 2,708333 + 0,008333 = 2,71667$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membuktikan berlakunya untuk semua x; hal itu dibahas pada Bab 9 Subbab C.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan rumus Maclaurin Bab 2 dan menjadi sumber deret bagi subbab berikutnya. Sumber: Paul's Online Math Notes, <em>Calculus II — Taylor Series</em>, contoh pengembangan e^x, sin, dan cos.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap deretnya hanya berlaku di sekitar nol karena pangkatnya kecil.</p>

  </details>

  <details>
  <summary><h3>B. Deret Maclaurin sin dan cos</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan deret Maclaurin sinus dan kosinus beserta pola tandanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola empat turunan</li>
    <li>Pangkat ganjil untuk sin</li>
    <li>Pangkat genap untuk cos</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan sinus dan kosinus berulang dengan pola empat langkah, sehingga hanya pangkat ganjil atau genap yang muncul. Tandanya berganti setiap dua suku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Deret Maclaurin sinus dan kosinus adalah $\sin x = \sum_{k=0}^{\infty} \frac{(-1)^k x^{2k+1}}{(2k+1)!}$ dan $\cos x = \sum_{k=0}^{\infty} \frac{(-1)^k x^{2k}}{(2k)!}$ untuk semua $x \in \mathbb{R}$.</p>
<ol>
<li>Hitung turunan berulang $\sin x$ dan $\cos x$ di $x = 0$ (siklus periodik $0, 1, 0, -1$ dan $1, 0, -1, 0$).</li>
<li>Eliminasi suku koefisien nol sehingga $\sin x$ hanya memuat pangkat ganjil dan $\cos x$ hanya memuat pangkat genap.</li>
<li>Tuliskan tanda berganti $(-1)^k$ beserta faktorial $(2k+1)!$ atau $(2k)!$.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> $\sin x = x - \frac{x^3}{6} + \frac{x^5}{120} - \dots$ dan $\cos x = 1 - \frac{x^2}{2} + \frac{x^4}{24} - \dots$<br/><strong>Latihan:</strong> Hitung $\sin(0,5)$ dengan tiga suku tak nol pertama ($T_5(0,5)$) hingga enam angka desimal.<br/><strong>Kunci:</strong> $0,5 - \frac{0,125}{6} + \frac{0,03125}{120} = 0,5 - 0,020833 + 0,000260 = 0,479427$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai satuan derajat; seluruh perhitungan memakai satuan radian.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi contoh pola tanda pada latihan Bab 13. Sumber: MIT OpenCourseWare 18.01SC, <em>Notes: Taylor Series</em>, pola koefisien sinus dan kosinus.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung sinus dalam derajat lalu memakai rumus yang berlaku untuk radian.</p>

  </details>

  <details>
  <summary><h3>C. Turunan deret sinus dan kosinus saling bertukar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa turunan deret sinus menghasilkan deret kosinus dan sebaliknya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan suku demi suku</li>
    <li>Pertukaran sin dan cos</li>
    <li>Pemeriksaan konsistensi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menurunkan deret sinus suku demi suku menghasilkan deret kosinus, dan menurunkan deret kosinus menghasilkan min deret sinus. Hasil ini konsisten dengan sifat turunan kedua fungsi itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Penurunan suku demi suku memenuhi $\frac{d}{dx}\left(\sum_{k=0}^{\infty} \frac{(-1)^k x^{2k+1}}{(2k+1)!}\right) = \sum_{k=0}^{\infty} \frac{(-1)^k x^{2k}}{(2k)!} = \cos x$.</p>
<ol>
<li>Tuliskan ekspansi deret suku demi suku.</li>
<li>Turunkan setiap suku menggunakan aturan pangkat $\frac{d}{dx}(x^m) = m x^{m-1}$.</li>
<li>Sederhanakan $\frac{m}{m!} = \frac{1}{(m-1)!}$ lalu cocokan dengan deret pasangan trigonometrinya.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Turunan dari $x - \frac{x^3}{6} + \frac{x^5}{120}$ adalah $1 - \frac{x^2}{2} + \frac{x^4}{24}$, tepat merupakan tiga suku awal $\cos x$.<br/><strong>Latihan:</strong> Turunkan empat suku awal deret $\cos x$ ($1 - \frac{x^2}{2} + \frac{x^4}{24} - \frac{x^6}{720}$) dan bandingkan dengan $-\sin x$.<br/><strong>Kunci:</strong> Turunannya adalah $-x + \frac{x^3}{6} - \frac{x^5}{120} = -\left(x - \frac{x^3}{6} + \frac{x^5}{120}\right)$, tepat sama dengan tiga suku tak nol pertama $-\sin x$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengulang bukti keabsahan penukaran turunan; sifat itu dipakai dari Buku 31 Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi pemeriksaan mandiri yang murah. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §11.10 deret Maclaurin e^x, sin x, cos x.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan deret tanpa menyesuaikan indeks sehingga sukunya bergeser.</p>

  </details>

  <details>
  <summary><h3>D. Menggabungkan deret dasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membentuk deret fungsi baru dari kombinasi deret dasar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penjumlahan deret</li>
    <li>Perkalian konstanta</li>
    <li>Substitusi sederhana</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kombinasi linear deret dasar memberi deret fungsi baru tanpa perlu menghitung turunan ulang. Substitusi sederhana seperti −x juga dapat dipakai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kombinasi linear deret dasar seperti $\cosh x = \frac{e^x + e^{-x}}{2} = \sum_{k=0}^{\infty} \frac{x^{2k}}{(2k)!}$ dan $\sinh x = \frac{e^x - e^{-x}}{2} = \sum_{k=0}^{\infty} \frac{x^{2k+1}}{(2k+1)!}$ dihitung suku demi suku.</p>
<ol>
<li>Tuliskan deret Maclaurin masing-masing komponen (misalnya $e^x$ dan $e^{-x}$).</li>
<li>Jumlahkan atau kurangkan koefisien untuk pangkat $x^k$ yang bersesuaian.</li>
<li>Sederhanakan suku yang saling meniadakan dan periksa dua suku tak nol pertama.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> $\cosh x = \frac{1}{2}\left[(1 + x + \frac{x^2}{2} + \frac{x^3}{6} + \dots) + (1 - x + \frac{x^2}{2} - \frac{x^3}{6} + \dots)\right] = 1 + \frac{x^2}{2} + \frac{x^4}{24} + \dots$<br/><strong>Latihan:</strong> Tentukan empat suku tak nol pertama dari deret Maclaurin $\sinh x = \frac{e^x - e^{-x}}{2}$.<br/><strong>Kunci:</strong> Semua suku genap saling meniadakan sehingga $\sinh x = x + \frac{x^3}{6} + \frac{x^5}{120} + \frac{x^7}{5040}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perkalian dua deret dasar; kasus itu memakai Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan B dan menjadi bekal deret komposisi Bab 12. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §6.3 deret Maclaurin fungsi dasar.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan deret dengan pusat berbeda tanpa menyamakan pusatnya.</p>

  </details>

  <details>
  <summary><h3>E. Nilai pendekatan dari deret dasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai pendekatan fungsi dasar dengan beberapa suku dan membandingkannya dengan nilai acuan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi nilai kecil</li>
    <li>Jumlah beberapa suku</li>
    <li>Perbandingan dengan nilai acuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai pendekatan diperoleh dengan mensubstitusikan bilangan kecil ke deret dan menjumlahkan beberapa suku. Makin dekat nilai x ke nol, makin sedikit suku yang diperlukan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pendekatan numerik di sekitar nol memakai $f(x) \approx T_n(x)$ dengan jumlah suku tak nol terbatas sesuai ketelitian yang dibutuhkan.</p>
<ol>
<li>Pilih deret dasar yang sesuai untuk fungsi $f(x)$.</li>
<li>Substitusikan nilai $x$ (dalam radian untuk fungsi trigonometri) ke polinomial $T_n(x)$.</li>
<li>Jumlahkan suku-suku secara bertahap dan bandingkan dengan nilai acuan.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> $\sin(0,5) \approx 0,5 - \frac{0,125}{6} + \frac{0,03125}{120} = 0,479427$ (nilai acuan $0,479426$).<br/><strong>Latihan:</strong> Hitung $\cos(0,5)$ dengan tiga suku tak nol pertama ($T_4(0,5)$) hingga enam angka desimal.<br/><strong>Kunci:</strong> $1 - \frac{0,25}{2} + \frac{0,0625}{24} = 1 - 0,125 + 0,002604 = 0,877604$ (nilai acuan $\cos(0,5) \approx 0,877583$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menyertakan batas galat; batas galat dibahas pada Bab 7 dan Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 3 dan menyambung ke deret logaritma serta pangkat pecah Bab 4. Sumber: Paul's Online Math Notes, <em>Calculus II — Taylor Series</em>, contoh pengembangan e^x, sin, dan cos.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai nilai x yang jauh dari pusat sehingga banyak suku diperlukan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Deret Maclaurin Logaritma dan Pangkat Pecah</h2></summary>

<p><strong>Batas bab:</strong> Kedua deret memiliki batas daerah yang lebih sempit daripada deret eksponen. Batas itu menjadi bagian wajib pada setiap penulisan hasil.</p>

<p><strong>Catatan:</strong> Bab ini mengembangkan deret untuk ln(1 + x) dan fungsi berpangkat pecahan, dengan penekanan pada batas daerah berlakunya.</p>

  <details>
  <summary><h3>A. Deret ln(1 + x) lewat integrasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan deret ln(1 + x) dari deret geometri dengan integrasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Deret 1/(1 + x)</li>
    <li>Integrasi suku demi suku</li>
    <li>Konstanta dari nilai di nol</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret ln(1 + x) diperoleh dengan mengintegrasikan deret 1/(1 + t) = ∑ (−1)^k t^k. Konstanta integrasinya nol karena ln 1 = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Integrasi suku demi suku deret geometri $\frac{1}{1+t} = \sum_{k=0}^{\infty} (-1)^k t^k$ pada $[0, x]$ menghasilkan $\ln(1+x) = \sum_{k=1}^{\infty} \frac{(-1)^{k-1} x^k}{k} = x - \frac{x^2}{2} + \frac{x^3}{3} - \frac{x^4}{4} + \dots$</p>
<ol>
<li>Tuliskan deret geometri $\frac{1}{1+t} = 1 - t + t^2 - t^3 + \dots$ untuk $|t| < 1$.</li>
<li>Integrasikan dari $0$ hingga $x$ suku demi suku sehingga $\int_0^x \frac{dt}{1+t} = \ln(1+x)$.</li>
<li>Periksa konstanta integrasi di $x = 0$ ($\ln 1 = 0$) dan catat daerah konvergensi awal $|x| < 1$.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> $\ln(1+x) = x - \frac{x^2}{2} + \frac{x^3}{3} - \frac{x^4}{4} + \dots$ untuk $-1 < x \le 1$.<br/><strong>Latihan:</strong> Gunakan integrasi yang sama dari $\frac{1}{1-t} = \sum_{k=0}^{\infty} t^k$ untuk menuliskan empat suku pertama $-\ln(1-x)$.<br/><strong>Kunci:</strong> $-\ln(1-x) = \int_0^x \frac{dt}{1-t} = x + \frac{x^2}{2} + \frac{x^3}{3} + \frac{x^4}{4} + \dots$ untuk $-1 \le x < 1$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perilaku di x = −1; titik itu di luar daerah yang dipakai pada contoh.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan integrasi deret Buku 31 Bab 6 dan menjadi contoh pertama bab ini. Sumber: Paul's Online Math Notes, <em>Calculus II — Taylor Series</em>, contoh deret ln(1 + x) lewat integrasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan deretnya tanpa batas $-1 < x \le 1$ sehingga kesetaraannya salah.</p>

  </details>

  <details>
  <summary><h3>B. Batas daerah deret logaritma</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa daerah deret logaritma lebih sempit daripada deret eksponen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Radius 1</li>
    <li>Perilaku di x = 1</li>
    <li>Kegagalan di x = −1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret ln(1 + x) memiliki radius 1 karena titik singular fungsi aslinya di x = −1. Di x = 1 deretnya konvergen bersyarat, sedangkan di x = −1 deretnya divergen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Radius konvergensi deret $\ln(1+x)$ di pusat $0$ adalah $R = 1$ (jarak ke singularitas $x = -1$), sehingga pengujian batas wajib dilakukan di $x = 1$ dan $x = -1$.</p>
<ol>
<li>Identifikasi singularitas fungsi $\ln(1+x)$ di $x = -1$ untuk memperoleh radius $R = 1$.</li>
<li>Uji titik ujung kanan $x = 1$ (menjadi deret harmonik berganti tanda $\sum_{k=1}^{\infty} \frac{(-1)^{k-1}}{k}$).</li>
<li>Uji titik ujung kiri $x = -1$ (menjadi $-\sum_{k=1}^{\infty} \frac{1}{k}$).</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Di $x = 1$, deret $\ln(1+x)$ menjadi $1 - \frac{1}{2} + \frac{1}{3} - \frac{1}{4} + \dots$ yang konvergen ke $\ln 2$.<br/><strong>Latihan:</strong> Periksa kekonvergenan deret $\ln(1+x)$ di titik ujung kiri $x = -1$.<br/><strong>Kunci:</strong> Di $x = -1$, deretnya menjadi $-\left(1 + \frac{1}{2} + \frac{1}{3} + \frac{1}{4} + \dots\right) = -\sum_{k=1}^{\infty} \frac{1}{k}$, yaitu negatif deret harmonik yang divergen (sesuai $\ln(0^+) = -\infty$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai uji lanjutan di luar Buku 30; pemeriksaan ujung memakai uji yang sudah ada.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi peringatan pada Bab 15. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §6.3 deret logaritma dan pangkat rasional.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan deret berlaku juga di x = −1 karena fungsinya terdefinisi di sana.</p>

  </details>

  <details>
  <summary><h3>C. Deret untuk pangkat pecahan satu per dua</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan deret √(1 + x) beserta koefisiennya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan berulang akar</li>
    <li>Pola koefisien</li>
    <li>Daerah $|x| < 1$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien deret √(1 + x) mengikuti pola yang melibatkan pangkat setengah. Bentuk umumnya diturunkan dari rumus binomial pada Bab 5, tetapi beberapa suku pertamanya dapat dihitung langsung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ekspansi Maclaurin pangkat $\frac{1}{2}$ adalah $(1+x)^{1/2} = 1 + \frac{1}{2}x - \frac{1}{8}x^2 + \frac{1}{16}x^3 - \frac{5}{128}x^4 + \dots$ untuk $|x| < 1$.</p>
<ol>
<li>Hitung turunan berulang $f^{(k)}(0)$ untuk $f(x) = (1+x)^{1/2}$ hingga orde yang diminta.</li>
<li>Bagi tiap turunan dengan $k!$ untuk mendapatkan koefisien deret.</li>
<li>Evaluasi polinomial pada nilai $|x| < 1$ yang diminta.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> $\sqrt{1+x} = 1 + \frac{x}{2} - \frac{x^2}{8} + \frac{x^3}{16} - \frac{5x^4}{128} + \dots$<br/><strong>Latihan:</strong> Hitung $\sqrt{1,1}$ dengan tiga suku pertama ($T_2(0,1)$) hingga lima angka desimal.<br/><strong>Kunci:</strong> $1 + \frac{0,1}{2} - \frac{0,01}{8} = 1 + 0,05 - 0,00125 = 1,04875$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menurunkan rumus koefisien umum; rumus itu menjadi isi Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi bekal deret binomial Bab 5. Sumber: MIT OpenCourseWare 18.01SC, <em>Notes: Taylor Series</em>, contoh ln(1 + x) dan (1 + x)^{1/2}.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung turunan akar tanpa menyederhanakan pangkat negatifnya.</p>

  </details>

  <details>
  <summary><h3>D. Deret 1/(1 − x) sebagai pembanding</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan deret logaritma dan deret pangkat pecah dengan deret geometri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Koefisien deret geometri</li>
    <li>Perbedaan kecepatan</li>
    <li>Perbandingan ketelitian</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret geometri memiliki koefisien konstan sehingga lebih cepat dijumlahkan, sedangkan deret logaritma dan pangkat pecah memiliki koefisien yang menurun perlahan. Perbandingan ini penting saat memilih representasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perbandingan laju konvergensi antara $\ln(1+x) = \sum_{k=1}^{\infty} \frac{(-1)^{k-1}x^k}{k}$ dan $\frac{1}{1-x} = \sum_{k=0}^{\infty} x^k$ bergantung pada faktor pembagi $\frac{1}{k}$ serta pola tanda berganti.</p>
<ol>
<li>Tuliskan jumlah parsial berderajat sama untuk kedua deret pada nilai $x$ yang sama.</li>
<li>Hitung masing-masing selisih terhadap nilai eksak fungsinya.</li>
<li>Bandingkan laju mengecilnya suku ke-$k$ pada kedua deret.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Di $x = 0,1$, $\ln(1,1)$ dengan tiga suku memberi $0,1 - 0,005 + 0,000333 = 0,095333$ (acuan $0,095310$, galat $\approx 2,3\cdot 10^{-5}$), sedangkan $\frac{1}{1-0,1}$ dengan empat suku memberi $1,111$ (acuan $1,111111$, galat $\approx 1,1\cdot 10^{-4}$).<br/><strong>Latihan:</strong> Bandingkan nilai tiga suku pertama $\ln(1+x)$ dan empat suku pertama $\frac{1}{1-x}$ di $x = 0,2$ terhadap nilai acuannya ($\ln 1,2 \approx 0,18232$ dan $1/0,8 = 1,25$).<br/><strong>Kunci:</strong> Untuk $\ln(1,2)$: $0,2 - 0,02 + 0,00267 = 0,18267$ (galat $\approx 0,00035$); untuk $\frac{1}{1-0,2}$: $1 + 0,2 + 0,04 + 0,008 = 1,248$ (galat $0,002$). Deret $\ln(1+x)$ konvergen lebih cepat karena adanya pembagi $k$ dan tanda berganti.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas percepatan konvergensi; perbandingan dibatasi pada suku-suku awal.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan C dan menjadi bekal pemilihan representasi Bab 18. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §11.10 deret ln(1 + x) dan pangkat pecahan.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan jumlah suku tanpa memperhatikan besarnya nilai x.</p>

  </details>

  <details>
  <summary><h3>E. Menulis hasil dengan batas berlakunya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan hasil pengembangan disertai batas daerah yang tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi selang</li>
    <li>Pemeriksaan ujung</li>
    <li>Penulisan hasil lengkap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap pengembangan fungsi ditulis bersama batas daerahnya, termasuk keterangan apakah titik ujung termasuk. Penulisan tanpa batas dianggap belum lengkap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Penulisan lengkap hasil deret mencantumkan bentuk sigma eksplisit beserta domain berlakunya: $\ln(1+x) = \sum_{k=1}^{\infty} \frac{(-1)^{k-1} x^k}{k}$ untuk $-1 < x \le 1$.</p>
<ol>
<li>Tuliskan rumus umum suku ke-$k$ dalam notasi sigma $\sum$.</li>
<li>Tentukan radius konvergensi $R$ dari titik singular terdekat ke pusat.</li>
<li>Nyatakan selang berlaku termasuk status keterbukaan atau ketertutupan di kedua titik ujung.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> $\ln(1+x) = \sum_{k=1}^{\infty} \frac{(-1)^{k-1} x^k}{k}$ untuk $-1 < x \le 1$.<br/><strong>Latihan:</strong> Tuliskan bentuk lengkap beserta batas berlakunya untuk deret $\frac{1}{1+x^2}$ di pusat $0$.<br/><strong>Kunci:</strong> $\frac{1}{1+x^2} = \sum_{k=0}^{\infty} (-1)^k x^{2k}$ berlaku pada $-1 < x < 1$ (divergen di $x = \pm 1$ karena suku ke-$k$ tidak menuju $0$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut pemeriksaan ujung untuk setiap contoh; contoh dipilih agar batasnya jelas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 4 dan menyambung ke deret binomial Bab 5. Sumber: Paul's Online Math Notes, <em>Calculus II — Taylor Series</em>, contoh deret ln(1 + x) lewat integrasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan deret dengan tanda sama dengan tanpa menyebut batas berlakunya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Deret Binomial untuk Pangkat Rasional</h2></summary>

<p><strong>Batas bab:</strong> Deret binomial hanya berlaku untuk $|x| < 1$. Pada pangkat bilangan bulat positif, deretnya berhenti dan kembali menjadi polinomial biasa.</p>

<p><strong>Catatan:</strong> Bab ini memperluas teorema binomial dari pangkat bilangan bulat ke pangkat bilangan real, sehingga fungsi berpangkat pecahan dan negatif dapat dikembangkan menjadi deret.</p>

  <details>
  <summary><h3>A. Koefisien binomial untuk pangkat real</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung koefisien binomial yang pangkatnya bukan bilangan bulat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi koefisien</li>
    <li>Perkalian menurun</li>
    <li>Pembagi faktorial</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien binomial untuk pangkat k didefinisikan sebagai hasil kali menurun k, k − 1, k − 2, dan seterusnya, dibagi faktorial indeksnya. Definisi ini berlaku juga untuk k bukan bilangan bulat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Koefisien binomial umum untuk sembarang pangkat real $r$ didefinisikan sebagai $\binom{r}{k} = \frac{r(r-1)(r-2)\cdots(r-k+1)}{k!}$ dengan $\binom{r}{0} = 1$.</p>
<ol>
<li>Identifikasi pangkat real $r$ dan indeks suku $k$.</li>
<li>Kalikan $k$ faktor menurun mulai dari $r$ hingga $(r - k + 1)$.</li>
<li>Bagi hasil kali tersebut dengan $k!$ dan sederhanakan pecahannya.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $r = \frac{1}{2}$ dan $k = 2$, $\binom{1/2}{2} = \frac{(1/2)(-1/2)}{2!} = -\frac{1}{8}$.<br/><strong>Latihan:</strong> Hitung koefisien binomial ketiga ($k = 3$) untuk $r = \frac{1}{3}$.<br/><strong>Kunci:</strong> $\binom{1/3}{3} = \frac{(1/3)(-2/3)(-5/3)}{3!} = \frac{10/27}{6} = \frac{5}{81}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai notasi kombinatorial formal; definisinya ditulis eksplisit.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan deret pangkat pecah Bab 4 dan menjadi inti bab ini. Sumber: Paul's Online Math Notes, <em>Calculus II — Binomial Series</em>, koefisien binomial dan contoh pangkat setengah.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghentikan hasil kali menurun lebih awal sehingga koefisiennya keliru.</p>

  </details>

  <details>
  <summary><h3>B. Rumus deret binomial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan deret binomial (1 + x)^k beserta daerah berlakunya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk jumlah koefisien</li>
    <li>Daerah $|x| < 1$</li>
    <li>Kasus k bilangan bulat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret binomial menyatakan (1 + x)^k = ∑ c(k, n) x^n untuk $|x| < 1$. Bila k bilangan bulat tak negatif, deretnya berhenti pada n = k dan menjadi polinomial.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Deret binomial untuk $r \in \mathbb{R}$ adalah $(1+x)^r = \sum_{k=0}^{\infty} \binom{r}{k} x^k = 1 + rx + \frac{r(r-1)}{2!}x^2 + \dots$ untuk $|x| < 1$.</p>
<ol>
<li>Hitung koefisien $\binom{r}{0}, \binom{r}{1}, \binom{r}{2}, \dots$</li>
<li>Susun polinomial atau deret pangkat $x^k$.</li>
<li>Cantumkan syarat $|x| < 1$ (kecuali bila $r$ bilangan bulat tak negatif, yang menjadi polinomial berhingga).</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> $(1+x)^{1/2} = 1 + \frac{1}{2}x - \frac{1}{8}x^2 + \frac{1}{16}x^3 - \dots$ untuk $|x| < 1$.<br/><strong>Latihan:</strong> Tuliskan empat suku pertama deret binomial untuk $(1+x)^{1/3}$ beserta syarat berlakunya.<br/><strong>Kunci:</strong> $(1+x)^{1/3} = 1 + \frac{1}{3}x - \frac{1}{9}x^2 + \frac{5}{81}x^3 - \dots$ untuk $|x| < 1$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membuktikan rumusnya; rumus dipakai sebagai hasil pengembangan Taylor di pusat nol.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi rumus baku bab ini. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §11.10 deret binomial.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai deret binomial di luar $|x| < 1$ sehingga hasilnya menyimpang.</p>

  </details>

  <details>
  <summary><h3>C. Pangkat negatif dan tanda koefisien</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani deret binomial dengan pangkat negatif dan menentukan pola tandanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pangkat negatif</li>
    <li>Tanda seluruh koefisien</li>
    <li>Bentuk kebalikan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk pangkat negatif, seluruh koefisien binomial bertanda sama atau berganti menurut pangkatnya. Bentuk ini setara dengan deret geometri untuk pangkat −1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk pangkat negatif $r = -m$ ($m > 0$), $\binom{-m}{k} = (-1)^k \binom{m+k-1}{k}$, sehingga pola tanda berganti pada $(1+x)^{-m}$ dan bertanda sama positif pada $(1-x)^{-m}$.</p>
<ol>
<li>Hitung faktor menurun $(-m)(-m-1)\cdots(-m-k+1)$.</li>
<li>Kelompokkan $k$ tanda negatif menjadi $(-1)^k$, lalu gabungkan dengan tanda variabel ($+x$ atau $-x$).</li>
<li>Verifikasi hasilnya terhadap deret geometri atau turunannya.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> $(1+x)^{-1} = 1 - x + x^2 - x^3 + \dots$ untuk $|x| < 1$, tepat sama dengan deret geometri rasio $-x$.<br/><strong>Latihan:</strong> Tuliskan empat suku pertama deret binomial untuk $(1-x)^{-2}$.<br/><strong>Kunci:</strong> $(1-x)^{-2} = 1 + (-2)(-x) + \frac{(-2)(-3)}{2}(-x)^2 + \frac{(-2)(-3)(-4)}{6}(-x)^3 + \dots = 1 + 2x + 3x^2 + 4x^3 + \dots$ untuk $|x| < 1$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai pangkat negatif yang bukan bilangan bulat pada contoh utama; contoh dipilih sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi pemeriksaan konsistensi dengan Buku 31 Bab 7. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §6.3 deret binomial.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tanda negatif pada hasil kali menurun sehingga koefisiennya salah tanda.</p>

  </details>

  <details>
  <summary><h3>D. Batas berlakunya deret binomial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa batas $|x| < 1$ muncul dan bagaimana perilaku di titik ujungnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Radius 1</li>
    <li>Perilaku di x = 1</li>
    <li>Ketergantungan pada k</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret binomial memiliki radius 1 karena fungsi (1 + x)^k memiliki titik singular di x = −1. Perilaku di x = 1 bergantung pada nilai k dan harus diperiksa terpisah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Radius konvergensi deret binomial $(1+x)^r$ (untuk $r \notin \mathbb{Z}_{\ge 0}$) adalah $R = 1$, sedangkan kekonvergenan di titik ujung $x = \pm 1$ bergantung pada nilai $r$: konvergen di $x = 1$ jika $r > -1$, dan konvergen mutlak di kedua ujung jika $r > 0$.</p>
<ol>
<li>Tetapkan radius $R = 1$ berdasarkan singularitas di $x = -1$.</li>
<li>Periksa titik $x = 1$: deret $\sum \binom{r}{k}$ konvergen jika $r > -1$ dan divergen jika $r \le -1$.</li>
<li>Periksa titik $x = -1$: deret $\sum (-1)^k \binom{r}{k}$ konvergen jika $r > 0$ dan divergen jika $r \le 0$.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $r = \frac{1}{2} > 0$, deret $(1+x)^{1/2}$ konvergen di $x = 1$ maupun $x = -1$.<br/><strong>Latihan:</strong> Periksa kekonvergenan di titik ujung $x = 1$ dan $x = -1$ untuk deret binomial dengan $r = -\frac{1}{2}$.<br/><strong>Kunci:</strong> Karena $-1 < -\frac{1}{2} \le 0$, deret $(1+x)^{-1/2}$ konvergen bersyarat di $x = 1$ (menuju $1/\sqrt{2}$), tetapi divergen di $x = -1$ (sesuai asimtot $(1+x)^{-1/2} \to \infty$ saat $x \to -1^+$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menyimpulkan titik ujung secara umum untuk semua k; contoh dipilih per kasus.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi peringatan pada Bab 15. Sumber: MIT OpenCourseWare 18.01SC, <em>Notes: Taylor Series</em>, contoh (1 + x)^k untuk k bukan bilangan bulat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan deret binomial dengan tanda sama dengan tanpa batas $|x| < 1$.</p>

  </details>

  <details>
  <summary><h3>E. Pemakaian binomial untuk aproksimasi akar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai deret binomial untuk menaksir nilai akar dan pangkat pecahan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penulisan 1 + x</li>
    <li>Beberapa suku pertama</li>
    <li>Perbandingan dengan nilai acuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Akar dan pangkat pecahan didekati dengan menulis bilangannya sebagai 1 + x dengan x kecil, lalu memakai beberapa suku deret binomial.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menghampiri $\sqrt[m]{N}$, faktorkan pangkat ke-$m$ sempurna terdekat $b^m$ sehingga $\sqrt[m]{N} = b\left(1 + \frac{N - b^m}{b^m}\right)^{1/m}$ dengan $|x| = \left|\frac{N-b^m}{b^m}\right| < 1$.</p>
<ol>
<li>Cari bilangan bulat $b$ dengan $b^m$ paling dekat ke $N$.</li>
<li>Faktorkan $b^m$ keluar akar sehingga muncul bentuk $b(1 + x)^{1/m}$.</li>
<li>Hitung beberapa suku awal deret binomial $(1+x)^{1/m}$ lalu kalikan dengan $b$.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> $\sqrt[4]{16,8} = 2(1 + 0,05)^{1/4} \approx 2(1 + 0,0125 - 0,000234 + 0,000008) = 2,024548$ (nilai acuan $2,024544$).<br/><strong>Latihan:</strong> Taksir $\sqrt[3]{8,4}$ dengan memfaktorkan $8 = 2^3$ dan memakai tiga suku pertama deret binomial.<br/><strong>Kunci:</strong> $\sqrt[3]{8,4} = 2(1 + 0,05)^{1/3} \approx 2\left(1 + \frac{0,05}{3} - \frac{0,0025}{9}\right) = 2(1 + 0,016667 - 0,000278) = 2,032778$ (acuan $2,032793$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menyertakan batas galat; batas galat dibahas pada Bab 7 dan Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 5 dan menyambung ke perluasan pada pusat sembarang Bab 6. Sumber: Paul's Online Math Notes, <em>Calculus II — Binomial Series</em>, koefisien binomial dan contoh pangkat setengah.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai x yang tidak kecil sehingga banyak suku diperlukan dan galat membesar.</p>

  </details>

  <details>
  <summary><h3>F. Deret binomial untuk akar pangkat tiga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai deret binomial berpangkat sepertiga untuk menaksir akar pangkat tiga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pangkat 1/3</li>
    <li>Tiga suku pertama</li>
    <li>Pemilihan titik pusat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret binomial berpangkat sepertiga memakai koefisien 1/3, −1/9, dan 5/81. Deret itu dipakai menaksir akar pangkat tiga bilangan yang dekat dengan satu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ekspansi akar pangkat tiga memakai $(1+x)^{1/3} = 1 + \frac{1}{3}x - \frac{1}{9}x^2 + \frac{5}{81}x^3 - \dots$ setelah faktorisasi kubus sempurna $b^3$.</p>
<ol>
<li>Nyatakan bilangan sebagai $b^3(1 + x)$ dengan $|x| \ll 1$.</li>
<li>Terapkan deret binomial untuk $r = \frac{1}{3}$.</li>
<li>Kalikan hasil penjumlahan parsial dengan $b$.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> $\sqrt[3]{8,24} = 2(1 + 0,03)^{1/3} \approx 2(1 + 0,01 - 0,0001) = 2,0198$.<br/><strong>Latihan:</strong> Taksir $\sqrt[3]{1,2}$ menggunakan tiga suku pertama deret $(1+x)^{1/3}$ hingga lima angka desimal.<br/><strong>Kunci:</strong> $(1 + 0,2)^{1/3} \approx 1 + \frac{0,2}{3} - \frac{0,04}{9} = 1 + 0,066667 - 0,004444 = 1,06222$ (nilai acuan $1,06266$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan titik pusat selain satu; penggeseran pangkat dilakukan lewat pemfaktoran.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A sampai D dan melengkapi contoh pangkat pecah. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §11.10 deret binomial.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan kembali pangkat tiga di luar kurung sehingga hasilnya jauh terlalu kecil.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Ekspansi Taylor pada Titik Sembarang dan Pergeseran Sumbu</h2></summary>

<p><strong>Batas bab:</strong> Pergeseran pusat tidak mengubah radius, tetapi mengubah selang berlaku. Kekeliruan menyamakan selang dengan pusat nol menjadi fokus Subbab D.</p>

<p><strong>Catatan:</strong> Bab ini melatih pengembangan fungsi pada pusat selain nol, termasuk penentuan daerah berlaku yang ikut bergeser bersama pusatnya.</p>

  <details>
  <summary><h3>A. Pusat sembarang dan bentuk pangkatnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan deret Taylor pada pusat a beserta bentuk pangkat yang sesuai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk (x − a)^k</li>
    <li>Evaluasi turunan di a</li>
    <li>Peran pergeseran sumbu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada pusat a, seluruh pangkat berbentuk (x − a)^k dan turunan dievaluasi di a. Pengembangan di pusat bukan nol sama dengan menggeser sumbu koordinat ke titik a.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ekspansi di pusat sembarang $a$ selalu berbentuk pangkat $(x - a)^k$: $f(x) = \sum_{k=0}^{\infty} \frac{f^{(k)}(a)}{k!}(x - a)^k$.</p>
<ol>
<li>Tetapkan pusat $a \neq 0$ yang sesuai domain fungsi.</li>
<li>Hitung nilai $f(a), f'(a), f''(a), \dots$ di titik $a$.</li>
<li>Susun koefisien $\frac{f^{(k)}(a)}{k!}$ dan kalikan dengan $(x - a)^k$.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $\ln x$ di pusat $a = 1$, turunannya di $1$ adalah $0, 1, -1, 2, \dots$, menghasilkan $(x-1) - \frac{(x-1)^2}{2} + \frac{(x-1)^3}{3} - \dots$<br/><strong>Latihan:</strong> Tuliskan tiga suku pertama deret Taylor untuk $f(x) = \sqrt{x}$ di pusat $a = 4$.<br/><strong>Kunci:</strong> $2 + \frac{1}{4}(x - 4) - \frac{1}{64}(x - 4)^2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pusat di luar domain fungsi; pusat selalu di dalam domain.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan rumus Taylor Bab 2 dan menjadi inti bab ini. Sumber: Paul's Online Math Notes, <em>Calculus II — Taylor Series</em>, contoh deret berpusat di a bukan nol.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan pangkat x^k padahal pusatnya bukan nol.</p>

  </details>

  <details>
  <summary><h3>B. Turunan fungsi rasional di pusat bukan nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung turunan berulang fungsi rasional di pusat selain nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan berulang</li>
    <li>Pola tanda</li>
    <li>Penyederhanaan koefisien</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi rasional di pusat bukan nol memiliki turunan berulang yang membentuk pola tanda dan pangkat. Pola itu memungkinkan penulisan rumus koefisien umum.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk fungsi rasional $f(x) = \frac{1}{x - c}$ di pusat $a \neq c$, turunan ke-$k$ berbentuk $f^{(k)}(a) = \frac{(-1)^k k!}{(a - c)^{k+1}}$, sehingga koefisiennya $c_k = \frac{(-1)^k}{(a - c)^{k+1}}$.</p>
<ol>
<li>Hitung tiga turunan pertama $f'(x), f''(x), f'''(x)$ dan evaluasi di $x = a$.</li>
<li>Temukan pola tanda $(-1)^k$, faktorial $k!$, dan pangkat $(a - c)^{k+1}$.</li>
<li>Bagi dengan $k!$ untuk mendapatkan rumus umum koefisien $c_k$.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $f(x) = \frac{1}{x}$ di pusat $a = 1$, $c_k = (-1)^k$ sehingga deretnya $\sum_{k=0}^{\infty} (-1)^k (x - 1)^k$.<br/><strong>Latihan:</strong> Tentukan rumus umum koefisien $c_k$ untuk $f(x) = \frac{1}{x+2}$ di pusat $a = 1$.<br/><strong>Kunci:</strong> Dengan $a - (-2) = 3$, $f^{(k)}(1) = \frac{(-1)^k k!}{3^{k+1}}$, sehingga $c_k = \frac{(-1)^k}{3^{k+1}}$ dan deretnya $\sum_{k=0}^{\infty} \frac{(-1)^k}{3^{k+1}}(x - 1)^k$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut pembuktian pola lewat induksi; pola diperiksa pada beberapa orde pertama.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi contoh baku pada latihan Bab 13. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §11.10 deret Taylor pada pusat sembarang.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung turunan tanpa menyamakan penyebut sehingga polanya tidak terlihat.</p>

  </details>

  <details>
  <summary><h3>C. Daerah berlaku setelah pergeseran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan selang berlaku deret Taylor setelah pusatnya digeser.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Radius tetap</li>
    <li>Selang bergeser</li>
    <li>Titik singular terdekat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Radius deret tidak berubah karena pergeseran pusat, tetapi selangnya bergeser menjadi (a − R, a + R). Radius ditentukan oleh jarak pusat ke titik singular terdekat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daerah konvergensi terbuka di sekitar pusat $a$ adalah $|x - a| < R$, dengan $R$ merupakan jarak dari $a$ ke titik singularitas terdekat pada bidang kompleks/real.</p>
<ol>
<li>Tentukan semua titik di mana $f$ gagal terdiferensialkan atau tidak terdefinisi (singularitas).</li>
<li>Hitung jarak $R = |a - x_{\text{sing}}|$ terkecil dari pusat $a$.</li>
<li>Tuliskan selang $(a - R, a + R)$ lalu uji kedua titik ujungnya.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $\ln x$ di pusat $a = 1$, singularitas terdekat adalah $x = 0$, sehingga $R = |1 - 0| = 1$ dan deret berlaku pada $0 < x \le 2$.<br/><strong>Latihan:</strong> Tentukan radius $R$ dan selang berlaku untuk deret Taylor $f(x) = \frac{1}{x+2}$ di pusat $a = 1$.<br/><strong>Kunci:</strong> Singularitas di $x = -2$ berjarak $R = |1 - (-2)| = 3$, sehingga selang terbukanya $-2 < x < 4$ (divergen di kedua ujung $x = -2$ dan $x = 4$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi dengan beberapa titik singular pada subbab ini; contoh dibatasi satu singular.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi peringatan pada Subbab E. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §6.3 pergeseran pusat pengembangan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin selang deret berpusat nol padahal pusatnya sudah bergeser.</p>

  </details>

  <details>
  <summary><h3>D. Menggeser hasil deret yang sudah dikenal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperoleh deret berpusat a dengan mensubstitusikan x − a ke deret berpusat nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi x − a</li>
    <li>Deret baku</li>
    <li>Pemeriksaan dua suku</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian besar deret berpusat a diperoleh dengan mensubstitusikan x − a ke deret baku berpusat nol. Cara ini lebih hemat daripada menghitung turunan berulang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pergeseran deret baku dilakukan dengan substitusi aljabar $x = a + u$ ($u = x - a$) dan menyederhanakan konstanta pengali agar sesuai bentuk baku $g(u)$.</p>
<ol>
<li>Nyatakan fungsi dalam variabel $u = x - a$.</li>
<li>Faktorkan konstanta agar muncul bentuk baku seperti $\frac{1}{1 - r u}$ atau $\ln(1 + r u)$.</li>
<li>Terapkan deret Maclaurin baku dalam $u$ dan tentukan syarat $|r u| < 1$.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> $\frac{1}{3 - x} = \frac{1}{1 - (x-2)} = \sum_{k=0}^{\infty} (x-2)^k$ untuk $|x - 2| < 1$.<br/><strong>Latihan:</strong> Gunakan pergeseran deret baku untuk menuliskan deret Taylor $\frac{1}{x}$ di pusat $a = 2$ beserta selang berlakunya.<br/><strong>Kunci:</strong> $\frac{1}{x} = \frac{1}{2 + (x-2)} = \frac{1}{2} \cdot \frac{1}{1 + \frac{x-2}{2}} = \sum_{k=0}^{\infty} \frac{(-1)^k}{2^{k+1}}(x - 2)^k$, berlaku untuk $|x - 2| < 2$, yakni $0 < x < 4$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai substitusi yang mengubah bentuk fungsi secara rumit.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan C serta menjadi cara tercepat pada latihan Bab 13. Sumber: MIT OpenCourseWare 18.01SC, <em>Notes: Taylor Series</em>, contoh ln x di pusat 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mensubstitusikan x − a tanpa menyesuaikan selang berlakunya.</p>

  </details>

  <details>
  <summary><h3>E. Kekeliruan lazim pada pusat bergeser</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghindari kekeliruan yang sering muncul saat pusatnya bukan nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pangkat tanpa pengurangan</li>
    <li>Selang tanpa pergeseran</li>
    <li>Turunan di titik salah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kekeliruan tersering adalah menulis x^k alih-alih (x − a)^k, memakai selang berpusat nol, dan mengevaluasi turunan di nol padahal pusatnya a.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bentuk pangkat pada deret Taylor di pusat $a$ wajib berupa $(x - a)^k$, koefisien dievaluasi di $x = a$, dan selang konvergensi berpusat simetris di $a$.</p>
<ol>
<li>Pastikan pangkat variabel tertulis $(x - a)^k$, bukan $x^k$.</li>
<li>Verifikasi bahwa turunan dievaluasi di $x = a$, bukan di $0$.</li>
<li>Periksa bahwa selang terbuka berbentuk $(a - R, a + R)$ berpusat di $a$.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Deret $\sqrt{x}$ di pusat $4$ wajib memakai pangkat $(x-4)^k$: $2 + \frac{x-4}{4} - \frac{(x-4)^2}{64} + \dots$, bukan $x^k$.<br/><strong>Latihan:</strong> Perbaiki penulisan keliru deret $\frac{1}{x}$ di pusat $a = 2$: $\frac{1}{2} - \frac{x}{4} + \frac{x^2}{8} - \dots$ untuk $|x| < 2$.<br/><strong>Kunci:</strong> Pangkat dan pusat selangnya harus digeser ke $a=2$: $\frac{1}{2} - \frac{x-2}{4} + \frac{(x-2)^2}{8} - \dots$ untuk $|x - 2| < 2$ ($0 < x < 4$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut pemeriksaan formal; tiga pemeriksaan di atas menangkap sebagian besar kekeliruan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 6 dan menyambung ke sisa Lagrange Bab 7. Sumber: Paul's Online Math Notes, <em>Calculus II — Taylor Series</em>, contoh deret berpusat di a bukan nol.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa pangkat tetapi lupa memeriksa selang berlakunya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Sisa Lagrange dan Pembatasan Galat Aproksimasi</h2></summary>

<p><strong>Batas bab:</strong> Pembatasan galat menuntut batas atas turunan ke-(n+1) pada selang, bukan hanya di pusat. Pencarian batas M inilah bagian tersulit pada bab ini.</p>

<p><strong>Catatan:</strong> Bab ini memperkenalkan bentuk sisa Lagrange dan memakainya untuk membatasi galat polinomial Taylor pada suatu selang.</p>

  <details>
  <summary><h3>A. Definisi sisa dan perannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan hubungan fungsi, polinomial Taylor, dan sisa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>f(x) = T_n(x) + R_n(x)</li>
    <li>Sisa sebagai galat</li>
    <li>Ketergantungan pada x dan n</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sisa R_n adalah selisih antara fungsi dan polinomial Taylor-nya. Karena itu galat aproksimasi tepat sama dengan nilai sisa pada titik yang dihampiri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sisa Taylor orde-$n$ didefinisikan sebagai selisih eksak $R_n(x) = f(x) - T_n(x)$.</p>
<ol>
<li>Tentukan polinomial aproksimasi $T_n(x)$ pada titik $x$.</li>
<li>Hitung nilai $T_n(x)$ dan bandingkan dengan nilai acuan $f(x)$.</li>
<li>Nyatakan $R_n(x) = f(x) - T_n(x)$ beserta tandanya (positif berarti $T_n$ menaksir kurang, negatif berarti menaksir lebih).</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $e^x$ dengan $T_3$ di $x = 0,2$, $T_3(0,2) \approx 1,221333$ dan $e^{0,2} \approx 1,221403$, sehingga $R_3(0,2) \approx +0,000069 > 0$.<br/><strong>Latihan:</strong> Tentukan tanda sisa $R_2(0,3)$ untuk $f(x) = \cos x$ dengan $T_2(x) = 1 - \frac{x^2}{2}$ di $x = 0,3$ (diketahui $\cos 0,3 \approx 0,955336$).<br/><strong>Kunci:</strong> $T_2(0,3) = 1 - 0,045 = 0,955$, sehingga $R_2(0,3) = 0,955336 - 0,955 = +0,000336 > 0$ (bertanda positif karena suku berikutnya $+\frac{x^4}{24} > 0$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menurunkan bentuk sisa; bentuk itu dipakai sebagai rumus siap pakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan polinomial Taylor Bab 2 dan menjadi dasar Subbab B sampai E. Sumber: Paul's Online Math Notes, <em>Calculus II — Taylor Series</em>, bentuk sisa dan pembatasan galat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan galat dengan suku terakhir yang dijumlahkan.</p>

  </details>

  <details>
  <summary><h3>B. Bentuk Lagrange untuk sisa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan bentuk Lagrange sisa Taylor beserta letak titik antaranya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus R_n(x)</li>
    <li>Turunan ke-(n+1)</li>
    <li>Titik c di antara a dan x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk Lagrange menyatakan R_n(x) sama dengan turunan ke-(n+1) fungsi di suatu titik c dikali (x − a)^{n+1} dibagi (n+1)!. Titik c berada di antara pusat a dan titik x.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bentuk sisa Lagrange menyatakan bahwa jika $f^{(n+1)}$ kontinu pada selang antara $a$ dan $x$, maka terdapat $c$ di antara $a$ dan $x$ sedemikian sehingga $R_n(x) = \frac{f^{(n+1)}(c)}{(n+1)!}(x - a)^{n+1}$.</p>
<ol>
<li>Identifikasi orde $n$ dan pusat $a$.</li>
<li>Hitung bentuk turunan orde ke-$(n+1)$, yaitu $f^{(n+1)}(c)$.</li>
<li>Substitusikan ke $\frac{f^{(n+1)}(c)}{(n+1)!}(x - a)^{n+1}$ dengan syarat $c$ terletak di antara $a$ dan $x$.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $T_2(x)$ dari $e^x$ di $a = 0$, $R_2(x) = \frac{e^c}{3!} x^3 = \frac{e^c x^3}{6}$ dengan $c$ di antara $0$ dan $x$.<br/><strong>Latihan:</strong> Tuliskan bentuk sisa Lagrange $R_3(x)$ untuk $T_3(x)$ dari $f(x) = \sin x$ di pusat $a = 0$.<br/><strong>Kunci:</strong> Karena $\frac{d^4}{dx^4}(\sin x) = \sin x$, maka $R_3(x) = \frac{\sin c}{4!} x^4 = \frac{\sin c}{24} x^4$ untuk suatu $c$ di antara $0$ dan $x$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membuktikan bentuk Lagrange; bentuknya dipakai sebagai rumus baku.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi inti Bab 7. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §11.11 taksiran galat dan sisa Lagrange.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan turunan ke-n padahal rumusnya memakai turunan ke-(n+1).</p>

  </details>

  <details>
  <summary><h3>C. Mencari batas atas turunan pada selang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan batas M untuk turunan ke-(n+1) pada selang yang relevan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas M pada selang</li>
    <li>Pemeriksaan tanda turunan</li>
    <li>Pemilihan batas aman</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas galat diperoleh dengan mengganti turunan di titik c oleh batas atasnya pada seluruh selang. Batas M harus sah untuk setiap c yang mungkin, sehingga dipilih batas aman.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konstanta batas atas turunan didefinisikan sebagai $M \ge \max_{t \in I} |f^{(n+1)}(t)|$ pada selang $I$ yang memuat $a$ dan $x$.</p>
<ol>
<li>Tuliskan rumus $|f^{(n+1)}(t)|$ pada selang tertutup antara $a$ dan $x$.</li>
<li>Analisis kemonotonan atau batas alami fungsi (misalnya $|\sin t| \le 1$, atau $e^t$ naik monoton).</li>
<li>Pilih nilai batas atas aman $M$ (boleh sedikit dibulatkan ke atas agar aman).</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $f(x) = e^x$ pada $[0; 0,2]$, karena $e^t$ naik, diambil $M = e^{0,2} \approx 1,2214$ (atau batas atas aman $M = 1,3$ atau $e < 3$).<br/><strong>Latihan:</strong> Tentukan batas atas $M$ yang sah untuk $|f^{(4)}(t)|$ dari $f(x) = \sin x$ pada $[0; 0,5]$ dengan $n = 3$.<br/><strong>Kunci:</strong> $f^{(4)}(t) = \sin t$; pada $[0; 0,5]$, $\sin t$ naik sehingga batas ketatnya $M = \sin(0,5) \approx 0,4795$, atau batas atas universal yang sangat mudah dan sah adalah $M = 1$ (atau $M = 0,5$ karena $\sin t \le t$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut batas terketat; batas aman yang mudah dibuktikan dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi langkah tersulit pada pembatasan galat. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §6.4 sisa Taylor dan batas galat.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil nilai turunan di pusat sebagai batas, padahal batas harus berlaku di seluruh selang.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung batas galat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung batas galat aproksimasi dengan rumus sisa Lagrange.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi M</li>
    <li>Pangkat (x − a)^{n+1}</li>
    <li>Pembagi (n+1)!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setelah M ditentukan, batas galat diperoleh dengan mengganti turunan oleh M pada rumus sisa. Hasilnya berupa bilangan yang bergantung pada jarak x ke pusat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ketaksamaan batas galat Taylor-Lagrange menyatakan $|R_n(x)| \le \frac{M |x - a|^{n+1}}{(n+1)!}$ dengan $|f^{(n+1)}(t)| \le M$ pada selang antara $a$ dan $x$.</p>
<ol>
<li>Tentukan $M$ untuk $|f^{(n+1)}(t)|$ pada selang antara $a$ dan $x$.</li>
<li>Hitung faktor $(n+1)!$ dan $|x - a|^{n+1}$.</li>
<li>Substitusikan ke $\frac{M |x - a|^{n+1}}{(n+1)!}$ untuk mendapatkan batas galat maksimum.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $e^x$ dengan $T_3$ di $x = 0,2$ ($M = e^{0,2} \approx 1,2214$), batas galatnya $\frac{1,2214 \cdot (0,2)^4}{24} \approx 0,0000814$.<br/><strong>Latihan:</strong> Hitung batas galat Lagrange untuk $T_4(0,5)$ pada $e^x$ di pusat $0$ menggunakan batas aman $M = e^{0,5} < 2$.<br/><strong>Kunci:</strong> $|R_4(0,5)| \le \frac{2 \cdot (0,5)^5}{5!} = \frac{2 \cdot 0,03125}{120} \approx 0,000521$ (atau dengan $M = 1,65$: $\approx 0,000430$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut batas terketat; batas dari M aman sudah memenuhi syarat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan menjadi hasil akhir bab ini. Sumber: Paul's Online Math Notes, <em>Calculus II — Taylor Series</em>, bentuk sisa dan pembatasan galat.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai jarak ke pusat tanpa memangkatkan ke-(n+1).</p>

  </details>

  <details>
  <summary><h3>E. Membandingkan batas galat dengan galat sebenarnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa bahwa batas galat memang lebih besar daripada galat sebenarnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Galat sebenarnya</li>
    <li>Batas aman</li>
    <li>Pemeriksaan kewajaran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas galat dari sisa Lagrange selalu lebih besar atau sama dengan galat sebenarnya. Bila hasilnya lebih kecil, ada kekeliruan pada penentuan M atau pada perhitungan batasnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap batas galat yang sah wajib memenuhi $|R_n(x)| = |f(x) - T_n(x)| \le \frac{M |x - a|^{n+1}}{(n+1)!}$.</p>
<ol>
<li>Hitung nilai galat sebenarnya $|f(x) - T_n(x)|$ memakai nilai acuan yang lebih teliti.</li>
<li>Bandingkan dengan batas galat Lagrange yang dihitung sebelumnya.</li>
<li>Jika galat sebenarnya melebihi batas, periksa kembali nilai $M$, faktorial $(n+1)!$, atau batas selangnya.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada Subbab D, batas galat $0,0000814$ memang lebih besar daripada galat sebenarnya $0,000069$.<br/><strong>Latihan:</strong> Periksa apakah batas galat Lagrange untuk $T_2(0,3)$ pada $\cos x$ (dengan $M = 1$) lebih besar daripada galat sebenarnya $0,000336$.<br/><strong>Kunci:</strong> Batas galat Lagrange dengan $M = 1$ adalah $\frac{1 \cdot (0,3)^3}{3!} = \frac{0,027}{6} = 0,0045$, yang jauh lebih besar daripada galat sebenarnya $0,000336$ (sehingga batas sah; bahkan batas pada suku $x^4/24$ adalah $0,0003375 > 0,000336$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut penghitungan galat sebenarnya secara teliti; pemeriksaan kewajaran sudah cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 7 dan menyambung ke pemilihan orde Bab 8. Sumber: MIT OpenCourseWare 18.01SC, <em>Notes: Taylor Series</em>, contoh pembatasan galat dengan M.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima batas galat yang lebih kecil daripada galat sebenarnya tanpa memeriksa ulang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Galat Jumlah Terpotong dan Pemilihan Orde yang Cukup</h2></summary>

<p><strong>Batas bab:</strong> Penentuan orde menuntut percobaan bertahap karena batas galat bergantung pada n melalui faktorial dan pangkat. Tidak ada rumus tertutup untuk n.</p>

<p><strong>Catatan:</strong> Bab ini membalik arah pemakaian sisa Lagrange: dari batas galat yang diketahui ditentukan orde polinomial yang diperlukan untuk mencapai toleransi.</p>

  <details>
  <summary><h3>A. Menyusun ketaksamaan galat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun ketaksamaan yang menghubungkan batas galat dengan toleransi yang diminta.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas galat sebagai fungsi n</li>
    <li>Toleransi</li>
    <li>Ketaksamaan yang harus dipenuhi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Orde yang diperlukan adalah orde terkecil yang membuat batas galatnya tidak melebihi toleransi. Ketaksamaan itu disusun dari rumus sisa dengan M yang sesuai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menjamin galat tidak melebihi toleransi $\varepsilon > 0$, susun pertidaksamaan $\frac{M |x - a|^{n+1}}{(n+1)!} \le \varepsilon$.</p>
<ol>
<li>Tetapkan toleransi $\varepsilon$, titik sasaran $x$, dan pusat $a$.</li>
<li>Cari batas $M$ yang berlaku seragam (tidak bergantung pada $n$, atau terdefinisi untuk semua $n$).</li>
<li>Tuliskan pertidaksamaan $\frac{M |x - a|^{n+1}}{(n+1)!} \le \varepsilon$ untuk dicari nilai $n$ terkecilnya.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $e^x$ di $x = 0,5$ dengan $\varepsilon = 10^{-3}$ ($M = 2$), pertidaksamaannya $\frac{2 \cdot (0,5)^{n+1}}{(n+1)!} \le 0,001$.<br/><strong>Latihan:</strong> Susun pertidaksamaan galat untuk menghampiri $\cos(0,4)$ di pusat $0$ dengan toleransi $\varepsilon = 10^{-4}$ memakai $M = 1$.<br/><strong>Kunci:</strong> Karena $|f^{(n+1)}(t)| \le 1$ untuk semua $n$, pertidaksamaannya adalah $\frac{(0,4)^{n+1}}{(n+1)!} \le 10^{-4}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut penyelesaian ketaksamaan secara tertutup; percobaan bertahap dianggap sah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan sisa Lagrange Bab 7 dan menjadi langkah pertama bab ini. Sumber: Paul's Online Math Notes, <em>Calculus II — Taylor Series</em>, contoh menentukan orde untuk toleransi tertentu.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyusun ketaksamaan tanpa menyertakan faktorial sehingga ordenya terlalu kecil.</p>

  </details>

  <details>
  <summary><h3>B. Mencoba orde bertahap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan orde minimum dengan mencoba beberapa nilai n secara berurutan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Percobaan n = 1, 2, 3</li>
    <li>Pemeriksaan batas</li>
    <li>Penghentian pada orde pertama yang cukup</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Orde minimum dicari dengan menaikkan n satu per satu sampai batas galat memenuhi toleransi. Karena faktorial tumbuh cepat, biasanya hanya perlu beberapa percobaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pencarian orde minimum $n$ dilakukan dengan mengevaluasi $B(n) = \frac{M |x - a|^{n+1}}{(n+1)!}$ untuk $n = 1, 2, 3, \dots$ hingga tercapai $B(n) \le \varepsilon$.</p>
<ol>
<li>Mulai dari $n = 1$ dan hitung nilai batas $B(n)$.</li>
<li>Jika $B(n) > \varepsilon$, naikkan $n$ sebesar $1$ dan hitung ulang.</li>
<li>Berhenti pada $n$ pertama yang memenuhi $B(n) \le \varepsilon$.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $e^x$ di $x = 0,5$ ($M = 2$, $\varepsilon = 10^{-3}$): $n=2 \Rightarrow \frac{2(0,125)}{6} \approx 0,0417$; $n=3 \Rightarrow \frac{2(0,0625)}{24} \approx 0,00521$; $n=4 \Rightarrow \frac{2(0,03125)}{120} \approx 0,000521 \le 10^{-3}$, sehingga cukup $n = 4$ (atau dengan $M = e^{0,5} \approx 1,65$, $n=4$ memberi $0,00043 \le 10^{-3}$).<br/><strong>Latihan:</strong> Tentukan orde minimum $n$ untuk $e^{0,5}$ dengan $M = 1,65$ agar galatnya $\le 10^{-5}$.<br/><strong>Kunci:</strong> Pada $n = 5$: $\frac{1,65 \cdot (0,5)^6}{720} \approx 3,58 \cdot 10^{-5} > 10^{-5}$; pada $n = 6$: $\frac{1,65 \cdot (0,5)^7}{5040} \approx 2,56 \cdot 10^{-6} \le 10^{-5}$. Jadi dibutuhkan $n = 6$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai taksiran asimtotik untuk mempercepat pencarian; percobaan langsung dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi prosedur baku bab ini. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §11.11 pemilihan orde aproksimasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghentikan pencarian pada orde yang batasnya belum diperiksa.</p>

  </details>

  <details>
  <summary><h3>C. Pengaruh jarak ke pusat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bagaimana jarak titik ke pusat mempengaruhi orde yang diperlukan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jarak |x − a|</li>
    <li>Pangkat jarak</li>
    <li>Penambahan orde</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Makin jauh titik dari pusat, makin besar pangkat jarak yang muncul sehingga orde yang diperlukan bertambah. Karena itu pemilihan pusat yang dekat dengan sasaran sangat menolong.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Batas galat bergantung secara pangkat pada jarak $d = |x - a|$ melalui faktor $d^{n+1}$, sehingga jarak yang lebih besar menuntut orde $n$ lebih tinggi.</p>
<ol>
<li>Hitung jarak $d_1 = |x_1 - a|$ dan $d_2 = |x_2 - a|$.</li>
<li>Cari orde minimum $n_1$ dan $n_2$ untuk toleransi $\varepsilon$ yang sama.</li>
<li>Bandingkan $n_1$ dan $n_2$ untuk menilai efisiensi pusat $a$.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $e^x$ ($\varepsilon = 10^{-3}$): di $x = 0,1$ ($M=1,2$) cukup $n = 2$ (batas $2 \cdot 10^{-4}$), sedangkan di $x = 1$ ($M=3$) diperlukan $n = 6$ (pada $n=5$, batas $\frac{3}{720} \approx 0,00417 > 10^{-3}$; pada $n=6$, $\frac{3}{5040} \approx 0,000595$).<br/><strong>Latihan:</strong> Bandingkan orde minimum $n$ untuk $e^x$ di $x = 0,2$ ($M = 1,3$) dan $x = 0,8$ ($M = 2,3$) dengan toleransi $\varepsilon = 10^{-3}$.<br/><strong>Kunci:</strong> Di $x = 0,2$: $n = 2$ memberi $\frac{1,3(0,008)}{6} \approx 0,00173 > 10^{-3}$ dan $n = 3$ memberi $\frac{1,3(0,0016)}{24} \approx 8,67 \cdot 10^{-5} \le 10^{-3}$ ($n=3$). Di $x = 0,8$: $n = 4$ memberi $\approx 0,00628$, sedangkan $n = 5$ memberi $\frac{2,3(0,8)^6}{720} \approx 0,000837 \le 10^{-3}$ ($n=5$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut tabel lengkap; dua contoh pembanding sudah cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi alasan pemilihan pusat pada Bab 1 Subbab D. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §6.4 banyak suku dan ketelitian.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap orde yang sama selalu cukup untuk semua titik.</p>

  </details>

  <details>
  <summary><h3>D. Galat jumlah terpotong pada deret</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan galat pemotongan deret dari galat aproksimasi polinomial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemotongan setelah suku ke-n</li>
    <li>Sisa deret</li>
    <li>Kesamaan kedua sudut pandang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat pemotongan deret setelah suku ke-n sama dengan sisa R_n pada titik yang sama. Kedua sudut pandang memberi batas yang sama, sehingga rumus sisa Lagrange dapat dipakai untuk keduanya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemotongan deret setelah suku berderajat $n$ berarti memakai $T_n(x)$, sehingga galat pemotongannya sama dengan $|R_n(x)| \le \frac{M |x - a|^{n+1}}{(n+1)!}$.</p>
<ol>
<li>Tentukan derajat suku terakhir yang dipertahankan sebagai $n$.</li>
<li>Identifikasi turunan orde $(n+1)$ dan batasnya $M$.</li>
<li>Hitung batas $|R_n(x)|$ di titik sasaran.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Memotong deret $e^x$ setelah suku $\frac{x^4}{24}$ ($n = 4$, yaitu $5$ suku) di $x = 0,5$ dengan $M = 1,65$ memberi batas galat $\frac{1,65(0,5)^5}{120} \approx 0,00043$.<br/><strong>Latihan:</strong> Hitung batas galat pemotongan deret $e^x$ di $x = 0,5$ ($M = 1,65$) jika dipotong setelah suku $\frac{x^3}{6}$ ($n = 3$).<br/><strong>Kunci:</strong> $|R_3(0,5)| \le \frac{1,65 \cdot (0,5)^4}{4!} = \frac{1,65 \cdot 0,0625}{24} \approx 0,00430$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membedakan kedua istilah secara formal; kesamaannya yang ditekankan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menyambung ke pemilihan orde pada Bab 20. Sumber: MIT OpenCourseWare 18.01SC, <em>Notes: Taylor Series</em>, contoh penentuan n dari batas galat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung galat pemotongan dengan suku terakhir yang dijumlahkan.</p>

  </details>

  <details>
  <summary><h3>E. Menuliskan hasil lengkap dengan orde</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan hasil aproksimasi beserta orde dan batas galatnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi T_n</li>
    <li>Titik yang dihampiri</li>
    <li>Batas galat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil aproksimasi ditulis lengkap bila memuat polinomial yang dipakai, titiknya, nilai hasilnya, dan batas galatnya. Penulisan ini membuat hasil dapat diperiksa ulang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pelaporan aproksimasi yang lengkap menyertakan polinomial $T_n$, titik $x$, nilai hampiran, serta jaminan batas galat $|R_n(x)| \le B$.</p>
<ol>
<li>Tuliskan bentuk $T_n(x)$ dan pusat $a$ yang dipakai.</li>
<li>Hitung nilai $T_n(x)$ pada titik sasaran.</li>
<li>Cantumkan batas galat Lagrange dan selang nilai eksak $[T_n(x) - B,\; T_n(x) + B]$.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> $e^{0,5} \approx T_4(0,5) = 1 + 0,5 + 0,125 + 0,020833 + 0,002604 = 1,648438$ dengan batas galat $0,00043$ ($M = 1,65$).<br/><strong>Latihan:</strong> Tuliskan hasil lengkap untuk $\cos(0,4)$ memakai $T_4(0,4)$ (tiga suku tak nol) dan batas galat dengan $M = 1$ (perhatikan suku $x^5$ bernilai $0$ sehingga $R_4 = R_5$).<br/><strong>Kunci:</strong> $\cos(0,4) \approx T_4(0,4) = 1 - \frac{0,16}{2} + \frac{0,0256}{24} = 0,921067$, dengan batas galat $|R_5(0,4)| \le \frac{1 \cdot (0,4)^6}{6!} = \frac{0,004096}{720} \approx 0,0000057$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengatur urutan penulisan; kelengkapan unsurnya yang dinilai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 8 dan menyambung ke fungsi analitik Bab 9. Sumber: Paul's Online Math Notes, <em>Calculus II — Taylor Series</em>, contoh menentukan orde untuk toleransi tertentu.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan hasil tanpa orde sehingga ketelitiannya tidak dapat diperiksa.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Fungsi Analitik dan Kapan Deret Taylor Mewakili Fungsi</h2></summary>

<p><strong>Batas bab:</strong> Koefisien yang benar belum menjamin kesetaraan. Bab ini menjelaskan mengapa syarat tambahan diperlukan dan bagaimana syarat itu diperiksa.</p>

<p><strong>Catatan:</strong> Bab ini menetapkan syarat agar deret Taylor benar-benar mewakili fungsinya, yaitu sisa yang menuju nol pada titik yang ditinjau.</p>

  <details>
  <summary><h3>A. Syarat sisa menuju nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan syarat yang membuat deret Taylor sama dengan fungsinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>R_n(x) menuju nol</li>
    <li>Kesetaraan fungsi dan deret</li>
    <li>Berlaku per titik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret Taylor mewakili fungsi di titik x bila sisa R_n(x) menuju nol saat n membesar. Tanpa syarat ini, deretnya hanya memiliki koefisien yang benar tetapi belum tentu jumlahnya sama dengan fungsi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Suatu fungsi $f(x)$ sama dengan deret Taylor-nya di suatu titik $x$ jika dan hanya jika $\lim_{n \to \infty} R_n(x) = 0$.</p>
<ol>
<li>Tuliskan identitas $f(x) = T_n(x) + R_n(x)$.</li>
<li>Ambil batas atas $|R_n(x)|$ dalam bentuk yang bergantung pada $n$.</li>
<li>Periksa apakah $\lim_{n \to \infty} |R_n(x)| = 0$.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $e^x$, $|R_n(x)| \le \frac{e^{|x|} |x|^{n+1}}{(n+1)!} \to 0$ saat $n \to \infty$ untuk setiap $x \in \mathbb{R}$.<br/><strong>Latihan:</strong> Periksa syarat $\lim_{n \to \infty} R_n(x) = 0$ untuk $f(x) = \cos x$ di sembarang $x \in \mathbb{R}$.<br/><strong>Kunci:</strong> Karena $|f^{(n+1)}(c)| \le 1$ untuk semua $c$ dan $n$, $|R_n(x)| \le \frac{|x|^{n+1}}{(n+1)!}$. Karena $\lim_{n \to \infty} \frac{|x|^{n+1}}{(n+1)!} = 0$ untuk setiap $x \in \mathbb{R}$, syarat terpenuhi di seluruh $\mathbb{R}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membuktikan bahwa sisa menuju nol untuk semua fungsi; pemeriksaan dilakukan per contoh.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan sisa Lagrange Bab 7 dan menjadi pernyataan inti bab ini. Sumber: Paul's Online Math Notes, <em>Calculus II — Taylor Series</em>, teorema sisa menuju nol dan syarat representasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan kesetaraan hanya dari kesamaan koefisien.</p>

  </details>

  <details>
  <summary><h3>B. Fungsi analitik pada selang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan arti fungsi analitik dan menyebutkan contohnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Semua turunan ada</li>
    <li>Deret mewakili pada selang</li>
    <li>Contoh fungsi elementer</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi disebut analitik pada selang bila deret Taylor di setiap titik selang mewakili fungsi itu pada suatu lingkungan titik tersebut. Fungsi elementer seperti eksponen, sinus, kosinus, dan rasional bersifat analitik di dalam daerahnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Fungsi $f$ bersifat analitik pada selang terbuka $I$ jika pada setiap $a \in I$ terdapat radius $R > 0$ sedemikian sehingga $f(x) = \sum_{k=0}^{\infty} \frac{f^{(k)}(a)}{k!}(x - a)^k$ untuk $|x - a| < R$.</p>
<ol>
<li>Pastikan $f$ terdiferensialkan tak hingga kali ($C^\infty$) pada selang $I$.</li>
<li>Tunjukkan bahwa sisa Taylor $R_n(x)$ menuju $0$ di sekitar setiap titik $a \in I$.</li>
<li>Simpulkan bahwa deret Taylor merepresentasikan $f$ secara eksak pada $I$.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> $e^x$, $\sin x$, dan $\cos x$ analitik pada seluruh garis real $(-\infty, \infty)$.<br/><strong>Latihan:</strong> Jelaskan mengapa $f(x) = \frac{1}{1-x}$ analitik pada $|x| < 1$.<br/><strong>Kunci:</strong> Pada $|x| < 1$, jumlah parsial deret geometrinya memenuhi $\frac{1}{1-x} - \sum_{k=0}^{n} x^k = \frac{x^{n+1}}{1-x}$, yang menuju $0$ saat $n \to \infty$ untuk setiap $|x| < 1$ (dan serupa untuk tiap pusat $a \in (-1, 1)$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak masuk ke syarat analitik pada bilangan kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi istilah baku pada bab ini. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §6.3 fungsi yang sama dengan deret Taylor-nya.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut fungsi analitik di seluruh garis real padahal ada titik singular.</p>

  </details>

  <details>
  <summary><h3>C. Bukti sisa menuju nol untuk fungsi dasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa sisa menuju nol pada fungsi eksponen dan trigonometri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas turunan oleh M</li>
    <li>Faktorial mengalahkan pangkat</li>
    <li>Kesimpulan untuk semua x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada fungsi eksponen dan trigonometri, seluruh turunannya dibatasi oleh satu bilangan. Karena faktorial tumbuh lebih cepat daripada pangkat, batas sisanya menuju nol untuk setiap x.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pembuktian kesamaan $f(x)$ dengan deret Maclaurin-nya memanfaatkan batas faktorial $\lim_{n \to \infty} \frac{|x|^{n+1}}{(n+1)!} = 0$.</p>
<ol>
<li>Cari batas seragam $M$ untuk $|f^{(n+1)}(c)|$ yang tidak bergantung pada $n$ (pada $x$ tetap).</li>
<li>Terapkan pertidaksamaan $0 \le |R_n(x)| \le M \frac{|x|^{n+1}}{(n+1)!}$.</li>
<li>Gunakan teorema apit bersama $\lim_{n \to \infty} \frac{|x|^{n+1}}{(n+1)!} = 0$.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $\sin x$, $|f^{(n+1)}(c)| \le 1$ untuk semua $n$, sehingga $|R_n(x)| \le \frac{|x|^{n+1}}{(n+1)!} \to 0$.<br/><strong>Latihan:</strong> Tuliskan argumen pembuktian yang sama untuk membuktikan $\cos x = \sum_{k=0}^{\infty} \frac{(-1)^k x^{2k}}{(2k)!}$ pada seluruh $\mathbb{R}$.<br/><strong>Kunci:</strong> Setiap turunan $\cos x$ adalah $\pm \cos x$ atau $\pm \sin x$, sehingga $|f^{(n+1)}(c)| \le 1$ ($M = 1$). Oleh karena itu $0 \le |R_n(x)| \le \frac{|x|^{n+1}}{(n+1)!} \to 0$ saat $n \to \infty$ untuk setiap $x \in \mathbb{R}$, sehingga $\cos x$ sama dengan deret Maclaurin-nya di mana-mana.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan memakai tangga pertumbuhan Buku 29 Bab 8 tanpa membuktikannya ulang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan B serta menjadi bukti terpenting bab ini. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §11.10 syarat deret Taylor mewakili fungsi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pangkat mengalahkan faktorial sehingga batas sisanya tidak menuju nol.</p>

  </details>

  <details>
  <summary><h3>D. Fungsi yang deretnya tidak mewakili</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bahwa ada fungsi dengan semua turunan di pusat tetapi deretnya tidak mewakili fungsi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan nol di pusat</li>
    <li>Deret nol</li>
    <li>Fungsi bukan nol di luar pusat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Terdapat fungsi yang semua turunannya di pusat bernilai nol, sehingga deret Taylor-nya nol, padahal fungsinya tidak nol di titik lain. Kasus ini menunjukkan koefisien yang benar tidak cukup.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Keberadaan turunan tak hingga kali ($C^\infty$) belum menjamin $R_n(x) \to 0$; deret Taylor suatu fungsi bisa konvergen ke fungsi lain selain $f(x)$.</p>
<ol>
<li>Hitung semua turunan $f^{(k)}(a)$ di pusat $a$.</li>
<li>Susun deret Taylor $\sum \frac{f^{(k)}(a)}{k!}(x - a)^k$ yang terbentuk.</li>
<li>Bandingkan jumlah deret tersebut dengan nilai asli $f(x)$ pada $x \neq a$.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Fungsi yang bernilai $0$ di $x=0$ dan $e^{-1/x^2}$ untuk $x \neq 0$ menghasilkan deret Maclaurin nol identik ($0$), padahal $f(x) > 0$ untuk $x \neq 0$.<br/><strong>Latihan:</strong> Jelaskan mengapa kasus ini tidak melanggar teorema ketunggalan koefisien deret pangkat.<br/><strong>Kunci:</strong> Teorema ketunggalan menyatakan bahwa jika $f(x) = \sum c_k x^k$ berlaku pada suatu selang buka di sekitar $0$, maka $c_k$ tunggal. Pada fungsi tandingan tersebut, $f(x)$ tidak sama dengan deret pangkat mana pun pada selang buka di sekitar $0$, sehingga hipotesis teorema tidak terpenuhi.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menyusun rumus fungsi rumit; contohnya dijelaskan secara deskriptif pada Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi alasan keberadaan Bab 10. Sumber: MIT OpenCourseWare 18.01SC, <em>Notes: Taylor Series</em>, catatan syarat sisa menuju nol.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap fungsi dengan semua turunan memiliki deret yang mewakilinya.</p>

  </details>

  <details>
  <summary><h3>E. Menyimpulkan dengan benar pada soal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan kesimpulan kesetaraan dengan syarat yang tepat pada soal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan sisa</li>
    <li>Penulisan selang</li>
    <li>Kesimpulan yang tidak melampaui bukti</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesimpulan kesetaraan ditulis bersama selang berlakunya dan alasan sisa menuju nol. Kesimpulan tanpa salah satu unsur itu dianggap belum lengkap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kesimpulan kesamaan fungsi dan deretnya harus memuat bentuk deret, daerah berlakunya, serta alasan konvergensi sisa menuju nol.</p>
<ol>
<li>Nyatakan deret Taylor beserta pusatnya.</li>
<li>Cantumkan selang $x$ tempat kesamaan berlaku.</li>
<li>Sebutkan argumen sisa $R_n(x) \to 0$ yang mendasari kesamaan tersebut.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> "$e^x = \sum_{k=0}^{\infty} \frac{x^k}{k!}$ berlaku untuk semua $x \in \mathbb{R}$ karena batas sisa Lagrange-nya $\frac{e^{|x|}|x|^{n+1}}{(n+1)!} \to 0$ saat $n \to \infty$."<br/><strong>Latihan:</strong> Tuliskan kesimpulan lengkap serupa untuk $\ln(1+x)$ pada $-1 < x \le 1$.<br/><strong>Kunci:</strong> "$\ln(1+x) = \sum_{k=1}^{\infty} \frac{(-1)^{k-1} x^k}{k}$ berlaku untuk $-1 < x \le 1$ karena pada selang tersebut sisa integral/Taylor-nya menuju $0$ saat $n \to \infty$ (dan divergen di $x = -1$ serta $|x| > 1$)."</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut pemeriksaan ujung selang pada setiap contoh; contoh dipilih agar batasnya jelas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 9 dan menyambung ke contoh fungsi tandingan Bab 10. Sumber: Paul's Online Math Notes, <em>Calculus II — Taylor Series</em>, teorema sisa menuju nol dan syarat representasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan kesetaraan tanpa menyebut alasan sisa menuju nol.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Contoh Fungsi dengan Turunan Semua Orde Nol yang Bukan Nol</h2></summary>

<p><strong>Batas bab:</strong> Contoh disajikan secara deskriptif, bukan sebagai latihan menghitung turunan rumit. Tujuannya memahami mengapa syarat sisa menuju nol tidak boleh dilewati.</p>

<p><strong>Catatan:</strong> Bab ini menyajikan contoh tandingan yang menunjukkan batas tegas antara koefisien Taylor dan kesetaraan fungsi dengan deretnya.</p>

  <details>
  <summary><h3>A. Bentuk fungsi tandingan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bentuk fungsi yang semua turunannya nol di satu titik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai nol di pusat</li>
    <li>Turunan nol semua orde</li>
    <li>Nilai positif di luar pusat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi tandingan bernilai nol di pusat, dan semua turunannya di pusat juga nol karena faktor eksponensial menekan pertumbuhannya lebih cepat daripada pangkat mana pun. Di titik lain fungsinya positif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Fungsi tandingan Cauchy didefinisikan sepotong-sepotong sebagai $f(x) = e^{-1/x^2}$ untuk $x \neq 0$ dan $f(0) = 0$.</p>
<ol>
<li>Periksa limit $\lim_{x \to 0} \frac{e^{-1/x^2}}{x^m} = 0$ untuk setiap $m \ge 0$.</li>
<li>Gunakan induksi untuk menunjukkan $f^{(k)}(0) = 0$ untuk semua $k \ge 0$.</li>
<li>Evaluasi $f(x) = e^{-1/x^2} > 0$ untuk $x \neq 0$.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $f(x) = e^{-1/x^2}$ ($x \neq 0$) dan $f(0) = 0$, $f'(0) = \lim_{h \to 0} \frac{e^{-1/h^2}}{h} = 0$, dan demikian pula seluruh turunan lebih tingginya bernilai $0$.<br/><strong>Latihan:</strong> Hitung nilai $f(0,1)$ untuk membuktikan $f(0,1) > 0$.<br/><strong>Kunci:</strong> $f(0,1) = e^{-1/(0,1)^2} = e^{-100} \approx 3,72 \cdot 10^{-44} > 0$ (sangat kecil tetapi tidak sama dengan $0$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut perhitungan turunan orde tinggi fungsi itu; hasilnya dinyatakan sebagai sifat yang sudah dikenal.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan peringatan Bab 9 dan menjadi inti contoh tandingan. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §6.3 contoh tandingan pada representasi Taylor.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan fungsi yang semua turunannya nol di pusat berarti fungsi nol di mana-mana.</p>

  </details>

  <details>
  <summary><h3>B. Deret Taylor yang dihasilkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan deret Taylor fungsi tandingan dan membandingkannya dengan fungsi aslinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Semua koefisien nol</li>
    <li>Deret nol</li>
    <li>Fungsi tidak nol</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena semua turunan di pusat bernilai nol, deret Taylor fungsi tandingan seluruhnya nol. Deret itu sama dengan fungsi hanya di pusat, bukan di sekitarnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Karena $f^{(k)}(0) = 0$ untuk semua $k \ge 0$, deret Maclaurin fungsi Cauchy adalah $0 + 0x + 0x^2 + \dots = 0$ dengan $R = \infty$.</p>
<ol>
<li>Substitusikan $f^{(k)}(0) = 0$ ke rumus $\frac{f^{(k)}(0)}{k!} x^k$.</li>
<li>Catat bahwa deretnya konvergen ke $0$ untuk setiap $x \in \mathbb{R}$.</li>
<li>Bandingkan nilai jumlah deret ($0$) dengan $f(x) = e^{-1/x^2} > 0$ pada $x \neq 0$.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Deret Maclaurin-nya $0 + 0x + 0x^2 + \dots$ bernilai $0$ di semua $x$, sedangkan $f(0,1) = e^{-100} > 0$.<br/><strong>Latihan:</strong> Bandingkan nilai deret Maclaurin dan nilai $f(x)$ di $x = 0,5$.<br/><strong>Kunci:</strong> Nilai deret Maclaurin di $x = 0,5$ adalah $0$, sedangkan nilai fungsi aslinya adalah $f(0,5) = e^{-1/0,25} = e^{-4} \approx 0,01832 \neq 0$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kekonvergenan deret nol; deret nol konvergen ke nol di semua titik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi akibat langsung dari sifat turunannya. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §11.10 catatan fungsi dengan deret Taylor nol.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan deretnya mewakili fungsi karena deretnya konvergen.</p>

  </details>

  <details>
  <summary><h3>C. Mengapa ketunggalan koefisien tidak dilanggar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bahwa contoh tandingan tidak bertentangan dengan ketunggalan koefisien.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketunggalan berlaku bila deret ada</li>
    <li>Syarat representasi</li>
    <li>Dua hal berbeda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketunggalan koefisien berlaku bila fungsi memang memiliki deret pangkat yang mewakilinya. Fungsi tandingan tidak memiliki representasi seperti itu di pusatnya, sehingga ketunggalan tidak berlaku di sana.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ketunggalan koefisien hanya berlaku bersyarat: jika $f(x) = \sum_{k=0}^{\infty} c_k (x-a)^k$ pada $(a-r, a+r)$, maka $c_k = \frac{f^{(k)}(a)}{k!}$ tunggal.</p>
<ol>
<li>Pisahkan dua pertanyaan: (1) apakah suatu fungsi punya representasi deret pangkat, dan (2) apakah koefisiennya tunggal jika representasi itu ada.</li>
<li>Tunjukkan bahwa fungsi tandingan gagal pada pertanyaan (1), bukan (2).</li>
<li>Simpulkan bahwa tidak ada kontradiksi dengan teorema ketunggalan.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Fungsi tandingan $e^{-1/x^2}$ tidak dapat dinyatakan sebagai deret pangkat di sekitar $0$, sehingga syarat ketunggalan koefisien tidak berlaku baginya.<br/><strong>Latihan:</strong> Jelaskan perbedaan mendasarnya dibandingkan dengan $g(x) = \frac{1}{1-x}$ di sekitar $0$.<br/><strong>Kunci:</strong> Fungsi $g(x) = \frac{1}{1-x}$ benar-benar sama dengan deret $\sum_{k=0}^{\infty} x^k$ pada $(-1, 1)$, sehingga koefisiennya $c_k = 1$ dijamin tunggal; sebaliknya, fungsi Cauchy tidak sama dengan deretnya pada selang buka mana pun di sekitar $0$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bukti ketunggalan; bukti itu dirujuk pada Buku 31 Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan mencegah kesalahpahaman teoretis. Sumber: Paul's Online Math Notes, <em>Calculus II — Taylor Series</em>, catatan keterbatasan representasi Taylor.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap ketunggalan koefisien menjamin keberadaan representasi.</p>

  </details>

  <details>
  <summary><h3>D. Istilah analitik dan batasnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bahwa fungsi tandingan tidak analitik di pusatnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Semua turunan ada</li>
    <li>Analitik menuntut lebih</li>
    <li>Kesimpulan istilah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi tandingan memiliki semua turunan di pusat, tetapi tidak analitik di sana karena deret Taylor-nya tidak mewakili fungsi pada lingkungan titik itu. Semua turunan ada tidak berarti analitik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kelas fungsi terdiferensialkan tak hingga kali ($C^\infty$) memuat secara murni kelas fungsi analitik ($C^\omega$): setiap fungsi analitik adalah $C^\infty$, tetapi tidak sebaliknya.</p>
<ol>
<li>Periksa keberadaan semua turunan $f^{(k)}$ pada selang buka di sekitar $a$.</li>
<li>Periksa apakah $R_n(x) \to 0$ pada suatu selang buka di sekitar $a$.</li>
<li>Jika ya, fungsi analitik; jika tidak, fungsi hanya $C^\infty$ namun tidak analitik di $a$.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Fungsi tandingan Cauchy termasuk kelas $C^\infty(\mathbb{R})$ karena punya turunan semua orde, tetapi tidak analitik di $x = 0$.<br/><strong>Latihan:</strong> Bandingkan sifat tersebut dengan $f(x) = e^x$ di seluruh garis real.<br/><strong>Kunci:</strong> $e^x$ tidak hanya $C^\infty(\mathbb{R})$, tetapi juga memiliki $R_n(x) \to 0$ di sekitar setiap titik $a \in \mathbb{R}$, sehingga $e^x$ bersifat analitik di seluruh $\mathbb{R}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak masuk ke definisi analitik kompleks; istilah dipakai dalam arti real.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan B serta menjadi penegasan istilah Bab 9. Sumber: MIT OpenCourseWare 18.01SC, <em>Notes: Taylor Series</em>, contoh fungsi yang tidak analitik di satu titik.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan keberadaan semua turunan dengan sifat analitik.</p>

  </details>

  <details>
  <summary><h3>E. Pelajaran untuk pemakaian aproksimasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan akibat praktis contoh tandingan pada pemakaian aproksimasi Taylor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan sisa tetap perlu</li>
    <li>Fungsi elementer aman</li>
    <li>Kewaspadaan pada fungsi khusus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Contoh tandingan menunjukkan bahwa pemeriksaan sisa tidak boleh dilewati. Untuk fungsi elementer, sisa biasanya menuju nol, tetapi untuk fungsi yang didefinisikan khusus, hal itu harus diperiksa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dalam pemakaian aproksimasi Taylor, keberadaan turunan saja tidak cukup; pengguna wajib memastikan $|R_n(x)|$ terbatasi dan menuju nol.</p>
<ol>
<li>Identifikasi apakah fungsi termasuk fungsi elementer analitik atau fungsi sepotong/non-analitik.</li>
<li>Periksa apakah $R_n(x) \to 0$ atau hitung batas galat Lagrange pada selang kerja.</li>
<li>Gunakan $T_n(x)$ hanya setelah batas galat terbukti terkendali.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Aproksimasi $e^x$ dengan $T_n(x)$ aman karena $R_n(x) \to 0$, sedangkan pada fungsi tandingan $e^{-1/x^2}$ di $x=0$, seluruh $T_n(x) = 0$ gagal menangkap pertumbuhan fungsi.<br/><strong>Latihan:</strong> Jelaskan langkah pemeriksaan wajib sebelum memakai $T_n(x)$ pada suatu fungsi baru $h(x)$ di pusat $a$.<br/><strong>Kunci:</strong> Periksa apakah $h$ analitik di sekitar $a$ (tidak ada patahan/sambungan non-analitik atau singularitas yang menghalangi) dan hitung batas atas $|R_n(x)| \le \frac{M|x-a|^{n+1}}{(n+1)!}$ untuk memastikan galat benar-benar terkendali di bawah toleransi.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menyusun daftar fungsi khusus; cukup satu contoh tandingan sebagai peringatan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 10 dan menyambung ke pemakaian deret untuk limit Bab 11. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §6.3 contoh tandingan pada representasi Taylor.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai aproksimasi Taylor pada fungsi tanpa memeriksa syarat representasinya.</p>

  </details>

  <details>
  <summary><h3>F. Fungsi tandingan yang bernilai nol di sekitar satu titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa fungsi yang nol pada suatu selang tetap memiliki deret Taylor trivial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai nol pada selang</li>
    <li>Turunan semuanya nol</li>
    <li>Deret yang lenyap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi yang bernilai nol pada seluruh selang di sekitar satu titik memiliki semua turunan nol di titik itu, sehingga deret Taylor-nya lenyap. Deret itu benar di titik pusatnya, tetapi tidak mewakili fungsi di luar titik tersebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Varian satu-sisi $f(x) = 0$ untuk $x \le 0$ dan $f(x) = e^{-1/x^2}$ untuk $x > 0$ adalah fungsi transisi mulus ($C^\infty$) yang bernilai nol di setengah garis namun positif untuk $x > 0$.</p>
<ol>
<li>Tunjukkan semua turunan sepihak kiri di $0^-$ bernilai $0$ dan turunan sepihak kanan di $0^+$ juga bernilai $0$.</li>
<li>Susun deret Maclaurin di $x = 0$ yang seluruh koefisiennya $0$.</li>
<li>Bandingkan dengan nilai $f(x) > 0$ untuk $x > 0$.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Fungsi transisi $f(x) = 0$ ($x \le 0$) dan $e^{-1/x^2}$ ($x > 0$) memiliki seluruh turunan bernilai $0$ di $x = 0$.<br/><strong>Latihan:</strong> Jelaskan mengapa deret Maclaurin fungsi ini gagal mewakili $f(0,1)$ walaupun tepat mewakili $f(x)$ untuk $x \le 0$.<br/><strong>Kunci:</strong> Deret Maclaurin-nya identik $0$, sehingga untuk $x \le 0$ kebetulan cocok ($0 = 0$), tetapi untuk $x = 0,1 > 0$ nilai fungsinya $e^{-100} > 0$, sehingga sisa $R_n(0,1) = e^{-100} \not\to 0$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menurunkan bentuk fungsi secara penuh; sifat nolnya dipakai sebagai penjelas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A sampai D dan menjadi contoh kedua fungsi tandingan. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §6.3 contoh tandingan pada representasi Taylor.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan deret Taylor selalu mewakili fungsi karena koefisiennya terdefinisi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Menghitung Limit dan Pendekatan Nilai melalui Deret Taylor</h2></summary>

<p><strong>Batas bab:</strong> Deret dipakai sampai orde yang menyingkap bentuk tak tentunya. Memotong terlalu awal menyisakan bentuk tak tentu, sedangkan memotong terlalu jauh menambah pekerjaan tanpa manfaat.</p>

<p><strong>Catatan:</strong> Bab ini memakai deret Taylor untuk menghitung limit bentuk tak tentu dan menaksir nilai, terutama ketika aturan L'Hôpital menuntut turunan berulang.</p>

  <details>
  <summary><h3>A. Prinsip memilih orde pada limit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih orde ekspansi yang menyingkap bentuk tak tentu pada limit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Orde terkecil yang muncul</li>
    <li>Penghapusan bentuk tak tentu</li>
    <li>Pemeriksaan sisa</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ekspansi dipakai sampai orde pertama yang tidak saling menghapus pada pembilang dan penyebut. Orde itu adalah orde terendah yang masih tersisa setelah penyederhanaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada limit bentuk $\lim_{x \to 0} \frac{N(x)}{D(x)}$ bertipe $\frac{0}{0}$, gantikan fungsi dengan ekspansi Taylor hingga orde pertama yang tidak habis terhapus oleh suku-suku lain.</p>
<ol>
<li>Ekspansikan setiap suku pembilang dan penyebut di sekitar titik limit ($x \to 0$).</li>
<li>Eliminasi suku-suku yang saling meniadakan hingga tersisa suku berorde terendah yang koefisiennya tak nol.</li>
<li>Faktorkan pangkat terendah dan ambil limit $x \to 0$.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> $\lim_{x \to 0} \frac{e^x - 1 - x}{x^2} = \lim_{x \to 0} \frac{\left(1 + x + \frac{x^2}{2} + \dots\right) - 1 - x}{x^2} = \lim_{x \to 0} \left(\frac{1}{2} + \frac{x}{6} + \dots\right) = \frac{1}{2}$.<br/><strong>Latihan:</strong> Hitung $\lim_{x \to 0} \frac{\sin x - x}{x^3}$ menggunakan ekspansi Maclaurin.<br/><strong>Kunci:</strong> $\sin x - x = -\frac{x^3}{6} + \frac{x^5}{120} - \dots$, sehingga $\lim_{x \to 0} \frac{-x^3/6 + x^5/120 - \dots}{x^3} = -\frac{1}{6}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai notasi sisa besar; cukup dituliskan bahwa suku berikutnya menuju nol setelah dibagi pangkat yang sesuai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan deret dasar Bab 3 dan menjadi prinsip utama bab ini. Sumber: Paul's Online Math Notes, <em>Calculus II — Applications of Series</em>, contoh limit dengan ekspansi deret.</p>
  <h4>Kesalahan umum</h4>
  <p>Memotong ekspansi pada orde yang masih saling menghapus sehingga limitnya tidak terlihat.</p>

  </details>

  <details>
  <summary><h3>B. Limit dengan penyebut berpangkat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung limit yang penyebutnya berpangkat dengan ekspansi pembilang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspansi pembilang</li>
    <li>Pembagian pangkat</li>
    <li>Hasil limit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila penyebutnya berpangkat n, pembilang diekspansikan sampai orde n. Suku-suku berorde lebih rendah saling menghapus, dan limitnya ditentukan koefisien suku berorde n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika penyebut berbentuk $x^m$, ekspansi pembilang harus dilanjutkan minimal sampai derajat $m$ agar koefisien $x^m$ muncul secara akurat.</p>
<ol>
<li>Baca derajat $m$ pada penyebut $x^m$.</li>
<li>Ekspansikan pembilang minimal hingga pangkat $x^m$ (atau lebih jika mencari dua suku awal).</li>
<li>Bagi seluruh pembilang dengan $x^m$ dan periksa suku konstannya sebagai nilai limit.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> $\lim_{x \to 0} \frac{1 - \cos x}{x^2} = \lim_{x \to 0} \frac{\frac{x^2}{2} - \frac{x^4}{24} + \dots}{x^2} = \frac{1}{2}$.<br/><strong>Latihan:</strong> Sederhanakan $\frac{1 - \cos x}{x^4}$ hingga dua suku tak nol pertama, lalu tentukan $\lim_{x \to 0} \frac{1 - \cos x - \frac{x^2}{2}}{x^4}$.<br/><strong>Kunci:</strong> $\frac{1 - \cos x}{x^4} = \frac{1}{2x^2} - \frac{1}{24} + \frac{x^2}{720} - \dots$, dan $\lim_{x \to 0} \frac{1 - \cos x - x^2/2}{x^4} = -\frac{1}{24}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut penulisan sisa; cukup ditandai suku yang dibuang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi bentuk latihan paling umum. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §11.10 pemakaian deret untuk limit.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi dengan penyebut sebelum membuang suku yang menghapus.</p>

  </details>

  <details>
  <summary><h3>C. Limit dengan selisih dua ekspansi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani limit yang memuat selisih dua fungsi yang keduanya diekspansikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspansi kedua fungsi</li>
    <li>Pengurangan suku sejenis</li>
    <li>Orde tersisa</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada limit berbentuk selisih, kedua fungsi diekspansikan pada orde yang sama lalu dikurangkan. Suku yang sama hilang sehingga orde pertama yang tersisa menentukan hasilnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selisih dua fungsi $f(x) - g(x)$ dapat menghilangkan beberapa suku orde rendah sekaligus; ekspansi harus memuat minimal satu suku tak nol setelah pengurangan.</p>
<ol>
<li>Ekspansikan $f(x)$ dan $g(x)$ secara terpisah hingga orde yang sama.</li>
<li>Kurangkan suku demi suku sesuai pangkat $x^k$ masing-masing.</li>
<li>Jika seluruh suku berorde rendah habis, tambah orde ekspansi satu tingkat lebih tinggi lalu bagi dengan penyebut.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> $\lim_{x \to 0} \frac{e^x - e^{-x} - 2x}{x^3} = \lim_{x \to 0} \frac{\left(2x + \frac{2x^3}{6} + \dots\right) - 2x}{x^3} = \frac{1}{3}$.<br/><strong>Latihan:</strong> Hitung $\lim_{x \to 0} \frac{\sin x - x + \frac{x^3}{6}}{x^5}$.<br/><strong>Kunci:</strong> Karena $\sin x = x - \frac{x^3}{6} + \frac{x^5}{120} - \dots$, maka $\sin x - x + \frac{x^3}{6} = \frac{x^5}{120} - \dots$, sehingga limitnya adalah $\frac{1}{120}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut ekspansi lebih dari lima suku; contoh dipilih agar ordenya terlihat cepat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi bentuk tersulit pada bab ini. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §6.3 limit lewat ekspansi.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurangkan dua ekspansi dengan orde berbeda sehingga selisihnya tidak seimbang.</p>

  </details>

  <details>
  <summary><h3>D. Membandingkan dengan aturan L'Hôpital</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan kapan deret lebih hemat daripada aturan L'Hôpital.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan berulang</li>
    <li>Ekspansi sekali jalan</li>
    <li>Pilihan cara</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan L'Hôpital menuntut turunan berulang yang dapat menjadi rumit, sedangkan ekspansi deret memberi hasil dalam satu langkah. Untuk fungsi dengan deret yang sudah dikenal, ekspansi biasanya lebih hemat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Metode ekspansi deret menggantikan diferensiasi berulang pada aturan L'Hôpital untuk bentuk $\frac{0}{0}$ berorde tinggi dengan membaca koefisien pangkat terendah secara langsung.</p>
<ol>
<li>Periksa apakah deret Maclaurin fungsi-fungsi pada soal sudah dikenal (misalnya $e^x, \sin x, \cos x, \tan x, \ln(1+x)$).</li>
<li>Jika ya, gunakan substitusi deret hingga derajat penyebut untuk menghindari L'Hôpital berulang.</li>
<li>Jika deret tidak tersedia dan hanya butuh 1–2 turunan sederhana, gunakan aturan L'Hôpital.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> $\lim_{x \to 0} \frac{\tan x - x}{x^3}$ langsung memberi $\frac{1}{3}$ dari $\tan x = x + \frac{x^3}{3} + \frac{2x^5}{15} + \dots$, tanpa menurunkan tiga kali.<br/><strong>Latihan:</strong> Hitung $\lim_{x \to 0} \frac{\arctan x - x}{x^3}$ memakai deret $\arctan x = x - \frac{x^3}{3} + \frac{x^5}{5} - \dots$<br/><strong>Kunci:</strong> $\frac{\arctan x - x}{x^3} = \frac{-x^3/3 + x^5/5 - \dots}{x^3} = -\frac{1}{3} + \frac{x^2}{5} - \dots$, sehingga limitnya adalah $-\frac{1}{3}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak melarang L'Hôpital; keduanya sah dan pemilihan didasarkan pada kehematan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A sampai C dan menjadi pembanding cara. Sumber: MIT OpenCourseWare 18.01SC, <em>Notes: Taylor Series</em>, contoh limit (e^x − 1)/x dan sejenisnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai L'Hôpital berulang pada bentuk yang ekspansinya sudah tersedia.</p>

  </details>

  <details>
  <summary><h3>E. Menaksir nilai fungsi dari hasil limit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai ekspansi untuk menaksir nilai fungsi di sekitar titik limit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspansi di sekitar titik</li>
    <li>Beberapa suku</li>
    <li>Perbandingan dengan nilai acuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ekspansi di sekitar titik juga memberi taksiran nilai di titik terdekat. Ketelitiannya meningkat dengan penambahan suku, dan deret yang dipakai sama dengan deret Taylor biasa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Suku-suku awal deret yang menguasai perilaku limit di sekitar $x = 0$ langsung menjadi polinomial aproksimasi $T_n(x)$ untuk $x$ kecil.</p>
<ol>
<li>Identifikasi polinomial berorde rendah $T_n(x)$ dari ekspansi limit di sekitar $x = 0$.</li>
<li>Substitusikan nilai $x$ kecil ke $T_n(x)$.</li>
<li>Bandingkan hasilnya dengan nilai acuan kalkulator/tabel untuk menilai ketelitian.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Dari $\sin x = x - \frac{x^3}{6} + \dots$, diperoleh $\sin(0,2) \approx 0,2 - \frac{0,008}{6} = 0,198667$ (acuan $0,198669$).<br/><strong>Latihan:</strong> Taksir $\tan(0,1)$ menggunakan tiga suku tak nol pertama $\tan x \approx x + \frac{x^3}{3} + \frac{2x^5}{15}$.<br/><strong>Kunci:</strong> $0,1 + \frac{0,001}{3} + \frac{2(0,00001)}{15} = 0,1 + 0,0003333 + 0,0000013 = 0,1003347$ (nilai acuan $\tan(0,1) \approx 0,1003347$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menyertakan batas galat; batas galat sudah dibahas pada Bab 7 dan Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 11 dan menyambung ke deret komposisi Bab 12. Sumber: Paul's Online Math Notes, <em>Calculus II — Applications of Series</em>, contoh limit dengan ekspansi deret.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai ekspansi yang pusatnya jauh dari titik yang ingin ditaksir.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Deret Taylor Fungsi Komposisi</h2></summary>

<p><strong>Batas bab:</strong> Substitusi hanya sah bila nilai dalam fungsi berada di daerah kekonvergenan deret asalnya. Syarat ini yang paling sering terlewat pada penghitungan komposisi.</p>

<p><strong>Catatan:</strong> Bab ini memakai substitusi ke deret yang sudah dikenal untuk memperoleh deret fungsi komposisi tanpa menghitung turunan berulang.</p>

  <details>
  <summary><h3>A. Substitusi ke deret baku</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperoleh deret fungsi komposisi dengan mensubstitusikan bentuk dalam ke deret baku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Deret baku e^u</li>
    <li>Substitusi u = g(x)</li>
    <li>Penyesuaian pangkat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila g(x) berada di daerah deret baku, deret komposisi diperoleh dengan mengganti variabel deret itu oleh g(x). Hasilnya deret dalam pangkat g(x) yang dapat disusun ulang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika $f(u) = \sum_{k=0}^{\infty} c_k u^k$ berlaku untuk $|u| < R$, maka komposisi $f(g(x)) = \sum_{k=0}^{\infty} c_k [g(x)]^k$ berlaku untuk semua $x$ dengan $$|g(x)| < R$$.</p>
<ol>
<li>Pilih deret Maclaurin baku $f(u) = \sum c_k u^k$ dengan radius $R$.</li>
<li>Substitusikan $u = g(x)$ ke setiap suku deret.</li>
<li>Sederhanakan pangkat $[g(x)]^k$ dan tulis syarat $$|g(x)| < R$$.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Dari $e^u = \sum_{k=0}^{\infty} \frac{u^k}{k!}$ ($R = \infty$), substitusi $u = x^2$ memberi $e^{x^2} = \sum_{k=0}^{\infty} \frac{x^{2k}}{k!}$ untuk semua $x \in \mathbb{R}$.<br/><strong>Latihan:</strong> Tuliskan tiga suku tak nol pertama dari deret Maclaurin $\sin(x^2)$.<br/><strong>Kunci:</strong> Dengan $u = x^2$ pada $\sin u = u - \frac{u^3}{6} + \frac{u^5}{120} - \dots$, diperoleh $\sin(x^2) = x^2 - \frac{x^6}{6} + \frac{x^{10}}{120} - \dots$ (berlaku untuk semua $x \in \mathbb{R}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas komposisi dua fungsi yang keduanya bukan fungsi dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan deret dasar Bab 3 dan menjadi cara utama bab ini. Sumber: Paul's Online Math Notes, <em>Calculus II — Taylor Series</em>, contoh komposisi seperti e^{x²} dan sin(x²).</p>
  <h4>Kesalahan umum</h4>
  <p>Mensubstitusikan g(x) tanpa memeriksa apakah nilainya di dalam daerah deret asal.</p>

  </details>

  <details>
  <summary><h3>B. Daerah berlaku setelah komposisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan daerah berlaku deret komposisi dari syarat deret asalnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat $|g(x)| < R$</li>
    <li>Ketaksamaan dalam x</li>
    <li>Penulisan selang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daerah komposisi ditentukan oleh syarat nilai g(x) berada di dalam radius deret asal. Syarat itu diselesaikan menjadi ketaksamaan dalam x.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daerah berlaku deret komposisi $f(g(x))$ diperoleh dengan menyelesaikan pertidaksamaan $$|g(x)| < R$$ terhadap $x$ lalu menguji titik batas $|g(x)| = R$.</p>
<ol>
<li>Catat radius konvergensi $R$ dari deret baku $f(u)$.</li>
<li>Selesaikan pertidaksamaan $$|g(x)| < R$$ untuk variabel $x$.</li>
<li>Uji titik batas di mana $|g(x)| = R$ (jika $R < \infty$).</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $\ln(1 + x^2)$, substitusi $u = x^2$ ke $\ln(1+u)$ ($-1 < u \le 1$) memberi $0 \le x^2 \le 1$, yaitu $-1 \le x \le 1$ (konvergen di $x = \pm 1$ karena $u = 1$).<br/><strong>Latihan:</strong> Tentukan daerah berlaku deret Maclaurin $f(x) = \frac{1}{1 + x^2}$ yang dibentuk dari $\frac{1}{1 - u}$ dengan $u = -x^2$.<br/><strong>Kunci:</strong> Syarat $$|u| < 1$$ memberi $|-x^2| < 1 \iff |x| < 1$, yaitu $-1 < x < 1$; di $x = \pm 1$, deretnya $\sum (-1)^k$ divergen sehingga selang berlakunya adalah $(-1, 1)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kasus yang syaratnya menghasilkan himpunan kosong; kasus itu dihindari.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi syarat keabsahan seluruh contoh. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §11.10 deret fungsi komposisi lewat substitusi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin daerah deret asal tanpa menerjemahkannya ke x.</p>

  </details>

  <details>
  <summary><h3>C. Komposisi menghasilkan deret berlubang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani komposisi yang hanya memunculkan pangkat kelipatan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pangkat kelipatan dua atau tiga</li>
    <li>Suku yang hilang</li>
    <li>Penulisan indeks</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Komposisi dengan g(x) = x² hanya memunculkan pangkat genap, sehingga banyak suku deret hilang. Penulisan indeksnya harus disesuaikan agar tidak menuliskan suku yang sebenarnya nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika $g(x) = c x^m$ ($m \ge 2$), komposisi $f(cx^m) = \sum_{k=0}^{\infty} a_k c^k x^{mk}$ hanya memuat pangkat kelipatan $m$, sehingga koefisien di antara kelipatan tersebut bernilai $0$.</p>
<ol>
<li>Substitusikan $u = c x^m$ ke deret baku $f(u)$.</li>
<li>Kalikan eksponen menjadi $x^{mk}$ (atau $x^{m(2k+1)}$ untuk fungsi ganjil).</li>
<li>Pertahankan indeks penjumlahan bersih sesuai kelipatan pangkatnya.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> $\cos(x^2) = 1 - \frac{x^4}{2!} + \frac{x^8}{4!} - \dots = \sum_{k=0}^{\infty} \frac{(-1)^k x^{4k}}{(2k)!}$ hanya memuat pangkat kelipatan empat.<br/><strong>Latihan:</strong> Tuliskan tiga suku tak nol pertama dari deret Maclaurin $\sin(x^3)$.<br/><strong>Kunci:</strong> $\sin(x^3) = x^3 - \frac{x^9}{6} + \frac{x^{15}}{120} - \dots$ (hanya memuat pangkat kelipatan ganjil dari $3$: $3, 9, 15, \dots$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai komposisi dengan pangkat pecahan; contoh dibatasi pangkat bulat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi bekal integrasi deret berlubang. Sumber: MIT OpenCourseWare 18.01SC, <em>Notes: Taylor Series</em>, contoh komposisi dan pengaruhnya pada daerah.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan suku yang sebenarnya nol karena pangkatnya tidak muncul.</p>

  </details>

  <details>
  <summary><h3>D. Komposisi dan turunan berulang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan hasil substitusi dengan hasil turunan berulang pada satu contoh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan komposisi</li>
    <li>Aturan rantai</li>
    <li>Kesamaan hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menghitung deret komposisi lewat turunan berulang menuntut aturan rantai berlapis, sedangkan substitusi memberi hasil yang sama dengan jauh lebih sedikit langkah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Komposisi dengan fungsi baku jauh lebih hemat daripada menghitung turunan berulang aturan rantai, dan hasilnya dijamin identik oleh ketunggalan deret Taylor.</p>
<ol>
<li>Tulis ekspansi lewat substitusi langsung $u = g(x)$.</li>
<li>Hitung $f(0), f'(0), f''(0), \dots$ dengan aturan rantai untuk beberapa suku awal sebagai verifikasi.</li>
<li>Pastikan koefisien kedua cara tepat sama.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Substitusi $u = 2x$ pada $e^u$ langsung memberi $e^{2x} = \sum_{k=0}^{\infty} \frac{2^k x^k}{k!}$, tepat sama dengan turunan ke-$k$ $\left.\frac{d^k}{dx^k}e^{2x}\right|_{x=0} = 2^k$.<br/><strong>Latihan:</strong> Bandingkan cara substitusi dan turunan berulang untuk memperoleh tiga suku tak nol pertama $\cos(2x)$.<br/><strong>Kunci:</strong> Substitusi $u = 2x$ pada $\cos u$ memberi $1 - \frac{(2x)^2}{2!} + \frac{(2x)^4}{4!} = 1 - 2x^2 + \frac{2}{3}x^4$; lewat turunan berulang di $0$: $f(0)=1, f''(0)=-4 \Rightarrow c_2 = -2$, $f^{(4)}(0)=16 \Rightarrow c_4 = \frac{16}{24} = \frac{2}{3}$, identik.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut penurunan lengkap dengan aturan rantai; cukup dua orde pertama.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi alasan praktis pemakaian substitusi. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §6.3 substitusi pada deret Taylor.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan komposisi tanpa menerapkan aturan rantai pada faktor dalamnya.</p>

  </details>

  <details>
  <summary><h3>E. Menyusun deret komposisi yang lebih rumit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun deret komposisi gabungan seperti e^{x} sin x lewat perkalian deret sederhana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Komposisi dan perkalian</li>
    <li>Pengumpulan suku</li>
    <li>Pemeriksaan daerah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Komposisi gabungan dapat memerlukan substitusi lalu perkalian deret. Setiap langkah memperhatikan daerah berlakunya sendiri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk hasil kali dua deret hingga orde $N$, kalikan polinomial $T_N(x)$ keduanya dengan metode Cauchy $\left(\sum a_j x^j\right)\left(\sum b_m x^m\right) = \sum_{k=0}^{N} \left(\sum_{j=0}^{k} a_j b_{k-j}\right) x^k$ dan buang pangkat $> N$.</p>
<ol>
<li>Ekspansikan masing-masing faktor sampai orde $N$ yang dibutuhkan.</li>
<li>Kalikan suku demi suku dan kumpulkan koefisien untuk setiap pangkat $x^k$ ($k \le N$).</li>
<li>Tentukan irisan daerah berlaku kedua faktor sebagai daerah berlaku minimalnya.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> $e^x \sin x$ hingga orde $3$: $\left(1 + x + \frac{x^2}{2} + \dots\right)\left(x - \frac{x^3}{6} + \dots\right) = x + x^2 + \left(\frac{1}{2} - \frac{1}{6}\right)x^3 + \dots = x + x^2 + \frac{x^3}{3} + \dots$<br/><strong>Latihan:</strong> Hitung ekspansi Maclaurin $\cos x \cdot \sin x$ sampai orde lima ($x^5$).<br/><strong>Kunci:</strong> $\left(1 - \frac{x^2}{2} + \frac{x^4}{24}\right)\left(x - \frac{x^3}{6} + \frac{x^5}{120}\right)$ memberi $x + \left(-\frac{1}{6}-\frac{1}{2}\right)x^3 + \left(\frac{1}{120}+\frac{1}{12}+\frac{1}{24}\right)x^5 = x - \frac{2}{3}x^3 + \frac{2}{15}x^5$ (cocok dengan $\frac{1}{2}\sin(2x)$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut orde lebih dari lima; contoh dipilih agar pengumpulannya masih ringkas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 12 dan menyambung ke latihan pengembangan Bab 13. Sumber: Paul's Online Math Notes, <em>Calculus II — Taylor Series</em>, contoh komposisi seperti e^{x²} dan sin(x²).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan deret tanpa memeriksa daerah irisan keduanya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan Pengembangan Deret Taylor</h2></summary>

<p><strong>Batas bab:</strong> Setiap jawaban menuntut tiga unsur: deretnya, pusatnya, dan daerah berlakunya. Jawaban yang hanya menuliskan beberapa suku tanpa daerah dianggap belum lengkap.</p>

<p><strong>Catatan:</strong> Bab ini menghimpun latihan pengembangan deret dengan berbagai pusat dan bentuk fungsi, disertai pemeriksaan koefisien dan daerah berlaku.</p>

  <details>
  <summary><h3>A. Latihan fungsi elementer di pusat nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengembangkan fungsi elementer di pusat nol dengan pola koefisien yang benar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola turunan</li>
    <li>Tanda berganti</li>
    <li>Penggunaan deret baku</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi elementer di pusat nol paling cepat dikembangkan lewat deret baku atau substitusi sederhana. Pola turunan dipakai untuk memeriksa hasilnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk fungsi elementer di $a = 0$, gunakan deret Maclaurin baku $e^u, \sin u, \cos u, \ln(1+u), (1+u)^r$ dengan substitusi langsung $u = g(x)$.</p>
<ol>
<li>Identifikasi fungsi dasar dan substitusinya.</li>
<li>Tuliskan $3$–$5$ suku tak nol pertama beserta bentuk umum jika diminta.</li>
<li>Verifikasi dua koefisien awal dengan mengevaluasi $f(0)$ dan $f'(0)$.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> $e^{-x} = 1 - x + \frac{x^2}{2} - \frac{x^3}{6} + \dots$ untuk semua $x \in \mathbb{R}$.<br/><strong>Latihan:</strong> Kembangkan $\cos(3x)$ di pusat $0$ sampai tiga suku tak nol pertama.<br/><strong>Kunci:</strong> $\cos(3x) = 1 - \frac{(3x)^2}{2!} + \frac{(3x)^4}{4!} - \dots = 1 - \frac{9}{2}x^2 + \frac{27}{8}x^4 - \dots$</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut penulisan rumus umum; empat suku pertama dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 3 dan Bab 12 dalam bentuk soal. Sumber: Paul's Online Math Notes, <em>Calculus II — Taylor Series</em>, himpunan latihan pengembangan deret.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menyesuaikan pangkat saat melakukan substitusi berskala.</p>

  </details>

  <details>
  <summary><h3>B. Latihan pusat bukan nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengembangkan fungsi di pusat selain nol beserta daerah berlakunya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi turunan di pusat</li>
    <li>Bentuk (x − a)^k</li>
    <li>Selang bergeser</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada pusat bukan nol, turunan dievaluasi di titik itu dan pangkatnya berbentuk (x − a). Daerah berlakunya ikut bergeser sesuai jarak ke titik singular.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ekspansi di pusat $a \neq 0$ selalu mengikuti $\sum_{k=0}^{\infty} \frac{f^{(k)}(a)}{k!}(x - a)^k$ dengan daerah konvergensi $(a - R, a + R)$.</p>
<ol>
<li>Hitung nilai $f(a), f'(a), f''(a), \dots$ di pusat $a$.</li>
<li>Bagi tiap turunan dengan $k!$ dan kalikan $(x - a)^k$.</li>
<li>Tentukan radius $R$ dari singularitas terdekat ke $a$ dan tulis selang berlakunya.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $\sqrt{x}$ di pusat $a = 4$, deretnya $2 + \frac{x-4}{4} - \frac{(x-4)^2}{64} + \dots$ berlaku untuk $0 \le x \le 8$ (karena $R = 4$ dan $r = 1/2 > 0$).<br/><strong>Latihan:</strong> Kembangkan $\ln x$ di pusat $a = 1$ sampai tiga suku tak nol pertama beserta selang berlakunya.<br/><strong>Kunci:</strong> $(x - 1) - \frac{(x - 1)^2}{2} + \frac{(x - 1)^3}{3} - \dots$, berlaku untuk $0 < x \le 2$ ($R = 1$, konvergen di $x = 2$, divergen di $x = 0$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut pemeriksaan ujung selang pada setiap latihan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 6 dalam bentuk soal. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §11.10 soal latihan pengembangan deret.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan pangkat x^k padahal pusatnya bukan nol.</p>

  </details>

  <details>
  <summary><h3>C. Latihan deret binomial dan pangkat pecahan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengembangkan fungsi berpangkat pecahan lewat deret binomial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Koefisien binomial</li>
    <li>Syarat $|x| < 1$</li>
    <li>Beberapa suku pertama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi berpangkat pecahan dikembangkan dengan deret binomial setelah ditulis dalam bentuk (1 + u)^k dengan u kecil. Daerah berlakunya mengikuti $|u| < 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah bentuk akar atau pecahan menjadi $A(1 + u)^r$ dengan $$|u| < 1$$, lalu terapkan $(1+u)^r = 1 + ru + \frac{r(r-1)}{2!}u^2 + \dots$</p>
<ol>
<li>Identifikasi pangkat rasional $r$ dan argumen $u$.</li>
<li>Hitung koefisien binomial $\binom{r}{k}$ satu per satu.</li>
<li>Tuliskan syarat $$|u| < 1$$ dan selesaikan untuk $x$.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> $\frac{1}{\sqrt{1+x}} = (1+x)^{-1/2} = 1 - \frac{1}{2}x + \frac{3}{8}x^2 - \dots$ untuk $-1 < x \le 1$.<br/><strong>Latihan:</strong> Kembangkan $\sqrt[3]{1+x} = (1+x)^{1/3}$ sampai tiga suku pertama beserta syarat $|x| < 1$.<br/><strong>Kunci:</strong> $1 + \frac{1}{3}x + \frac{(1/3)(-2/3)}{2}x^2 + \dots = 1 + \frac{1}{3}x - \frac{1}{9}x^2 + \dots$ (berlaku pada $-1 \le x \le 1$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut penurunan rumus koefisien umum; beberapa suku pertama dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 5 dalam bentuk soal. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §6.3 soal latihan deret Taylor.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai deret binomial tanpa menuliskan syarat $|u| < 1$.</p>

  </details>

  <details>
  <summary><h3>D. Latihan memeriksa hasil dengan turunan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa deret hasil pengembangan dengan membandingkan koefisien turunannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan di pusat</li>
    <li>Perbandingan koefisien</li>
    <li>Perbaikan hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap deret hasil pengembangan dapat diperiksa dengan menghitung turunan fungsi di pusat dan membandingkannya dengan koefisien yang diperoleh. Cara ini menangkap kekeliruan tanda dan faktorial.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap koefisien $c_k$ pada polinomial Taylor wajib memenuhi uji silang $c_k = \frac{f^{(k)}(a)}{k!}$ atau $f^{(k)}(a) = k!\,c_k$.</p>
<ol>
<li>Hitung turunan $f'(a), f''(a), f'''(a)$ secara langsung.</li>
<li>Kalikan masing-masing koefisien deret $c_k$ dengan $k!$.</li>
<li>Jika $k!\,c_k \neq f^{(k)}(a)$, perbaiki koefisien $c_k$ yang keliru.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada $\sqrt{1+x}$, $f''(0) = -\frac{1}{4}$ sehingga $c_2 = \frac{-1/4}{2!} = -\frac{1}{8}$ (bukan $-\frac{1}{4}$).<br/><strong>Latihan:</strong> Periksa koefisien $x^3$ pada deret $\sqrt{1+x}$ menggunakan $f'''(0) = \frac{3}{8}$.<br/><strong>Kunci:</strong> $c_3 = \frac{f'''(0)}{3!} = \frac{3/8}{6} = \frac{1}{16}$, cocok dengan koefisien $\frac{1}{16}x^3$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut pemeriksaan seluruh koefisien; dua koefisien pertama dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A sampai C dan menjadi kebiasaan baik pada latihan. Sumber: MIT OpenCourseWare 18.01SC, <em>Problem Set: Taylor Series</em>, soal pengembangan bertingkat.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa koefisien tanpa membagi turunan dengan faktorialnya.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menuliskan jawaban lengkap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan jawaban pengembangan dengan tiga unsur lengkap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Deret</li>
    <li>Pusat</li>
    <li>Daerah berlaku</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jawaban lengkap memuat deret, pusat pengembangannya, dan daerah berlakunya. Ketiga unsur itu memungkinkan pembaca lain memakai hasilnya dengan aman.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jawaban deret yang lengkap selalu memuat empat unsur: (1) bentuk deret dalam $(x-a)^k$, (2) pusat $a$, (3) selang berlaku beserta titik ujungnya, dan (4) pemeriksaan koefisien awal.</p>
<ol>
<li>Tuliskan deret beserta notasi sigma $\sum$ dan pusat $a$.</li>
<li>Nyatakan daerah berlaku dalam bentuk pertidaksamaan atau selang.</li>
<li>Periksa koefisien $k = 0$ dan $k = 1$ dengan $f(a)$ dan $f'(a)$.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> "$\ln x = \sum_{k=1}^{\infty} \frac{(-1)^{k-1}(x-1)^k}{k}$ di pusat $a = 1$, berlaku untuk $0 < x \le 2$; suku awalnya $(x-1)$ cocok dengan $\ln(1)=0$ dan $(\ln x)'|_{x=1}=1$."<br/><strong>Latihan:</strong> Tuliskan jawaban lengkap empat unsur untuk deret Maclaurin $e^{2x}$.<br/><strong>Kunci:</strong> "$e^{2x} = \sum_{k=0}^{\infty} \frac{2^k x^k}{k!}$ di pusat $a = 0$, berlaku untuk semua $x \in \mathbb{R}$; suku awalnya $1 + 2x$ cocok dengan $e^0 = 1$ dan $(e^{2x})'|_{x=0} = 2$."</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengatur urutan penulisan; kelengkapan unsurnya yang dinilai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 13 dan menyambung ke latihan galat Bab 14. Sumber: Paul's Online Math Notes, <em>Calculus II — Taylor Series</em>, himpunan latihan pengembangan deret.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan deret tanpa menyebut pusat sehingga bentuk pangkatnya tidak dapat diperiksa.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan Perhitungan dan Pembatasan Galat</h2></summary>

<p><strong>Batas bab:</strong> Setiap latihan menuntut dua hasil: nilai aproksimasi dan batas galatnya. Nilai tanpa batas galat tidak dianggap jawaban lengkap.</p>

<p><strong>Catatan:</strong> Bab ini menghimpun latihan yang memadukan perhitungan aproksimasi dengan pembatasan galat lewat sisa Lagrange.</p>

  <details>
  <summary><h3>A. Latihan menghitung nilai dan batas galat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai aproksimasi beserta batas galatnya secara lengkap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Polinomial yang dipakai</li>
    <li>Batas M</li>
    <li>Hasil dan batasnya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perhitungan lengkap memuat polinomial T_n, titik yang dihampiri, nilai hasilnya, dan batas galat dari sisa Lagrange. Keempat unsur itu saling melengkapi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kombinasikan nilai $T_n(x)$ dan batas galat $|R_n(x)| \le \frac{M |x - a|^{n+1}}{(n+1)!}$ untuk menyatakan nilai hampiran beserta jaminan akurasinya.</p>
<ol>
<li>Hitung nilai numerik $T_n(x)$ di titik sasaran.</li>
<li>Tentukan batas atas $M$ untuk $|f^{(n+1)}(t)|$ pada selang antara $a$ dan $x$.</li>
<li>Hitung batas galat $\frac{M |x - a|^{n+1}}{(n+1)!}$ dan tulis selang kepastian hasilnya.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> $\sin(0,5) \approx T_3(0,5) = 0,5 - \frac{0,125}{6} = 0,479167$ dengan batas galat ($n=3, M=1$): $\frac{(0,5)^4}{24} \approx 0,002604$ (atau dengan $T_4 = T_3$, $M=1$: $\frac{(0,5)^5}{120} \approx 0,000260$).<br/><strong>Latihan:</strong> Hitung $\cos(0,5)$ memakai $T_4(0,5)$ beserta batas galat Lagrange-nya ($M = 1$, manfaatkan fakta bahwa suku $x^5$ bernilai nol sehingga $R_4 = R_5$).<br/><strong>Kunci:</strong> $T_4(0,5) = 1 - \frac{0,25}{2} + \frac{0,0625}{24} = 0,877604$; karena koefisien $x^5$ nol, $|R_4(0,5)| = |R_5(0,5)| \le \frac{1 \cdot (0,5)^6}{6!} = \frac{0,015625}{720} \approx 0,0000217$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut batas terketat; batas aman dari M dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 7 dan Bab 8 dalam bentuk soal. Sumber: Paul's Online Math Notes, <em>Calculus II — Taylor Series</em>, himpunan latihan pembatasan galat.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai M di pusat saja sebagai batas, padahal batas harus berlaku di seluruh selang.</p>

  </details>

  <details>
  <summary><h3>B. Latihan menentukan orde dari toleransi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan orde minimum yang memenuhi toleransi tertentu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketaksamaan galat</li>
    <li>Percobaan bertahap</li>
    <li>Orde minimum</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Orde minimum ditentukan dengan menyusun ketaksamaan galat lalu mencoba nilai n secara bertahap. Orde pertama yang memenuhi toleransi adalah jawabannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Orde minimum $n$ untuk toleransi $\varepsilon$ adalah bilangan bulat tak negatif terkecil yang memenuhi $\frac{M |x - a|^{n+1}}{(n+1)!} \le \varepsilon$.</p>
<ol>
<li>Tuliskan rumus batas galat $B(n) = \frac{M |x - a|^{n+1}}{(n+1)!}$.</li>
<li>Hitung $B(n)$ secara berurutan untuk $n = 1, 2, 3, \dots$</li>
<li>Pilih $n$ pertama saat $B(n) \le \varepsilon$ (perhatikan bila suku $(n+1)$ pada deret ganjil/genap bernilai $0$).</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $e^{0,3}$ dengan $M = 1,35$ dan $\varepsilon = 10^{-4}$: $n=3 \Rightarrow \frac{1,35(0,3)^4}{24} \approx 0,000456 > 10^{-4}$; $n=4 \Rightarrow \frac{1,35(0,3)^5}{120} \approx 2,73 \cdot 10^{-5} \le 10^{-4}$, jadi perlu $n = 4$.<br/><strong>Latihan:</strong> Tentukan orde minimum $n$ untuk menghampiri $\cos(0,5)$ dengan toleransi $\varepsilon = 10^{-6}$ ($M = 1$).<br/><strong>Kunci:</strong> Dengan $T_4$, $|R_5(0,5)| \le \frac{(0,5)^6}{720} \approx 2,17 \cdot 10^{-5} > 10^{-6}$. Dengan $T_6$ (yang setara $T_7$ karena suku $x^7$ nol), $|R_7(0,5)| \le \frac{(0,5)^8}{8!} = \frac{1}{256 \cdot 40320} \approx 9,69 \cdot 10^{-8} \le 10^{-6}$. Jadi cukup polinomial derajat $n = 6$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai taksiran asimtotik; percobaan langsung dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 8 dalam bentuk soal. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §11.11 soal taksiran galat.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti pada orde yang batasnya belum dihitung.</p>

  </details>

  <details>
  <summary><h3>C. Latihan batas galat pada pusat bukan nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung batas galat pada pengembangan berpusat di titik selain nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jarak ke pusat</li>
    <li>Batas M pada selang</li>
    <li>Batas galat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada pusat bukan nol, jarak yang dipakai adalah |x − a| dan M dicari pada selang antara a dan x. Kedua penyesuaian ini penting agar batasnya sah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk pusat $a \neq 0$, jarak dalam rumus sisa adalah $|x - a|$ dan batas atas $M$ dicari pada selang tertutup antara $a$ dan $x$.</p>
<ol>
<li>Hitung jarak $d = |x - a|$ terhadap pusat $a$.</li>
<li>Evaluasi maksimum $|f^{(n+1)}(t)|$ pada selang antara $a$ dan $x$ (biasanya di salah satu titik ujung untuk fungsi monoton).</li>
<li>Hitung $\frac{M d^{n+1}}{(n+1)!}$.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $\ln(1,1)$ lewat $a = 1$ dengan $n = 3$, $d = 0,1$, $f^{(4)}(t) = -\frac{6}{t^4}$ sehingga $M = 6$ pada $[1; 1,1]$, memberi batas $\frac{6(0,1)^4}{24} = 0,000025$.<br/><strong>Latihan:</strong> Hitung batas galat Lagrange untuk $T_2(1,2)$ dari $f(x) = \sqrt{x}$ di pusat $a = 1$.<br/><strong>Kunci:</strong> $f'''(t) = \frac{3}{8} t^{-5/2}$ mencapai maksimum di $t = 1$ pada $[1; 1,2]$ dengan $M = \frac{3}{8} = 0,375$. Dengan $d = 0,2$, $|R_2(1,2)| \le \frac{0,375 \cdot (0,2)^3}{3!} = \frac{0,375 \cdot 0,008}{6} = 0,0005$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut batas terketat; batas aman sudah memenuhi tujuan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 6 dan Bab 7 dalam bentuk soal. Sumber: MIT OpenCourseWare 18.01SC, <em>Problem Set: Taylor Series</em>, soal taksiran dan batas galat.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai jarak |x| padahal pusatnya bukan nol.</p>

  </details>

  <details>
  <summary><h3>D. Latihan memilih antara dua aproksimasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan dua aproksimasi dan memilih yang lebih hemat untuk toleransi tertentu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Orde yang diperlukan</li>
    <li>Banyak suku</li>
    <li>Pilihan akhir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua aproksimasi dapat mencapai toleransi yang sama dengan orde berbeda. Aproksimasi yang memerlukan orde lebih rendah dipilih karena perhitungannya lebih ringkas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemilihan metode aproksimasi membandingkan orde minimum $n$ dan biaya komputasi antara ekspansi langsung di pusat $a$ dengan transformasi aljabar/pusat alternatif.</p>
<ol>
<li>Tentukan orde minimum $n_1$ pada metode pertama untuk toleransi $\varepsilon$.</li>
<li>Tentukan orde minimum $n_2$ pada metode kedua untuk toleransi $\varepsilon$ yang sama.</li>
<li>Pilih metode dengan jumlah operasi lebih kecil dan jarak ke pusat lebih rapat.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Menghampiri $e^{0,2}$ lewat deret Maclaurin langsung hanya butuh $n=3$ (batas $\approx 8,1\cdot 10^{-5}$), jauh lebih ringkas dibanding transformasi numerik lain.<br/><strong>Latihan:</strong> Bandingkan perhitungan $\sin(0,3)$ lewat deret Maclaurin $T_3(0,3)$ terhadap $\sin(\frac{\pi}{6} - (\frac{\pi}{6} - 0,3))$ di pusat $a = \frac{\pi}{6} \approx 0,5236$ untuk toleransi $10^{-4}$.<br/><strong>Kunci:</strong> Di pusat $0$: $d = 0,3$ dan $T_3(0,3) = 0,3 - \frac{0,027}{6} = 0,2955$ dengan $|R_3| = |R_4| \le \frac{(0,3)^5}{120} \approx 2,03 \cdot 10^{-5} \le 10^{-4}$ (hanya 2 suku!). Di pusat $\pi/6$: $d \approx 0,2236$, butuh nilai $\frac{\sqrt{3}}{2}$ dan lebih banyak suku campuran. Jadi pusat $0$ jauh lebih hemat.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas percepatan konvergensi khusus; perbandingan dibatasi pada orde minimum.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 8 dan Bab 13 dalam bentuk soal. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §6.4 soal batas galat.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih aproksimasi dengan suku awal terbesar tanpa memeriksa orde minimumnya.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menulis laporan galat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan laporan perhitungan galat yang lengkap dan dapat diperiksa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur laporan</li>
    <li>Alasan batas M</li>
    <li>Kesimpulan ketelitian</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laporan galat memuat polinomial, titik, nilai, batas M beserta alasan pemilihannya, dan batas galat akhir. Struktur ini memudahkan pemeriksaan ulang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Laporan galat terstandar memuat lima unsur berurutan: (1) polinomial $T_n(x)$, (2) nilai aproksimasi, (3) nilai $M$ dan selangnya, (4) batas galat Lagrange, dan (5) verifikasi terhadap galat sebenarnya bila ada.</p>
<ol>
<li>Tuliskan $T_n(x)$ dan hasil hitungnya di titik $x$.</li>
<li>Nyatakan $M = \max |f^{(n+1)}(t)|$ pada selang $[a, x]$ (atau $[x, a]$).</li>
<li>Hitung batas galat dan pastikan nilainya $\ge |f(x) - T_n(x)|$.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Laporan $\sin(0,5)$: $T_3(0,5) = 0,479167$; $M = 1$ pada $[0; 0,5]$; batas galat $|R_3(0,5)| \le \frac{(0,5)^4}{24} \approx 0,002604$ (memang lebih besar dari galat asli $0,000259$).<br/><strong>Latihan:</strong> Susun laporan galat lima unsur untuk $\cos(0,4)$ memakai $T_2(0,4) = 1 - \frac{x^2}{2}$ (nilai acuan $\cos(0,4) \approx 0,921061$).<br/><strong>Kunci:</strong> (1) $T_2(x) = 1 - \frac{x^2}{2}$; (2) $T_2(0,4) = 0,92$; (3) $f'''(t) = \sin t$ sehingga $M = 1$ (atau $\sin 0,4 \le 0,4$) pada $[0; 0,4]$; (4) dengan $M = 1$, $|R_2(0,4)| \le \frac{1 \cdot (0,4)^3}{6} \approx 0,01067$ (dan dengan $R_2=R_3$, batas $0,001067$); (5) galat sebenarnya $|0,921061 - 0,92| = 0,001061 < 0,001067 < 0,01067$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengatur format baku; kelengkapan unsur yang dinilai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 14 dan menyambung ke kesalahan umum Bab 15. Sumber: Paul's Online Math Notes, <em>Calculus II — Taylor Series</em>, himpunan latihan pembatasan galat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan batas galat tanpa menjelaskan asal nilai M.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Kesalahan Umum Deret Taylor dan Penulisan Galat</h2></summary>

<p><strong>Batas bab:</strong> Bab ini tidak menambah materi baru. Setiap butir dikaitkan ke bab tempat aturan yang benar dibangun agar pembaca dapat kembali ke sumbernya.</p>

<p><strong>Catatan:</strong> Bab ini menghimpun kekeliruan yang paling sering muncul pada pengembangan deret Taylor dan penulisan batas galat.</p>

  <details>
  <summary><h3>A. Faktorial yang terlewat dan salah pangkat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa pembagi faktorial dan bentuk pangkat pada deret yang ditulis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagi k!</li>
    <li>Pangkat (x − a)^k</li>
    <li>Pemeriksaan koefisien pertama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua kekeliruan tersering adalah melupakan pembagi faktorial dan menulis x^k padahal pusatnya bukan nol. Keduanya menghasilkan koefisien yang tampak wajar tetapi salah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Audit penulisan deret wajib memverifikasi kecocokan pembagi $k!$ dan pangkat $(x - a)^k$ dengan nilai $c_k = \frac{f^{(k)}(a)}{k!}$.</p>
<ol>
<li>Periksa apakah setiap suku derajat $k \ge 2$ memiliki pembagi $k!$ (atau faktorisasi yang tepat).</li>
<li>Periksa apakah pangkat variabel sesuai jenis fungsinya (ganjil untuk $\sin$, genap untuk $\cos$, penuh untuk $e^x$).</li>
<li>Uji koefisien kedua terhadap $\frac{f''(a)}{2!}$.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Penulisan $\sin x = x - x^3 + \dots$ salah karena kehilangan faktorial $3! = 6$; bentuk benarnya $x - \frac{x^3}{6} + \dots$<br/><strong>Latihan:</strong> Perbaiki penulisan keliru $\cos x = 1 - x^2 + \frac{x^4}{24} - \dots$<br/><strong>Kunci:</strong> Koefisien $x^2$ harus dibagi $2! = 2$ (karena $\cos''(0) = -1$), sehingga bentuk yang benar adalah $\cos x = 1 - \frac{x^2}{2} + \frac{x^4}{24} - \dots$</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut pemeriksaan seluruh suku; dua suku pertama sudah menangkap banyak kekeliruan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merujuk pada Bab 2 Subbab E dan menjadi peringatan pertama bab ini. Sumber: Paul's Online Math Notes, <em>Calculus II — Taylor Series</em>, bagian kesalahan lazim pada ekspansi dan galat.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa hanya suku pertama sehingga kesalahan pada suku berikutnya lolos.</p>

  </details>

  <details>
  <summary><h3>B. Batas galat yang tidak sah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa kesahihan batas M yang dipakai pada sisa Lagrange.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>M di seluruh selang</li>
    <li>Arah ketaksamaan</li>
    <li>Pemeriksaan kewajaran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas galat tidak sah bila M hanya diambil di pusat atau bila arah ketaksamaannya terbalik. Batas yang sah harus berlaku untuk setiap titik pada selang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Nilai $M$ tidak boleh hanya dievaluasi di pusat $a$; $M$ wajib menjadi batas atas $|f^{(n+1)}(t)|$ di seluruh selang antara $a$ dan $x$.</p>
<ol>
<li>Tentukan selang tertutup antara $a$ dan $x$.</li>
<li>Cari nilai maksimum $|f^{(n+1)}(t)|$ pada selang tersebut (bukan hanya $|f^{(n+1)}(a)|$).</li>
<li>Gunakan maksimum tersebut sebagai $M$ dalam rumus sisa Lagrange.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Memakai $M = e^0 = 1$ untuk $e^x$ pada $[0, 1]$ tidak sah karena $e^t$ naik hingga $e^1 \approx 2,7183$.<br/><strong>Latihan:</strong> Tentukan nilai $M$ yang sah untuk $|f^{(n+1)}(t)|$ dari $f(x) = e^x$ pada selang $[0, 1]$ agar mudah dihitung secara manual.<br/><strong>Kunci:</strong> Karena $e^t$ naik monoton pada $[0, 1]$, nilai maksimumnya adalah $e^1 < 3$, sehingga $M = 3$ (atau $M = 2,72$) adalah batas atas yang sah untuk semua $n$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut batas terketat; kesahihan yang dinilai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merujuk pada Bab 7 Subbab C dan D. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §11.11 catatan peringatan deret Taylor.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil nilai fungsi di pusat sebagai batas atas seluruh selang.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan kesetaraan tanpa memeriksa sisa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghindari penyimpulan kesetaraan yang melampaui bukti.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat sisa menuju nol</li>
    <li>Kesimpulan per selang</li>
    <li>Peringatan contoh tandingan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesetaraan fungsi dan deret Taylor menuntut sisa menuju nol. Menyimpulkannya hanya dari kesamaan koefisien mengabaikan syarat itu dan dapat salah pada fungsi khusus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Menyimpulkan $f(x) = \sum_{k=0}^{\infty} \frac{f^{(k)}(a)}{k!}(x - a)^k$ hanya dari kekonvergenan deret adalah tidak sah tanpa membuktikan $\lim_{n \to \infty} R_n(x) = 0$.</p>
<ol>
<li>Uji terlebih dahulu radius konvergensi deret pangkatnya.</li>
<li>Buktikan bahwa sisa $R_n(x) \to 0$ pada daerah yang diklaim.</li>
<li>Tuliskan kesimpulan kesetaraan hanya pada daerah di mana kedua syarat terpenuhi.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Klaim "$e^x = \sum_{k=0}^{\infty} \frac{x^k}{k!}$" baru sah setelah membuktikan $\frac{e^{|x|}|x|^{n+1}}{(n+1)!} \to 0$.<br/><strong>Latihan:</strong> Jelaskan mengapa contoh tandingan Bab 10 ($e^{-1/x^2}$) menjadi peringatan penting bagi kesalahan ini.<br/><strong>Kunci:</strong> Deret Maclaurin fungsi Cauchy ($0 + 0x + \dots$) konvergen untuk semua $x \in \mathbb{R}$, namun tidak sama dengan $e^{-1/x^2}$ di luar $0$ karena $R_n(x) = e^{-1/x^2} \not\to 0$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kasus lanjut di luar contoh tandingan Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merujuk pada Bab 9 Subbab A dan Bab 10 Subbab E. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §6.4 peringatan pada penulisan galat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan tanda sama dengan tanpa menyebut alasan sisa menuju nol.</p>

  </details>

  <details>
  <summary><h3>D. Salah menafsirkan suku pertama sisa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan suku pertama sisa dan arah galatnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku ke-(n+1)</li>
    <li>Tanda galat</li>
    <li>Pemotongan yang tepat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suku pertama sisa adalah suku berorde n+1, bukan suku ke-n yang terakhir dijumlahkan. Arah galat mengikuti tanda suku itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Suku pertama sisa setelah $T_n(x)$ adalah suku tak nol pertama dengan derajat $> n$; jika koefisien $(n+1)$ bernilai $0$, maka $T_n(x) = T_{n+1}(x)$ dan sisa dimulai dari orde $(n+2)$.</p>
<ol>
<li>Tulis ekspansi penuh beberapa suku di sekitar batas pemotongan $n$.</li>
<li>Periksa apakah koefisien pangkat $(n+1)$ bernilai nol atau tidak.</li>
<li>Ambil suku tak nol pertama setelah $T_n(x)$ sebagai penanda sisa awal dan tandanya.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $\cos x$, $T_3(x) = 1 - \frac{x^2}{2}$ memiliki koefisien $x^3$ bernilai $0$, sehingga suku pertama sisanya berorde empat, yaitu $+\frac{x^4}{24}$.<br/><strong>Latihan:</strong> Tentukan suku tak nol pertama pada sisa setelah $T_2(x)$ untuk $f(x) = \sin x$ di pusat $0$.<br/><strong>Kunci:</strong> Karena $T_2(x) = x$ (koefisien $x^2$ bernilai $0$), suku tak nol pertama pada sisanya adalah $-\frac{x^3}{6}$ (berorde tiga dan bertanda negatif untuk $x > 0$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut penyelidikan suku berkoefisien nol; cukup diperiksa orde berikutnya yang tidak nol.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merujuk pada Bab 7 Subbab B dan Bab 8 Subbab D. Sumber: MIT OpenCourseWare 18.01SC, <em>Notes: Taylor Series</em>, catatan kekeliruan mahasiswa.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil suku terakhir yang dijumlahkan sebagai batas galat.</p>

  </details>

  <details>
  <summary><h3>E. Kekeliruan pada pemilihan pusat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai pemilihan pusat dan akibatnya pada banyaknya suku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jarak ke pusat</li>
    <li>Jumlah suku</li>
    <li>Perbaikan pilihan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pusat yang jauh dari sasaran menuntut banyak suku untuk mencapai toleransi. Pemilihan pusat yang dekat biasanya menurunkan orde yang diperlukan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemakaian pusat $a$ yang terlalu jauh dari sasaran $x$ atau dekat batas radius konvergensi memperbesar rasio $\frac{|x-a|}{R}$ dan memperlambat konvergensi secara drastis.</p>
<ol>
<li>Hitung jarak $|x - a|$ dan bandingkan dengan radius konvergensi $R$.</li>
<li>Jika $|x - a|$ mendekati $R$ atau $> 0,5 R$, cari pusat baru $a'$ yang lebih dekat ke $x$.</li>
<li>Bandingkan kebutuhan orde $n$ di kedua pusat.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Menghampiri $\ln(1,5)$ di pusat $a = 1$ ($|x-1| = 0,5$) jauh lebih hemat daripada $\ln(1+x)$ di pusat $0$ dengan $x = 0,5$... tunggu: $\ln(1+x)$ di pusat $0$ untuk $x=0,5$ sama dengan $\ln(x)$ di pusat $1$; sebaliknya menghampiri $\ln(1,9)$ di pusat $1$ ($d=0,9$) jauh lebih lambat dibanding pusat $2$ ($d=0,1$).<br/><strong>Latihan:</strong> Bandingkan laju konvergensi $\ln(1,9)$ jika dihitung memakai deret $\ln x$ di pusat $a = 1$ dibandingkan dengan $\ln x = \ln 2 + \ln\left(1 + \frac{x-2}{2}\right)$ di pusat $a = 2$.<br/><strong>Kunci:</strong> Di pusat $a = 1$, rasionya $d/R = 0,9/1 = 0,9$ sehingga suku ke-$k$ mengecil lambat ($0,9^k/k$, butuh $\sim 50$ suku untuk $10^{-4}$). Di pusat $a = 2$, rasionya $0,1/2 = 0,05$, sehingga $(0,05)^3/3 \approx 4,2\cdot 10^{-5}$ (cukup $3$ suku untuk $10^{-4}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan pusat yang dioptimalkan secara numerik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merujuk pada Bab 1 Subbab D dan Bab 8 Subbab C. Sumber: Paul's Online Math Notes, <em>Calculus II — Taylor Series</em>, bagian kesalahan lazim pada ekspansi dan galat.</p>
  <h4>Kesalahan umum</h4>
  <p>Mempertahankan pusat nol untuk sasaran yang jauh lalu menambah orde berkali-kali.</p>

  </details>

  <details>
  <summary><h3>F. Kekeliruan pada batas daerah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa batas daerah pengembangan sebelum memakai hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Radius dari singularitas</li>
    <li>Selang bergeser</li>
    <li>Pemeriksaan titik ujung</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas daerah ditentukan oleh jarak ke singularitas dan bergeser bersama pusat. Memakai hasil di luar batas itu menghasilkan nilai yang menyimpang tanpa peringatan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Nilai di luar selang konvergensi $(a - R, a + R)$ tidak dapat disubstitusikan ke deret Taylor meskipun fungsi aslinya terdefinisi di titik tersebut.</p>
<ol>
<li>Tentukan singularitas terdekat dari pusat $a$ untuk memperoleh $R$.</li>
<li>Tuliskan selang berlaku $(a-R, a+R)$ beserta status titik ujungnya.</li>
<li>Tolak setiap substitusi titik $x$ di luar selang berlaku tersebut.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Deret Maclaurin $\ln(1+x)$ hanya berlaku pada $(-1, 1]$; pemakaian di $x = -1,5$ atau $x = 2$ divergen dan tidak sah.<br/><strong>Latihan:</strong> Periksa keabsahan pemakaian deret Maclaurin $\ln(1+x) = \sum_{k=1}^{\infty} \frac{(-1)^{k-1} x^k}{k}$ di titik $x = 1$ dan $x = 1,5$.<br/><strong>Kunci:</strong> Di $x = 1$, deretnya sah dan konvergen bersyarat ke $\ln 2$ (termasuk batas kanan $-1 < x \le 1$). Di $x = 1,5$, $|1,5| > R = 1$, sehingga deretnya divergen dan tidak sah digunakan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi dengan beberapa singularitas sekaligus.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 15 dan menyambung ke peta keputusan Bab 16. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §11.11 catatan peringatan deret Taylor.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai deret di luar selang berlakunya lalu menyebut hasilnya sebagai nilai fungsi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Peta Keputusan: Aproksimasi Linear, Pangkat, atau Taylor</h2></summary>

<p><strong>Batas bab:</strong> Peta ini bersifat praktis dan tidak menambah teorema. Setiap cabang merujuk pada bab tempat bentuk itu dibangun.</p>

<p><strong>Catatan:</strong> Bab ini menyusun peta pemilihan bentuk aproksimasi: linear untuk perkiraan cepat, deret pangkat baku untuk fungsi yang sudah dikenal, dan Taylor untuk pusat sembarang.</p>

  <details>
  <summary><h3>A. Kapan aproksimasi linear cukup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih aproksimasi linear untuk perkiraan cepat dengan toleransi longgar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Toleransi longgar</li>
    <li>Titik sangat dekat pusat</li>
    <li>Biaya hitung rendah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aproksimasi linear cukup bila titik sangat dekat pusat dan toleransi yang diminta longgar. Untuk tuntutan yang lebih ketat, orde harus dinaikkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aproksimasi linear $T_1(x)$ memadai jika batas galat kuadratiknya $\frac{M_2 |x - a|^2}{2} \le \varepsilon$, di mana $M_2 = \max |f''(t)|$.</p>
<ol>
<li>Hitung jarak $|x - a|$ dan batas turunan kedua $M_2$.</li>
<li>Evaluasi batas galat $T_1$: $\frac{M_2 |x - a|^2}{2}$.</li>
<li>Jika nilainya $\le \varepsilon$, cukup pakai $T_1(x)$; jika lebih besar, naikkan orde.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $\sqrt{1,01}$ di pusat $0$ ($x = 0,01$), $T_1(0,01) = 1,005$ memiliki galat aktual $0,0000124$ ($M_2 = \frac{1}{4}$ memberi batas $\frac{0,25(0,01)^2}{2} = 1,25 \cdot 10^{-5}$).<br/><strong>Latihan:</strong> Periksa apakah aproksimasi linear $T_1(0,01)$ untuk $\sqrt{1,01}$ sudah memenuhi toleransi $\varepsilon = 10^{-5}$.<br/><strong>Kunci:</strong> Karena galat sebenarnya $1,24 \cdot 10^{-5} > 10^{-5}$ (dan batas Lagrange-nya $1,25 \cdot 10^{-5} > 10^{-5}$), $T_1$ belum cukup untuk toleransi $10^{-5}$; perlu dinaikkan minimal ke $T_2(0,01)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut perhitungan galat linear secara khusus; perbandingan dengan nilai acuan dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan gagasan aproksimasi Bab 1 dan menjadi cabang pertama peta. Sumber: Paul's Online Math Notes, <em>Calculus II — Applications of Series</em>, urutan pemilihan aproksimasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai aproksimasi linear untuk titik yang jauh dari pusat.</p>

  </details>

  <details>
  <summary><h3>B. Kapan deret baku dipakai</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih deret baku untuk fungsi yang sudah memiliki pengembangan terkenal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi elementer</li>
    <li>Pusat nol</li>
    <li>Suku sudah tersedia</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk fungsi elementer di pusat nol, deret baku lebih cepat dipakai daripada menurunkan ulang. Substitusi sederhana dapat memperluas pemakaiannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Deret baku dipilih ketika fungsi merupakan bentuk dasar atau komposisi $f(g(x))$ dengan $g(x)$ sederhana dan memenuhi $$|g(x)| < R$$.</p>
<ol>
<li>Cocokkan struktur fungsi dengan daftar deret baku ($e^u, \sin u, \cos u, \ln(1+u), (1+u)^r, \frac{1}{1-u}$).</li>
<li>Tentukan substitusi $u = g(x)$ dan syarat $$|g(x)| < R$$.</li>
<li>Substitusikan langsung tanpa menghitung ulang turunan dari awal.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> $e^{-x^2}$ langsung memakai deret baku $e^u$ dengan $u = -x^2$ yang berlaku untuk semua $x \in \mathbb{R}$.<br/><strong>Latihan:</strong> Pilih deret baku yang tepat dan tuliskan tiga suku tak nol pertama untuk $f(x) = \cos(2x)$.<br/><strong>Kunci:</strong> Gunakan deret baku $\cos u = 1 - \frac{u^2}{2!} + \frac{u^4}{4!} - \dots$ dengan substitusi $u = 2x$, menghasilkan $\cos(2x) = 1 - 2x^2 + \frac{2}{3}x^4 - \dots$ untuk semua $x \in \mathbb{R}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai deret baku yang tidak dibahas pada bab sebelumnya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan merangkum Bab 3 sampai Bab 5. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §11.10–11.11 pemilihan bentuk aproksimasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan ulang fungsi elementer padahal deret bakunya sudah tersedia.</p>

  </details>

  <details>
  <summary><h3>C. Kapan Taylor pada pusat sembarang diperlukan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali situasi yang menuntut pengembangan pada pusat selain nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sasaran jauh dari nol</li>
    <li>Fungsi rasional berpusat a</li>
    <li>Tuntutan ketelitian tinggi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengembangan pada pusat sembarang diperlukan bila sasaran jauh dari nol atau bila fungsinya memiliki singularitas dekat sasaran. Pusat dipilih dekat sasaran agar orde tetap rendah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Taylor di pusat $a \neq 0$ diperlukan saat $x$ berada di luar daerah konvergensi pusat $0$ atau jarak $|x - 0|$ terlalu besar sehingga konvergensi di $0$ lambat.</p>
<ol>
<li>Evaluasi jarak $|x - 0|$ dan periksa apakah $x$ berada di dalam daerah konvergensi Maclaurin.</li>
<li>Pilih pusat $a$ dekat $x$ yang nilai fungsi dan turunannya eksak.</li>
<li>Bangun $T_n(x)$ dalam pangkat $(x - a)^k$.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Menghampiri $\ln(2,2)$ tidak bisa memakai deret Maclaurin $\ln(1+x)$ (karena $x=1,2 > 1$), sehingga harus memakai pusat $a = 2$ atau $a = e$.<br/><strong>Latihan:</strong> Pilih pusat $a$ terbaik untuk menghampiri $\sqrt{4,2}$ dan tuliskan dua suku pertama deret Taylor-nya.<br/><strong>Kunci:</strong> Pilih pusat $a = 4$ (karena $4$ kuadrat sempurna terdekat dari $4,2$); $T_1(x) = 2 + \frac{x - 4}{4}$ dan $T_2(x) = 2 + \frac{x - 4}{4} - \frac{(x - 4)^2}{64}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan pusat secara optimasi numerik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan merangkum Bab 6. Sumber: MIT OpenCourseWare 18.01SC, <em>Notes: Taylor Series</em>, contoh pemilihan bentuk aproksimasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa pusat nol untuk sasaran yang jauh sehingga orde melonjak.</p>

  </details>

  <details>
  <summary><h3>D. Kapan pendekatan numerik lain lebih tepat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kasus yang lebih baik diselesaikan dengan metode numerik lain.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi tanpa deret mudah</li>
    <li>Tuntutan galat mesin</li>
    <li>Peralihan ke Buku 33</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila fungsi tidak memiliki deret yang mudah atau tuntutan ketelitiannya mendekati batas mesin, metode numerik khusus lebih tepat. Pembahasannya ada pada Buku 33.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ketika masalah menuntut pencarian akar $f(x) = 0$ tanpa solusi tertutup atau evaluasi jauh dari pusat analitik tanpa deret sederhana, alihkan ke metode numerik (Buku 33).</p>
<ol>
<li>Periksa apakah target berupa evaluasi fungsi di sekitar titik analitik atau pencarian akar/solusi persamaan implisit.</li>
<li>Jika mencari akar persamaan transendental, cek apakah polinomial Taylor rendah cukup sebagai tebakan awal, lalu lanjutkan dengan metode bagi-dua atau Newton-Raphson.</li>
<li>Catat batas domain saat beralih dari deret Taylor ke metode numerik.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Menyelesaikan persamaan $x = \cos x$ tidak memiliki solusi aljabar tertutup dan paling tepat diselesaikan dengan metode numerik iteratif (akar sekitar $x \approx 0,739085$).<br/><strong>Latihan:</strong> Tentukan pendekatan awal akar $x = \cos x$ memakai $T_2(x) = 1 - \frac{x^2}{2}$, lalu jelaskan mengapa tahap lanjutannya memerlukan metode numerik Buku 33.<br/><strong>Kunci:</strong> Persamaan hampiran $x = 1 - \frac{x^2}{2} \iff x^2 + 2x - 2 = 0$ memberi akar positif $x = \sqrt{3} - 1 \approx 0,7321$. Untuk mencapai ketelitian tinggi tanpa menaikkan derajat polinomial terus-menerus, iterasi numerik seperti Newton-Raphson pada $g(x) = x - \cos x$ jauh lebih cepat dan efisien.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas algoritme numerik; hanya arah peralihan yang ditunjukkan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A sampai C dan menjadi batas buku ini. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §6.4 ringkasan pemilihan aproksimasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan ekspansi Taylor pada masalah yang bukan masalah aproksimasi fungsi.</p>

  </details>

  <details>
  <summary><h3>E. Menyusun peta pemilihan sendiri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun catatan pemilihan aproksimasi yang dapat dipakai ulang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Catatan bentuk dan syarat</li>
    <li>Alasan pemilihan</li>
    <li>Pembaruan catatan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Catatan pemilihan memuat bentuk aproksimasi, syarat pemakaiannya, dan alasan pemilihannya. Catatan diperbarui setiap kali menemukan bentuk baru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Peta keputusan pemilihan metode memetakan pola masalah ke pasangan $(a, \text{metode})$ berdasarkan jarak $|x-a|$, ketersediaan deret baku, dan toleransi $\varepsilon$.</p>
<ol>
<li>Buat tabel berisi kolom: Bentuk Masalah, Syarat Kunci, Metode Terpilih, dan Alasan.</li>
<li>Isi aturan dasar (titik sangat dekat, deret baku tersedia, pusat jauh, pencarian akar).</li>
<li>Tambahkan kasus baru setiap kali menemukan pola soal berbeda.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Baris peta: "Sasaran jauh dari $0$ (misal $\sqrt{4,2}$) $\rightarrow$ syarat: ada pusat $a=4$ dekat sasaran $\rightarrow$ Taylor di pusat $a=4$."<br/><strong>Latihan:</strong> Tambahkan tiga baris peta keputusan untuk kasus: (1) $\sqrt{1,004}$, (2) $\int_0^{0,5} e^{-x^2}\,dx$, dan (3) $\lim_{x\to 0}\frac{e^x-1-x}{x^2}$.<br/><strong>Kunci:</strong> (1) Dekat pusat &amp; $\varepsilon$ longgar $\rightarrow$ Aproksimasi linear $T_1$; (2) Integran tanpa antiturunan elementer $\rightarrow$ Substitusi deret baku + integrasi suku demi suku; (3) Limit $0/0$ fungsi dasar $\rightarrow$ Ekspansi Maclaurin hingga orde penyebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengatur format catatan; kelengkapan isinya yang menjadi acuan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 16 dan menyambung ke tinjauan terpadu Bab 17. Sumber: Paul's Online Math Notes, <em>Calculus II — Applications of Series</em>, urutan pemilihan aproksimasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencatat bentuk tanpa mencatat syaratnya sehingga catatan menyesatkan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Tinjauan Terpadu Deret Taylor</h2></summary>

<p><strong>Batas bab:</strong> Bab ini bersifat tinjauan dan tidak menambah teorema. Rujukan tiap butir diarahkan ke bab asalnya agar dapat ditelusuri kembali.</p>

<p><strong>Catatan:</strong> Bab ini menyusun seluruh isi Buku 32 menjadi satu peta: koefisien, daerah berlaku, batas galat, dan syarat kesetaraan.</p>

  <details>
  <summary><h3>A. Peta koefisien dan pusat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan pusat pengembangan dengan bentuk koefisien dan pangkatnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pusat a</li>
    <li>Koefisien dari turunan</li>
    <li>Pangkat (x − a)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien ditentukan oleh turunan di pusat, sedangkan pangkat ditentukan oleh pusatnya. Kedua unsur ini harus selalu ditulis bersama agar deretnya sah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Peta koefisien merangkum pasangan $\left(a, c_k = \frac{f^{(k)}(a)}{k!}, (x-a)^k\right)$ agar bentuk pangkat dan titik evaluasi selalu konsisten.</p>
<ol>
<li>Catat pusat $a$ pada kolom pertama.</li>
<li>Tuliskan rumus umum turunan $f^{(k)}(a)$ dan koefisien $c_k = \frac{f^{(k)}(a)}{k!}$.</li>
<li>Pastikan bentuk pangkatnya tertulis $(x - a)^k$.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $\ln x$ di pusat $a = 1$: $c_k = \frac{(-1)^{k-1}}{k}$ ($k \ge 1$) dengan pangkat $(x-1)^k$.<br/><strong>Latihan:</strong> Susun peta koefisien (untuk $k = 0, 1, 2, 3$) bagi $f(x) = \sqrt{x}$ di pusat $a = 4$.<br/><strong>Kunci:</strong> $a = 4$, pangkat $(x-4)^k$; $c_0 = 2$, $c_1 = \frac{1}{4}$, $c_2 = -\frac{1}{64}$, $c_3 = \frac{1}{512}$ (sehingga $T_3(x) = 2 + \frac{x-4}{4} - \frac{(x-4)^2}{64} + \frac{(x-4)^3}{512}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengulang contoh perhitungan; peta kaitannya yang ditampilkan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 2 dan Bab 6 dalam bentuk peta. Sumber: Paul's Online Math Notes, <em>Calculus II — Taylor Series</em>, ringkasan rumus dan batas galat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan koefisien yang benar dengan pangkat yang salah pusatnya.</p>

  </details>

  <details>
  <summary><h3>B. Peta deret dasar dan turunannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan deret dasar dengan operasi yang menghasilkannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>e^x dan turunannya</li>
    <li>sin dan cos</li>
    <li>Logaritma dan binomial</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret dasar saling terhubung lewat turunan dan integrasi: sinus dan kosinus saling bertukar, logaritma diperoleh dari integrasi geometri, dan binomial mencakup akar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Peta relasi deret dasar menghubungkan fungsi melalui operasi diferensiasi $\frac{d}{dx}$ dan integrasi $\int_0^x (\cdot)\,dt$ suku demi suku.</p>
<ol>
<li>Daftar deret dasar: $\frac{1}{1-x}, \frac{1}{1+x}, \ln(1+x), \arctan x, e^x, \sin x, \cos x$.</li>
<li>Hubungkan pasangan yang terbentuk oleh turunan atau integral (misal $\frac{1}{1+t} \xrightarrow{\int} \ln(1+x)$).</li>
<li>Verifikasi kekekalan radius konvergensi $R$ di bawah operasi tersebut.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Diferensiasi deret $\sin x$ menghasilkan deret $\cos x$, sedangkan diferensiasi $\cos x$ menghasilkan $-\sin x$.<br/><strong>Latihan:</strong> Tandai hubungan turunan/integral untuk $e^x$ serta antara $\frac{1}{1+x^2}$ dan $\arctan x$.<br/><strong>Kunci:</strong> $e^x$ invarian terhadap turunan ($\frac{d}{dx}e^x = e^x$); sementara $\arctan x = \int_0^x \frac{dt}{1+t^2}$ menghubungkan $\sum_{k=0}^\infty (-1)^k t^{2k}$ menjadi $\sum_{k=0}^\infty (-1)^k \frac{x^{2k+1}}{2k+1}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menambah deret fungsi khusus di luar yang dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 3 sampai Bab 5 dalam bentuk peta. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §11.10–11.11 ringkasan deret Taylor.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan deret dasar tanpa memeriksa kesesuaian daerah berlakunya.</p>

  </details>

  <details>
  <summary><h3>C. Peta daerah berlaku</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan daerah berlaku setiap deret dari bentuk fungsinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Radius dari singularitas</li>
    <li>Batas logaritma</li>
    <li>Batas binomial</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daerah berlaku bergantung pada titik singular fungsi dan bergeser bersama pusatnya. Deret eksponen dan trigonometri berlaku di seluruh garis real, sedangkan logaritma dan binomial beradius satu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Peta daerah berlaku mengelompokkan fungsi menurut radius konvergensi ($R = \infty$ vs. $R < \infty$) dan perilaku titik ujungnya.</p>
<ol>
<li>Pisahkan fungsi seluruh ($e^x, \sin x, \cos x$) dengan $R = \infty$.</li>
<li>Untuk fungsi beradius hingga ($\ln(1+x), (1+x)^r, \frac{1}{1-x}$), catat singularitas penentu $R$.</li>
<li>Catat status inklusi titik ujung kiri dan kanan pada selang konvergensi.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> $\ln(1+x)$ memiliki $R=1$ dan berlaku pada $(-1, 1]$ (terbuka di $-1$, tertutup di $1$).<br/><strong>Latihan:</strong> Tentukan daerah berlaku lengkap untuk deret binomial $(1+x)^{1/2}$ di pusat $0$.<br/><strong>Kunci:</strong> Singularitas di $x = -1$ memberi $R = 1$; karena pangkat $r = \frac{1}{2} > 0$, deret konvergen di kedua titik ujung $x = -1$ dan $x = 1$, sehingga daerah berlakunya adalah selang tertutup $[-1, 1]$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memeriksa ujung setiap selang; contoh dipilih agar batasnya jelas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 4 Subbab B dan Bab 5 Subbab D. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §6.4 ikhtisar deret Taylor.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin daerah deret berpusat nol pada pengembangan berpusat lain.</p>

  </details>

  <details>
  <summary><h3>D. Peta batas galat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih bentuk batas galat yang sesuai dengan jenis deret.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sisa Lagrange</li>
    <li>Batas deret berganti</li>
    <li>Batas geometri</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sisa Lagrange berlaku umum tetapi menuntut batas turunan M. Untuk deret berganti tanda dan geometri, batas yang lebih sederhana sudah tersedia.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Peta batas galat memilih alat estimasi terketat yang paling sederhana: uji deret berganti tanda jika memenuhi syarat Leibniz, atau batas Lagrange $\frac{M|x-a|^{n+1}}{(n+1)!}$ untuk kasus umum.</p>
<ol>
<li>Periksa apakah suku deret pada titik $x$ berganti tanda, mengecil monoton, dan menuju $0$.</li>
<li>Jika ya, batas galat cukup diambil dari nilai mutlak suku pertama yang dibuang.</li>
<li>Jika tidak berganti tanda (atau untuk jaminan umum), gunakan batas sisa Lagrange.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $\cos(0,5) = 1 - \frac{0,25}{2} + \frac{0,0625}{24} - \dots$, karena deret berganti tanda dan suku mengecil menuju nol, batas galat $T_4(0,5)$ langsung sebesar $\frac{(0,5)^6}{720} \approx 2,17 \cdot 10^{-5}$.<br/><strong>Latihan:</strong> Pilih metode batas galat yang paling efisien untuk $e^{-0,5}$ dan hitung batasnya bila dipotong di $T_3(0,5)$ ($4$ suku).<br/><strong>Kunci:</strong> Untuk $x = -0,5$, $e^{-0,5} = 1 - 0,5 + \frac{0,25}{2} - \frac{0,125}{6} + \frac{0,0625}{24} - \dots$ adalah deret berganti tanda dengan suku mengecil monoton ke $0$. Batas galat $T_3$ langsung sebesar suku berikutnya: $\frac{(0,5)^4}{24} \approx 0,002604$ (lebih ketat daripada Lagrange $M=1$ yang nilainya sama, dan lebih ketat daripada jika memakai $M > 1$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membandingkan ketatnya batas; pemilihan bentuk yang sesuai menjadi fokus.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 7, Bab 8, dan Buku 30 Bab 13. Sumber: MIT OpenCourseWare 18.01SC, <em>Notes: Taylor Series</em>, ikhtisar sifat utama.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai sisa Lagrange pada deret berganti tanda padahal batasnya sudah tersedia lebih sederhana.</p>

  </details>

  <details>
  <summary><h3>E. Ujian mandiri atas deret Taylor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menimbang penguasaannya lewat empat pertanyaan baku pada satu fungsi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pertanyaan koefisien</li>
    <li>Pertanyaan daerah</li>
    <li>Pertanyaan galat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penguasaan deret Taylor terbaca dari empat jawaban: koefisiennya, deretnya, daerah berlakunya, dan batas galat aproksimasinya. Keempat jawaban itu saling melengkapi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ujian mandiri menuntut empat jawaban terintegrasi untuk satu fungsi: (1) ekspansi $T_n$ atau deret takhingga, (2) pusat $a$, (3) selang berlaku beserta alasan, dan (4) rumus batas galat $R_n$.</p>
<ol>
<li>Pilih fungsi uji dan pusatnya.</li>
<li>Jawab keempat butir secara berurutan tanpa melewatkan satu pun.</li>
<li>Audit alasan konvergensi sisa dan validitas $M$ pada batas galat.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $f(x) = \cos x$ di $a=0$: $T_4(x) = 1 - \frac{x^2}{2} + \frac{x^4}{24}$, berlaku untuk semua $x \in \mathbb{R}$ karena $|R_n(x)| \le \frac{|x|^{n+1}}{(n+1)!} \to 0$, dengan batas galat $T_4$ sebesar $\frac{|x|^6}{720}$.<br/><strong>Latihan:</strong> Lakukan ujian mandiri empat butir untuk $f(x) = \ln(1+x)$ di pusat $a = 0$ sampai orde $n = 3$.<br/><strong>Kunci:</strong> (1) $T_3(x) = x - \frac{x^2}{2} + \frac{x^3}{3}$; (2) pusat $a = 0$; (3) berlaku pada $-1 < x \le 1$ ($R=1$, konvergen di $1$ sebagai deret harmonik berganti tanda, divergen di $-1$); (4) untuk $0 \le x \le 1$ (deret berganti tanda), $|R_3(x)| \le \frac{x^4}{4}$ (atau dengan Lagrange pada $[0, x]$ memakai $M = 6$: $\frac{6x^4}{24} = \frac{x^4}{4}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memberi kunci jawaban; penilaian lewat kelengkapan alasan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 17 dan menyambung ke aplikasi numerik Bab 18. Sumber: Paul's Online Math Notes, <em>Calculus II — Taylor Series</em>, ringkasan rumus dan batas galat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjawab deret dengan benar tetapi tidak dapat menyebut batas galatnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Aplikasi: Menghitung Nilai Numerik dari Deret Taylor</h2></summary>

<p><strong>Batas bab:</strong> Setiap perhitungan dituntut menyertakan jaminan ketelitian. Nilai tanpa jaminan dianggap belum menjawab pertanyaan ketelitian.</p>

<p><strong>Catatan:</strong> Bab ini memakai deret Taylor untuk menghitung nilai fungsi sampai ketelitian yang dijamin, lengkap dengan pemilihan pusat dan orde.</p>

  <details>
  <summary><h3>A. Menghitung nilai dengan pusat nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai fungsi di dekat nol dengan deret pusat nol dan jaminan ketelitian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pusat nol</li>
    <li>Orde minimum</li>
    <li>Batas galat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sasaran dekat nol, deret pusat nol sudah memadai. Orde minimum ditentukan dari toleransi, dan batas galat dihitung dengan sisa Lagrange.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menghitung nilai numerik di sekitar $a = 0$ dengan toleransi $\varepsilon$, tentukan $n$ terkecil dari $\frac{M|x|^{n+1}}{(n+1)!} \le \varepsilon$ lalu evaluasi $T_n(x)$.</p>
<ol>
<li>Tetapkan toleransi $\varepsilon$ dan titik $x$.</li>
<li>Cari $n$ terkecil yang memenuhi $\frac{M|x|^{n+1}}{(n+1)!} \le \varepsilon$.</li>
<li>Hitung $T_n(x)$ dengan ketelitian digit melebihi $\varepsilon$.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> $e^{0,1} \approx T_3(0,1) = 1 + 0,1 + 0,005 + 0,000167 = 1,105167$ dengan batas galat ($M = 1,11$): $\frac{1,11(0,1)^4}{24} \approx 4,63 \cdot 10^{-6}$.<br/><strong>Latihan:</strong> Hitung $\sin(0,2)$ dengan jaminan galat $\le 10^{-4}$ memakai $T_n(0,2)$ ($M = 1$).<br/><strong>Kunci:</strong> Untuk $T_3(x) = x - \frac{x^3}{6}$, karena suku $x^4$ nol, $|R_3(0,2)| = |R_4(0,2)| \le \frac{(0,2)^5}{120} = \frac{0,00032}{120} \approx 2,67 \cdot 10^{-6} \le 10^{-4}$. Nilainya $T_3(0,2) = 0,2 - \frac{0,008}{6} = 0,198667$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut batas terketat; batas aman dari M dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan aplikasi nilai Bab 11 dan menjadi langkah pertama bab ini. Sumber: Paul's Online Math Notes, <em>Calculus II — Applications of Series</em>, contoh perhitungan nilai dengan jaminan ketelitian.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung nilai tanpa memeriksa orde yang diperlukan.</p>

  </details>

  <details>
  <summary><h3>B. Memindahkan pusat untuk sasaran jauh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih pusat yang lebih dekat agar orde yang diperlukan turun.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pusat dekat sasaran</li>
    <li>Penurunan orde</li>
    <li>Perbandingan banyak suku</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sasaran yang jauh dari nol menuntut orde tinggi bila pusatnya nol. Memindahkan pusat ke titik yang dekat dengan sasaran menurunkan orde secara nyata.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat $|x|$ besar atau di luar radius Maclaurin, pindahkan pusat ke $a$ terdekat dari $x$ sehingga $|x - a|$ kecil dan orde $n$ turun drastis.</p>
<ol>
<li>Periksa konvergensi atau orde yang dibutuhkan bila memakai pusat $0$.</li>
<li>Pilih pusat $a$ terdekat yang nilai $f^{(k)}(a)$ eksak.</li>
<li>Hitung orde minimum pada pusat $a$ untuk membandingkan penghematan suku.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> $\ln(1,8)$ di pusat $a = 2$ ($|x-2|=0,2, R=2$) konvergen sangat cepat dibanding $\ln(1+0,8)$ ($d=0,8, R=1$).<br/><strong>Latihan:</strong> Bandingkan perhitungan $\sqrt{4,5}$ menggunakan pusat $a = 4$ (deret Taylor $\sqrt{x}$) versus pusat $a = 1$ (deret $\sqrt{1+u}$ pada $u = 3,5$).<br/><strong>Kunci:</strong> Pusat $a = 1$ tidak sah karena $u = 3,5 > R = 1$ (deret $(1+u)^{1/2}$ divergen). Pusat $a = 4$ sah karena $\sqrt{4,5} = 2\left(1 + \frac{0,5}{4}\right)^{1/2} = 2(1 + 0,125)^{1/2}$ dengan $|0,125| < 1$; cukup 3 suku ($T_2$) untuk mendapat $\approx 2,12109$ (acuan $2,12132$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan pusat secara optimasi; dua kandidat dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan memakai pemilihan pusat Bab 16. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §11.11 penerapan taksiran galat pada nilai numerik.</p>
  <h4>Kesalahan umum</h4>
  <p>Mempertahankan pusat nol lalu menambah orde berkali-kali.</p>

  </details>

  <details>
  <summary><h3>C. Menjamin angka yang dapat dipercaya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan banyak angka yang dapat dipercaya dari batas galat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas galat</li>
    <li>Angka pertama yang tidak dijamin</li>
    <li>Pembulatan hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Banyak angka yang dapat dipercaya ditentukan oleh besarnya batas galat. Angka pertama yang posisinya lebih kecil daripada batas galat tidak dijamin.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika $|f(x) - T_n(x)| \le \varepsilon$ dengan $\varepsilon < 0,5 \cdot 10^{-d}$, maka hasil pembulatan ke $d$ angka desimal dijamin akurat (kecuali kasus batas pembulatan sangat dekat $5$ pada digit ke-$(d+1)$).</p>
<ol>
<li>Hitung nilai $T_n(x)$ serta batas galat $|R_n(x)| \le B$.</li>
<li>Bentuk selang pasti $[T_n(x) - B,\; T_n(x) + B]$.</li>
<li>Amati digit-digit desimal yang identik di batas bawah dan batas atas selang sebagai digit yang terjamin.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $e^{0,1} \in [1,105167 - 0,0000046,\; 1,105167 + 0,0000046] = [1,105162,\; 1,105172]$, empat angka desimal pertama ($1,1051$) dan pembulatan ke $4$ angka desimal ($1,1052$) terjamin.<br/><strong>Latihan:</strong> Tentukan berapa angka desimal yang dapat dipercaya untuk hampiran $0,877604$ jika batas galatnya $B = 0,002$.<br/><strong>Kunci:</strong> Selang kepastiannya $[0,875604,\; 0,879604]$. Digit persepuluhan ($8$) dan perseratusan ($7$) identik pada kedua ujung ($0,87\dots$), sehingga hanya dua angka desimal ($0,88$ bila dibulatkan, atau $0,87\dots$) yang dapat dipercaya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas aturan pembulatan formal; posisi angka terhadap batas yang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi inti jaminan ketelitian. Sumber: MIT OpenCourseWare 18.01SC, <em>Notes: Taylor Series</em>, contoh penghitungan sinus dan eksponen.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan semua angka hasil hitung tanpa memeriksa batas galatnya.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung nilai trigonometri dan logaritma</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai sinus, kosinus, dan logaritma lewat deret dengan jaminan ketelitian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Deret sinus dan kosinus</li>
    <li>Deret logaritma</li>
    <li>Satuan radian</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai trigonometri dihitung dengan deret pusat nol dalam satuan radian. Nilai logaritma memakai deret ln(1 + x) dengan sasaran ditulis sebagai 1 + x.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi numerik fungsi trigonometri dan logaritma memakai deret Maclaurin/Taylor baku disertai penentuan $M$ yang sah pada selang kerja.</p>
<ol>
<li>Nyatakan sasaran dalam bentuk baku (misal $\cos x$ di $0$, atau $\ln(1+x)$ dengan $x > -1$).</li>
<li>Hitung polinomial $T_n(x)$ pada orde yang ditentukan.</li>
<li>Hitung batas galat dari sisa Lagrange (atau teorema deret berganti tanda jika memenuhi syarat).</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> $\cos(0,3) \approx T_4(0,3) = 1 - \frac{0,09}{2} + \frac{0,0081}{24} = 0,9553375$ dengan batas galat ($R_4 = R_5$): $\frac{(0,3)^6}{720} \approx 1,01 \cdot 10^{-6}$.<br/><strong>Latihan:</strong> Hitung $\ln(1,25)$ menggunakan polinomial Maclaurin $T_4(0,25)$ untuk $\ln(1+x)$ beserta batas galatnya.<br/><strong>Kunci:</strong> $T_4(0,25) = 0,25 - \frac{(0,25)^2}{2} + \frac{(0,25)^3}{3} - \frac{(0,25)^4}{4} = 0,25 - 0,03125 + 0,0052083 - 0,0009766 = 0,222982$. Karena deret berganti tanda, batas galatnya sebesar suku kelima: $\frac{(0,25)^5}{5} \approx 0,000195$ (nilai acuan $\ln 1,25 \approx 0,223144$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas konversi satuan derajat; seluruh nilai dinyatakan dalam radian.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan merangkum deret dasar Bab 3 dan Bab 4. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §6.4 perhitungan nilai dan ketelitian.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai derajat tanpa mengonversi ke radian.</p>

  </details>

  <details>
  <summary><h3>E. Menyusun laporan perhitungan numerik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan laporan perhitungan numerik yang lengkap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi dan titik</li>
    <li>Pusat dan orde</li>
    <li>Hasil dan jaminan ketelitian</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laporan perhitungan memuat fungsi, titik sasaran, pusat, orde, hasil, dan jaminan ketelitian. Struktur itu memudahkan pemeriksaan dan pemakaian ulang hasilnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Laporan perhitungan numerik final menyajikan lima komponen: (1) pusat $a$, (2) orde $n$, (3) nilai aproksimasi, (4) batas galat, dan (5) angka desimal yang terjamin.</p>
<ol>
<li>Tuliskan pusat $a$ dan orde $n$ yang dipakai.</li>
<li>Cantumkan nilai $T_n(x)$ dan batas galat $|R_n(x)| \le B$.</li>
<li>Periksa selang $[T_n - B, T_n + B]$ untuk menyatakan jumlah angka desimal yang terjamin.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Laporan $e^{0,1}$: pusat $a=0$, orde $n=3$, hasil $1,105167$, batas galat $4,63 \cdot 10^{-6}$, jaminan $4$ angka desimal ($1,1052$).<br/><strong>Latihan:</strong> Susun laporan lima unsur untuk $\sin(0,2)$ memakai $T_3(0,2)$ dari latihan Subbab A.<br/><strong>Kunci:</strong> Pusat $a=0$; orde $n=3$ ($T_3=T_4$); hasil $0,198667$; batas galat $2,67 \cdot 10^{-6}$ (selang $[0,198664,\; 0,198670]$); terjamin hingga $5$ angka desimal ($0,19867$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengatur format baku; kelengkapan unsur yang dinilai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 18 dan menyambung ke latihan lintas topik Bab 19. Sumber: Paul's Online Math Notes, <em>Calculus II — Applications of Series</em>, contoh perhitungan nilai dengan jaminan ketelitian.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan hasil tanpa menyebut orde dan jaminan ketelitiannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Latihan Aplikasi Lintas Topik: Aproksimasi Fungsi dan Sisa Taylor</h2></summary>

<p><strong>Batas bab:</strong> Setiap latihan menuntut lebih dari satu keterampilan, dan jawabannya dinilai lengkap hanya bila menyertakan batas galatnya.</p>

<p><strong>Catatan:</strong> Bab ini menghimpun latihan yang memadukan pengembangan deret, perhitungan nilai, dan pembatasan sisa dalam satu soal.</p>

  <details>
  <summary><h3>A. Latihan aproksimasi dengan jaminan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan aproksimasi lengkap dengan jaminan ketelitian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Orde dari toleransi</li>
    <li>Nilai aproksimasi</li>
    <li>Batas galat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aproksimasi dianggap selesai bila orde dipilih dari toleransi, nilainya dihitung, dan batas galatnya dituliskan. Ketiga langkah itu saling bergantung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur terpadu aproksimasi berjaminan menentukan $n$ dari $\frac{M|x-a|^{n+1}}{(n+1)!} \le \varepsilon$ lebih dahulu sebelum menghitung $T_n(x)$.</p>
<ol>
<li>Cari $n$ minimum yang memenuhi batas galat $\le \varepsilon$.</li>
<li>Susun $T_n(x)$ dan evaluasi nilainya di titik sasaran.</li>
<li>Konfirmasikan kembali bahwa batas galat aktual $\le \varepsilon$.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $\sqrt{1,02}$ dengan $\varepsilon = 10^{-5}$ ($M_3 = \frac{3}{8}$): pada $n = 2$, $|R_2(0,02)| \le \frac{(3/8)(0,02)^3}{6} = 5 \cdot 10^{-7} \le 10^{-5}$; hasilnya $T_2(0,02) = 1 + 0,01 - 0,00005 = 1,00995$.<br/><strong>Latihan:</strong> Hitung $\sqrt{1,05}$ dengan toleransi $\varepsilon = 10^{-4}$ menggunakan prosedur berjaminan.<br/><strong>Kunci:</strong> Pada $n = 1$ ($T_1$), $M_2 = \frac{1}{4}$ memberi batas $\frac{0,25(0,05)^2}{2} = 0,0003125 > 10^{-4}$. Pada $n = 2$ ($T_2$), $M_3 = \frac{3}{8}$ memberi batas $\frac{0,375(0,05)^3}{6} = 7,81 \cdot 10^{-6} \le 10^{-4}$. Jadi cukup $n = 2$: $T_2(0,05) = 1 + \frac{0,05}{2} - \frac{0,0025}{8} = 1,0246875$ (acuan $1,024695$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut batas terketat; batas aman dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 8 dan Bab 18 dalam bentuk soal. Sumber: Paul's Online Math Notes, <em>Calculus II — Applications of Series</em>, himpunan latihan aplikasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih orde dari kebiasaan, bukan dari toleransi yang diminta.</p>

  </details>

  <details>
  <summary><h3>B. Latihan limit lewat ekspansi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan limit bentuk tak tentu dengan ekspansi yang tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan orde</li>
    <li>Penghapusan suku</li>
    <li>Hasil limit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Limit bentuk tak tentu diselesaikan dengan ekspansi sampai orde yang menyingkap bentuknya. Orde yang terlalu rendah menyisakan bentuk tak tentu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Latihan limit menyubstitusikan deret Maclaurin ke bentuk $\frac{0}{0}$ dan menyederhanakan pangkat $x$ secara aljabar.</p>
<ol>
<li>Ekspansikan komponen pembilang/penyebut sampai suku tak nol pertama setelah penghapusan.</li>
<li>Faktorkan pangkat terkecil $x^m$ dan bagi dengan penyebut.</li>
<li>Ambil limit $x \to 0$ dari suku konstannya.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> $\lim_{x \to 0} \frac{1 - \cos x}{x^2} = \lim_{x \to 0} \frac{x^2/2 - x^4/24 + \dots}{x^2} = \frac{1}{2}$.<br/><strong>Latihan:</strong> Hitung $\lim_{x \to 0} \frac{x - \sin x}{x^3}$.<br/><strong>Kunci:</strong> $x - \sin x = x - \left(x - \frac{x^3}{6} + \frac{x^5}{120} - \dots\right) = \frac{x^3}{6} - \frac{x^5}{120} + \dots$, sehingga limitnya adalah $\frac{1}{6}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak melarang L'Hôpital; keduanya sah dan pemilihan didasarkan kehematan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 11 dalam bentuk soal. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §11.10–11.11 soal aplikasi gabungan.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti pada orde yang masih saling menghapus.</p>

  </details>

  <details>
  <summary><h3>C. Latihan integral lewat deret</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung integral tentu lewat deret beserta batas galatnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Deret integran</li>
    <li>Integrasi suku demi suku</li>
    <li>Batas galat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integral tentu dari integran tanpa antiturunan elementer dihitung lewat deret, lalu batas galatnya diambil dari suku pertama yang dibuang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Integral tentu fungsi tanpa antiturunan elementer dihitung melalui $\int_a^b f(x)\,dx = \sum_{k=0}^{n} \int_a^b c_k x^k\,dx + \int_a^b R_n(x)\,dx$.</p>
<ol>
<li>Tuliskan deret Maclaurin/Taylor dari integran $f(x)$.</li>
<li>Integrasikan deret tersebut suku demi suku pada batas $[a, b]$.</li>
<li>Jumlahkan sejumlah suku hingga sisa (via deret berganti tanda atau batas atas $|R_n|$) memenuhi toleransi.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> $\int_0^{1/2} e^{-x^2}\,dx \approx \int_0^{1/2}\left(1 - x^2 + \frac{x^4}{2} - \frac{x^6}{6}\right)dx = 0,5 - \frac{1}{24} + \frac{1}{160} - \frac{1}{5376} = 0,461272$ dengan batas galat ($R_6$, suku berikutnya) $\frac{(0,5)^9}{24 \cdot 9} \approx 9,0 \cdot 10^{-6}$.<br/><strong>Latihan:</strong> Hitung $\int_0^{1/2} e^{-x^2}\,dx$ dengan tepat tiga suku pertama ($1 - x^2 + \frac{x^4}{2}$) dan tentukan batas galatnya.<br/><strong>Kunci:</strong> Hasil tiga suku: $\left[x - \frac{x^3}{3} + \frac{x^5}{10}\right]_0^{0,5} = 0,5 - \frac{1}{24} + \frac{1}{320} = 0,461458$. Karena deret integrasinya berganti tanda, batas galat langsung sebesar suku keempat: $\frac{(0,5)^7}{6 \cdot 7} = \frac{1}{128 \cdot 42} \approx 0,000186$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut penulisan antiturunan umum; bentuk deret dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Buku 31 Bab 18 dan Bab 8 dalam bentuk soal. Sumber: MIT OpenCourseWare 18.01SC, <em>Problem Set: Taylor Series</em>, soal aplikasi bertingkat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan hasil integral tanpa batas galatnya.</p>

  </details>

  <details>
  <summary><h3>D. Latihan membandingkan dua pusat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan perhitungan dengan dua pusat berbeda dan memilih yang lebih hemat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Orde tiap pusat</li>
    <li>Banyak suku</li>
    <li>Pilihan akhir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua pusat dapat memberi ketelitian sama dengan orde berbeda. Perbandingan orde minimum menjadi dasar pemilihan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemilihan pusat $a$ membandingkan orde minimum $n$ untuk mencapai toleransi $\varepsilon$ yang sama di antara dua kandidat pusat.</p>
<ol>
<li>Hitung jarak $d_1 = |x - a_1|$ dan $d_2 = |x - a_2|$.</li>
<li>Hitung orde minimum $n_1$ dan $n_2$ dari batas galat masing-masing.</li>
<li>Pilih pusat dengan $n$ lebih kecil (atau yang sah bila salah satu di luar radius konvergensi).</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Menghampiri $\ln(1,8)$ lewat pusat $a = 2$ ($d = 0,2, R = 2$) hanya butuh $3$ suku untuk $10^{-4}$, sedangkan lewat pusat $a = 1$ ($d = 0,8, R = 1$) butuh puluhan suku.<br/><strong>Latihan:</strong> Bandingkan $\sqrt{4,2}$ di pusat $a = 4$ versus pusat $a = 1$ (untuk $\sqrt{1+u}$) untuk toleransi $\varepsilon = 10^{-4}$.<br/><strong>Kunci:</strong> Pusat $a = 1$ menghasilkan $u = 3,2 > R = 1$ sehingga deret binomial divergen dan tidak dapat dipakai. Pusat $a = 4$ memberi $2(1 + 0,05)^{1/2}$ dengan $u = 0,05 \ll 1$; pada $n = 2$ batas galatnya $\le 2 \cdot \frac{(3/8)(0,05)^3}{6} = 1,56 \cdot 10^{-5} \le 10^{-4}$, sehingga cukup $n = 2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pusat yang dioptimalkan secara numerik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 6 dan Bab 16 dalam bentuk soal. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §6.4 soal aplikasi gabungan.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan jumlah suku tanpa memperhatikan jarak sasaran ke pusat.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menulis jawaban lengkap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan jawaban aplikasi lengkap dengan semua unsur penting.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Deret dan pusat</li>
    <li>Nilai hasil</li>
    <li>Batas galat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jawaban aplikasi lengkap memuat deret yang dipakai, pusatnya, nilai hasilnya, dan batas galatnya. Tanpa salah satu unsur, jawaban belum dapat diperiksa ulang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jawaban final latihan terpadu memuat empat elemen: (1) polinomial $T_n$ dan nilai numerik, (2) batas galat, (3) pusat $a$ beserta daerah berlaku, dan (4) pemeriksaan kewajaran terhadap nilai acuan.</p>
<ol>
<li>Hitung $T_n(x)$ dan nyatakan pusatnya.</li>
<li>Tuliskan batas galat eksplisit.</li>
<li>Bandingkan dengan nilai acuan atau sifat monoton fungsi sebagai cek kewajaran.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> "$\sqrt{1,02} \approx 1 + 0,01 - 0,00005 = 1,00995$ di pusat $a=0$ (berlaku $|x|\le 1$) dengan batas galat $5 \cdot 10^{-7}$; wajar karena $1,00995^2 \approx 1,019999$."<br/><strong>Latihan:</strong> Tuliskan jawaban lengkap empat elemen untuk menghampiri $e^{0,2}$ memakai $T_3(0,2)$ ($M = 1,23$).<br/><strong>Kunci:</strong> "$e^{0,2} \approx T_3(0,2) = 1 + 0,2 + 0,02 + 0,001333 = 1,221333$ di pusat $a = 0$ (deret berlaku untuk semua $x \in \mathbb{R}$), dengan batas galat $|R_3(0,2)| \le \frac{1,23 \cdot (0,2)^4}{24} = 0,000082$; hasil wajar karena $e^{0,2} \approx 1,221403$ berada di dalam $[1,221251,\; 1,221415]$."</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengatur urutan penulisan; kelengkapan unsurnya yang dinilai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 19 dan menyambung ke studi kasus Bab 20. Sumber: Paul's Online Math Notes, <em>Calculus II — Applications of Series</em>, himpunan latihan aplikasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan nilai hasil tanpa menyebut deret dan pusat yang dipakai.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Studi Kasus: Memilih Orde Aproksimasi untuk Suatu Masalah</h2></summary>

<p><strong>Batas bab:</strong> Setiap kasus disajikan sebagai masalah lengkap dengan pertanyaan bertingkat. Penyelesaian tidak diberikan utuh; yang disediakan adalah langkah kerja dan pemeriksaan.</p>

<p><strong>Catatan:</strong> Bab ini menutup Buku 32 dengan lima kasus pemilihan orde aproksimasi, masing-masing dengan tuntutan ketelitian dan batasan perhitungan yang berbeda.</p>

  <details>
  <summary><h3>A. Kasus nilai fungsi di titik dekat nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih orde untuk menghampiri nilai fungsi di dekat nol dengan toleransi tertentu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pusat nol</li>
    <li>Orde minimum</li>
    <li>Jaminan ketelitian</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sasaran dekat nol, pusat nol sudah memadai dan orde minimum ditentukan dari toleransi. Kasus ini menjadi acuan sebelum kasus yang lebih rumit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Studi kasus titik dekat nol menyelesaikan kebutuhan aproksimasi cepat dengan memilih $n$ terkecil dari batas sisa dan menyajikan angka yang terjamin.</p>
<ol>
<li>Tetapkan toleransi $\varepsilon$ dan batas turunan $M$ pada $[0, x]$.</li>
<li>Cari $n$ minimum dengan $\frac{M|x|^{n+1}}{(n+1)!} \le \varepsilon$.</li>
<li>Hitung $T_n(x)$ dan laporkan angka desimal terjaminnya.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> $e^{0,15}$ dengan $\varepsilon = 10^{-4}$ ($M = 1,17$): $n = 3$ memberi batas $\frac{1,17(0,15)^4}{24} \approx 2,47 \cdot 10^{-5} \le 10^{-4}$, dan $T_3(0,15) = 1,161813$.<br/><strong>Latihan:</strong> Kerjakan studi kasus $\sin(0,25)$ dengan toleransi $\varepsilon = 10^{-5}$ ($M = 1$).<br/><strong>Kunci:</strong> Dengan $T_3(x) = x - \frac{x^3}{6}$ (suku $x^4$ nol), $|R_3(0,25)| = |R_4(0,25)| \le \frac{(0,25)^5}{120} = \frac{1}{1024 \cdot 120} \approx 8,14 \cdot 10^{-6} \le 10^{-5}$. Nilainya $T_3(0,25) = 0,25 - \frac{0,015625}{6} = 0,247396$ (selang $[0,247388,\; 0,247404]$, terjamin 4 angka desimal $0,2474$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut batas terketat; batas aman dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggabungkan Bab 8 dan Bab 18 dalam satu kasus. Sumber: Paul's Online Math Notes, <em>Calculus II — Taylor Series</em>, studi kasus pemilihan orde dan pusat.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih orde dari kebiasaan tanpa menghitung batas galatnya.</p>

  </details>

  <details>
  <summary><h3>B. Kasus nilai fungsi jauh dari pusat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memindahkan pusat agar orde yang diperlukan tetap rendah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan pusat</li>
    <li>Orde tiap pusat</li>
    <li>Perbandingan hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sasaran jauh dari nol menuntut pusat yang lebih dekat agar orde tetap rendah. Pusat dipilih di titik yang turunannya mudah dihitung dan dekat dengan sasaran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Studi kasus sasaran jauh dari nol membuktikan efisiensi pemilihan pusat $a$ terdekat yang mengurangi orde $n$ secara eksponensial.</p>
<ol>
<li>Evaluasi jumlah suku yang dibutuhkan bila memaksa memakai pusat $0$.</li>
<li>Pilih pusat $a$ terdekat dengan $f^{(k)}(a)$ sederhana.</li>
<li>Hitung orde $n$ dan nilai aproksimasi di pusat $a$ tersebut.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> $\ln(1,8)$ di pusat $a = 2$ ($|x-2|/2 = 0,1$) cukup $n = 4$ untuk galat $< 2 \cdot 10^{-5}$, sedangkan $\ln(1+0,8)$ butuh $> 30$ suku.<br/><strong>Latihan:</strong> Bandingkan perhitungan $\sqrt{3,8}$ memakai pusat $a = 4$ terhadap pusat $a = 1$ (untuk $\sqrt{1+u}$) dengan toleransi $\varepsilon = 10^{-4}$.<br/><strong>Kunci:</strong> Pusat $a = 1$ ($u = 2,8 > 1$) divergen sehingga tidak dapat dipakai. Pusat $a = 4$ memberi $\sqrt{3,8} = 2(1 - 0,05)^{1/2}$: pada $n = 2$, $T_2 = 2\left(1 - 0,025 - \frac{0,0025}{8}\right) = 1,949375$, dengan batas galat Lagrange ($M_3 = \frac{3}{8}(0,95)^{-5/2} < 0,43$): $2 \cdot \frac{0,43(0,05)^3}{6} \approx 1,79 \cdot 10^{-5} \le 10^{-4}$. Jadi cukup $n = 2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pusat yang dioptimalkan secara numerik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggabungkan Bab 6 dan Bab 8 dalam satu kasus. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §11.11 soal pemilihan orde aproksimasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Mempertahankan pusat nol lalu menambah orde sampai batas perhitungan.</p>

  </details>

  <details>
  <summary><h3>C. Kasus tuntutan ketelitian tinggi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang perhitungan untuk tuntutan ketelitian yang tinggi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Orde besar</li>
    <li>Batas galat kecil</li>
    <li>Pemeriksaan angka mesin</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk tuntutan ketelitian tinggi, orde harus besar dan hasilnya harus diperiksa terhadap ketelitian angka mesin. Melewati batas itu membuat penambahan suku tidak lagi menambah ketelitian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada tuntutan ketelitian sangat tinggi ($\varepsilon \le 10^{-8}$ hingga $10^{-12}$), pertumbuhan cepat faktorial $(n+1)!$ memastikan orde $n$ tetap moderat asalkan $|x - a|$ kecil.</p>
<ol>
<li>Susun ketaksamaan $\frac{M|x - a|^{n+1}}{(n+1)!} \le \varepsilon$.</li>
<li>Evaluasi batas galat bertahap menggunakan nilai $(n+1)!$ yang bertambah cepat.</li>
<li>Pastikan presisi aritmetika antara (jumlah digit desimal kerja) lebih besar daripada $\varepsilon$.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $e^{0,5}$ dengan $\varepsilon = 10^{-8}$ ($M = 1,65$): pada $n = 8$, $\frac{1,65(0,5)^9}{9!} = \frac{1,65}{512 \cdot 362880} \approx 8,88 \cdot 10^{-9} \le 10^{-8}$.<br/><strong>Latihan:</strong> Tentukan orde polinomial minimum $n$ untuk menghampiri $\cos(0,5)$ dengan toleransi $\varepsilon = 10^{-12}$ ($M = 1$, manfaatkan koefisien ganjil yang nol).<br/><strong>Kunci:</strong> Pada $T_8$ ($= T_9$), $|R_9(0,5)| \le \frac{(0,5)^{10}}{10!} = \frac{1}{1024 \cdot 3628800} \approx 2,69 \cdot 10^{-10} > 10^{-12}$. Pada $T_{10}$ ($= T_{11}$), $|R_{11}(0,5)| \le \frac{(0,5)^{12}}{12!} = \frac{1}{4096 \cdot 479001600} \approx 5,10 \cdot 10^{-13} \le 10^{-12}$. Jadi diperlukan derajat $n = 10$ ($6$ suku tak nol).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas galat pembulatan mesin secara rinci; hal itu menjadi isi Buku 33 Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggabungkan Bab 8 dan pembacaan hasil Bab 18. Sumber: MIT OpenCourseWare 18.01SC, <em>Problem Set: Taylor Series</em>, soal bertingkat pemilihan orde.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambah suku terus tanpa memeriksa apakah angka mesin masih menampungnya.</p>

  </details>

  <details>
  <summary><h3>D. Kasus aproksimasi untuk limit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih orde ekspansi yang tepat pada masalah limit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengenalan bentuk</li>
    <li>Orde penyingkap</li>
    <li>Hasil limit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada masalah limit, orde dipilih agar bentuk tak tentunya hilang. Orde yang lebih tinggi hanya menambah pekerjaan tanpa mengubah hasil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Studi kasus limit kompleks menggabungkan ekspansi berbagai fungsi elementer hingga orde yang tepat sehingga koefisien tak nol terendah terbaca jelas.</p>
<ol>
<li>Identifikasi derajat penyebut sebagai target orde ekspansi pembilang.</li>
<li>Ekspansikan setiap suku pembilang hingga orde tersebut.</li>
<li>Sederhanakan dan hitung limitnya.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> $\lim_{x \to 0} \frac{\tan x - x}{x^3} = \lim_{x \to 0} \frac{(x + x^3/3 + \dots) - x}{x^3} = \frac{1}{3}$.<br/><strong>Latihan:</strong> Hitung $\lim_{x \to 0} \frac{x - \arctan x}{x^3}$.<br/><strong>Kunci:</strong> Karena $\arctan x = x - \frac{x^3}{3} + \frac{x^5}{5} - \dots$, maka $x - \arctan x = \frac{x^3}{3} - \frac{x^5}{5} + \dots$, sehingga $\lim_{x \to 0} \frac{x - \arctan x}{x^3} = \frac{1}{3}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut ekspansi lebih dari lima suku.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggabungkan Bab 11 dan Bab 12 dalam satu kasus. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §6.4 soal pemilihan orde.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai orde yang terlalu rendah sehingga bentuk tak tentunya tetap ada.</p>

  </details>

  <details>
  <summary><h3>E. Kasus perhitungan integral dengan jaminan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung integral numerik lewat deret dengan jaminan ketelitian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Deret integran</li>
    <li>Integrasi suku demi suku</li>
    <li>Batas galat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integral numerik lewat deret menuntut pemilihan banyak suku agar batas galatnya di bawah toleransi. Batas galat diambil dari suku pertama yang dibuang setelah integrasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Studi kasus integral tentu berjaminan menentukan jumlah suku $N$ dari batas galat integral $\left|\int_a^b R_n(x)\,dx\right|$ sebelum menjumlahkan hasil integrasi.</p>
<ol>
<li>Ekspansikan integran dan integrasikan suku demi suku pada $[a, b]$.</li>
<li>Jika deret hasilnya berganti tanda dan mengecil menuju nol, batas galat diambil dari suku pertama yang dibuang.</li>
<li>Tambah jumlah suku hingga suku pertama yang dibuang $\le \varepsilon$.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> $\int_0^1 e^{-x^2}\,dx \approx 1 - \frac{1}{3} + \frac{1}{10} - \frac{1}{42} = 0,742857$ ($4$ suku) dengan galat di bawah suku ke-$5$, yaitu $\frac{1}{24 \cdot 9} = \frac{1}{216} \approx 0,00463$.<br/><strong>Latihan:</strong> Tentukan banyaknya suku yang diperlukan untuk menghitung $\int_0^1 e^{-x^2}\,dx$ dengan galat di bawah $\varepsilon = 10^{-4}$.<br/><strong>Kunci:</strong> Suku ke-$m$ (dimulai $m=1$ untuk $\int_0^1 \frac{(-1)^{m-1}x^{2m-2}}{(m-1)!}dx$) bernilai $\frac{1}{(m-1)!(2m-1)}$. Untuk $m=6$: $\frac{1}{5! \cdot 11} = \frac{1}{1320} \approx 7,58 \cdot 10^{-4} > 10^{-4}$; untuk $m=7$: $\frac{1}{6! \cdot 13} = \frac{1}{9360} \approx 1,07 \cdot 10^{-4} > 10^{-4}$; untuk $m=8$: $\frac{1}{7! \cdot 15} = \frac{1}{75600} \approx 1,32 \cdot 10^{-5} \le 10^{-4}$. Jadi diperlukan $7$ suku (galat dibatasi oleh suku ke-$8$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut penulisan antiturunan umum; bentuk deret dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggabungkan Buku 31 Bab 18 dan Bab 8 dalam satu kasus. Sumber: Paul's Online Math Notes, <em>Calculus II — Taylor Series</em>, studi kasus pemilihan orde dan pusat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan suku tanpa memeriksa besar suku pertama yang dibuang.</p>

  </details>

  <details>
  <summary><h3>F. Kasus menulis laporan pemilihan orde</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan laporan pemilihan orde yang dapat diperiksa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur laporan</li>
    <li>Alasan pemilihan orde</li>
    <li>Jaminan hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laporan pemilihan orde memuat masalahnya, pusat yang dipilih, orde dengan alasannya, hasil, dan jaminan ketelitiannya. Struktur ini membuat keputusan dapat diperiksa ulang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Laporan pemilihan orde menutup seluruh proses dengan lima butir ringkas: (1) rumusan masalah &amp; toleransi, (2) pusat $a$ terpilih, (3) orde $n$ dan dasar penentuannya, (4) nilai hampiran, dan (5) jaminan batas galat.</p>
<ol>
<li>Tulis rumusan sasaran dan toleransi yang diminta.</li>
<li>Jelaskan alasan pemilihan pusat $a$ dan perhitungan orde $n$.</li>
<li>Sajikan hasil numerik beserta selang kepastiannya.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Laporan $e^{0,15}$: masalah $e^{0,15}$ ($\varepsilon = 10^{-4}$); pusat $a=0$; orde $n=3$ karena $\frac{1,17(0,15)^4}{24} \approx 2,47\cdot 10^{-5}$; hasil $1,161813$; jaminan $4$ angka desimal.<br/><strong>Latihan:</strong> Susun laporan pemilihan orde lima butir untuk kasus $\sqrt{3,8}$ dari Subbab B ($\varepsilon = 10^{-4}$).<br/><strong>Kunci:</strong> (1) Masalah: hampiri $\sqrt{3,8}$ dengan $\varepsilon = 10^{-4}$; (2) Pusat: $a = 4$ (kuadrat sempurna terdekat, $|x-4|=0,2$); (3) Orde: $n = 2$ karena batas sisa Lagrange $\le 1,79 \cdot 10^{-5} \le 10^{-4}$; (4) Hasil: $T_2(3,8) = 1,949375$; (5) Jaminan: nilai eksak berada dalam $[1,949357,\; 1,949393]$ (terjamin $4$ angka desimal $1,9494$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengatur format baku; kelengkapan unsur yang dinilai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggabungkan Bab 16 dan Bab 18 serta menutup Bab 20. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §11.11 soal pemilihan orde aproksimasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan orde tanpa menjelaskan dasar pemilihannya.</p>

  </details>

</details>
<hr/>
<h2>Daftar Pustaka</h2>
<ul>
  <li>Dawkins, P. (t.t.). <em>Calculus II — Taylor Series, Binomial Series, and Applications of Series</em>. Paul's Online Math Notes, Lamar University. <a href="https://tutorial.math.lamar.edu/classes/calcii/taylorseries.aspx">https://tutorial.math.lamar.edu/classes/calcii/taylorseries.aspx</a></li>
  <li>Starr, J. (2005). <em>18.01 Single Variable Calculus, Lecture 32: Taylor Series With Remainder Term</em>. MIT OpenCourseWare. <a href="https://ocw.mit.edu/courses/18-01-single-variable-calculus-fall-2005/e23b7410e03c079c7619902d9013d748_lecture_32.pdf">https://ocw.mit.edu/courses/18-01-single-variable-calculus-fall-2005/e23b7410e03c079c7619902d9013d748_lecture_32.pdf</a></li>
  <li>Stewart, J., Clegg, D. K., &amp; Watson, S. (2021). <em>Calculus: Early Transcendentals</em> (9th ed., Bab 11.10: Taylor and Maclaurin Series). Cengage Learning.</li>
  <li>Strang, G., &amp; Herman, E. (2016). <em>Calculus Volume 2</em> (Bab 6.3: Taylor and Maclaurin Series; Bab 6.4: Working with Taylor Series). OpenStax. <a href="https://openstax.org/books/calculus-volume-2/pages/6-3-taylor-and-maclaurin-series">https://openstax.org/books/calculus-volume-2/pages/6-3-taylor-and-maclaurin-series</a></li>
</ul>
