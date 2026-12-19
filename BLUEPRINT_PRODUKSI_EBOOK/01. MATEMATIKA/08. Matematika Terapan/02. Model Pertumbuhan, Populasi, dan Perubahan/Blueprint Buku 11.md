<h1>Model Dinamik Planar: Medan Arah dan Isoklin</h1>

<h2>Daftar Bab Buku 11</h2>

<p><strong>Batas Cakupan:</strong> Buku 11 membahas konstruksi dan pembacaan medan arah, isoklin, nulklina, titik tetap, daerah tarikan, serta interpretasi kualitatif sistem otonom planar kontinu. Fondasi pertumbuhan dan model populasi Lotka-Volterra menjadi cakupan Buku 10; model waktu diskrit dan persamaan beda dibahas pada Buku 12; teori pembuktian formal nilai eigen, linearisasi Jacobian, dan siklus limit dipelajari pada cabang Persamaan Diferensial serta Calculus.</p>

<details>
<summary><h2>Bab 1: Gagasan bidang fase</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka membangun koordinat dua peubah keadaan untuk membaca sistem dinamik otonom kontinu tanpa menyelesaikan rumus analitik tertutup (Strogatz, 2018).</p>

  <details>
  <summary><h3>A. Bidang dua peubah keadaan</h3></summary>
  <p><strong>Catatan:</strong> Representasi simultan dua besaran terhadap waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan pasangan peubah keadaan ke bidang Kartesius dan menafsirkan arti fisis tiap sumbu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peubah keadaan pada sistem otonom planar</li>
    <li>Perbedaan grafik waktu terhadap diagram bidang fase (Herman, 2024)</li>
    <li>Pemilihan rentang domain dan satuan sumbu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sistem otonom planar berbentuk <em>dx/dt = f(x, y)</em> dan <em>dy/dt = g(x, y)</em> pada bidang (<em>x</em>, <em>y</em>) (Strogatz, 2018).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan sumbu mendatar <em>x</em> dan sumbu tegak <em>y</em>, lalu tulis laju perubahan masing-masing tanpa memunculkan <em>t</em> eksplisit di ruas kanan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: suhu inti <em>x</em> = 40 &deg;C dan selubung <em>y</em> = 25 &deg;C ditulis sebagai (40, 25). Latihan: petakan (1, 5), (3, 2), dan (4, 4) pada bidang fase lalu tentukan kuadrannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada dua peubah keadaan; sistem tiga dimensi dan metode Runge-Kutta masuk ke cabang Persamaan Diferensial.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar bagi pembacaan lintasan solusi di Subbab B dan seluruh diagram di Buku 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan waktu <em>t</em> pada sumbu mendatar bidang fase sehingga bukan diagram keadaan.</p>
  </details>

  <details>
  <summary><h3>B. Lintasan solusi dan orbit parametrik</h3></summary>
  <p><strong>Catatan:</strong> Visualisasi kurva solusi berparameter waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggambar lintasan parametrik sederhana lengkap dengan panah orientasi waktu (Herman, 2024).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi orbit (<em>x(t)</em>, <em>y(t)</em>)</li>
    <li>Arah panah untuk <em>t</em> membesar dan mengecil</li>
    <li>Pembedaan kurva parametrik dari titik tetap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lintasan solusi adalah himpunan {(<em>x(t)</em>, <em>y(t)</em>) | <em>t &isin; I</em>}, sedangkan potret fase merangkum beberapa lintasan representatif (Herman, 2024).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Eliminasi <em>t</em> melalui <em>dy/dx = g(x, y)/f(x, y)</em> atau hitung pasangan nilai pada <em>t</em> = 0, 1, 2 untuk melihat arah gerak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sistem <em>dx/dt = &minus;2x</em>, <em>dy/dt = &minus;y</em> melalui (2, 4) memberi <em>y = 2x<sup>1/2</sup></em> menuju asal. Latihan: cari persamaan orbit <em>dx/dt = x</em>, <em>dy/dt = &minus;2y</em> melalui (1, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Menekankan interpretasi geometri; teknik faktor integrasi analitik berada di cabang Calculus.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Subbab A dan menyiapkan konstruksi medan arah pada Bab 2.</p>
  </details>

  <details>
  <summary><h3>C. Ketunggalan dan lintasan tak berpotongan</h3></summary>
  <p><strong>Catatan:</strong> Sifat topologis yang melarang dua orbit bersilangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan secara kualitatif alasan dua lintasan berbeda tidak memotong di titik biasa (Strogatz, 2018).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat kehalusan <em>f</em> dan <em>g</em></li>
    <li>Larangan persilangan diri kecuali siklus tertutup</li>
    <li>Beda titik biasa dengan titik tetap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika <em>f</em>, <em>g</em>, dan turunan parsial pertamanya kontinu pada daerah <em>D</em>, teorema Picard-Lindelof menjamin satu solusi tunggal tiap titik awal (Boyce &amp; DiPrima, 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa sketsa: bila dua lintasan bersilangan di luar titik tetap, koreksi arah panah atau periksa ulang apakah titik itu kesetimbangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sistem <em>dx/dt = y</em>, <em>dy/dt = &minus;x</em> menghasilkan lingkaran <em>x<sup>2</sup> + y<sup>2</sup> = r<sup>2</sup></em> yang konsentris. Latihan: uji apakah <em>y = x</em> dan <em>y = x<sup>2</sup></em> bisa menjadi orbit sistem otonom halus yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti formal teorema eksistensi dan ketunggalan dipelajari pada Persamaan Diferensial lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Aturan validasi visual wajib untuk seluruh potret fase di Bab 2 sampai Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar dua kurva solusi yang bersilangan di titik biasa.</p>
  </details>

  <details>
  <summary><h3>D. Sistem otonom dibanding tak-otonom</h3></summary>
  <p><strong>Catatan:</strong> Membedakan medan vektor stasioner dari sistem terpaksa waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai apakah suatu model planar layak memakai bidang fase statis (Blanchard, Devaney &amp; Hall, 2002).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketiadaan peubah <em>t</em> eksplisit</li>
    <li>Sifat pergeseran waktu solusi otonom</li>
    <li>Dampak suku gaya luar periodik terhadap panah arah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sistem otonom hanya bergantung pada (<em>x</em>, <em>y</em>), sedangkan tak-otonom memuat <em>t</em> eksplisit dalam <em>f(x, y, t)</em> atau <em>g(x, y, t)</em> (Blanchard, Devaney &amp; Hall, 2002).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pindai ruas kanan; bila ada <em>sin(t)</em> atau <em>e<sup>&minus;t</sup></em>, jangan memakai satu diagram bidang fase statis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <em>dx/dt = 3x &minus; xy</em> bersifat otonom, sedangkan <em>dx/dt = &minus;x + 2 cos(t)</em> tak-otonom. Latihan: klasifikasikan empat model fisik sederhana menjadi otonom atau tak-otonom.</p>
  <h4>Batas Cakupan</h4>
  <p>Peta Poincare untuk sistem periodik berada di luar lingkup pengantar ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan syarat berlakunya metode medan arah dan isoklin pada bab selanjutnya.</p>
  </details>

  <details>
  <summary><h3>E. Skala sumbu dan proporsi geometri</h3></summary>
  <p><strong>Catatan:</strong> Memilih rasio aspek kisi agar sudut panah tidak terdistorsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan rentang sumbu dan jarak kisi supaya ciri lokal terbaca jujur (Blanchard, Devaney &amp; Hall, 2002).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengaruh rasio aspek terhadap sudut kemiringan</li>
    <li>Jendela pengamatan di dekat titik tetap</li>
    <li>Kisi seragam dibanding kisi rapat lokal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio aspek satuan adalah perbandingan panjang visual satu satuan <em>x</em> terhadap satu satuan <em>y</em>; gradien <em>m = dy/dx</em> akurat jika proporsi dijaga (Blanchard, Devaney &amp; Hall, 2002).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi rentang tiap peubah menjadi 6 hingga 10 sel dan verifikasi kemiringan dengan rasio numerik alih-alih pengamatan mata semata.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila <em>x</em> &isin; [0, 100] dan <em>y</em> &isin; [0, 5], garis <em>dy/dx = 0,05</em> tampak miring 45&deg; di layar meski landai di skala asli. Latihan: hitung sudut sebenarnya bila skala 1 satuan <em>x</em> = 0,2 cm dan 1 satuan <em>y</em> = 2 cm.</p>
  <h4>Batas Cakupan</h4>
  <p>Penskalaan tak-berdimensi penuh seperti bilangan Reynolds tidak dibahas di buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Bekal penyusunan sketsa manual di Bab 2 dan koreksi distorsi di Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan orbit berupa lingkaran padahal sebenarnya elips akibat skala berbeda.</p>
  </details>

  <details>
  <summary><h3>F. Verifikasi titik uji dan kewajaran arah</h3></summary>
  <p><strong>Catatan:</strong> Pengecekan silang numerik pada setiap kuadran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memvalidasi arah panah sketsa lewat substitusi titik uji (Boyce &amp; DiPrima, 2017).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan titik di sumbu dan tiap kuadran</li>
    <li>Tanda <em>dx/dt</em> sebagai arah kiri atau kanan</li>
    <li>Tanda <em>dy/dt</em> sebagai arah atas atau bawah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Vektor kecepatan fase adalah <em>v(x, y) = (f(x, y), g(x, y))</em> dengan komponen horizontal <em>f</em> dan vertikal <em>g</em> (Boyce &amp; DiPrima, 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih minimal empat titik uji di luar isoklin, hitung (<em>f</em>, <em>g</em>), dan cocokkan arah kuadran panah sketsa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada <em>dx/dt = &minus;2x</em>, <em>dy/dt = &minus;y</em> di (2, 4), didapat <em>v = (&minus;4, &minus;4)</em> ke kiri-bawah. Latihan: uji titik (&minus;2, 4) dan (4, 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis galat numerik deret Taylor tidak dicakup pada bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 dan melatih verifikasi sebelum membangun medan arah penuh di Bab 2.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Medan arah</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan penyusunan medan vektor dan medan kemiringan secara terstruktur pada kisi Kartesius (Boyce &amp; DiPrima, 2017).</p>

  <details>
  <summary><h3>A. Vektor singgung dan panah arah gerak</h3></summary>
  <p><strong>Catatan:</strong> Kaitan pasangan laju perubahan dengan garis singgung lintasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan komponen arah dan kemiringan tangen dari sistem diferensial planar (Herman, 2024).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen (<em>f(x, y)</em>, <em>g(x, y)</em>) sebagai vektor kecepatan</li>
    <li>Beda medan arah tak berpanah dengan medan vektor berpanah</li>
    <li>Normalisasi panjang panah agar kisi terbaca</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk <em>f(x, y) &ne; 0</em>, kemiringan garis singgung ialah <em>dy/dx = g(x, y)/f(x, y)</em>, dengan vektor satuan <em>u = v / ||v||</em> (Herman, 2024).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung (<em>f</em>, <em>g</em>) di tiap simpul, cari <em>||v|| = &radic;(f<sup>2</sup> + g<sup>2</sup>)</em>, lalu gambar panah pendek 0,3 sampai 0,5 lebar sel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sistem <em>dx/dt = y</em>, <em>dy/dt = &minus;x</em> di (3, 4) memberi <em>v = (4, &minus;3)</em>, panjang 5, gradien <em>&minus;0,75</em>. Latihan: hitung vektor satuan di (&minus;3, 4) dan (0, &minus;2).</p>
  <h4>Batas Cakupan</h4>
  <p>Operator divergensi dan curl tidak diturunkan lengkap di bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan lintasan Bab 1 dengan konstruksi kisi manual di Subbab B.</p>
  </details>

  <details>
  <summary><h3>B. Langkah menggambar medan arah dengan tangan</h3></summary>
  <p><strong>Catatan:</strong> Prosedur berurutan mengisi kisi 5 &times; 5 tanpa komputer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun tabel nilai dan sketsa panah rapi pada kertas berpetak (Blanchard, Devaney &amp; Hall, 2002).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel evaluasi (<em>x</em>, <em>y</em>, <em>f</em>, <em>g</em>, <em>dy/dx</em>)</li>
    <li>Pemanfaatan simetri untuk menghemat hitungan</li>
    <li>Penandaan panah mendatar dan vertikal lebih dulu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan arah diskret adalah sampel berhingga pasangan titik kisi <em>G</em> beserta arah terarahnya; saat <em>f = 0</em> dan <em>g &ne; 0</em> garis singgung tegak (Blanchard, Devaney &amp; Hall, 2002).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat kisi simetris, isi satu kuadran dahulu, cerminkan memakai simetri bila ada, dan cantumkan mata panah sesuai tanda <em>f</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk <em>dx/dt = x</em>, <em>dy/dt = &minus;2y</em>, titik (1, 1) bergradien &minus;2 ke kanan-bawah; titik (&minus;1, 1) bergradien +2 ke kiri-bawah. Latihan: lengkapi kisi 9 titik pada [&minus;1, 1]<sup>2</sup>.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuatan visualisasi jutaan titik komputasional berada di luar lingkup buku.</p>
  <h4>Keterkaitan</h4>
  <p>Keterampilan inti bagi seluruh latihan Bab 3 sampai Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar gradien tepat tetapi mata panah terbalik karena mengabaikan tanda <em>dx/dt</em>.</p>
  </details>

  <details>
  <summary><h3>C. Kemiringan tegak dan titik singular</h3></summary>
  <p><strong>Catatan:</strong> Perlakuan saat penyebut <em>f(x, y)</em> bernilai nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan garis singgung vertikal dari titik tetap tanpa arah tunggal (Boyce &amp; DiPrima, 2017).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti geometri <em>dx/dt = 0</em> dan <em>dy/dt &ne; 0</em></li>
    <li>Kondisi titik tetap <em>f = 0</em> sekaligus <em>g = 0</em></li>
    <li>Menghindari pembagian nol pada tabel evaluasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika <em>f = 0</em> dan <em>g &gt; 0</em>, orbit memotong tegak ke atas; jika keduanya nol, titik disebut kesetimbangan dan ditandai lingkaran kecil (Boyce &amp; DiPrima, 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cari akar <em>f(x, y) = 0</em> terlebih dahulu sebelum membagi <em>g/f</em>, lalu tandai perpotongan dengan <em>g = 0</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sistem <em>dx/dt = y</em>, <em>dy/dt = &minus;x</em> memiliki panah vertikal ke bawah di sumbu <em>x &gt; 0</em> dan ke atas di <em>x &lt; 0</em>. Latihan: cari seluruh segmen tegak untuk <em>dx/dt = x &minus; 2</em>, <em>dy/dt = y + 1</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Titik singular tak-terisolasi pada sistem degenerasi tidak dibahas mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung menuju definisi nulklina pada Bab 3.</p>
  </details>

  <details>
  <summary><h3>D. Simetri dan transformasi tanda</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan refleksi atau rotasi aljabar untuk memangkas hitungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi simetri sumbu dan titik asal langsung dari rumus laju (Strogatz, 2018).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji simetri terhadap sumbu <em>x</em>, sumbu <em>y</em>, dan asal</li>
    <li>Ciri sistem reversibel menurut (Strogatz, 2018)</li>
    <li>Deteksi salah tanda lewat cerminan kuadran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan vektor simetris terhadap asal jika <em>f(&minus;x, &minus;y) = &minus;f(x, y)</em> dan <em>g(&minus;x, &minus;y) = &minus;g(x, y)</em>, sifat yang dimiliki semua sistem linear homogen (Strogatz, 2018).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi tanda negatif pada <em>x</em>, <em>y</em>, atau keduanya; bila berpola tetap, salin hasil kuadran pertama ke kuadran pasangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk <em>dx/dt = &minus;x + 2y</em>, <em>dy/dt = &minus;2x &minus; y</em>, nilai di (1, 0) adalah (&minus;1, &minus;2), otomatis di (&minus;1, 0) menjadi (1, 2). Latihan: uji simetri sumbu <em>y</em> pada <em>dx/dt = x<sup>2</sup> &minus; y</em>, <em>dy/dt = xy</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Teori grup simetri Lie tidak masuk dalam ruang lingkup pengantar planar.</p>
  <h4>Keterkaitan</h4>
  <p>Mempercepat pembacaan arah putaran di Bab 6 dan latihan isoklin di Bab 12.</p>
  </details>

  <details>
  <summary><h3>E. Studi kasus medan arah pendinginan ganda</h3></summary>
  <p><strong>Catatan:</strong> Aplikasi medan arah pada pertukaran kalor dua ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun medan arah model dua suhu dan membaca arah menuju kesetimbangan termal (Boyce &amp; DiPrima, 2017).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model selisih suhu linier tanpa sumber panas luar</li>
    <li>Arah panah di atas dan di bawah garis <em>y = x</em></li>
    <li>Makna fisis garis titik setimbang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan <em>dx/dt = k(y &minus; x)</em> dan <em>dy/dt = k(x &minus; y)</em> (<em>k &gt; 0</em>), seluruh titik pada <em>x = y</em> adalah kesetimbangan termal (Boyce &amp; DiPrima, 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan <em>k = 0,2</em>/menit, evaluasi kisi 10 &deg;C hingga 40 &deg;C, lalu amati apakah semua panah menghadap garis diagonal <em>y = x</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada (20, 30), didapat <em>dx/dt = 2</em> dan <em>dy/dt = &minus;2</em> &deg;C/menit sehingga gradien &minus;1 menuju (25, 25). Latihan: buat medan arah jika <em>dy/dt = 0,1(x &minus; y)</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Persamaan panas parsial kontinu pada batang dibahas di cabang Persamaan Diferensial Parsial.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2 dengan konteks nyata sebelum memasuki metode garis isoklin di Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan titik tetap selalu tunggal padahal sistem konservasi dapat memiliki garis titik tetap.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Isoklin dan nulklina</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengembangkan kurva kemiringan konstan dan nulklina sebagai kerangka utama menggambar potret fase (Strogatz, 2018).</p>

  <details>
  <summary><h3>A. Definisi isoklin dan kemiringan konstan</h3></summary>
  <p><strong>Catatan:</strong> Kurva tempat seluruh panah medan arah memiliki gradien sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan persamaan aljabar isoklin bagi berbagai nilai kemiringan <em>c</em> (Herman, 2024).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan <em>g(x, y) = c &middot; f(x, y)</em></li>
    <li>Perbedaan isoklin dari lintasan solusi</li>
    <li>Pemilihan gradien kunci <em>c = 0, 1, &minus;1</em></li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Isoklin kemiringan <em>c</em> adalah himpunan titik dengan <em>g(x, y)/f(x, y) = c</em> untuk <em>f &ne; 0</em>; seluruh panah di sepanjang kurva itu sejajar (Herman, 2024).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih <em>c</em> sederhana, ubah menjadi persamaan eksplisit <em>y(x)</em> bila bisa, gambar putus-putus, lalu beri tanda panah pendek bergradien <em>c</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada <em>dx/dt = &minus;2x</em>, <em>dy/dt = &minus;y</em>, isoklin adalah <em>y = 2cx</em>; untuk <em>c = 1</em> diperoleh <em>y = 2x</em>. Latihan: cari isoklin <em>c = 0, 1, &minus;1</em> dari <em>dx/dt = x</em>, <em>dy/dt = &minus;2y</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Kurva isoklin implisit derajat tinggi yang memerlukan perangkat grafik tidak dicakup mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas kisi manual Bab 2 menuju kerangka penentu titik tetap Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap garis isoklin otomatis merupakan lintasan solusi sistem.</p>
  </details>

  <details>
  <summary><h3>B. Nulklina mendatar dan nulklina tegak</h3></summary>
  <p><strong>Catatan:</strong> Dua isoklin khusus tempat salah satu komponen laju tepat nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan serta membedakan <em>x</em>-nulklina dan <em>y</em>-nulklina beserta arah panahnya (Strogatz, 2018).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan <em>x</em>-nulklina <em>dx/dt = 0</em> (panah tegak)</li>
    <li>Persamaan <em>y</em>-nulklina <em>dy/dt = 0</em> (panah mendatar)</li>
    <li>Konvensi pembedaan warna atau gaya garis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><em>x</em>-nulklina adalah {(<em>x, y</em>) | <em>f(x, y) = 0</em>} berpanah vertikal, sedangkan <em>y</em>-nulklina adalah {(<em>x, y</em>) | <em>g(x, y) = 0</em>} berpanah horizontal (Strogatz, 2018).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Faktorkan <em>f = 0</em> dan <em>g = 0</em> terpisah, beri label tiap cabang kurva, dan tambahkan panah potong tegak lurus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sistem <em>dx/dt = x(3 &minus; x &minus; 2y)</em>, <em>dy/dt = y(2 &minus; x &minus; y)</em> punya <em>x</em>-nulklina <em>x = 0</em> dan <em>3 &minus; x &minus; 2y = 0</em>, serta <em>y</em>-nulklina <em>y = 0</em> dan <em>2 &minus; x &minus; y = 0</em>. Latihan: gambar keempat garis di kuadran pertama.</p>
  <h4>Batas Cakupan</h4>
  <p>Permukaan nulklina tiga dimensi berada di luar lingkup planar.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar pencarian titik tetap di Bab 4 dan pembagian daerah tanda di Bab 8.</p>
  </details>

  <details>
  <summary><h3>C. Menentukan arah panah di segmen nulklina</h3></summary>
  <p><strong>Catatan:</strong> Aturan tanda untuk memilih panah atas/bawah atau kiri/kanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melengkapi arah vektor pada setiap potongan nulklina di antara titik tetap (Blanchard, Devaney &amp; Hall, 2002).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik potong nulklina sebagai batas ganti tanda</li>
    <li>Uji satu titik tengah per segmen terbuka</li>
    <li>Pemeriksaan konsistensi antar sisi titik potong</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada segmen terbuka <em>x</em>-nulklina tanpa titik tetap, fungsi kontinu <em>g(x, y)</em> mempertahankan tanda seragam di sepanjang segmen tersebut (Blanchard, Devaney &amp; Hall, 2002).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai titik potong nulklina, ambil satu titik di setiap ruas terbuka, dan evaluasi tanda komponen pasangannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada garis <em>3 &minus; x &minus; 2y = 0</em> di titik (2; 0,5), nilai <em>dy/dt = 0,5(2 &minus; 2 &minus; 0,5) = &minus;0,25 &lt; 0</em> sehingga panah menghadap bawah. Latihan: periksa arah di titik (0,5; 1,25).</p>
  <h4>Batas Cakupan</h4>
  <p>Titik singgung nulklina non-transversal cukup dikenali sebagai kasus pengecualian.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan tabel tanda turunan Bab 8 dan penaksiran kestabilan visual Bab 5.</p>
  </details>

  <details>
  <summary><h3>D. Pembagian bidang menjadi daerah monoton</h3></summary>
  <p><strong>Catatan:</strong> Pemisahan bidang fase menjadi sel dengan tanda (<em>f</em>, <em>g</em>) tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membaca arah diagonal kompas lintasan di tiap daerah hasil potongan nulklina (Strogatz, 2018).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Empat kombinasi tanda (<em>+</em>, <em>+</em>), (<em>+</em>, <em>&minus;</em>), (<em>&minus;</em>, <em>&minus;</em>), (<em>&minus;</em>, <em>+</em>)</li>
    <li>Penempatan panah kompas di tengah daerah</li>
    <li>Arah belok lintasan saat menyeberangi garis batas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daerah monoton adalah komponen terhubung komplemen gabungan nulklina; pasangan tanda (sgn(<em>f</em>), sgn(<em>g</em>)) konstan di dalamnya (Strogatz, 2018).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi satu titik dalam tiap daerah, tuliskan tanda masing-masing laju, lalu gambar panah kompas diagonal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk sistem Subbab B di (0,5; 0,5), <em>dx/dt = 0,75 &gt; 0</em> dan <em>dy/dt = 0,5 &gt; 0</em> mengarah kanan-atas. Latihan: tentukan arah kompas di (2, 2) dan (0,5; 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Konstruksi fungsi Lyapunov formal tidak dibahas pada buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani peta nulklina dengan tabel tanda sistematis Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira tanda <em>dx/dt &gt; 0</em> menggerakkan kurva ke atas alih-alih ke kanan.</p>
  </details>

  <details>
  <summary><h3>E. Dokumentasi peta isoklin terverifikasi</h3></summary>
  <p><strong>Catatan:</strong> Standar penyusunan legenda dan koordinat titik potong.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghasilkan lembar kerja isoklin yang jelas dan dapat diperiksa ulang (Boyce &amp; DiPrima, 2017).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembedaan gaya garis nulklina dan lintasan</li>
    <li>Pencatatan daftar koordinat titik potong</li>
    <li>Uji kemulusan transisi melewati garis batas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta isoklin lengkap memuat persamaan kurva, seluruh titik potong, tanda tiap daerah, dan minimal dua titik uji luar garis (Boyce &amp; DiPrima, 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sertakan legenda warna/garis, daftarkan semua perpotongan, dan periksa bahwa lintasan bertransisi mulus tanpa sudut patah saat memotong nulklina.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: transisi dari daerah (<em>+</em>, <em>+</em>) ke (<em>+</em>, <em>&minus;</em>) melewati <em>y</em>-nulklina wajib berbentuk puncak mendatar. Latihan: revisi sketsa yang memiliki sudut tajam di garis batas.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemrograman grafik TikZ atau matplotlib berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3 dan membuka Bab 4 tentang titik tetap.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Menemukan titik tetap</h2></summary>

<p><strong>Catatan:</strong> Bab ini memfokuskan pencarian titik kesetimbangan melalui perpotongan <em>x</em>-nulklina dan <em>y</em>-nulklina secara aljabar maupun grafis (Strogatz, 2018).</p>

  <details>
  <summary><h3>A. Perpotongan dua nulklina sebagai kesetimbangan</h3></summary>
  <p><strong>Catatan:</strong> Arti geometri sekaligus aljabar titik diam pada bidang fase.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan seluruh titik tetap sebagai pasangan solusi serentak <em>f = 0</em> dan <em>g = 0</em> (Strogatz, 2018).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat simultan <em>dx/dt = 0</em> dan <em>dy/dt = 0</em></li>
    <li>Perbedaan titik potong antar cabang nulklina sejenis dan berbeda jenis</li>
    <li>Penandaan titik tetap dengan lingkaran kecil berlabel koordinat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik (<em>x*</em>, <em>y*</em>) disebut titik tetap jika <em>f(x*, y*) = 0</em> dan <em>g(x*, y*) = 0</em> secara bersamaan (Strogatz, 2018).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pasangkan setiap cabang <em>x</em>-nulklina dengan setiap cabang <em>y</em>-nulklina secara sistematis agar tidak ada akar yang terlewat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada <em>dx/dt = x(3 &minus; x &minus; 2y)</em> dan <em>dy/dt = y(2 &minus; x &minus; y)</em>, empat pasang cabang menghasilkan titik tetap (0, 0), (3, 0), (0, 2), dan (1, 1). Latihan: temukan seluruh titik tetap sistem <em>dx/dt = y &minus; x<sup>2</sup></em>, <em>dy/dt = x &minus; 1</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Metode iteratif Newton multivariat untuk sistem derajat tinggi berada di cabang Metode Numerik.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan peta nulklina Bab 3 dengan klasifikasi gambar titik tetap Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira perpotongan dua cabang <em>x</em>-nulklina sesamanya sudah merupakan titik tetap padahal <em>dy/dt</em> belum tentu nol.</p>
  </details>

  <details>
  <summary><h3>B. Menyaring titik tetap bermakna fisik</h3></summary>
  <p><strong>Catatan:</strong> Eliminasi solusi aljabar yang berada di luar domain konteks nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih titik kesetimbangan relevan berdasarkan batas tanda dan satuan peubah (Blanchard, Devaney &amp; Hall, 2002).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembatasan kuadran pertama untuk massa, suhu mutlak, atau jumlah individu</li>
    <li>Pengecekan batas kapasitas maksimum sistem</li>
    <li>Pencatatan alasan pembuangan akar tak fisik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Domain layak <em>&Omega; &sube; R<sup>2</sup></em> membatasi himpunan titik tetap fisik menjadi <em>E<sub>fisik</sub> = E &cap; &Omega;</em> (Blanchard, Devaney &amp; Hall, 2002).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setelah memperoleh seluruh akar aljabar, uji tiap koordinat terhadap pertidaksamaan fisik seperti <em>x &ge; 0</em> dan <em>y &ge; 0</em>, lalu pisahkan yang ditolak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada model konsentrasi zat, akar (&minus;2, 4) ditolak karena konsentrasi tidak bernilai negatif, sementara (1, 1) diterima. Latihan: saring titik tetap <em>dx/dt = x(x &minus; 4)(x + 1)</em>, <em>dy/dt = y &minus; x</em> untuk <em>x, y &ge; 0</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Optimasi berkendala dengan pengali Lagrange dipelajari di rumpun Program Linear dan Optimasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga relevansi aplikasi terapan pada Bab 9, Bab 14, dan Bab 18.</p>
  </details>

  <details>
  <summary><h3>C. Titik tetap terisolasi dibanding garis kesetimbangan</h3></summary>
  <p><strong>Catatan:</strong> Membedakan titik potong tajam dari kurva nulklina yang berimpit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali kapan suatu sistem memiliki tak hingga banyak titik setimbang yang membentuk garis (Boyce &amp; DiPrima, 2017).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus sistem linear determinan nol</li>
    <li>Munculnya hukum kekekalan jumlah peubah</li>
    <li>Makna garis kesetimbangan pada model pertukaran tertutup</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika <em>f</em> dan <em>g</em> memiliki faktor persekutuan non-konstan <em>h(x, y) = 0</em>, seluruh kurva tersebut menjadi himpunan titik tetap tak-terisolasi (Boyce &amp; DiPrima, 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah kedua persamaan ruas kanan saling berkelipatan skalar; bila ya, nyatakan solusi sebagai satu garis penuh dan cari konstanta kekekalan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: model dua tangki garam tertutup <em>dx/dt = &minus;0,1x + 0,05y</em>, <em>dy/dt = 0,1x &minus; 0,05y</em> memiliki garis kesetimbangan <em>y = 2x</em>; dengan <em>x + y = 30</em> kg diperoleh titik akhir (10, 20). Latihan: tentukan garis titik tetap dari <em>dx/dt = x &minus; 3y</em>, <em>dy/dt = 2x &minus; 6y</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis manifold pusat non-linear berada di cabang teori sistem dinamik lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kunci penyelesaian soal cerita dua tangki air pada Bab 14.</p>
  </details>

  <details>
  <summary><h3>D. Verifikasi substitusi ganda titik potong</h3></summary>
  <p><strong>Catatan:</strong> Uji balik numerik untuk mencegah kesalahan aljabar saat menyelesaikan sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan koordinat calon titik tetap benar-benar menolkan kedua laju perubahan (Herman, 2024).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi serentak ke <em>f</em> dan <em>g</em></li>
    <li>Toleransi pembulatan untuk akar desimal atau irasional</li>
    <li>Deteksi akar asing akibat pengkuadratan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Calon titik (<em>x<sub>0</sub>, y<sub>0</sub></em>) sah bila <em>f(x<sub>0</sub>, y<sub>0</sub>) = 0</em> dan <em>g(x<sub>0</sub>, y<sub>0</sub>) = 0</em> tepat (atau residu mendekati nol pada bentuk desimal) (Herman, 2024).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan kembali setiap pasang (<em>x*</em>, <em>y*</em>) ke persamaan asli sebelum langkah manipulasi, bukan ke persamaan hasil substitusi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk (1, 1) pada sistem Subbab A, <em>f = 1(3 &minus; 1 &minus; 2) = 0</em> dan <em>g = 1(2 &minus; 1 &minus; 1) = 0</em>, terbukti sah. Latihan: periksa apakah (2, 1) adalah titik tetap sistem <em>dx/dt = x &minus; 2y</em>, <em>dy/dt = y<sup>2</sup> &minus; x + 1</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Galat mesin floating-point pada software komputasi tidak menjadi pokok bahasan.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih ketelitian sebelum melangkah ke latihan klasifikasi Bab 5 dan Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung akar hanya pada satu persamaan dan lupa memeriksa nol pada persamaan pasangannya.</p>
  </details>

  <details>
  <summary><h3>E. Membaca tanda laju di sekeliling titik tetap</h3></summary>
  <p><strong>Catatan:</strong> Prediksi awal perilaku lokal hanya dari orientasi panah kompas terdekat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkirakan apakah panah mengarah masuk, keluar, atau melingkari titik tetap (Strogatz, 2018).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan lingkaran kecil berjari-jari <em>&epsilon;</em> di sekitar titik</li>
    <li>Pemeriksaan empat arah mata angin dari nulklina</li>
    <li>Pendeteksian awal tarikan, tolakan, atau putaran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perilaku lokal dekat titik tetap (<em>x*</em>, <em>y*</em>) dapat ditaksir dari pasangan tanda (sgn(<em>f</em>), sgn(<em>g</em>)) pada keempat sel yang bertemu di titik tersebut (Strogatz, 2018).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gambar lingkaran uji kecil mengelilingi titik tetap, perhatikan apakah panah pada sisi kiri/kanan/atas/bawah serentak masuk, keluar, atau berputar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di sekitar (0, 0) untuk <em>dx/dt = &minus;2x</em>, <em>dy/dt = &minus;y</em>, keempat kuadran menunjuk menuju asal sehingga terindikasi menarik. Latihan: evaluasi empat titik kecil di sekitar (1, 1) pada sistem Subbab A.</p>
  <h4>Batas Cakupan</h4>
  <p>Klasifikasi nilai eigen formal matriks Jacobian menjadi materi cabang Persamaan Diferensial.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani pencarian titik tetap dengan penamaan jenisnya secara visual pada Bab 5.</p>
  </details>

  <details>
  <summary><h3>F. Pencatatan ringkasan kesetimbangan</h3></summary>
  <p><strong>Catatan:</strong> Format tabel standar untuk mendokumentasikan seluruh titik tetap satu model.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun inventaris titik tetap lengkap beserta status fisik dan tanda sekitarnya (Boyce &amp; DiPrima, 2017).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom koordinat, status domain, dan arah lokal</li>
    <li>Pengurutan berdasarkan posisi kuadran atau besaran peubah</li>
    <li>Keterlacakan ke persamaan nulklina asal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel kesetimbangan menyajikan pasangan (<em>x*</em>, <em>y*</em>), alasan fisik penerimaan, hasil uji residu nol, dan deskripsi kualitatif arus tetangga (Boyce &amp; DiPrima, 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat satu baris per pasangan cabang nulklina, lengkapi status valid atau ditolak, lalu simpan sebagai rujukan saat menggambar potret fase penuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: baris (1, 1) mencatat valid (kuadran I), residu (0, 0), arus kuadran berputar pelana. Latihan: susun tabel serupa untuk sistem <em>dx/dt = x(2 &minus; x &minus; y)</em>, <em>dy/dt = y(x &minus; 1)</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas analisis kestabilan global diserahkan ke bab-bab berikutnya dan cabang lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4 sebagai arsip titik acuan utama bagi Bab 5 sampai Bab 18.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Jenis titik tetap secara gambar</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih pengenalan pola geometris utama titik tetap berdasarkan orientasi aliran panah di sekitarnya tanpa menghitung matriks Jacobian penuh (Herman, 2024).</p>

  <details>
  <summary><h3>A. Simpul stabil dan simpul tak stabil</h3></summary>
  <p><strong>Catatan:</strong> Ciri visual lintasan yang semuanya masuk atau keluar tanpa berputar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan simpul penarik (<em>sink</em>) dari simpul penolak (<em>source</em>) secara grafis (Herman, 2024).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola panah radial atau melengkung searah menuju titik</li>
    <li>Ciri sumbu cepat dan sumbu lambat secara gambar</li>
    <li>Pembedaan simpul stabil dari tak stabil melalui tanda waktu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Simpul stabil menarik semua lintasan terdekat menuju (<em>x*</em>, <em>y*</em>) saat <em>t &rarr; &infin;</em>; simpul tak stabil menjauhkan seluruh lintasan saat <em>t</em> bertambah (Herman, 2024).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Amati apakah arah panah pada semua kuadran kecil mengelilingi titik tetap menunjuk ke dalam atau ke luar tanpa pola melingkar penuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sistem <em>dx/dt = &minus;2x</em>, <em>dy/dt = &minus;y</em> adalah simpul stabil; membalik tanda menjadi <em>dx/dt = 2x</em>, <em>dy/dt = y</em> menghasilkan simpul tak stabil. Latihan: sketsa tiga lintasan dari kuadran I dan III untuk kedua sistem.</p>
  <h4>Batas Cakupan</h4>
  <p>Simpul bintang dan simpul degenerasi berorde tinggi dibahas pada Persamaan Diferensial.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung taksiran panah Bab 4 dengan perbandingan pola pelana di Subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan semua titik yang menarik lintasan sebagai pusaran padahal tidak ada perputaran sudut.</p>
  </details>

  <details>
  <summary><h3>B. Titik pelana dan arah pemisah</h3></summary>
  <p><strong>Catatan:</strong> Pola aliran yang menarik pada satu arah namun menolak pada arah lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi titik pelana (<em>saddle</em>) serta kurva pemisah (<em>separatrix</em>) pada potret fase (Strogatz, 2018).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua lintasan khusus yang masuk dan dua yang keluar</li>
    <li>Lintasan lain membelok hiperbolik menjauhi titik</li>
    <li>Sifat ketidakstabilan pelana terhadap gangguan kecil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik pelana adalah kesetimbangan tak stabil yang memiliki arah stabil penarik sekaligus arah tak stabil penolak yang membagi bidang menjadi empat sektor (Strogatz, 2018).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cari titik tempat panah pada dua sisi berseberangan menunjuk masuk sedangkan dua sisi tegak lurusnya menunjuk keluar, lalu tandai garis masuk/keluarnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sistem <em>dx/dt = x</em>, <em>dy/dt = &minus;2y</em> menarik sepanjang sumbu <em>y</em> dan menolak sepanjang sumbu <em>x</em>, menghasilkan orbit hiperbolik <em>xy<sup>1/2</sup> = C</em>. Latihan: gambar empat sektor panah di sekitar (0, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema manifold stabil-takstabil non-linear tidak dibuktikan di buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Kunci penting untuk memahami batas daerah tarikan di Bab 7.</p>
  </details>

  <details>
  <summary><h3>C. Pusaran dan titik pusat</h3></summary>
  <p><strong>Catatan:</strong> Membedakan aliran spiral yang menyusut atau melebar dari orbit tertutup murni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali ciri pusaran stabil, pusaran tak stabil, dan titik pusat pada diagram fase (Boyce &amp; DiPrima, 2017).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lintasan melingkar sambil mendekat (pusaran stabil)</li>
    <li>Lintasan melingkar sambil menjauh (pusaran tak stabil)</li>
    <li>Orbit tertutup konsentris (titik pusat atau <em>center</em>)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada pusaran, jari-jari orbit <em>r(t)</em> berubah monoton sementara sudut <em>&theta;(t)</em> berputar terus; pada pusat, <em>r(t)</em> tetap sehingga orbit menutup sempurna (Boyce &amp; DiPrima, 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji satu titik pada sumbu mendatar dan satu pada sumbu tegak untuk memastikan arah rotasi, lalu periksa apakah komponen laju radial menarik ke dalam atau keluar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <em>dx/dt = &minus;x + 2y</em>, <em>dy/dt = &minus;2x &minus; y</em> adalah pusaran stabil searah jarum jam, sedangkan <em>dx/dt = y</em>, <em>dy/dt = &minus;x</em> adalah titik pusat. Latihan: bedakan arah rotasi dan kestabilan keduanya di (1, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Bifurkasi Hopf yang melahirkan siklus limit dipelajari pada cabang Persamaan Diferensial lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pembahasan arah putaran rinci di Bab 6.</p>
  </details>

  <details>
  <summary><h3>D. Uji pembeda pusaran dibanding pusat</h3></summary>
  <p><strong>Catatan:</strong> Kehati-hatian membaca sketsa agar pusaran sangat tipis tidak salah disebut pusat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi apakah orbit benar-benar tertutup atau menyimpang tipis setelah satu putaran penuh (Strogatz, 2018).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keterbatasan resolusi gambar tangan pada rotasi lambat</li>
    <li>Pengujian nilai <em>r dr/dt = x f + y g</em></li>
    <li>Sikap hati-hati menyimpulkan netralitas stabilitas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tanda besaran <em>x &middot; dx/dt + y &middot; dy/dt</em> sama dengan tanda laju perubahan kuadrat jarak <em>(1/2) d(r<sup>2</sup>)/dt</em> dari titik asal (Strogatz, 2018).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika gambar tampak seperti lingkaran tetapi belum pasti tertutup, hitung <em>x f + y g</em> pada beberapa titik di sekeliling asal; bila selalu negatif maka pusaran stabil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk <em>dx/dt = &minus;x + 2y</em>, <em>dy/dt = &minus;2x &minus; y</em>, diperoleh <em>xf + yg = &minus;(x<sup>2</sup> + y<sup>2</sup>) &lt; 0</em>, membuktikan pusaran stabil. Latihan: hitung tanda <em>xf + yg</em> bagi sistem <em>dx/dt = y</em>, <em>dy/dt = &minus;x</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk sistem non-linear non-konservatif diperlukan teori indeks atau fungsi Lyapunov.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih ketajaman verifikasi analitik ringan untuk melengkapi pembacaan gambar Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut sistem sebagai pusat stabil hanya karena lintasan terlihat melingkar dalam seperempat putaran.</p>
  </details>

  <details>
  <summary><h3>E. Merangkum klasifikasi gambar lima pola dasar</h3></summary>
  <p><strong>Catatan:</strong> Tabel perbandingan ringkas simpul, pelana, pusaran, dan pusat berdasarkan ciri panah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengklasifikasikan potret fase contoh ke dalam pola yang tepat beserta batas keyakinannya (Blanchard, Devaney &amp; Hall, 2002).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Matriks ciri visual: masuk, keluar, berputar, berbelok</li>
    <li>Tingkat kestabilan kualitatif tiap pola</li>
    <li>Penandaan kasus meragukan untuk verifikasi lanjutan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lima pola generik utama meliputi simpul stabil, simpul tak stabil, titik pelana, pusaran (stabil/tak stabil), dan pusat netral (Blanchard, Devaney &amp; Hall, 2002).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cocokkan arah panah di keempat kuadran dengan ciri lima pola, lalu tulis catatan keyakinan (jelas atau butuh uji <em>r dr/dt</em>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sistem dengan dua sektor masuk dan dua sektor keluar diklasifikasikan sebagai pelana tak stabil. Latihan: klasifikasikan tiga gambar medan arah yang berbeda tanpa diberikan persamaan eksplisitnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Klasifikasi sistem tak-linear non-hiperbolik berada di luar cakupan pengantar ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 dan membuka Bab 6 mengenai penentuan arah putaran lintasan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Arah putaran lintasan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menajamkan teknik menentukan orientasi gerak melingkar searah atau berlawanan jarum jam pada sistem berosilasi planar (Blanchard, Devaney &amp; Hall, 2002).</p>

  <details>
  <summary><h3>A. Uji sumbu untuk arah rotasi cepat</h3></summary>
  <p><strong>Catatan:</strong> Penentuan arah putaran hanya dari tanda satu komponen di sumbu positif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan apakah orbit berputar searah atau berlawanan jarum jam dalam satu langkah substitusi (Blanchard, Devaney &amp; Hall, 2002).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi <em>dy/dt</em> pada titik sumbu <em>x &gt; 0, y = 0</em></li>
    <li>Hubungan tanda positif dengan gerak berlawanan jarum jam</li>
    <li>Pengecekan ulang memakai titik sumbu <em>x = 0, y &gt; 0</em></li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Di titik (<em>a</em>, 0) dengan <em>a &gt; 0</em>, nilai <em>dy/dt &gt; 0</em> menandakan putaran berlawanan jarum jam, sedangkan <em>dy/dt &lt; 0</em> menandakan putaran searah jarum jam (Blanchard, Devaney &amp; Hall, 2002).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih titik uji sederhana (1, 0) pada sumbu mendatar positif, hitung <em>g(1, 0)</em>, dan cocokkan dengan arah gerak vertikal naik atau turun.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sistem <em>dx/dt = y</em>, <em>dy/dt = &minus;x</em> memberi <em>g(1, 0) = &minus;1 &lt; 0</em> sehingga berputar searah jarum jam. Latihan: tentukan arah putaran <em>dx/dt = &minus;y</em>, <em>dy/dt = x</em> memakai titik (1, 0) dan (0, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku bila terdapat titik tetap di sepanjang sumbu positif atau putaran berbalik antar daerah.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pengenalan pusaran dan pusat di Bab 5 dengan prosedur uji cepat.</p>
  </details>

  <details>
  <summary><h3>B. Komponen sudut polar pada sistem planar</h3></summary>
  <p><strong>Catatan:</strong> Penggunaan tanda laju perubahan sudut untuk verifikasi menyeluruh arah rotasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung dan menafsirkan ekspresi <em>x &middot; dy/dt &minus; y &middot; dx/dt</em> di sekitar titik asal (Strogatz, 2018).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan singkat <em>r<sup>2</sup> d&theta;/dt = x g &minus; y f</em></li>
    <li>Tanda positif sebagai putaran berlawanan jarum jam</li>
    <li>Pemeriksaan konsistensi dengan uji sumbu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam koordinat polar, laju sudut memenuhi <em>r<sup>2</sup> d&theta;/dt = x &middot; g(x, y) &minus; y &middot; f(x, y)</em> (Strogatz, 2018).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi <em>f</em> dan <em>g</em> ke <em>xg &minus; yf</em>, sederhanakan ekspresinya, lalu periksa apakah tandanya selalu positif atau negatif di luar titik asal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk <em>dx/dt = &minus;x + 2y</em>, <em>dy/dt = &minus;2x &minus; y</em>, didapat <em>xg &minus; yf = &minus;2(x<sup>2</sup> + y<sup>2</sup>) &lt; 0</em>, menegaskan putaran searah jarum jam di seluruh bidang. Latihan: hitung <em>xg &minus; yf</em> untuk <em>dx/dt = 2x &minus; 3y</em>, <em>dy/dt = 3x + 2y</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Koordinat polar digeser ke (<em>x*, y*</em>) jika pusat rotasi bukan di titik asal.</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan erat dengan uji radial <em>xf + yg</em> dari Bab 5 Subbab D.</p>
  </details>

  <details>
  <summary><h3>C. Menggambar panah orientasi di empat kuadran</h3></summary>
  <p><strong>Catatan:</strong> Membangun urutan panah mulus melingkari titik tetap tanpa patah sudut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melengkapi tanda arah pada empat kuadran agar putaran terlihat kontinu (Herman, 2024).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola urutan tanda (<em>+</em>, <em>+</em>), (<em>&minus;</em>, <em>+</em>), (<em>&minus;</em>, <em>&minus;</em>), (<em>+</em>, <em>&minus;</em>)</li>
    <li>Pergeseran letak sumbu rotasi bila titik tetap di luar asal</li>
    <li>Konsistensi panah saat menyeberangi garis nulklina</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Arah gerak global sekitar titik pusat mengikuti transisi berurutan tanda komponen pada keempat sektor yang dipisahkan nulklina (Herman, 2024).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gambarkan terlebih dahulu panah pada kedua nulklina, lalu tarik busur lengkung searah jarum jam atau berlawanan jarum jam yang menyinggung tegak panah nulklina tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada pusaran searah jarum jam berpusat di (2, 2), di titik (3, 2) panah menghadap ke bawah; di (2, 1) panah ke kiri; di (1, 2) ke atas; di (2, 3) ke kanan. Latihan: susun empat panah pemandu untuk pusaran berlawanan jarum jam di (1, 3).</p>
  <h4>Batas Cakupan</h4>
  <p>Siklus osilasi non-simetris seperti osilator Van der Pol hanya disentuh sebagai contoh batas.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat akurasi sketsa untuk model osilasi pada Bab 9 dan Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis panah di kuadran I searah jarum jam tetapi membalik panah di kuadran III berlawanan jarum jam.</p>
  </details>

  <details>
  <summary><h3>D. Verifikasi pergeseran fase waktu</h3></summary>
  <p><strong>Catatan:</strong> Mencocokkan arah putaran bidang fase dengan kurva waktu <em>x(t)</em> dan <em>y(t)</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membaca peubah mana yang mencapai puncak lebih dahulu dari orientasi rotasi (Boyce &amp; DiPrima, 2017).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan puncak <em>x</em> dan <em>y</em> pada putaran searah jarum jam</li>
    <li>Pembacaan keterlambatan fase seperempat siklus</li>
    <li>Kaitan orientasi putaran dengan sebab-akibat terapan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika lintasan berputar searah jarum jam pada bidang (<em>x, y</em>), puncak <em>y</em> tercapai lebih dulu sebelum puncak <em>x</em> pada setiap osilasi (Boyce &amp; DiPrima, 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ikuti lintasan bergerak di atas puncak <em>y</em> maksimum lalu berjalan ke kanan menuju <em>x</em> maksimum; catat selang urutan waktu terjadinya kedua puncak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada sistem mangsa-pemangsa, sumbu mendatar mangsa <em>x</em> dan sumbu tegak pemangsa <em>y</em> berputar berlawanan jarum jam sehingga puncak mangsa mendahului puncak pemangsa. Latihan: identifikasi peubah mana memuncak lebih dulu pada sistem <em>dx/dt = y</em>, <em>dy/dt = &minus;x</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis deret Fourier dan spektrum frekuensi berada di cabang lain.</p>
  <h4>Keterkaitan</h4>
  <p>Membantu pembaca menafsirkan makna fisik diagram fase pada Bab 9 dan Bab 16.</p>
  </details>

  <details>
  <summary><h3>E. Latihan terpadu arah putaran dan laju radial</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan uji <em>xg &minus; yf</em> dan <em>xf + yg</em> untuk memetakan empat kasus rotasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilah sistem linear planar menjadi pusaran stabil, pusaran tak stabil, atau pusat dengan arah putaran pasti (Strogatz, 2018).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji simultan tanda laju radial dan laju sudut</li>
    <li>Pembuatan sketsa mini untuk tiap kombinasi tanda</li>
    <li>Pencegahan tertukar antara sumbu <em>x</em> dan <em>y</em></li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Empat kombinasi tanda radial dan sudut menentukan geometri spiral secara lengkap di sekitar kesetimbangan terisolasi (Strogatz, 2018).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel dua kolom (tanda <em>xf + yg</em>, tanda <em>xg &minus; yf</em>) untuk setiap soal, nyatakan jenis dan arah putaran, lalu gambar satu putaran orbit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sistem <em>dx/dt = x + y</em>, <em>dy/dt = &minus;x + y</em> memberi <em>xf + yg = x<sup>2</sup> + y<sup>2</sup> &gt; 0</em> dan <em>xg &minus; yf = &minus;(x<sup>2</sup> + y<sup>2</sup>) &lt; 0</em>, berarti pusaran tak stabil searah jarum jam. Latihan: klasifikasikan <em>dx/dt = &minus;2x &minus; y</em>, <em>dy/dt = x &minus; 2y</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Sistem non-linear dengan perubahan arah rotasi lokal tidak dicakup pada latihan linear ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 dan mempersiapkan pembahasan daerah tarikan pada Bab 7.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Daerah tarikan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas pengelompokan kondisi awal berdasarkan titik tetap tujuan akhir yang dicapai lintasan dalam jangka panjang (Blanchard, Devaney &amp; Hall, 2002).</p>

  <details>
  <summary><h3>A. Konsep daerah tarikan suatu kesetimbangan</h3></summary>
  <p><strong>Catatan:</strong> Himpunan seluruh kondisi awal yang pada akhirnya menuju satu titik tetap stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan dan menandai daerah tarikan (<em>basin of attraction</em>) pada potret fase multistabil (Blanchard, Devaney &amp; Hall, 2002).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi himpunan tarik berdasarkan limit <em>t &rarr; &infin;</em></li>
    <li>Pentingnya kondisi awal pada sistem dengan lebih dari satu titik stabil</li>
    <li>Makna praktis batas keputusan pada model terapan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daerah tarikan titik tetap stabil <em>p*</em> adalah himpunan <em>B(p*) = {(x<sub>0</sub>, y<sub>0</sub>) | lim<sub>t&rarr;&infin;</sub> (x(t), y(t)) = p*}</em> (Blanchard, Devaney &amp; Hall, 2002).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi seluruh titik tetap stabil terlebih dahulu, lalu warnai atau arsir daerah tempat kumpulan lintasan berakhir pada masing-masing titik tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada persaingan dua spesies kuat, kuadran I terbagi menjadi daerah menuju (<em>K<sub>1</sub></em>, 0) dan daerah menuju (0, <em>K<sub>2</sub></em>). Latihan: jelaskan arti fisik bila titik awal berada tepat di daerah tarikan spesies pertama.</p>
  <h4>Batas Cakupan</h4>
  <p>Daerah tarikan fraktal pada sistem tiga dimensi atau peta chaos tidak dibahas di buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan jenis simpul/pelana Bab 5 dengan konsekuensi jangka panjang di Bab 10.</p>
  </details>

  <details>
  <summary><h3>B. Garis pemisah dan peran titik pelana</h3></summary>
  <p><strong>Catatan:</strong> Lintasan khusus yang membagi bidang menjadi dua wilayah nasib akhir berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melacak separatris yang masuk menuju titik pelana sebagai batas daerah tarikan (Strogatz, 2018).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lintasan masuk pelana (<em>stable manifold</em>) sebagai pagar pemisah</li>
    <li>Sensitivitas tinggi di dekat garis batas</li>
    <li>Mengapa titik awal tepat pada batas tidak menuju salah satu penarik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam sistem planar multistabil, batas antar daerah tarikan sering kali dibentuk oleh lintasan stabil (<em>separatrix</em>) yang berakhir tepat di sebuah titik pelana (Strogatz, 2018).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan posisi titik pelana di antara dua simpul stabil, ikuti panah masuk ke pelana mundur dalam waktu untuk menggambar kurva pemisah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada <em>dx/dt = x(3 &minus; x &minus; 2y)</em>, <em>dy/dt = y(2 &minus; x &minus; y)</em>, titik (1, 1) adalah pelana yang memisahkan kondisi awal menuju (3, 0) dari kondisi awal menuju (0, 2). Latihan: sketsa posisi perkiraan garis pemisah melewati (1, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian ketertutupan batas menggunakan teori himpunan topologi tidak dicakup.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi visual untuk analisis kepekaan keputusan pada Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar garis lurus sembarang sebagai batas daerah tarikan tanpa memperhatikan arah panah di sekitar titik pelana.</p>
  </details>

  <details>
  <summary><h3>C. Membandingkan dua nasib akhir dari kondisi awal dekat</h3></summary>
  <p><strong>Catatan:</strong> Demonstrasi kualitatif bagaimana pergeseran kecil melintasi separatris membalik hasil akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan dampak perubahan kecil nilai awal di dekat batas pemisah (Boyce &amp; DiPrima, 2017).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan sepasang titik uji di kedua sisi separatris</li>
    <li>Penelusuran arah gerak bertahap memakai panah medan</li>
    <li>Implikasi ketidakpastian pengukuran data awal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila dua kondisi awal <em>p<sub>a</sub></em> dan <em>p<sub>b</sub></em> dipisahkan oleh separatris, jarak keduanya dapat membesar tajam sehingga menuju kesetimbangan yang berlainan (Boyce &amp; DiPrima, 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil dua titik berjarak kecil (misalnya &plusmn;0,2) di kiri dan kanan titik pelana, lalu ikuti panah daerah monoton masing-masing.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada sistem Subbab B, titik (1,2; 0,8) cenderung bergerak menuju (3, 0), sedangkan (0,8; 1,2) bergerak menuju (0, 2). Latihan: periksa arah awal dari titik (1,5; 0,5) dan (0,5; 1,5) dengan menghitung tanda <em>dx/dt</em> dan <em>dy/dt</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Eksponen Lyapunov kuantitatif berada di luar ruang lingkup buku.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan konsep peka batas secara nyata pada studi kasus Bab 16 dan Bab 18.</p>
  </details>

  <details>
  <summary><h3>D. Menangani batas alami kuadran dan daerah tak terbatas</h3></summary>
  <p><strong>Catatan:</strong> Peran sumbu koordinat dan lintasan lari menuju tak hingga dalam sistem terapan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi kapan suatu kondisi awal tetap terkungkung di kuadran positif atau kabur tak terbatas (Herman, 2024).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Invariansi sumbu <em>x = 0</em> dan <em>y = 0</em> pada model populasi</li>
    <li>Ciri lintasan yang menjauhi seluruh titik tetap terbatas</li>
    <li>Pencatatan wilayah tak terbatas dalam peta daerah tarikan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika <em>f(0, y) = 0</em> dan <em>g(x, 0) = 0</em>, kedua sumbu koordinat adalah lintasan invarian yang tidak dapat ditembus oleh kondisi awal di kuadran I (Herman, 2024).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah sumbu koordinat merupakan bagian nulklina; jika ya, lintasan dari dalam kuadran pertama tidak akan pernah bernilai negatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada model persaingan di Subbab B, karena <em>f(0, y) = 0</em> dan <em>g(x, 0) = 0</em>, populasi yang awalnya positif tidak pernah melintas menjadi negatif. Latihan: uji invariansi kuadran I bagi <em>dx/dt = x(1 &minus; y)</em>, <em>dy/dt = y(x &minus; 1)</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan ledakan waktu hingga (<em>finite-time blow-up</em>) di luar pengantar ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan kepatuhan domain fisik sebelum masuk ke tabel tanda Bab 8.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menggambar arsir daerah tarikan</h3></summary>
  <p><strong>Catatan:</strong> Praktik mandiri memetakan daerah tarikan dan batasnya dari peta nulklina.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghasilkan sketsa daerah tarikan berarsir rapi untuk sistem dua kesetimbangan stabil (Blanchard, Devaney &amp; Hall, 2002).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggabungan nulklina, titik tetap, dan panah kompas</li>
    <li>Penempatan separatris yang konsisten dengan tanda daerah</li>
    <li>Pemberian arsiran serta legenda nasib akhir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sketsa daerah tarikan lengkap menunjukkan seluruh titik tetap, garis pemisah dari pelana, dan minimal satu lintasan contoh di dalam tiap wilayah (Blanchard, Devaney &amp; Hall, 2002).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dari menggambar nulklina dan arah panahnya, tandai titik pelana, tarik separatris dengan garis tebal berbeda, lalu arsir kedua wilayah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua wilayah arsir pada sistem persaingan menuju (3, 0) dan (0, 2) dipisahkan oleh kurva melewati (1, 1). Latihan: lengkapi arsir daerah tarikan untuk sistem <em>dx/dt = x(2 &minus; x &minus; y)</em>, <em>dy/dt = y(2 &minus; x &minus; y)</em> atau modifikasinya <em>dy/dt = y(3 &minus; 2x &minus; y)</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Bifurkasi yang menghilangkan salah satu daerah tarikan hanya dibahas konseptual di Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih penyusunan peta lengkap sebelum beralih ke tabel tanda terstruktur di Bab 8.</p>
  </details>

  <details>
  <summary><h3>F. Evaluasi kesalahan membaca batas pemisah</h3></summary>
  <p><strong>Catatan:</strong> Pengecekan ulang untuk menghindari klaim keliru mengenai wilayah keamanan sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendeteksi kekeliruan batas daerah tarikan ketika panah di sekitar garis batas tidak sejalan (Strogatz, 2018).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji lintasan penyeberangan separatris (terlarang karena ketunggalan)</li>
    <li>Pemeriksaan ulang titik uji tepat di garis batas</li>
    <li>Sikap hati-hati pada sketsa manual beresolusi kasar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Berdasarkan ketunggalan solusi, tidak ada lintasan lain yang boleh memotong separatris dari satu daerah tarikan ke daerah tarikan lainnya (Strogatz, 2018).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah panah kompas di sepanjang sketsa batas selalu sejajar atau menuju pelana; bila ada panah yang menyilang tegas, posisi separatris harus digeser.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila panah di (1, 0,5) mengarah kuat ke kanan-atas, separatris tidak dapat diletakkan vertikal tepat melintasi (1, 0,5). Latihan: evaluasi posisi garis pemisah buatan teman menggunakan tiga titik uji.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis sensitivitas stokastik terhadap gangguan acak berada di luar ruang lingkup deterministik.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 dan menjadi kontrol mutu bagi seluruh studi kasus Bab 16 sampai Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan jarak fisik terdekat ke suatu titik tetap otomatis menjamin lintasan berakhir di titik tersebut.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Tabel tanda turunan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menstandarkan pembuatan tabel tanda laju perubahan sebagai jembatan yang bebas salah tafsir antara persamaan aljabar dan sketsa panah (Boyce &amp; DiPrima, 2017).</p>

  <details>
  <summary><h3>A. Kolom daerah hasil partisi nulklina</h3></summary>
  <p><strong>Catatan:</strong> Cara menamai dan membatasi setiap daerah planar ke dalam baris tabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun daftar daerah monoton tanpa ada bagian bidang yang terlewat atau tumpang tindih (Boyce &amp; DiPrima, 2017).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penomoran daerah I, II, III, IV sesuai urutan ruang</li>
    <li>Penulisan batas pertidaksamaan tiap daerah secara eksplisit</li>
    <li>Pemilihan satu titik uji bersih di dalam masing-masing daerah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Partisi bidang oleh nulklina membentuk himpunan daerah saling lepas <em>D<sub>1</sub>, D<sub>2</sub>, &hellip;, D<sub>k</sub></em> dengan tanda <em>f</em> dan <em>g</em> tetap pada tiap <em>D<sub>i</sub></em> (Boyce &amp; DiPrima, 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gambar dulu kedua nulklina dengan label nomor daerah, lalu tulis pertidaksamaan penentu masing-masing daerah di kolom pertama tabel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua garis <em>x = 2</em> dan <em>y = 1</em> membagi bidang menjadi empat kuadran geser, misalnya Daerah I: <em>x &gt; 2, y &gt; 1</em> dengan titik uji (3, 2). Latihan: daftarkan empat daerah dan titik ujinya untuk <em>dx/dt = y &minus; x</em>, <em>dy/dt = 2 &minus; x &minus; y</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Partisi daerah pada ruang berdimensi tiga atau lebih berada di luar bahasan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Mengubah sketsa daerah monoton Bab 3 menjadi format tabular terstruktur.</p>
  </details>

  <details>
  <summary><h3>B. Kolom tanda laju dan arah kompas</h3></summary>
  <p><strong>Catatan:</strong> Pengisian nilai numerik, tanda positif/negatif, dan terjemahan arah gerak panah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengisi kolom tanda <em>dx/dt</em> dan <em>dy/dt</em> secara konsisten lalu mengubahnya menjadi panah diagonal (Herman, 2024).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan kolom nilai numerik dari kolom tanda</li>
    <li>Terjemahan pasangan (+, +) menjadi timur laut dan seterusnya</li>
    <li>Penambahan kolom catatan khusus untuk garis batas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Korelasi arah standar menetapkan <em>f &gt; 0</em> (&rarr;), <em>f &lt; 0</em> (&larr;), <em>g &gt; 0</em> (&uarr;), dan <em>g &lt; 0</em> (&darr;) pada koordinat Kartesius kanan (Herman, 2024).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan titik uji ke rumus <em>f</em> dan <em>g</em>, tuliskan nilai angkanya terlebih dulu sebelum menyederhanakan ke simbol tanda dan panah kompas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk <em>dx/dt = x &minus; 2</em>, <em>dy/dt = 1 &minus; y</em> di titik (3, 2), didapat <em>dx/dt = +1</em> (&rarr;) dan <em>dy/dt = &minus;1</em> (&darr;), maka arah gerak tenggara. Latihan: lengkapi tiga baris daerah sisanya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan perhitungan panjang vektor apabila diperlukan untuk visualisasi proporsional.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi templat kerja cepat untuk latihan Bab 12, Bab 13, dan studi kasus Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Melompat langsung menuliskan panah tanpa mencatat nilai numerik sehingga kesalahan hitung tanda sulit dilacak.</p>
  </details>

  <details>
  <summary><h3>C. Contoh pengisian lengkap sistem non-linear</h3></summary>
  <p><strong>Catatan:</strong> Simulasi langkah demi langkah penyusunan tabel tanda untuk sistem dengan empat daerah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun tabel tanda utuh dari sebuah model persaingan dua peubah non-linear (Strogatz, 2018).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penentuan titik potong dalam kuadran pertama</li>
    <li>Uji empat daerah di antara dua garis nulklina miring</li>
    <li>Pencocokan hasil tabel dengan panah pada sumbu batas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sistem <em>dx/dt = x(3 &minus; x &minus; 2y)</em>, <em>dy/dt = y(2 &minus; x &minus; y)</em>, tanda di dalam kuadran I ditentukan oleh faktor linear (<em>3 &minus; x &minus; 2y</em>) dan (<em>2 &minus; x &minus; y</em>) (Strogatz, 2018).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan titik uji (0,5; 0,5), (2; 0,5), (0,5; 2), dan (2, 2); evaluasi kedua faktor linear lalu isi arah kompas di tabel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di (0,5; 0,5) tanda (+, +) menuju kanan-atas; di (2, 2) tanda (&minus;, &minus;) menuju kiri-bawah; di (2; 0,5) tanda (0, &minus;0,25) atau tepat ke bawah. Latihan: ulangi evaluasi di titik (2,5; 0,2) dan (0,2; 1,8).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan kasus khusus saat nulklina bersinggungan tanpa memotong tidak dimasukkan.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan materi Bab 3 dan Bab 4 menjadi tabel keputusan komprehensif.</p>
  </details>

  <details>
  <summary><h3>D. Pengecekan silang perubahan tanda antar daerah</h3></summary>
  <p><strong>Catatan:</strong> Aturan konsistensi bahwa menyeberangi satu nulklina hanya membalik tepat satu komponen tanda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendeteksi salah hitung tabel secara cepat dengan memeriksa transisi antar daerah bersebelahan (Blanchard, Devaney &amp; Hall, 2002).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip satu garis batas, satu tanda berubah</li>
    <li>Deteksi kejanggalan bila dua tanda berubah sekaligus tanpa melewati titik tetap</li>
    <li>Verifikasi ulang baris yang dicurigai</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Saat melintasi kurva <em>x</em>-nulklina sederhana secara transversal di luar titik tetap, tanda <em>dx/dt</em> berbalik sementara tanda <em>dy/dt</em> tetap sama (Blanchard, Devaney &amp; Hall, 2002).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan pasangan tanda pada setiap dua daerah yang berbagi sisi batas; bila keduanya berganti tanda serentak, hitung ulang nilai di kedua titik uji.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: daerah (+, +) bertetangga melintasi <em>y</em>-nulklina wajib menjadi (+, &minus;), bukan (&minus;, &minus;). Latihan: temukan satu kesalahan tanda sengaja pada tabel empat daerah yang diberikan.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk akar sederhana; faktor pangkat genap seperti <em>(x &minus; 1)<sup>2</sup></em> tidak membalik tanda.</p>
  <h4>Keterkaitan</h4>
  <p>Mengurangi tingkat kesalahan dasar pada Bab 11 dan mempercepat audit mandiri.</p>
  </details>

  <details>
  <summary><h3>E. Konversi tabel tanda ke sketsa potret fase</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan baris tabel kembali menjadi diagram garis arah yang mulus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggambar minimal empat lintasan contoh hanya dengan membaca tabel tanda terverifikasi (Herman, 2024).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemindahan panah kompas ke tiap daerah pada kertas berpetak</li>
    <li>Pengikatan arah masuk dan keluar di garis batas</li>
    <li>Pengecekan bahwa tidak ada lintasan saling berpotongan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Potret fase kualitatif terbentuk ketika panah kompas tiap daerah dihubungkan secara kontinu melintasi segmen nulklina tegak atau mendatar (Herman, 2024).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gambar batas nulklina dahulu, tempelkan panah dari tabel pada tengah tiap daerah, lalu tarik kurva mulus yang menyinggung arah panah tanpa sudut tajam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lintasan dari (0,5; 0,5) bergerak kanan-atas hingga memotong salah satu nulklina lalu berbelok menuju (3, 0) atau (0, 2). Latihan: buat sketsa tiga lintasan berbeda dari tabel Subbab C.</p>
  <h4>Batas Cakupan</h4>
  <p>Kurva tepat berbasis integrasi numerik Euler/Runge-Kutta bukan tujuan bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 dan menyiapkan penerapan model terapan pada Bab 9.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Medan arah untuk model terapan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerjemahkan fenomena dunia nyata dua peubah menjadi diagram medan arah dan nulklina yang bermakna (Strogatz, 2018).</p>

  <details>
  <summary><h3>A. Model interaksi dua peubah: persaingan dan simbiosis</h3></summary>
  <p><strong>Catatan:</strong> Membedakan tanda suku silang interaksi antar dua populasi atau agen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali pola interaksi persaingan, mangsa-pemangsa, dan mutualisme dari tanda koefisien persamaan (Strogatz, 2018).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti fisis tanda negatif dan positif pada suku <em>xy</em></li>
    <li>Perbedaan bentuk nulklina linear dan hiperbolik</li>
    <li>Identifikasi arah panah di kuadran positif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada sistem interaksi dua populasi, suku <em>&minus;a<sub>12</sub>xy</em> dan <em>&minus;a<sub>21</sub>xy</em> mencerminkan persaingan, sedangkan tanda berlawanan mencerminkan relasi mangsa-pemangsa (Strogatz, 2018).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa tanda koefisien <em>xy</em> pada kedua persamaan sebelum menggambar nulklina, lalu beri keterangan peran masing-masing peubah pada label sumbu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sistem <em>dx/dt = x(3 &minus; x &minus; 2y)</em>, <em>dy/dt = y(2 &minus; x &minus; y)</em> memodelkan persaingan karena keduanya bertanda negatif di suku <em>xy</em>. Latihan: sebutkan jenis interaksi dari <em>dx/dt = x(2 &minus; y)</em>, <em>dy/dt = y(x &minus; 1)</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengantar mendalam model Lotka-Volterra dan logistik tunggal telah dibahas pada Buku 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan alat tabel tanda Bab 8 ke sistem kontekstual sebelum studi kasus dua tangki di Bab 14.</p>
  </details>

  <details>
  <summary><h3>B. Model reaksi dua zat kimia berurutan</h3></summary>
  <p><strong>Catatan:</strong> Representasi peluruhan berantai zat A menjadi zat B dalam bejana teraduk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuat medan arah peluruhan seri dua kompartemen dan membaca posisi puncak zat antara (Boyce &amp; DiPrima, 2017).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan laju <em>dx/dt = &minus;k<sub>1</sub>x</em>, <em>dy/dt = k<sub>1</sub>x &minus; k<sub>2</sub>y</em></li>
    <li>Makna <em>y</em>-nulklina <em>y = (k<sub>1</sub>/k<sub>2</sub>)x</em> sebagai lokasi puncak konsentrasi B</li>
    <li>Kecenderungan jangka panjang menuju titik asal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada reaksi berurutan orde satu dengan <em>k<sub>1</sub>, k<sub>2</sub> &gt; 0</em>, konsentrasi zat antara <em>y</em> mencapai nilai maksimum tepat saat lintasan memotong <em>y</em>-nulklina <em>y = (k<sub>1</sub>/k<sub>2</sub>)x</em> (Boyce &amp; DiPrima, 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gambar garis <em>y = (k<sub>1</sub>/k<sub>2</sub>)x</em> di kuadran I, beri panah mendatar ke kiri sepanjang garis, dan perhatikan lintasan naik di bawah garis lalu turun di atas garis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila <em>k<sub>1</sub> = 0,4</em> dan <em>k<sub>2</sub> = 0,2</em> per jam, <em>y</em>-nulklina adalah garis <em>y = 2x</em>; saat (<em>x, y</em>) = (5, 4), <em>dx/dt = &minus;2</em> dan <em>dy/dt = 1,2</em> (naik ke kiri-atas). Latihan: hitung arah di (5, 12).</p>
  <h4>Batas Cakupan</h4>
  <p>Reaksi reversibel orde tinggi dan kesetimbangan termodinamika tidak dicakup.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan kegunaan langsung nulklina untuk menemukan puncak fisis tanpa menyelesaikan rumus eksponensial.</p>
  </details>

  <details>
  <summary><h3>C. Pegas teredam dalam koordinat posisi dan kecepatan</h3></summary>
  <p><strong>Catatan:</strong> Mengubah persamaan gerak orde dua menjadi sistem planar untuk dibaca di bidang fase.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menterjemahkan persamaan osilator pegas teredam ke pasangan (<em>x, v</em>) dan menafsirkan spiralnya (Blanchard, Devaney &amp; Hall, 2002).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi <em>v = dx/dt</em> dan <em>dv/dt = &minus;(b/m)v &minus; (k/m)x</em></li>
    <li>Arti sumbu posisi <em>x</em> dan sumbu kecepatan <em>v</em></li>
    <li>Perbedaan redaman kurang, kritis, dan lebih secara gambar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Substitusi <em>v = x&prime;</em> mereduksi osilator linier orde dua menjadi sistem otonom planar dengan <em>x</em>-nulklina sumbu <em>v = 0</em> (Blanchard, Devaney &amp; Hall, 2002).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan persamaan kecepatan <em>dx/dt = v</em> dan percepatan <em>dv/dt</em>, tandai sumbu <em>v = 0</em> dengan panah vertikal, lalu cek putaran searah jarum jam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk <em>m = 1, b = 2, k = 5</em> didapat <em>dx/dt = v</em>, <em>dv/dt = &minus;5x &minus; 2v</em>; di (1, 0) arah lurus ke bawah <em>(0, &minus;5)</em> sehingga berputar searah jarum jam menuju (0, 0). Latihan: uji tanda laju di (0, 1) dan (&minus;1, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Osilator non-linear terpaksa dan fenomena resonansi berada di cabang Fisika dan Persamaan Diferensial.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung uji arah putaran Bab 6 dengan sistem mekanika klasik.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis panah di atas sumbu <em>x</em> (saat <em>v &gt; 0</em>) mengarah ke kiri alih-alih ke kanan.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa satuan pada model terapan</h3></summary>
  <p><strong>Catatan:</strong> Verifikasi konsistensi dimensi setiap suku di kedua ruas persamaan model.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan seluruh konstanta dan variabel memiliki satuan selaras sebelum menggambar medan (Boyce &amp; DiPrima, 2017).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji dimensi laju <em>[x]/[t]</em> dan <em>[y]/[t]</em></li>
    <li>Satuan konstanta perpindahan dan laju pertumbuhan</li>
    <li>Pencegahan penjumlahan dua besaran berbeda dimensi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Homogenitas dimensi mensyaratkan setiap suku di ruas kanan <em>dx/dt</em> mempunyai satuan sama dengan peubah <em>x</em> dibagi satuan waktu <em>t</em> (Boyce &amp; DiPrima, 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis satuan dalam tanda kurung siku untuk setiap variabel dan konstanta, lalu kalikan serta sederhanakan setiap suku satu per satu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika <em>x</em> dalam kg dan <em>t</em> dalam menit, maka koefisien <em>r</em> dalam <em>&minus;rx</em> bersatuan menit<sup>&minus;1</sup>. Latihan: tentukan satuan <em>k</em> pada model interaksi <em>dx/dt = &minus;kxy</em> bila <em>x</em> dan <em>y</em> dalam individu dan <em>t</em> dalam bulan.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis Buckingham-Pi penuh berada di cabang Mekanika Fluida, bukan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pemeriksaan kewajaran satuan pada Bab 11, Bab 14, dan Bab 18.</p>
  </details>

  <details>
  <summary><h3>E. Menafsirkan makna bisnis dan rekayasa dari potret fase</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan pola kurva geometris kembali menjadi bahasa keputusan praktis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyampaikan rekomendasi singkat berbasis sketsa medan arah kepada pembaca non-matematis (Herman, 2024).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyampaian arti titik tetap sebagai keadaan mantap</li>
    <li>Penjelasan osilasi, puncak sementara, dan batas kritis</li>
    <li>Penyertaan asumsi model agar interpretasi tetap jujur</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laporan kualitatif yang baik menerjemahkan setiap fitur geometri (nulklina, titik tetap, daerah tarikan) ke dalam perubahan kuantitas nyata bersatuan jelas (Herman, 2024).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Mulailah dari kondisi awal nyata, jelaskan arah kecenderungan awal, sebutkan puncak atau ambang penting, lalu nyatakan nilai akhir jangka panjang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada reaksi Subbab B, ketika konsentrasi zat antara melewati garis <em>y = 2x</em>, nilainya mulai menurun sehingga waktu panen optimum berada di dekat persilangan tersebut. Latihan: tulis satu paragraf interpretasi untuk pegas teredam di Subbab C.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis biaya-manfaat finansial terperinci dipelajari di Matematika Keuangan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 dan mengantar pembaca ke penaksiran perilaku jangka panjang di Bab 10.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Penaksiran perilaku jangka panjang</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkai pembacaan lintasan, nulklina, dan titik tetap untuk memprediksi kondisi asimtotik sistem saat <em>t &rarr; &infin;</em> (Strogatz, 2018).</p>

  <details>
  <summary><h3>A. Membaca lintasan menuju kesetimbangan</h3></summary>
  <p><strong>Catatan:</strong> Menelusuri jejak kualitatif dari titik awal hingga berhenti di penarik stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyimpulkan nilai limit (<em>x(&infin;), y(&infin;)</em>) tanpa menyelesaikan persamaan secara eksplisit (Strogatz, 2018).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pelacakan panah berurutan melintasi sel daerah monoton</li>
    <li>Pembedaan pendekatan monoton dari pendekatan berosilasi</li>
    <li>Pencatatan arah pendekatan terhadap sumbu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila lintasan masuk ke daerah terperangkap tertutup yang hanya memuat satu simpul stabil tanpa orbit tertutup, solusi menuju titik tetap tersebut (Strogatz, 2018).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dari titik awal yang diberikan, ikuti panah kompas sampai menyeberangi nulklina, ulangi tiap daerah hingga mendekati lingkaran penarik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada reaksi seri <em>dx/dt = &minus;0,4x</em>, <em>dy/dt = 0,4x &minus; 0,2y</em> dari (10, 0), lintasan naik hingga memotong <em>y = 2x</em> lalu meluncur turun menuju (0, 0). Latihan: taksir perilaku akhir dari (0, 10).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian formal teorema Poincare-Bendixson tidak dicakup pada bab pengantar ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan keterampilan tabel tanda Bab 8 dengan analisis nasib akhir.</p>
  </details>

  <details>
  <summary><h3>B. Mengenali kecenderungan menuju tak hingga</h3></summary>
  <p><strong>Catatan:</strong> Ciri visual lintasan yang lolos dari seluruh titik tetap dan tumbuh tanpa batas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi kapan sebuah model gagal memiliki kesetimbangan penarik terbatas (Boyce &amp; DiPrima, 2017).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sel daerah luar yang semua panahnya mengarah menjauh</li>
    <li>Perbandingan laju tumbuh kedua sumbu di wilayah besar</li>
    <li>Peringatan keterbatasan fisik model saat peubah membesar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika seluruh panah pada batas kotak persegi besar [0, <em>M</em>]<sup>2</sup> menunjuk ke luar tanpa terkurung, lintasan cenderung menuju tak hingga atau keluar dari domain valid (Boyce &amp; DiPrima, 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi tanda komponen pada garis besar seperti <em>x = 100</em> dan <em>y = 100</em> untuk memastikan apakah sistem mendorong keluar atau menahan ke dalam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada <em>dx/dt = x + y</em>, <em>dy/dt = x + 2y</em> di kuadran I, kedua laju selalu positif sehingga seluruh titik awal positif tumbuh menuju tak hingga. Latihan: uji tanda laju pada batas <em>x = 50, y = 50</em> untuk <em>dx/dt = x(x &minus; 1)</em>, <em>dy/dt = y(2 &minus; y)</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Istilah teknis <em>blow-up</em> waktu hingga dibahas pada cabang Persamaan Diferensial.</p>
  <h4>Keterkaitan</h4>
  <p>Membantu pembaca mengenali kapan asumsi daya dukung hilang dalam model terapan.</p>
  </details>

  <details>
  <summary><h3>C. Memprediksi osilasi menetap atau teredam</h3></summary>
  <p><strong>Catatan:</strong> Membedakan putaran yang mengecil menuju titik tetap dari siklus berulang terus-menerus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai apakah sebuah model akan stabil diam atau terus berosilasi secara kualitatif (Blanchard, Devaney &amp; Hall, 2002).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola spiral menyempit sebagai tanda redaman energi</li>
    <li>Pola pita gelang atau lingkaran tertutup sebagai osilasi menetap</li>
    <li>Contoh fisik bandul teredam dibanding tanpa redaman</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Osilasi teredam ditandai jarak ke titik tetap yang mengecil di setiap putaran; osilasi menetap membentuk kurva tertutup yang berulang periodik (Blanchard, Devaney &amp; Hall, 2002).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan jari-jari lintasan di dua perpotongan berturut-turut dengan sumbu mendatar positif setelah satu putaran penuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila perpotongan pertama berada di (4, 0) dan putaran berikutnya di (1,2; 0), osilasi teredam menuju titik tetap; bila kembali di (4, 0), osilasi menetap. Latihan: bandingkan hasil <em>xf + yg</em> untuk pegas dengan <em>b = 0</em> dan <em>b = 2</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Kriteria Dulac dan Bendixson untuk menyingkirkan siklus limit dipelajari di tingkat lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung Bab 6 (putaran) dengan evaluasi keberlanjutan di Bab 15.</p>
  </details>

  <details>
  <summary><h3>D. Menaksir nilai puncak sementara sebelum stabil</h3></summary>
  <p><strong>Catatan:</strong> Membaca kondisi ekstrem transien yang terjadi sebelum sistem mencapai keadaan mantap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menemukan lokasi perpotongan nulklina tempat <em>x</em> atau <em>y</em> mencapai nilai maksimum atau minimum sementara (Herman, 2024).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik balik horizontal saat melintasi <em>x</em>-nulklina</li>
    <li>Titik balik vertikal saat melintasi <em>y</em>-nulklina</li>
    <li>Perbedaan nilai puncak transien dan nilai kesetimbangan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai ekstrem lokal <em>x(t)</em> terjadi saat lintasan memotong <em>x</em>-nulklina, sedangkan ekstrem lokal <em>y(t)</em> terjadi saat memotong <em>y</em>-nulklina (Herman, 2024).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai setiap titik potong lintasan terhadap kedua nulklina, lalu catat apakah nilainya lebih besar atau lebih kecil daripada keadaan akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada reaksi seri Bab 9 Subbab B, meski nilai akhir zat antara <em>y(&infin;) = 0</em>, nilainya melonjak mencapai puncak saat melintasi <em>y = 2x</em>. Latihan: jelaskan kapan peubah <em>x</em> mencapai nilai minimum sementara sebelum naik kembali pada lintasan melingkar.</p>
  <h4>Batas Cakupan</h4>
  <p>Penentuan koordinat waktu pasti <em>t<sub>puncak</sub></em> memerlukan solusi numerik atau analitik.</p>
  <h4>Keterkaitan</h4>
  <p>Sangat berguna dalam perancangan batas kapasitas tangki dan kolam pada Bab 14 dan Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai keamanan sistem hanya dari titik tetap akhir tanpa memeriksa puncak lonjakan transien.</p>
  </details>

  <details>
  <summary><h3>E. Membandingkan skenario dari beberapa kondisi awal</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan tabel prediksi jangka panjang untuk tiga atau lebih titik mulai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum perbandingan lintasan dalam satu tabel ringkas yang mudah dibaca (Strogatz, 2018).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan titik awal di daerah tarikan berbeda</li>
    <li>Pencatatan arah awal, puncak sementara, dan limit akhir</li>
    <li>Verifikasi bahwa semua skenario patuh pada batas domain</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Analisis skenario awal memetakan pasangan (<em>x<sub>0</sub>, y<sub>0</sub></em>) &rarr; (<em>x(&infin;), y(&infin;)</em>) beserta deskripsi jalur transien utamanya (Strogatz, 2018).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih minimal tiga kondisi awal yang mewakili daerah monoton atau kuadran berbeda, susun jalur masing-masing, lalu rangkum dalam tabel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada model persaingan Bab 7, (0,5; 2) menuju (0, 2); (2; 0,5) menuju (3, 0); sedangkan (1, 1) tetap diam. Latihan: susun tabel tiga skenario untuk model dua tangki garam Bab 4 Subbab C dengan total 30 kg.</p>
  <h4>Batas Cakupan</h4>
  <p>Optimasi pemilihan kondisi awal berdasarkan fungsi biaya berada di cabang lain.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan Bab 16 tentang bidang fase untuk pengambilan keputusan.</p>
  </details>

  <details>
  <summary><h3>F. Menguji kewajaran taksiran asimtotik</h3></summary>
  <p><strong>Catatan:</strong> Langkah akhir memastikan ramalan jangka panjang masuk akal secara fisis dan matematis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melakukan uji kewajaran batas nilai akhir terhadap hukum kekekalan dan logika terapan (Boyce &amp; DiPrima, 2017).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan tanda positif/negatif limit akhir</li>
    <li>Pengecekan hukum kekekalan massa atau energi</li>
    <li>Konsistensi limit dengan seluruh panah sekitar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suatu prediksi asimtotik sah bila memenuhi persamaan kesetimbangan, masuk domain fisik, dan menghormati kuantitas kekal bila ada (Boyce &amp; DiPrima, 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi nilai prediksi (<em>x*, y*</em>) ke hukum kekekalan awal (misalnya <em>x + y = C</em>) dan ke kedua ruas nol persamaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila tangki awal memuat 30 kg garam total, prediksi akhir (12, 20) salah karena jumlahnya 32 kg; nilai benar adalah (10, 20). Latihan: uji kewajaran klaim bahwa pegas teredam berhenti di (1, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pengujian statistik data eksperimen nyata.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 dan menyiapkan audit kesalahan klasik pada Bab 11.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Kesalahan umum bidang fase</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum pola kesalahan yang paling sering muncul saat menggambar maupun membaca bidang fase beserta cara memperbaikinya (Blanchard, Devaney &amp; Hall, 2002).</p>

  <details>
  <summary><h3>A. Salah tanda panah dan arah mata panah</h3></summary>
  <p><strong>Catatan:</strong> Kekeliruan membaca tanda <em>dx/dt</em> sehingga mata panah mengarah berlawanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendeteksi serta mengoreksi panah yang memiliki kemiringan benar tetapi arah gerak terbalik (Blanchard, Devaney &amp; Hall, 2002).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyebab utama: hanya menghitung rasio <em>g/f</em> dan melupakan tanda pembilang/penyebut</li>
    <li>Gejala visual: panah bertabrakan berlawanan arah tanpa titik tetap</li>
    <li>Aturan verifikasi tanda terpisah untuk komponen <em>x</em> dan <em>y</em></li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio <em>(&minus;g)/(&minus;f) = g/f</em> memberi garis singgung yang sama, namun arah panahnya berbalik 180&deg; (Blanchard, Devaney &amp; Hall, 2002).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan pernah menentukan mata panah hanya dari nilai kemiringan; selalu periksa tanda <em>f(x, y)</em> untuk kiri/kanan dan tanda <em>g(x, y)</em> untuk atas/bawah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di titik (&minus;2, 4) pada <em>dx/dt = &minus;2x</em>, <em>dy/dt = &minus;y</em>, rasio adalah &minus;1. Karena <em>f = +4 &gt; 0</em> dan <em>g = &minus;4 &lt; 0</em>, panah mengarah kanan-bawah, bukan kiri-atas. Latihan: perbaiki tiga arah panah yang berbalik pada soal uji.</p>
  <h4>Batas Cakupan</h4>
  <p>Menekankan koreksi sketsa manual; bug visualisasi kode pemrograman dibahas di Ilmu Komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan kembali disiplin verifikasi Bab 2 dan Bab 8.</p>
  </details>

  <details>
  <summary><h3>B. Tertukar sumbu dan label nulklina</h3></summary>
  <p><strong>Catatan:</strong> Kesalahan membalik peran sumbu <em>x</em> dengan <em>y</em> atau menukar panah tegak dan mendatar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi dan meluruskan tertukarnya persamaan <em>x</em>-nulklina dan <em>y</em>-nulklina (Herman, 2024).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dampak fatal menukar panah vertikal dan horizontal pada nulklina</li>
    <li>Tips penulisan pengingat singkat langsung di sebelah persamaan</li>
    <li>Pengecekan ulang koordinat titik uji (<em>x, y</em>)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><em>x</em>-nulklina berarti perubahan <em>x</em> nol sehingga titik hanya bergerak vertikal sepanjang <em>y</em>; kesalahan umum ialah menggambar panah horizontal pada garis tersebut (Herman, 2024).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis keterangan eksplisit &lsquo;<em>dx/dt = 0</em> &rArr; panah tegak&rsquo; dan &lsquo;<em>dy/dt = 0</em> &rArr; panah mendatar&rsquo; di atas halaman kerja sebelum menggambar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada <em>dx/dt = y &minus; 2</em>, garis <em>y = 2</em> adalah <em>x</em>-nulklina sehingga panahnya tegak ke atas atau ke bawah, bukan mendatar. Latihan: periksa apakah garis <em>x = 3</em> pada <em>dy/dt = x &minus; 3</em> berpanah mendatar atau tegak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konvensi koordinat kidal pada grafika komputer tiga dimensi.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kekeliruan klasifikasi simpul dan pelana pada Bab 12 dan Bab 13.</p>
  </details>

  <details>
  <summary><h3>C. Mengabaikan satuan dan batas fisik domain</h3></summary>
  <p><strong>Catatan:</strong> Meloloskan koordinat negatif atau menafsirkan skala berbeda tanpa konversi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali cacat dimensi dan domain pada sketsa model terapan (Boyce &amp; DiPrima, 2017).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bahaya membaca waktu dalam detik padahal laju tertulis per menit</li>
    <li>Menggambar populasi negatif di kuadran II dan III sebagai solusi nyata</li>
    <li>Memeriksa ulang batas maksimum fisik seperti volume tangki</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model fisik sah hanya pada domain bertanda dan bersatuan seragam; mencampur satuan waktu memutar rasio kemiringan secara keliru (Boyce &amp; DiPrima, 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konversikan seluruh laju ke satu satuan waktu yang sama sebelum mengisi tabel angka, lalu tandai sumbu batas fisik dengan garis tebal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tangki A mengalir masuk 2 L/menit dan tangki B bocor 0,1 L/detik (setara 6 L/menit); salah satuan akan menukar posisi garis kesetimbangan. Latihan: koreksi persamaan <em>dx/dt</em> jika laju tertulis per jam tetapi <em>t</em> diukur dalam hari.</p>
  <h4>Batas Cakupan</h4>
  <p>Konversi satuan fisika lanjut di luar ruang lingkup matematika terapan dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi rambu peringatan menjelang soal cerita dua tangki air Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan suatu model populasi bangkrut ke nilai negatif padahal laju kelahiran dan kematian bernilai nol di nol.</p>
  </details>

  <details>
  <summary><h3>D. Menggambar lintasan berpotongan atau patah</h3></summary>
  <p><strong>Catatan:</strong> Pelanggaran prinsip ketunggalan dan kehalusan pada sketsa potret fase.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperbaiki diagram tangan yang menampilkan sudut lancip di nulklina atau silangan orbit (Strogatz, 2018).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyebab silangan: menarik lintasan tergesa-gesa tanpa mengikuti panah antara</li>
    <li>Penyebab sudut tajam: lupa bahwa kemiringan mendatar atau tegak saat memotong nulklina</li>
    <li>Teknik menarik kurva bantu tipis dengan pensil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada sistem halus, lintasan hanya boleh bertemu di titik tetap dan harus berbelok mulus melewati nulklina dengan garis singgung vertikal atau horizontal (Strogatz, 2018).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hapus bagian kurva yang bersilangan, periksa nilai (<em>f, g</em>) tepat di sekitar titik silang, lalu tarik ulang lintasan secara paralel mengikuti jarak antar panah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua orbit yang berdekatan di sekitar simpul stabil mendekat beriringan tanpa pernah menempel sebelum limit <em>t &rarr; &infin;</em>. Latihan: perbaiki sketsa contoh yang memuat satu silangan dan dua belokan tajam.</p>
  <h4>Batas Cakupan</h4>
  <p>Sistem tak-halus (<em>piecewise smooth</em>) yang membolehkan sudut patah tidak dibahas di buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga kualitas teknis diagram untuk seluruh latihan Bab 12 sampai Bab 18.</p>
  </details>

  <details>
  <summary><h3>E. Prosedur audit mandiri sketsa bidang fase</h3></summary>
  <p><strong>Catatan:</strong> Daftar periksa lima langkah sebelum menyerahkan jawaban diagram fase.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan rutinitas koreksi sistematis untuk menangkap seluruh kekeliruan utama dalam dua menit (Boyce &amp; DiPrima, 2017).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lima butir cek: satuan, nulklina, titik tetap, tanda kompas, dan ketunggalan</li>
    <li>Penerapan tanda centang singkat pada lembar kerja</li>
    <li>Peningkatan akurasi dari sketsa kasar ke sketsa final</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Audit mandiri terstruktur memastikan kecocokan antara persamaan aljabar asli, tabel tanda, dan gambar final tanpa celah logika (Boyce &amp; DiPrima, 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Baca ulang lima butir cek secara berurutan dari sumbu &rarr; nulklina &rarr; titik tetap &rarr; panah daerah &rarr; lintasan solusi sebelum menyimpulkan jawaban.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: seorang pelajar menemukan bahwa titik (1, 1) tidak menolkan <em>g(x, y)</em> saat menjalankan cek butir tiga, lalu segera mengoreksi aljabar nulklina. Latihan: audit sebuah sketsa contoh dengan menemukan minimal tiga cacat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan bukti formal stabilitas pada mata kuliah Persamaan Diferensial.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 dan mempersiapkan serangkaian latihan terarah di Bab 12 dan Bab 13.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Latihan isoklin</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan kumpulan latihan bertingkat untuk memantapkan keterampilan menggambar garis isoklin dan nulklina dari sistem linear hingga non-linear sederhana (Herman, 2024).</p>

  <details>
  <summary><h3>A. Latihan dua garis nulklina linear</h3></summary>
  <p><strong>Catatan:</strong> Soal dasar dengan satu pasang garis lurus berpotongan di satu titik tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan sketsa dua nulklina linear lengkap dengan panah segmen secara mandiri (Herman, 2024).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyusunan persamaan garis dari <em>f = 0</em> dan <em>g = 0</em></li>
    <li>Penentuan koordinat potong tunggal</li>
    <li>Pengisian panah tegak dan mendatar pada empat segmen</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sistem linear <em>dx/dt = a x + b y + c<sub>1</sub></em>, <em>dy/dt = d x + e y + c<sub>2</sub></em> menghasilkan dua nulklina berbentuk garis lurus yang berpotongan jika <em>ae &minus; bd &ne; 0</em> (Herman, 2024).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan dua titik potong sumbu untuk tiap garis, gambar keduanya, temukan perpotongan aljabar, lalu uji satu titik per segmen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk <em>dx/dt = x + y &minus; 3</em> dan <em>dy/dt = 2x &minus; y</em>, perpotongannya di (1, 2). Latihan: buat peta nulklina lengkap beserta arah panah segmen untuk <em>dx/dt = 2x &minus; y &minus; 2</em> dan <em>dy/dt = x + y &minus; 4</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Sistem linear degenerasi berdeterminan nol cukup diidentifikasi sebagai kasus khusus.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih penerapan langsung Bab 3 dan Bab 8 pada level dasar.</p>
  </details>

  <details>
  <summary><h3>B. Latihan tiga garis dan cabang faktor</h3></summary>
  <p><strong>Catatan:</strong> Soal menengah saat salah satu nulklina terpecah menjadi dua garis hasil pemfaktoran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggambar seluruh cabang nulklina terfaktor serta membagi daerah monoton secara lengkap (Strogatz, 2018).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemfaktoran bentuk kuadratik seperti <em>x(a &minus; bx &minus; cy) = 0</em></li>
    <li>Identifikasi tiga garis atau lebih pada kuadran pertama</li>
    <li>Pencegahan cabang nol yang terlewat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika <em>f(x, y) = p(x, y) &middot; q(x, y)</em>, maka <em>x</em>-nulklina merupakan gabungan himpunan nol <em>p = 0</em> dan <em>q = 0</em> (Strogatz, 2018).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Faktorkan ruas kanan selengkap mungkin, gambar tiap faktor dengan gaya garis seragam milik nulklina yang sama, lalu nomori seluruh sel daerah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <em>dx/dt = x(4 &minus; x &minus; y)</em> memberi dua garis <em>x = 0</em> dan <em>x + y = 4</em>. Latihan: gambar gabungan ketiga garis bila <em>dy/dt = y(2 &minus; y)</em> dan tandai semua daerah di kuadran I.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemfaktoran polinomial berderajat di atas dua berada di luar lingkup latihan manual ini.</p>
  <h4>Keterkaitan</h4>
  <p>Mengasah ketelitian sebelum menghadapi kurva melengkung di Subbab C.</p>
  </details>

  <details>
  <summary><h3>C. Latihan isoklin miring dan kurva parabola</h3></summary>
  <p><strong>Catatan:</strong> Soal campuran yang melibatkan isoklin bergradien <em>c = 1</em>, <em>c = &minus;1</em>, serta nulklina parabolik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggambar kurva nulklina non-linear dan menambahkan isoklin pemandu kemiringan (Boyce &amp; DiPrima, 2017).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Plot kurva kuadratik <em>y = x<sup>2</sup></em> atau <em>y = 4 &minus; x<sup>2</sup></em></li>
    <li>Penambahan isoklin <em>dy/dx = &plusmn;1</em> di sekitar titik potong</li>
    <li>Pengamatan kelengkungan lintasan saat melintasi parabola</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Isoklin kemiringan <em>c</em> diperoleh dari <em>g(x, y) = c f(x, y)</em> dan kerap membantu memandu arah lintasan di daerah yang luas (Boyce &amp; DiPrima, 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tabel lima nilai <em>x</em> untuk memplot parabola secara akurat, tambahkan nulklina pasangannya, lalu bubuhkan segmen panah bergradien 1 dan &minus;1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada <em>dx/dt = y &minus; x<sup>2</sup></em>, <em>dy/dt = 1 &minus; x</em>, <em>x</em>-nulklina adalah parabola <em>y = x<sup>2</sup></em> dan <em>y</em>-nulklina adalah garis tegak <em>x = 1</em>. Latihan: tentukan persamaan isoklin <em>c = 1</em> dan gambar di sekitar (1, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Kurva eliptik atau transenden rumit tidak dimasukkan pada latihan manual.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas kelincahan menggambar dari garis lurus menuju kurva lengkung Bab 17.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan terperinci dan koreksi kunci jawaban</h3></summary>
  <p><strong>Catatan:</strong> Langkah verifikasi silang untuk memastikan setiap hasil latihan Bab 12 tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan jawaban sendiri terhadap alur penyelesaian baku dan mengenali letak kesalahan hitung (Blanchard, Devaney &amp; Hall, 2002).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengecekan ulang titik potong sumbu dan perpotongan antar kurva</li>
    <li>Validasi tanda <em>f</em> dan <em>g</em> pada satu titik di luar garis</li>
    <li>Refleksi jenis kesalahan yang paling sering terulang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembahasan lengkap selalu memverifikasi koordinat perpotongan dengan substitusi kembali ke kedua persamaan asli sebelum menarik kesimpulan arah (Blanchard, Devaney &amp; Hall, 2002).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cocokkan tiga elemen kunci jawaban: persamaan tiap cabang, koordinat titik tetap, dan arah panah pada minimal dua daerah berbeda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada soal Subbab C di titik (1, 1), kedua laju tepat nol; di (0, 1), <em>dx/dt = 1 &gt; 0</em> dan <em>dy/dt = 1 &gt; 0</em> (kanan-atas). Latihan: lakukan pengecekan serupa pada soal Subbab A di titik (3, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Variasi gambar manual tetap sah selama orientasi panah dan urutan daerah benar.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi tolok ukur kesiapan sebelum melangkah ke latihan titik tetap di Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mencocokkan bentuk akhir tanpa memeriksa kembali titik potong aljabar.</p>
  </details>

  <details>
  <summary><h3>E. Catatan ringkas pola isoklin yang sering muncul</h3></summary>
  <p><strong>Catatan:</strong> Daftar pustaka mini bentuk nulklina standar agar pembaca cepat mengenali pola.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum arsip pribadi pasangan persamaan dan bentuk geometris nulklina (Strogatz, 2018).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola garis silang linear</li>
    <li>Pola parabola dan garis tegak</li>
    <li>Pola kurva hiperbola dari suku <em>xy = k</em></li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mengenali bentuk dasar irisan kerucut (garis, parabola, hiperbola) mempercepat penyusunan peta isoklin tanpa menghitung tabel panjang (Strogatz, 2018).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat tiap bentuk persamaan dan pasangan nulklina yang telah diselesaikan dalam satu halaman ringkasan berkolom tiga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: persamaan <em>dx/dt = xy &minus; 4</em> menghasilkan <em>x</em>-nulklina hiperbola <em>y = 4/x</em> dengan asimtot di kedua sumbu. Latihan: tambahkan dua bentuk baru dari buku catatan latihan sendiri.</p>
  <h4>Batas Cakupan</h4>
  <p>Klasifikasi geometri aljabar lanjutan di luar kebutuhan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 dan mengantar pembaca ke latihan pencarian titik tetap di Bab 13.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan titik tetap</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyediakan latihan terarah menemukan, menyaring, memverifikasi, dan mengklasifikasikan titik tetap dari berbagai sistem planar (Boyce &amp; DiPrima, 2017).</p>

  <details>
  <summary><h3>A. Soal satu titik tetap linear</h3></summary>
  <p><strong>Catatan:</strong> Latihan cepat menemukan dan menguji satu kesetimbangan unik pada sistem linear non-homogen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan sistem dua persamaan linear dan menentukan jenis titik tetapnya secara gambar (Boyce &amp; DiPrima, 2017).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Eliminasi atau substitusi untuk mencari (<em>x*, y*</em>)</li>
    <li>Pergeseran pengamatan ke sekitar titik tetap bukan di asal</li>
    <li>Klasifikasi pola panah di empat kuadran lokal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sistem <em>dx/dt = f(x, y)</em>, <em>dy/dt = g(x, y)</em> yang menggeser titik asal ke (<em>x*, y*</em>), uji tanda dilakukan pada titik <em>(x* &plusmn; h, y* &plusmn; h)</em> (Boyce &amp; DiPrima, 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan sistem aljabar, verifikasi residu nol, lalu ambil empat titik uji berjarak <em>h = 0,5</em> di sekeliling (<em>x*, y*</em>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sistem <em>dx/dt = &minus;x + 2</em>, <em>dy/dt = &minus;3y + 6</em> memiliki titik tetap (2, 2); di (2,5; 2,5) didapat (&minus;0,5; &minus;1,5) menuju dalam (simpul stabil). Latihan: temukan dan klasifikasikan titik tetap <em>dx/dt = x &minus; 1</em>, <em>dy/dt = &minus;2y + 4</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memakai perhitungan determinan atau jejak matriks penuh sebagai syarat wajib.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan prosedur Bab 4 dan Bab 5 pada satu kesetimbangan tunggal.</p>
  </details>

  <details>
  <summary><h3>B. Soal dua titik tetap kuadratik</h3></summary>
  <p><strong>Catatan:</strong> Latihan menemukan sepasang titik tetap hasil irisan garis lurus dengan parabola atau suku kuadrat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menemukan seluruh akar riil dua titik tetap tanpa kehilangan akar negatif atau nol (Herman, 2024).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Eliminasi salah satu peubah untuk membentuk persamaan kuadrat</li>
    <li>Uji diskriminan untuk memastikan jumlah akar riil</li>
    <li>Evaluasi jenis tiap titik tetap secara terpisah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila substitusi menghasilkan persamaan kuadrat <em>ax<sup>2</sup> + bx + c = 0</em>, jumlah titik tetap riil mengikuti tanda diskriminan <em>&Delta; = b<sup>2</sup> &minus; 4ac</em> (Herman, 2024).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi peubah yang paling sederhana, faktorkan atau pakai rumus kuadrat, lalu hitung pasangan nilai koordinat kedua untuk tiap akar riil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sistem <em>dx/dt = y &minus; x<sup>2</sup></em>, <em>dy/dt = 4 &minus; y</em> memberi <em>x<sup>2</sup> = 4</em> sehingga dua titik tetap: (2, 4) dan (&minus;2, 4). Latihan: tentukan seluruh titik tetap dari <em>dx/dt = y &minus; x<sup>2</sup> + 1</em>, <em>dy/dt = 2x &minus; y</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Akar kompleks tidak digambarkan pada bidang fase riil dua dimensi.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih ketelitian aljabar untuk sistem berbilang kesetimbangan di Bab 18.</p>
  </details>

  <details>
  <summary><h3>C. Soal campuran empat titik tetap interaksi</h3></summary>
  <p><strong>Catatan:</strong> Latihan memetakan seluruh kombinasi cabang nulklina model populasi dan persaingan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi titik asal, dua titik sumbu, dan satu titik interior tanpa terlewat (Strogatz, 2018).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyusunan daftar pasangan cabang secara matriks 2 &times; 2</li>
    <li>Penyaringan titik interior di kuadran pertama</li>
    <li>Perbandingan peran tiap titik tetap dalam dinamika</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sistem persaingan standar <em>dx/dt = x(a<sub>1</sub> &minus; b<sub>1</sub>x &minus; c<sub>1</sub>y)</em>, <em>dy/dt = y(a<sub>2</sub> &minus; b<sub>2</sub>x &minus; c<sub>2</sub>y)</em> memiliki maksimum empat titik tetap terisolasi (Strogatz, 2018).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat tabel empat kombinasi cabang: (<em>x = 0, y = 0</em>), (<em>x = 0</em>, cabang 2), (cabang 1, <em>y = 0</em>), dan (cabang 1, cabang 2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk <em>dx/dt = x(4 &minus; x &minus; y)</em>, <em>dy/dt = y(3 &minus; x &minus; y)</em>, cabang interior sejajar dan tidak berpotongan sehingga hanya ada tiga titik tetap: (0, 0), (4, 0), dan (0, 3). Latihan: cari semua titik tetap untuk <em>dx/dt = x(3 &minus; x &minus; 2y)</em>, <em>dy/dt = y(4 &minus; 2x &minus; y)</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus koeksistensi stabil vs eksklusi kompetitif mendalam dirujuk ke Buku 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi latihan jembatan sebelum studi kasus model budidaya Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa kemungkinan dua cabang garis interior sejajar sehingga tidak ada titik tetap keempat.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan langkah substitusi dan residu nol</h3></summary>
  <p><strong>Catatan:</strong> Audit aljabar kunci jawaban seluruh latihan titik tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa kelengkapan dan ketepatan setiap akar menggunakan uji substitusi langsung (Blanchard, Devaney &amp; Hall, 2002).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencocokan kedua ruas kanan terhadap nol</li>
    <li>Deteksi akar asing atau salah tanda kuadrat</li>
    <li>Verifikasi bahwa semua akar fisik tercatat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Substitusi langsung (<em>x*, y*</em>) ke persamaan awal adalah bukti paling andal bahwa tidak ada galat pemfaktoran maupun perpindahan ruas (Blanchard, Devaney &amp; Hall, 2002).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk setiap titik yang diperoleh, hitung <em>f(x*, y*)</em> dan <em>g(x*, y*)</em> terpisah serta tuliskan nilainya secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji (2, 4) pada Subbab B memberi <em>f = 4 &minus; 2<sup>2</sup> = 0</em> dan <em>g = 4 &minus; 4 = 0</em>. Latihan: periksa residu seluruh titik tetap yang kamu peroleh di Subbab C.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis sensitivitas numerik matriks kondisi tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin keandalan hasil sebelum membaca arah lokal di Subbab E.</p>
  </details>

  <details>
  <summary><h3>E. Latihan membaca pola gambar di sekitar tiap titik</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan hasil koordinat dengan arah panah tetangga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menaksir apakah tiap titik tetap yang ditemukan tergolong simpul, pelana, pusaran, atau pusat (Strogatz, 2018).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penempatan lingkaran kecil uji sekitar tiap titik tetap</li>
    <li>Pemeriksaan kuadran arah masuk dan keluar</li>
    <li>Catatan pembeda antara dua titik tetap dalam satu gambar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Di satu potret fase yang sama, berbagai jenis titik tetap dapat berdampingan, misalnya asal sebagai simpul tak stabil dan titik interior sebagai pelana (Strogatz, 2018).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Fokuskan pengamatan hanya dalam kotak kecil di sekitar satu titik pada satu waktu agar tidak terganggu arus dari titik tetap lain.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada Subbab B, titik (2, 4) mempunyai arus berbeda dari (&minus;2, 4); uji titik (2,5; 4) dan (1,5; 4) untuk membedakannya. Latihan: buat sketsa arah panah lokal di sekitar keempat titik tetap dari Subbab C.</p>
  <h4>Batas Cakupan</h4>
  <p>Linearisasi formal dengan matriks Jacobian dipelajari pada Persamaan Diferensial.</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam keterampilan visualisasi Bab 5 untuk aplikasi di Bab 15.</p>
  </details>

  <details>
  <summary><h3>F. Daftar periksa kelengkapan analisis titik tetap</h3></summary>
  <p><strong>Catatan:</strong> Format ringkasan satu halaman yang menyatukan seluruh hasil Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun inventaris final titik tetap secara sistematis sebelum beralih ke soal cerita (Boyce &amp; DiPrima, 2017).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Total titik aljabar dibanding total titik fisik</li>
    <li>Status residu nol dan jenis kualitatif</li>
    <li>Implikasi awal terhadap perilaku jangka panjang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ringkasan analitis yang utuh mencegah kehilangan skenario kesetimbangan ketika menerjemahkan model kembali ke kasus nyata (Boyce &amp; DiPrima, 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat tiap titik pada satu baris lengkap: koordinat, validitas domain, bukti residu (0, 0), dan dugaan jenis gambar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: baris (0, 0) pada model persaingan dicatat valid di batas domain, residu (0, 0), simpul tak stabil. Latihan: susun daftar periksa final untuk soal Subbab C.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup penentuan parameter bifurkasi kritis.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 dan membuka soal cerita terapan dua tangki air pada Bab 14.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Soal cerita dua tangki air</h2></summary>

<p><strong>Catatan:</strong> Bab ini membimbing penerapan bidang fase, nulklina, dan garis kesetimbangan pada model pencampuran zat terlarut di dua tangki saling terhubung (Boyce &amp; DiPrima, 2017).</p>

  <details>
  <summary><h3>A. Membaca data dan menyusun neraca massa</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan volume, debit aliran, dan konsentrasi ke sistem dua persamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan sistem laju massa garam pada dua tangki terhubung tertutup (Boyce &amp; DiPrima, 2017).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi volume tetap <em>V<sub>1</sub>, V<sub>2</sub></em> dan debit resirkulasi <em>r</em></li>
    <li>Laju masuk dikurangi laju keluar pada tiap tangki</li>
    <li>Kesamaan satuan kg/menit pada semua suku</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila dua tangki bervolume <em>V<sub>1</sub></em> dan <em>V<sub>2</sub></em> bertukar larutan pada debit sama <em>r</em>, maka <em>dx/dt = &minus;(r/V<sub>1</sub>)x + (r/V<sub>2</sub>)y</em> dan <em>dy/dt = (r/V<sub>1</sub>)x &minus; (r/V<sub>2</sub>)y</em> (Boyce &amp; DiPrima, 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gambar kotak dua tangki, beri panah aliran beserta konsentrasi <em>x/V<sub>1</sub></em> dan <em>y/V<sub>2</sub></em>, lalu tulis selisih masuk minus keluar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan <em>V<sub>1</sub> = 50</em> L, <em>V<sub>2</sub> = 100</em> L, <em>r = 5</em> L/menit, didapat <em>dx/dt = &minus;0,1x + 0,05y</em>, <em>dy/dt = 0,1x &minus; 0,05y</em>. Latihan: susun persamaan jika <em>V<sub>1</sub> = 40</em> L, <em>V<sub>2</sub> = 80</em> L, <em>r = 4</em> L/menit.</p>
  <h4>Batas Cakupan</h4>
  <p>Volume tangki diasumsikan tetap dengan pencampuran sempurna seketika.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan disiplin satuan Bab 9 dan Bab 11 pada masalah rekayasa klasik.</p>
  </details>

  <details>
  <summary><h3>B. Menggambar medan arah dan garis kesetimbangan</h3></summary>
  <p><strong>Catatan:</strong> Menemukan himpunan titik setimbang dan arah aliran menuju garis konservasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun peta nulklina berimpit dan medan arah untuk model dua tangki (Blanchard, Devaney &amp; Hall, 2002).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kedua nulklina berimpit pada <em>y = (V<sub>2</sub>/V<sub>1</sub>)x</em></li>
    <li>Arti fisik kesamaan konsentrasi <em>x/V<sub>1</sub> = y/V<sub>2</sub></em></li>
    <li>Arah panah bergradien &minus;1 menuju garis kesetimbangan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena <em>dx/dt + dy/dt = 0</em>, setiap lintasan bergerak sepanjang garis lurus <em>x + y = C</em> dengan kemiringan <em>dy/dx = &minus;1</em> (Blanchard, Devaney &amp; Hall, 2002).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gambar garis <em>y = 2x</em> di kuadran I, evaluasi titik di bawah dan di atas garis, lalu lukis panah bergradien &minus;1 menuju garis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di (30, 0), didapat <em>dx/dt = &minus;3</em> dan <em>dy/dt = +3</em> kg/menit sehingga lintasan bergerak menuju (10, 20). Latihan: evaluasi laju di titik (0, 30).</p>
  <h4>Batas Cakupan</h4>
  <p>Tangki terbuka dengan aliran masuk air tawar menurunkan massa total menuju nol.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan konsep garis kesetimbangan Bab 4 Subbab C secara nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari satu titik potong unik padahal kedua persamaan saling bergantung.</p>
  </details>

  <details>
  <summary><h3>C. Menafsirkan keadaan akhir dan laju peluruhan</h3></summary>
  <p><strong>Catatan:</strong> Membaca perubahan konsentrasi kedua tangki dari kondisi awal hingga mantap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung pembagian massa akhir antar tangki secara proporsional volume (Boyce &amp; DiPrima, 2017).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan kekekalan massa <em>x + y = C</em></li>
    <li>Konsentrasi akhir seragam <em>C / (V<sub>1</sub> + V<sub>2</sub>)</em></li>
    <li>Perubahan besar laju saat mendekati kesetimbangan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada kesetimbangan tertutup, massa terbagi: <em>x* = C &middot; V<sub>1</sub>/(V<sub>1</sub> + V<sub>2</sub>)</em> dan <em>y* = C &middot; V<sub>2</sub>/(V<sub>1</sub> + V<sub>2</sub>)</em> (Boyce &amp; DiPrima, 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlahkan massa awal untuk memperoleh <em>C</em>, bagi proporsional terhadap volume, lalu amati penurunan besar laju |<em>dx/dt</em>|.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk <em>C = 30</em> kg, <em>V<sub>1</sub> = 50</em> L, <em>V<sub>2</sub> = 100</em> L, keadaan akhir (10, 20) kg dengan konsentrasi 0,2 kg/L. Latihan: tentukan (<em>x*, y*</em>) jika massa awal 15 kg dan 30 kg.</p>
  <h4>Batas Cakupan</h4>
  <p>Waktu pasti mencapai 95% kesetimbangan memerlukan solusi eksponensial.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan geometri bidang fase dengan interpretasi operator lapangan.</p>
  </details>

  <details>
  <summary><h3>D. Uji kekekalan dan pemeriksaan domain fisik</h3></summary>
  <p><strong>Catatan:</strong> Verifikasi massa total konstan dan tidak ada nilai negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengaudit jawaban soal dua tangki memakai persamaan kekekalan (Herman, 2024).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji jumlah <em>x(0) + y(0) = x* + y*</em></li>
    <li>Uji kesamaan konsentrasi <em>x*/V<sub>1</sub> = y*/V<sub>2</sub></em></li>
    <li>Pastikan sumbu negatif tidak terlintasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Invariant <em>I(x, y) = x + y</em> memenuhi <em>dI/dt = dx/dt + dy/dt = 0</em>, sehingga konstan di sepanjang lintasan (Herman, 2024).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlahkan kedua persamaan diferensial untuk membuktikan <em>dI/dt = 0</em>, lalu cek titik akhir terhadap dua syarat kekekalan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada (10, 20), <em>10 + 20 = 30</em> kg dan <em>10/50 = 20/100 = 0,2</em> kg/L. Latihan: deteksi kesalahan klaim akhir (15, 15) untuk volume 50 L dan 100 L.</p>
  <h4>Batas Cakupan</h4>
  <p>Kebocoran atau reaksi pengendapan melanggar kekekalan massa garam.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat prosedur audit kewajaran Bab 10 Subbab F.</p>
  </details>

  <details>
  <summary><h3>E. Variasi tangki dengan saluran buang</h3></summary>
  <p><strong>Catatan:</strong> Perbandingan cepat saat tangki kedua diberi aliran pembuangan keluar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan medan arah tangki tertutup dari tangki terbuka bocor (Strogatz, 2018).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penambahan suku <em>&minus;(r<sub>out</sub>/V<sub>2</sub>)y</em> pada tangki 2</li>
    <li>Runtuhnya garis kesetimbangan menjadi titik (0, 0)</li>
    <li>Pergeseran lintasan meninggalkan <em>x + y = C</em></li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Adanya debit keluar bersih tanpa pasokan zat terlarut baru meruntuhkan garis kesetimbangan menjadi titik tetap tunggal (0, 0) (Strogatz, 2018).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gambar ulang kedua nulklina dengan suku buang baru, lalu periksa bahwa keduanya hanya berpotongan di asal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tambahan buang <em>&minus;0,05y</em> mengubah <em>dy/dt = 0,1x &minus; 0,1y</em> sehingga <em>y</em>-nulklina menjadi <em>y = x</em> dan titik tetap tunggal (0, 0). Latihan: gambar arah panah baru di kuadran I.</p>
  <h4>Batas Cakupan</h4>
  <p>Optimasi pengendalian katup otomatis berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 dan membuka evaluasi kestabilan komparatif di Bab 15.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Menaksir kestabilan</h2></summary>

<p><strong>Catatan:</strong> Bab ini memadukan tanda visual, nulklina, dan uji sederhana untuk menilai ketahanan kesetimbangan terhadap gangguan kecil (Strogatz, 2018).</p>

  <details>
  <summary><h3>A. Membandingkan model stabil dan tak stabil secara visual</h3></summary>
  <p><strong>Catatan:</strong> Pengamatan langsung respons sistem terhadap pergeseran kecil kondisi awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan kesetimbangan stabil asimtotik, netral, dan tak stabil (Strogatz, 2018).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji gangguan kecil di sekeliling titik tetap</li>
    <li>Perbedaan orbit tetap dekat vs kembali ke titik</li>
    <li>Pembanding bandul teredam dibanding ideal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik tetap stabil Lyapunov jika lintasan dekat tetap berada dekat; stabil asimtotik jika kembali menuju titik itu saat <em>t &rarr; &infin;</em> (Strogatz, 2018).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bayangkan lingkaran tipis berjari-jari <em>&delta;</em> di sekitar titik tetap; periksa apakah arus di dalamnya tinggal, masuk, atau keluar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <em>dx/dt = &minus;2x, dy/dt = &minus;y</em> stabil asimtotik; <em>dx/dt = y, dy/dt = &minus;x</em> netral; <em>dx/dt = x, dy/dt = &minus;2y</em> tak stabil. Latihan: kelompokkan ketiganya lewat panah lingkaran uji.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti formal epsilon-delta stabilitas Lyapunov dipelajari di Persamaan Diferensial.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan pola Bab 5 dengan konteks kepekaan gangguan Bab 7.</p>
  </details>

  <details>
  <summary><h3>B. Pengaruh perubahan kecil parameter terhadap kestabilan</h3></summary>
  <p><strong>Catatan:</strong> Pengenalan intuitif efek menggeser satu koefisien pada arah panah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi kepekaan kestabilan saat konstanta redaman berubah tanda (Blanchard, Devaney &amp; Hall, 2002).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Transisi redaman negatif, nol, dan positif</li>
    <li>Pergeseran posisi nulklina akibat parameter</li>
    <li>Konsep ambang batas atau bifurkasi secara gambar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perubahan kualitatif jumlah atau kestabilan titik tetap akibat variasi parameter disebut bifurkasi (Blanchard, Devaney &amp; Hall, 2002).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan dua sketsa nulklina berdampingan pada dua nilai parameter berbeda, lalu catat perubahan titik potong dan arah panah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada <em>dx/dt = &mu;x + y, dy/dt = &minus;x + &mu;y</em>, <em>&mu; &lt; 0</em> pusaran stabil, <em>&mu; = 0</em> pusat, dan <em>&mu; &gt; 0</em> pusaran tak stabil. Latihan: hitung tanda <em>xf + yg</em> untuk ketiga kasus.</p>
  <h4>Batas Cakupan</h4>
  <p>Klasifikasi lengkap bifurkasi pelana-simpul dan Hopf berada di cabang lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi kewaspadaan saat menerapkan model pada kebijakan di Bab 16.</p>
  </details>

  <details>
  <summary><h3>C. Uji kewajaran antara sketsa dan intuisi fisik</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi kontradiksi antara kestabilan matematika dan sifat fisik masalah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa apakah kesimpulan stabilitas masuk akal bagi fenomena nyata (Boyce &amp; DiPrima, 2017).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sistem pasif berenergi gesek wajib meluruh</li>
    <li>Tanda bahaya bila model tertutup tumbuh tanpa batas</li>
    <li>Arah gaya pemulih terhadap simpangan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model fisik terisolasi dengan disipasi tidak mungkin menghasilkan pusaran tak stabil tanpa sumber energi eksternal (Boyce &amp; DiPrima, 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah wajar peubah terus membesar tanpa masukan energi baru; bila tidak, audit kembali tanda koefisien redaman.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila model pegas teredam menghasilkan <em>xf + yg &gt; 0</em>, pasti ada salah tanda pada koefisien <em>&minus;(b/m)v</em>. Latihan: koreksi tanda <em>dv/dt = &minus;5x + 2v</em> agar menggambarkan gesekan pasif.</p>
  <h4>Batas Cakupan</h4>
  <p>Sistem aktif seperti penguat elektronik dapat mengambil energi dari catu daya.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih nalar rekayasa sebelum mengambil keputusan di Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima hasil pusaran tak stabil pada pendinginan pasif tanpa mengecek tanda koefisien.</p>
  </details>

  <details>
  <summary><h3>D. Merangkum tingkat keyakinan penilaian stabilitas</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kesimpulan visual pasti dari kasus batas yang butuh Jacobian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melaporkan hasil kestabilan secara jujur beserta batas kepastiannya (Herman, 2024).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Label stabil kuat, tak stabil kuat, atau kasus batas</li>
    <li>Kapan gambar tangan saja tidak memadai</li>
    <li>Rekomendasi verifikasi lanjutan yang tepat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada kasus batas seperti pusat atau pusaran beredaman sangat lemah, metode gambar wajib didampingi uji tanda radial atau linearisasi (Herman, 2024).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan catatan di bawah tiap kesimpulan kestabilan apakah sudah teruji oleh <em>xf + yg</em> atau baru dugaan visual awal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pusat ideal <em>dx/dt = y, dy/dt = &minus;x</em> sensitif terhadap gangguan karena redaman sekecil apa pun mengubahnya menjadi spiral. Latihan: beri label kepastian untuk tiga model contoh.</p>
  <h4>Batas Cakupan</h4>
  <p>Metode nilai eigen matriks 2 &times; 2 dirujuk ke cabang Persamaan Diferensial.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan kejujuran epistemik sesuai standar analisis matematis.</p>
  </details>

  <details>
  <summary><h3>E. Latihan diagnosis kestabilan lintas skenario</h3></summary>
  <p><strong>Catatan:</strong> Pengujian terpadu menafsirkan kestabilan tiga sistem dari peta nulklina.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan kestabilan tiap titik tetap dan dampak gangguan kecilnya (Strogatz, 2018).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga kasus: simpul, pelana, dan osilasi teredam</li>
    <li>Simpulan singkat dampak pergeseran 5%</li>
    <li>Perbandingan ketahanan antar sistem</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Diagnosis kestabilan lengkap menghubungkan pola panah lokal, daerah tarikan, dan respons terhadap pergeseran awal tipis (Strogatz, 2018).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi tiap skenario dengan lokasi titik tetap, arah panah sekitar, dan apakah sistem pulih dari gangguan 5%.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pegas teredam yang disimpangkan 5% kembali menuju (0, 0) secara spiral sehingga pulih stabil. Latihan: tulis diagnosis serupa bagi sistem persaingan Bab 7 di sekitar (1, 1) dan (3, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup simulasi stokastik terhadap gangguan acak kontinu.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15 dan menjadi jembatan menuju keputusan berbasis bidang fase di Bab 16.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Bidang fase dan keputusan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerjemahkan batas daerah tarikan dan puncak transien menjadi pedoman pengambilan keputusan yang terukur di lapangan (Blanchard, Devaney &amp; Hall, 2002).</p>

  <details>
  <summary><h3>A. Memilih titik operasi aman di dalam daerah tarikan</h3></summary>
  <p><strong>Catatan:</strong> Menentukan jarak pengaman dari garis pemisah separatris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai apakah suatu target operasi memiliki ruang aman memadai terhadap gangguan (Blanchard, Devaney &amp; Hall, 2002).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan kondisi awal jauh dari separatris</li>
    <li>Estimasi jarak minimum ke batas daerah tarikan</li>
    <li>Perbedaan target efisien dan target tahan gangguan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik operasi tangguh berada di interior daerah tarikan yang diinginkan dengan margin jarak <em>d(p<sub>0</sub>, S) &ge; d<sub>min</sub></em> terhadap separatris <em>S</em> (Blanchard, Devaney &amp; Hall, 2002).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Plot posisi saat ini pada peta daerah tarikan Bab 7, ukur jarak terdekat ke batas pelana, lalu pertimbangkan apakah fluktuasi data mampu mendorongnya menyeberang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada sistem persaingan dengan separatris dekat <em>y = x</em>, kondisi (2,0; 0,5) jauh lebih aman untuk mempertahankan spesies <em>x</em> dibanding (1,2; 1,0). Latihan: bandingkan margin aman titik (2,5; 0,8) dan (1,1; 0,9).</p>
  <h4>Batas Cakupan</h4>
  <p>Pengukuran margin stokastik berbasis variansi berada di cabang Probabilitas dan Statistika.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan peta daerah tarikan Bab 7 ke keputusan praktis.</p>
  </details>

  <details>
  <summary><h3>B. Mengendalikan risiko puncak transien</h3></summary>
  <p><strong>Catatan:</strong> Memastikan lintasan tidak melampaui ambang kerusakan sebelum stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji apakah jalur menuju titik tetap stabil melewati zona terlarang kapasitas (Boyce &amp; DiPrima, 2017).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggambaran garis batas kapasitas maksimum <em>x<sub>maks</sub></em> dan <em>y<sub>maks</sub></em></li>
    <li>Identifikasi lintasan yang menembus zona merah sebelum berbelok</li>
    <li>Pemilihan jalur awal alternatif yang tetap di zona aman</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Meskipun limit akhir berada di zona aman, suatu lintasan tetap tidak layak bila <em>sup<sub>t&ge;0</sub> y(t) &gt; y<sub>maks</sub></em> pada fase transien (Boyce &amp; DiPrima, 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan garis lurus batas kapasitas pada bidang fase, lacak arah gerak dari kondisi awal melewati nulklina, dan cek potensi pelampauan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada reaksi seri Bab 9 Subbab B, meski <em>y(&infin;) = 0</em>, jika kapasitas bejana untuk zat antara hanya 4 unit dan lintasan memuncak di 5 unit, operasi harus diubah. Latihan: usulkan batas kondisi awal aman <em>x(0)</em> agar puncak tetap terkendali.</p>
  <h4>Batas Cakupan</h4>
  <p>Kontrol optimal dengan kendala keadaan dipelajari pada mata kuliah Teori Kontrol.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung pembacaan puncak transien Bab 10 Subbab D dengan batas rekayasa.</p>
  </details>

  <details>
  <summary><h3>C. Menilai intervensi pemulihan menuju wilayah baik</h3></summary>
  <p><strong>Catatan:</strong> Merancang perubahan keadaan awal minimum agar sistem berpindah daerah tarikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan arah dan besar intervensi yang cukup untuk menggeser titik melintasi separatris (Strogatz, 2018).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggeseran horizontal (tambah <em>x</em>) vs vertikal (kurangi <em>y</em>)</li>
    <li>Pencegahan intervensi terlalu kecil yang kembali jatuh ke titik lama</li>
    <li>Dokumentasi biaya relatif kedua arah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Intervensi pemulihan berhasil bila titik pasca-intervensi <em>p<sub>baru</sub> = p<sub>lama</sub> + &Delta;p</em> terletak tegas di dalam daerah tarikan target (Strogatz, 2018).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dari titik awal bermasalah, tarik panah mendatar dan tegak menuju batas separatris terdekat, lalu pilih arah terpendek atau termurah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari kondisi (0,8; 1,2) pada sistem persaingan Bab 7, menambah <em>x</em> sebesar 0,6 menjadi (1,4; 1,2) dapat mendorong melintasi separatris menuju domain spesies <em>x</em>. Latihan: usulkan intervensi vertikal untuk kasus sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis finansial rinci biaya intervensi tidak dibahas pada buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan langsung konsep peka batas Bab 7 Subbab C.</p>
  </details>

  <details>
  <summary><h3>D. Komunikasi visual rekomendasi kepada pengambil keputusan</h3></summary>
  <p><strong>Catatan:</strong> Menyusun satu lembar penjelasan diagram fase tanpa jargon berlebihan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyajikan temuan bidang fase dalam bahasa yang mudah dipahami pemangku kepentingan (Herman, 2024).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur tiga bagian: situasi sekarang, arah alami, opsi intervensi</li>
    <li>Penyorotan warna sederhana: zona aman vs zona risiko</li>
    <li>Pencantuman asumsi dan batas model secara jujur</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ringkasan eksekutif diagram fase memadukan satu peta bersih berlabel satuan dengan maksimal tiga poin keputusan terukur (Herman, 2024).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hapus garis bantu yang tidak perlu, pertahankan hanya nulklina utama, batas zona aman, dan dua lintasan pembanding (tanpa intervensi vs dengan intervensi).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: laporan tangki menuliskan konsentrasi akhir 0,2 kg/L beserta syarat pencampuran tertutup tanpa kehilangan massa. Latihan: ringkas rekomendasi Bab 14 dalam tiga kalimat lugas.</p>
  <h4>Batas Cakupan</h4>
  <p>Desain grafis publikasi atau dasbor interaktif berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan penyajian laporan akhir kajian kasus Bab 18.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menyusun memo keputusan dari potret fase</h3></summary>
  <p><strong>Catatan:</strong> Praktik merumuskan pilihan tindakan berdasarkan tiga opsi titik awal berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih satu dari tiga rencana operasi berdasarkan kriteria aman transien dan tahan gangguan (Strogatz, 2018).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan tiga skenario awal pada peta yang sama</li>
    <li>Evaluasi risiko puncak dan jarak ke separatris</li>
    <li>Pemilihan skenario terbaik disertai alasan kuantitatif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan keputusan berbasis bidang fase menuntut uji tiga indikator serentak: tujuan akhir, margin separatris, dan puncak transien (Strogatz, 2018).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun matriks 3 &times; 3 (skenario vs indikator), beri skor kualitatif jujur, lalu tuliskan rekomendasi beserta satu tindakan pantauan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: skenario A stabil namun puncak transien melebihi batas; skenario B aman penuh dengan margin 0,8 unit sehingga dipilih. Latihan: evaluasi tiga kondisi awal berbeda pada sistem Subbab A.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengambilan keputusan multikriteria formal dibahas pada rumpun Analisis Keputusan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kemampuan analisis grafis dengan keputusan nyata.</p>
  </details>

  <details>
  <summary><h3>F. Catatan keterbatasan model deterministik dalam keputusan</h3></summary>
  <p><strong>Catatan:</strong> Pengingat bahwa model bidang fase bebas gangguan acak tidak menjamin kepastian mutlak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi asumsi utama yang perlu dipantau saat menerapkan rekomendasi model planar (Boyce &amp; DiPrima, 2017).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengaruh ketidakpastian parameter dan cuaca atau pasar</li>
    <li>Perlunya pemantauan ulang berkala</li>
    <li>Kapan harus beralih ke model stokastik atau berdimensi lebih tinggi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap rekomendasi dari model deterministik planar wajib disertai catatan sensitivitas parameter dan batas validitas data kalibrasi (Boyce &amp; DiPrima, 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan minimal dua faktor luar yang diabaikan model dan sebutkan bagaimana faktor itu dapat menggeser posisi nulklina.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: penguapan air pada tangki terbuka mengubah volume <em>V</em> sehingga persamaan dua tangki tertutup perlu dikoreksi. Latihan: sebutkan dua gangguan nyata pada model persaingan spesies.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemodelan stokastik dan deret waktu dibahas di cabang Statistika dan Probabilitas.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 dan membuka sintesis penuh medan serta isoklin di Bab 17.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Gabungan medan dan isoklin</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengintegrasikan medan arah kisi, nulklina, isoklin miring, dan tabel tanda menjadi satu alur kerja analisis planar lengkap (Herman, 2024).</p>

  <details>
  <summary><h3>A. Membaca soal dan merencanakan lapisan gambar</h3></summary>
  <p><strong>Catatan:</strong> Menentukan elemen minimum yang perlu digambar agar potret fase utuh dan bersih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang urutan pelapisan kisi, nulklina, dan isoklin dari soal utuh (Herman, 2024).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi sifat otonom, domain fisik, dan satuan</li>
    <li>Pemilihan rentang jendela agar semua titik tetap tampak</li>
    <li>Penentuan isoklin tambahan di daerah paling kosong</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Alur kerja terpadu dimulai dari lapisan geometri tetap (nulklina dan titik tetap), diikuti lapisan penuntun (isoklin dan panah kisi), lalu lapisan solusi (lintasan contoh) (Herman, 2024).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum menggambar, tulis satu paragraf rencana: persamaan, domain sumbu, daftar nulklina, dan dua nilai isoklin bantu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk <em>dx/dt = x(2 &minus; x &minus; y)</em>, <em>dy/dt = y(x &minus; 1)</em>, jendela [0, 3] &times; [0, 3] memuat seluruh titik tetap (0, 0), (2, 0), dan (1, 1). Latihan: rancang jendela dan lapisan gambar untuk <em>dx/dt = y &minus; x<sup>2</sup></em>, <em>dy/dt = 1 &minus; x</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Otomasi grafik memakai kode perangkat lunak berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan teknik Bab 2, Bab 3, dan Bab 8 menjadi satu protokol kerja.</p>
  </details>

  <details>
  <summary><h3>B. Menggambar lapisan nulklina, isoklin, dan kisi</h3></summary>
  <p><strong>Catatan:</strong> Eksekusi rapi menggabungkan tiga unsur bantu pada satu bidang Kartesius.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun peta gabungan tanpa tumpang tindih label atau keruwetan garis (Blanchard, Devaney &amp; Hall, 2002).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan warna/gaya garis dari tipis ke tebal</li>
    <li>Pengisian panah kisi hanya pada titik luar nulklina</li>
    <li>Penambahan panah tegak/mendatar pada semua segmen nulklina</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keakuratan sketsa gabungan meningkat tajam ketika segmen isoklin <em>c = &plusmn;1</em> ditempatkan di daerah transisi antara kedua nulklina (Blanchard, Devaney &amp; Hall, 2002).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gambar nulklina tipis putus-putus, tambahkan titik tetap berlabel jelas, isi segmen panah pada 8 sampai 12 titik kisi representatif, lalu lengkapi arah nulklina.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada sistem Subbab A, <em>x</em>-nulklina <em>x + y = 2</em> dan <em>y</em>-nulklina <em>x = 1</em> berpotongan di (1, 1); titik uji (0,5; 0,5) memberi (+, &minus;0,25) ke kanan-bawah. Latihan: tambahkan lima titik kisi tambahan pada kuadran I.</p>
  <h4>Batas Cakupan</h4>
  <p>Penggunaan lebih dari tiga kurva isoklin biasanya mengaburkan sketsa manual.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar visual lengkap untuk analisis lintasan di Subbab C.</p>
  </details>

  <details>
  <summary><h3>C. Menganalisis orbit utama dan daerah tarikan</h3></summary>
  <p><strong>Catatan:</strong> Menarik lintasan solusi representatif dari sudut dan sekitar titik tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyimpulkan struktur global potret fase dari peta gabungan medan dan isoklin (Strogatz, 2018).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penelusuran orbit dari empat daerah monoton</li>
    <li>Identifikasi arah rotasi jika arus mengelilingi titik interior</li>
    <li>Penentuan nasib akhir tiap titik awal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada sistem Subbab A di sekitar titik (1, 1), panah berputar berlawanan jarum jam karena di (1,5; 1) <em>dy/dt = 0,5 &gt; 0</em> dan di (1; 1,5) <em>dx/dt = &minus;0,5 &lt; 0</em> (Strogatz, 2018).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tarik tiga lintasan contoh dari sisi berbeda menggunakan pensil tebal sambil menjaga agar selalu menyinggung segmen panah kisi dan memotong nulklina tegak/mendatar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari (0,5; 1,5) pada sistem Subbab A, lintasan bergerak ke bawah-kanan hingga memotong garis <em>x = 1</em> secara mendatar lalu naik menuju (1, 1). Latihan: sketsa lintasan dari (2,5; 0,5) dan (0,5; 0,5).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian formal apakah spiral menutup atau menyusut memerlukan uji Jacobian/Lyapunov.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kemampuan Bab 6 (putaran) dan Bab 10 (asimtotik) dalam satu diagram.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa konsistensi tiga lapis gambar</h3></summary>
  <p><strong>Catatan:</strong> Verifikasi bahwa panah kisi, panah nulklina, dan lintasan tidak saling bertentangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menemukan dan memperbaiki setiap ketidaksinkronan arah di antara tiga lapisan gambar (Boyce &amp; DiPrima, 2017).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek kecocokan sudut lintasan di atas segmen panah kisi</li>
    <li>Cek tidak adanya silangan antar lintasan di titik biasa</li>
    <li>Cek residu nol pada semua titik tetap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketidaksinkronan satu tanda saja terlihat segera bila sebuah lintasan menembus segmen panah kisi pada sudut lancip besar atau berbelok tajam di luar nulklina (Boyce &amp; DiPrima, 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Telusuri satu lintasan pilihan dari awal sampai akhir, cocokkan dengan minimal tiga segmen panah kisi dan satu titik potong nulklina.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila lintasan melewati (1; 1,5) ke arah kanan-atas, terjadi kontradiksi karena di titik itu <em>dx/dt = &minus;0,5 &lt; 0</em> (seharusnya ke kiri-atas). Latihan: lakukan audit tiga lapis pada sketsa lengkap Subbab C.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemeriksaan galat pemotongan integrasi komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Menegakkan standar kontrol mutu Bab 11 sebelum kajian kasus puncak di Bab 18.</p>
  </details>

  <details>
  <summary><h3>E. Latihan sintesis satu halaman utuh</h3></summary>
  <p><strong>Catatan:</strong> Mengerjakan satu persoalan penuh dari persamaan hingga ringkasan tiga kalimat keputusan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghasilkan satu lembar kerja potret fase lengkap beserta kesimpulan kualitatif yang dapat dibaca mandiri (Strogatz, 2018).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelengkapan judul, sumbu bersatuan, legenda, dan tabel tanda</li>
    <li>Kejelasan koordinat seluruh titik tetap</li>
    <li>Ringkasan perilaku jangka panjang dan batas model</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lembar kerja gabungan siap pakai menyatukan seluruh tahapan Bab 1 sampai Bab 16 dalam satu artefak visual terverifikasi (Strogatz, 2018).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan satu lembar kertas berpetak: separuh kiri untuk peta gabungan, separuh kanan untuk tabel tanda, titik tetap, dan simpulan tiga kalimat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ringkasan sistem Subbab A menyatakan keberadaan simpul tak stabil di asal, pelana di (2, 0), dan penarik berosilasi di (1, 1). Latihan: susun satu halaman penuh untuk <em>dx/dt = x(3 &minus; x &minus; y)</em>, <em>dy/dt = y(x &minus; 1)</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Evaluasi numerik presisi tinggi dapat dilanjutkan menggunakan perangkat komputasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17 dan membuka kajian kasus penutup dua kolam budidaya pada Bab 18.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus dua kolam budidaya</h2></summary>

<p><strong>Catatan:</strong> Bab penutup menerapkan seluruh metode bidang fase, medan arah, nulklina, dan penilaian risiko pada kajian dua kolam budidaya terhubung (Boyce &amp; DiPrima, 2017).</p>

  <details>
  <summary><h3>A. Membaca data dan menyusun model dua kolam</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan persamaan dinamika biomassa atau nutrien antar dua kolam dengan kanal pertukaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerjemahkan parameter budidaya nyata ke sistem diferensial otonom planar (Boyce &amp; DiPrima, 2017).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Laju tumbuh logistik lokal pada kolam 1 (kapasitas 20 ton) dan kolam 2 (kapasitas 15 ton)</li>
    <li>Suku pertukaran aliran <em>0,1(x &minus; y)</em> antar kanal penghubung</li>
    <li>Verifikasi satuan ton/bulan dan domain kuadran pertama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model dua kolam budidaya ditulis sebagai <em>dx/dt = 0,4x(1 &minus; x/20) &minus; 0,1(x &minus; y)</em> dan <em>dy/dt = 0,3y(1 &minus; y/15) + 0,1(x &minus; y)</em> untuk <em>x, y &ge; 0</em> (Boyce &amp; DiPrima, 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi pertumbuhan bersih tiap kolam terlebih dulu, tambahkan perpindahan proporsional selisih kepadatan, lalu periksa tanda fisik di batas <em>x = 0</em> dan <em>y = 0</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada (<em>x, y</em>) = (10, 5) ton, diperoleh <em>dx/dt = 2,0 &minus; 0,5 = 1,5</em> ton/bulan dan <em>dy/dt = 1,0 + 0,5 = 1,5</em> ton/bulan (kemiringan +1). Latihan: hitung vektor arah pada titik (15, 15).</p>
  <h4>Batas Cakupan</h4>
  <p>Model mengasumsikan suhu air, pakan, dan panen musiman tetap selama periode analisis.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan keterampilan perumusan Bab 9 dan Bab 14 ke dalam studi kasus puncak.</p>
  </details>

  <details>
  <summary><h3>B. Menggambar medan arah dan kedua nulklina parabola</h3></summary>
  <p><strong>Catatan:</strong> Memetakan dua parabola nulklina serta segmen arah pada kisi kuadran pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun peta nulklina non-linear dan panah kisi bersih untuk domain [0, 25] &times; [0, 20] (Strogatz, 2018).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyatakan <em>x</em>-nulklina eksplisit <em>y = x &minus; 4x(1 &minus; x/20)</em></li>
    <li>Menyatakan <em>y</em>-nulklina eksplisit <em>x = y &minus; 3y(1 &minus; y/15)</em></li>
    <li>Plot lima titik kunci per kurva parabola dan evaluasi kisi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kedua nulklina model dua kolam membentuk kurva parabola miring yang berpotongan di (0, 0) dan satu titik kesetimbangan interior positif (Strogatz, 2018).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel lima nilai <em>x</em> (0, 5, 10, 15, 20) untuk <em>x</em>-nulklina dan lima nilai <em>y</em> (0, 5, 10, 15) untuk <em>y</em>-nulklina, gambar kurva halus, lalu isi 9 panah kisi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada <em>x</em>-nulklina saat <em>x = 10</em>, didapat <em>y = 10 &minus; 20 = &minus;10</em> (di luar kuadran I); saat <em>x = 20</em>, didapat <em>y = 20</em>. Latihan: hitung nilai <em>y</em> di <em>x = 15</em> pada <em>x</em>-nulklina dan cek arah vertikalnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Persamaan kuadratik tingkat tinggi untuk titik potong interior presisi dapat diselesaikan secara numerik.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan teknik Bab 12 Subbab C dan Bab 17 pada data riil budidaya.</p>
  </details>

  <details>
  <summary><h3>C. Menganalisis kesetimbangan, daerah aliran, dan tren waktu</h3></summary>
  <p><strong>Catatan:</strong> Menentukan lokasi kira-kira kesetimbangan positif dan membandingkan skenario tebar awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menafsirkan pergerakan stok kedua kolam dari tiga kondisi tebar awal berbeda (Blanchard, Devaney &amp; Hall, 2002).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi arus pada titik (15, 15), (10, 5), dan (20, 18)</li>
    <li>Pembuktian invariansi kuadran pertama (aliran selalu masuk dari sumbu)</li>
    <li>Pelacakan lintasan menuju kesetimbangan di dekat kapasitas 15 sampai 20 ton</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Di sepanjang sumbu <em>x = 0</em> dengan <em>y &gt; 0</em>, nilai <em>dx/dt = 0,1y &gt; 0</em> mengarah ke dalam kuadran I; hal serupa berlaku di <em>y = 0</em> sehingga stok positif tidak pernah menjadi negatif (Blanchard, Devaney &amp; Hall, 2002).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil tiga titik tebar awal: rendah (5, 5), timpang (18, 4), dan padat (22, 18), lalu lacak panah masing-masing menuju zona perpotongan kedua nulklina.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada (15, 15), diperoleh <em>dx/dt = 1,5</em> ton/bulan dan <em>dy/dt = 0</em> sehingga lintasan bergerak mendatar ke kanan menuju kesetimbangan dengan <em>x* &gt; 15</em>. Latihan: taksir arah dari titik awal timpang (18, 4).</p>
  <h4>Batas Cakupan</h4>
  <p>Estimasi waktu pasti menuju 95% kapasitas stabil dilakukan dengan integrasi numerik di luar buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan analisis titik tetap Bab 13 dan skenario awal Bab 10.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan strategi pengelolaan dan ambang risiko</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan rekomendasi operasional budidaya berdasarkan bacaan potret fase.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun saran batas tebar dan pertukaran kanal untuk menjaga produktivitas kedua kolam (Herman, 2024).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi dampak pembukaan atau penutupan kanal pertukaran</li>
    <li>Pencegahan kelebihan beban sesaat di kolam kecil (kapasitas 15 ton)</li>
    <li>Pencatatan asumsi cuaca dan kualitas air yang perlu dipantau</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pertukaran aliran antar dua kolam menyetarakan kepadatan tetapi dapat menaikkan beban kolam berkapasitas lebih kecil melewati kapasitas alaminya (Herman, 2024).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai kesetimbangan saat kanal ditutup (<em>x* = 20, y* = 15</em>) dengan saat kanal dibuka (<em>x* &lt; 20, y* &gt; 15</em>), lalu jelaskan keuntungan dan risiko biologisnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tanpa kanal, kolam kecil berhenti di 15 ton; dengan kanal terbuka, aliran dari kolam besar mendorong kolam kecil di atas 15 ton sehingga aerasi tambahan disarankan. Latihan: usulkan satu indikator lapangan untuk memantau asumsi model.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis keekonomian pakan, harga jual, dan risiko penyakit dibahas pada kajian bisnis perikanan.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan prinsip memo keputusan Bab 16 dalam konteks nyata.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil akhir dan jembatan ke buku berikutnya</h3></summary>
  <p><strong>Catatan:</strong> Menutup Buku 11 dengan ringkasan artefak kajian kasus dan peta jalan menuju model diskrit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendokumentasikan seluruh hasil perhitungan, diagram, asumsi, dan kaitan Buku 11 terhadap Buku 12 (Strogatz, 2018).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar kelengkapan: persamaan, dua nulklina, tabel tanda, dan memo saran</li>
    <li>Refleksi keunggulan metode gambar dibanding hanya membaca angka</li>
    <li>Jembatan konseptual menuju persamaan beda diskrit di Buku 12</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Buku 11 berfokus pada sistem dinamik kontinu planar; apabila pengamatan waktu dicatat secara bertahap diskret (<em>t = 0, 1, 2, &hellip;</em>), model beralih ke persamaan beda pada Buku 12 (Strogatz, 2018).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun satu lembar indeks kajian kasus yang menautkan gambar, tabel verifikasi, dan keterbatasan model, lalu tutup dengan catatan kesiapan beralih ke waktu diskret.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pemantauan biomassa kolam yang dicatat satu kali tiap awal bulan secara alami cocok dimodelkan ulang memakai persamaan beda orde satu. Latihan: tuliskan satu pertanyaan lanjutan yang cocok dijawab dengan Buku 12.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengenalan formal peta iterasi dan chaos diskrit dimulai pada Buku 12.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian 18 bab Buku 11 dan mengantar pembaca menuju Buku 12 (Persamaan Beda).</p>
  </details>

</details>

<h2>Daftar Pustaka</h2>
<ol>
<li>Strogatz, S. H. (2018). <em>Nonlinear Dynamics and Chaos: With Applications to Physics, Biology, Chemistry, and Engineering</em> (ed. ke-2). CRC Press. <a href="https://www.biodyn.ro/course/literatura/Nonlinear_Dynamics_and_Chaos_2018_Steven_H._Strogatz.pdf">PDF</a></li>
<li>Boyce, W. E., &amp; DiPrima, R. C. (2017). <em>Elementary Differential Equations and Boundary Value Problems</em> (ed. ke-11). Wiley. <a href="https://scienceclopedia.wordpress.com/wp-content/uploads/2019/09/william-e.-boyceelementary-differential-equations-and-boundary-value-problems-wiley-2017.pdf">PDF</a></li>
<li>Blanchard, P., Devaney, R. L., &amp; Hall, G. R. (2002). <em>Differential Equations</em> (ed. ke-2). Brooks/Cole. <a href="https://books.google.com/books/about/Differential_Equations.html?id=Gh-SFmNOQj0C">Tautan</a></li>
<li>Herman, R. (2024). <em>A First Course in Differential Equations for Scientists and Engineers</em> (Bab 6: Linear Systems) dan <em>A Second Course in Ordinary Differential Equations</em> (Bab 2.2: Equilibrium Solutions). Mathematics LibreTexts. <a href="https://math.libretexts.org/Bookshelves/Differential_Equations/A_First_Course_in_Differential_Equations_for_Scientists_and_Engineers_(Herman)/06%3A_Linear_Systems/6.01%3A_Linear_Systems">LibreTexts</a></li>
</ol>
