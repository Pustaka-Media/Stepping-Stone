<h1>Linearisasi Sistem Nonlinier dan Teorema Hartman-Grobman</h1>

<h2>Daftar Bab Buku 22</h2>

<p><strong>Batas Cakupan:</strong> linearisasi sekitar titik seimbang, aproksimasi Jacobian, serta teorema Hartman-Grobman beserta lingkupnya; stabilitas Lyapunov serta metode energinya menjadi milik Buku 23, klasifikasi geometrik sistem linier menjadi milik Buku 20, medan arah serta isoklin model sebagai output interpretasi menjadi milik cabang Matematika Terapan Buku 11.</p>

<details>
<summary><h2>Bab 1: Gagasan sistem nonlinier</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan sistem persamaan diferensial otonom nonlinier beserta fenomena khas yang tidak muncul pada sistem linier, seperti titik seimbang majemuk dan ketergantungan perilaku pada kondisi awal.</p>

  <details>
  <summary><h3>A. Ruas kanan tak linier</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan sistem otonom linier dan nonlinier dari bentuk ruas kanan x&prime; = f(x, y), y&prime; = g(x, y) (Strogatz, 2015, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ciri sistem otonom: peubah waktu t tidak muncul eksplisit</li>
    <li>Suku tak linier seperti xy, x<sup>2</sup>, sin x, atau e<sup>x</sup></li>
    <li>Gugurnya prinsip superposisi pada sistem nonlinier</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sistem otonom planar berbentuk x&prime; = f(x, y), y&prime; = g(x, y) disebut nonlinier apabila f atau g memuat suku yang bukan kombinasi linier konstan dari x dan y.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa setiap suku ruas kanan: bila terdapat perkalian antarpeubah, pangkat selain 0 atau 1, atau fungsi transenden terhadap peubah keadaan, sistem bersifat nonlinier.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sistem x&prime; = y, y&prime; = &minus;sin x (pendulum) bersifat nonlinier karena suku sin x; sistem x&prime; = y, y&prime; = &minus;x bersifat linier. Latihan: tentukan apakah sistem x&prime; = x(2 &minus; y), y&prime; = y(x &minus; 1) linier atau nonlinier. (Kunci: nonlinier karena mengandung suku hasil kali xy.)</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada sistem otonom berdimensi dua dan tiga dengan fungsi f, g terdiferensialkan kontinu (C<sup>1</sup>).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi titik berangkat seluruh pembahasan linearisasi lokal hingga Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira sistem x&prime; = 2x + 3t nonlinier padahal ia linier tak otonom.</p>
  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali dua fenomena khas nonlinier: titik seimbang lebih dari satu dan ledakan solusi dalam waktu berhingga (Khalil, 2002, Bab 1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sistem linier homogen hanya memiliki satu titik seimbang terisolasi</li>
    <li>Contoh ODE skalar x&prime; = x<sup>2</sup> dengan solusi x(t) = x<sub>0</sub>/(1 &minus; x<sub>0</sub>t)</li>
    <li>Contoh sistem Lotka-Volterra dengan dua titik seimbang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keunikan global solusi sistem linier tidak berlaku bagi sistem nonlinier; kondisi awal menentukan wilayah dinamika yang berbeda.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan persamaan pemisahan peubah atau cari seluruh pasangan (x, y) pembuat f = g = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada x&prime; = x<sup>2</sup> dengan x(0) = 1, solusi x(t) = 1/(1 &minus; t) meledak menuju +&infin; saat t &rarr; 1<sup>&minus;</sup>. Latihan: tentukan waktu ledakan bila x(0) = 2. (Kunci: dari 1 &minus; 2t = 0 diperoleh t = 0,5.)</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh dibatasi untuk membangun intuisi awal tanpa membahas teori eksistensi penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan alasan mengapa analisis lokal di sekitar titik seimbang sangat penting.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan penjumlahan dua solusi khusus sebagai solusi baru pada sistem nonlinier.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji apakah suatu medan vektor planar memenuhi syarat kehalusan C<sup>1</sup> untuk menjamin ketunggalan lintasan lokal (Boyce et al., 2017, Bab 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keberadaan dan kekontinuan turunan parsial f<sub>x</sub>, f<sub>y</sub>, g<sub>x</sub>, g<sub>y</sub></li>
    <li>Konsekuensi geometris: dua lintasan berbeda di bidang fase tidak pernah berpotongan</li>
    <li>Titik singular atau akar kuadrat x<sup>1/2</sup> di x = 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Picard-Lindelöf menjamin bahwa bila f dan g bernilai C<sup>1</sup> pada domain terbuka D, tepat satu lintasan melalui setiap titik (x<sub>0</sub>, y<sub>0</sub>) di D.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung keempat turunan parsial lalu periksa titik-titik tempat penyebut nol atau fungsi tak terdiferensialkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sistem x&prime; = y, y&prime; = &minus;x &minus; x<sup>3</sup> memiliki turunan parsial kontinu di seluruh R<sup>2</sup> sehingga lintasannya tidak pernah berpotongan. Latihan: periksa apakah f(x, y) = &radic;x bernilai C<sup>1</sup> di x = 0. (Kunci: tidak, karena f<sub>x</sub> = 1/(2&radic;x) divergen di x = 0.)</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya dipakai sebagai uji kelayakan sebelum menghitung matriks Jacobian.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung keabsahan teorema Hartman-Grobman di Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap gambar dua lintasan yang tampak saling bersilangan di bidang fase mungkin terjadi pada sistem otonom C<sup>1</sup>.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum perbedaan perilaku lokal versus global pada sistem nonlinier (Perko, 2001, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat lokal berlaku pada lingkungan kecil di sekitar titik seimbang</li>
    <li>Sifat global mencakup seluruh bidang fase (misalnya siklus batas atau daerah tarikan)</li>
    <li>Posisi linearisasi sebagai alat analisis lokal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Linearisasi hanya menjamin kemiripan struktur potret fase pada bola kecil sekitar titik seimbang hiperbolik, bukan di seluruh bidang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan klaim lokal (nilai eigen Jacobian) dari klaim global (fungsi Lyapunov atau Poincaré-Bendixson).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pendulum x&prime; = y, y&prime; = &minus;sin x memiliki pusat lokal di (0, 0) dan titik pelana di (&pi;, 0), sedangkan perilaku globalnya mencakup lintasan berotasi tak hingga. Latihan: apakah linearisasi di (0, 0) cukup untuk memprediksi lintasan berotasi? (Kunci: tidak, karena rotasi bersifat global di luar lingkungan kecil.)</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus buku ini adalah analisis lokal; Lyapunov dan siklus batas dibahas di Buku 23 dan 24.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan batas cakupan buku sejak bab pembuka.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan kestabilan global seluruh bidang fase hanya dari tanda nilai eigen Jacobian di satu titik.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menyusun Jacobian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan bagian linier dan suku sisa orde tinggi pada sistem planar sederhana di sekitar (0, 0) (Boyce et al., 2017, Bab 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspansi x&prime; = ax + by + h<sub>1</sub>(x, y)</li>
    <li>Syarat suku sisa: h(x, y)/&radic;(x<sup>2</sup> + y<sup>2</sup>) &rarr; 0 saat (x, y) &rarr; (0, 0)</li>
    <li>Identifikasi langsung matriks koefisien linier</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sistem disebut hampir linier (almost linear) di titik asal bila suku sisanya tumbuh lebih lambat daripada jarak radial r = &radic;(x<sup>2</sup> + y<sup>2</sup>).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kelompokkan semua suku derajat satu ke dalam matriks A dan pisahkan suku derajat dua ke atas ke dalam h(x, y).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada x&prime; = 2x &minus; y + x<sup>2</sup>, y&prime; = x + 3y &minus; xy: bagian linier memiliki matriks [[2, &minus;1], [1, 3]], sedangkan h<sub>1</sub> = x<sup>2</sup> dan h<sub>2</sub> = &minus;xy memenuhi h/r &le; r &rarr; 0. Latihan: pisahkan bagian linier sistem x&prime; = &minus;x + y<sup>3</sup>, y&prime; = 4x &minus; 2y + x<sup>2</sup>y. (Kunci: matriks [[&minus;1, 0], [4, &minus;2]], sisa (y<sup>3</sup>, x<sup>2</sup>y).)</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada titik seimbang di asal (0, 0) sebelum pergeseran titik umum di Bab 4.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi ekspansi Taylor vektor Bab 3 dan 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan konstanta tak nol ke dalam bagian linier saat titik yang ditinjau adalah (0, 0).</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa jenis titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji definisi dasar titik seimbang (titik kritis) pada sistem planar dengan substitusi langsung (Strogatz, 2015, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik (x*, y*) disebut titik seimbang bila f(x*, y*) = 0 dan g(x*, y*) = 0</li>
    <li>Solusi konstan x(t) = x*, y(t) = y* untuk semua t</li>
    <li>Titik uji bukan seimbang menghasilkan vektor kecepatan tak nol</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Di titik seimbang, medan vektor bernilai tepat nol sehingga lintasan yang berawal di sana akan diam selamanya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan kandidat koordinat (x*, y*) ke kedua ruas kanan sekaligus; keduanya harus tepat 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk x&prime; = x &minus; y, y&prime; = x<sup>2</sup> &minus; 4: uji (2, 2) memberi x&prime; = 0 dan y&prime; = 0 (seimbang); uji (2, 0) memberi x&prime; = 2 &ne; 0 (bukan seimbang). Latihan: uji apakah (&minus;2, &minus;2) juga titik seimbang sistem tersebut. (Kunci: x&prime; = 0 dan y&prime; = 4 &minus; 4 = 0, ya, seimbang.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan berlaku untuk semua sistem otonom.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi syarat mutlak sebelum linearisasi di Bab 2 sampai Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerima titik yang hanya membuat f = 0 tanpa memeriksa g = 0.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Titik seimbang nonlinier</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih pencarian seluruh titik seimbang nyata secara sistematis menggunakan kurva nol-klin (nullcline) dan eliminasi aljabar.</p>

  <details>
  <summary><h3>A. Menyelesaikan sistem nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan seluruh titik seimbang real sistem polinomial planar melalui pemfaktoran f(x, y) = 0 dan g(x, y) = 0 (Strogatz, 2015, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan f = 0 mendefinisikan kurva x-nol-klin (gerak murni vertikal)</li>
    <li>Persamaan g = 0 mendefinisikan kurva y-nol-klin (gerak murni horizontal)</li>
    <li>Titik potong x-nol-klin dan y-nol-klin adalah titik seimbang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memfaktorkan satu persamaan menjadi beberapa cabang mencegah terlewatnya titik seimbang ketika sistem memuat dua atau lebih pasangan akar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Faktorkan persamaan termudah ke dalam kasus-kasus terpisah, lalu substitusi tiap kasus ke persamaan kedua.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sistem x&prime; = x(3 &minus; x &minus; 2y), y&prime; = y(2 &minus; x &minus; y): dari x = 0 diperoleh (0, 0) dan (0, 2); dari y = 0 diperoleh (3, 0); dari 3 &minus; x &minus; 2y = 0 dan 2 &minus; x &minus; y = 0 diperoleh y = 1, x = 1 yaitu (1, 1). Latihan: sebutkan keempat titik seimbang tersebut dalam urutan x menaik. (Kunci: (0, 0), (0, 2), (1, 1), dan (3, 0).)</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mengambil titik seimbang bernilai real.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi langkah pertama setiap soal linearisasi Bab 4 sampai Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi kedua ruas dengan x saat menyelesaikan x(3 &minus; x &minus; 2y) = 0 sehingga cabang x = 0 hilang.</p>
  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencari titik seimbang sistem transenden seperti pendulum teredam x&prime; = y, y&prime; = &minus;sin x &minus; by (Boyce et al., 2017, Bab 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dari x&prime; = 0 diperoleh y = 0</li>
    <li>Dari y&prime; = 0 diperoleh sin x = 0 atau x = k&pi; (k bilangan bulat)</li>
    <li>Pemetaan fisik: k genap posisi bawah, k ganjil posisi puncak terbalik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sistem yang memuat fungsi trigonometri dapat memiliki tak hingga banyaknya titik seimbang yang tersusun periodik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan persamaan paling sederhana terlebih dahulu (y = 0), lalu daftarkan keluarga akar trigonometri dengan indeks bulat k.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk pendulum, titik seimbang adalah (k&pi;, 0) dengan k &isin; Z: (0, 0) dan (&plusmn;2&pi;, 0) adalah posisi menggantung bawah, sedangkan (&plusmn;&pi;, 0) adalah posisi tegak atas. Latihan: tentukan semua titik seimbang sistem dalam selang &minus;&pi; &le; x &le; &pi;. (Kunci: (&minus;&pi;, 0), (0, 0), dan (&pi;, 0).)</p>

  <h4>Batas Cakupan</h4>
  <p>Kajian pendulum teredam dilanjutkan penuh di Bab 16.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan klasifikasi fisik pada Bab 11 dan 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menuliskan (0, 0) sebagai titik seimbang pendulum dan melewatkan (&pi;, 0).</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi kelengkapan akar dan menyaring akar di luar domain fisik (misalnya populasi negatif) (Khalil, 2002, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi ulang setiap pasangan (x*, y*) ke f dan g</li>
    <li>Penyaringan domain fisik x &ge; 0, y &ge; 0 pada model ekologi atau konsentrasi kimia</li>
    <li>Membedakan titik terisolasi dari garis titik seimbang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada model terapan, titik seimbang matematis bisa terletak di luar domain yang bermakna secara fisis sehingga perlu ditandai terpisah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buat dua kolom pemeriksaan: memenuhi f = g = 0 secara aljabar, dan memenuhi batasan domain fisis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sistem x&prime; = x(1 &minus; y), y&prime; = y(x &minus; 2) memiliki titik (0, 0) dan (2, 1), keduanya memenuhi x &ge; 0, y &ge; 0. Jika pada sistem lain ditemukan x* = &minus;1 untuk populasi, titik tersebut ditolak secara fisis. Latihan: cek apakah x&prime; = x &minus; y, y&prime; = 2(x &minus; y) memiliki titik seimbang terisolasi. (Kunci: tidak, seluruh garis y = x adalah titik seimbang tak terisolasi.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan difokuskan pada sistem planar.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan Bab 13A.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuang titik seimbang batas (seperti (0, 2)) padahal populasi boleh bernilai nol.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan syarat keterisolasian titik seimbang berdasarkan nilai determinan matriks Jacobian (Perko, 2001, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik seimbang terisolasi bila det J(x*, y*) &ne; 0</li>
    <li>Bila det J = 0, titik seimbang bisa berimpit, membentuk kurva, atau mengalami bifurkasi</li>
    <li>Kaitan langsung dengan teorema fungsi implisit</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Determinan Jacobian tak nol memastikan tidak ada titik seimbang lain di lingkungan cukup kecil sekitar (x*, y*).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah seluruh kurva f = 0 dan g = 0 berpotongan melintang (transversal) di titik tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sistem x&prime; = x &minus; y, y&prime; = 2(x &minus; y), Jacobian [[1, &minus;1], [2, &minus;2]] memiliki determinan 0, sesuai dengan kenyataan adanya garis penuh titik seimbang y = x. Latihan: bila dua nol-klin berpotongan tegak lurus, apakah titik seimbang tersebut terisolasi? (Kunci: ya, karena det J &ne; 0.)</p>

  <h4>Batas Cakupan</h4>
  <p>Menjadi syarat awal sebelum uji nilai eigen di Bab 5 dan 6.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan geometri nol-klin Bab 2A dengan determinan Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap det J = 0 pasti berarti titik seimbang berupa garis (padahal bisa pula titik seimbang ganda seperti x&prime; = x<sup>2</sup>).</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa jenis titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca arah medan vektor sederhana pada empat kuadran di sekitar perpotongan nol-klin (Strogatz, 2015, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanda x&prime; &gt; 0 (panah ke kanan) dan x&prime; &lt; 0 (panah ke kiri)</li>
    <li>Tanda y&prime; &gt; 0 (panah ke atas) dan y&prime; &lt; 0 (panah ke bawah)</li>
    <li>Pengujian satu titik sampel di tiap daerah</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Arah panah kasar di sekitar titik potong nol-klin langsung memberi cek kewajaran geometris atas hasil nilai eigen nantinya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih satu titik di masing-masing wilayah yang dibatasi nol-klin lalu tentukan tanda (x&prime;, y&prime;).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk x&prime; = x(3 &minus; x &minus; 2y), y&prime; = y(2 &minus; x &minus; y) di dekat (0, 0) dengan x, y kecil positif: x&prime; &approx; 3x &gt; 0 dan y&prime; &approx; 2y &gt; 0, sehingga lintasan menjauhi (0, 0) (simpul tak stabil). Latihan: tentukan arah panah di titik (2, 1) pada sistem tersebut. (Kunci: x&prime; = 2(3 &minus; 2 &minus; 2) = &minus;2 &lt; 0 dan y&prime; = 1(2 &minus; 2 &minus; 1) = &minus;1 &lt; 0, menuju kiri-bawah.)</p>

  <h4>Batas Cakupan</h4>
  <p>Metode kualitatif untuk cek cepat.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi uji aljabar Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membalik tanda x&prime; saat melintasi garis x-nol-klin.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Matriks Jacobian di titik seimbang</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyusun matriks Jacobian dari turunan parsial orde satu untuk sistem dua dan tiga peubah serta mengevaluasinya pada setiap titik seimbang.</p>

  <details>
  <summary><h3>A. Menyusun turunan parsial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan definisi matriks Jacobian J(x, y) = [[f<sub>x</sub>, f<sub>y</sub>], [g<sub>x</sub>, g<sub>y</sub>]] beserta perluasan dimensi tiganya (Boyce et al., 2017, Bab 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Baris 1 memuat turunan parsial f terhadap x lalu y</li>
    <li>Baris 2 memuat turunan parsial g terhadap x lalu y</li>
    <li>Untuk 3D, matriks berukuran 3&times;3 dengan kolom (x, y, z)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Matriks Jacobian adalah padanan multipeubah dari turunan f&prime;(x) yang menangkap kepekaan laju perubahan setiap peubah keadaan terhadap gangguan kecil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung f<sub>x</sub> dengan memperlakukan y sebagai konstanta, lalu hitung f<sub>y</sub> dengan memperlakukan x sebagai konstanta; ulangi untuk g.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk f(x, y) = x<sup>2</sup> &minus; xy dan g(x, y) = y + 3x<sup>2</sup>: J(x, y) = [[2x &minus; y, &minus;x], [6x, 1]]. Latihan: tentukan matriks Jacobian sistem x&prime; = x(2 &minus; y), y&prime; = y(x &minus; 1). (Kunci: [[2 &minus; y, &minus;x], [y, x &minus; 1]].)</p>

  <h4>Batas Cakupan</h4>
  <p>Fungsi diasumsikan C<sup>1</sup> agar semua turunan parsial ada dan kontinu.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi inti teknis Bab 4 sampai Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar posisi f<sub>y</sub> dan g<sub>x</sub> sehingga matriks Jacobian tertranspose secara keliru.</p>
  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi matriks Jacobian pada tiap titik seimbang sistem persaingan Lotka-Volterra (Strogatz, 2015, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>J(x, y) = [[3 &minus; 2x &minus; 2y, &minus;2x], [&minus;y, 2 &minus; x &minus; 2y]]</li>
    <li>Evaluasi di (0, 0) memberi [[3, 0], [0, 2]]</li>
    <li>Evaluasi di (1, 1) memberi [[&minus;1, &minus;2], [&minus;1, &minus;1]]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu matriks Jacobian simbolik J(x, y) berlaku untuk seluruh bidang, lalu cukup disubstitusikan masing-masing koordinat titik seimbang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan semua turunan parsial dalam bentuk simbolik terlebih dahulu sebelum memasukkan angka.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada (0, 2): J(0, 2) = [[3 &minus; 4, 0], [&minus;2, 2 &minus; 4]] = [[&minus;1, 0], [&minus;2, &minus;2]] (segitiga bawah, nilai eigen &minus;1 dan &minus;2). Latihan: evaluasi J pada titik seimbang keempat (3, 0). (Kunci: [[&minus;3, &minus;6], [0, &minus;1]].)</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada substitusi akurat pada tiap titik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan contoh titik seimbang Bab 2A.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung turunan parsial dari fungsi yang sudah dimasukkan angka titik seimbang (selalu menghasilkan matriks nol!).</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jejak (trace &tau;) dan determinan (&Delta;) matriks Jacobian 2&times;2 beserta kaitannya dengan nilai eigen (Perko, 2001, Bab 1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jejak &tau; = tr(J) = f<sub>x</sub> + g<sub>y</sub> = &lambda;<sub>1</sub> + &lambda;<sub>2</sub></li>
    <li>Determinan &Delta; = det(J) = f<sub>x</sub>g<sub>y</sub> &minus; f<sub>y</sub>g<sub>x</sub> = &lambda;<sub>1</sub>&lambda;<sub>2</sub></li>
    <li>Persamaan karakteristik &lambda;<sup>2</sup> &minus; &tau;&lambda; + &Delta; = 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jejak dan determinan memungkinkan klasifikasi titik seimbang secara instan tanpa harus menghitung akar kompleks.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung &tau; = a + d dan &Delta; = ad &minus; bc lalu periksa tanda &Delta;, &tau;, dan diskriminan D = &tau;<sup>2</sup> &minus; 4&Delta;.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk J(1, 1) = [[&minus;1, &minus;2], [&minus;1, &minus;1]]: &tau; = &minus;2 dan &Delta; = (&minus;1)(&minus;1) &minus; (&minus;2)(&minus;1) = 1 &minus; 2 = &minus;1. Karena &Delta; &lt; 0, nilai eigen berlawanan tanda (titik pelana). Latihan: hitung &tau; dan &Delta; untuk J(3, 0) = [[&minus;3, &minus;6], [0, &minus;1]]. (Kunci: &tau; = &minus;4, &Delta; = +3, D = 16 &minus; 12 = 4 &gt; 0.)</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus &tau; dan &Delta; berlaku khusus untuk matriks 2&times;2; untuk 3&times;3 gunakan persamaan karakteristik kubik.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi inti klasifikasi Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa tanda negatif di depan &tau;&lambda; pada &lambda;<sup>2</sup> &minus; &tau;&lambda; + &Delta; = 0.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji hubungan struktur simetri dan nol pada Jacobian terhadap kemudahan pencarian nilai eigen (Khalil, 2002, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Matriks diagonal atau segitiga memiliki nilai eigen tepat di diagonal utama</li>
    <li>Matriks dengan entri f<sub>x</sub> = &minus;g<sub>y</sub> memiliki &tau; = 0 (sistem Hamilton/konservatif)</li>
    <li>Entri f<sub>y</sub> = g<sub>x</sub> membuat matriks simetris sehingga semua nilai eigen pasti real</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengenali pola khusus Jacobian sering langsung memprediksi sifat kestabilan sebelum menyelesaikan persamaan kuadrat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Amati nol di luar diagonal dan kesamaan entri diagonal atau antidiagonal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sistem konservatif x&prime; = y, y&prime; = &minus;V&prime;(x), Jacobian adalah [[0, 1], [&minus;V&Prime;(x), 0]], sehingga &tau; = 0 selalu terpenuhi dan &Delta; = V&Prime;(x*). Latihan: jika &tau; = 0 dan &Delta; = 4, berapakah kedua nilai eigennya? (Kunci: &lambda; = &plusmn;2i, murni imajiner.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pola khusus digunakan sebagai pemeriksaan kewajaran cepat.</p>

  <h4>Keterkaitan</h4>
  <p>Membantu mengenali titik tak hiperbolik di Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan matriks dengan &Delta; = ad &minus; bc positif pasti memiliki nilai eigen bernilai real.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun ringkasan data Jacobian 2&times;2 dalam format baris (titik, J, &tau;, &Delta;, D) (Boyce et al., 2017, Bab 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Satu baris mewakili satu titik seimbang</li>
    <li>Kolom nilai &tau;, &Delta;, dan D = &tau;<sup>2</sup> &minus; 4&Delta;</li>
    <li>Menjadi draf awal tabel induk Bab 12</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Format tabulasi mencegah tercampurnya nilai Jacobian antar titik seimbang ketika sistem memiliki 3 sampai 4 titik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi kembali bahwa jumlah dua akar &lambda;<sub>1</sub> + &lambda;<sub>2</sub> tepat sama dengan &tau;.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sistem Lotka-Volterra Bab 3B: (0,0) punya (&tau;=5, &Delta;=6, D=1); (0,2) punya (&tau;=&minus;3, &Delta;=2, D=1); (3,0) punya (&tau;=&minus;4, &Delta;=3, D=4); (1,1) punya (&tau;=&minus;2, &Delta;=&minus;1, D=8). Latihan: berapa nilai D untuk (1, 1) dan apakah akarnya real? (Kunci: D = (&minus;2)<sup>2</sup> &minus; 4(&minus;1) = 8 &gt; 0, dua akar real berbeda.)</p>

  <h4>Batas Cakupan</h4>
  <p>Format digunakan ulang pada Bab 12 dan kajian kasus Bab 18.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga kerapian laporan analisis sistem multiekuilibrium.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur entri matriks dari satu titik seimbang dengan determinan dari titik seimbang lain.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Linearisasi di sekitar titik</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan sistem linier aproksimasi di sekitar titik seimbang sembarang (x*, y*) lewat pergeseran koordinat dan ekspansi Taylor orde satu.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan pergeseran koordinat u = x &minus; x*, v = y &minus; y* lalu menulis sistem linier (u&prime;, v&prime;)<sup>T</sup> = J(x*, y*)(u, v)<sup>T</sup> (Strogatz, 2015, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pergeseran koordinat membuat titik seimbang baru berada di (u, v) = (0, 0)</li>
    <li>Turunan u&prime; = x&prime; dan v&prime; = y&prime; karena x*, y* konstan</li>
    <li>Pengabaian suku Taylor orde dua ke atas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Linearisasi lokal mengganti medan vektor lengkung f(x, y) di dekat (x*, y*) dengan bidang singgungnya di titik tersebut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi x = x* + u, y = y* + v, gunakan f(x*, y*) = g(x*, y*) = 0, lalu simpan hanya suku pangkat satu dalam u dan v.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk x&prime; = x(2 &minus; y), y&prime; = y(x &minus; 1) di (1, 2): ganti x = 1 + u, y = 2 + v sehingga u&prime; = (1 + u)(&minus;v) &approx; &minus;v dan v&prime; = (2 + v)u &approx; 2u. Jadi J(1, 2) = [[0, &minus;1], [2, 0]]. Latihan: tuliskan sistem terlinearisasi dari x&prime; = x<sup>2</sup> &minus; 1, y&prime; = y + x &minus; 1 di titik (1, 0). (Kunci: u&prime; = 2u, v&prime; = u + v.)</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk gangguan kecil |u|, |v| jauh lebih kecil dari skala sistem.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 2 dan 3 menjadi bentuk persamaan diferensial siap selesai.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membuang konstanta atau lupa mengganti x menjadi x* + u sehingga muncul suku tak homogen.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa bentuk sisa Taylor R(u, v) pada fungsi C<sup>2</sup> memenuhi |R(u, v)| &le; C(u<sup>2</sup> + v<sup>2</sup>) di dekat (0, 0) (Khalil, 2002, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspansi f(x*+u, y*+v) = f<sub>x</sub>u + f<sub>y</sub>v + R<sub>1</sub>(u, v)</li>
    <li>Orde suku sisa kuadratik O(||u||<sup>2</sup>)</li>
    <li>Bukti batas galat |R(u, v)|/||u|| &rarr; 0 saat ||u|| &rarr; 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keunggulan sistem C<sup>2</sup> adalah galat aproksimasi linier menyusut sebanding kuadrat jarak dari titik seimbang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung suku Taylor orde dua (1/2)[f<sub>xx</sub>u<sup>2</sup> + 2f<sub>xy</sub>uv + f<sub>yy</sub>v<sup>2</sup>] untuk menaksir besarnya suku yang dibuang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sistem x&prime; = &minus;x + x<sup>2</sup> di (0, 0), saat |x| = 0,01 besar suku tak linier hanya 0,0001 (1% dari suku linier 0,01). Saat |x| = 0,5 besarnya sudah 50% (linearisasi mulai meleset jauh). Latihan: pada x&prime; = &minus;x + x<sup>3</sup>, berapa rasio suku tak linier terhadap linier di x = 0,1? (Kunci: 0,001/0,1 = 0,01 atau 1%.)</p>

  <h4>Batas Cakupan</h4>
  <p>Estimasi dipakai untuk memahami batas fisik validitas di Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan syarat sistem hampir linier Bab 1E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira linearisasi masih akurat ketika |u| sudah bernilai orde 1 atau mendekati titik seimbang lain.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan sistem linier hasil linearisasi menjadi bentuk kombinasi eksponensial untuk menggambarkan gerak lokal (Boyce et al., 2017, Bab 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Solusi umum u(t) = c<sub>1</sub>v<sub>1</sub>e<sup>&lambda;1t</sup> + c<sub>2</sub>v<sub>2</sub>e<sup>&lambda;2t</sup></li>
    <li>Arah vektor eigen v<sub>1</sub>, v<sub>2</sub> memberi arah masuk atau keluar lintasan di dekat titik</li>
    <li>Kembali ke peubah asli: x(t) = x* + u(t)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Vektor eigen Jacobian menunjukkan garis singgung kurva trajektori istimewa (manifol stabil dan tak stabil) di dekat titik seimbang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cari nilai eigen &lambda;<sub>1</sub>, &lambda;<sub>2</sub> dan vektor eigen v<sub>1</sub>, v<sub>2</sub> dari J(x*, y*) lalu tambahkan (x*, y*).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk u&prime; = 2u, v&prime; = &minus;3v di (1, 1): x(t) = 1 + c<sub>1</sub>e<sup>2t</sup> dan y(t) = 1 + c<sub>2</sub>e<sup>&minus;3t</sup>. Lintasan masuk sepanjang sumbu vertikal y dan keluar sepanjang sumbu horizontal x. Latihan: bila u&prime; = &minus;u, v&prime; = &minus;4v, arah mana yang meluruh paling cepat menuju (0, 0)? (Kunci: arah sumbu v karena &minus;4 lebih negatif daripada &minus;1.)</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang teori sistem linier berulang atau cacat yang sudah dibahas di Buku 20.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan tafsir geometris Bab 5 dan Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis solusi akhir sebagai x(t) = c<sub>1</sub>e<sup>&lambda;t</sup> tanpa menambahkan kembali koordinat pergeseran x*.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun alur baku empat langkah linearisasi dari sistem awal hingga prediksi kestabilan lokal (Strogatz, 2015, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: cari semua titik seimbang (f = g = 0)</li>
    <li>Langkah 2: susun matriks Jacobian simbolik J(x, y)</li>
    <li>Langkah 3: evaluasi J, &tau;, &Delta; di tiap titik; Langkah 4: uji hiperbolisitas dan klasifikasikan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Alur empat langkah ini adalah tulang punggung seluruh analisis lokal pada sistem otonom nonlinier.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan hasil tiap langkah secara terpisah agar mudah diaudit bila ada kesalahan aljabar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sistem x&prime; = y, y&prime; = x &minus; x<sup>3</sup>: titik seimbang (0, 0), (1, 0), (&minus;1, 0); J(x, y) = [[0, 1], [1 &minus; 3x<sup>2</sup>, 0]]; di (0, 0) &Delta; = &minus;1 (pelana); di (&plusmn;1, 0) &tau; = 0, &Delta; = 2 (pusat linier, perlu uji nonlinier). Latihan: sebutkan nilai &Delta; pada titik (1, 0) tersebut. (Kunci: &minus;(1 &minus; 3) = +2.)</p>

  <h4>Batas Cakupan</h4>
  <p>Alur baku diterapkan kembali di Bab 14–18.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 2, 3, dan 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung melompat ke nilai eigen sebelum memverifikasi f(x*, y*) = g(x*, y*) = 0.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menyusun Jacobian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melinearkan sistem polinomial dengan titik seimbang bukan nol melalui substitusi langsung x = x* + u (Perko, 2001, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan dua cara: substitusi x = x* + u vs rumus turunan parsial J(x*, y*)</li>
    <li>Keduanya harus menghasilkan matriks linier yang tepat sama</li>
    <li>Contoh sistem x&prime; = x<sup>2</sup> &minus; y, y&prime; = x &minus; y<sup>2</sup> di (1, 1)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mencocokkan hasil substitusi langsung dengan evaluasi matriks Jacobian adalah cara verifikasi ganda paling ampuh terhadap salah hitung.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung J(1, 1) lewat turunan parsial, lalu periksa ulang koefisien u dan v pada ekspansi (1 + u)<sup>2</sup> &minus; (1 + v).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>J(x, y) = [[2x, &minus;1], [1, &minus;2y]], sehingga J(1, 1) = [[2, &minus;1], [1, &minus;2]]. Uji substitusi: u&prime; = (1 + 2u + u<sup>2</sup>) &minus; (1 + v) = 2u &minus; v + u<sup>2</sup>; v&prime; = (1 + u) &minus; (1 + 2v + v<sup>2</sup>) = u &minus; 2v &minus; v<sup>2</sup> (identik!). Latihan: tentukan &tau; dan &Delta; pada J(1, 1). (Kunci: &tau; = 0 dan &Delta; = &minus;4 + 1 = &minus;3, titik pelana.)</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada titik seimbang sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan ketelitian aljabar sebelum Bab 13 dan 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menurunkan suku kuadrat &minus;y<sup>2</sup> sehingga menuliskan &minus;2y menjadi +2y.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa jenis titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa keakuratan pergeseran koordinat dengan menguji bahwa (u, v) = (0, 0) memenuhi u&prime; = v&prime; = 0 (Boyce et al., 2017, Bab 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bila muncul suku konstan tak nol setelah substitusi, titik (x*, y*) bukan titik seimbang</li>
    <li>Konstanta hanya muncul karena salah akar atau salah hitung aljabar</li>
    <li>Uji nol wajib sebelum membaca matriks A</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sistem hasil pergeseran sekitar titik seimbang yang benar tidak boleh pernah mengandung suku konstan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan u = 0, v = 0 ke persamaan (u&prime;, v&prime;); pastikan kedua hasilnya tepat nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika seseorang keliru menguji (1, 0) pada x&prime; = x<sup>2</sup> &minus; y, y&prime; = x &minus; y<sup>2</sup>, substitusi menghasilkan u&prime; = 1 + 2u + u<sup>2</sup> &minus; v (ada konstanta 1!), langsung membuktikan (1, 0) bukan titik seimbang. Latihan: apakah (0, 0) titik seimbang sistem tersebut? (Kunci: ya, karena u&prime; = &minus;v + u<sup>2</sup> dan v&prime; = u &minus; v<sup>2</sup> bebas konstanta.)</p>

  <h4>Batas Cakupan</h4>
  <p>Digunakan sebagai pengaman kesalahan Bab 13A.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi protokol pemeriksaan Bab 1F.</p>

  <h4>Kesalahan umum</h4>
  <p>Tetap mengabaikan konstanta sisa dan membaca matriks [[2, &minus;1], [1, 0]] dari titik bukan seimbang.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Klasifikasi titik hasil linearisasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum pemetaan lengkap nilai eigen Jacobian (&tau;, &Delta;, D) ke jenis titik seimbang linier: simpul, pelana, spiral, dan pusat.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasikan seluruh titik hiperbolik planar berdasarkan tanda &Delta;, &tau;, dan diskriminan D = &tau;<sup>2</sup> &minus; 4&Delta; (Strogatz, 2015, Bab 5 & 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>&Delta; &lt; 0: titik pelana (saddle), selalu tak stabil</li>
    <li>&Delta; &gt; 0 dan &tau; &lt; 0: stabil asimptotik (simpul bila D &ge; 0, spiral bila D &lt; 0)</li>
    <li>&Delta; &gt; 0 dan &tau; &gt; 0: tak stabil (simpul bila D &ge; 0, spiral bila D &lt; 0)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bidang (&tau;, &Delta;) dengan parabola batas D = &tau;<sup>2</sup> &minus; 4&Delta; = 0 memetakan seluruh jenis dinamika linier 2D dalam satu gambar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek &Delta; terlebih dahulu: bila negatif langsung pelana; bila positif cek tanda &tau; lalu tanda D = &tau;<sup>2</sup> &minus; 4&Delta;.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>J = [[&minus;1, 2], [&minus;2, &minus;1]] memberi &tau; = &minus;2 &lt; 0, &Delta; = 1 &minus; (&minus;4) = 5 &gt; 0, D = 4 &minus; 20 = &minus;16 &lt; 0, sehingga berupa spiral stabil (nilai eigen &minus;1 &plusmn; 2i). Latihan: klasifikasikan titik dengan &tau; = 4, &Delta; = 3. (Kunci: D = 16 &minus; 12 = 4 &gt; 0, &Delta; &gt; 0, &tau; &gt; 0, sehingga simpul tak stabil.)</p>

  <h4>Batas Cakupan</h4>
  <p>Kasus batas (&Delta; = 0 atau &tau; = 0 dengan &Delta; &gt; 0) diolah khusus di Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Meneruskan hasil &tau; dan &Delta; dari Bab 3C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan spiral stabil saat &Delta; &gt; 0 dan &tau; &gt; 0 akibat tertukar tanda &tau;.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai eigen eksplisit untuk memverifikasi ulang klasifikasi dari bidang (&tau;, &Delta;) (Boyce et al., 2017, Bab 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus kuadrat &lambda; = (&tau; &plusmn; &radic;D)/2</li>
    <li>Pemeriksaan bagian real Re(&lambda;<sub>1</sub>) dan Re(&lambda;<sub>2</sub>)</li>
    <li>Penggolongan kestabilan: kedua Re(&lambda;) &lt; 0 stabil asimptotik; ada Re(&lambda;) &gt; 0 tak stabil</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menghitung akar secara langsung memastikan tanda bagian real tidak tertukar dan memberi laju peluruhan atau frekuensi sudut osilasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung &lambda;<sub>1,2</sub> = (&tau; &plusmn; &radic;(&tau;<sup>2</sup> &minus; 4&Delta;))/2 lalu cocokkan jumlahnya dengan &tau; dan hasil kalinya dengan &Delta;.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk &tau; = &minus;2, &Delta; = 5: &lambda; = (&minus;2 &plusmn; &radic;&minus;16)/2 = &minus;1 &plusmn; 2i. Bagian real &minus;1 memberi peluruhan e<sup>&minus;t</sup>; bagian imajiner &plusmn;2 memberi osilasi berperiode T = 2&pi;/2 = &pi;. Latihan: hitung nilai eigen untuk &tau; = &minus;2, &Delta; = &minus;1. (Kunci: &minus;1 &plusmn; &radic;2, yakni &approx; 0,414 dan &minus;2,414; titik pelana.)</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada verifikasi matriks 2&times;2.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi cek silang langsung untuk Bab 5A.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan pembagi 2 pada rumus kuadrat sehingga menulis bagian real &tau; alih-alih &tau;/2.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali perbedaan kasus tepi yang rentan terhadap suku tak linier: pusat (&tau; = 0, &Delta; &gt; 0), simpul bintang/cacat (D = 0), dan tak terisolasi (&Delta; = 0) (Perko, 2001, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pusat linier (Re(&lambda;) = 0) dapat berubah menjadi spiral stabil atau tak stabil akibat suku orde tinggi</li>
    <li>Simpul cacat/bintang (D = 0) dapat berubah menjadi spiral atau tetap simpul tetapi kestabilannya tidak berubah bila &tau; &ne; 0</li>
    <li>Kasus &Delta; = 0 memiliki nilai eigen 0 (bukan hiperbolik)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiga kategori berisiko berbeda drastis: hanya kasus yang memiliki Re(&lambda;) = 0 (pusat atau &Delta; = 0) yang dapat berubah kestabilannya oleh suku nonlinier.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai setiap titik yang berada tepat di sumbu &tau; = 0, sumbu &Delta; = 0, atau parabola D = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sistem x&prime; = &minus;y + &mu;x(x<sup>2</sup> + y<sup>2</sup>), y&prime; = x + &mu;y(x<sup>2</sup> + y<sup>2</sup>) memiliki J(0, 0) = [[0, &minus;1], [1, 0]] (pusat linier untuk semua &mu;), tetapi pada koordinat polar r&prime; = &mu;r<sup>3</sup> sehingga menjadi spiral stabil bila &mu; &lt; 0 dan tak stabil bila &mu; &gt; 0. Latihan: jika &tau; = &minus;4, &Delta; = 4 (D = 0), apakah kestabilannya terjamin? (Kunci: ya, tetap stabil asimptotik karena Re(&lambda;) = &minus;2 &lt; 0.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pengolahan mendalam contoh tak hiperbolik dilanjutkan di Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar langsung bagi teorema Hartman-Grobman Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap D = 0 membuat kestabilan tak dapat ditentukan padahal Re(&lambda;) = &tau;/2 &ne; 0.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun kunci klasifikasi ringkas yang menyandingkan syarat (&tau;, &Delta;, D), tanda Re(&lambda;), dan kepekaan terhadap suku nonlinier (Strogatz, 2015, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom kuat/hiperbolik (robust): pelana, simpul, spiral</li>
    <li>Kolom batas tipe tetapi stabil kuat: simpul bintang/cacat (&tau; &ne; 0, D = 0)</li>
    <li>Kolom rapuh (non-hiperbolik): pusat dan kasus &Delta; = 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memisahkan kasus kuat dan kasus rapuh langsung memberi tahu kapan kita boleh berhenti pada Jacobian dan kapan harus beralih ke Lyapunov (Buku 23).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tanda bintang (*) pada setiap titik non-hiperbolik di laporan akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari empat titik Lotka-Volterra Bab 3B, seluruhnya hiperbolik (&Delta; &ne; 0 dan &tau; &ne; 0), sehingga klasifikasi Jacobian sudah final secara lokal. Latihan: sebutkan dua jenis titik yang kestabilan asimptotiknya tidak terpengaruh suku nonlinier kecil. (Kunci: simpul stabil dan spiral stabil.)</p>

  <h4>Batas Cakupan</h4>
  <p>Klasifikasi lokal berlaku untuk sistem C<sup>1</sup>.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi struktur kolom tabel Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan semua titik non-hiperbolik dengan titik tak stabil.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa jenis titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan arah rotasi spiral (searah atau berlawanan jarum jam) dari satu evaluasi medan vektor di titik uji (Boyce et al., 2017, Bab 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai eigen kompleks hanya memberi kestabilan, bukan arah putaran</li>
    <li>Evaluasi (x&prime;, y&prime;) di titik (1, 0) dalam koordinat pergeseran (u, v)</li>
    <li>Jika v&prime;(1, 0) &gt; 0 berlawanan jarum jam; jika v&prime;(1, 0) &lt; 0 searah jarum jam</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tanda entri kiri-bawah g<sub>x</sub> pada matriks Jacobian J langsung menentukan arah putaran lintasan spiral di dekat titik seimbang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi (u, v) = (1, 0) ke u&prime; = au + bv, v&prime; = cu + dv; perhatikan tanda v&prime; = c.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk J = [[&minus;1, 2], [&minus;2, &minus;1]], di (u, v) = (1, 0) diperoleh (u&prime;, v&prime;) = (&minus;1, &minus;2), sehingga lintasan bergerak ke bawah dan masuk: spiral stabil searah jarum jam. Latihan: tentukan arah putaran spiral J = [[&minus;1, &minus;3], [3, &minus;1]]. (Kunci: di (1, 0) diperoleh v&prime; = +3 &gt; 0, berlawanan jarum jam.)</p>

  <h4>Batas Cakupan</h4>
  <p>Metode cepat berlaku untuk semua spiral dan pusat linier.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi sketsa potret fase Bab 11 dan 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira tanda bagian imajiner +2i atau &minus;2i menentukan arah rotasi (karena keduanya selalu berpasangan konjugat!).</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Teorema Hartman-Grobman</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan pernyataan formal teorema Hartman-Grobman, makna topologis konjugasi, serta syarat hiperbolisitas yang menjamin potret fase lokal nonlinier setara dengan linearisasinya.</p>

  <details>
  <summary><h3>A. Syarat bagian real tak nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan syarat hiperbolisitas suatu titik seimbang: seluruh nilai eigen matriks Jacobian memiliki bagian real tak nol (Perko, 2001, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi titik hiperbolik: Re(&lambda;<sub>j</sub>) &ne; 0 untuk semua j = 1, &hellip;, n</li>
    <li>Untuk sistem 2D setara dengan &Delta; &ne; 0 dan bila &Delta; &gt; 0 maka &tau; &ne; 0</li>
    <li>Pernyataan formal homeomorfisme lokal h(x) yang memetakan lintasan nonlinier ke linier</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Hartman-Grobman menyatakan bahwa di lingkungan cukup kecil sekitar titik seimbang hiperbolik x*, aliran sistem nonlinier C<sup>1</sup> secara topologis setara (conjugate) dengan aliran sistem linier x&prime; = J(x*)(x &minus; x*).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah terdapat nilai eigen bernilai 0 atau murni imajiner &plusmn;i&omega;; bila tidak ada, teorema berlaku.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Titik dengan nilai eigen &lambda;<sub>1</sub> = &minus;2, &lambda;<sub>2</sub> = 3 hiperbolik (pelana); titik dengan &lambda;<sub>1,2</sub> = &plusmn;i tidak hiperbolik (pusat linier). Latihan: apakah sistem 3D dengan nilai eigen &minus;1, 0, &minus;4 memiliki titik seimbang hiperbolik? (Kunci: tidak, karena ada nilai eigen 0 yang bagian realnya nol.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pernyataan disajikan tanpa bukti lengkap metode pemetaan kontraksi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi inti teoretis seluruh buku.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap nilai eigen kompleks &minus;1 &plusmn; 2i tidak hiperbolik padahal bagian realnya &minus;1 &ne; 0.</p>
  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami makna kesetaraan topologis (homeomorfisme): mempertahankan arah waktu, jenis kestabilan, dan struktur kurva tanpa wajib mempertahankan sudut atau kelengkungan (Hirsch, Smale, & Devaney, 2013, Bab 8).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Homeomorfisme adalah pemetaan kontinu, bijektif, berinvers kontinu</li>
    <li>Mempertahankan urutan titik pada lintasan dan arah waktu t</li>
    <li>Tidak wajib terdiferensialkan (bisa menekuk sudut atau mengubah simpul cacat menjadi spiral)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konjugasi topologis memperlakukan potret fase seperti gambar di atas lembar karet yang boleh diregangkan tetapi tidak boleh disobek atau dilipat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan sifat topologis (stabil/pelana/arah waktu) dengan sifat metrik (laju persis atau sudut masuk).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada titik pelana hiperbolik, sumbu vektor eigen linier lurus melengkung menjadi kurva manifol stabil dan tak stabil nonlinier yang tetap berpotongan di (x*, y*) dengan garis singgung tepat searah vektor eigen Jacobian. Latihan: apakah homeomorfisme menjamin kecepatan gerak sepanjang lintasan sama persis? (Kunci: tidak, hanya arah dan struktur kualitatifnya.)</p>

  <h4>Batas Cakupan</h4>
  <p>Menekankan perbedaan antara kesetaraan topologis (C<sup>0</sup>) dan diferensial (C<sup>1</sup>).</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan batas halus yang dibahas kembali di Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap teorema Hartman-Grobman menjamin solusi eksak nonlinier identik dengan eksponensial linier.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan teorema Hartman-Grobman pada sistem dengan titik pelana dan simpul untuk menarik kesimpulan lokal yang sah (Strogatz, 2015, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sistem x&prime; = &minus;x, y&prime; = y + x<sup>2</sup> di titik (0, 0)</li>
    <li>Jacobian [[&minus;1, 0], [0, 1]] memberi titik pelana hiperbolik</li>
    <li>Kurva manifol tak stabil dan stabil lokal: y = &minus;x<sup>2</sup>/3 adalah manifol stabil eksak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Meskipun lintasan melengkung akibat suku x<sup>2</sup>, struktur pelana dengan satu arah masuk dan satu arah keluar tetap terjaga di dekat (0, 0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji bahwa y = &minus;x<sup>2</sup>/3 invarian: hitung dy/dx = &minus;(2/3)x dan bandingkan dengan y&prime;/x&prime; = (&minus;x<sup>2</sup>/3 + x<sup>2</sup>)/(&minus;x) = &minus;(2/3)x.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kecocokan sempurna dy/dx = y&prime;/x&prime; = &minus;(2/3)x membuktikan lintasan stabil memang melengkung mengikuti parabola y = &minus;x<sup>2</sup>/3 dan tetap bersinggungan dengan sumbu x di (0, 0). Latihan: sebutkan nilai eigen Jacobian sistem tersebut dan alasan teorema berlaku. (Kunci: &minus;1 dan +1, keduanya memiliki bagian real tak nol.)</p>

  <h4>Batas Cakupan</h4>
  <p>Manifol stabil disajikan sebagai contoh konkret agar tidak abstrak.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi contoh unggulan yang dirujuk di Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka sumbu x tetap menjadi lintasan invarian pada x&prime; = &minus;x, y&prime; = y + x<sup>2</sup> padahal di y = 0 nilai y&prime; = x<sup>2</sup> &gt; 0.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyimpulkan peran teorema sebagai izin resmi menggunakan linearisasi untuk klasifikasi lokal dan sebagai peringatan keras saat hiperbolisitas gagal (Khalil, 2002, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bila hiperbolik: linearisasi pasti menentukan jenis kestabilan lokal</li>
    <li>Bila tak hiperbolik: linearisasi gagal memberi jaminan; wajib pakai metode lain</li>
    <li>Kaitan dengan prinsip kestabilan asimptotik metode tidak langsung Lyapunov</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam literatur teknik kontrol, teorema Hartman-Grobman mendasari alasan mengapa linearisasi di titik kerja nominal sah untuk menjamin kestabilan lokal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu tulis kalimat kesimpulan lengkap: titik (x*, y*) hiperbolik sehingga menurut Hartman-Grobman kestabilan lokal mengikuti Jacobian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Apabila sistem memiliki Re(&lambda;) = &minus;0,05 (negatif kecil tapi tak nol), secara teoretis masih hiperbolik; namun secara praktis lingkungan berlakunya bisa sangat sempit. Latihan: kapan teorema Hartman-Grobman tidak boleh dipakai untuk menyimpulkan kestabilan? (Kunci: saat ada minimal satu nilai eigen dengan Re(&lambda;) = 0.)</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas implikasi praktis ukuran lingkungan validitas.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani Buku 22 dengan Buku 23 (Lyapunov).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut teorema Hartman-Grobman tetap berlaku untuk nilai eigen nol asalkan determinan kecil.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum daftar syarat berlakunya teorema Hartman-Grobman dalam tiga butir audit (Perko, 2001, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Butir 1: (x*, y*) titik seimbang sejati (f = g = 0)</li>
    <li>Butir 2: medan vektor C<sup>1</sup> pada lingkungan terbuka di sekitar (x*, y*)</li>
    <li>Butir 3: seluruh nilai eigen J(x*, y*) memiliki Re(&lambda;) &ne; 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika satu saja dari ketiga butir ini gagal, teorema Hartman-Grobman tidak boleh diterapkan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa ketiganya secara berurutan pada setiap kajian kasus sebelum menulis kesimpulan akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sistem x&prime; = |x|, y&prime; = &minus;y di (0, 0), butir 1 terpenuhi tetapi butir 2 gagal karena |x| tidak terdiferensialkan di x = 0. Latihan: butir mana yang gagal pada sistem pendulum di (0, 0) tanpa redaman? (Kunci: butir 3, karena nilai eigen &plusmn;i memiliki Re(&lambda;) = 0.)</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk sistem otonom berdimensi berhingga apa pun.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan sebagai daftar periksa Bab 13 dan 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa butir 3 sambil melupakan syarat C<sup>1</sup>.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Contoh titik hiperbolik</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan analisis penuh pada berbagai titik seimbang hiperbolik (simpul, pelana, spiral, dan sistem 3D) yang seluruhnya memenuhi teorema Hartman-Grobman.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan klasifikasi lengkap model persaingan dua spesies Lotka-Volterra pada keempat titik seimbangnya (Strogatz, 2015, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>(0, 0): &lambda; = 3, 2 (simpul tak stabil)</li>
    <li>(0, 2): &lambda; = &minus;1, &minus;2 (simpul stabil asimptotik)</li>
    <li>(3, 0): &lambda; = &minus;3, &minus;1 (simpul stabil) dan (1, 1): &lambda; = &minus;1 &plusmn; &radic;2 (pelana)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Model ini memperlihatkan koeksistensi gagal (bistabilitas): bergantung pada kondisi awal, salah satu spesies akan punah sementara yang lain bertahan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan hasil Jacobian Bab 3B, verifikasi hiperbolisitas tiap titik, lalu petakan jenis kestabilannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di (1, 1), salah satu nilai eigen positif (+0,414) sehingga titik koeksistensi tidak stabil; kurva manifol stabilnya bertindak sebagai garis pemisah (separatrix) dua daerah tarikan (0, 2) dan (3, 0). Latihan: titik mana yang pada akhirnya dicapai populasi bila mulai sangat dekat ke (0, 2)? (Kunci: (0, 2), karena keduanya nilai eigen negatif.)</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau struktur lokal di keempat titik seimbang.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan kekuatan analisis multi-ekuilibrium pada sistem ekologi.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan spesies dapat berkoeksistensi stabil di (1, 1) tanpa menghitung tanda determinan &Delta; = &minus;1.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menganalisis titik seimbang hiperbolik berjenis spiral tak stabil pada sistem x&prime; = &minus;y + x(1 &minus; x<sup>2</sup> &minus; y<sup>2</sup>), y&prime; = x + y(1 &minus; x<sup>2</sup> &minus; y<sup>2</sup>) di titik asal (Boyce et al., 2017, Bab 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jacobian di (0, 0) adalah [[1, &minus;1], [1, 1]]</li>
    <li>Nilai eigen &lambda; = 1 &plusmn; i (spiral tak stabil, Re(&lambda;) = 1 &gt; 0)</li>
    <li>Tinjau batas lokal vs adanya siklus batas r = 1 di luar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Contoh ini memperlihatkan keabsahan penuh linearisasi di lingkungan r &lt; 1 sekaligus batas lokalnya karena lintasan akhirnya mendekati lingkaran r = 1, bukan tak hingga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung J(0, 0), periksa &tau; = 2, &Delta; = 2, D = &minus;4, lalu tentukan arah putaran di (1, 0).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di (u, v) = (1, 0), v&prime; = +1 &gt; 0 sehingga di dekat asal lintasan memutar keluar berlawanan jarum jam. Latihan: mengapa teorema Hartman-Grobman tidak mendeteksi lingkaran r = 1? (Kunci: karena r = 1 adalah fitur global di luar lingkungan kecil sekitar titik asal.)</p>

  <h4>Batas Cakupan</h4>
  <p>Siklus batas r = 1 dibahas tuntas di Buku 24.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan analisis lokal Bab 6 dengan peringatan global Bab 1D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan solusi pergi ke tak hingga hanya karena titik asal adalah spiral tak stabil.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasikan titik seimbang hiperbolik pada sistem otonom tiga dimensi sederhana dengan memeriksa seluruh tiga nilai eigennya (Perko, 2001, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh: x&prime; = &minus;x + yz, y&prime; = &minus;2y + x<sup>2</sup>, z&prime; = z &minus; xy di titik asal</li>
    <li>Jacobian diagonal [[&minus;1, 0, 0], [0, &minus;2, 0], [0, 0, 1]]</li>
    <li>Pelana 3D: dimensi manifol stabil 2, tak stabil 1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Di ruang tiga dimensi, jumlah nilai eigen dengan bagian real negatif menentukan dimensi manifol stabil lokal (n<sub>s</sub>), sedangkan positif menentukan dimensi manifol tak stabil (n<sub>u</sub>).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung matriks Jacobian 3&times;3, cari ketiga nilai eigennya, lalu pastikan tak satu pun bernilai real nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Karena &lambda; = &minus;1, &minus;2, dan +1, titik asal adalah pelana hiperbolik 3D: permukaan stabil berdimensi 2 dan kurva tak stabil berdimensi 1. Latihan: berapakah dimensi manifol stabil bila nilai eigennya &minus;1 &plusmn; 2i dan &minus;3? (Kunci: 3, sehingga titik seimbang stabil asimptotik lokal.)</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada sistem 3D diagonal atau segitiga agar nilai eigen mudah dibaca.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas cakupan menuju Bab 14B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan kriteria &tau; dan &Delta; versi 2D pada matriks Jacobian 3&times;3.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum hubungan antara jarak dari sumbu imajiner (|Re(&lambda;)|) dan ukuran ketahanan kualitatif titik hiperbolik (Khalil, 2002, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Makin besar |Re(&lambda;)|, makin kuat hiperbolisitasnya</li>
    <li>Gangguan parameter kecil tidak mampu menggeser nilai eigen melintasi sumbu imajiner</li>
    <li>Makin kecil |Re(&lambda;)|, makin dekat sistem ke ambang bifurkasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketahanan struktural lokal berarti perubahan kecil pada parameter model tidak mengubah jenis kestabilan titik hiperbolik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat nilai min<sub>j</sub> |Re(&lambda;<sub>j</sub>)| sebagai indikator margin jarak dari ambang non-hiperbolik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada &lambda; = &minus;1 &plusmn; 2i, margin adalah 1; pada &lambda; = &minus;0,02 &plusmn; 2i, margin hanya 0,02 sehingga perubahan parameter kecil dapat dengan mudah membalik tanda bagian real. Latihan: mana yang lebih tahan terhadap gangguan parameter: titik dengan &lambda; = &minus;3, &minus;2 atau &lambda; = &minus;0,01, &minus;5? (Kunci: &lambda; = &minus;3, &minus;2 karena marginnya 2 jauh lebih besar dari 0,01.)</p>

  <h4>Batas Cakupan</h4>
  <p>Konsep pengantar sebelum Jacobian berparameter di Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 7 dengan Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur margin ketahanan hanya dari nilai eigen terbesar mutlak alih-alih yang paling dekat ke nol.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menyusun Jacobian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun Jacobian dan mengklasifikasikan sistem interaksi mangsa-pemangsa dengan daya dukung logistik (Strogatz, 2015, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>x&prime; = x(2 &minus; x &minus; y), y&prime; = y(x &minus; 1)</li>
    <li>Titik seimbang: (0, 0), (2, 0), dan (1, 1)</li>
    <li>Evaluasi J(1, 1) = [[&minus;1, &minus;1], [1, 0]]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penambahan suku logistik &minus;x<sup>2</sup> mengubah titik pusat Lotka-Volterra klasik menjadi spiral stabil yang lebih realistis secara biologis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung J(x, y) = [[2 &minus; 2x &minus; y, &minus;x], [y, x &minus; 1]], lalu evaluasi di ketiga titik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di (1, 1): &tau; = &minus;1, &Delta; = 1, D = 1 &minus; 4 = &minus;3 &lt; 0, sehingga nilai eigen &minus;0,5 &plusmn; (&radic;3/2)i (spiral stabil hiperbolik!). Latihan: klasifikasikan titik (2, 0) pada model tersebut. (Kunci: J(2, 0) = [[&minus;2, &minus;2], [0, 1]], &Delta; = &minus;2 &lt; 0, titik pelana.)</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada parameter angka tetap.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan kontras tajam terhadap Lotka-Volterra konservatif di Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menghitung turunan suku &minus;x<sup>2</sup> menjadi &minus;2x pada entri f<sub>x</sub>.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa jenis titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi bahwa jumlah dimensi manifol stabil dan tak stabil pada setiap titik hiperbolik selalu tepat sama dengan dimensi ruang n (Perko, 2001, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>n<sub>s</sub> + n<sub>u</sub> = n pada setiap titik hiperbolik</li>
    <li>Untuk 2D: simpul/spiral stabil (2, 0), pelana (1, 1), simpul/spiral tak stabil (0, 2)</li>
    <li>Bila n<sub>s</sub> + n<sub>u</sub> &lt; n, terdapat manifol pusat (tidak hiperbolik)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan penjumlahan dimensi cepat mendeteksi apakah ada nilai eigen dengan bagian real nol yang terlewat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung banyaknya nilai eigen dengan Re &lt; 0 dan Re &gt; 0, lalu jumlahkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada semua empat titik Lotka-Volterra Bab 7A, (n<sub>s</sub>, n<sub>u</sub>) masing-masing (0, 2), (2, 0), (2, 0), dan (1, 1), semuanya berjumlah 2. Latihan: bila sistem 3D memiliki (n<sub>s</sub>, n<sub>u</sub>) = (1, 1), apakah titik tersebut hiperbolik? (Kunci: tidak, karena 1 + 1 = 2 &lt; 3, ada 1 nilai eigen pada sumbu imajiner.)</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada semua dimensi berhingga.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembeda menuju Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung nilai eigen kompleks konjugat sebagai satu dimensi alih-alih dua.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Contoh titik tak hiperbolik</h2></summary>

<p><strong>Catatan:</strong> Bab ini menampilkan kasus-kasus konkret kegagalan linearisasi ketika nilai eigen Jacobian memiliki bagian real nol, sehingga membutuhkan analisis suku orde tinggi atau fungsi kekal.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa dua sistem dengan linearisasi identik (pusat linier) dapat memiliki kestabilan nonlinier yang berlawanan (Strogatz, 2015, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sistem A: x&prime; = &minus;y &minus; x(x<sup>2</sup> + y<sup>2</sup>), y&prime; = x &minus; y(x<sup>2</sup> + y<sup>2</sup>)</li>
    <li>Sistem B: x&prime; = &minus;y + x(x<sup>2</sup> + y<sup>2</sup>), y&prime; = x + y(x<sup>2</sup> + y<sup>2</sup>)</li>
    <li>Keduanya punya J(0, 0) = [[0, &minus;1], [1, 0]] dengan &lambda; = &plusmn;i</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perubahan koordinat polar r&prime; = &plusmn;r<sup>3</sup>, &theta;&prime; = 1 langsung mengungkap bahwa suku derajat tiga menentukan seluruh nasib kestabilan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan persamaan pertama dengan x, kedua dengan y, lalu jumlahkan untuk mendapat r r&prime; = xx&prime; + yy&prime;.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk Sistem A: rr&prime; = &minus;(x<sup>2</sup> + y<sup>2</sup>)<sup>2</sup> = &minus;r<sup>4</sup>, sehingga r&prime; = &minus;r<sup>3</sup> &lt; 0 (spiral stabil asimptotik!). Untuk Sistem B: r&prime; = +r<sup>3</sup> &gt; 0 (spiral tak stabil!). Latihan: bagaimana perilaku sistem C dengan r&prime; = 0 (tanpa suku kubik)? (Kunci: lingkaran konsentris stabil tak asimptotik / pusat sejati.)</p>

  <h4>Batas Cakupan</h4>
  <p>Menggunakan koordinat polar sebagai uji cepat tanpa teori pusat umum.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi bukti tandingan mutlak terhadap salah tafsir Bab 5C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan ketiga sistem (A, B, C) sama-sama merupakan pusat stabil hanya karena nilai eigennya &plusmn;i.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menganalisis kasus nilai eigen nol (&Delta; = 0) pada sistem x&prime; = x<sup>2</sup>, y&prime; = &minus;y di (0, 0) (Boyce et al., 2017, Bab 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jacobian [[0, 0], [0, &minus;1]] memberi &lambda; = 0 dan &lambda; = &minus;1</li>
    <li>Pada sumbu x (y = 0): x&prime; = x<sup>2</sup> &ge; 0 (menuju 0 dari kiri, menjauh dari kanan)</li>
    <li>Menghasilkan titik simpul-pelana (saddle-node) semi-stabil</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Di titik non-hiperbolik bernilai eigen nol, separuh bidang bisa tertarik menuju titik seimbang sementara separuh lainnya ditolak menjauh.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa arah aliran sepanjang arah vektor eigen nilai nol secara langsung dari persamaan nonlinier penuh.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari x&prime; = x<sup>2</sup>: bila x<sub>0</sub> &lt; 0, lintasan bergerak ke kanan mendekati 0; bila x<sub>0</sub> &gt; 0, lintasan bergerak ke kanan menjauhi 0 (bahkan meledak!). Maka (0, 0) tak stabil. Latihan: bagaimana kestabilan x&prime; = &minus;x<sup>3</sup>, y&prime; = &minus;y di (0, 0)? (Kunci: stabil asimptotik karena &minus;x<sup>3</sup> selalu mendorong balik ke 0 dari kiri maupun kanan.)</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada sistem tak terkopel agar geometri langsung terlihat.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi bifurkasi saddle-node dan pitchfork di Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap x&prime; = &minus;x<sup>3</sup> netral hanya karena linearisasinya x&prime; = 0.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan pusat linier palsu dari pusat sejati pada sistem konservatif atau reversibel (Strogatz, 2015, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sistem konservatif memiliki fungsi energi E(x, y) konstan di sepanjang lintasan</li>
    <li>Titik minimum lokal ketat E(x*, y*) selalu menghasilkan pusat sejati</li>
    <li>Sistem reversibel (invarian di bawah (x, y, t) &rarr; (x, &minus;y, &minus;t))</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teorema sistem konservatif memungkinkan kita membuktikan keberadaan pusat sejati pada pendulum tanpa gesekan dan Lotka-Volterra klasik meskipun linearisasinya tak hiperbolik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cari integral pertama E(x, y) dengan dE/dt = E<sub>x</sub>f + E<sub>y</sub>g = 0 lalu cek apakah (x*, y*) minimum lokal ketat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada pendulum tanpa gesekan x&prime; = y, y&prime; = &minus;sin x, energi E(x, y) = (1/2)y<sup>2</sup> &minus; cos x bernilai konstan sepanjang lintasan dan memiliki minimum lokal ketat di (0, 0), membuktikan (0, 0) adalah pusat sejati. Latihan: apakah dE/dt = 0 berlaku untuk E(x, y) = (1/2)y<sup>2</sup> &minus; cos x? (Kunci: y(&minus;sin x) + sin x(y) = 0, ya.)</p>

  <h4>Batas Cakupan</h4>
  <p>Fungsi energi sebagai Lyapunov dikembangkan penuh di Buku 23.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan alami menuju Buku 23.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengklaim sistem memiliki pusat sejati tanpa adanya fungsi kekal atau simetri reversibel.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum daftar metode penyelamat ketika teorema Hartman-Grobman gagal (Khalil, 2002, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Koordinat polar r&prime; untuk sistem hampir rotasional</li>
    <li>Fungsi energi / Lyapunov (dibahas penuh di Buku 23)</li>
    <li>Uji invarian sumbu atau pengurangan manifol pusat untuk nilai eigen nol</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kegagalan linearisasi bukan akhir analisis, melainkan tanda untuk menaikkan metode ke persamaan nonlinier penuh.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat alasan gagalnya hiperbolisitas (&Delta; = 0 atau &tau; = 0) lalu pilih metode penyelamat yang sesuai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada titik dengan &lambda; = &plusmn;i, uji pertama adalah mencari fungsi kekal atau menghitung r&prime; dalam polar; pada &lambda; = 0, periksa suku nonlinier sepanjang vektor eigen nilai nol. Latihan: metode cepat mana yang langsung membuktikan stabilitas x&prime; = &minus;y &minus; x<sup>3</sup>, y&prime; = x &minus; y<sup>3</sup>? (Kunci: fungsi energi V = x<sup>2</sup> + y<sup>2</sup> yang memberi V&prime; = &minus;2(x<sup>4</sup> + y<sup>4</sup>) &lt; 0.)</p>

  <h4>Batas Cakupan</h4>
  <p>Ringkasan strategi menuju bab lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 22 dengan Buku 23.</p>

  <h4>Kesalahan umum</h4>
  <p>Berhenti begitu mendapati &tau; = 0 tanpa menerapkan satu pun metode penyelamat.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa jenis titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji bahwa sistem x&prime; = &minus;y + x<sup>2</sup>y, y&prime; = x bersifat reversibel sehingga pusat liniernya di (0, 0) adalah pusat sejati, serta membedakannya dari x&prime; = &minus;y + x<sup>3</sup>, y&prime; = x yang gagal uji reversibilitas (Strogatz, 2015, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji substitusi (x, y, t) &rarr; (&minus;x, y, &minus;t) atau (x, &minus;y, &minus;t)</li>
    <li>Kesimetrian kurva lintasan terhadap sumbu x atau sumbu y</li>
    <li>Perbandingan terhadap sistem tak reversibel</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika potret fase simetris cermin terhadap sumbu melewati titik pusat linier, lintasan yang memutar setengah lingkaran harus kembali tepat menutup ke titik awalnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ganti x &rarr; &minus;x, y &rarr; y, t &rarr; &minus;t pada kedua persamaan dan periksa apakah bentuk sistem tetap identik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada x&prime; = &minus;y + x<sup>3</sup>, y&prime; = x: mengganti x &rarr; &minus;x, t &rarr; &minus;t mengubah ruas kiri pertama menjadi +x&prime; dan ruas kanan menjadi &minus;y &minus; x<sup>3</sup> (berbeda, coba x &rarr; x, y &rarr; &minus;y, t &rarr; &minus;t: x&prime; berubah tanda dan ruas kanan menjadi y + x<sup>3</sup>, tidak cocok!). Jadi x&prime; = &minus;y + x<sup>3</sup>, y&prime; = x sebenarnya tidak simetris; sebaliknya pada x&prime; = &minus;y + x<sup>2</sup>y, y&prime; = x, ganti y &rarr; &minus;y, t &rarr; &minus;t memberi &minus;x&prime; = y &minus; x<sup>2</sup>y (sama!) dan y&prime; = x (sama!). Latihan: apakah pendulum tanpa gesekan x&prime; = y, y&prime; = &minus;sin x reversibel terhadap (x, &minus;y, &minus;t)? (Kunci: &minus;x&prime; = &minus;y dan +y&prime; = &minus;sin x, ya.)</p>

  <h4>Batas Cakupan</h4>
  <p>Menunjukkan pentingnya verifikasi aljabar cermat pada uji simetri.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan ketelitian Bab 8C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menebak simetri tanpa melakukan substitusi tanda pada ketiga peubah (x, y, t).</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Jacobian bergantung parameter</h2></summary>

<p><strong>Catatan:</strong> Bab ini menganalisis bagaimana perubahan satu parameter kontrol &mu; menggerakkan nilai eigen matriks Jacobian dan menciptakan transisi kestabilan maupun bifurkasi lokal.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung &tau;(&mu;), &Delta;(&mu;), dan nilai bifurkasi kritis &mu;<sub>c</sub> dari sistem berparameter (Strogatz, 2015, Bab 8).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan karakteristik &lambda;<sup>2</sup> &minus; &tau;(&mu;)&lambda; + &Delta;(&mu;) = 0</li>
    <li>Ambang pelana/saddle-node: &Delta;(&mu;<sub>c</sub>) = 0</li>
    <li>Ambang pusat/Hopf: &tau;(&mu;<sub>c</sub>) = 0 dengan &Delta;(&mu;<sub>c</sub>) &gt; 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada sistem berparameter, nilai eigen bergerak sebagai kurva kontinu di bidang kompleks; titik kritis &mu;<sub>c</sub> terjadi tepat saat kurva itu menyentuh atau menyeberangi sumbu imajiner.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Nyatakan &tau; dan &Delta; sebagai fungsi &mu;, lalu selesaikan &Delta;(&mu;) = 0 dan &tau;(&mu;) = 0 (bila &Delta; &gt; 0).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk x&prime; = &mu;x &minus; y &minus; x(x<sup>2</sup> + y<sup>2</sup>), y&prime; = x + &mu;y &minus; y(x<sup>2</sup> + y<sup>2</sup>) di (0, 0): J = [[&mu;, &minus;1], [1, &mu;]], sehingga &tau; = 2&mu; dan &Delta; = &mu;<sup>2</sup> + 1 &gt; 0. Nilai eigen &lambda; = &mu; &plusmn; i menyeberangi sumbu imajiner tepat di &mu;<sub>c</sub> = 0 (spiral stabil berubah menjadi spiral tak stabil). Latihan: berapa jenis titik asal saat &mu; = &minus;2 dan &mu; = +2? (Kunci: spiral stabil saat &mu; = &minus;2, spiral tak stabil saat &mu; = +2.)</p>

  <h4>Batas Cakupan</h4>
  <p>Teori lengkap siklus batas Hopf dibahas di Buku 25.</p>

  <h4>Keterkaitan</h4>
  <p>Mengembangkan margin ketahanan Bab 7D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencari akar &tau;(&mu;) = 0 tanpa mengecek apakah &Delta;(&mu;) &gt; 0 di nilai &mu; tersebut.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melacak lintasan titik pada bidang (&tau;, &Delta;) saat parameter &mu; divariasikan terus-menerus (Boyce et al., 2017, Bab 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jejak perubahan jenis dari simpul stabil &rarr; spiral stabil &rarr; spiral tak stabil</li>
    <li>Perpotongan parabola D = &tau;<sup>2</sup> &minus; 4&Delta; = 0 (simpul menjadi spiral tanpa kehilangan kestabilan)</li>
    <li>Perpotongan sumbu &Delta; = 0 (melahirkan atau melenyapkan titik seimbang)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memetakan kurva (&tau;(&mu;), &Delta;(&mu;)) di atas bidang klasifikasi Bab 5 memberi ringkasan visual seluruh transisi dinamika sekaligus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan tiga persamaan batas: &Delta;(&mu;) = 0, &tau;(&mu;) = 0 (&Delta; &gt; 0), dan D(&mu;) = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada osilator teredam x&prime; = y, y&prime; = &minus;x &minus; &gamma;y dengan &gamma; &ge; 0: &tau; = &minus;&gamma;, &Delta; = 1, D = &gamma;<sup>2</sup> &minus; 4. Transisi spiral ke simpul terjadi di &gamma; = 2 (redaman kritis), sementara stabilitas asimptotik berlaku untuk semua &gamma; &gt; 0. Latihan: di nilai &gamma; mana titik asal berubah menjadi non-hiperbolik? (Kunci: di &gamma; = 0, karena &tau; = 0 dan &Delta; = 1.)</p>

  <h4>Batas Cakupan</h4>
  <p>Perpindahan across D = 0 bukan bifurkasi topologis (hanya perubahan metrik).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan sistem fisik teredam dengan klasifikasi Bab 5A.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut perpotongan parabola D = 0 sebagai titik kehilangan kestabilan.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi syarat transversalitas d[Re(&lambda;)]/d&mu; &ne; 0 pada titik kritis &mu; = &mu;<sub>c</sub> (Perko, 2001, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kecepatan melintasi sumbu imajiner tak nol</li>
    <li>Menjamin pertukaran kestabilan yang tegas saat &mu; melewati &mu;<sub>c</sub></li>
    <li>Contoh gagal: &lambda; = &mu;<sup>2</sup> hanya menyentuh nol tanpa berganti tanda</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Apabila d[Re(&lambda;)]/d&mu; &ne; 0, kurva nilai eigen benar-benar menembus sumbu imajiner sehingga kestabilan pasti berbalik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Turunkan bagian real nilai eigen terhadap &mu; lalu evaluasi di &mu; = &mu;<sub>c</sub>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada &lambda; = &mu; &plusmn; i: d[Re(&lambda;)]/d&mu; = 1 &ne; 0 di &mu; = 0, memastikan transisi stabil ke tak stabil. Sebaliknya, bila Re(&lambda;) = &minus;&mu;<sup>2</sup>, nilainya tidak pernah positif meski menyentuh nol di &mu; = 0. Latihan: hitung d&tau;/d&mu pada &tau; = 2&mu; &minus; 6 di &mu;<sub>c</sub> = 3. (Kunci: 2 &ne; 0, memenuhi transversalitas.)</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis pengantar sebelum Buku 25.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan ketajaman analisis parameter.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap &tau;(&mu;<sub>c</sub>) = 0 otomatis membalik kestabilan tanpa mengecek apakah &tau; benar-benar berubah tanda.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan selang kestabilan lokal sebagai fungsi parameter lengkap dengan tanda batas terbuka/tertutup (Khalil, 2002, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh format: stabil asimptotik lokal untuk &mu; &lt; 0, non-hiperbolik di &mu; = 0, tak stabil untuk &mu; &gt; 0</li>
    <li>Bila melibatkan beberapa titik seimbang, tuliskan selang untuk masing-masing titik</li>
    <li>Sertakan ambang perubahan simpul-spiral bila relevan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laporan berparameter yang lengkap selalu memisahkan ambang stabilitas (tanda &tau; dan &Delta;) dari ambang osilasi (tanda D).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun garis bilangan &mu; terurut dari nilai kecil ke besar dan beri label jenis titik di tiap selang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sistem x&prime; = &mu;x &minus; x<sup>3</sup>, y&prime; = &minus;y: titik (0, 0) stabil asimptotik untuk &mu; &lt; 0, non-hiperbolik di &mu; = 0, dan pelana tak stabil untuk &mu; &gt; 0 (saat dua titik baru (&plusmn;&radic;&mu;, 0) muncul dan stabil). Latihan: berapa nilai eigen titik (&radic;&mu;, 0) untuk &mu; &gt; 0? (Kunci: J = [[&minus;2&mu;, 0], [0, &minus;1]], nilai eigen &minus;2&mu; dan &minus;1, keduanya negatif.)</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada parameter real tunggal.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi templat laporan analisis sensitivitas di Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa bahwa titik seimbang baru dapat ikut bergantung pada parameter &mu;.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menyusun Jacobian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun Jacobian pada titik seimbang yang bergantung pada parameter &mu; (Strogatz, 2015, Bab 8).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sistem x&prime; = &mu; &minus; x<sup>2</sup>, y&prime; = &minus;y untuk &mu; &gt; 0</li>
    <li>Titik seimbang: (+&radic;&mu;, 0) dan (&minus;&radic;&mu;, 0)</li>
    <li>Substitusi x* = &plusmn;&radic;&mu; ke Jacobian J(x, y) = [[&minus;2x, 0], [0, &minus;1]]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat posisi titik seimbang bergeser oleh &mu;, kita wajib memasukkan koordinat fungsi x*(&mu;) ke dalam matriks Jacobian.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung J(x, y) terlebih dahulu, lalu substitusi x* = &plusmn;&radic;&mu;.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di (+&radic;&mu;, 0): J = [[&minus;2&radic;&mu;, 0], [0, &minus;1]] (simpul stabil untuk semua &mu; &gt; 0). Di (&minus;&radic;&mu;, 0): J = [[+2&radic;&mu;, 0], [0, &minus;1]] (pelana tak stabil). Latihan: apa yang terjadi tepat pada &mu; = 0? (Kunci: kedua titik bergabung di (0, 0) dengan nilai eigen 0 dan &minus;1, tak hiperbolik.)</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh klasik bifurkasi saddle-node planar.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan jembatan menuju Buku 25.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengevaluasi J di titik tetap (1, 0) padahal titik seimbangnya berpindah mengikuti &plusmn;&radic;&mu;.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Batas keberlakuan linearisasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menegaskan situasi ketika linearisasi lokal gagal memprediksi perilaku sebenarnya, baik akibat suku orde tinggi, kehalusan tak cukup, maupun batas ukuran daerah tarikan.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan keterbatasan daerah berlakunya linearisasi pada sistem x&prime; = &minus;x + x<sup>2</sup> (Khalil, 2002, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik seimbang: x* = 0 (stabil lokal, &lambda; = &minus;1) dan x* = 1 (tak stabil, &lambda; = +1)</li>
    <li>Linearisasi di 0 memprediksi semua gangguan meluruh menuju 0</li>
    <li>Kenyataan nonlinier: untuk x<sub>0</sub> &gt; 1, solusi melesat menuju +&infin;</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Meskipun titik x* = 0 hiperbolik kuat dengan &lambda; = &minus;1, daya tariknya berhenti tepat pada ambang separatrix x = 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan tanda x&prime; pada sistem linier (&minus;x) terhadap sistem penuh (&minus;x + x<sup>2</sup>) untuk berbagai nilai x<sub>0</sub>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada x<sub>0</sub> = 0,5: x&prime; = &minus;0,25 &lt; 0 (tertarik ke 0); pada x<sub>0</sub> = 1,5: x&prime; = +0,75 &gt; 0 (menjauh ke +&infin;). Latihan: berapakah selang daerah tarikan eksak titik seimbang x* = 0? (Kunci: (&minus;&infin;, 1).)</p>

  <h4>Batas Cakupan</h4>
  <p>Ilustrasi satu dimensi untuk memperjelas konsep daerah tarikan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan menuju Bab 17 dan Buku 23 (Lyapunov).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka stabilitas asimptotik lokal otomatis berlaku untuk gangguan awal sebesar apa pun.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi kegagalan linearisasi ketika syarat kehalusan C<sup>1</sup> dilanggar di titik seimbang (Perko, 2001, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh: f(x) = &minus;sgn(x)&radic;|x| atau f(x) = x<sup>1/3</sup> di x = 0</li>
    <li>Turunan f&prime;(0) divergen menjadi tak hingga</li>
    <li>Linearisasi tidak terdefinisi sehingga uji Jacobian tidak dapat dipakai</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Hartman-Grobman mewajibkan medan vektor C<sup>1</sup> pada lingkungan titik seimbang; sudut tajam atau akar pangkat pecahan merusak syarat itu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa kekontinuan turunan parsial di tepat titik (x*, y*) sebelum mempercayai hasil numerik aproksimasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada x&prime; = &minus;x<sup>1/3</sup>, meskipun f&prime;(0) = &minus;&infin; (bukan linier), solusi tetap menuju 0 bahkan dalam waktu berhingga! Latihan: mengapa sistem x&prime; = &minus;|x| tidak bisa dianalisis dengan Jacobian di x = 0? (Kunci: karena |x| tidak terdiferensialkan di x = 0.)</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pengenalan pelanggaran syarat C<sup>1</sup>.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan daftar audit Bab 6E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan aproksimasi beda hingga di dekat x = 0 tanpa menyadari adanya titik sudut.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan kehilangan ketepatan kuantitatif (kecepatan dan bentuk lintasan) dari kegagalan kualitatif (salah jenis kestabilan) (Strogatz, 2015, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan kualitatif: hanya terjadi bila titik non-hiperbolik</li>
    <li>Kesalahan kuantitatif: selalu ada pada sistem nonlinier di luar titik asal</li>
    <li>Besar galat proporsional terhadap kuadrat jarak O(r<sup>2</sup>)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada titik hiperbolik, jenis stabilitas selalu benar di cukup dekat titik; namun waktu turun dan amplitudo masih bisa meleset jika suku orde dua besar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur rasio |suku nonlinier| / |suku linier| pada radius gangguan kerja yang diinginkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sistem x&prime; = &minus;x + 10x<sup>2</sup>, di x = 0,05 suku linier &minus;0,05 sedangkan suku nonlinier +0,025 (sudah 50%!). Akibatnya laju peluruhan nyata jauh lebih lambat daripada e<sup>&minus;t</sup> meski masih stabil. Latihan: pada sistem tersebut, di jarak x positif berapa suku tak linier tepat menyamai suku linier? (Kunci: x = 0,1, saat x&prime; = 0.)</p>

  <h4>Batas Cakupan</h4>
  <p>Relevan bagi rekayasa yang bekerja pada gangguan beramplitudo hingga.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi analisis sisa Taylor Bab 4B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan koefisien besar di depan suku x<sup>2</sup> saat menilai apakah |x| cukup kecil.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan fenomena tepi: sistem dengan titik seimbang stabil tetapi tanpa titik lain tetap bisa mengalami siklus batas di luar daerah tarikan (Boyce et al., 2017, Bab 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Linearisasi hanya melihat radius r sangat kecil</li>
    <li>Perilaku osilasi berkelanjutan (siklus batas) adalah objek global</li>
    <li>Diperlukan teorema Poincaré-Bendixson (Buku 24) untuk mendeteksinya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Stabilitas lokal di titik asal tidak melarang keberadaan lintasan tertutup stabil atau atraktor lain di daerah yang lebih jauh.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu beri catatan penutup pada laporan linearisasi bahwa kesimpulan hanya sah secara lokal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada x&prime; = &minus;y &minus; x(1 &minus; r<sup>2</sup>), y&prime; = x &minus; y(1 &minus; r<sup>2</sup>) (yakni r&prime; = r(r<sup>2</sup> &minus; 1)): titik asal adalah spiral stabil (&lambda; = &minus;1 &plusmn; i), tetapi di r = 1 ada siklus batas tak stabil dan semua lintasan dengan r<sub>0</sub> &gt; 1 kabur ke tak hingga. Latihan: tentukan nilai &tau; dan &Delta; di titik asal sistem tersebut. (Kunci: &tau; = &minus;2, &Delta; = 2, spiral stabil.)</p>

  <h4>Batas Cakupan</h4>
  <p>Siklus batas hanya dirujuk sekilas sebagai batas cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 22 dengan Buku 24.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan seluruh bidang fase bebas siklus hanya karena titik asal stabil asimptotik.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menyusun Jacobian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji dua sistem dengan linearisasi identik tetapi daerah tarikan berbeda tajam akibat koefisien kubik (Khalil, 2002, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sistem 1: x&prime; = &minus;x + x<sup>3</sup> (daerah tarikan (&minus;1, 1))</li>
    <li>Sistem 2: x&prime; = &minus;x + 100x<sup>3</sup> (daerah tarikan (&minus;0,1; 0,1))</li>
    <li>Keduanya memiliki J(0) = &minus;1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai eigen Jacobian sama sekali tidak memuat informasi tentang besarnya koefisien suku orde tinggi yang menyempitkan daerah tarikan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan f(x) = 0 untuk menemukan titik separatrix terdekat dari titik asal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Sistem 2, dari x(100x<sup>2</sup> &minus; 1) = 0 diperoleh x = &plusmn;0,1, sehingga daerah tarikannya sepuluh kali lebih sempit dibanding Sistem 1 meski linearisasinya identik. Latihan: tentukan daerah tarikan x&prime; = &minus;x + 4x<sup>3</sup> di sekitar 0. (Kunci: (&minus;0,5; 0,5).)</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh skalar agar ukuran daerah tarikan eksak.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan metode estimasi daerah tarikan Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira dua sistem dengan nilai eigen sama pasti memiliki ketahanan gangguan yang sama.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa jenis titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi apakah suatu sistem planar memiliki potensi perilaku global khusus (titik pelana berjarak dekat) di sekitar titik stabil (Strogatz, 2015, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jarak ke titik seimbang terdekat membatasi radius bola linearisasi</li>
    <li>Bola Hartman-Grobman tidak mungkin memuat dua titik seimbang berbeda</li>
    <li>Titik pelana terdekat menentukan tepi daerah tarikan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika terdapat dua titik seimbang pada jarak d, bola tempat linearisasi sah paling besar hanya berjari-jari kurang dari d.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Daftarkan semua titik seimbang lalu hitung jarak Euclidean terdekat d dari titik yang dianalisis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sistem x&prime; = &minus;x + x<sup>2</sup>, titik pelana/tak stabil berada di x = 1 sehingga radius aman pasti kurang dari 1. Pada Lotka-Volterra Bab 7A, titik stabil (0, 2) berjarak &radic;2 &approx; 1,414 dari pelana (1, 1). Latihan: hitung jarak antara (3, 0) dan pelana (1, 1) pada Lotka-Volterra Bab 7A. (Kunci: &radic;((3&minus;1)<sup>2</sup> + (0&minus;1)<sup>2</sup>) = &radic;5 &approx; 2,236.)</p>

  <h4>Batas Cakupan</h4>
  <p>Memberi batas atas geometris sederhana bagi daerah linearisasi.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai langsung dalam taksiran wilayah lokal Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mempercayai linearisasi pada jarak melebihi titik seimbang tetangga.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Tafsiran fisis hasil linearisasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerjemahkan nilai eigen, jejak, determinan, dan arah vektor eigen ke dalam besaran fisis yang bermakna: laju peluruhan, frekuensi osilasi, dan redaman.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan konstanta waktu relaksasi &tau;<sub>rel</sub> = 1/|Re(&lambda;)| dari nilai eigen negatif Jacobian (Boyce et al., 2017, Bab 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada simpul stabil &lambda;<sub>1</sub>, &lambda;<sub>2</sub> &lt; 0: mode paling lambat menentukan waktu pulih</li>
    <li>Pada spiral stabil &minus;&alpha; &plusmn; i&omega;: amplitudo meluruh e<sup>&minus;&alpha;t</sup></li>
    <li>Waktu paruh gangguan t<sub>1/2</sub> = ln 2 / &alpha;</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam fisika dan teknik, bagian real negatif nilai eigen bukan sekadar label stabil, melainkan kecepatan sistem kembali ke keadaan seimbang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi nilai eigen dengan |Re(&lambda;)| terkecil untuk memperkirakan waktu tunggu peluruhan 95% (sekitar 3/&alpha;).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk spiral stabil &lambda; = &minus;0,5 &plusmn; 2i: konstanta waktu relaksasi 1/0,5 = 2 s dan waktu paruh ln 2 / 0,5 = 1,39 s; dalam 6 s gangguan turun menjadi e<sup>&minus;3</sup> &approx; 5%. Latihan: berapa waktu relaksasi mode dominan pada simpul stabil dengan &lambda;<sub>1</sub> = &minus;0,2 dan &lambda;<sub>2</sub> = &minus;4? (Kunci: 1/0,2 = 5 s, ditentukan oleh mode yang paling lambat.)</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk gangguan kecil di lingkungan titik seimbang.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan angka matematis Bab 5 ke aplikasi Bab 16 dan 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai nilai eigen tercepat (|Re| terbesar) untuk memperkirakan waktu pemulihan total sistem.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan bagian imajiner &omega; = |Im(&lambda;)| sebagai frekuensi sudut osilasi teredam di sekitar keseimbangan (Strogatz, 2015, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Periode osilasi teredam: T = 2&pi;/&omega;</li>
    <li>Frekuensi linear: f = &omega;/(2&pi;) dalam Hertz (Hz)</li>
    <li>Rasio redaman &zeta; = &minus;Re(&lambda;)/|&lambda;|</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bagian imajiner nilai eigen memprediksi berapa cepat sistem berayun saat pulih dari gangguan kecil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung &omega; = &radic;(4&Delta; &minus; &tau;<sup>2</sup>)/2 lalu konversi ke periode T = 2&pi;/&omega;.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sistem dengan &tau; = &minus;1, &Delta; = 1 (spiral stabil): &lambda; = &minus;0,5 &plusmn; (&radic;3/2)i, sehingga &omega; = 0,86603 rad/s dan periode T = 2&pi;/0,86603 &approx; 7,255 s. Rasio redaman &zeta; = 0,5/1 = 0,5. Latihan: berapakah periode osilasi kecil pendulum tanpa gesekan x&prime; = y, y&prime; = &minus;sin x di sekitar (0, 0)? (Kunci: &lambda; = &plusmn;i, sehingga &omega; = 1 dan T = 2&pi; &approx; 6,283 s.)</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk sudut besar pendulum, periode meningkat melampaui hasil linearisasi 2&pi;.</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan kembali pada model pendulum Bab 16 dan reaksi kimia Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membagi 2&pi; dengan &omega; atau mencampurkan rad/s dengan Hz.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan arti fisis titik pelana (saddle) sebagai keseimbangan rapuh dan pemisah (separatrix) dua perilaku berbeda (Khalil, 2002, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hanya gangguan tepat sepanjang manifol stabil yang kembali ke titik pelana</li>
    <li>Gangguan acak sekecil apa pun memiliki komponen sepanjang manifol tak stabil yang tumbuh eksponensial</li>
    <li>Contoh fisis: pendulum terbalik di posisi tegak atas (&pi;, 0)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik pelana bertindak seperti puncak punggung bukit: bola yang digeser sedikit ke kiri jatuh ke lembah kiri, dan ke kanan jatuh ke lembah kanan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tanda &Delta; &lt; 0 untuk mengidentifikasi ambang batas antarrezim dinamika.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Lotka-Volterra Bab 7A, titik koeksistensi (1, 1) berjenis pelana; manifol stabilnya membagi bidang populasi positif menjadi dua wilayah pemenang spesies 1 vs spesies 2. Latihan: pada pendulum terbalik (&pi;, 0) dengan nilai eigen &lambda; = &plusmn;1, berapa cepat simpangan kecil menjauh dari posisi atas? (Kunci: tumbuh sebanding e<sup>+t</sup>.)</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada interpretasi fisis tanpa menguraikan teori manifol lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan analisis kasus pendulum Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira keseimbangan pelana dapat dipertahankan tanpa kendali aktif hanya karena f = g = 0.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum tafsir fisis vektor eigen Jacobian sebagai arah gerakan khas (mode cepat vs mode lambat) di dekat keseimbangan (Boyce et al., 2017, Bab 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada simpul stabil (&lambda;<sub>2</sub> &lt; &lambda;<sub>1</sub> &lt; 0): lintasan masuk menyinggung arah vektor eigen lambat v<sub>1</sub></li>
    <li>Pada simpul tak stabil (0 &lt; &lambda;<sub>1</sub> &lt; &lambda;<sub>2</sub>): lintasan keluar sejajar arah vektor eigen cepat v<sub>2</sub></li>
    <li>Tidak ada arah khusus pada spiral (berputar terus)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat t membesar pada simpul stabil, komponen eksponensial cepat e<sup>&lambda;2t</sup> padam duluan sehingga hampir seluruh kurva mendekati titik asal sepanjang garis v<sub>1</sub>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai &lambda;<sub>1</sub> dan &lambda;<sub>2</sub> untuk menentukan vektor eigen mana yang mendominasi untuk t besar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sistem u&prime; = &minus;u, v&prime; = &minus;5v: untuk t besar, e<sup>&minus;5t</sup> jauh lebih kecil dari e<sup>&minus;t</sup> sehingga lintasan mendekati (0, 0) sambil menyinggung sumbu horizontal u. Latihan: pada u&prime; = 2u, v&prime; = 6v, sumbu mana yang sejajar arah kabur lintasan untuk t besar? (Kunci: sumbu vertikal v karena e<sup>6t</sup> tumbuh jauh lebih cepat dari e<sup>2t</sup>.)</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk simpul bernilai eigen real berbeda.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan sketsa potret fase lokal Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap lintasan simpul stabil masuk menyinggung arah nilai eigen yang paling negatif.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa jenis titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi dimensi satuan dari nilai eigen Jacobian &lambda; (satuan selalu waktu<sup>&minus;1</sup>) sebagai uji konsistensi pemodelan (Strogatz, 2015, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dimensi [f<sub>x</sub>] = [dx/dt] / [x] = 1/waktu</li>
    <li>Dimensi [g<sub>y</sub>] = [dy/dt] / [y] = 1/waktu</li>
    <li>Dimensi [&tau;] = 1/waktu dan [&Delta;] = 1/waktu<sup>2</sup></li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji dimensi pada entri matriks Jacobian langsung mendeteksi kesalahan penulisan konstanta laju atau koefisien redaman.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa bahwa kedua entri diagonal utama berdimensi 1/waktu dan hasil kali diagonal luar berdimensi 1/waktu<sup>2</sup>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada pendulum teredam x&prime; = y, y&prime; = &minus;(g/L)sin x &minus; (b/m)y: [f<sub>y</sub>] = 1, [g<sub>x</sub>] = s<sup>&minus;2</sup>, sehingga [&Delta;] = s<sup>&minus;2</sup> dan [&tau;] = [b/m] = s<sup>&minus;1</sup> (konsisten!). Latihan: apakah satuan nilai eigen &lambda; selalu sama untuk matriks Jacobian 2&times;2 dan 3&times;3? (Kunci: ya, selalu waktu<sup>&minus;1</sup>.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan satuan tidak memerlukan angka numerik.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga keakuratan model fisik Bab 16 dan 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan nilai &tau; dan &Delta; secara langsung tanpa mengingat bahwa dimensinya berbeda (s<sup>&minus;1</sup> vs s<sup>&minus;2</sup>).</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Tabel Jacobian dan jenis titik</h2></summary>

<p><strong>Catatan:</strong> Bab ini menghimpun seluruh aturan klasifikasi nilai eigen (&tau;, &Delta;, D), status hiperbolisitas, dan berlakunya teorema Hartman-Grobman ke dalam satu tabel induk acuan.</p>

  <details>
  <summary><h3>A. Kolom sistem</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang struktur kolom identifikasi untuk sistem 2D (titik seimbang, matriks J(x*, y*), nilai &tau;, &Delta;, dan D) (Strogatz, 2015, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom 1: nama sistem / label titik (x*, y*)</li>
    <li>Kolom 2: matriks Jacobian 2&times;2 yang sudah dievaluasi</li>
    <li>Kolom 3–4: jejak &tau;, determinan &Delta;, dan diskriminan D = &tau;<sup>2</sup> &minus; 4&Delta;</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tabel induk menyatukan proses hitung aljabar dan pembacaan klasifikasi agar setiap baris dapat diaudit secara independen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Isi nilai &tau; dan &Delta; langsung dari matriks yang telah dievaluasi, bukan dari rumus simbolik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk titik (0, 2) sistem Lotka-Volterra Bab 3B: J = [[&minus;1, 0], [&minus;2, &minus;2]], &tau; = &minus;3, &Delta; = 2, D = 1. Latihan: berapa nilai kolom &tau;, &Delta;, D untuk matriks identitas I = [[1, 0], [0, 1]]? (Kunci: &tau; = 2, &Delta; = 1, D = 0.)</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk sistem planar; sistem 3D memakai kolom daftar tiga nilai eigen.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 3 dan 5 dalam format terpadu.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan nilai &tau; dari titik seimbang satu dengan &Delta; dari titik seimbang lain.</p>
  </details>

  <details>
  <summary><h3>B. Kolom jenis titik hasil linearisasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengisi kolom klasifikasi, status hiperbolik, dan status keberlakuan Hartman-Grobman bagi seluruh tujuh kasus bidang (&tau;, &Delta;) (Perko, 2001, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>&Delta; &lt; 0: Pelana (Hiperbolik, Ya, Tak Stabil)</li>
    <li>&Delta; &gt; 0, &tau; &lt; 0, D &gt; 0 / D &lt; 0: Simpul Stabil / Spiral Stabil (Hiperbolik, Ya)</li>
    <li>&Delta; &gt; 0, &tau; &gt; 0, D &gt; 0 / D &lt; 0: Simpul / Spiral Tak Stabil (Hiperbolik, Ya)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua baris terakhir khusus menandai kasus non-hiperbolik (&tau; = 0, &Delta; &gt; 0: pusat linier, Tidak; dan &Delta; = 0: nilai eigen nol, Tidak) yang memerlukan metode lanjutan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lengkapi setiap baris dengan tanda ya/tidak pada kolom Hartman-Grobman.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk &tau; = &minus;4, &Delta; = 4 (D = 0): simpul bintang/cacat stabil asimptotik, Hiperbolik: Ya (karena Re(&lambda;) = &minus;2 &ne; 0), Hartman-Grobman: Ya. Latihan: bagaimana isi kolom Hiperbolik untuk &tau; = 0, &Delta; = 9? (Kunci: Tidak, karena &lambda; = &plusmn;3i memiliki Re(&lambda;) = 0.)</p>

  <h4>Batas Cakupan</h4>
  <p>Menegaskan pemisahan tegas antara kasus D = 0 dan kasus Re(&lambda;) = 0.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi referensi utama bagi Bab 14–18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis status Hiperbolik: Tidak pada simpul bintang/cacat (&tau; = &minus;4, &Delta; = 4).</p>
  </details>

  <details>
  <summary><h3>C. Contoh pengisian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengisi tabel lengkap empat baris untuk sistem persaingan Lotka-Volterra dan tiga baris untuk pendulum teredam (Boyce et al., 2017, Bab 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Baris Lotka-Volterra: (0,0), (0,2), (3,0), (1,1)</li>
    <li>Baris pendulum teredam (b = 0,5): (0,0) spiral stabil, (&plusmn;&pi;, 0) pelana</li>
    <li>Uji silang bahwa semua baris hiperbolik terverifikasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengisi dua sistem kontras sekaligus memperlihatkan pola berulang yang memudahkan diagnosis sistem baru.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis terlebih dahulu seluruh titik seimbang dari Bab 2 lalu lengkapi kolom demi kolom.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada pendulum teredam x&prime; = y, y&prime; = &minus;sin x &minus; 0,5y: di (0, 0), J = [[0, 1], [&minus;1, &minus;0,5]], &tau; = &minus;0,5, &Delta; = 1, D = &minus;3,75 (spiral stabil); di (&pi;, 0), J = [[0, 1], [1, &minus;0,5]], &tau; = &minus;0,5, &Delta; = &minus;1 (pelana). Latihan: bagaimana jenis (0, 0) bila gesekan b = 0? (Kunci: &tau; = 0, &Delta; = 1, pusat linier tak hiperbolik.)</p>

  <h4>Batas Cakupan</h4>
  <p>Nilai parameter pendulum b = 0,5 dipilih agar D &lt; 0 jelas.</p>

  <h4>Keterkaitan</h4>
  <p>Mengantar ke analisis lengkap Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah tanda entri g<sub>x</sub> = &minus;cos x di x = &pi; (seharusnya +1, bukan &minus;1).</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa tanda determinan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan tanda determinan &Delta; sebagai saringan cepat untuk memisahkan pelana dari titik non-pelana serta memeriksa kestabilan lokal (Khalil, 2002, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>&Delta; &lt; 0 selalu langsung berarti pelana (tak stabil) tanpa perlu menghitung &tau; atau D</li>
    <li>&Delta; &gt; 0 mewajibkan cek tanda &tau; (&tau; &lt; 0 stabil asimptotik, &tau; &gt; 0 tak stabil, &tau; = 0 tak hiperbolik)</li>
    <li>&Delta; = 0 berarti ada minimal satu nilai eigen tepat 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji determinan terlebih dahulu menghemat separuh pekerjaan pada setiap sistem yang memuat titik pelana.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lingkari setiap baris bertanda &Delta; &lt; 0 dan beri label Pelana segera.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada reaksi kimia dua zat (Bab 18), &Delta; = 1 &gt; 0 selalu konstan untuk semua parameter b, sehingga seluruh nasib kestabilan hanya ditentukan oleh tanda &tau; = b &minus; 2. Latihan: apakah mungkin ada titik stabil asimptotik 2D dengan &Delta; &lt; 0? (Kunci: tidak mungkin, karena hasil kali dua bilangan negatif maupun pasangan konjugat kompleks selalu positif.)</p>

  <h4>Batas Cakupan</h4>
  <p>Aturan &Delta; &gt; 0 untuk stabilitas khusus untuk dimensi 2 (dimensi 3 mensyaratkan &Delta; &lt; 0 karena tiga bilangan negatif!).</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan Bab 13C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan syarat &Delta; &gt; 0 pada sistem 3D (padahal tiga nilai eigen negatif menghasilkan determinan negatif).</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengarsipkan catatan verifikasi akhir bersama setiap tabel Jacobian agar siap diaudit (Boyce et al., 2017, Bab 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti bahwa semua (x*, y*) memenuhi f = g = 0</li>
    <li>Bukti cek silang &lambda;<sub>1</sub> + &lambda;<sub>2</sub> = &tau; dan &lambda;<sub>1</sub>&lambda;<sub>2</sub> = &Delta;</li>
    <li>Pernyataan batas lokal pada setiap kesimpulan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tabel yang disertai tiga catatan verifikasi di bawahnya tidak menyisakan ruang untuk salah tanda tersembunyi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bubuhkan satu baris catatan singkat di bawah tabel untuk setiap titik non-hiperbolik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sistem berparameter, tambahkan pula nilai ambang &mu;<sub>c</sub> tempat &tau; atau &Delta; melintasi nol. Latihan: cek apakah &lambda;<sub>1</sub> = &minus;1 + i dan &lambda;<sub>2</sub> = &minus;1 &minus; i memenuhi &lambda;<sub>1</sub> + &lambda;<sub>2</sub> = &tau; = &minus;2 dan &lambda;<sub>1</sub>&lambda;<sub>2</sub> = &Delta; = 2. (Kunci: jumlah = &minus;2 dan hasil kali = 1 &minus; i<sup>2</sup> = 2, cocok.)</p>

  <h4>Batas Cakupan</h4>
  <p>Format baku bagi laporan Bab 18.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan disiplin kerja untuk seluruh bab latihan.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menuliskan label stabil/tak stabil tanpa mencantumkan matriks J dan nilai &tau;, &Delta;.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Kesalahan umum linearisasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menghimpun kekeliruan paling sering saat menghitung Jacobian dan menerapkan teorema Hartman-Grobman, dilengkapi prosedur koreksi cepat berbasis bukti aljabar.</p>

  <details>
  <summary><h3>A. Menilai di titik bukan seimbang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi dan memperbaiki kesalahan mengevaluasi Jacobian pada titik (x<sub>0</sub>, y<sub>0</sub>) yang tidak memenuhi f = g = 0 (Boyce et al., 2017, Bab 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ciri kesalahan: munculnya konstanta tak nol setelah substitusi u = x &minus; x<sub>0</sub></li>
    <li>Dampak: nilai eigen Jacobian tidak menyatakan kestabilan apa pun di titik tersebut</li>
    <li>Contoh pada x&prime; = x<sup>2</sup> &minus; 1 di titik (0, 0)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Matriks Jacobian selalu dapat dihitung di titik mana pun, tetapi nilai eigennya hanya bermakna untuk klasifikasi kestabilan tepat di titik seimbang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Wajib tuliskan verifikasi numerik f(x*, y*) = 0 dan g(x*, y*) = 0 sebelum menghitung J.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada x&prime; = x<sup>2</sup> &minus; 1, y&prime; = &minus;y: jika diuji di (0, 0) diperoleh x&prime; = &minus;1 &ne; 0, sehingga J(0, 0) = [[0, 0], [0, &minus;1]] tidak boleh dipakai. Titik seimbang sejatinya adalah (1, 0) dan (&minus;1, 0). Latihan: uji apakah (1, 0) valid dan tentukan nilai eigennya. (Kunci: f = 0, g = 0 valid; J(1, 0) = [[2, 0], [0, &minus;1]], pelana.)</p>

  <h4>Batas Cakupan</h4>
  <p>Kesalahan paling fatal pada ujian linearisasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan pengaman Bab 1F dan 4F.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung memasukkan (0, 0) ke Jacobian karena kebiasaan soal selalu berpusat di titik asal.</p>
  </details>

  <details>
  <summary><h3>B. Lupa turunan parsial silang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperbaiki kekeliruan menghilangkan turunan parsial f<sub>y</sub> dan g<sub>x</sub> pada sistem yang saling terkopel (Strogatz, 2015, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada sistem x&prime; = x(2 &minus; y), y&prime; = y(x &minus; 1), suku xy memberi turunan silang &minus;x dan +y</li>
    <li>Menghapus turunan silang mengubah matriks menjadi diagonal dan menghancurkan osilasi</li>
    <li>Uji ulang memakai aturan hasil kali</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suku silang seperti xy atau sin(y) di persamaan pertama adalah penghubung antarpeubah yang menciptakan perilaku spiral atau pusat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai setiap peubah y yang muncul di persamaan x&prime; dan setiap peubah x yang muncul di persamaan y&prime; sebelum menurunkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila seseorang lupa entri f<sub>y</sub> = &minus;x dan g<sub>x</sub> = y di titik (1, 2), matriksnya menjadi [[0, 0], [0, 0]] (salah total!), padahal matriks sebenarnya [[0, &minus;1], [2, 0]] (pusat linier!). Latihan: hitung f<sub>y</sub> dan g<sub>x</sub> untuk x&prime; = x &minus; e<sup>y</sup>, y&prime; = sin(x) &minus; y di (0, 0). (Kunci: f<sub>y</sub> = &minus;1 dan g<sub>x</sub> = +1.)</p>

  <h4>Batas Cakupan</h4>
  <p>Sering muncul pada sistem ekologi dan kimia.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi disiplin penyusunan Bab 3A.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap turunan parsial terhadap y dari konstanta kali x selalu nol meskipun x dikalikan y.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan stabil tanpa uji</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kesalahan menyimpulkan kestabilan dari linearisasi saat Re(&lambda;) = 0 atau dari determinan positif saja (Khalil, 2002, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Salah 1: menyimpulkan stabil saat &Delta; &gt; 0 tanpa memeriksa tanda &tau; (bisa simpul/spiral tak stabil!)</li>
    <li>Salah 2: menyimpulkan pusat sejati hanya dari &tau; = 0, &Delta; &gt; 0</li>
    <li>Salah 3: menyimpulkan stabil global dari nilai eigen lokal negatif</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiga jalan pintas ini melanggar syarat teorema Hartman-Grobman dan menghasilkan kesimpulan berlawanan dari dinamika sebenarnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan ketiga hal tercetak eksplisit: cek &Delta;, cek &tau; (atau seluruh Re(&lambda;)), dan cantumkan label lokal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada J = [[2, &minus;1], [1, 2]]: &Delta; = 5 &gt; 0 tetapi &tau; = +4 &gt; 0, sehingga titik sebenarnya spiral tak stabil! Latihan: apakah informasi &Delta; = 4 saja cukup untuk menentukan kestabilan? (Kunci: tidak cukup, harus mengetahui tanda &tau;.)</p>

  <h4>Batas Cakupan</h4>
  <p>Menjadi saringan kesalahan logika utama.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatu dengan aturan Bab 6A dan 12D.</p>

  <h4>Kesalahan umum</h4>
  <p>Berhenti membaca kriteria pada saat mendapati &Delta; &gt; 0.</p>
  </details>

  <details>
  <summary><h3>D. Cara memperbaiki</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan prosedur koreksi empat langkah setiap kali menemui keraguan pada hasil linearisasi (Perko, 2001, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: verifikasi f(x*, y*) = 0 dan g(x*, y*) = 0</li>
    <li>Langkah 2: tulis ulang J(x, y) simbolik lalu cek silang keempat turunan parsial</li>
    <li>Langkah 3: cek &tau; = &lambda;<sub>1</sub> + &lambda;<sub>2</sub> dan &Delta; = &lambda;<sub>1</sub>&lambda;<sub>2</sub>; Langkah 4: uji arah 1 titik sampel</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji arah satu titik sampel di dekat (x*, y*) langsung membongkar kesalahan tanda pelana maupun arah rotasi spiral.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih gangguan kecil (&epsilon;, 0) dengan &epsilon; = 0,01 lalu hitung tanda (x&prime;, y&prime;) dari persamaan nonlinier asli.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika linearisasi menyatakan simpul stabil tetapi di (x* + 0,01, y*) persamaan asli memberi x&prime; = +0,05 &gt; 0 (menjauh), pasti ada salah tanda di Jacobian. Latihan: uji tanda f pada x&prime; = &minus;x + x<sup>2</sup> di x = 0,01 dan x = &minus;0,01. (Kunci: di 0,01 negatif (&minus;0,0099) menuju 0; di &minus;0,01 positif (+0,0101) menuju 0, konsisten stabil.)</p>

  <h4>Batas Cakupan</h4>
  <p>Bisa dikerjakan dalam kurang dari satu menit tanpa alat bantu rumit.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi protokol audit diri sebelum menulis kesimpulan Bab 14–18.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menerima keluaran matriks tanpa cek satu titik uji numerik.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menyusun Jacobian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi dan memperbaiki kesalahan substitusi nilai numerik sebelum menurunkan turunan parsial (Boyce et al., 2017, Bab 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Salah: menghitung f(1, 2) = 0 lalu menurunkan d/dx(0) = 0</li>
    <li>Benar: hitung f<sub>x</sub>(x, y) simbolik terlebih dahulu, baru substitusi x = 1, y = 2</li>
    <li>Contoh pada f(x, y) = x<sup>2</sup> + y &minus; 3 di (1, 2)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Urutan operasi diferensiasi dan evaluasi tidak boleh ditukar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu tulis J(x, y) sebagai fungsi peubah (x, y) di baris terpisah sebelum baris J(x*, y*).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk f = x<sup>2</sup> + y &minus; 3: f<sub>x</sub> = 2x dan f<sub>y</sub> = 1; baru setelah itu di (1, 2) diperoleh (2, 1), bukan (0, 0). Latihan: lakukan hal sama untuk g(x, y) = e<sup>xy</sup> &minus; 1 di (0, 2). (Kunci: g<sub>x</sub> = ye<sup>xy</sup>, g<sub>y</sub> = xe<sup>xy</sup>; di (0, 2) diperoleh (2, 0).)</p>

  <h4>Batas Cakupan</h4>
  <p>Kesalahan pemula yang sangat sering terjadi.</p>

  <h4>Keterkaitan</h4>
  <p>Mempertegas alur Bab 3B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menurunkan konstanta hasil evaluasi titik seimbang.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa jenis titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengoreksi salah klasifikasi antara simpul cacat stabil (&tau; negatif, D = 0) dan titik tak hiperbolik (&tau; = 0 atau &Delta; = 0) (Strogatz, 2015, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Simpul cacat J = [[&minus;1, 1], [0, &minus;1]] memiliki &lambda; = &minus;1, &minus;1 (Re = &minus;1 &lt; 0)</li>
    <li>Masih hiperbolik kuat sehingga tetap stabil asimptotik lokal</li>
    <li>Perbedaannya dari pusat (&lambda; = &plusmn;i) yang Re = 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Meskipun D = 0 membuat potret fase linier berada di batas simpul-spiral, jarak nilai eigen ke sumbu imajiner tetap 1 sehingga kestabilannya kebal terhadap suku nonlinier.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk D = 0, langsung baca Re(&lambda;) = &tau;/2: bila &tau; &ne; 0 maka titik tetap hiperbolik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika J = [[&minus;2, 1], [0, &minus;2]] ditambah gangguan nonlinier kecil, jenisnya bisa bergeser sedikit menjadi spiral stabil atau simpul stabil, tetapi kestabilan asimptotiknya pasti bertahan. Latihan: bagaimana status hiperbolik J = [[3, 0], [0, 3]]? (Kunci: hiperbolik, karena Re(&lambda;) = +3 &ne; 0; simpul tak stabil.)</p>

  <h4>Batas Cakupan</h4>
  <p>Menegaskan perbedaan kritis antara D = 0 dan Re(&lambda;) = 0.</p>

  <h4>Keterkaitan</h4>
  <p>Menyelaraskan Bab 5C dan Bab 12B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut setiap kasus akar kembar sebagai kasus non-hiperbolik.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan Jacobian</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyediakan soal terpandu penyusunan dan evaluasi matriks Jacobian untuk sistem dua peubah, tiga peubah, dan fungsi transenden campuran.</p>

  <details>
  <summary><h3>A. Soal dua peubah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencari titik seimbang dan menyusun Jacobian lengkap untuk x&prime; = x &minus; xy, y&prime; = &minus;y + xy (Boyce et al., 2017, Bab 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua titik seimbang: (0, 0) dan (1, 1)</li>
    <li>Jacobian simbolik J(x, y) = [[1 &minus; y, &minus;x], [y, x &minus; 1]]</li>
    <li>Evaluasi di kedua titik dan cek &tau;, &Delta;</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sistem Lotka-Volterra klasik ini memperlihatkan perbedaan tajam antara titik hiperbolik pelana dan titik non-hiperbolik pusat linier.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung J(0, 0) dan J(1, 1) secara terpisah lalu tulis nilai &tau; dan &Delta; keduanya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>J(0, 0) = [[1, 0], [0, &minus;1]] (&Delta; = &minus;1, pelana hiperbolik). J(1, 1) = [[0, &minus;1], [1, 0]] (&tau; = 0, &Delta; = 1, pusat linier tak hiperbolik). Latihan: berapa nilai eigen kedua titik tersebut? (Kunci: di (0, 0) adalah 1 dan &minus;1; di (1, 1) adalah &plusmn;i.)</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau titik seimbang real di kuadran pertama.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji kembali Bab 2A dan 3A.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan tanda minus pada entri f<sub>y</sub> = &minus;x.</p>
  </details>

  <details>
  <summary><h3>B. Soal tiga peubah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun matriks Jacobian 3&times;3 dan mengevaluasinya pada sistem x&prime; = &sigma;(y &minus; x), y&prime; = x(&rho; &minus; z) &minus; y, z&prime; = xy &minus; &beta;z di titik (0, 0, 0) (Strogatz, 2015, Bab 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Baris 1: [&minus;&sigma;, &sigma;, 0]</li>
    <li>Baris 2: [&rho; &minus; z, &minus;1, &minus;x]</li>
    <li>Baris 3: [y, x, &minus;&beta;]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sistem Lorenz ini menjadi contoh populer Jacobian 3&times;3 yang masih dapat dianalisis secara manual di titik asal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan (x, y, z) = (0, 0, 0) sehingga matriks menjadi blok segitiga atas dengan blok kiri atas 2&times;2 dan entri pojok kanan bawah &minus;&beta;.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>J(0, 0, 0) = [[&minus;&sigma;, &sigma;, 0], [&rho;, &minus;1, 0], [0, 0, &minus;&beta;]]. Nilai eigen ketiga langsung terbaca &lambda;<sub>3</sub> = &minus;&beta; &lt; 0; dua nilai eigen lainnya dari blok 2&times;2 memenuhi &tau; = &minus;(&sigma; + 1) &lt; 0 dan &Delta; = &sigma;(1 &minus; &rho;). Latihan: untuk &sigma; = 10, &beta; = 8/3, di nilai &rho; berapa titik asal kehilangan kestabilan? (Kunci: saat &Delta; = 0 yaitu &rho; = 1.)</p>

  <h4>Batas Cakupan</h4>
  <p>Dinamika kekacauan Lorenz dibahas penuh di Buku 26.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas keterampilan Jacobian ke ruang berdimensi 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menaruh entri &minus;x pada posisi (2, 3) saat menyusun Jacobian simbolik.</p>
  </details>

  <details>
  <summary><h3>C. Soal campuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun Jacobian sistem transenden x&prime; = e<sup>y</sup> &minus; 1, y&prime; = &minus;x + sin(y) di titik (0, 0) (Perko, 2001, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji seimbang: e<sup>0</sup> &minus; 1 = 0 dan 0 + sin 0 = 0</li>
    <li>Jacobian simbolik [[0, e<sup>y</sup>], [&minus;1, cos y]]</li>
    <li>Evaluasi di (0, 0): [[0, 1], [&minus;1, 1]]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi eksponensial dan trigonometri sering terasa rumit, tetapi di titik seimbang sederhana turunannya langsung berubah menjadi angka bulat 0, 1, atau &minus;1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung turunan parsial terlebih dahulu lalu evaluasi e<sup>0</sup> = 1 dan cos 0 = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di (0, 0): &tau; = 1 &gt; 0, &Delta; = 0 &minus; (&minus;1) = 1 &gt; 0, D = 1 &minus; 4 = &minus;3 &lt; 0, sehingga berupa spiral tak stabil hiperbolik (&lambda; = 0,5 &plusmn; (&radic;3/2)i). Latihan: tentukan arah putaran spiral di dekat (0, 0). (Kunci: di (u, v) = (1, 0), v&prime; = &minus;1 &lt; 0, searah jarum jam.)</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berfokus pada titik (0, 0).</p>

  <h4>Keterkaitan</h4>
  <p>Melatih kepercayaan diri terhadap fungsi tak polinomial.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengganti cos 0 menjadi 0 saat mengevaluasi g<sub>y</sub>.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi ketiga hasil Jacobian (Subbab A, B, C) menggunakan pengecekan ekspansi Taylor orde satu (Khalil, 2002, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan e<sup>y</sup> &minus; 1 &approx; y dan sin y &approx; y di dekat 0</li>
    <li>Bandingkan u&prime; = v, v&prime; = &minus;u + v terhadap matriks [[0, 1], [&minus;1, 1]]</li>
    <li>Pastikan nol perbedaan tanda</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengganti fungsi transenden dengan suku pertama deret Maclaurin adalah cara cek cepat yang sangat efektif di sekitar (0, 0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cocokkan koefisien tiap suku u, v, w secara langsung terhadap baris-baris matriks Jacobian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Subbab C: x&prime; = e<sup>y</sup> &minus; 1 &approx; y dan y&prime; = &minus;x + sin y &approx; &minus;x + y menghasilkan matriks [[0, 1], [&minus;1, 1]], cocok 100%. Latihan: berapa ekspansi orde satu sistem Lorenz di (0, 0, 0)? (Kunci: x&prime; = &sigma;(y &minus; x), y&prime; = &rho;x &minus; y, z&prime; = &minus;&beta;z.)</p>

  <h4>Batas Cakupan</h4>
  <p>Metode cek cepat berlaku khusus di sekitar titik asal.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 4B dan Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpan suku kuadrat seperti xy saat mengevaluasi aproksimasi linier.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa jenis titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi apakah ketiga titik seimbang pada Subbab A–C memenuhi syarat teorema Hartman-Grobman (Strogatz, 2015, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lotka-Volterra (0, 0): Ya (pelana); (1, 1): Tidak (pusat linier)</li>
    <li>Lorenz (0, 0, 0) untuk &rho; = 0,5: Ya (stabil asimptotik)</li>
    <li>Sistem campuran (0, 0): Ya (spiral tak stabil)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Merangkum status hiperbolisitas tiap soal menutup celah kesimpulan berlebihan pada laporan akhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis nilai min<sub>j</sub> |Re(&lambda;<sub>j</sub>)| untuk setiap titik hiperbolik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sistem campuran Subbab C, |Re(&lambda;)| = 0,5 &gt; 0 sehingga memenuhi syarat. Pada Lotka-Volterra (1, 1), Re(&lambda;) = 0 sehingga wajib ditangani dengan fungsi kekal. Latihan: pada Lorenz (&sigma; = 10, &beta; = 8/3, &rho; = 2), apakah (0, 0, 0) stabil atau pelana 3D? (Kunci: &Delta; = 10(1 &minus; 2) = &minus;10 &lt; 0, sehingga satu nilai eigen positif dan dua negatif: pelana 3D.)</p>

  <h4>Batas Cakupan</h4>
  <p>Seluruh pemeriksaan berdasar pada nilai eigen terhitung.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan latihan klasifikasi Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan titik (1, 1) Lotka-Volterra hiperbolik karena &Delta; = 1 &ne; 0.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Latihan klasifikasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih penggolongan cepat dan akurat berbagai matriks Jacobian ke kategori simpul, pelana, spiral, dan kasus non-hiperbolik beserta arah alirannya.</p>

  <details>
  <summary><h3>A. Soal simpul</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasikan sistem dengan simpul stabil dan simpul tak stabil sekaligus menentukan arah lintasan dominan (Boyce et al., 2017, Bab 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>J<sub>1</sub> = [[&minus;3, 1], [1, &minus;3]] (&lambda; = &minus;2, &minus;4)</li>
    <li>J<sub>2</sub> = [[2, 1], [0, 5]] (&lambda; = 2, 5)</li>
    <li>Penentuan vektor eigen mode lambat dan cepat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada simpul, semua lintasan bergerak satu arah tanpa berputar; membandingkan magnitudo nilai eigen langsung memberi arah singgung kurva.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung &tau;, &Delta;, D lalu cari vektor eigen dari (J &minus; &lambda;I)v = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada J<sub>1</sub>: &tau; = &minus;6, &Delta; = 8, D = 4 &gt; 0 (simpul stabil). Mode lambat &lambda; = &minus;2 memiliki vektor eigen (1, 1)<sup>T</sup>, sehingga semua lintasan masuk menyinggung garis y = x. Latihan: berapa &tau;, &Delta;, D untuk J<sub>2</sub> = [[2, 1], [0, 5]]? (Kunci: &tau; = 7, &Delta; = 10, D = 49 &minus; 40 = 9 &gt; 0; simpul tak stabil.)</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada dua nilai eigen real berbeda.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 5A dan 11D.</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar antara arah garis masuk (mode lambat) dan mode cepat.</p>
  </details>

  <details>
  <summary><h3>B. Soal pelana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan arah manifol stabil (masuk) dan manifol tak stabil (keluar) dari sistem pelana J = [[1, 2], [2, 1]] (Strogatz, 2015, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>&tau; = 2, &Delta; = 1 &minus; 4 = &minus;3 &lt; 0 (pelana)</li>
    <li>Nilai eigen &lambda;<sub>1</sub> = &minus;1 (stabil) dan &lambda;<sub>2</sub> = +3 (tak stabil)</li>
    <li>Vektor eigen: v<sub>1</sub> = (1, &minus;1)<sup>T</sup> dan v<sub>2</sub> = (1, 1)<sup>T</sup></li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tanda nilai eigen langsung memisahkan arah garis pemisah masuk (negatif) dari arah garis menjauh (positif).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Faktorkan persamaan karakteristik &lambda;<sup>2</sup> &minus; 2&lambda; &minus; 3 = (&lambda; &minus; 3)(&lambda; + 1) = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lintasan yang bermula tepat sepanjang garis y = &minus;x meluncur masuk ke (0, 0) seperti e<sup>&minus;t</sup>; lintasan di luar garis itu akhirnya meluncur keluar sejajar garis y = x seperti e<sup>3t</sup>. Latihan: cek apakah Jv<sub>2</sub> = 3v<sub>2</sub> untuk v<sub>2</sub> = (1, 1)<sup>T</sup>. (Kunci: (1+2, 2+1)<sup>T</sup> = (3, 3)<sup>T</sup> = 3v<sub>2</sub>, tepat.)</p>

  <h4>Batas Cakupan</h4>
  <p>Arah garis singgung berlaku lokal di sekitar titik seimbang.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman geometris Bab 6C dan 11C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar garis masuk dan garis keluar karena salah mencocokkan tanda nilai eigen ke vektor eigennya.</p>
  </details>

  <details>
  <summary><h3>C. Soal campuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasikan himpunan empat matriks sekaligus secara cepat memakai diagram (&tau;, &Delta;) (Perko, 2001, Bab 1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>M<sub>1</sub>: (&tau; = &minus;1, &Delta; = 2); M<sub>2</sub>: (&tau; = 0, &Delta; = 4)</li>
    <li>M<sub>3</sub>: (&tau; = &minus;4, &Delta; = 3); M<sub>4</sub>: (&tau; = 3, &Delta; = &minus;2)</li>
    <li>Pengurutan mana yang hiperbolik dan mana yang stabil</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Berlatih membaca langsung dari pasangan (&tau;, &Delta;) membangun refleks analitik yang jauh lebih cepat daripada selalu memfaktorkan matriks.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi D = &tau;<sup>2</sup> &minus; 4&Delta; hanya bila &Delta; &gt; 0 dan &tau; &ne; 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>M<sub>1</sub>: D = &minus;7 (spiral stabil, hiperbolik). M<sub>2</sub>: pusat linier (non-hiperbolik!). M<sub>3</sub>: D = 4 (simpul stabil, hiperbolik). M<sub>4</sub>: pelana (hiperbolik tak stabil). Latihan: mana dari keempatnya yang tidak memenuhi teorema Hartman-Grobman? (Kunci: M<sub>2</sub>, karena &tau; = 0 dan &Delta; &gt; 0.)</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada matriks 2&times;2.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan penuh tabel Bab 12B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung D pada kasus &Delta; &lt; 0 padahal sudah pasti pelana.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji ulang hasil klasifikasi Subbab C dengan menghitung akar eksplisit untuk M<sub>1</sub> dan M<sub>3</sub> (Boyce et al., 2017, Bab 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>M<sub>1</sub>: &lambda; = (&minus;1 &plusmn; i&radic;7)/2</li>
    <li>M<sub>3</sub>: &lambda; = (&minus;4 &plusmn; 2)/2 = &minus;1 dan &minus;3</li>
    <li>Verifikasi jumlah = &tau; dan hasil kali = &Delta;</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Audit balik memastikan tidak ada kesalahan aritmatika tanda pada D = &tau;<sup>2</sup> &minus; 4&Delta;.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan kedua akar hasil perhitungan: untuk M<sub>1</sub>, (1/4)(1 + 7) = 8/4 = 2 = &Delta;.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk M<sub>3</sub>: (&minus;1) + (&minus;3) = &minus;4 = &tau; dan (&minus;1)(&minus;3) = 3 = &Delta;, keduanya cocok sempurna. Latihan: berapa frekuensi sudut &omega; osilasi pada M<sub>1</sub>? (Kunci: &radic;7/2 &approx; 1,32288 rad/s.)</p>

  <h4>Batas Cakupan</h4>
  <p>Prosedur audit singkat.</p>

  <h4>Keterkaitan</h4>
  <p>Mengikuti standar Bab 13D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis bagian imajiner sebagai &radic;7 alih-alih &radic;7/2 akibat lupa membagi 2.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merapikan daftar klasifikasi beserta indikator stabilitas, hiperbolisitas, dan arah utama ke dalam ringkasan terstruktur (Strogatz, 2015, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Status stabil asimptotik: hanya M<sub>1</sub> dan M<sub>3</sub></li>
    <li>Status tak stabil: M<sub>4</sub></li>
    <li>Status tak pasti/non-hiperbolik: M<sub>2</sub></li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menyajikan klasifikasi menurut kategori kestabilan memudahkan pengambilan keputusan rekayasa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kelompokkan titik ke dalam tiga ember: aman stabil, pasti tak stabil, dan butuh uji lanjut nonlinier.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengelompokan ini langsung terlihat jelas tanpa membaca ulang matriks asal. Latihan: jika suatu sistem nonlinier memiliki M<sub>2</sub> di titik (0, 0), apa langkah analisis berikutnya? (Kunci: gunakan koordinat polar, fungsi kekal, atau fungsi Lyapunov di Buku 23.)</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup blok latihan aljabar sebelum soal cerita Bab 16.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi format ringkas bagi Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan M<sub>2</sub> ke dalam kelompok aman stabil.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Soal cerita pendulum dengan gesekan</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengolah model klasik pendulum teredam secara menyeluruh: dari persamaan gerak sudut hingga linearisasi dan tafsiran fisis di posisi bawah maupun posisi tegak atas.</p>

  <details>
  <summary><h3>A. Membaca model</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah ODE orde dua pendulum teredam &theta;&Prime; + b&theta;&prime; + &omega;<sub>0</sub><sup>2</sup> sin &theta; = 0 menjadi sistem planar orde satu (Strogatz, 2015, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi peubah keadaan x = &theta; (sudut) dan y = &theta;&prime; (kecepatan sudut)</li>
    <li>Sistem planar: x&prime; = y, y&prime; = &minus;&omega;<sub>0</sub><sup>2</sup> sin x &minus; by</li>
    <li>Asumsi parameter b &gt; 0 (gesekan viskos) dan &omega;<sub>0</sub> = &radic;(g/L) &gt; 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menetapkan satuan dan tanda positif parameter b dan &omega;<sub>0</sub> di awal mencegah salah tanda ketika mengevaluasi nilai eigen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis sistem orde satu dan cari seluruh titik seimbang dari x&prime; = 0, y&prime; = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk contoh numerik &omega;<sub>0</sub> = 2 rad/s (yakni g/L = 4 s<sup>&minus;2</sup>) dan b = 1 s<sup>&minus;1</sup>: x&prime; = y, y&prime; = &minus;4 sin x &minus; y. Titik seimbangnya (k&pi;, 0) dengan k bulat. Latihan: sebutkan dua titik seimbang utama yang mewakili satu siklus penuh [0, 2&pi;). (Kunci: (0, 0) posisi bawah dan (&pi;, 0) posisi tegak atas.)</p>

  <h4>Batas Cakupan</h4>
  <p>Gesekan dianggap linier viskos terhadap kecepatan sudut.</p>

  <h4>Keterkaitan</h4>
  <p>Mengembangkan contoh Bab 2B dan 12C.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah memasukkan tanda +by alih-alih &minus;by sehingga sistem justru menerima energi.</p>
  </details>

  <details>
  <summary><h3>B. Melinearkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun matriks Jacobian pendulum teredam dan mengevaluasinya di (0, 0) serta (&pi;, 0) (Boyce et al., 2017, Bab 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jacobian simbolik J(x, y) = [[0, 1], [&minus;4 cos x, &minus;1]]</li>
    <li>Di (0, 0): cos 0 = +1 memberi J(0, 0) = [[0, 1], [&minus;4, &minus;1]]</li>
    <li>Di (&pi;, 0): cos &pi; = &minus;1 memberi J(&pi;, 0) = [[0, 1], [4, &minus;1]]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tanda cos x yang berbalik antara 0 (+1) dan &pi; (&minus;1) adalah sebab matematis tunggal mengapa posisi bawah stabil sedangkan posisi atas tidak stabil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung &tau;, &Delta;, dan D untuk kedua titik secara terpisah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di (0, 0): &tau; = &minus;1, &Delta; = 4, D = 1 &minus; 16 = &minus;15 &lt; 0, nilai eigen &lambda; = &minus;0,5 &plusmn; (&radic;15/2)i. Di (&pi;, 0): &tau; = &minus;1, &Delta; = &minus;4 &lt; 0, nilai eigen &lambda; = (&minus;1 &plusmn; &radic;17)/2 (&approx; +1,562 dan &minus;2,562). Latihan: hitung &lambda; untuk posisi (&minus;&pi;, 0). (Kunci: identik dengan (&pi;, 0) karena cos(&minus;&pi;) = &minus;1.)</p>

  <h4>Batas Cakupan</h4>
  <p>Menggunakan nilai angka &omega;<sub>0</sub> = 2, b = 1.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi inti verifikasi Bab 16C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengganti sin x dengan x di sekitar &theta; = &pi; alih-alih &minus;(&theta; &minus; &pi;).</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan kedua titik seimbang pendulum teredam berdasarkan nilai eigen dan arah osilasi fisisnya (Khalil, 2002, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>(0, 0) spiral stabil asimptotik: ayunan mengecil dengan peluruhan e<sup>&minus;0,5t</sup></li>
    <li>Frekuensi sudut teredam &omega; = &radic;15/2 &approx; 1,9365 rad/s (periode 3,245 s)</li>
    <li>(&pi;, 0) pelana tak stabil: meluncur jatuh menjauh dengan laju e<sup>+1,562t</sup></li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gesekan kecil b = 1 membuat frekuensi ayunan teredam (1,9365 rad/s) sedikit lebih lambat daripada frekuensi alami tanpa gesekan (2,0000 rad/s).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai b terhadap batas redaman kritis b<sub>kritis</sub> = 2&omega;<sub>0</sub> = 4 s<sup>&minus;1</sup>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Karena b = 1 &lt; 4, pendulum teredam kurang (underdamped, berosilasi spiral menuju bawah). Jika b dinaikkan menjadi 5 &gt; 4, posisi (0, 0) berubah menjadi simpul stabil tanpa osilasi. Latihan: berapakah nilai b kritis agar (0, 0) tepat berada pada batas spiral-simpul untuk &omega;<sub>0</sub> = 2? (Kunci: b = 4 s<sup>&minus;1</sup>, saat D = b<sup>2</sup> &minus; 16 = 0.)</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis valid secara lokal di sekitar kedua keseimbangan.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan rumus periode Bab 11B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengharapkan pendulum tetap berayun di sekitar (&pi;, 0) padahal &Delta; &lt; 0.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa keakuratan aproksimasi linier sin x &approx; x dan arah rotasi di sekitar (0, 0) (Strogatz, 2015, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Di x = 0,2 rad (&approx; 11,5&deg;): sin(0,2) = 0,19867 (galat 0,67%)</li>
    <li>Di x = 1,0 rad (&approx; 57,3&deg;): sin(1,0) = 0,84147 (galat relatif terhadap sin x sebesar 18,8%)</li>
    <li>Arah rotasi di (u, v) = (1, 0): v&prime; = &minus;4 &lt; 0 (searah jarum jam)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Arah putaran searah jarum jam pada bidang (&theta;, &theta;&prime;) selalu terjadi karena di posisi kanan (&theta; &gt; 0), kecepatan sudut berubah negatif (ditarik balik ke kiri).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan deret sin x = x &minus; x<sup>3</sup>/6 untuk menaksir sudut maksimum agar galat tetap kecil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Galat relatif |x &minus; sin x|/x &approx; x<sup>2</sup>/6; agar galat di bawah 1%, diperlukan x &le; &radic;0,06 &approx; 0,245 rad (&approx; 14&deg;). Latihan: hitung galat relatif aproksimasi sin x &approx; x di x = 0,5 rad. (Kunci: (0,5 &minus; 0,47943)/0,47943 = 4,29%.)</p>

  <h4>Batas Cakupan</h4>
  <p>Menegaskan ukuran praktis lingkungan linearisasi.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan Bab 4B dan Bab 10C.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai aproksimasi sudut kecil untuk ayunan 60&deg; tanpa memperhitungkan galat lebih dari 15%.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menyusun Jacobian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memodifikasi model pendulum dengan menambahkan torsi konstan T<sub>0</sub> = 2 lalu mencari titik seimbang baru dan Jacobiannya (Strogatz, 2015, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sistem: x&prime; = y, y&prime; = 2 &minus; 4 sin x &minus; y</li>
    <li>Dari y&prime; = 0 diperoleh sin x = 0,5, yakni x = &pi;/6 (30&deg;) dan x = 5&pi;/6 (150&deg;)</li>
    <li>Jacobian tetap [[0, 1], [&minus;4 cos x, &minus;1]]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Torsi konstan menggeser kedua titik seimbang saling mendekat; saat T<sub>0</sub> mencapai 4 keduanya bertabrakan dan lenyap (bifurkasi saddle-node).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan cos(&pi;/6) = &radic;3/2 dan cos(5&pi;/6) = &minus;&radic;3/2 ke dalam matriks Jacobian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di x = &pi;/6: &Delta; = 2&radic;3 &approx; 3,464 &gt; 0, &tau; = &minus;1 (spiral stabil tergeser). Di x = 5&pi;/6: &Delta; = &minus;2&radic;3 &approx; &minus;3,464 &lt; 0 (pelana tak stabil). Latihan: pada torsi T<sub>0</sub> berapa kedua titik seimbang tepat bergabung? (Kunci: T<sub>0</sub> = 4, saat sin x = 1 atau x = &pi;/2.)</p>

  <h4>Batas Cakupan</h4>
  <p>Menunjukkan transisi alami menuju bifurkasi parameter.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan Bab 9E.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menurunkan suku konstanta 2 menjadi 0 saat membentuk Jacobian.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa jenis titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa apakah kedua titik seimbang pendulum (tanpa dan dengan torsi) memenuhi teorema Hartman-Grobman untuk b &gt; 0 (Perko, 2001, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk T<sub>0</sub> &lt; 4 dan b &gt; 0: seluruh titik hiperbolik</li>
    <li>Untuk b = 0: titik bawah berubah menjadi pusat tak hiperbolik</li>
    <li>Untuk T<sub>0</sub> = 4: kedua titik menyatu dengan &Delta; = 0 (tak hiperbolik)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diagram parameter (b, T<sub>0</sub>) secara utuh menunjukkan di mana saja linearisasi aman dipakai.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa dua syarat bersamaan: b &gt; 0 dan |T<sub>0</sub>| &lt; 4.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila |T<sub>0</sub>| &gt; 4, tidak ada titik seimbang sama sekali sehingga pendulum berotasi terus-menerus tanpa berhenti. Latihan: sebutkan syarat pada b dan T<sub>0</sub> agar titik bawah bersifat stabil asimptotik lokal. (Kunci: b &gt; 0 dan |T<sub>0</sub>| &lt; 4.)</p>

  <h4>Batas Cakupan</h4>
  <p>Penutup analisis pendulum teredam.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan metode kajian kasus Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan ada keseimbangan saat |T<sub>0</sub>| = 5 padahal sin x tidak mungkin bernilai 5/4.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Menaksir kestabilan lokal</h2></summary>

<p><strong>Catatan:</strong> Bab ini memberikan cara menaksir ukuran kasar daerah berlakunya linearisasi dan margin kestabilan sebelum beralih ke metode fungsi Lyapunov global.</p>

  <details>
  <summary><h3>A. Contoh pembanding</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan dua sistem berstabilitas sama di asal untuk menaksir sistem mana yang lebih tahan terhadap gangguan awal (Khalil, 2002, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sistem A: x&prime; = &minus;2x + x<sup>2</sup> (margin linear &lambda; = &minus;2, separatrix x = 2)</li>
    <li>Sistem B: x&prime; = &minus;2x + 8x<sup>2</sup> (margin linear &lambda; = &minus;2, separatrix x = 0,25)</li>
    <li>Perbandingan rasio gangguan aman</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menaksir kestabilan lokal yang baik selalu melaporkan dua angka: margin spektral |Re(&lambda;)| dan batas gangguan saat suku nonlinier mulai menyaingi suku linier.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung jarak gangguan tempat |h(x)| = |Ax| untuk menaksir radius aman kasar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Sistem A, gangguan x = 0,5 masih berada jauh di dalam daerah aman (25% dari separatrix x = 2); pada Sistem B, gangguan x = 0,5 sudah melewati separatrix x = 0,25 sehingga sistem meledak! Latihan: berapa jarak saat suku nonlinier tepat 50% dari suku linier pada Sistem A? (Kunci: x<sup>2</sup> = 0,5(2x) = x memberi x = 1.)</p>

  <h4>Batas Cakupan</h4>
  <p>Estimasi kasar untuk pemandu praktis sebelum konstruksi Lyapunov.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 10E.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya membandingkan nilai eigen &lambda; = &minus;2 lalu menyatakan kedua sistem sama-sama aman.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa kewajaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji kewajaran klaim daerah linearisasi dengan mengecek tanda laju radial dr/dt pada lingkaran uji r = &epsilon; (Strogatz, 2015, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan rr&prime; = xx&prime; + yy&prime;</li>
    <li>Jika rr&prime; &lt; 0 di seluruh lingkaran r = &epsilon;, maka bola tersebut adalah daerah invarian positif (aman!)</li>
    <li>Bila ada titik pada lingkaran dengan rr&prime; &gt; 0, lingkaran uji terlalu besar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji sederhana rr&prime; &lt; 0 adalah cikal bakal fungsi Lyapunov kuadratik V(x, y) = x<sup>2</sup> + y<sup>2</sup> yang dibahas penuh di Buku 23.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi sistem ke xx&prime; + yy&prime;, gunakan ketaksamaan |xy| &le; (x<sup>2</sup> + y<sup>2</sup>)/2 = r<sup>2</sup>/2, lalu cek tanda untuk r &le; &epsilon;.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada x&prime; = &minus;x + y<sup>2</sup>, y&prime; = &minus;y + x<sup>2</sup>: rr&prime; = &minus;r<sup>2</sup> + xy<sup>2</sup> + yx<sup>2</sup> &le; &minus;r<sup>2</sup> + 2r<sup>3</sup> = r<sup>2</sup>(2r &minus; 1). Jadi untuk semua r &lt; 0,5 pasti rr&prime; &lt; 0 (lintasan masuk menuju 0!). Latihan: apakah bola r &le; 0,4 dijamin masuk menuju (0, 0)? (Kunci: ya, karena 2(0,4) &minus; 1 = &minus;0,2 &lt; 0.)</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada Jacobian yang sudah cukup negatif di diagonal.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung ke Buku 23.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai rr&prime; hanya di satu titik (r, 0) alih-alih batas atas di seluruh lingkaran.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan kapan estimasi linearisasi lokal memadai dan kapan wajib dilanjutkan ke fungsi Lyapunov (Buku 23) (Perko, 2001, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Linearisasi cukup bila gangguan kecil dan margin |Re(&lambda;)| besar</li>
    <li>Wajib ke Lyapunov bila titik non-hiperbolik atau butuh jaminan global/daerah tarikan besar</li>
    <li>Wajib ke Poincaré-Bendixson bila mencari osilasi berkelanjutan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memilih alat matematika yang sepadan dengan pertanyaan fisis menghemat usaha tanpa mengorbankan ketelitian.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tanyakan dua hal: apakah titik hiperbolik, dan apakah gangguan awal masih berada di dalam bola rr&prime; &lt; 0?</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila keduanya ya, kesimpulan kestabilan sudah tuntas. Bila salah satu tidak, tandai perlunya Buku 23 atau 24. Latihan: bila sistem nonlinier memiliki &lambda; = &minus;5 &plusmn; i dan kita hanya peduli gangguan |u| &lt; 0,01, apakah linearisasi memadai? (Kunci: sangat memadai karena hiperbolik kuat dan gangguan sangat kecil.)</p>

  <h4>Batas Cakupan</h4>
  <p>Memberi panduan pemilihan metode antar-buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 22, 23, dan 24.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksakan linearisasi untuk membuktikan kestabilan asimptotik global.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan ringkasan ketahanan lokal dalam satu paket angka: (titik, margin |Re(&lambda;)|, radius aman kasar r<sub>0</sub>) (Khalil, 2002, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Margin spektral menentukan laju pulih</li>
    <li>Radius r<sub>0</sub> menentukan besar gangguan awal yang terjamin kembali</li>
    <li>Sertakan asumsi model dan rentang parameter</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Melaporkan tiga angka ini bersama membuat hasil analisis mudah dipakai oleh insinyur atau pembaca lanjutan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung ketiga nilai lalu tulis dalam satu kalimat padat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada sistem Bab 17B, titik (0, 0) stabil asimptotik lokal dengan margin |Re(&lambda;)| = 1 dan radius bola masuk terjamin r<sub>0</sub> = 0,5. Latihan: mengapa radius r<sub>0</sub> dari uji rr&prime; &lt; 0 bersifat konservatif? (Kunci: karena ketaksamaan batas atas hanya memberi syarat cukup, sehingga daerah tarikan sebenarnya bisa lebih luas.)</p>

  <h4>Batas Cakupan</h4>
  <p>Format ringkas untuk kajian kasus Bab 18.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi templat laporan Bab 12E.</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan radius konservatif seakan-akan batas eksak tempat solusi langsung meledak.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa jenis titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji kestabilan tanda matriks J + J<sup>T</sup> (bagian simetris Jacobian) sebagai syarat cukup masuknya bola kecil rr&prime; negatif (Boyce et al., 2017, Bab 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena u<sup>T</sup>Ju = u<sup>T</sup>[(J + J<sup>T</sup>)/2]u</li>
    <li>Jika semua nilai eigen (J + J<sup>T</sup>)/2 negatif, pasti rr&prime; &lt; 0 di bola cukup kecil</li>
    <li>Peringatan: matriks stabil bisa punya bagian simetris tak definit negatif</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji sederhana ini menjelaskan mengapa kadang kita perlu menggeser elips (bukan lingkaran) ketika membangun fungsi Lyapunov di Buku 23.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung matriks simetris S = (J + J<sup>T</sup>)/2 lalu periksa tanda &tau;(S) dan &Delta;(S).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk J = [[&minus;1, 0], [5, &minus;1]] (stabil dengan &lambda; = &minus;1), bagian simetrisnya S = [[&minus;1, 2,5], [2,5, &minus;1]] memiliki &Delta;(S) = 1 &minus; 6,25 = &minus;5,25 &lt; 0 (ada arah keluar sementara pada lingkaran!). Latihan: apakah J tersebut tetap stabil asimptotik? (Kunci: ya, karena nilai eigen J adalah &minus;1, &minus;1 &lt; 0; hanya saja lintasannya tidak selalu mendekat secara monoton dalam jarak lingkaran.)</p>

  <h4>Batas Cakupan</h4>
  <p>Wawasan penting yang menyiapkan pembaca menuju Buku 23.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan taksiran lokal.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka bagian simetris harus definit negatif agar matriks J stabil.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus reaksi kimia dua zat</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini memadukan seluruh metode buku pada model reaksi autokatalitik dua zat (Brusselator): pencarian titik seimbang, Jacobian berparameter, ambang stabilitas, dan laporan teknis.</p>

  <details>
  <summary><h3>A. Membaca data</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan model reaksi kimia Brusselator tak berdimensi dan menentukan titik seimbang tunggalnya (Strogatz, 2015, Bab 8).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sistem: x&prime; = a &minus; (b + 1)x + x<sup>2</sup>y, y&prime; = bx &minus; x<sup>2</sup>y dengan a &gt; 0, b &gt; 0</li>
    <li>Parameter uji utama: a = 1 dan b bervariasi (contoh b = 1, b = 2, b = 3)</li>
    <li>Penjumlahan kedua persamaan memberi x&prime; + y&prime; = a &minus; x = 0 sehingga x* = a</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Trik menjumlahkan kedua persamaan langsung membatalkan suku nonlinier x<sup>2</sup>y dan mengungkap titik seimbang tunggal dengan satu baris aljabar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan x* = a lalu substitusi ke y&prime; = bx &minus; x<sup>2</sup>y = 0 untuk mendapatkan y* = b/a.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk a = 1, titik seimbang tunggalnya berada di (x*, y*) = (1, b), yang keduanya positif (valid secara fisis sebagai konsentrasi zat!). Latihan: berapa koordinat titik seimbang untuk a = 2 dan b = 6? (Kunci: (2, 6/2) = (2, 3).)</p>

  <h4>Batas Cakupan</h4>
  <p>Model Brusselator dianggap isotermal dan teraduk sempurna.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi puncak integrasi Bab 1–17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba mengeliminasi y langsung tanpa terlebih dahulu menjumlahkan kedua persamaan.</p>
  </details>

  <details>
  <summary><h3>B. Menganalisis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun matriks Jacobian Brusselator, mengevaluasinya di (1, b), dan menghitung &tau;(b), &Delta;(b), serta nilai eigennya (Perko, 2001, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>J(x, y) = [[&minus;(b + 1) + 2xy, x<sup>2</sup>], [b &minus; 2xy, &minus;x<sup>2</sup>]]</li>
    <li>Di (1, b): J = [[b &minus; 1, 1], [&minus;b, &minus;1]]</li>
    <li>Jejak &tau; = b &minus; 2 dan determinan &Delta; = 1 (konstan!)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Determinan &Delta; = 1 selalu bernilai positif untuk semua parameter b, sehingga kestabilan reaksi murni dikendalikan oleh tanda jejak &tau; = b &minus; 2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi J, &tau;, &Delta;, dan D = (b &minus; 2)<sup>2</sup> &minus; 4 pada tiga titik sampel b = 1, b = 2, dan b = 3.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk b = 1: &tau; = &minus;1, &Delta; = 1, D = &minus;3 &lt; 0, &lambda; = &minus;0,5 &plusmn; (&radic;3/2)i (spiral stabil!). Untuk b = 2: &tau; = 0, &Delta; = 1, &lambda; = &plusmn;i (non-hiperbolik, ambang kritis b<sub>c</sub> = 2!). Untuk b = 3: &tau; = +1, &Delta; = 1, D = &minus;3 &lt; 0, &lambda; = +0,5 &plusmn; (&radic;3/2)i (spiral tak stabil!). Latihan: cek rumus umum ambang kritis untuk sembarang a &gt; 0. (Kunci: &tau; = b &minus; 1 &minus; a<sup>2</sup> = 0, sehingga b<sub>c</sub> = 1 + a<sup>2</sup>.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian siklus batas di atas b<sub>c</sub> = 2 dibahas di Buku 24 dan 25.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung Bab 3, 5, 6, dan 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengganti xy dengan b saat mengevaluasi 2xy &minus; (b + 1) menjadi b &minus; 1.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan ambang kestabilan b<sub>c</sub> = 2, laju peluruhan, periode osilasi, dan batas teorema Hartman-Grobman (Khalil, 2002, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk 0 &lt; b &lt; 2: konsentrasi stabil menuju (1, b) (hiperbolik, Hartman-Grobman berlaku)</li>
    <li>Untuk b = 2: transisi transversal d[Re(&lambda;)]/db = 0,5 &ne; 0 (non-hiperbolik)</li>
    <li>Untuk b &gt; 2: titik (1, b) tak stabil; reaksi mulai berosilasi spontan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada b = 1, gangguan kecil meluruh dengan waktu relaksasi 2 satuan waktu dan berosilasi berperiode T = 2&pi;/(&radic;3/2) &approx; 7,255 satuan waktu; pada b = 3, gangguan tumbuh dengan laju e<sup>+0,5t</sup>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai b operasi terhadap ambang b<sub>c</sub> = 2 lalu pastikan syarat transversalitas terpenuhi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Karena &lambda; = (b &minus; 2)/2 &plusmn; i&radic;(4 &minus; (b &minus; 2)<sup>2</sup>)/2, laju menyeberangi sumbu imajiner di b = 2 adalah tepat +0,5 &gt; 0, memastikan kestabilan benar-benar berbalik. Latihan: apakah konsentrasi x dan y pada b = 1 kembali menuju (1, 1) secara monoton atau berosilasi? (Kunci: berosilasi teredam / spiral stabil karena D = &minus;3 &lt; 0.)</p>

  <h4>Batas Cakupan</h4>
  <p>Osilasi spontan global melengkapi motivasi menuju Buku 24 (siklus batas).</p>

  <h4>Keterkaitan</h4>
  <p>Menyatu dengan tafsir fisis Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira titik (1, 2) tepat di b = 2 masih dapat ditentukan kestabilannya oleh Hartman-Grobman.</p>
  </details>

  <details>
  <summary><h3>D. Menyusun laporan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkai model, titik seimbang, matriks Jacobian, ambang kritis, dan rekomendasi operasi ke dalam satu laporan teknis padat (Boyce et al., 2017, Bab 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ringkasan parameter operasi a = 1, ambang b<sub>c</sub> = 2</li>
    <li>Hasil perbandingan kuantitatif b = 1, b = 2, dan b = 3</li>
    <li>Batas lokal hasil linearisasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laporan teknis memungkinkan tim kimia atau insinyur langsung membaca rentang parameter aman tanpa mengulang seluruh aljabar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sajikan satu paragraf padat berangka disertai catatan batas lokal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk reaksi Brusselator (a = 1), keseimbangan tunggal (1, b) stabil asimptotik lokal selama 0 &lt; b &lt; 2 (misalnya di b = 1 berupa spiral stabil dengan &tau;<sub>rel</sub> = 2 dan T = 7,26). Pada b<sub>c</sub> = 2 terjadi kehilangan kestabilan transversal (&lambda; = &plusmn;i), dan untuk b &gt; 2 keseimbangan menjadi tak stabil (di b = 3 tumbuh seperti e<sup>0,5t</sup>). Latihan: bagaimana arah pergeseran ambang b<sub>c</sub> bila konsentrasi a dinaikkan dari 1 ke 2? (Kunci: naik dari 2 menjadi 1 + 2<sup>2</sup> = 5, memperlebar daerah stabil.)</p>

  <h4>Batas Cakupan</h4>
  <p>Format laporan untuk analisis parameter tunggal.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup analisis terpadu Buku 22.</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan hasil b<sub>c</sub> = 2 tanpa menyatakan bahwa hasil hanya berlaku untuk a = 1.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melengkapi daftar periksa audit akhir enam butir untuk keseluruhan buku Linearisasi Sistem Nonlinier (Perko, 2001, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik seimbang terbukti memenuhi f = g = 0 dan domain fisis</li>
    <li>Matriks Jacobian diturunkan simbolik sebelum disubstitusikan</li>
    <li>Pemeriksaan &tau;, &Delta;, D, dan nilai eigen saling konsisten</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiga butir penutup mencakup: syarat C<sup>1</sup> dan hiperbolisitas diperiksa tegas, kesimpulan kestabilan diberi label lokal, dan kasus tak hiperbolik diarahkan ke metode Lyapunov (Buku 23).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai keenam butir sebagai lengkap sebelum menutup buku.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Seluruh enam butir telah terpenuhi pada kajian kasus Brusselator Bab 18. Latihan: sebutkan buku berikutnya yang menjadi kelanjutan langsung ketika teorema Hartman-Grobman gagal atau dibutuhkan jaminan kestabilan global. (Kunci: Buku 23, Stabilitas Lyapunov dan Kestabilan Asimptotik.)</p>

  <h4>Batas Cakupan</h4>
  <p>Menjadi penutup resmi Buku 22.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan transisi langsung menuju Buku 23.</p>

  <h4>Kesalahan umum</h4>
  <p>Menutup analisis tanpa mencantumkan batasan lokal maupun penanganan titik non-hiperbolik.</p>
  </details>

</details>

<details>
<summary><h2>Daftar Pustaka</h2></summary>
<ul>
  <li>Boyce, W. E., DiPrima, R. C., &amp; Meade, D. B. (2017). <em>Elementary Differential Equations and Boundary Value Problems</em> (ed. ke-11). John Wiley &amp; Sons. Bab 9 (<em>Nonlinear Differential Equations and Stability</em>). Tautan penerbit: <a href="https://www.wiley.com/en-br/shop/general-introductory-mathematics/elementary-differential-equations-and-boundary-value-problems-11th-edition-p-9781119812807">https://www.wiley.com/en-br/shop/general-introductory-mathematics/elementary-differential-equations-and-boundary-value-problems-11th-edition-p-9781119812807</a></li>
  <li>Hirsch, M. W., Smale, S., &amp; Devaney, R. L. (2013). <em>Differential Equations, Dynamical Systems, and an Introduction to Chaos</em> (ed. ke-3). Academic Press / Elsevier. DOI: <a href="https://doi.org/10.1016/B978-0-12-382010-5.00001-4">https://doi.org/10.1016/B978-0-12-382010-5.00001-4</a></li>
  <li>Khalil, H. K. (2002/2014). <em>Nonlinear Systems</em> (ed. ke-3, Pearson New International Edition). Pearson. Tautan penerbit: <a href="https://www.pearson.com/en-gb/subject-catalog/p/nonlinear-systems-pearson-new-international-edition/P200000004623/9781292053851">https://www.pearson.com/en-gb/subject-catalog/p/nonlinear-systems-pearson-new-international-edition/P200000004623/9781292053851</a></li>
  <li>Perko, L. (2001). <em>Differential Equations and Dynamical Systems</em> (ed. ke-3). Springer-Verlag. DOI: <a href="https://doi.org/10.1007/978-1-4613-0003-8">https://doi.org/10.1007/978-1-4613-0003-8</a></li>
  <li>Strogatz, S. H. (2015). <em>Nonlinear Dynamics and Chaos: With Applications to Physics, Biology, Chemistry, and Engineering</em> (ed. ke-2). Westview Press / CRC Press. Bab 6 (<em>Phase Plane</em>), Bab 8 (<em>Bifurcations Revisited</em>), dan Bab 9 (<em>Lorenz Equations</em>). (Buku teks rujukan standar; tanpa tautan PDF tak resmi.)</li>
</ul>
</details>
