<h1>Induksi Matematis: Langkah Dasar dan Langkah Induksi</h1>

<h2>Daftar Bab Buku 18</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas induksi matematis biasa (lemah) secara utuh: prinsip langkah dasar dan langkah induksi, peran hipotesis induksi dan variabel sembarang $k$, penulisan bukti lengkap pada jumlah bilangan, keterbagian, pertidaksamaan, geometri, dan barisan, audit kesalahan umum, induksi dengan titik awal selain $1$, pemeriksaan bukti teman, serta kajian kasus tabungan bertahap. Induksi kuat dan definisi rekursif menjadi milik <em>Buku 19</em>; teori keterbagian mendalam menjadi milik cabang <em>Teori Bilangan</em>.</p>

<p><strong>Konvensi Notasi:</strong> Pernyataan yang bergantung pada bilangan bulat $n$ ditulis $P(n)$; titik awal induksi ditulis $b$ atau $n_0$; variabel sembarang pada langkah induksi ditulis $k$. Nilai kebenaran dinyatakan dalam <strong>B</strong> (Benar) dan <strong>S</strong> (Salah).</p>

<p><strong>Daftar Sumber Utama:</strong></p>
<ul>
  <li>Rosen, K. H. (2019). <em>Discrete Mathematics and Its Applications</em> (8th ed.), Ch. 5.1. McGraw-Hill. (<a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">PDF</a>)</li>
  <li>Hammack, R. (2018). <em>Book of Proof</em> (3rd ed.), Ch. 10: Mathematical Induction. Virginia Commonwealth University. (<a href="https://richardhammack.github.io/BookOfProof/Main.pdf">PDF</a>)</li>
  <li>University of Hawaiʻi, ICS 141. <em>Section 5.1: Mathematical Induction</em>. (<a href="http://courses.ics.hawaii.edu/ReviewICS141/morea/recursion/Induction-QA.pdf">PDF</a>)</li>
  <li>Perepelitsa, I., University of Houston. <em>MATH 3336 Notes: Mathematical Induction (5.1)</em>. (<a href="https://www.math.uh.edu/~irina/MATH3336/3336Notes/3336S51_notes.pdf">PDF</a>)</li>
</ul>

<details>
<summary><h2>Bab 1: Gagasan induksi matematis</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka ini memperkenalkan intuisi induksi matematis untuk membuktikan klaim $\forall n \in \mathbb{Z}^+\, P(n)$ menggunakan dua mekanisme sederhana: titik awal dan rantai implikasi dari $k$ ke $k+1$.</p>
  <details>
  <summary><h3>A. Dari satu ke berikutnya: tantangan bukti tak hingga</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa memeriksa banyak contoh angka tidak pernah cukup untuk membuktikan pernyataan atas seluruh bilangan asli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan induksi empiris dari induksi matematis deduktif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keterbatasan uji coba kasus demi kasus untuk domain tak hingga $\mathbb{Z}^+$.</li>
    <li>Contoh klasik $n^2 + n + 41$ prima untuk $n = 0, \dots, 39$ tetapi gagal pada $n = 40$ ($41^2$).</li>
    <li>Kebutuhan akan mekanisme berantai dari satu bilangan ke bilangan berikutnya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Induksi matematis adalah metode pembuktian deduktif untuk pernyataan berbentuk $\forall n \ge b\, P(n)$ dengan $n, b \in \mathbb{Z}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan dulu bentuk proposisi $P(n)$ dan domain bilangan bulatnya secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $P(n): n^2 + n + 41$ prima, $n=0 \to 41$ (B), $n=1 \to 43$ (B), namun $n=40 \to 40^2+40+41 = 41^2 = 1681$ (bukan prima!). Latihan: Mengapa memeriksa 100 nilai pertama $n$ tetap tidak sah membuktikan $\forall n \in \mathbb{Z}^+\, P(n)$?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aturan inferensi kuantor formal yang berada di Buku 13.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 14–16 dengan metode induksi. (Sumber: Hammack 2018, Ch. 10; Rosen 2019, Ch. 5.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut induksi matematis sebagai induksi ilmiah dari beberapa percobaan.</p>
  </details>
  <details>
  <summary><h3>B. Domino dan tangga tak hingga sebagai gambaran</h3></summary>
  <p><strong>Catatan:</strong> Memvisualisasikan dua syarat induksi: domino pertama jatuh ($P(1)$) dan setiap domino menjatuhkan berikutnya ($P(k) \to P(k+1)$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan langkah dasar dan langkah induksi ke dalam analogi domino maupun tangga tak hingga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat 1: menginjak anak tangga ke-1 ($P(1)$).</li>
    <li>Syarat 2: dari tangga ke-$k$ dapat naik ke tangga ke-$(k+1)$ ($P(k) \to P(k+1)$).</li>
    <li>Kegagalan jika salah satu syarat hilang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip Induksi Matematis: $(P(1) \land \forall k \ge 1\,(P(k) \to P(k+1))) \to \forall n \ge 1\, P(n)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa terpisah: (1) apakah barisan dimulai? ($P(1)$), (2) apakah rantai tidak pernah putus? ($P(k) \to P(k+1)$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 1.000 domino rapat, bila domino ke-1 tidak didorong tak ada yang jatuh; bila jarak domino ke-5 dan ke-6 terlalu lebar, domino ke-6 dan seterusnya tetap berdiri. Latihan: Jika domino ke-10 didorong dan rantai rapat untuk semua $k \ge 10$, domino mana saja yang pasti jatuh?</p>
  <h4>Batas Cakupan</h4>
  <p>Intuisi visual; bukti formal memakai sifat terurut baik tidak diulas di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Pengantar bagi Bab 2 dan Bab 3. (Sumber: Rosen 2019, Ch. 5.1; Perepelitsa, MATH 3336 Notes).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira rantai domino rapat berarti domino pertama otomatis jatuh sendiri.</p>
  </details>
  <details>
  <summary><h3>C. Kapan induksi matematis tepat dipakai</h3></summary>
  <p><strong>Catatan:</strong> Mengenali ciri pernyataan yang cocok dibuktikan dengan induksi vs. bukti langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih apakah suatu soal bilangan bulat cocok memakai induksi biasa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cocok: rumus jumlah deret hingga, keterbagian berpangkat $n$, ketaksamaan $2^n > n$, dan barisan berpola.</li>
    <li>Kurang tepat: pernyataan atas $\mathbb{R}$ atau identitas aljabar sederhana.</li>
    <li>Induksi memverifikasi dugaan, bukan menemukan rumus baru.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Induksi biasa hanya berlaku pada domain diskret terhitung dengan elemen awal dan operasi penerus ($n \mapsto n + 1$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek dua tanda: (1) variabel $n$ bulat dengan batas bawah $b$, (2) bentuk $P(k+1)$ mudah dikaitkan dengan $P(k)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $1 + 3 + \dots + (2n-1) = n^2$ cocok karena ruas kiri hanya bertambah $(2k+1)$ saat $n$ naik dari $k$ ke $k+1$. Sebaliknya $x^2 \ge 0$ ($\forall x \in \mathbb{R}$) tidak cocok karena $\mathbb{R}$ tidak punya bilangan tepat setelah $0$. Latihan: Klasifikasikan mana yang cocok memakai induksi: (a) $5 \mid (n^5 - n)$ ($n \in \mathbb{Z}^+$), (b) $\sin^2 x + \cos^2 x = 1$ ($x \in \mathbb{R}$)!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas induksi transfinit pada bilangan ordinal.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan Bab 5–9. (Sumber: Rosen 2019, Ch. 5.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menerapkan induksi matematis pada variabel kontinu $x \in \mathbb{R}$.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan $\forall n\, P(n)$ dan keterbatasan induksi</h3></summary>
  <p><strong>Catatan:</strong> Menulis kalimat penutup bukti induksi secara sah dan memahami batas penjelasannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan kesimpulan formal serta menjelaskan batas pengetahuan dari induksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kalimat kesimpulan standar menyebut prinsip induksi dan domain $n$.</li>
    <li>Induksi meyakinkan kebenaran rumus, tidak selalu menjelaskan asal-usul rumus.</li>
    <li>Peran dugaan (<em>conjecture</em>) sebelum memulai induksi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesimpulan akhir baku: 'Dengan prinsip induksi matematis, $P(n)$ benar untuk seluruh bilangan bulat $n \ge b$.'</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan batas domain di kesimpulan sama persis dengan titik awal $b$ di langkah dasar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika langkah dasar di $n = 4$ dan induksi untuk semua $k \ge 4$, kesimpulan wajib menyebut 'untuk semua $n \ge 4$', bukan '$n \ge 1$'. Latihan: Tuliskan kalimat penutup yang tepat bila suatu klaim terbukti untuk $P(0)$ dan $\forall k \ge 0\,(P(k) \to P(k+1))$!</p>
  <h4>Batas Cakupan</h4>
  <p>Induksi kuat sebagai perluasan ditaruh di Buku 19.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan format lengkap Bab 4. (Sumber: Rosen 2019, Ch. 5.1; Perepelitsa, MATH 3336 Notes).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan '$P(k+1)$ benar untuk semua $n$' alih-alih $P(n)$ beserta domainnya.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan struktur tiga bagian bukti induksi</h3></summary>
  <p><strong>Catatan:</strong> Memetakan kerangka baku: Pernyataan $P(n)$, Langkah Dasar, Langkah Induksi, dan Kesimpulan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali keempat komponen utama di dalam contoh bukti induksi tertulis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi fungsi proposisional $P(n)$.</li>
    <li>Langkah Dasar: verifikasi $P(b)$.</li>
    <li>Langkah Induksi: asumsikan $P(k)$ untuk sembarang $k \ge b$, buktikan $P(k+1)$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bukti induksi lengkap memiliki empat komponen: (1) definisi $P(n)$ & domain, (2) langkah dasar, (3) langkah induksi, (4) kesimpulan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Beri label eksplisit (<strong>Langkah Dasar</strong>, <strong>Langkah Induksi</strong>, <strong>Hipotesis Induksi</strong>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Klaim $2^n > n$ ($n \ge 1$): Dasar $n=1 \to 2 > 1$ (B); Induksi: HI $2^k > k$, maka $2^{k+1} = 2\cdot 2^k > 2k = k+k \ge k+1$ (B); Kesimpulan: benar untuk semua $n \ge 1$. Latihan: Tandai keempat bagian tersebut pada bukti $1 + 2 + \dots + n = \frac{n(n+1)}{2}$!</p>
  <h4>Batas Cakupan</h4>
  <p>Pendalaman gaya paragraf diuraikan di Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Peta navigasi Bab 2–4. (Sumber: UH ICS 141, Section 5.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menghitung aljabar tanpa mendefinisikan $P(n)$ dan domain $n$-nya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Langkah dasar</h2></summary>
<p><strong>Catatan:</strong> Bab ini fokus memverifikasi kebenaran $P(b)$ pada nilai awal $b$, menghitung ruas kiri dan kanan secara terpisah, serta mengenali kapan lebih dari satu kasus dasar diperlukan.</p>
  <details>
  <summary><h3>A. Memilih nilai awal $b$ sesuai pernyataan soal</h3></summary>
  <p><strong>Catatan:</strong> Menentukan apakah langkah dasar dimulai dari $n = 0, 1, 2$, atau nilai lain berdasarkan domain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih titik awal $b$ yang tepat dari berbagai redaksi soal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>'Bilangan asli positif' $\to b = 1$.</li>
    <li>'Bilangan bulat tak negatif' $\to b = 0$.</li>
    <li>'Bilangan bulat $n \ge 4$' $\to b = 4$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai awal $b$ adalah bilangan bulat terkecil di dalam domain klaim $\forall n \ge b\, P(n)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Garis bawahi frasa domain lalu terjemahkan ke bilangan bulat terkecil $b$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Untuk setiap bulat $n > 3$, berlaku $2^n < n!$' memiliki domain $\{4, 5, \dots\}$ sehingga $b = 4$; cek $2^4 = 16 < 24 = 4!$ (B). Latihan: Tentukan nilai awal $b$ untuk (a) 'bilangan bulat tak negatif', (b) 'bilangan bulat $n \ge 2$'!</p>
  <h4>Batas Cakupan</h4>
  <p>Induksi dengan $b \neq 1$ dikaji lebih luas di Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 1.B. (Sumber: Rosen 2019, Ch. 5.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Otomatis menguji $n = 1$ padahal soal meminta $n \ge 0$ atau $n \ge 5$.</p>
  </details>
  <details>
  <summary><h3>B. Menguji ruas kiri dan ruas kanan secara terpisah</h3></summary>
  <p><strong>Catatan:</strong> Menghindari menyamakan kedua ruas sejak awal saat memeriksa $P(b)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis verifikasi langkah dasar bebas penalaran melingkar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung ruas kiri (RK) pada $n = b$.</li>
    <li>Hitung ruas kanan (RKn) pada $n = b$ terpisah.</li>
    <li>Bandingkan kedua nilai numerik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi $L(b) = R(b)$ sah bila $L(b)$ dan $R(b)$ dievaluasi terpisah hingga menghasilkan nilai yang identik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis dua baris terpisah: 'Ruas kiri = ... = $c$' dan 'Ruas kanan = ... = $c$'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji $P(1)$ untuk $\sum_{i=1}^n i^3 = \left(\frac{n(n+1)}{2}\right)^2$: RK $= 1^3 = 1$; RKn $= \left(\frac{1\cdot 2}{2}\right)^2 = 1$. Sama, $P(1)$ benar. Latihan: Verifikasi $P(0)$ untuk $3^0 + \dots + 3^n = \frac{3^{n+1}-1}{2}$!</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas langkah dasar tunggal.</p>
  <h4>Keterkaitan</h4>
  <p>Standar kerapian Bab 4 dan Bab 16. (Sumber: Hammack 2018, Ch. 10).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis tanda '=' di antara kedua ruas yang belum tentu sama.</p>
  </details>
  <details>
  <summary><h3>C. Langkah dasar pada pernyataan keterbagian dan pertidaksamaan</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi '$m$ membagi $f(b)$' dan '$L(b) < R(b)$' secara eksplisit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis bukti dasar eksplisit termasuk kasus $0 = m \cdot 0$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keterbagian: tulis $f(b) = m \cdot q$ ($q \in \mathbb{Z}$).</li>
    <li>Pertidaksamaan: hitung kedua nilai numerik dan cek tandanya.</li>
    <li>Tampilkan bilangan bulat $q$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pernyataan '$m \mid f(b)$' benar jika ada $q \in \mathbb{Z}$ sehingga $f(b) = m \cdot q$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan faktor pengali bulat untuk keterbagian, dan kedua nilai numerik untuk pertidaksamaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $P(0)$ untuk '$6 \mid (n^3 - n)$': $0^3 - 0 = 0 = 6 \cdot 0$ (B). $P(4)$ untuk '$n^2 \le 2^n$': $16 \le 16$ (B). Latihan: Verifikasi $P(1)$ untuk '$3 \mid (4^n - 1)$'!</p>
  <h4>Batas Cakupan</h4>
  <p>Sifat umum keterbagian tidak diulang di luar ilustrasi.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan Bab 6 dan Bab 7. (Sumber: Rosen 2019, Ch. 5.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $0$ tidak habis dibagi $6$.</p>
  </details>
  <details>
  <summary><h3>D. Langkah dasar pada pernyataan geometri dan himpunan hingga</h3></summary>
  <p><strong>Catatan:</strong> Makna $P(0), P(1), P(3)$ pada poligon atau himpunan bagian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi kasus terkecil yang bermakna secara geometris.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Poligon minimal $n = 3$ sisi (segitiga).</li>
    <li>Himpunan kosong $n = 0$ elemen ($2^0 = 1$ himpunan bagian).</li>
    <li>Papan $2^n \times 2^n$ dimulai dari $n = 1$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai awal $b$ ditentukan oleh ukuran konfigurasi terkecil yang valid secara definisi objek.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sebutkan objek konkret pada nilai $b$ lalu hitung propertinya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Diagonal segi-$n$ ($n \ge 3$): saat $n=3$ (segitiga) banyak diagonal $= 0$, rumus $\frac{3(3-3)}{2} = 0$ (B). Latihan: Verifikasi $P(0)$ untuk jumlah himpunan bagian $2^n$!</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan lengkap kombinatorika ada di cabang Kombinatorika.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan Bab 8. (Sumber: Rosen 2019, Ch. 5.1; Perepelitsa, MATH 3336 Notes).</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan $n = 1$ pada rumus poligon.</p>
  </details>
  <details>
  <summary><h3>E. Ketika langkah dasar lebih dari satu diperlukan (pratinjau)</h3></summary>
  <p><strong>Catatan:</strong> Alasan klaim dengan lompatan dua butuh dua kasus dasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi kapan satu kasus dasar saja tidak menjangkau seluruh $n \ge b$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rantai $P(k) \to P(k+2)$ dari $P(1)$ hanya menjangkau bilangan ganjil.</li>
    <li>Butuh $P(1)$ dan $P(2)$ untuk semua $\mathbb{Z}^+$.</li>
    <li>Pratinjau batas menuju Buku 19.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Satu kasus dasar $P(b)$ cukup hanya jika langkah induksi berbentuk $P(k) \to P(k+1)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek selisih indeks hipotesis dan target: selisih $1$ cukup 1 dasar; selisih $2$ butuh 2 dasar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Soal perangko $3$ dan $5$ sen ($n \ge 8$) memakai langkah $n-3$ sehingga butuh dasar $n = 8, 9, 10$. Latihan: Bilangan mana saja yang dicakup jika hanya membuktikan $P(0)$ dan $P(k) \to P(k+2)$?</p>
  <h4>Batas Cakupan</h4>
  <p>Induksi kuat dibahas lengkap di Buku 19.</p>
  <h4>Keterkaitan</h4>
  <p>Batas tegas Buku 18 vs. Buku 19. (Sumber: Rosen 2019, Ch. 5.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya membuktikan $P(1)$ pada rantai $P(k) \to P(k+2)$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Langkah induksi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pembuktian implikasi universal $\forall k \ge b\,(P(k) \to P(k+1))$ dengan mengasumsikan hipotesis induksi $P(k)$ untuk sembarang $k \ge b$ lalu menurunkan $P(k+1)$.</p>
  <details>
  <summary><h3>A. Bentuk implikasi $P(k) \to P(k+1)$ dan peran hipotesis induksi</h3></summary>
  <p><strong>Catatan:</strong> Membedakan asumsi sementara $P(k)$ untuk satu $k$ sembarang dari kesimpulan global.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan hipotesis induksi dari kesimpulan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kalimat baku: 'Ambil sembarang bulat $k \ge b$. Asumsikan $P(k)$ benar (HI).'</li>
    <li>Mengapa ini bukan penalaran melingkar.</li>
    <li>Kaitan dengan bukti langsung implikasi Buku 14.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>HI adalah asumsi sementara bahwa $P(k)$ benar untuk satu $k \ge b$ sembarang guna menurunkan $P(k+1)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan huruf $k$ pada langkah induksi agar terpisah dari pernyataan umum $P(n)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $2 + 4 + \dots + 2n = n(n+1)$: HI adalah $2 + \dots + 2k = k(k+1)$; target adalah $2 + \dots + 2k + 2(k+1) = (k+1)(k+2)$. Latihan: Tuliskan HI dan target $P(k+1)$ untuk $\sum_{i=1}^n i^2 = \frac{n(n+1)(2n+1)}{6}$!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aturan inferensi formal UG di Buku 13.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 1.E dan Buku 14. (Sumber: Rosen 2019, Ch. 5.1; Perepelitsa, MATH 3336 Notes).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 'Asumsikan $P(k)$ benar untuk semua $k$'.</p>
  </details>
  <details>
  <summary><h3>B. Mengapa variabel $k$ harus sembarang (bukan satu angka khusus)</h3></summary>
  <p><strong>Catatan:</strong> Menguji $1 \to 2$ dan $2 \to 3$ belum membuktikan $\forall k \ge 1\,(P(k) \to P(k+1))$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan alasan langkah induksi wajib simbolik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Implikasi wajib menyambung setiap anak tangga.</li>
    <li>Contoh salah '$n < 10$' gagal di $k = 9 \to 10$.</li>
    <li>Jaga $k$ tetap simbolik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena berkuantor universal, pembuktiannya wajib memakai variabel sembarang $k \ge b$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah $k$ pernah diganti angka tertentu di tengah bukti.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada '$n < 10$', cek $k=1 \to 2$ tampak benar tetapi putus di $k=9 \to 10$. Latihan: Jelaskan mengapa membuktikan $P(k) \to P(k+1)$ hanya untuk $k$ genap tidak cukup!</p>
  <h4>Batas Cakupan</h4>
  <p>Audit kesalahan spesifik ada di Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 16 dengan langkah induksi. (Sumber: Hammack 2018, Ch. 10).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti $k$ dengan $k = 3$ di tengah langkah induksi.</p>
  </details>
  <details>
  <summary><h3>C. Menuliskan target $P(k+1)$ sebelum memanipulasi aljabar</h3></summary>
  <p><strong>Catatan:</strong> Teknik menulis dulu tujuan akhir $P(k+1)$ di coretan agar aljabar terarah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan bentuk eksak $P(k+1)$ melalui substitusi $n \leftarrow (k+1)$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pakai tanda kurung saat mengganti $n$ dengan $(k+1)$.</li>
    <li>Tampilkan suku ke-$k$ sebelum suku ke-$(k+1)$.</li>
    <li>Cari 'selisih tambahan' antara RK $P(k+1)$ dan RK $P(k)$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Target $P(k+1)$ diperoleh dengan mengganti seluruh kemunculan $n$ dalam $P(n)$ secara serentak oleh $(k+1)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pakai tanda kurung: $2n - 1 \mapsto 2(k+1) - 1 = 2k + 1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $P(n): 3 + 7 + \dots + (4n-1) = n(2n+1)$ memberi target $3 + \dots + (4k-1) + (4k+3) = (k+1)(2k+3)$. Latihan: Tuliskan target $P(k+1)$ untuk $2^n \ge n^2$ ($n \ge 4$)!</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada substitusi indeks.</p>
  <h4>Keterkaitan</h4>
  <p>Mempermudah Bab 5–7. (Sumber: UH ICS 141, Section 5.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menulis suku ke-$k$ sehingga bingung di mana HI disisipkan.</p>
  </details>
  <details>
  <summary><h3>D. Tiga jurus utama menyambungkan $P(k)$ ke $P(k+1)$</h3></summary>
  <p><strong>Catatan:</strong> Substitusi deret, pemecahan aljabar keterbagian, dan rantai ketaksamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih teknik penghubung sesuai jenis $P(n)$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Deret: pecah $\sum_{i=1}^{k+1} = \sum_{i=1}^k + a_{k+1}$.</li>
    <li>Keterbagian: isolasi $f(k)$ di dalam $f(k+1)$.</li>
    <li>Pertidaksamaan: sisipkan HI lalu pakai $k \ge b$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kunci langkah induksi ialah menyatakan $P(k+1)$ sebagai fungsi dari $P(k)$ ditambah suku sisa terkendali.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tanyakan di mana bentuk $P(k)$ bersembunyi di dalam $P(k+1)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $(k+1)^3 - (k+1) = (k^3 - k) + 3k(k+1)$: suku pertama oleh HI, suku kedua jelas kelipatan 3. Latihan: Tunjukkan di mana $4^k - 1$ bersembunyi di dalam $4^{k+1} - 1$!</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian diuraikan penuh di Bab 5–7.</p>
  <h4>Keterkaitan</h4>
  <p>Peta strategi Bab 5–7. (Sumber: Rosen 2019, Ch. 5.1; Perepelitsa, MATH 3336 Notes).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyambungkan $P(k+1)$ tanpa pernah memakai HI.</p>
  </details>
  <details>
  <summary><h3>E. Jebakan aljabar: memulai dari kesimpulan yang hendak dibuktikan</h3></summary>
  <p><strong>Catatan:</strong> Bahaya bekerja dua arah menuju $0 = 0$; disiplin rantai satu arah RK $= \dots =$ RKn.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis rantai satu arah yang sah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah tak bolak-balik merusak bukti dua arah.</li>
    <li>Rantai satu arah selalu aman.</li>
    <li>Pisahkan kertas coretan dari bukti final.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rantai persamaan sah bergerak satu arah dari $L(k+1)$ menuju $R(k+1)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Di bukti final, tulis ulang menjadi satu rantai '=' dari RK ke RKn.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: RK $= \frac{k(k+1)}{2} + (k+1) = (k+1)\left(\frac{k}{2}+1\right) = \frac{(k+1)(k+2)}{2} =$ RKn. Latihan: Perbaiki coretan yang menyamakan RK dan RKn sejak baris pertama menjadi satu arah!</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus tata tulis langkah induksi.</p>
  <h4>Keterkaitan</h4>
  <p>Dilanjutkan di Bab 4. (Sumber: Hammack 2018, Ch. 10).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 'Target $\implies 0 = 0$, terbukti!'.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Menuliskan bukti induksi lengkap</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih menyusun bukti induksi lengkap dari deklarasi $P(n)$, langkah dasar, hipotesis induksi, rantai aljabar, alasan tiap langkah, hingga kesimpulan.</p>
  <details>
  <summary><h3>A. Template baku bukti induksi lengkap (gaya paragraf & blok)</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan kerangka standar siap pakai dalam Bahasa Indonesia baku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih format paragraf atau format blok berlabel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pernyataan klaim & definisi $P(n)$.</li>
    <li><strong>Langkah Dasar</strong> ($n = b$) dan <strong>Langkah Induksi</strong> (sembarang $k \ge b$).</li>
    <li><strong>Kesimpulan</strong> merujuk prinsip induksi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap transisi logis diberi alasan singkat ('menurut HI', 'karena $k \ge 1$').</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Salin struktur 4 bagian, isi dengan kalimat utuh, lalu baca ulang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $1 + 3 + \dots + (2n-1) = n^2$ ($n \ge 1$). Dasar $n=1$: RK $=1$, RKn $=1^2=1$ (B). Induksi: RK $P(k+1) = k^2 + (2k+1)$ (HI) $= (k+1)^2 =$ RKn. Kesimpulan: benar untuk semua $n \ge 1$. Latihan: Tulis bukti lengkap untuk $2 + 4 + \dots + 2n = n(n+1)$!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tata letak LaTeX.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 1–3. (Sumber: Hammack 2018, Ch. 10; Rosen 2019, Ch. 5.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Melompati keterangan 'berdasarkan hipotesis induksi' tepat di titik substitusi.</p>
  </details>
  <details>
  <summary><h3>B. Mengelola tanda notasi sigma ($\sum$) di dalam bukti induksi</h3></summary>
  <p><strong>Catatan:</strong> Memecah batas atas $\sum_{i=1}^{k+1} a_i$ menjadi $\left(\sum_{i=1}^k a_i\right) + a_{k+1}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis bukti induksi deret memakai notasi sigma tanpa salah indeks.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti batas bawah $i = b$ dan batas atas $i = n$.</li>
    <li>Memisahkan suku $i = k+1$ keluar sigma.</li>
    <li>Menjaga indeks dummy $i, j$ berbeda dari $k, n$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap $k \ge b$: $\sum_{i=b}^{k+1} a_i = \left(\sum_{i=b}^k a_i\right) + a_{k+1}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan indeks di dalam sigma tidak sama dengan batas atas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\sum_{i=1}^n (3i-2) = \frac{n(3n-1)}{2}$ ($n \ge 1$). Dasar $n=1$: $1 = 1$ (B). Induksi: $\frac{k(3k-1)}{2} + (3k+1) = \frac{3k^2+5k+2}{2} = \frac{(k+1)(3k+2)}{2}$ (B). Latihan: Buktikan $\sum_{i=1}^n 2^i = 2^{n+1} - 2$!</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya jumlah hingga; deret tak hingga di cabang Kalkulus.</p>
  <h4>Keterkaitan</h4>
  <p>Mempermudah Bab 5 dan Bab 14. (Sumber: Rosen 2019, Ch. 5.1; Ch. 2.4).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis $\sum_{k=1}^k$ sehingga indeks dan batas bertabrakan.</p>
  </details>
  <details>
  <summary><h3>C. Menulis alasan pada setiap baris perhitungan</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan keterangan '(HI)', '(aljabar)', '(karena $k \ge 4$)' di setiap transformasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghasilkan bukti yang transparan dan mudah diaudit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiap pemakaian HI berlabel eksplisit.</li>
    <li>Tiap ketaksamaan memakai batas $k \ge b$ mencantumkan syaratnya.</li>
    <li>Faktorisasi ditulis cukup rinci.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keterbacaan bukti ditentukan oleh kejelasan justifikasi di setiap transisi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sisipkan frasa singkat di samping tanda '=' atau '$\le$'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $2^{k+1} = 2\cdot 2^k > 2k$ (HI) $= k + k \ge k+1$ (karena $k \ge 1$). Latihan: Tambahkan justifikasi di setiap tanda pada bukti $3^n > 2n + 1$ ($n \ge 1$)!</p>
  <h4>Batas Cakupan</h4>
  <p>Gaya penulisan tingkat dasar–menengah.</p>
  <h4>Keterkaitan</h4>
  <p>Standar mutu Bab 16. (Sumber: Hammack 2018, Ch. 10).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis deretan baris simbol tanpa menyebut di mana HI dipakai.</p>
  </details>
  <details>
  <summary><h3>D. Faktorisasi aljabar strategis saat membandingkan target $P(k+1)$</h3></summary>
  <p><strong>Catatan:</strong> Mengeluarkan faktor persekutuan $(k+1)$ lebih awal ketimbang ekspansi polinomial besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyederhanakan langkah induksi kuadrat dan kubik secara cepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tarik keluar $(k+1)$ sebelum menyamakan penyebut.</li>
    <li>Faktorkan polinomial kuadrat sisa.</li>
    <li>Bandingkan langsung dengan target.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada $\frac{k(k+1)A(k)}{d} + (k+1)B(k)$, tarik keluar $(k+1)$ terlebih dahulu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan ekspansi $(k+1)$ bila target akhir memuat $(k+1)$ di luar kurung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\frac{k(k+1)(2k+1)}{6} + (k+1)^2 = \frac{k+1}{6}(2k^2+7k+6) = \frac{(k+1)(k+2)(2k+3)}{6}$. Latihan: Terapkan pada $\frac{k^2(k+1)^2}{4} + (k+1)^3$!</p>
  <h4>Batas Cakupan</h4>
  <p>Polinomial berderajat rendah.</p>
  <h4>Keterkaitan</h4>
  <p>Menghemat waktu pada Bab 5 dan Bab 14. (Sumber: UH ICS 141, Section 5.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengekspansi ke pangkat tiga sehingga rawan salah tanda.</p>
  </details>
  <details>
  <summary><h3>E. Uji kewajaran akhir setelah menulis bukti</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa 5 poin akhir sebelum menyerahkan draf bukti induksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaudit sendiri kelengkapan draf buktinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek $P(n)$ dan domain $n \ge b$.</li>
    <li>Cek $P(b)$ pada nilai awal tepat.</li>
    <li>Cek HI sembarang $k$, target $P(k+1)$, dan kesimpulan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daftar periksa 5 poin mencegah kesalahan prosedural dasar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai centang pada kelima poin setelah menulis bukti.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika bukti $n! > 2^n$ ($n \ge 4$) malah dimulai di $n=1$ ($1 > 2$, S), Cek 2 langsung menangkapnya. Latihan: Nilai satu bukti di catatan Anda dengan 5 poin ini!</p>
  <h4>Batas Cakupan</h4>
  <p>Digunakan ulang secara lebih mendalam di Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup blok fondasi Bab 1–4. (Sumber: Rosen 2019, Ch. 5.1; Hammack 2018, Ch. 10).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap bukti selesai tanpa mengecek kesimpulan.</p>
  </details>
  <details>
  <summary><h3>F. Satu contoh lengkap beranotasi: jumlah pangkat tiga</h3></summary>
  <p><strong>Catatan:</strong> Menampilkan satu bukti model utuh lengkap dengan catatan di tiap langkah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu meniru standar kejernihan dari satu contoh model.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pernyataan: $\sum_{i=1}^n i^3 = \left(\frac{n(n+1)}{2}\right)^2$ ($n \ge 1$).</li>
    <li>Dasar $n=1$: $1^3 = 1$ dan $(1\cdot 2/2)^2 = 1$.</li>
    <li>Induksi memakai pemfaktoran awal $\frac{(k+1)^2}{4}$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bukti model menggabungkan sigma, evaluasi RK/RKn terpisah, HI, faktorisasi, dan penutup.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Salin ulang tanpa melihat catatan untuk melatih memori struktur.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\sum_{i=1}^{k+1} i^3 = \frac{k^2(k+1)^2}{4} + (k+1)^3$ (HI) $= \frac{(k+1)^2}{4}[k^2 + 4(k+1)] = \left(\frac{(k+1)(k+2)}{2}\right)^2$ (B). Latihan: Tulis versi naratif serapi itu untuk $1 + 2 + \dots + 2^n = 2^{n+1}-1$ ($n \ge 0$)!</p>
  <h4>Batas Cakupan</h4>
  <p>Satu bukti model terpadu.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan menuju Bab 5. (Sumber: Rosen 2019, Ch. 5.1; Hammack 2018, Ch. 10).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengkuadratkan penyebut $2$ menjadi $4$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Induksi pada jumlah bilangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan rumus jumlah deret hingga: aritmetika, kuadrat, ganjil, geometri, pecahan teleskopik, dan faktorial.</p>
  <details>
  <summary><h3>A. Deret aritmetika dan rumus Gauss ($1 + 2 + \dots + n$)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan $\sum_{i=1}^n i = \frac{n(n+1)}{2}$ dan variasi deret aritmetika umum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan seluruh variasi rumus jumlah aritmetika hingga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dasar: $1 + \dots + n = \frac{n(n+1)}{2}$.</li>
    <li>Variasi: $2 + 4 + \dots + 2n = n(n+1)$.</li>
    <li>Umum: $\sum_{i=1}^n (a+(i-1)d) = \frac{n}{2}[2a+(n-1)d]$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suku ke-$(k+1)$ pada deret aritmetika bersuku awal $a$ dan beda $d$ adalah $a + kd$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pakai HI, tambahkan suku ke-$(k+1)$, samakan penyebut $2$, lalu keluarkan $(k+1)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\sum_{i=1}^n (2i+1) = n(n+2)$ ($n \ge 1$). Dasar $n=1$: $3=3$ (B). Induksi: $k(k+2)+(2k+3) = k^2+4k+3 = (k+1)(k+3)$ (B). Latihan: Buktikan $\sum_{i=1}^n (4i-3) = n(2n-1)$ ($n \ge 1$)!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penurunan Gauss dengan membalik deret.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi pertama Bab 4. (Sumber: Rosen 2019, Ch. 5.1; Perepelitsa, MATH 3336 Notes).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis suku ke-$(k+1)$ masih dalam variabel $n$.</p>
  </details>
  <details>
  <summary><h3>B. Jumlah bilangan ganjil dan kuadrat sempurna</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan $1 + 3 + \dots + (2n-1) = n^2$ dan jumlah kuadrat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan langkah induksi polinomial kuadrat/kubik terfaktor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$\sum_{i=1}^n (2i-1) = n^2$.</li>
    <li>$\sum_{i=1}^n i^2 = \frac{n(n+1)(2n+1)}{6}$.</li>
    <li>$\sum_{i=0}^n (2i+1)^2 = \frac{(n+1)(2n+1)(2n+3)}{3}$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah $n$ bilangan ganjil positif pertama selalu bernilai $n^2$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Faktorkan $(k+1)$ atau $(2k+3)$ terlebih dahulu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jumlah kuadrat ganjil ($n \ge 0$): dasar $n=0$: $1=1$. Induksi: $\frac{(k+1)(2k+1)(2k+3)}{3}+(2k+3)^2 = \frac{(k+2)(2k+3)(2k+5)}{3}$ (B). Latihan: Verifikasi $\sum i^2$ untuk $n=1,2,3$ lalu buktikan langkah induksinya!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas bilangan Bernoulli.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 4.D–F. (Sumber: UH ICS 141, Section 5.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis suku terakhir $(2i+1)^2$ di $k+1$ sebagai $(2k+2)^2$.</p>
  </details>
  <details>
  <summary><h3>C. Deret geometri hingga ($\sum_{i=0}^n ar^i$)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan $\sum_{i=0}^n ar^i = \frac{a(r^{n+1}-1)}{r-1}$ ($r \neq 1, n \ge 0$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan sifat eksponen $r \cdot r^{k+1} = r^{k+2}$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat $r \neq 1$ wajib dinyatakan.</li>
    <li>Dasar $n=0$: $ar^0 = a$.</li>
    <li>Induksi: samakan penyebut $(r-1)$ lalu gabungkan suku $r^{k+1}$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $r \neq 1, n \ge 0$: $\sum_{i=0}^n ar^i = \frac{a(r^{n+1}-1)}{r-1}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Samakan penyebut $(r-1)$ dan sederhanakan $(r-1)r^{k+1} + r^{k+1} = r^{k+2}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $1 + 5 + \dots + 5^n = \frac{5^{n+1}-1}{4}$ ($n \ge 0$). Dasar $n=0$: $1=1$ (B). Induksi: $\frac{5^{k+1}-1}{4} + 5^{k+1} = \frac{5^{k+2}-1}{4}$ (B). Latihan: Buktikan $\sum_{i=0}^n 3\cdot 2^i = 3(2^{n+1}-1)$!</p>
  <h4>Batas Cakupan</h4>
  <p>Deret geometri tak hingga di cabang Kalkulus.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai di Bab 18. (Sumber: Rosen 2019, Ch. 5.1; UH ICS 141).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis $4 \cdot 5^{k+1} + 5^{k+1} = 5^{2k+2}$.</p>
  </details>
  <details>
  <summary><h3>D. Jumlah pecahan teleskopik ($\sum \frac{1}{i(i+1)}$)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan $\sum_{i=1}^n \frac{1}{i(i+1)} = \frac{n}{n+1}$ dan bentuk serumpun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memfaktorkan pembilang pecahan rasional di langkah induksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$\frac{1}{1\cdot 2} + \dots + \frac{1}{n(n+1)} = \frac{n}{n+1}$.</li>
    <li>Pembilang $k(k+2)+1 = (k+1)^2$.</li>
    <li>Variasi $\sum_{i=1}^n \frac{1}{(2i-1)(2i+1)} = \frac{n}{2n+1}$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penjumlahan pecahan dengan penyebut berurutan menghasilkan faktor yang mencoret penyebut tengah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pakai KPK penyebut, gabungkan pembilang, faktorkan, lalu coret.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\frac{k}{k+1} + \frac{1}{(k+1)(k+2)} = \frac{(k+1)^2}{(k+1)(k+2)} = \frac{k+1}{k+2}$ (B). Latihan: Buktikan $\sum_{i=1}^n \frac{1}{(2i-1)(2i+1)} = \frac{n}{2n+1}$ ($n \ge 1$)!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji konvergensi.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkaya Bab 14. (Sumber: Hammack 2018, Ch. 10).</p>
  <h4>Kesalahan umum</h4>
  <p>Salah mengalikan penyebut bersama terlalu besar.</p>
  </details>
  <details>
  <summary><h3>E. Jumlah campuran polinomial–faktorial dan eksponensial</h3></summary>
  <p><strong>Catatan:</strong> Menangani deret seperti $\sum_{i=1}^n i \cdot i! = (n+1)! - 1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai sifat $(k+1)\cdot k! = (k+1)!$ dalam induksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas $(k+1)! = (k+1)\cdot k!$.</li>
    <li>Faktorkan $(k+1)!$ keluar.</li>
    <li>Pola serupa pada $\sum i \cdot 2^i$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menarik faktor $(k+1)!$ keluar mengubah $(k+1)! + (k+1)(k+1)!$ menjadi $(k+2)!$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan konstanta tetap lalu faktorkan $(k+1)!$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\sum_{i=1}^n i\cdot i! = (n+1)! - 1$ ($n \ge 1$). Dasar $n=1$: $1=1$. Induksi: $[(k+1)! - 1] + (k+1)(k+1)! = (k+2)! - 1$ (B). Latihan: Buktikan $\sum_{i=1}^n i\cdot 2^i = (n-1)2^{n+1} + 2$!</p>
  <h4>Batas Cakupan</h4>
  <p>Pengayaan jumlah bilangan.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup Bab 5. (Sumber: Rosen 2019, Ch. 5.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis $(k+1)! + (k+1)! = (2k+2)!$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Induksi pada keterbagian</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan keterbagian sebagai ilustrasi ringkas induksi matematis — polinomial, eksponensial, dan gabungan dua pangkat.</p>
  <details>
  <summary><h3>A. Menulis definisi keterbagian di dalam hipotesis induksi</h3></summary>
  <p><strong>Catatan:</strong> Mengubah '$m$ membagi $f(k)$' menjadi $f(k) = m q$ ($q \in \mathbb{Z}$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan keterbagian menjadi substitusi aljabar bersih.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$m \mid a \iff \exists q \in \mathbb{Z}\,(a = mq)$.</li>
    <li>HI: $f(k) = mq$.</li>
    <li>Target: $f(k+1) = mq'$ dengan $q' \in \mathbb{Z}$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan bulat bukan nol $m$ membagi $f(n)$ jika ada $q \in \mathbb{Z}$ sehingga $f(n) = mq$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis HI, jabarkan $f(k+1)$, substitusikan HI, lalu faktorkan $m$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $3 \mid (4^n - 1)$ ($n \ge 0$). Dasar $n=0$: $0 = 3\cdot 0$. HI: $4^k = 3q+1$. Induksi: $4(3q+1)-1 = 3(4q+1)$ (B). Latihan: Buktikan $4 \mid (5^n - 1)$ ($n \ge 0$)!</p>
  <h4>Batas Cakupan</h4>
  <p>Teori keterbagian penuh berada di cabang Teori Bilangan.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 2.C dan Bab 3.D. (Sumber: Rosen 2019, Ch. 5.1; Perepelitsa, MATH 3336 Notes).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menegaskan $q' \in \mathbb{Z}$.</p>
  </details>
  <details>
  <summary><h3>B. Keterbagian bentuk polinomial ($n^3 - n$ dan serumpun)</h3></summary>
  <p><strong>Catatan:</strong> Ekspansi binomial $(k+1)^3$ dan sifat $k(k+1)$ genap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan keterbagian polinomial berderajat 2 atau 3.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$(k+1)^3 - (k+1) = (k^3-k) + 3k(k+1)$.</li>
    <li>$k(k+1)$ selalu genap.</li>
    <li>Gabungkan faktor $2$ dan $3$ menjadi $6$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil kali dua bilangan bulat berurutan $k(k+1)$ selalu habis dibagi $2$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ekspansikan $f(k+1)$, pisahkan $f(k)$, lalu faktorkan pembagi $m$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $6 \mid (n^3 - n)$ ($n \ge 0$). Dasar $n=0$: $0 = 6\cdot 0$. Induksi: $6q + 3k(k+1) = 6q + 6t = 6(q+t)$ (B). Latihan: Buktikan $3 \mid (n^3 + 2n)$ ($n \ge 1$)!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema kecil Fermat.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat Bab 15. (Sumber: Rosen 2019, Ch. 5.1; Perepelitsa, MATH 3336 Notes).</p>
  <h4>Kesalahan umum</h4>
  <p>Gagal melihat faktor genap di dalam $k^2 + k = k(k+1)$.</p>
  </details>
  <details>
  <summary><h3>C. Keterbagian bentuk selisih dua pangkat ($a^n - b^n$)</h3></summary>
  <p><strong>Catatan:</strong> Trik tambah-kurang suku silang agar bentuk $a^k - b^k$ muncul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan trik tambah-kurang pada $(a-b) \mid (a^n - b^n)$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$a^{k+1} - b^{k+1} = a(a^k - b^k) + (a-b)b^k$.</li>
    <li>Kedua suku kelipatan $(a-b)$.</li>
    <li>Aplikasi pada $5 \mid (7^n - 2^n)$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Identitas: $a^{k+1} - b^{k+1} = a(a^k - b^k) + (a - b)b^k$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Isolasi $a(a^k - b^k) + a b^k$ lalu gabungkan dengan $-b^{k+1}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $5 \mid (7^n - 2^n)$ ($n \ge 0$). Induksi: $7(7^k - 2^k) + 5\cdot 2^k = 5(7q + 2^k)$ (B). Latihan: Buktikan $6 \mid (7^n - 1)$ dan $3 \mid (5^n - 2^n)$!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas faktorisasi siklotomik.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas Bab 6.A. (Sumber: Rosen 2019, Ch. 5.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis $7^{k+1} - 2^{k+1} = (7-2)(7^k - 2^k)$.</p>
  </details>
  <details>
  <summary><h3>D. Keterbagian jumlah dua pangkat berpola ($7^{n+2} + 8^{2n+1}$)</h3></summary>
  <p><strong>Catatan:</strong> Penyamaan koefisien terkecil pada kombinasi dua pangkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah koefisien besar menjadi kecil + pembagi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$7^{k+3} + 8^{2k+3} = 7\cdot 7^{k+2} + 64\cdot 8^{2k+1}$.</li>
    <li>Pecah $64 = 7 + 57$.</li>
    <li>Tarik keluar $57$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $c A^k + d B^k$ ($c < d$), pecah $d = c + (d - c)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung pengali tiap pangkat lalu kurangkan pengali kecil dari besar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $57 \mid (7^{n+2} + 8^{2n+1})$ ($n \ge 0$). Dasar $n=0$: $49+8=57$. Induksi: $7(57q) + 57\cdot 8^{2k+1} = 57(7q+8^{2k+1})$ (B). Latihan: Buktikan $7 \mid (3^{2n+1} + 2^{n+2})$ ($n \ge 0$)!</p>
  <h4>Batas Cakupan</h4>
  <p>Ilustrasi aljabar tingkat menengah.</p>
  <h4>Keterkaitan</h4>
  <p>Variasi latihan Bab 15. (Sumber: Perepelitsa, MATH 3336 Notes, p. 6).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis $8^{2(k+1)+1} = 8 \cdot 8^{2k+1}$ alih-alih $64 \cdot 8^{2k+1}$.</p>
  </details>
  <details>
  <summary><h3>E. Kapan keterbagian gagal: menguji pola sebelum membuktikan</h3></summary>
  <p><strong>Catatan:</strong> Kebiasaan mengecek $n = 0, 1, 2$ sebelum menyusun induksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menolak klaim keterbagian palsu secara cepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji 3 nilai awal.</li>
    <li>Perhatikan syarat $n \ge b$.</li>
    <li>Contoh palsu: $6 \mid (2^n + 4)$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pastikan $m \mid f(n)$ benar minimal di dua nilai awal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $f(b)$ dan $f(b+1)$ terlebih dahulu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: '$5 \mid (n^2 + 1)$' ($n \ge 1$) gagal di $n=1$ ($2$), langsung terbantah! Latihan: Uji '$4 \mid (3^n + 1)$' untuk $n = 1, 2, 3$!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas klasifikasi keterbagian umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 6 dengan Bab 10. (Sumber: Rosen 2019, Ch. 5.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menghitung $k+1$ padahal klaim gagal di $n=1$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Induksi pada pertidaksamaan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas teknik membuktikan ketaksamaan dengan induksi: sifat transitif, menjaga arah tanda, serta memanfaatkan batas $k \ge b$.</p>
  <details>
  <summary><h3>A. Prinsip transitif pada rantai pertidaksamaan</h3></summary>
  <p><strong>Catatan:</strong> Memakai HI di tengah rantai tanpa harus menyamai target persis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun rantai satu arah $L(k+1) \ge \dots \ge R(k+1)$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan tanda searah sepanjang rantai.</li>
    <li>Jangan mencampur '>' dengan '<'.</li>
    <li>Pakai HI pada posisi tengah.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan transitif: jika $A \ge B$ dan $B > C$, maka $A > C$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dari sisi pertumbuhan lebih cepat, sisipkan HI, lalu kendalikan selisih sisa dengan $k \ge b$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $2^n > n$ ($n \ge 1$). Dasar $n=1$: $2 > 1$. Induksi: $2^{k+1} = 2\cdot 2^k > 2k = k+k \ge k+1$ ($k \ge 1$). Latihan: Buktikan $3^n > 2^n + 1$ ($n \ge 1$)!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memakai kalkulus turunan.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 3.D dan Bab 4.C. (Sumber: Rosen 2019, Ch. 5.1; Hammack 2018, Ch. 10).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan $A > C$ dari $A > B$ dan $C > B$.</p>
  </details>
  <details>
  <summary><h3>B. Pertumbuhan linear vs. eksponensial ($2n + 1 < 2^n$)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan tambah $+2$ dengan kali $\times 2$ mulai $n = 3$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani pertidaksamaan bertitik awal lebih besar dari $1$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gagal di $n=1, 2$; benar mulai $n=3$ ($7 < 8$).</li>
    <li>Langkah induksi: $(2k+1)+2 < 2^k + 2 < 2^k + 2^k = 2^{k+1}$.</li>
    <li>Syarat $k \ge 3$ menjamin $2 < 2^k$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Periksa apakah $f(k+1)-f(k) \le g(k+1)-g(k)$ benar untuk seluruh $k \ge b$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan selisih linear ke HI lalu bandingkan dengan $2^k$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $2n+1 < 2^n$ ($n \ge 3$). Dasar $n=3$: $7 < 8$. Induksi: $2(k+1)+1 < 2^k+2 < 2^k+2^k = 2^{k+1}$ ($k \ge 3$). Latihan: Buktikan $2n + 3 < 2^n$ ($n \ge 4$)!</p>
  <h4>Batas Cakupan</h4>
  <p>Titik awal bukan $1$ diperluas di Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Contoh klasik Rosen Ch. 5.1. (Sumber: Rosen 2019, Ch. 5.1, Example 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis $2^k + 2 < 2^{k+1}$ tanpa menyebut syarat $k \ge 3$.</p>
  </details>
  <details>
  <summary><h3>C. Pertumbuhan kuadrat vs. eksponensial ($n^2 < 2^n$ untuk $n \ge 5$)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan lemma bantu $2k+1 < 2^k$ ke dalam induksi $k^2 < 2^k$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai lemma bantu di dalam langkah induksi bertingkat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek $n=4$ ($16=16$) dan $n=5$ ($25<32$).</li>
    <li>Pecah $(k+1)^2 = k^2 + (2k+1)$.</li>
    <li>Terapkan HI dan lemma sekaligus.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ekspansi $(k+1)^2 = k^2 + (2k+1)$ memisahkan suku utama dan suku sisa yang keduanya $< 2^k$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bila HI tunggal belum cukup, kalahkan suku sisa memakai ketaksamaan bantu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $n^2 < 2^n$ ($n \ge 5$). Dasar $n=5$: $25 < 32$. Induksi: $(k+1)^2 = k^2 + (2k+1) < 2^k + 2^k = 2^{k+1}$ ($k \ge 5$). Latihan: Buktikan $(k+1)^2 \le 2k^2$ untuk $k \ge 3$!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas notasi Big-O formal.</p>
  <h4>Keterkaitan</h4>
  <p>Memakai hasil Bab 7.B. (Sumber: Rosen 2019, Ch. 5.1, Example 6).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim $2k+1 < k^2$ untuk $k = 1$ atau $k = 2$.</p>
  </details>
  <details>
  <summary><h3>D. Pertidaksamaan dengan faktorial ($2^n < n!$ untuk $n \ge 4$)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan pengali tetap $2$ dengan pengali membesar $(k+1)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan pertidaksamaan faktorial memakai $2 < k+1$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek titik awal: gagal di $n=1, 2, 3$; benar di $n=4$ ($16 < 24$).</li>
    <li>$2^{k+1} = 2\cdot 2^k < 2\cdot k! < (k+1)k! = (k+1)!$.</li>
    <li>Syarat $k! > 0$ wajib terjaga.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pastikan faktor pengali ($k!$) bernilai positif agar arah tanda '<' tidak berbalik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tarik keluar $(k+1)$ dari $(k+1)!$ lalu bandingkan dengan $2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $2^n < n!$ ($n \ge 4$). Dasar $n=4$: $16 < 24$. Induksi: $2^{k+1} < 2k! < (k+1)k! = (k+1)!$ ($k \ge 4$). Latihan: Cari $b$ terkecil agar $3^n < n!$ lalu buktikan!</p>
  <h4>Batas Cakupan</h4>
  <p>Pendekatan Stirling berada di Kombinatorika/Kalkulus.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 5.E ke ketaksamaan. (Sumber: Perepelitsa, MATH 3336 Notes, p. 4).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengecek tanda positif faktor pengali.</p>
  </details>
  <details>
  <summary><h3>E. Pertidaksamaan Bernoulli: $(1 + x)^n \ge 1 + nx$ ($x > -1$)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan ketaksamaan klasik untuk semua $x \ge -1$ dan $n \ge 0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai syarat tanda $(1+x) \ge 0$ dan $kx^2 \ge 0$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dasar $n=0$: $1 \ge 1$.</li>
    <li>Kalikan HI dengan $(1+x) \ge 0$.</li>
    <li>Buang suku tak negatif $kx^2 \ge 0$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap real $x \ge -1$ dan bulat $n \ge 0$, berlaku $(1+x)^n \ge 1 + nx$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat alasan '$1 + x \ge 0$' sebelum mengalikan kedua sisi HI.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $(1+x)^{k+1} \ge (1+x)(1+kx) = 1 + (k+1)x + kx^2 \ge 1 + (k+1)x$ (karena $kx^2 \ge 0$). Latihan: Taksir $(1{,}05)^{10}$ tanpa kalkulator memakai Bernoulli!</p>
  <h4>Batas Cakupan</h4>
  <p>Parameter $x \in \mathbb{R}$ tetap selama induksi pada $n$.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai di Bab 18. (Sumber: Hammack 2018, Ch. 10).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan HI dengan $(1+x)$ tanpa memeriksa $(1+x) \ge 0$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Induksi pada geometri</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan induksi pada objek geometris diskret: sudut poligon, diagonal, pembagian bidang oleh garis, dan ubin L.</p>
  <details>
  <summary><h3>A. Jumlah sudut dalam poligon cembung ($180^\circ(n-2)$)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan rumus sudut segi-$n$ cembung ($n \ge 3$) dengan memotong satu segitiga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan sifat segi-$(k+1)$ dari segi-$k$ ditambah segitiga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dasar $n=3$: segitiga $180^\circ$.</li>
    <li>Potong segi-$(k+1)$ dengan diagonal $V_1 V_k$.</li>
    <li>Total sudut = $180^\circ(k-2) + 180^\circ = 180^\circ(k-1)$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Diagonal antara dua titik tak bertetangga membagi poligon cembung menjadi dua poligon lebih kecil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gambar sketsa segi-$(k+1)$, isolasi satu segitiga, lalu pakai HI pada poligon sisanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Segi-4 dipotong menjadi 2 segitiga: $360^\circ = 180^\circ(4-2)$. Segi-$(k+1)$: $180^\circ(k-2)+180^\circ = 180^\circ((k+1)-2)$ (B). Latihan: Hitung jumlah sudut segi-12 cembung!</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada poligon cembung.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 2.D. (Sumber: Hammack 2018, Ch. 10).</p>
  <h4>Kesalahan umum</h4>
  <p>Menempelkan segitiga pada segi-$k$ alih-alih memotong segi-$(k+1)$.</p>
  </details>
  <details>
  <summary><h3>B. Banyak diagonal segi-$n$ cembung ($\frac{n(n-3)}{2}$)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung tepat diagonal baru saat satu titik sudut ditambahkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung penambahan diagonal tanpa menghitung ganda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dasar $n=3$: $0$ diagonal.</li>
    <li>Diagonal baru dari $V_{k+1}$: $(k-2)$ buah + $1$ sisi lama berubah jadi diagonal.</li>
    <li>$\frac{k(k-3)}{2} + (k-1) = \frac{(k+1)(k-2)}{2}$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Diagonal adalah ruas garis penghubung dua titik sudut yang tidak bersebelahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa sisi lama yang berubah status menjadi diagonal!</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari segi-4 (2 diagonal) ke segi-5: $2 + 2 + 1 = 5 = \frac{5(2)}{2}$. Latihan: Buktikan identitas aljabar $\frac{k(k-3)}{2} + (k-1) = \frac{(k+1)((k+1)-3)}{2}$!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perpotongan diagonal di dalam poligon.</p>
  <h4>Keterkaitan</h4>
  <p>Pasangan Bab 8.A. (Sumber: Hammack 2018, Ch. 10).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menghitung 1 sisi lama yang berubah jadi diagonal.</p>
  </details>
  <details>
  <summary><h3>C. Membagi bidang dengan $n$ garis dalam posisi umum</h3></summary>
  <p><strong>Catatan:</strong> Menghitung banyak daerah maksimum: $1 + \frac{n(n+1)}{2}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa garis ke-$(k+1)$ menambah $(k+1)$ daerah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Posisi umum: tak ada dua garis sejajar dan tak ada tiga garis bertemu di satu titik.</li>
    <li>Dasar $n=1$: $2$ daerah.</li>
    <li>Garis baru memotong $k$ garis lama di $k$ titik sehingga membelah $k+1$ daerah.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Garis dalam posisi umum memaksimalkan titik potong antar-garis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Titik potong baru ($k$) $\implies$ segmen pembagi ($k+1$) $\implies$ tambahan daerah ($k+1$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $n=2 \to 4$ daerah; $n=3 \to 7$ daerah. Induksi: $\left(1 + \frac{k(k+1)}{2}\right) + (k+1) = 1 + \frac{(k+1)(k+2)}{2}$ (B). Latihan: Hitung daerah maksimum untuk $10$ garis!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembagian ruang 3D.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan geometri ke Bab 5.A. (Sumber: Rosen 2019, Ch. 5.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar garis baru sejajar garis lama.</p>
  </details>
  <details>
  <summary><h3>D. Menutupi papan $2^n \times 2^n$ berlubang satu dengan ubin L</h3></summary>
  <p><strong>Catatan:</strong> Bukti tromino L dengan membagi papan menjadi 4 kuadran $2^k \times 2^k$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merekonstruksi argumen reduksi top-down papan $2^{k+1} \times 2^{k+1}$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dasar $n=1$: papan $2 \times 2$ berlubang 1 tertutup 1 ubin L.</li>
    <li>Bagi papan menjadi 4 kuadran $2^k \times 2^k$.</li>
    <li>Taruh 1 ubin L di pusat untuk melubangi 3 kuadran utuh; selesai oleh HI.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ubin L menutupi tepat 3 kotak berbentuk siku-siku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dari papan besar, bagi 4, dan pastikan setiap kuadran memenuhi syarat HI.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Papan $4 \times 4$ berlubang 1 membutuhkan $1 + 4 = 5$ ubin L ($5 \times 3 = 15 = 16 - 1$). Latihan: Berapa ubin L untuk papan $8 \times 8$ berlubang satu?</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya papan $2^n \times 2^n$.</p>
  <h4>Keterkaitan</h4>
  <p>Contoh reduksi geometri penting. (Sumber: Rosen 2019, Ch. 5.1, Example 14).</p>
  <h4>Kesalahan umum</h4>
  <p>Membatasi lubang hanya di sudut alih-alih sembarang kotak.</p>
  </details>
  <details>
  <summary><h3>E. Prinsip 'membangun turun' dari $k+1$ ke $k$ pada bukti geometri</h3></summary>
  <p><strong>Catatan:</strong> Alasan wajib memulai dari sembarang objek ukuran $(k+1)$ lalu memotongnya menjadi ukuran $k$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghindari cacat menempelkan potongan ke objek ukuran $k$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menumbuhkan objek dari $k$ berisiko tidak mencakup seluruh konfigurasi.</li>
    <li>Memotong objek $(k+1)$ menjamin keumuman.</li>
    <li>Contoh himpunan bagian $2^n$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Arah konstruksi aman: ambil sembarang objek $(k+1)$, reduksi ke $k$, pakai HI, gabungkan kembali.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Awali langkah induksi dengan 'Ambil sembarang objek ukuran $(k+1)$...'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Himpunan $S$ berukuran $k+1$, keluarkan $a$: $S \setminus \{a\}$ punya $2^k$ himpunan bagian (HI), masing-masing bisa tanpa/dengan $a$ sehingga total $2^{k+1}$. Latihan: Mengapa menempelkan segitiga gagal menjamin keumuman pada poligon?</p>
  <h4>Batas Cakupan</h4>
  <p>Induksi struktural formal berada di Buku 19.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup Bab 8. (Sumber: Perepelitsa, MATH 3336 Notes, p. 7; Hammack 2018, Ch. 10).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim sudah mencakup seluruh konfigurasi $(k+1)$ dari satu pola tempelan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Induksi pada barisan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan rumus suku ke-$n$ tertutup dari barisan yang didefinisikan satu langkah ($a_{n+1} = f(a_n)$).</p>
  <details>
  <summary><h3>A. Barisan aritmetika dan geometri yang didefinisikan satu langkah</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan $a_n = a_1 + (n-1)d$ dan $a_n = a_1 r^{n-1}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan rumus eksplisit dari rekurensi orde 1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aritmetika: $a_{n+1} = a_n + d$.</li>
    <li>Geometri: $a_{n+1} = r a_n$.</li>
    <li>Cek indeks awal $a_0$ vs. $a_1$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rekurensi orde 1 berbentuk $a_b = c$ dan $a_{n+1} = f(a_n)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji $a_b$, asumsikan rumus untuk $a_k$, lalu masukkan ke $a_{k+1} = f(a_k)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $a_0 = 5, a_{n+1} = a_n + 3 \implies a_n = 5 + 3n$. Induksi: $(5+3k)+3 = 5+3(k+1)$ (B). Latihan: Buktikan $b_n = 2\cdot 4^{n-1}$ untuk $b_1 = 2, b_{n+1} = 4b_n$!</p>
  <h4>Batas Cakupan</h4>
  <p>Rekurensi orde 2 berada di Buku 19.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan awal ke Buku 19. (Sumber: Rosen 2019, Ch. 5.1; Ch. 5.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar indeks mulai $0$ ($a_0 r^n$) dan mulai $1$ ($a_1 r^{n-1}$).</p>
  </details>
  <details>
  <summary><h3>B. Barisan linear tak homogen ($a_{n+1} = r a_n + c$)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan rumus tertutup barisan linear dengan konstanta geser $c$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi rumus seperti Menara Hanoi $H_n = 2^n - 1$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$H_1 = 1, H_{n+1} = 2H_n + 1 \implies H_n = 2^n - 1$.</li>
    <li>Substitusi HI dan kalikan $r$ masuk.</li>
    <li>Pola sama pada tabungan bulanan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Barisan $a_{n+1} = r a_n + c$ cukup memakai induksi biasa karena hanya bergantung pada $a_k$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan HI ke $a_k$, kalikan $r$, gabungkan konstanta.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $a_0 = 2, a_{n+1} = 3a_n - 2 \implies a_n = 3^n + 1$. Induksi: $3(3^k+1)-2 = 3^{k+1}+1$ (B). Latihan: Buktikan $H_n = 2^n - 1$ untuk $H_1 = 1, H_{n+1} = 2H_n + 1$!</p>
  <h4>Batas Cakupan</h4>
  <p>Metode menemukan rumus tertutup berada di Kombinatorika/Aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai di Bab 18. (Sumber: Rosen 2019, Ch. 5.1; Ch. 8.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan konstanta di dalam kurung HI dengan $r$.</p>
  </details>
  <details>
  <summary><h3>C. Membuktikan batas nilai (keterbatasan) pada barisan rekursif</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan $a_n < M$ atau $a_n \ge m$ tanpa rumus tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan keterbatasan barisan dari relasi rekurensinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$a_1 = 1, a_{n+1} = \frac{1}{2}(a_n + 4) \implies a_n < 4$.</li>
    <li>Pakai sifat fungsi naik.</li>
    <li>Dasar teorema kekonvergenan di Kalkulus.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $f$ naik lemah, $a_b < M$, dan $f(M) \le M$, maka $a_n < M$ untuk semua $n \ge b$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan batas HI ke dalam $a_{k+1} = f(a_k)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $a_1 = 2, a_{n+1} = \sqrt{a_n+6} \implies a_n < 3$. Induksi: $\sqrt{a_k+6} < \sqrt{3+6} = 3$ (B). Latihan: Buktikan $a_n < 3$ untuk $a_1 = 1, a_{n+1} = \frac{1}{3}a_n + 2$!</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema kekonvergenan ada di cabang Kalkulus.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 7 dan Bab 9. (Sumber: Hammack 2018, Ch. 10).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira wajib mencari rumus tertutup dulu untuk membuktikan batas atas.</p>
  </details>
  <details>
  <summary><h3>D. Membuktikan kemonotonan barisan ($a_n < a_{n+1}$)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan barisan selalu naik atau selalu turun dengan induksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis $P(n): a_n < a_{n+1}$ dan menurunkannya dari $k$ ke $k+1$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$P(n): a_n < a_{n+1}$.</li>
    <li>Dasar: hitung $a_1$ dan $a_2$ lalu bandingkan.</li>
    <li>Induksi: terapkan $f$ naik ke kedua sisi HI.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Barisan naik tegas memenuhi $\forall n \ge b\,(a_n < a_{n+1})$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa $a_1 < a_2$, lalu tunjukkan $a_k < a_{k+1} \implies f(a_k) < f(a_{k+1})$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $a_1 = 1, a_{n+1} = \frac{1}{2}(a_n+4)$: $a_1=1 < 2{,}5=a_2$; induksi $a_{k+2} = \frac{1}{2}(a_{k+1}+4) > \frac{1}{2}(a_k+4) = a_{k+1}$ (B). Latihan: Buktikan $a_1=5, a_{n+1}=\frac{a_n+1}{2}$ selalu turun!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memakai uji turunan.</p>
  <h4>Keterkaitan</h4>
  <p>Pasangan Bab 9.C. (Sumber: Hammack 2018, Ch. 10).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menghitung $a_2$ di langkah dasar.</p>
  </details>
  <details>
  <summary><h3>E. Menebak rumus barisan dari 4 suku awal lalu membuktikannya</h3></summary>
  <p><strong>Catatan:</strong> Alur penemuan-lalu-verifikasi: hitung $a_1..a_4$, tebak, dan buktikan induksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu berpindah dari pola empiris ke bukti deduktif penuh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung 4 suku pertama.</li>
    <li>Rumuskan dugaan $a_n$.</li>
    <li>Verifikasi dengan induksi lengkap.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tebakan pola baru menjadi kandidat $P(n)$ hingga dibuktikan oleh induksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel $(n, a_n)$, temukan pola, lalu buktikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $a_1 = 1, a_{n+1} = a_n + 2n + 1$: $1, 4, 9, 16 \to$ dugaan $a_n = n^2$. Induksi: $k^2 + 2k + 1 = (k+1)^2$ (B). Latihan: Hitung 4 suku awal $b_1 = 2, b_{n+1} = b_n + 2n$, tebak $b_n$, dan buktikan!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas interpolasi Lagrange.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup blok aplikasi Bab 5–9. (Sumber: Rosen 2019, Ch. 5.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti setelah menebak pola tanpa pembuktian induksi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Kesalahan melewatkan langkah dasar</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengaudit kesalahan paling menipu dalam induksi: langkah induksi sah tetapi langkah dasar dilewatkan, salah hitung, atau di titik lebih besar dari domain.</p>
  <details>
  <summary><h3>A. Contoh klasik: membuktikan '$n = n + 1$' tanpa langkah dasar</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan langkah induksi $k = k+1 \implies k+1 = k+2$ sah tetapi tidak menjatuhkan satu domino pun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa klaim palsu dapat memiliki langkah induksi yang benar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>HI: $k = k+1 \implies k+1 = k+2$ (benar secara hampa).</li>
    <li>Dasar $n=1$: $1 = 2$ (S).</li>
    <li>Contoh lain: $10 \mid 2^n$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Implikasi $P(k) \to P(k+1)$ bernilai B secara hampa kapan pun $P(k)$ bernilai S.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa baris langkah dasar sebelum terkesan oleh langkah induksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada '$10 \mid 2^n$', induksi $2^k = 10q \implies 2^{k+1} = 10(2q)$ valid, tetapi dasar $n=1 \to 2$ tidak habis dibagi $10$ (S). Latihan: Tunjukkan bahwa '$3 \mid 2^n$' juga punya induksi valid tetapi gagal di dasar!</p>
  <h4>Batas Cakupan</h4>
  <p>Kaitan anteseden salah telah dibahas di Buku 04.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Buku 04 dan induksi. (Sumber: Hammack 2018, Ch. 10; Rosen 2019, Ch. 5.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Percaya klaim benar hanya karena langkah induksinya mulus.</p>
  </details>
  <details>
  <summary><h3>B. Rumus jumlah deret yang 'meleset konstanta $+1$'</h3></summary>
  <p><strong>Catatan:</strong> Mengaudit klaim palsu $1 + \dots + n = \frac{n(n+1)}{2} + 1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan langkah induksi tidak bisa mendeteksi konstanta pergeseran $C$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>HI dengan $+C$ tetap lolos langkah induksi.</li>
    <li>Langkah dasar mengunci $C = 0$.</li>
    <li>Contoh uji $n(n+1)+5$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $S(n) = F(n)$ lolos langkah induksi, maka $S(n) = F(n) + C$ juga otomatis lolos langkah induksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan langkah dasar sebagai jangkar nilai konstanta $C$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $2 + \dots + 2n = n(n+1) + 5$: induksi valid, tetapi saat $n=1$, RK $= 2 \neq 7 =$ RKn (S). Latihan: Buat satu rumus jumlah palsu yang lolos induksi tetapi gagal di $n=1$!</p>
  <h4>Batas Cakupan</h4>
  <p>Peran langkah dasar sebagai jangkar.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat Bab 2 dan Bab 5. (Sumber: Rosen 2019, Ch. 5.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap langkah dasar hanyalah formalitas.</p>
  </details>
  <details>
  <summary><h3>C. Langkah dasar yang salah dihitung (aritmetika tergesa-gesa)</h3></summary>
  <p><strong>Catatan:</strong> Audit salah hitung kecil seperti $2^0 = 0$ atau $0! = 0$ pada $P(b)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menangkap salah hitung pada kasus dasar $n = 0$ atau $n = 1$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$a^0 = 1$ ($a \neq 0$), bukan $0$.</li>
    <li>$0! = 1$, bukan $0$.</li>
    <li>Hati-hati tanda minus.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Satu kesalahan hitung tunggal di langkah dasar meruntuhkan keabsahan seluruh bukti.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung ulang $P(b)$ secara eksplisit tanpa melompati pangkat atau faktorial nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Klaim '$2^n \ge 2n+1$' ($n \ge 0$): dasar $n=0$ benar ($1 \ge 1$), tetapi $n=1$ salah ($2 \not\ge 3$); rantai putus di $0 \to 1$. Latihan: Evaluasi ulang $P(0)$ dan $P(1)$ untuk $3^n \ge 3n+1$!</p>
  <h4>Batas Cakupan</h4>
  <p>Sifat eksponen dasar saja.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 2 ke Bab 16. (Sumber: Rosen 2019, Ch. 5.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis $0! = 0$ atau $2^0 = 0$.</p>
  </details>
  <details>
  <summary><h3>D. Langkah dasar benar, tetapi di titik yang lebih besar daripada domain</h3></summary>
  <p><strong>Catatan:</strong> Bahaya membuktikan $P(4)$ padahal soal meminta semua $n \ge 1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelaraskan domain kesimpulan dengan titik awal $b$ teruji.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$P(4)$ dan $k \ge 4$ tidak menjamin $P(1), P(2), P(3)$.</li>
    <li>Cek $n^2 < 2^n$ (gagal di $2, 3, 4$).</li>
    <li>Selaraskan batas.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Domain terluas yang dijamin dimulai tepat pada $b$ terkecil yang terverifikasi benar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan angka $b$ di Langkah Dasar sama dengan angka di Kesimpulan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Induksi $n^2 < 2^n$ dari $n=5$ tidak boleh menyimpulkan 'untuk semua $n \ge 1$' karena $n=4$ ($16 < 16$) salah! Latihan: Tentukan nilai $b$ terkecil agar $2n + 5 < 2^n$ berlaku!</p>
  <h4>Batas Cakupan</h4>
  <p>Dilanjutkan penuh di Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 1.D dan Bab 2.A. (Sumber: Rosen 2019, Ch. 5.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Melihat $n=4$ berhasil lalu menulis kesimpulan untuk semua $n \ge 1$.</p>
  </details>
  <details>
  <summary><h3>E. Klaim 'induksi tanpa dasar' pada domain tak terbatas ke bawah ($\mathbb{Z}$)</h3></summary>
  <p><strong>Catatan:</strong> Mengapa $\forall k \in \mathbb{Z}\,(P(k) \to P(k+1))$ tidak cukup tanpa batas bawah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan ketiadaan elemen terkecil pada $\mathbb{Z}$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$P(0)$ hanya menjangkau $0, 1, 2, \dots$.</li>
    <li>Butuh langkah mundur $P(k) \to P(k-1)$ untuk negatif.</li>
    <li>Contoh $P(n): n > 0$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Induksi biasa bertumpu pada sifat terurut baik himpunan berbatas bawah $b$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk seluruh $\mathbb{Z}$, bagi menjadi arah maju ($k \ge 0$) dan arah mundur ($k \le 0$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $P(n): 2^n > 0$ ($n \in \mathbb{Z}$): induksi maju dari $n=0$ hanya membuktikan $n \ge 0$; sisi negatif butuh $2^{k-1} = \frac{1}{2}2^k > 0$. Latihan: Jika $P(0)$ benar dan $P(k) \to P(k+1)$ sah, apakah $P(-1)$ pasti benar?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas induksi ordinal tak hingga.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan syarat domain Bab 1.C. (Sumber: Rosen 2019, Ch. 5.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan induksi maju saja untuk klaim atas seluruh $\mathbb{Z}$.</p>
  </details>
  <details>
  <summary><h3>F. Audit cepat: daftar periksa langkah dasar sebelum menyerahkan bukti</h3></summary>
  <p><strong>Catatan:</strong> Ringkasan 4 pertanyaan audit untuk mencegah jebakan Bab 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi cacat langkah dasar dalam waktu singkat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek kesesuaian $b$ dengan domain.</li>
    <li>Cek hitungan RK/RKn termasuk $0! = 1, a^0 = 1$.</li>
    <li>Cek kesamaan batas kesimpulan dan penanganan negatif bila di $\mathbb{Z}$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Empat cek ini menjamin jangkar rantai induksi kokoh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan berurutan 1 sampai 4 pada setiap bukti.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Klaim '$n^2-n+11$ prima ($n \ge 0$)' benar di $0..10$, tetapi gagal di $n=11$ ($121=11^2$). Latihan: Audit klaim '$n(n+1)$ ganjil' yang melompati $n=1$!</p>
  <h4>Batas Cakupan</h4>
  <p>Dipakai kembali di Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup Bab 10. (Sumber: Rosen 2019, Ch. 5.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis langkah dasar hanya dengan kata 'jelas benar'.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Kesalahan langkah induksi tak sah</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengaudit cacat tersembunyi di langkah induksi: paradoks kuda, penalaran melingkar, batas bantu terlalu kecil, pembagian nol, dan lompatan indeks.</p>
  <details>
  <summary><h3>A. Paradoks klasik: 'semua kuda berwarna sama'</h3></summary>
  <p><strong>Catatan:</strong> Membedah putusnya rantai di transisi $k = 1 \to 2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan ketiadaan elemen irisan saat $k = 1$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dasar $n=1$ benar.</li>
    <li>Irisan $\{K_1, \dots, K_k\}$ dan $\{K_2, \dots, K_{k+1}\}$ kosong saat $k=1$.</li>
    <li>Satu celah di $k=1$ memutus seluruh rantai.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Langkah induksi wajib berlaku untuk semua $k \ge b$ termasuk nilai terkecil $k = b$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji setiap argumen verbal pada transisi terkecil $k = b \to b+1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat $k = 1$, dua subkelompok $\{K_1\}$ dan $\{K_2\}$ beririsan di $\emptyset$, sehingga $K_1$ dan $K_2$ tidak terhubung! Latihan: Mengapa membuktikan kasus dasar $n = 2$ tidak menyelamatkan klaim ini?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori konektivitas graf.</p>
  <h4>Keterkaitan</h4>
  <p>Contoh terkenal Rosen Ch. 5.1. (Sumber: Rosen 2019, Ch. 5.1, Example 10; Hammack 2018, Ch. 10).</p>
  <h4>Kesalahan umum</h4>
  <p>Membayangkan $k = 5$ lalu mengira irisan tak kosong berlaku untuk $k = 1$.</p>
  </details>
  <details>
  <summary><h3>B. Penalaran melingkar: mengasumsikan $P(k+1)$ atau $P(n)$ untuk semua $n$</h3></summary>
  <p><strong>Catatan:</strong> Audit kalimat 'Asumsikan $P(n)$ benar untuk semua $n$'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan asumsi titik tunggal sembarang dari asumsi global.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hindari 'untuk semua $k$' di dalam HI.</li>
    <li>Hindari memakai $P(k+1)$ di dalam pembuktiannya.</li>
    <li>Bangun maju dari $P(k)$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Asumsi induksi sah bersifat satu nilai sembarang $k \ge b$, bukan seluruh domain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ganti kata 'semua $k$' di HI menjadi 'suatu bulat sembarang $k \ge b$'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Asumsikan $P(n)$ benar untuk semua $n$, maka $P(k+1)$ benar' adalah penalaran melingkar murni. Latihan: Perbaiki kalimat tersebut menjadi kalimat HI baku yang sah!</p>
  <h4>Batas Cakupan</h4>
  <p>Menghubungkan Bab 3.A dengan Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat Bab 3.A–B. (Sumber: Rosen 2019, Ch. 5.1; Perepelitsa, MATH 3336 Notes).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 'menurut HI, rumus berlaku untuk semua $n$'.</p>
  </details>
  <details>
  <summary><h3>C. Menggunakan klaim lain yang hanya benar untuk $k$ besar</h3></summary>
  <p><strong>Catatan:</strong> Deteksi ketaksamaan bantu yang gagal di $k$ kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi syarat batas seluruh ketaksamaan bantu di $k \ge b$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$k^2 \ge 2k+1$ gagal di $k=1, 2$; benar mulai $k=3$.</li>
    <li>$k+1 \le 2k$ benar mulai $k=1$.</li>
    <li>Uji tiap tanda '>' di $k=b$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Langkah induksi gagal jika memakai lemma bantu yang melanggar bahkan pada satu $k_0 \ge b$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan $k = b$ ke setiap ketaksamaan bantu yang tidak trivial.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Klaim '$2^n > n^2$' ($n \ge 1$) gagal memakai $2k+1 < k^2$ di $k=2$ ($5 \not< 4$). Latihan: Uji apakah $2k + 2 \le 2^k$ sah untuk semua $k \ge 3$!</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus audit syarat batas $k \ge b$.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 7.B–C. (Sumber: Rosen 2019, Ch. 5.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai ketaksamaan bantu tanpa menguji titik $k = b$.</p>
  </details>
  <details>
  <summary><h3>D. Cacat pembagian nol dan manipulasi tanda di langkah induksi</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi pembagian oleh $(k-b)$ atau perkalian faktor negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan asumsi tersembunyi $g(k) \neq 0$ atau $g(k) > 0$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Membagi oleh $(k-b)$ gagal tepat di $k=b$.</li>
    <li>Mengali ketaksamaan dengan faktor negatif membalik tanda.</li>
    <li>Cek tanda di seluruh $k \ge b$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembagian oleh $g(k)$ wajib $g(k) \neq 0$; perkalian ketaksamaan wajib menjaga tanda $g(k)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan $k = b$ pada setiap faktor pembagi atau pengali ketaksamaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bukti palsu '$a^n = 1$' memakai $a^{k+1} = \frac{a^k \cdot a^k}{a^{k-1}}$ gagal saat $k=0$ karena memanggil $a^{-1}$ yang belum terbukti $=1$. Latihan: Tunjukkan cacat pembagian $(k-1)$ pada bukti $n \ge 1$!</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada cacat induksi.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan Bab 7.E. (Sumber: Hammack 2018, Ch. 10).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoret faktor $(k-b)$ yang bernilai nol di $k = b$.</p>
  </details>
  <details>
  <summary><h3>E. Membuktikan $P(k) \to P(k+1)$ dengan indeks melompat tanpa dasar ganda</h3></summary>
  <p><strong>Catatan:</strong> Bahaya memanggil $P(k-1)$ di induksi biasa berdasar tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi kapan masalah membutuhkan induksi kuat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Induksi biasa hanya menyediakan $P(k)$.</li>
    <li>Memanggil $P(k-1)$ saat $k=b$ mengakses $P(b-1)$ tak terbukti.</li>
    <li>Beralih ke Buku 19.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam induksi lemah, satu-satunya hipotesis induksi yang tersedia untuk $P(k+1)$ adalah $P(k)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lingkari tiap indeks HI: jika muncul $k-1$ atau $k/2$, butuh dasar tambahan atau induksi kuat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rumus Fibonacci $F_{k+1} = F_k + F_{k-1}$ gagal bila hanya memakai satu langkah dasar $n=1$. Latihan: Apakah bukti '$n \ge 2$ adalah jumlah angka 2 atau 3' cukup dengan induksi biasa 1 dasar?</p>
  <h4>Batas Cakupan</h4>
  <p>Induksi kuat dibahas penuh di Buku 19.</p>
  <h4>Keterkaitan</h4>
  <p>Batas tegas Buku 18 vs. Buku 19. (Sumber: Rosen 2019, Ch. 5.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Diam-diam memakai HI untuk seluruh indeks $< k$ di induksi biasa.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Variabel dan indeks pada induksi</h2></summary>
<p><strong>Catatan:</strong> Bab ini merapikan pengelolaan huruf variabel ($n, k, i, j, q, x$), mencegah tabrakan huruf, dan teknik pergeseran indeks.</p>
  <details>
  <summary><h3>A. Membedakan variabel induksi ($n$) dari parameter tetap ($a, r, x$)</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan huruf mana yang naik dari $k$ ke $k+1$ dan mana yang tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis pernyataan 'induksi terhadap $n$' secara eksplisit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bernoulli: induksi pada $n$, parameter $x$ tetap.</li>
    <li>Deret geometri: induksi pada $n$, $a$ dan $r$ tetap.</li>
    <li>Selalu tulis variabel induksi di awal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Variabel induksi adalah satu huruf bulat yang bergerak $b, b+1, \dots$; huruf lainnya diperlakukan tetap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Awali dengan 'Bukti dengan induksi matematis terhadap $n$'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $(a-b) \mid (a^n - b^n)$, hanya $n$ yang diganti $k+1$ menjadi $a^{k+1}-b^{k+1}$. Latihan: Identifikasi variabel induksi dan parameter tetap pada $\sum_{i=1}^n c\cdot i = c\frac{n(n+1)}{2}$!</p>
  <h4>Batas Cakupan</h4>
  <p>Induksi ganda di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Merapikan Bab 5.C, 6.C, dan 7.E. (Sumber: Rosen 2019, Ch. 5.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Ikut mengubah parameter tetap $x$ menjadi $x+1$.</p>
  </details>
  <details>
  <summary><h3>B. Mencegah tabrakan nama variabel ($i, j, k, n, m$)</h3></summary>
  <p><strong>Catatan:</strong> Disiplin satu-huruf-satu-peran di dalam satu bukti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengganti nama variabel yang bertabrakan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$n$ untuk $P(n)$; $k$ untuk langkah induksi.</li>
    <li>$i, j$ untuk indeks sigma.</li>
    <li>$q, t$ untuk pengali keterbagian.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Satu huruf tidak boleh memikul dua makna berbeda di dalam bukti yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan $q$ atau $t$ untuk faktor keterbagian, bukan $k$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ubah '$4^k - 1 = 3k$' menjadi '$4^k - 1 = 3q$ ($q \in \mathbb{Z}$)'. Latihan: Perbaiki bentrok variabel pada '$\sum_{k=1}^k (2k-1) = k^2$'!</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus kebersihan notasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan <em>alpha-renaming</em> Buku 10. (Sumber: Hammack 2018, Ch. 10).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai $k$ sekaligus sebagai indeks pangkat dan faktor pengali.</p>
  </details>
  <details>
  <summary><h3>C. Pergeseran indeks: mengubah titik awal $b$ menjadi $0$ atau $1$</h3></summary>
  <p><strong>Catatan:</strong> Substitusi $m = n - b$ agar klaim $n \ge b$ berubah menjadi $m \ge 0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggeser batas bawah klaim secara aljabar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$m = n - b \implies n = m + b$.</li>
    <li>$Q(m) \equiv P(m+b)$ untuk $m \ge 0$.</li>
    <li>Kembalikan kesimpulan ke $n \ge b$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pergeseran $m = n - b$ memetakan $\{b, b+1, \dots\}$ satu-ke-satu ke $\{0, 1, \dots\}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ganti semua $n$ dengan $m+b$, buktikan untuk $m \ge 0$, lalu kembalikan ke $n$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $2^n > n^2$ ($n \ge 5$) menjadi $2^{m+5} > (m+5)^2$ ($m \ge 0$); dasar $m=0 \to 32 > 25$ (B). Latihan: Ubah $3 + 5 + \dots + (2n+1) = (n+1)^2 - 1$ ($n \ge 1$) ke indeks mulai $m = 0$!</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya pergeseran linear sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan Bab 13. (Sumber: Rosen 2019, Ch. 5.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggeser batas bawah sigma tanpa menggeser rumus di dalam sigma.</p>
  </details>
  <details>
  <summary><h3>D. Membaca indeks berbunyi $P(k) \to P(k+1)$ vs. $P(k-1) \to P(k)$</h3></summary>
  <p><strong>Catatan:</strong> Kesetaraan kedua format selama batas bawah $k$ disesuaikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi bukti antara format $(k \to k+1)$ dan $(k-1 \to k)$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Format 1: $\forall k \ge b\,(P(k) \to P(k+1))$.</li>
    <li>Format 2: $\forall k \ge b+1\,(P(k-1) \to P(k))$.</li>
    <li>Pilih yang paling ringkas secara aljabar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas $k \ge b+1$ menjamin $k-1$ mendarat tepat di nilai dasar $b$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Di Format 2, wajib tulis '$k \ge b+1$'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Format 2 untuk Gauss: asumsikan $1+\dots+(k-1)=\frac{(k-1)k}{2}$ ($k \ge 2$), tambah $k$ diperoleh $\frac{k(k+1)}{2}$. Latihan: Ubah bukti $2^n > n$ ($n \ge 1$) dari Format 1 ke Format 2!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas induksi lompat dua.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 3–4. (Sumber: Hammack 2018, Ch. 10).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai Format 2 dengan syarat $k \ge b$.</p>
  </details>
  <details>
  <summary><h3>E. Indeks pada jumlah yang tidak dimulai dari $1$ ($\sum_{i=m}^n$)</h3></summary>
  <p><strong>Catatan:</strong> Menangani sigma berbatas bawah $m = 0, 2, 3$ tanpa salah hitung banyak suku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis dasar dan pemisahan suku akhir untuk sigma berbatas bebas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dasar $n = m$ memuat 1 suku ($a_m$).</li>
    <li>Banyak suku dari $m$ ke $n$ adalah $n - m + 1$.</li>
    <li>Pecah $\sum_{i=m}^{k+1} = \sum_{i=m}^k + a_{k+1}$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Saat $n = m$, sigma hanya memuat satu suku tunggal $a_m$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi $n = m$ di kedua sisi rumus lebih dulu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\sum_{i=2}^n \frac{1}{i(i-1)} = \frac{n-1}{n}$ ($n \ge 2$): dasar $n=2 \to \frac{1}{2} = \frac{1}{2}$ (B). Induksi: $\frac{k-1}{k} + \frac{1}{k(k+1)} = \frac{k}{k+1}$ (B). Latihan: Berapa banyak suku pada $\sum_{i=3}^{10} i^2$ dan apa langkah dasarnya?</p>
  <h4>Batas Cakupan</h4>
  <p>Indeks bulat berurutan saja.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan ke Bab 13–14. (Sumber: Rosen 2019, Ch. 5.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung banyak suku $\sum_{i=3}^{10}$ sebagai $10 - 3 = 7$ alih-alih $8$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Induksi mulai dari bilangan selain satu</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas induksi dengan nilai awal $b = 0$, $b = 2, 3, 4, 5$, titik awal negatif, serta induksi maju-mundur atas seluruh $\mathbb{Z}$.</p>
  <details>
  <summary><h3>A. Induksi mulai dari $n = 0$ (bilangan cacah / bulat tak negatif)</h3></summary>
  <p><strong>Catatan:</strong> Menangani rumus deret geometri, pangkat, dan keterbagian yang mencakup $n = 0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi $P(0)$ dan menulis kesimpulan untuk $n \ge 0$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$2^0 + \dots + 2^n = 2^{n+1} - 1$ ($n \ge 0$).</li>
    <li>Aturan $a^0 = 1$ ($a \neq 0$) dan $0! = 1$.</li>
    <li>Asumsi HI memakai $k \ge 0$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan $\{0, 1, 2, \dots\}$ memiliki elemen terkecil $b = 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji $n=0$ dengan cermat dan tulis syarat $k \ge 0$ di langkah induksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $n! \ge 1$ ($n \ge 0$). Dasar $n=0$: $0! = 1 \ge 1$. Induksi: $(k+1)! = (k+1)k! \ge k+1 \ge 1$ ($k \ge 0$). Latihan: Buktikan $1 + 3 + \dots + 3^n = \frac{3^{n+1}-1}{2}$ ($n \ge 0$)!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konvensi $\mathbb{N}$.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 2.A dan Bab 5.C. (Sumber: Rosen 2019, Ch. 5.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Memulai langkah dasar di $n=1$ padahal soal meminta $n \ge 0$.</p>
  </details>
  <details>
  <summary><h3>B. Mencari titik awal $b$ terkecil melalui tabel uji coba</h3></summary>
  <p><strong>Catatan:</strong> Membuat tabel uji ($n = 0..6$) untuk menemukan kandidat $b$ sebelum membuktikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan sendiri titik awal $b$ yang valid.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Susun tabel $(n, \text{RK}, \text{RKn}, \text{B/S})$.</li>
    <li>Amati titik transisi S $\to$ B.</li>
    <li>Pastikan langkah induksi juga sah untuk $k \ge b$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai awal $b$ sah bila $P(b)$ benar dan rantai induksi berlaku untuk semua $k \ge b$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji $n = 0..5$ lalu verifikasi apakah langkah induksi lolos mulai $b$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $3n + 1 < 2^n$: gagal di $n=1,2,3$; benar di $n=4$ ($13 < 16$). Induksi ($k \ge 4$): $(3k+1)+3 < 2^k + 3 < 2^k + 2^k = 2^{k+1}$ (B). Latihan: Cari $b$ terkecil agar $n^2 < 3^n$ lalu buktikan!</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan fungsi dasar saja.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas Bab 7.B–D. (Sumber: Rosen 2019, Ch. 5.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti pada satu nilai kebetulan benar tanpa mengecek rantai induksi.</p>
  </details>
  <details>
  <summary><h3>C. Induksi mulai dari $b = 3$ atau $b = 4$ (geometri & kombinatorika)</h3></summary>
  <p><strong>Catatan:</strong> Kasus objek matematika yang baru terdefinisi mulai ukuran $3$ atau $4$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelaraskan batas bawah dengan definisi alami objek.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Poligon cembung: $n \ge 3$.</li>
    <li>Faktorial mengalahkan $2^n$: $n \ge 4$.</li>
    <li>Kesimpulan mengikuti batas alami.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Domain alami objek sering menetapkan $b > 1$ tanpa perlu memaksakan $n = 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sebutkan batas bawah alami di kalimat kesimpulan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $n^2 > 2n + 1$ ($n \ge 3$). Dasar $n=3$: $9 > 7$. Induksi: $(k+1)^2 > (2k+1)+(2k+1) > 2(k+1)+1$ ($k \ge 3$). Latihan: Buktikan $3n < 2^n$ ($n \ge 4$)!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas induksi pada graf umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 7 dan Bab 8. (Sumber: Hammack 2018, Ch. 10).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim bukti $n \ge 4$ juga berlaku untuk $n = 3$.</p>
  </details>
  <details>
  <summary><h3>D. Induksi mulai dari bilangan bulat negatif ($b = -2$ atau $b = -5$)</h3></summary>
  <p><strong>Catatan:</strong> Induksi maju dapat dimulai dari sembarang $b < 0$ tanpa batas atas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan induksi maju yang dimulai dari bilangan bulat negatif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Domain $\{-2, -1, 0, 1, \dots\}$ punya elemen terkecil $-2$.</li>
    <li>Hati-hati tanda negatif saat mengalikan ketaksamaan.</li>
    <li>Alternatif: geser indeks $m = n - b$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Induksi berlaku pada $\{n \in \mathbb{Z} \mid n \ge b\}$ termasuk $b < 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan asumsikan $k > 0$ ketika $k$ masih berada di rentang negatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $2n + 5 > n$ ($n \ge -4$). Dasar $n=-4$: $-3 > -4$ (B). Induksi: $(2k+5)+2 > k+2 > k+1$ (B). Latihan: Cari bilangan negatif $b$ terkecil agar $n + 6 \ge 2$ lalu buktikan!</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya induksi maju.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 10.E dan Bab 12.C. (Sumber: Rosen 2019, Ch. 5.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan $k > 0$ secara refleks saat $k$ masih bernilai negatif.</p>
  </details>
  <details>
  <summary><h3>E. Induksi berpasangan maju dan mundur untuk seluruh $\mathbb{Z}$</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan $\forall n \in \mathbb{Z}\, P(n)$ dari dasar $P(0)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membagi bukti atas $\mathbb{Z}$ menjadi rantai maju dan mundur.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dasar: buktikan $P(0)$.</li>
    <li>Maju: $\forall k \ge 0\,(P(k) \to P(k+1))$.</li>
    <li>Mundur: $\forall k \le 0\,(P(k) \to P(k-1))$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gabungan rantai maju ($n \ge 0$) dan mundur ($n \le 0$) dari $P(0)$ mencakup seluruh $\mathbb{Z}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa tiga bagian: dasar $0$, maju ($k \ge 0$), mundur ($k \le 0$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $3 \mid (n^3-n)$ ($\forall n \in \mathbb{Z}$). Dasar $n=0$: $0$. Maju: $(k^3-k)+3(k^2+k)$. Mundur: $(k^3-k)-3(k^2-k)$ (B). Latihan: Buktikan $n^2 + n$ selalu genap untuk semua $n \in \mathbb{Z}$!</p>
  <h4>Batas Cakupan</h4>
  <p>Pengayaan batas domain $\mathbb{Z}$.</p>
  <h4>Keterkaitan</h4>
  <p>Menjawab Bab 10.E. (Sumber: Rosen 2019, Ch. 5.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis langkah maju saja untuk klaim atas seluruh $\mathbb{Z}$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan induksi jumlah</h2></summary>
<p><strong>Catatan:</strong> Bab pelatihan terstruktur untuk rumus jumlah deret hingga melalui empat tingkat kesulitan.</p>
  <details>
  <summary><h3>A. Latihan tingkat dasar: deret linear dan kelipatan</h3></summary>
  <p><strong>Catatan:</strong> Melatih kecepatan menulis bukti lengkap pada deret aritmetika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuntaskan 3 soal deret linear dalam format 4 bagian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal 1: $5 + 10 + \dots + 5n = \frac{5n(n+1)}{2}$.</li>
    <li>Soal 2: $\sum_{i=1}^n (6i-1) = n(3n+2)$.</li>
    <li>Soal 3: $\sum_{i=0}^n (2i+3) = (n+1)(n+3)$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selisih satu suku linear ditambahkan langsung ke polinomial kuadrat HI.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis $P(n)$, hitung RK/RKn dasar, nyatakan HI, jabarkan $P(k+1)$, tutup kesimpulan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh jawaban Soal 2: $k(3k+2) + (6k+5) = 3k^2+8k+5 = (k+1)(3k+5)$ (B). Latihan: Selesaikan Soal 1 dan Soal 3 lengkap!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memakai rumus cepat tanpa pembuktian.</p>
  <h4>Keterkaitan</h4>
  <p>Latihan bagi Bab 5.A. (Sumber: Rosen 2019, Ch. 5.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan $n$ alih-alih $(k+1)$ pada suku terakhir.</p>
  </details>
  <details>
  <summary><h3>B. Latihan tingkat menengah: deret kuadrat dan hasil kali dua bilangan berurutan</h3></summary>
  <p><strong>Catatan:</strong> Melatih pemfaktoran awal $(k+1)$ pada deret derajat dua dan tiga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyederhanakan ekspresi kubik tanpa ekspansi penuh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal 1: $\sum_{i=1}^n i(i+1) = \frac{n(n+1)(n+2)}{3}$.</li>
    <li>Soal 2: $\sum_{i=1}^n (2i)^2 = \frac{2n(n+1)(2n+1)}{3}$.</li>
    <li>Soal 3: $\sum_{i=1}^n i(i+2) = \frac{n(n+1)(2n+7)}{6}$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menarik keluar faktor persekutuan $(k+1)$ mempersingkat aljabar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tarik keluar $(k+1)$ beserta penyebut sebelum menyederhanakan kurung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh Soal 1: $\frac{k(k+1)(k+2)}{3} + (k+1)(k+2) = \frac{(k+1)(k+2)(k+3)}{3}$ (B). Latihan: Kerjakan Soal 2 dan Soal 3!</p>
  <h4>Batas Cakupan</h4>
  <p>Polinomial derajat hingga 3.</p>
  <h4>Keterkaitan</h4>
  <p>Latihan bagi Bab 4.D dan Bab 5.B. (Sumber: UH ICS 141, Section 5.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengekspansi $(k+1)(k+2)$ terlalu awal.</p>
  </details>
  <details>
  <summary><h3>C. Latihan deret geometri dan pecahan teleskopik</h3></summary>
  <p><strong>Catatan:</strong> Menguji eksponen basis negatif dan penyamaan penyebut rasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan deret geometri berkoefisien maupun deret pecahan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal 1: $\sum_{i=0}^n 2(-3)^i = \frac{1-(-3)^{n+1}}{2}$.</li>
    <li>Soal 2: $\sum_{i=1}^n \frac{1}{i(i+1)(i+2)} = \frac{n(n+3)}{4(n+1)(n+2)}$.</li>
    <li>Soal 3: $\sum_{i=0}^n \frac{1}{2^i} = 2 - \frac{1}{2^n}$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pertahankan tanda kurung pada basis negatif $(-r)^k$ agar tanda tetap benar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek tanda minus pada tiap pangkat ganjil/genap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh Soal 3: $(2 - \frac{1}{2^k}) + \frac{1}{2^{k+1}} = 2 - \frac{1}{2^{k+1}}$ (B). Latihan: Kerjakan Soal 1 dan Soal 2!</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya jumlah hingga.</p>
  <h4>Keterkaitan</h4>
  <p>Latihan bagi Bab 5.C–D. (Sumber: Rosen 2019, Ch. 5.1; UH ICS 141).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis $(-3)^k \cdot (-3) = -3^{k+1}$.</p>
  </details>
  <details>
  <summary><h3>D. Latihan jumlah dengan indeks awal bukan $1$</h3></summary>
  <p><strong>Catatan:</strong> Ketelitian menyamakan suku awal saat batas bawah $i = 0, 2, 3$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan deret berbatas bawah bebas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal 1: $\sum_{i=0}^n (2^i + i) = 2^{n+1}-1+\frac{n(n+1)}{2}$.</li>
    <li>Soal 2: $\sum_{i=2}^n \frac{1}{i^2-1} = \frac{3}{4} - \frac{2n+1}{2n(n+1)}$.</li>
    <li>Soal 3: $\sum_{i=3}^n (2i-1) = n^2 - 4$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Langkah dasar wajib dievaluasi tepat di batas bawah sigma.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji nilai $n = m$ terlebih dahulu pada RK dan RKn.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh Soal 3: dasar $n=3$: RK $=5$, RKn $=9-4=5$ (B); induksi $(k^2-4)+(2k+1) = (k+1)^2-4$ (B). Latihan: Buktikan Soal 1 dan verifikasi Soal 2 di $n=2, 3$!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memakai substitusi ganda.</p>
  <h4>Keterkaitan</h4>
  <p>Latihan Bab 12.E dan Bab 13. (Sumber: Rosen 2019, Ch. 5.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Memulai langkah dasar Soal 3 di $n = 1$.</p>
  </details>
  <details>
  <summary><h3>E. Latihan tantangan: menebak rumus jumlah lalu membuktikannya</h3></summary>
  <p><strong>Catatan:</strong> Menemukan pola dari 4 nilai pertama lalu memverifikasinya dengan induksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan dugaan rumus tertutup dan membuktikannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tantangan 1: $\sum_{i=1}^n \frac{1}{2^i}$.</li>
    <li>Tantangan 2: $\sum_{i=1}^n (-1)^{i-1}(2i-1)$.</li>
    <li>Tantangan 3: $\sum_{i=1}^n \frac{i(i+1)}{2}$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dugaan pola baru sah setelah dibuktikan lewat induksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $S(1)..S(4)$, tebak pola, lalu jalankan bukti induksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh Tantangan 1: $\frac{1}{2}, \frac{3}{4}, \frac{7}{8}, \frac{15}{16} \implies 1 - \frac{1}{2^n}$. Induksi: $(1-\frac{1}{2^k})+\frac{1}{2^{k+1}} = 1-\frac{1}{2^{k+1}}$ (B). Latihan: Kerjakan Tantangan 3!</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya soal jumlah diskret.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup Bab 14. (Sumber: Hammack 2018, Ch. 10).</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti setelah menebak pola tanpa pembuktian.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Latihan induksi keterbagian</h2></summary>
<p><strong>Catatan:</strong> Bab latihan ini memperkuat aljabar induksi pada keterbagian (polinomial, eksponensial, dua basis pangkat, dan klaim palsu) sebagai ilustrasi ringkas.</p>
  <details>
  <summary><h3>A. Latihan keterbagian polinomial derajat 2 dan 3</h3></summary>
  <p><strong>Catatan:</strong> Pengelompokan $(k+1)^3$ dan sifat $k(k+1)$ genap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan bukti keterbagian polinomial dengan pengali bulat $q' \in \mathbb{Z}$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal 1: $2 \mid (n^2+n)$ ($n \ge 0$).</li>
    <li>Soal 2: $3 \mid (n^3-n)$ ($n \ge 0$).</li>
    <li>Soal 3: $6 \mid (n^3+5n)$ ($n \ge 1$).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Isolasi $f(k)$ dari $f(k+1)$ lalu buktikan sisanya kelipatan $m$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis HI $f(k) = mq$ ($q \in \mathbb{Z}$), faktorkan $m$ di hasil akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh Soal 3: $(k^3+5k) + 3k(k+1) + 6 = 6q + 6t + 6 = 6(q+t+1)$ (B). Latihan: Selesaikan Soal 1 dan Soal 2 lengkap!</p>
  <h4>Batas Cakupan</h4>
  <p>Teori penuh di cabang Teori Bilangan.</p>
  <h4>Keterkaitan</h4>
  <p>Latihan bagi Bab 6.B. (Sumber: Rosen 2019, Ch. 5.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengecek genapnya $k(k+1)$ sebelum menarik faktor $6$.</p>
  </details>
  <details>
  <summary><h3>B. Latihan keterbagian eksponensial satu suku utama</h3></summary>
  <p><strong>Catatan:</strong> Substitusi $a^{rk} = mq + 1$ ke dalam $a^{r(k+1)}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengerjakan keterbagian $m \mid (a^n - 1)$ dan $m \mid (a^{rn} - 1)$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal 1: $5 \mid (6^n-1)$ ($n \ge 0$).</li>
    <li>Soal 2: $8 \mid (9^n-1)$ ($n \ge 0$).</li>
    <li>Soal 3: $3 \mid (2^{2n}-1)$ ($n \ge 1$).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk $a^{r(k+1)} = a^r \cdot a^{rk}$, bukan $a \cdot a^{rk}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan $a^{rk} = mq + 1$ lalu sederhanakan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh Soal 3: $4(3q+1)-1 = 12q+3 = 3(4q+1)$ (B). Latihan: Buktikan $7 \mid (2^{3n}-1)$ ($n \ge 0$)!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji keterbagian desimal.</p>
  <h4>Keterkaitan</h4>
  <p>Latihan bagi Bab 6.A. (Sumber: Rosen 2019, Ch. 5.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis $2^{2(k+1)} = 2 \cdot 2^{2k}$ alih-alih $4 \cdot 2^{2k}$.</p>
  </details>
  <details>
  <summary><h3>C. Latihan keterbagian dua basis pangkat berbeda</h3></summary>
  <p><strong>Catatan:</strong> Trik pemecahan koefisien besar menjadi koefisien kecil + kelipatan pembagi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan keterbagian bentuk $a^n - b^n$ dan $c a^n + d b^n$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal 1: $6 \mid (8^n - 2^n)$ ($n \ge 1$).</li>
    <li>Soal 2: $11 \mid (3^{2n} + 2^{6n-5})$ ($n \ge 1$).</li>
    <li>Soal 3: $7 \mid (3^{2n+1} + 2^{n+2})$ ($n \ge 0$).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pecah pengali besar $p = q + (p - q)$ untuk memunculkan HI.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung pengali tiap pangkat lalu periksa apakah selisihnya kelipatan $m$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh Soal 3: $9\cdot 3^{2k+1} + 2\cdot 2^{k+2} = 2(7q) + 7\cdot 3^{2k+1} = 7(2q+3^{2k+1})$ (B). Latihan: Buktikan Soal 1 ($6 \mid (8^n - 2^n)$)!</p>
  <h4>Batas Cakupan</h4>
  <p>Pengayaan aljabar induksi.</p>
  <h4>Keterkaitan</h4>
  <p>Latihan bagi Bab 6.C–D. (Sumber: Perepelitsa, MATH 3336 Notes, p. 6).</p>
  <h4>Kesalahan umum</h4>
  <p>Salah memilih faktor pemecah sehingga HI tidak muncul utuh.</p>
  </details>
  <details>
  <summary><h3>D. Latihan jebakan: membedakan klaim benar dari klaim palsu</h3></summary>
  <p><strong>Catatan:</strong> Kebiasaan menguji $b, b+1, b+2$ sebelum membuktikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilah klaim yang harus dibuktikan vs. dibantah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji '$4 \mid (n^2-1)$' ($n \ge 1$): gagal di $n=2$.</li>
    <li>Uji '$2 \mid (n^2+n)$' ($n \ge 0$): benar.</li>
    <li>Uji '$3 \mid (2^n+1)$' ($n \ge 1$): gagal di $n=2$ ($5$).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada soal 'Buktikan atau bantah', uji 3 nilai awal terlebih dahulu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bila satu gagal, laporkan sebagai contoh penyangkal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: '$3 \mid (2^n+1)$' benar di $n=1$ ($3$) tetapi salah di $n=2$ ($5$), jadi klaim palsu! Latihan: Uji '$5 \mid (n^5-n)$' untuk $n=1,2,3$!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aritmetika modulo.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 6.E dan Bab 10.A. (Sumber: Hammack 2018, Ch. 10).</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti menguji di $n=1$ lalu mengira seluruh klaim benar.</p>
  </details>
  <details>
  <summary><h3>E. Latihan refleksi: memilih cara paling singkat</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan jalur substitusi tunggal vs. jalur selisih $f(k+1) - f(k)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih jalur bukti keterbagian paling ringkas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jalur 1: substitusi langsung $a^k = mq+1$.</li>
    <li>Jalur 2: selisih $f(k+1) - f(k)$.</li>
    <li>Keduanya sah.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $m \mid f(k)$ dan $m \mid (f(k+1)-f(k))$, maka $m \mid f(k+1)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung selisih $f(k+1) - f(k)$ terlebih dahulu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $5 \mid (6^n-1)$, $f(k+1)-f(k) = 5\cdot 6^k$ (langsung terlihat kelipatan 5!). Latihan: Gunakan metode selisih untuk $9 \mid (10^n-1)$ ($n \ge 0$)!</p>
  <h4>Batas Cakupan</h4>
  <p>Penutup Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan ke Bab 16. (Sumber: Rosen 2019, Ch. 5.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $m \mid (f(k+1)-f(k))$ saja cukup tanpa langkah dasar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Memeriksa bukti induksi teman</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih penelaahan sejawat (<em>peer review</em>) memakai rubrik 6 poin, uji angka $k=2$, audit bahasa, dan umpan balik konkret.</p>
  <details>
  <summary><h3>A. Rubrik audit 6 poin untuk memeriksa bukti induksi</h3></summary>
  <p><strong>Catatan:</strong> Lembar periksa standar untuk menilai setiap draf bukti induksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memberi status Sah, Cacat Kecil, atau Cacat Fatal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $P(n)$ & domain, dasar $P(b)$ tepat.</li>
    <li>HI untuk sembarang $k \ge b$.</li>
    <li>Target $P(k+1)$, alasan tiap baris, dan kesimpulan sesuai domain.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bukti induksi sah penuh hanya bila keenam butir rubrik lulus tanpa cacat fatal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai nomor rubrik yang bermasalah di samping baris terkait.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Draf menulis 'Asumsikan $1+\dots+n=\frac{n(n+1)}{2}$ benar' $\to$ [Rubrik 3] ganti ke sembarang $k \ge 1$. Latihan: Nilai satu bukti jumlah kuadrat lama Anda memakai rubrik 6 poin!</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk audit bukti dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Mengonsolidasikan Bab 4.E, 10.F, dan 11. (Sumber: Hammack 2018, Ch. 10).</p>
  <h4>Kesalahan umum</h4>
  <p>Meluluskan bukti hanya karena jawaban akhir cocok.</p>
  </details>
  <details>
  <summary><h3>B. Mendiagnosis 3 draf bukti dengan cacat tersembunyi</h3></summary>
  <p><strong>Catatan:</strong> Membedah draf dengan salah titik awal, aljabar terbalik, dan tanpa memakai HI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjuk baris cacat dan alasannya secara tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Draf 1: salah mulai $b = 1$ (seharusnya $b = 3$).</li>
    <li>Draf 2: menyamakan RK dan RKn hingga $0 = 0$.</li>
    <li>Draf 3: tidak memakai HI.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Cacat fatal menggugurkan validitas bukti; cacat redaksional menurunkan kejelasan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai lokasi $\to$ jelaskan alasan $\to$ beri 1 kalimat perbaikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh Draf 2: '$k(k+1)+2(k+1)=(k+1)(k+2) \implies 0=0$'. Perbaikan: tulis satu arah RK $= k(k+1)+2(k+1) = (k+1)(k+2) =$ RKn. Latihan: Periksa draf '$n^2+n$ ganjil' yang melompati langkah dasar!</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus cacat induksi biasa.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 3.E, 10, dan 11. (Sumber: Rosen 2019, Ch. 5.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis komentar kabur 'kurang tepat' tanpa lokasi baris.</p>
  </details>
  <details>
  <summary><h3>C. Memeriksa bukti dengan aljabar panjang (tanda dan penyebut)</h3></summary>
  <p><strong>Catatan:</strong> Trik uji angka cepat $k = 2$ pada baris sebelum dan sesudah tanda '='.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menangkap salah tanda, pangkat, dan penyebut pecahan dengan cepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Masukkan $k = 2$ ke dua sisi tanda '='.</li>
    <li>Jika nilai berbeda, pasti ada salah hitung.</li>
    <li>Hindari $k = 0$ atau $k = 1$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji substitusi $k = 2$ pasti menangkap kesalahan aljabar yang tidak identik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan $k = 2$ ke baris atas dan baris bawah lalu bandingkan angkanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji '$\frac{k(k+1)}{2} + (k+1) = \frac{k^2+k+k+1}{2}$' di $k=2$: RK $= 6$, RKn $= 4{,}5$ (berbeda $\to$ lupa kali $2$!). Latihan: Gunakan $k=2$ untuk mengecek '$2\cdot 2^k = 4^k$'!</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya verifikasi baris aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Membantu Bab 5, 14, dan 15. (Sumber: Hammack 2018, Ch. 10).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai $k = 0$ sebagai angka uji aljabar.</p>
  </details>
  <details>
  <summary><h3>D. Memeriksa kejelasan bahasa dan transisi logika</h3></summary>
  <p><strong>Catatan:</strong> Menyunting deretan rumus bisu menjadi kalimat penghubung yang jelas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan tanda '=' (persamaan) dari '$\implies$' (implikasi).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tambahkan kata 'karena', 'sehingga', 'menurut HI'.</li>
    <li>Perkenalkan simbol sebelum dipakai.</li>
    <li>Gunakan '=' hanya antara dua nilai sama.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tanda '=' hanya menghubungkan dua nilai/ekspresi sama, bukan dua kalimat proposisi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Baca bukti secara bersuara untuk mendeteksi lompatan kalimat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ubah '$P(1)=1=1=\text{benar}$' menjadi 'Untuk $n=1$, RK $=1$ dan RKn $=1$, jadi $P(1)$ benar.' Latihan: Sunting baris simbol '$3 \mid 4^k-1 = 3q \implies 4^{k+1}-1 = 3(4q+1)$' menjadi dua kalimat jelas!</p>
  <h4>Batas Cakupan</h4>
  <p>Editorial matematika dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 4.C. (Sumber: Hammack 2018, Ch. 10).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis '$P(k) = \text{benar}$' alih-alih '$P(k)$ benar'.</p>
  </details>
  <details>
  <summary><h3>E. Menulis umpan balik perbaikan yang konstruktif dan terukur</h3></summary>
  <p><strong>Catatan:</strong> Format 3 bagian: Kekuatan, Cacat Utama (beserta lokasi), dan Saran Perbaikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan komentar koreksi yang konkret dan netral.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Apresiasi bagian yang sudah sah.</li>
    <li>Tunjuk baris dan nomor rubrik.</li>
    <li>Berikan 1 contoh kalimat perbaikan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Umpan balik efektif bersifat spesifik, berbasis alasan matematis, dan mudah ditindaklanjuti.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pakai kalimat netral: 'Pada baris X, ubah ... menjadi ... karena ...'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Langkah dasar sudah rapi. Pada baris 5 tambahkan alasan *(karena $k \ge 3$)* di samping tanda $<$.' Latihan: Tulis umpan balik 3 bagian untuk bukti yang lupa kesimpulan akhir!</p>
  <h4>Batas Cakupan</h4>
  <p>Penutup Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Persiapan Bab 17–18. (Sumber: Hammack 2018, Ch. 10).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memberi nilai angka atau komentar 'perbaiki lagi'.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Soal cerita pola berulang</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan induksi pada masalah kontekstual berpola: jabat tangan, tumpukan benda, lipatan kertas, Menara Hanoi, dan perancangan soal cerita.</p>
  <details>
  <summary><h3>A. Jabat tangan antar-tamu dalam pertemuan ($\frac{n(n-1)}{2}$)</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan tamu baru ($k \to k+1$) yang berjabat tangan dengan $k$ tamu lama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan $P(n)$ dan membuktikan $\frac{n(n-1)}{2}$ dengan induksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dasar $n=1$: $0$ jabat tangan ($n=2$: $1$).</li>
    <li>Tamu ke-$(k+1)$ menambah $k$ jabat tangan.</li>
    <li>$\frac{k(k-1)}{2} + k = \frac{k(k+1)}{2}$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Banyaknya interaksi berpasangan unik pada $n$ objek adalah $\frac{n(n-1)}{2}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung tepat berapa interaksi baru dari objek ke-$(k+1)$, lalu tambahkan ke HI.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk 15 peserta: $\frac{15 \cdot 14}{2} = 105$ jabat tangan. Latihan: Tulis bukti induksi lengkap mulai dari $n = 1$ hingga $k + 1$!</p>
  <h4>Batas Cakupan</h4>
  <p>Tanpa prasyarat rumus kombinasi $\binom{n}{2}$.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi Bab 5.A. (Sumber: Rosen 2019, Ch. 5.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung tamu baru berjabat tangan dengan $(k+1)$ orang termasuk dirinya sendiri.</p>
  </details>
  <details>
  <summary><h3>B. Pola tumpukan benda (piramida, bola, dan anak tangga)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan total benda pada susunan $n$ lapis memakai induksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan lapisan ke-$(k+1)$ menjadi suku tambahan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tumpukan segitiga 2D: $\frac{n(n+1)}{2}$.</li>
    <li>Tumpukan persegi 3D: $\frac{n(n+1)(2n+1)}{6}$.</li>
    <li>Tumpukan tetrahedron: lapis ke-$i$ berisi $\frac{i(i+1)}{2}$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Total benda memenuhi $T(k+1) = T(k) + L(k+1)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung lapisan dasar dan lapisan ke-$(k+1)$ lalu gabungkan dengan HI.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 10 baris segitiga = $55$ kaleng; 5 lapis piramida persegi = $55$ kubus. Latihan: Buktikan total kursi bioskop (baris 1 = 20, tambah 2 tiap baris) untuk $n$ baris adalah $n(n+19)$!</p>
  <h4>Batas Cakupan</h4>
  <p>Tumpukan diskret teratur saja.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi Bab 5.A–B. (Sumber: Hammack 2018, Ch. 10).</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar antara total $T(n)$ dan isi satu lapisan $L(n)$.</p>
  </details>
  <details>
  <summary><h3>C. Lipatan kertas dan pembelahan potongan tali</h3></summary>
  <p><strong>Catatan:</strong> Proses pelipatgandaan $2^n$ (dan $2^n + 1$) dengan awal $n = 0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan pertumbuhan $a_n = a_0 \cdot 2^n$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lipatan kertas: $L_0 = 1, L_n = 2^n$.</li>
    <li>Pembelahan ideal: $B_n = B_0 \cdot 2^n$.</li>
    <li>Cek indeks awal $n = 0$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penggandaan konstan memenuhi $a_{k+1} = 2a_k$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Definisikan $n=0$ (sebelum proses), lalu buktikan $k \to k+1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kertas $0{,}1\text{ mm}$ dilipat $10$ kali: $0{,}1 \cdot 2^{10} = 102{,}4\text{ mm}$. Latihan: Buktikan seutas tali yang dilipat dua $n$ kali lalu digunting di tengah menghasilkan $2^n + 1$ potong!</p>
  <h4>Batas Cakupan</h4>
  <p>Model matematis ideal tanpa batas fisik.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi Bab 9.A. (Sumber: Rosen 2019, Ch. 5.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Memulai dari $n = 1$ dengan $L_1 = 1$ sehingga meleset 1 langkah.</p>
  </details>
  <details>
  <summary><h3>D. Soal cerita pembagian biaya atau langkah pemindahan (Menara Hanoi)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan $H_n = 2^n - 1$ dari $H_{k+1} = 2H_k + 1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan relasi langkah minimum Menara Hanoi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dasar $n=1$: $1 = 2^1 - 1$ langkah.</li>
    <li>Induksi: $H_k + 1 + H_k = 2H_k + 1$.</li>
    <li>Substitusi HI: $2(2^k-1)+1 = 2^{k+1}-1$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$H_n$ adalah banyak langkah pemindahan minimum yang sah untuk $n$ cakram.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pecah proses $(k+1)$ cakram menjadi 2 kali proses $k$ cakram + 1 cakram terbesar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $n=3 \to 7$ langkah; $n=5 \to 31$ langkah. Latihan: Jika 1 langkah memakan 1 detik, berapa detik untuk $n=10$ cakram?</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti keoptimalan di luar subbab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi Bab 9.B. (Sumber: Rosen 2019, Ch. 8.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa langkah $+1$ untuk cakram terbesar.</p>
  </details>
  <details>
  <summary><h3>E. Merancang satu soal cerita induksi orisinal beserta solusinya</h3></summary>
  <p><strong>Catatan:</strong> Mengubah satu pola deret menjadi soal cerita realistis lengkap dengan bukti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis skenario, $P(n)$, dan kunci berstandar rubrik Bab 16.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pilih konteks nyata (tabungan, rak, produksi).</li>
    <li>Tetapkan keadaan awal ($n=0$ atau $n=1$).</li>
    <li>Sertakan kunci jawaban lengkap.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal cerita baik menyatakan aturan perubahan $k \to k+1$ secara eksplisit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih rumus $\to$ buat cerita $\to$ uji $n=1,2,3$ $\to$ tulis bukti lengkap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabungan harian Rp10.000 naik Rp5.000/hari memberi $T_n = 2.500n(n+3)$. Dasar $n=1$: $10.000=10.000$; induksi: $2.500k(k+3)+5.000k+10.000 = 2.500(k+1)(k+4)$ (B). Latihan: Rancang 1 soal cerita deret geometri $r = 2$!</p>
  <h4>Batas Cakupan</h4>
  <p>Persiapan Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup Bab 17. (Sumber: Rosen 2019, Ch. 5.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Aturan cerita tidak tegas apakah bertambah ($+d$) atau dikali ($\times r$).</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus tabungan bertahap</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menyatukan seluruh konsep Buku 18 — langkah dasar, langkah induksi, deret aritmetika/geometri, barisan linear, Bernoulli, dan rubrik 6 poin — ke dalam kajian kasus tabungan bertahap.</p>
  <details>
  <summary><h3>A. Skema 1: tabungan tetap tanpa bunga (model barisan aritmetika)</h3></summary>
  <p><strong>Catatan:</strong> Setoran tetap $S$/bulan dengan bukti $A_n = A_0 + nS$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan $A_{n+1} = A_n + S$ dan membuktikan rumus tertutupnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Awal $n=0$: $A_0$.</li>
    <li>Rekurensi: $A_{k+1} = A_k + S$.</li>
    <li>Klaim: $A_n = A_0 + nS$ ($n \ge 0$).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model edukasi tanpa biaya admin, inflasi, dan pajak bunga.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji dasar $n=0$, nyatakan HI untuk $k \ge 0$, substitusikan ke $A_{k+1} = A_k + S$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $A_0 = \text{Rp500.000}, S = \text{Rp200.000}$/bulan $\implies A_{12} = \text{Rp2.900.000}$. Latihan: Setelah berapa bulan saldo mencapai minimal Rp5.000.000?</p>
  <h4>Batas Cakupan</h4>
  <p>Model matematika dasar; bukan nasihat keuangan.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi Bab 9.A. (Sumber: Rosen 2019, Ch. 5.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar $n=0$ (saldo awal) dengan $n=1$ (akhir bulan pertama).</p>
  </details>
  <details>
  <summary><h3>B. Skema 2: tabungan setoran meningkat tetap (deret aritmetika)</h3></summary>
  <p><strong>Catatan:</strong> Setoran bulan ke-$i$ sebesar $S + (i-1)d$ dengan total $T_n = \frac{n}{2}[2S+(n-1)d]$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan total tabungan meningkat tetap dengan induksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dasar $n=1$: $S = S$.</li>
    <li>Setoran bulan ke-$(k+1)$: $S + kd$.</li>
    <li>Induksi: $T_k + (S+kd) = \frac{k+1}{2}[2S+kd]$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pertumbuhan total bersifat kuadratik terhadap $n$ (suku $\frac{d}{2}n^2$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Samakan penyebut $2$ lalu faktorkan $(k+1)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $S = 100.000, d = 25.000, n = 12 \implies T_{12} = 6(475.000) = \text{Rp2.850.000}$. Latihan: Buktikan bila $S=50.000, d=50.000$ maka $T_n = 25.000n(n+1)$!</p>
  <h4>Batas Cakupan</h4>
  <p>Tanpa bunga majemuk.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi Bab 5.A dan 14.A. (Sumber: Rosen 2019, Ch. 5.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis setoran bulan ke-$(k+1)$ sebagai $S + (k+1)d$ alih-alih $S + kd$.</p>
  </details>
  <details>
  <summary><h3>C. Skema 3: tabungan sekali setor dengan bunga majemuk ($P_0(1+r)^n$)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan rumus bunga majemuk dan membandingkannya dengan bunga sederhana via Bernoulli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bunga majemuk $\ge$ bunga sederhana untuk $r > 0, n \ge 0$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rekurensi: $B_{k+1} = B_k(1+r)$.</li>
    <li>Bukti induksi: $B_n = P_0(1+r)^n$.</li>
    <li>Via Bernoulli: $(1+r)^n \ge 1 + nr$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bunga majemuk menghitung bunga atas pokok ditambah akumulasi bunga periode lalu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pakai HI pada $B_k(1+r)$, lalu rujuk Bab 7.E untuk perbandingan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $P_0 = \text{Rp1.000.000}, r = 1\%$/bulan, $n=12$: sederhana $\text{Rp1.120.000}$, majemuk $\approx \text{Rp1.126.825}$ (unggul $> \text{Rp6.825}$). Latihan: Buktikan $(1+r)^n > 1+nr$ untuk $r>0, n \ge 2$!</p>
  <h4>Batas Cakupan</h4>
  <p>Suku bunga diasumsikan tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi Bab 7.E dan 9.A. (Sumber: Hammack 2018, Ch. 10).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan bunga dengan $n$ alih-alih memangkatkan $(1+r)^n$.</p>
  </details>
  <details>
  <summary><h3>D. Skema 4: setoran tetap bulanan plus bunga majemuk</h3></summary>
  <p><strong>Catatan:</strong> Model $A_0 = 0, A_{k+1} = A_k(1+r) + S$ dengan bukti $A_n = S\frac{(1+r)^n - 1}{r}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan rumus nilai masa depan tabungan rutin berbunga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dasar $n=0$: $0 = 0$ (cek $n=1$: $S = S$).</li>
    <li>Induksi: $S\frac{(1+r)^k-1}{r}(1+r) + S = S\frac{(1+r)^{k+1}-1}{r}$.</li>
    <li>Hitung selisih total bunga.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus berlaku untuk setoran tetap $S$ di akhir setiap bulan dengan bunga tetap $r > 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan HI, samakan penyebut $r$, lalu sederhanakan $-(1+r)+r = -1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $S = \text{Rp200.000}, r = 1\%, n = 12$: total setor Rp2.400.000; saldo $A_{12} \approx \text{Rp2.536.501}$ (bunga $\approx \text{Rp136.501}$). Latihan: Buktikan versi setoran di <em>awal</em> bulan: $S(1+r)\frac{(1+r)^n-1}{r}$!</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan model pinjaman atau bunga mengambang.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 5.C dan 9.B. (Sumber: Rosen 2019, Ch. 5.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa faktor $(1+r)$ untuk setoran di awal bulan.</p>
  </details>
  <details>
  <summary><h3>E. Membandingkan laju pertumbuhan skema dan titik salipnya</h3></summary>
  <p><strong>Catatan:</strong> Mencari dan membuktikan titik salip $b$ saat tabungan majemuk melampaui tabungan linear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan keunggulan skema eksponensial sesudah titik salip $b$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bandingkan Skema 1 (linear) vs. Skema 3 (eksponensial).</li>
    <li>Tabel bulan ke-$n$ untuk mencari $b$.</li>
    <li>Induksi untuk $k \ge b$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pertumbuhan $(1+r)^n$ ($r>0$) selalu melampaui fungsi linear mana pun sesudah melewati $b$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cari $b$ lewat tabel lalu buktikan langkah induksi mulai $k \ge b$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: A: $100+20n$ vs. B: $100(1{,}1)^n$ (ribu rupiah): $n=14 \to 380$ vs. $380$; $n=15 \to 400 < 417{,}7$ (B unggul!). Induksi $k \ge 15$: $B_{k+1} = 1{,}1 B_k > 1{,}1 A_k \ge A_k + 40 > A_{k+1}$ (B). Latihan: Jelaskan mengapa $k \ge 15$ menjamin $0{,}1 A_k \ge 40$!</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan ilustratif.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 7.B, 13.B, dan 18.A–C. (Sumber: Rosen 2019, Ch. 5.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira skema majemuk selalu lebih besar sejak bulan ke-1.</p>
  </details>
  <details>
  <summary><h3>F. Daftar periksa penutup Buku 18 dan jembatan ke Buku 19</h3></summary>
  <p><strong>Catatan:</strong> Merangkum penguasaan induksi biasa (lemah) dan kapan beralih ke induksi kuat di Buku 19.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaudit kesiapan diri atas 18 bab Buku 18.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek template 4 bagian dan rubrik 6 poin.</li>
    <li>Cek penguasaan jumlah, keterbagian ilustratif, ketaksamaan, geometri, barisan orde 1.</li>
    <li>Jembatan ke <em>Buku 19 (Induksi Kuat & Definisi Rekursif)</em>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Induksi biasa cukup saat $P(k+1)$ hanya membutuhkan $P(k)$; selain itu beralih ke induksi kuat di Buku 19.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kerjakan uji diagnostik 3 nomor: (1) $\sum_{i=1}^n 2i = n(n+1)$, (2) $5 \mid (6^n-1)$ ($n \ge 0$), (3) cacat paradoks kuda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kunci: (1) Dasar $2=2$, induksi $k(k+1)+2(k+1)=(k+1)(k+2)$; (2) Dasar $0=5\cdot 0$, induksi $6(5q+1)-1=5(6q+1)$; (3) Saat $k=1 \to 2$, subkelompok tak beririsan. Latihan: Tulis 1 masalah buatan sendiri yang membutuhkan induksi kuat!</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Buku 18; induksi kuat dimulai di <em>Buku 19</em> dan teori keterbagian penuh berada di cabang <em>Teori Bilangan</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup resmi Buku 18. (Sumber: Rosen 2019, Ch. 5.1–5.2; Hammack 2018, Ch. 10).</p>
  <h4>Kesalahan umum</h4>
  <p>Lanjut ke Buku 19 sebelum tuntas membedakan HI tunggal dari asumsi global.</p>
  </details>
</details>

