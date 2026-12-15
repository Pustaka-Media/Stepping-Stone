<h1>Deret Fourier dan Aplikasi</h1>

<p><strong>Catatan:</strong> Batas: deret Fourier trigonometri beserta koefisien, ortogonalitas, periode umum, simetri ganjil dan genap, syarat kekonvergenan, perilaku di titik loncatan, ekstensi setengah periode, identitas Parseval, dan aplikasi gelombang ringkas; deret pangkat serta Taylor menjadi milik Buku 31-32, persamaan diferensial penuh menjadi milik Buku 35-37, dan statistika sinyal menjadi milik cabang Statistika.</p>

<h2>Daftar Bab Buku 34</h2>

<p><strong>Batas Cakupan:</strong> Buku ini menutup rumpun barisan, deret, dan aproksimasi dengan cara pendekatan yang berbeda dari Taylor: gelombang dasar periodik. Rangkaiannya meliputi gagasan Fourier, ortogonalitas trigonometri, rumus koefisien, periode umum, fungsi ganjil dan genap, syarat Dirichlet, perilaku di titik ketidaklanjutan, ekstensi setengah periode, pergeseran sumbu, identitas Parseval, fenomena Gibbs, kesalahan umum, latihan koefisien, latihan konvergensi dan ekstensi, peta keputusan, aplikasi suara dan getaran, pembacaan spektrum, pendahuluan bentuk kompleks, tinjauan terpadu, latihan identitas, serta studi kasus analisis sinyal periodik.</p>

<details>
<summary><h2>Bab 1: Pengantar Gagasan Fourier: Mengapa Sin dan Cos?</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan bersifat pengantar dan belum menghitung koefisien. Rumus koefisien baru muncul pada Bab 3.</p>

<p><strong>Catatan:</strong> Bab ini memperkenalkan gagasan bahwa fungsi periodik dapat diuraikan menjadi jumlah gelombang sinus dan kosinus sederhana, serta menjelaskan mengapa kedua fungsi itu yang dipilih.</p>

  <details>
  <summary><h3>A. Fungsi periodik dan gelombang dasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan ciri fungsi periodik dan mengenali gelombang dasar penyusunnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Periode</li>
    <li>Amplitudo</li>
    <li>Gelombang sinus dan kosinus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi f: R -&gt; R disebut periodik dengan periode T &gt; 0 apabila f(x + T) = f(x) untuk setiap x dalam domainnya. Periode terkecil T_0 &gt; 0 disebut periode dasar; untuk cos(nx) dan sin(nx) dengan n bilangan bulat positif, periode dasarnya adalah 2*pi/n, dan semuanya memiliki periode bersama 2*pi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa kesamaan f(x + T) = f(x). Untuk fungsi trigonometri a cos(omega x) + b sin(omega x), periode dasarnya T = 2*pi / |omega|.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Gelombang persegi bernilai 1 pada (0, pi) dan -1 pada (-pi, 0) berulang tiap 2*pi sehingga T = 2*pi; sin(3x) memiliki periode dasar 2*pi/3 dan juga periodik dengan periode 2*pi. Latihan: Tentukan periode dasar dari g(x) = cos(pi*x/2) + 3 sin(pi*x). Kunci: Periode cos(pi*x/2) adalah 2*pi/(pi/2) = 4; periode sin(pi*x) adalah 2*pi/pi = 2; KPK(4, 2) = 4, sehingga periode dasar g(x) adalah T = 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau fungsi periodik satu peubah dengan periode terhingga T &gt; 0; fungsi tak periodik dan transformasi Fourier dibahas pada kajian lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup rumpun deret yang dimulai dari Buku 31-32 (deret pangkat/Taylor) dengan beralih ke basis gelombang. Sumber: Kreyszig, Advanced Engineering Mathematics (ed. ke-10, 2011), §11.1 Fourier Series.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua fungsi periodik harus mulus agar dapat diuraikan.</p>

  </details>

  <details>
  <summary><h3>B. Mengapa bukan polinomial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan keterbatasan polinomial untuk fungsi periodik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Polinomial tidak periodik</li>
    <li>Pertumbuhan di luar selang</li>
    <li>Kebutuhan pengulangan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Polinomial Taylor hanya cocok di sekitar satu titik x_0 dan menyimpang tak terbatas saat |x| -&gt; infinity, serta memerlukan fungsi analitik mulus; sebaliknya deret trigonometri bersifat periodik alami dan mampu merepresentasikan fungsi berloncatan atau berpatahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan pertumbuhan Taylor P_N(x) ~ x^N (divergen untuk fenomena periodik global) dengan deret trigonometri terhingga S_N(x) yang terbatas |S_N(x)| &lt;= |a_0| + sum(|a_n| + |b_n|) di seluruh R.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Fungsi gelombang segitiga |x| pada [-pi, pi] yang diperluas periodik memiliki sudut tajam di x = 0 dan x = +/-pi sehingga tidak terdiferensialkan di titik tersebut (deret Taylor di x = 0 gagal ada), tetapi deret Fourier-nya konvergen seragam di seluruh R. Latihan: Mengapa polinomial Maclaurin untuk sin(x) derajat 5 tidak cocok dipakai untuk memodelkan sinyal periodik pada x = 10*pi? Kunci: Pada x = 10*pi ≈ 31.4, suku x^5/120 bernilai jutaan sehingga galat polinomial meledak jauh di luar [-1, 1].</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan dibatasi pada representasi global fungsi periodik pada R.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung keterbatasan Buku 32 (Deret Taylor) dengan motivasi Buku 34. Sumber: Kreyszig (2011), §11.1; Boyce &amp; DiPrima (2012), §10.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai deret Taylor untuk fungsi periodik lalu mengharapkan pengulangan di luar selang.</p>

  </details>

  <details>
  <summary><h3>C. Gagasan superposisi gelombang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bagaimana penjumlahan beberapa gelombang membentuk gelombang lain.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penjumlahan gelombang</li>
    <li>Amplitudo tiap komponen</li>
    <li>Bentuk hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Superposisi gelombang menyusun fungsi periodik kompleks f(x) sebagai penjumlahan takhingga komponen harmonik berbobot a_n cos(nx) dan b_n sin(nx) yang saling memperkuat di satu bagian dan saling melemahkan di bagian lain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>S_N(x) = a_0 + sum_{n=1}^N (a_n cos(nx) + b_n sin(nx)), dengan S_N(x) merupakan jumlah parsial ke-N.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menjumlahkan sin(x) + (1/3)sin(3x) + (1/5)sin(5x) sudah mulai membentuk bahu datar gelombang persegi pada (0, pi) karena harmonik ganjil meratakan puncak di x = pi/2 (1 - 1/3 + 1/5 = 0.867 mendekati pi/4 ≈ 0.785). Latihan: Hitung nilai S_2(pi/2) untuk f_N(x) = (4/pi)*(sin(x) + (1/3)sin(3x)). Kunci: sin(pi/2) = 1, sin(3*pi/2) = -1, sehingga (4/pi)*(1 - 1/3) = 8/(3*pi) ≈ 0.8488.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum membahas sifat konvergensi titik demi titik (dibahas pada Bab 6-7).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan istilah frekuensi dasar dan harmonik pada Subbab D. Sumber: Kreyszig (2011), §11.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan gelombang dengan periode berbeda tanpa menyamakan periodenya lebih dahulu.</p>

  </details>

  <details>
  <summary><h3>D. Harmonik dan kelipatan frekuensi dasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali harmonik dan menjelaskan hubungannya dengan frekuensi dasar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Frekuensi dasar</li>
    <li>Harmonik kedua dan ketiga</li>
    <li>Nisbah bilangan bulat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk periode dasar 2*pi, frekuensi dasar adalah omega_1 = 1 (suku cos x dan sin x), sedangkan harmonik ke-n memiliki frekuensi n*omega_1 = n (suku cos(nx) dan sin(nx)) dengan periode 2*pi/n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk periode umum T = 2L: frekuensi dasar omega_1 = pi/L dan harmonik ke-n memiliki frekuensi n*pi/L.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Nada gitar berfrekuensi dasar f_1 = 440 Hz memiliki harmonik ke-2 pada 880 Hz dan harmonik ke-3 pada 1320 Hz; dalam deret Fourier periodik 2*pi, ini bersesuaian dengan n = 1, 2, 3. Latihan: Jika suatu sinyal memiliki periode dasar T = 0.02 detik (L = 0.01 s), tentukan frekuensi dasar (rad/s) dan frekuensi harmonik ke-4-nya. Kunci: omega_1 = pi/0.01 = 100*pi rad/s (50 Hz); harmonik ke-4 = 400*pi rad/s (200 Hz).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya harmonik kelipatan bilangan bulat dari frekuensi dasar (bukan sinyal kuasi-periodik).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pembacaan spektrum frekuensi pada Bab 17. Sumber: Kreyszig (2011), §11.1-11.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai kelipatan yang bukan bilangan bulat sehingga hasilnya tidak periodik dengan periode dasar.</p>

  </details>

  <details>
  <summary><h3>E. Bentuk umum deret Fourier trigonometri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan bentuk umum deret Fourier trigonometri beserta arti tiap sukunya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku tetap</li>
    <li>Suku kosinus</li>
    <li>Suku sinus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk umum deret Fourier trigonometri untuk fungsi berperiode 2*pi adalah f(x) ~ a_0 + sum_{n=1}^infinity (a_n cos(nx) + b_n sin(nx)) (atau memakai konvensi a_0/2 untuk suku tetap).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>f(x) ~ a_0 + sum_{n=1}^infinity [a_n cos(nx) + b_n sin(nx)], dengan suku tetap a_0 menyatakan nilai rata-rata fungsi pada satu periode [-pi, pi].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika suatu gelombang persegi bergeser ke atas sehingga bernilai 2 pada (0, pi) dan 0 pada (-pi, 0), nilai rata-ratanya a_0 = 1, sehingga deretnya berbentuk 1 + (4/pi)*sum_{k=0}^infinity sin((2k+1)x)/(2k+1). Latihan: Tentukan nilai suku tetap a_0 secara langsung (rata-rata satu periode) untuk fungsi konstan f(x) = 5 + cos(2x). Kunci: Rata-rata cos(2x) pada satu periode adalah 0, sehingga a_0 = 5, a_2 = 1, dan koefisien lainnya 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Menetapkan notasi konvensi a_0 (dan catatan konvensi alternatif a_0/2 yang dipakai di sebagian buku teks).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 dan mengantar pembuktian ortogonalitas pada Bab 2. Sumber: Kreyszig (2011), §11.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar letak suku sinus dan kosinus sehingga rumus koefisien keliru.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Ortogonalitas Trigonometri pada Satu Periode</h2></summary>

<p><strong>Batas bab:</strong> Perhitungan dilakukan pada periode 2π. Perluasan ke periode umum ditunda sampai Bab 4 agar sifat dasarnya terlihat lebih dahulu.</p>

<p><strong>Catatan:</strong> Bab ini menunjukkan bahwa hasil kali dua gelombang dasar yang berbeda terintegrasi menjadi nol pada satu periode, dan sifat itulah yang memungkinkan koefisien Fourier dihitung satu per satu.</p>

  <details>
  <summary><h3>A. Makna ortogonal pada fungsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan arti ortogonal untuk fungsi dan menghubungkannya dengan hasil kali titik pada vektor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil kali dalam fungsi</li>
    <li>Nilai nol pada satu periode</li>
    <li>Kemiripan dengan vektor tegak lurus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua fungsi real f dan g dikatakan ortogonal pada selang [a, b] (terhadap bobot 1) apabila hasil kali dalamnya &lt;f, g&gt; = integral_a^b f(x) g(x) dx = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>&lt;f, g&gt; = integral_a^b f(x) g(x) dx = 0; norma kuadratnya adalah ||f||^2 = integral_a^b [f(x)]^2 dx.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada [-pi, pi], fungsi f(x) = 1 dan g(x) = cos(x) ortogonal karena integral_{-pi}^pi cos(x) dx = [sin x]_{-pi}^pi = 0. Latihan: Periksa apakah f(x) = x dan g(x) = x^2 ortogonal pada [-1, 1]. Kunci: integral_{-1}^1 x^3 dx = [x^4/4]_{-1}^1 = 1/4 - 1/4 = 0, jadi ortogonal.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau ruang fungsi terintegralkan kuadrat dengan bobot w(x) = 1; polinomial ortogonal Legendre/Chebyshev tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas konsep tegak lurus vektor dari Aljabar Linear ke ruang fungsi. Sumber: Kreyszig (2011), §11.1 &amp; §11.5; Dawkins, Paul's Online Math Notes (Differential Equations - Periodic &amp; Orthogonal Functions).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap ortogonal berarti grafik kedua fungsi tidak pernah berpotongan.</p>

  </details>

  <details>
  <summary><h3>B. Integral sinus dan kosinus pada satu periode penuh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung integral sinus dan kosinus pada satu periode penuh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Periode penuh</li>
    <li>Hasil nol</li>
    <li>Kasus fungsi kuadrat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap bilangan bulat n &gt;= 1, integral cos(nx) dan sin(nx) sepanjang satu periode penuh [-pi, pi] (atau selang [c, c + 2*pi] mana pun) selalu bernilai nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>integral_{-pi}^pi cos(nx) dx = 0 dan integral_{-pi}^pi sin(nx) dx = 0 untuk semua n = 1, 2, 3, ...</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integral_{-pi}^pi cos(4x) dx = [sin(4x)/4]_{-pi}^pi = (0 - 0)/4 = 0. Latihan: Hitung integral_0^{2*pi} sin(5x) dx dan integral_{-pi}^pi (3 + 2 cos(2x)) dx. Kunci: integral_0^{2*pi} sin(5x) dx = 0; integral_{-pi}^pi (3 + 2 cos(2x)) dx = 3*(2*pi) + 0 = 6*pi.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk n bilangan bulat positif pada selang panjang kelipatan bulat 2*pi.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan ortogonalitas semua harmonik terhadap fungsi konstan 1. Sumber: Kreyszig (2011), §11.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai batas setengah periode sehingga hasilnya tidak nol dan rumusnya menjadi keliru.</p>

  </details>

  <details>
  <summary><h3>C. Hasil kali dua kosinus berbeda frekuensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa hasil kali cos mx dan cos nx bernilai nol pada satu periode bila m ≠ n.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus hasil kali ke jumlah</li>
    <li>Suku berfrekuensi beda</li>
    <li>Hasil nol</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk dua frekuensi bilangan bulat berbeda m != n (m, n &gt;= 1), hasil kali cos(mx) cos(nx) berintegral nol pada [-pi, pi], yang dibuktikan memakai identitas penjumlahan sudut trigonometri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>cos(mx) cos(nx) = (1/2)*[cos((m+n)x) + cos((m-n)x)]; karena m+n &gt;= 2 dan m-n != 0 bilangan bulat, integral_{-pi}^pi cos(mx) cos(nx) dx = 0 (untuk m != n).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integral_{-pi}^pi cos(2x) cos(3x) dx = (1/2) integral_{-pi}^pi [cos(5x) + cos(-x)] dx = 0 + 0 = 0. Latihan: Buktikan bahwa integral_{-pi}^pi cos(x) cos(4x) dx = 0 menggunakan identitas hasil kali ke jumlah. Kunci: (1/2) integral_{-pi}^pi [cos(5x) + cos(3x)] dx = (1/2)*[sin(5x)/5 + sin(3x)/3]_{-pi}^pi = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk m, n bilangan bulat tak negatif.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Subbab B dan berpasangan dengan Subbab D-E. Sumber: Kreyszig (2011), §11.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah hasil kali menjadi jumlah dengan tanda yang salah sehingga kesimpulannya keliru.</p>

  </details>

  <details>
  <summary><h3>D. Hasil kali sinus dan kosinus serta sinus berbeda frekuensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan ortogonalitas pasangan campuran dan pasangan sinus berbeda frekuensi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi ganjil dikali genap</li>
    <li>Rumus hasil kali sinus</li>
    <li>Kesimpulan umum</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Semua pasangan sin(mx) cos(nx) (untuk setiap m, n) dan pasangan sin(mx) sin(nx) untuk m != n juga saling ortogonal pada satu periode penuh [-pi, pi].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>integral_{-pi}^pi sin(mx) cos(nx) dx = 0 (untuk semua m, n); integral_{-pi}^pi sin(mx) sin(nx) dx = 0 (untuk m != n).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sin(2x) cos(2x) = (1/2) sin(4x) berintegral 0 pada [-pi, pi]; sin(x) sin(3x) = (1/2)[cos(2x) - cos(4x)] juga berintegral 0 pada [-pi, pi]. Latihan: Hitung integral_{-pi}^pi sin(3x) sin(5x) dx dan integral_{-pi}^pi sin(4x) cos(4x) dx. Kunci: Keduanya bernilai 0 berdasarkan ortogonalitas.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada selang panjang 2*pi dengan m, n bilangan bulat.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi tabel ortogonalitas himpunan {1, cos(nx), sin(nx)}. Sumber: Kreyszig (2011), §11.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan hasil nol untuk semua pasangan tanpa memeriksa frekuensinya.</p>

  </details>

  <details>
  <summary><h3>E. Kasus frekuensi sama dan nilai normanya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung integral kuadrat gelombang dasar yang menjadi penyebut rumus koefisien.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kuadrat kosinus</li>
    <li>Kuadrat sinus</li>
    <li>Nilai π pada periode 2π</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketika m = n &gt;= 1, hasil kali dua fungsi sejenis tidak lagi nol melainkan menghasilkan norma kuadrat sebesar pi pada [-pi, pi], sedangkan untuk fungsi konstan 1 norma kuadratnya adalah 2*pi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>integral_{-pi}^pi cos^2(nx) dx = pi; integral_{-pi}^pi sin^2(nx) dx = pi (untuk n &gt;= 1); integral_{-pi}^pi 1^2 dx = 2*pi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integral_{-pi}^pi cos^2(3x) dx = integral_{-pi}^pi (1 + cos(6x))/2 dx = [x/2 + sin(6x)/12]_{-pi}^pi = pi. Latihan: Hitung integral_{-pi}^pi [2 sin^2(2x) + 3 cos^2(5x)] dx. Kunci: 2*(pi) + 3*(pi) = 5*pi.</p>
  <h4>Batas Cakupan</h4>
  <p>Nilai norma pi khusus untuk selang panjang 2*pi; untuk panjang 2L dibahas pada Subbab F.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pembagi tepat dalam penurunan rumus koefisien Fourier pada Bab 3 Subbab A. Sumber: Kreyszig (2011), §11.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap integral kuadrat juga nol sehingga pembagian koefisien menjadi tak terdefinisi.</p>

  </details>

  <details>
  <summary><h3>F. Ortogonalitas pada periode umum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa ortogonalitas gelombang dasar ketika periodenya bukan 2π.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Panjang periode 2L</li>
    <li>Pembagi L</li>
    <li>Hasil nol</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada periode umum 2L (selang [-L, L]), himpunan {1, cos(n*pi*x/L), sin(n*pi*x/L)} tetap saling ortogonal dan memiliki norma kuadrat L untuk tiap suku sinus/kosinus serta 2L untuk suku konstan 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>integral_{-L}^L cos^2(n*pi*x/L) dx = L; integral_{-L}^L sin^2(n*pi*x/L) dx = L (n &gt;= 1); integral_{-L}^L 1 dx = 2L; semua hasil kali silang berbeda jenis atau m != n bernilai 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan substitusi u = pi*x/L (dx = (L/pi) du), integral_{-L}^L cos^2(n*pi*x/L) dx = (L/pi) integral_{-pi}^pi cos^2(nu) du = (L/pi)*pi = L. Latihan: Hitung integral_{-3}^3 sin^2(2*pi*x/3) dx dan integral_{-3}^3 cos(pi*x/3) sin(2*pi*x/3) dx. Kunci: L = 3, sehingga integral pertama = L = 3, dan integral kedua = 0 (ortogonal).</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan L &gt; 0 konstan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2 dan langsung dipakai pada Bab 3 serta Bab 4. Sumber: Kreyszig (2011), §11.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai nilai π sebagai hasil integral kuadrat padahal periodenya bukan 2π.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Rumus Koefisien Fourier dan Langkah Perhitungannya</h2></summary>

<p><strong>Batas bab:</strong> Perhitungan dibatasi pada periode 2π dan fungsi yang mudah diintegralkan bagian demi bagian. Fungsi dengan loncatan diizinkan selama integralnya berhingga.</p>

<p><strong>Catatan:</strong> Bab ini menurunkan rumus koefisien deret Fourier dengan memanfaatkan ortogonalitas, lalu memakainya menghitung deret beberapa gelombang sederhana.</p>

  <details>
  <summary><h3>A. Menurunkan rumus koefisien dari ortogonalitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa koefisien dapat dihitung satu per satu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengintegralan seluruh deret</li>
    <li>Suku lain lenyap</li>
    <li>Penyelesaian satu koefisien</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus koefisien Euler-Fourier diturunkan dengan mengasumsikan deret konvergen dapat diintegralkan suku demi suku, lalu mengalikan kedua ruas dengan 1, cos(mx), atau sin(mx) dan mengintegralkannya pada [-pi, pi].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>integral_{-pi}^pi f(x) cos(mx) dx = sum a_n integral_{-pi}^pi cos(nx) cos(mx) dx = pi * a_m =&gt; a_m = (1/pi) integral_{-pi}^pi f(x) cos(mx) dx.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengalikan f(x) = a_0 + sum(a_n cos nx + b_n sin nx) dengan cos(2x) lalu mengintegralkan pada [-pi, pi] memadamkan semua suku kecuali n = 2, menyisakan pi * a_2. Latihan: Jelaskan mengapa suku a_0 tidak ikut muncul saat kita mengalikan deret dengan sin(3x) dan mengintegralkan pada [-pi, pi]. Kunci: Karena integral_{-pi}^pi a_0 sin(3x) dx = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan kebolehan pertukaran integral dan sigma takhingga sebagai langkah heuristik penurunan rumus.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung hasil Bab 2 Subbab B-E. Sumber: Kreyszig (2011), §11.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengintegralkan deret tanpa mengalikannya dengan gelombang dasar sehingga semua suku lenyap.</p>

  </details>

  <details>
  <summary><h3>B. Rumus suku tetap dan rumus kosinus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan dan memakai rumus suku tetap serta koefisien kosinus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagi 2π</li>
    <li>Pembagi π</li>
    <li>Faktor dua pada suku tetap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien suku tetap a_0 dan koefisien kosinus a_n (n &gt;= 1) untuk fungsi berperiode 2*pi pada [-pi, pi] dirumuskan lewat proyeksi terhadap 1 dan cos(nx).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>a_0 = (1/(2*pi)) integral_{-pi}^pi f(x) dx; a_n = (1/pi) integral_{-pi}^pi f(x) cos(nx) dx untuk n = 1, 2, 3, ... (Catatan: jika memakai konvensi a_0/2 pada deret, maka a_0 = (1/pi) integral_{-pi}^pi f(x) dx).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f(x) = x pada [-pi, pi], a_0 = (1/(2*pi)) integral_{-pi}^pi x dx = 0, dan a_n = (1/pi) integral_{-pi}^pi x cos(nx) dx = 0 karena integran ganjil. Latihan: Hitung a_0 dan a_1 untuk f(x) = x^2 pada [-pi, pi]. Kunci: a_0 = (1/(2*pi))*[x^3/3]_{-pi}^pi = pi^2/3; dengan integrasi parsial dua kali, a_1 = (2/pi) integral_0^pi x^2 cos(x) dx = (2/pi)*(-2*pi) = -4.</p>
  <h4>Batas Cakupan</h4>
  <p>Menggunakan konvensi baku deret f(x) ~ a_0 + sum(...); tetap waspada jika buku lain memakai a_0/2.</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan dengan Subbab C untuk koefisien sinus. Sumber: Kreyszig (2011), §11.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai pembagi π untuk suku tetap sehingga hasilnya dua kali terlalu besar.</p>

  </details>

  <details>
  <summary><h3>C. Rumus koefisien sinus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung koefisien sinus untuk fungsi yang tidak simetris.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagi π</li>
    <li>Fungsi ganjil</li>
    <li>Koefisien yang lenyap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien sinus b_n (n &gt;= 1) untuk fungsi berperiode 2*pi mengukur komponen antisimetri fungsi terhadap sumbu-y lewat proyeksi pada sin(nx).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>b_n = (1/pi) integral_{-pi}^pi f(x) sin(nx) dx untuk n = 1, 2, 3, ...</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f(x) = x pada [-pi, pi], integrasi parsial (u = x, dv = sin(nx) dx) memberi b_n = (1/pi)*[-x cos(nx)/n + sin(nx)/n^2]_{-pi}^pi = -2 cos(n*pi)/n = 2*(-1)^(n+1)/n. Latihan: Hitung b_1 dan b_2 untuk f(x) = |x| pada [-pi, pi]. Kunci: Karena |x| fungsi genap dan sin(nx) ganjil, |x| sin(nx) fungsi ganjil, sehingga b_1 = 0 dan b_2 = 0 (semua b_n = 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk periode 2*pi; periode umum 2L dibahas di Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi rumus koefisien dari Subbab B. Sumber: Kreyszig (2011), §11.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung koefisien sinus untuk fungsi genap lalu terkejut hasilnya nol; hasil nol itu memang benar.</p>

  </details>

  <details>
  <summary><h3>D. Langkah perhitungan yang tersusun</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengerjakan perhitungan koefisien dengan urutan langkah yang tidak melewatkan pemeriksaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan paritas</li>
    <li>Integrasi bagian demi bagian</li>
    <li>Pemeriksaan hasil nol</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Prosedur terstruktur penghitungan deret Fourier menghindari kesalahan batas integral, tanda (-1)^n, serta lupa membagi dengan n^2 saat integrasi parsial.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan periode dan selang [-pi, pi]. 2. Cek simetri ganjil/genap sebelum mengintegralkan. 3. Hitung a_0 terpisah. 4. Hitung a_n, b_n untuk n &gt;= 1 dengan menuliskan cos(n*pi) = (-1)^n dan sin(n*pi) = 0. 5. Tulis 3 suku pertama deret dan cek nilai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat mengintegralkan x^2 cos(nx), gunakan integrasi parsial tabular: (+x^2)(sin nx / n) - (2x)(-cos nx / n^2) + (2)(-sin nx / n^3), lalu evaluasi di +/-pi. Latihan: Sederhanakan ekspresi [1 - (-1)^n] untuk n = 1, 2, 3, 4. Kunci: Untuk n genap bernilai 0; untuk n ganjil (n = 2k+1) bernilai 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Menekankan teknik hitung aljabar/kalkulus integral manual.</p>
  <h4>Keterkaitan</h4>
  <p>Diterapkan langsung pada dua contoh utuh Subbab E dan F. Sumber: Dawkins, Paul's Online Math Notes (Fourier Series).</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan pemeriksaan paritas sehingga menghitung integral yang sebenarnya nol.</p>

  </details>

  <details>
  <summary><h3>E. Contoh lengkap gelombang persegi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan deret Fourier gelombang persegi secara lengkap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai 1 dan −1</li>
    <li>Koefisien ganjil</li>
    <li>Penulisan deret</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gelombang persegi baku f(x) = -k pada (-pi, 0) dan +k pada (0, pi) merupakan contoh kanonik fungsi ganjil tak kontinu yang menghasilkan deret sinus murni beramplitudo 1/n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>a_0 = 0, a_n = 0; b_n = (2/pi) integral_0^pi k sin(nx) dx = 2k*(1 - (-1)^n)/(n*pi), yaitu 4k/(n*pi) untuk n ganjil dan 0 untuk n genap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk k = 1, f(x) ~ (4/pi)*(sin x + (1/3)sin 3x + (1/5)sin 5x + ...). Di x = pi/2, deret menjadi (4/pi)*(1 - 1/3 + 1/5 - 1/7 + ...) = 1 (menghasilkan rumus Leibniz pi/4 = 1 - 1/3 + 1/5 - ...). Latihan: Tulis tiga suku pertama deret Fourier untuk gelombang persegi dengan k = 5. Kunci: (20/pi)*(sin x + (1/3)sin 3x + (1/5)sin 5x).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fenomena Gibbs di sekitar x = 0 (dibahas khusus di Bab 11).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi acuan klasik untuk Bab 7 (loncatan) dan Bab 10 (Parseval). Sumber: Kreyszig (2011), §11.1 Example 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan indeks genap ke dalam deret sehingga muncul suku yang seharusnya nol.</p>

  </details>

  <details>
  <summary><h3>F. Contoh fungsi kuadrat dan pemeriksaan hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung deret Fourier fungsi kuadrat dan memeriksa hasilnya pada satu titik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi genap</li>
    <li>Koefisien 4(−1)ⁿ/n²</li>
    <li>Pemeriksaan di titik nol</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi kuadrat f(x) = x^2 pada [-pi, pi] yang diperluas secara periodik merupakan fungsi genap dan kontinu di seluruh R (termasuk di ujung +/-pi), menghasilkan deret kosinus dengan suku meluruh cepat seperti 1/n^2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>a_0 = pi^2/3; a_n = 4*(-1)^n / n^2; b_n = 0, sehingga x^2 ~ pi^2/3 + 4 sum_{n=1}^infinity ((-1)^n / n^2) cos(nx).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menguji di x = 0 memberi 0 = pi^2/3 + 4*(-1 + 1/4 - 1/9 + ...), menghasilkan identitas Euler sum (-1)^(n+1)/n^2 = pi^2/12; menguji di x = pi memberi sum 1/n^2 = pi^2/6. Latihan: Hitung hampiran nilai f(pi/2) = (pi/2)^2 ≈ 2.4674 menggunakan a_0 + a_1 cos(pi/2) + a_2 cos(pi). Kunci: pi^2/3 + 0 + 4*(1/4)*(-1) = pi^2/3 - 1 ≈ 3.2899 - 1 = 2.2899 (sudah dekat dengan 2.4674 hanya dengan 2 suku!).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berlaku pada selang [-pi, pi] sebelum perluasan periode umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3 dan membandingkan kelajuan peluruhan 1/n^2 (fungsi kontinu) vs 1/n (fungsi loncatan). Sumber: Kreyszig (2011), §11.2 / §11.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa hasil pada titik loncatan yang nilai deretnya berbeda dari nilai fungsi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Deret pada Interval Periode Umum dan Pemetaannya</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada periode simetris di sekitar nol. Selang tidak simetris ditangani dengan pergeseran yang dibahas pada Bab 9.</p>

<p><strong>Catatan:</strong> Bab ini memperluas deret Fourier dari periode 2π ke periode 2L, baik lewat penyesuaian rumus maupun lewat pemetaan selang ke selang baku.</p>

  <details>
  <summary><h3>A. Periode 2L dan bentuk rumusnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan bentuk deret Fourier untuk periode 2L.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Panjang periode 2L</li>
    <li>Argumen nπx/L</li>
    <li>Pembagi L</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi periodik dengan periode sembarang T = 2L (L &gt; 0) dinyatakan pada selang [-L, L] menggunakan harmonik cos(n*pi*x/L) dan sin(n*pi*x/L) agar argumennya menempuh kelipatan 2*pi saat x bertambah 2L.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>f(x) ~ a_0 + sum_{n=1}^infinity [a_n cos(n*pi*x/L) + b_n sin(n*pi*x/L)], dengan periode T = 2L.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika fungsi berulang setiap T = 6 satuan, maka L = 3 dan suku-suku harmoniknya berbentuk cos(n*pi*x/3) dan sin(n*pi*x/3). Latihan: Tentukan nilai L dan bentuk argumen sinus/kosinus untuk fungsi berperiode T = 10. Kunci: L = 5; argumennya adalah n*pi*x/5.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk periode terhingga T = 2L &gt; 0.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas Bab 3 dari periode baku 2*pi ke periode umum 2L. Sumber: Kreyszig (2011), §11.2 Arbitrary Period. Even and Odd Functions. Half-Range Expansions.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai argumen nx, bukan nπx/L, sehingga periodenya salah.</p>

  </details>

  <details>
  <summary><h3>B. Rumus koefisien pada periode umum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung koefisien Fourier pada periode 2L.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagi 2L dan L</li>
    <li>Batas −L sampai L</li>
    <li>Faktor dua pada suku tetap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Berdasarkan norma kuadrat L pada Bab 2 Subbab F, rumus koefisien Fourier pada periode 2L mengganti pembagi pi menjadi L dan 2*pi menjadi 2L.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>a_0 = (1/(2L)) integral_{-L}^L f(x) dx; a_n = (1/L) integral_{-L}^L f(x) cos(n*pi*x/L) dx; b_n = (1/L) integral_{-L}^L f(x) sin(n*pi*x/L) dx.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada selang [-2, 2] (L = 2), f(x) = 1 untuk x in (0, 2) dan 0 untuk x in (-2, 0) memiliki a_0 = (1/4) integral_0^2 1 dx = 1/2, a_n = 0, b_n = (1/2) integral_0^2 sin(n*pi*x/2) dx = (1 - (-1)^n)/(n*pi). Latihan: Hitung a_0 untuk f(x) = |x| pada [-L, L]. Kunci: a_0 = (1/(2L)) * 2 integral_0^L x dx = (1/L)*(L^2/2) = L/2.</p>
  <h4>Batas Cakupan</h4>
  <p>Selang integrasi harus sepanjang 2L (misalnya [-L, L] atau [0, 2L]).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung hasil ortogonalitas Bab 2 Subbab F. Sumber: Kreyszig (2011), §11.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai batas −π sampai π padahal periode fungsinya 2L dengan L berbeda.</p>

  </details>

  <details>
  <summary><h3>C. Pemetaan selang ke periode baku</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan selang umum ke selang baku agar rumus lama dapat dipakai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi penskalaan</li>
    <li>Perubahan batas</li>
    <li>Pengembalian ke peubah asal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemetaan linier u = pi*x / L memetakan selang [-L, L] secara bijektif ke [-pi, pi], memungkinkan pemakaian rumus periode 2*pi lalu menyubstitusikan kembali x.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan u = pi*x/L (x = L*u/pi) dan g(u) = f(L*u/pi); hitung deret Fourier g(u) pada [-pi, pi], lalu ganti u -&gt; pi*x/L.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f(x) = x pada [-2, 2] (L = 2), substitusi u = pi*x/2 memberi g(u) = (2/pi)*u pada [-pi, pi]. Karena deret u adalah 2 sum (-1)^(n+1)/n * sin(nu), maka deret f(x) adalah (4/pi) sum (-1)^(n+1)/n * sin(n*pi*x/2). Latihan: Gunakan pemetaan u = pi*x/L dari deret x^2 pada [-pi, pi] untuk langsung menulis deret f(x) = x^2 pada [-1, 1] (L = 1). Kunci: g(u) = u^2/pi^2, sehingga f(x) ~ 1/3 + (4/pi^2) sum_{n=1}^infinity ((-1)^n / n^2) cos(n*pi*x).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk pemetaan skala seragam tanpa pergeseran titik tengah (pergeseran dibahas di Bab 9).</p>
  <h4>Keterkaitan</h4>
  <p>Menghindari pengulangan integrasi parsial yang panjang pada masalah berskala baru. Sumber: Kreyszig (2011), §11.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengembalikan peubah sehingga deret akhirnya masih dalam t.</p>

  </details>

  <details>
  <summary><h3>D. Contoh periode 2 dan pemeriksaan hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung deret Fourier untuk fungsi berperiode 2 dan memeriksanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi x pada 0 sampai 2</li>
    <li>Koefisien −2/(nπ)</li>
    <li>Pemeriksaan di titik tengah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Periode T = 2 (L = 1) adalah periode baku paling sering muncul dalam pemodelan waktu satuan, dengan basis fungsi sederhana cos(n*pi*x) dan sin(n*pi*x).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk T = 2 (L = 1): a_0 = (1/2) integral_{-1}^1 f(x) dx; a_n = integral_{-1}^1 f(x) cos(n*pi*x) dx; b_n = integral_{-1}^1 f(x) sin(n*pi*x) dx.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f(x) = 1 - |x| pada [-1, 1] (gelombang segitiga genap), a_0 = 1/2, b_n = 0, a_n = 2 integral_0^1 (1 - x) cos(n*pi*x) dx = 2*(1 - (-1)^n)/(n^2 pi^2). Uji di x = 0: 1/2 + (4/pi^2)(1 + 1/9 + 1/25 + ...) = 1/2 + (4/pi^2)(pi^2/8) = 1 (cocok dengan f(0) = 1!). Latihan: Hitung nilai b_1 dan b_2 untuk f(x) = x pada [-1, 1]. Kunci: b_1 = 2/pi, b_2 = -1/pi (dari rumus b_n = 2*(-1)^(n+1)/(n*pi)).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mengecek konvergensi pada beberapa titik uji.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat Subbab B dan C lewat kasus L = 1 yang bersih. Sumber: Kreyszig (2011), §11.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai suku tetap 2, bukan 1, karena tertukar dengan rumus periode 2π.</p>

  </details>

  <details>
  <summary><h3>E. Menyesuaikan hasil ketika periode berubah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bagaimana perubahan periode mempengaruhi deret yang diperoleh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perubahan skala sumbu</li>
    <li>Perubahan frekuensi harmonik</li>
    <li>Amplitudo yang tetap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penskalaan horizontal g(x) = f(c*x) (c &gt; 0) mengubah periode T menjadi T/c, tetapi nilai koefisien Fourier a_0, a_n, b_n tetap sama persis dan hanya frekuensi basisnya yang dikalikan c.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika f(x) berperiode 2L memiliki koefisien {a_0, a_n, b_n}, maka f(c*x) berperiode 2L/c memiliki koefisien sama persis pada suku cos(n*pi*c*x/L) dan sin(n*pi*c*x/L).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari deret gelombang persegi periode 2*pi (amplitudo 1), mengganti x dengan pi*t langsung memberi deret gelombang persegi periode 2 (L = 1): (4/pi) sum sin((2k+1)*pi*t)/(2k+1), koefisiennya tetap 4/((2k+1)*pi). Latihan: Jika f(x) berperiode 4 memiliki suku pertama a_1 cos(pi*x/2), bagaimana suku pertama untuk g(x) = f(2x) dan berapa periodenya? Kunci: Periode g(x) menjadi 4/2 = 2, dan suku pertamanya menjadi a_1 cos(pi*x).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya perubahan skala waktu/ruang murni; perubahan amplitudo vertikal mengalikan seluruh koefisien dengan konstanta pengali.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4 dan menyiapkan pemanfaatan simetri di Bab 5. Sumber: Kreyszig (2011), §11.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap amplitudo harmonik tetap sama ketika periode diubah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Deret Fourier Fungsi Ganjil dan Genap</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan berlaku untuk selang simetris di sekitar nol. Fungsi yang tidak memiliki simetri dibahas sebagai pembanding pada subbab terakhir.</p>

<p><strong>Catatan:</strong> Bab ini menunjukkan bagaimana simetri fungsi menghapus separuh perhitungan koefisien, sehingga deretnya hanya memuat sinus atau hanya memuat kosinus.</p>

  <details>
  <summary><h3>A. Fungsi ganjil dan deret sinus saja</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali fungsi ganjil dan menyusun deretnya tanpa suku kosinus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat f(−x) = −f(x)</li>
    <li>Koefisien kosinus nol</li>
    <li>Suku tetap nol</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi f ganjil jika f(-x) = -f(x) untuk semua x. Hasil kali fungsi ganjil dengan 1 atau cos(n*pi*x/L) (genap) menghasilkan fungsi ganjil yang integralnya di [-L, L] pasti 0, sehingga deret Fourier-nya hanya memuat suku sinus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika f ganjil: a_0 = 0, a_n = 0 untuk semua n &gt;= 1, dan b_n = (2/L) integral_0^L f(x) sin(n*pi*x/L) dx.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = x^3 pada [-pi, pi] bersifat ganjil sehingga a_0 = a_n = 0 tanpa perlu menghitung satu pun integral kosinus; cukup hitung b_n = (2/pi) integral_0^pi x^3 sin(nx) dx. Latihan: Untuk f(x) = sin(2x) + 3 x pada [-pi, pi], manakah koefisien yang otomatis nol? Kunci: Karena f(x) ganjil, seluruh a_0 = 0 dan a_n = 0 untuk semua n &gt;= 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Simetri ganjil berlaku terhadap titik asal (0, 0) pada selang simetris [-L, L].</p>
  <h4>Keterkaitan</h4>
  <p>Memangkas setengah pekerjaan hitung Bab 3-4 dan mendasari ekstensi ganjil Bab 8. Sumber: Kreyszig (2011), §11.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan fungsi ganjil dari grafik setengah selang saja tanpa memeriksa seluruh selang.</p>

  </details>

  <details>
  <summary><h3>B. Fungsi genap dan deret kosinus saja</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali fungsi genap dan menyusun deretnya tanpa suku sinus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat f(−x) = f(x)</li>
    <li>Koefisien sinus nol</li>
    <li>Suku tetap boleh ada</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi f genap jika f(-x) = f(x) untuk semua x. Hasil kali fungsi genap dengan sin(n*pi*x/L) (ganjil) menghasilkan fungsi ganjil yang integralnya di [-L, L] pasti 0, sehingga deret Fourier-nya hanya memuat suku tetap dan kosinus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika f genap: b_n = 0 untuk semua n &gt;= 1; a_0 = (1/L) integral_0^L f(x) dx; a_n = (2/L) integral_0^L f(x) cos(n*pi*x/L) dx.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = |sin(x)| pada [-pi, pi] adalah fungsi genap, sehingga b_n = 0; a_0 = (1/pi) integral_0^pi sin(x) dx = 2/pi. Latihan: Hitung a_0 dan b_3 untuk f(x) = cos^2(x) + x^4 pada [-pi, pi]. Kunci: f(x) genap sehingga b_3 = 0; a_0 = (1/pi) integral_0^pi (cos^2 x + x^4) dx = 1/2 + pi^4/5.</p>
  <h4>Batas Cakupan</h4>
  <p>Simetri genap berlaku terhadap sumbu-y pada selang simetris [-L, L].</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan dengan Subbab A dan mendasari ekstensi genap Bab 8. Sumber: Kreyszig (2011), §11.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira fungsi genap tidak memiliki suku tetap sehingga rata-ratanya diabaikan.</p>

  </details>

  <details>
  <summary><h3>C. Menghitung integral pada setengah selang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai simetri untuk menghitung integral pada setengah selang saja.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggandaan integral</li>
    <li>Setengah selang</li>
    <li>Penghematan kerja</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk fungsi simetris, integral pada [-L, L] diubah menjadi dua kali integral pada [0, L], yang menyederhanakan batas bawah menjadi 0 dan menghilangkan nilai absolut seperti |x| menjadi x.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>integral_{-L}^L h_genap(x) dx = 2 integral_0^L h_genap(x) dx; integral_{-L}^L h_ganjil(x) dx = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menghitung a_n untuk |x| pada [-pi, pi] lewat 2*(1/pi) integral_0^pi x cos(nx) dx menghindari pemecahan integral menjadi [-pi, 0] dan [0, pi]. Latihan: Nyatakan integral_{-2}^2 (x^2 + |x|) cos(n*pi*x/2) dx dalam bentuk integral pada [0, 2]. Kunci: Karena integran genap, nilainya adalah 2 integral_0^2 (x^2 + x) cos(n*pi*x/2) dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku pada selang simetris [-L, L]; tidak langsung berlaku pada [0, 2L] sebelum dicek simetrinya terhadap tengah selang.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kebiasaan teknis wajib dalam mengerjakan soal Bab 13. Sumber: Kreyszig (2011), §11.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggandakan integral fungsi ganjil sehingga hasilnya menjadi dua kali nilai yang seharusnya nol.</p>

  </details>

  <details>
  <summary><h3>D. Membaca deret dari grafik fungsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menebak bentuk deret hanya dengan memeriksa grafik fungsi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Simetri grafik</li>
    <li>Nilai rata-rata</li>
    <li>Bentuk deret dugaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk grafik fungsi pada satu periode langsung mengungkap komponen deret yang hadir: simetri lipat terhadap sumbu-y menghilangkan sin, simetri putar 180 derajat terhadap (0, 0) menghilangkan cos dan a_0, sedangkan simetri setengah gelombang mengosongkan harmonik genap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Simetri sumbu-y -&gt; deret kosinus (+ a_0); simetri titik asal -&gt; deret sinus; jika f(x + L) = -f(x) (setengah gelombang), hanya harmonik ganjil (n = 2k+1) yang muncul.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Gelombang gigi gergaji simetris terhadap (0, 0) hanya memuat sinus, sedangkan gelombang segitiga simetris terhadap sumbu-y yang berpusat rata-rata 0 hanya memuat kosinus berindeks ganjil. Latihan: Grafik fungsi f(x) pada [-1, 1] berbentuk huruf V terbalik dengan puncak (0, 2) dan ujung (-1, 0), (1, 0). Koefisien mana yang pasti bernilai nol? Kunci: Grafiknya simetris terhadap sumbu-y (fungsi genap), maka seluruh b_n = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis visual digunakan sebagai pemandu cepat sebelum verifikasi analitik.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan geometri grafik dengan hasil aljabar koefisien Fourier. Sumber: Kreyszig (2011), §11.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan simetri dari satu potong grafik tanpa memeriksa seluruh periode.</p>

  </details>

  <details>
  <summary><h3>E. Fungsi tanpa simetri dan konsekuensinya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa fungsi tanpa simetri memerlukan kedua jenis suku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tidak ganjil tidak genap</li>
    <li>Kedua koefisien terpakai</li>
    <li>Beban hitung</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi tanpa simetri (bukan genap dan bukan ganjil) umumnya memiliki koefisien a_0, a_n, dan b_n yang semuanya tak nol, namun selalu dapat dipecah tunggal menjadi jumlah bagian genap f_e(x) dan bagian ganjil f_o(x).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>f(x) = f_e(x) + f_o(x), dengan f_e(x) = [f(x) + f(-x)]/2 (menghasilkan a_0 dan a_n) dan f_o(x) = [f(x) - f(-x)]/2 (menghasilkan b_n).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = e^x pada [-pi, pi] tidak genap maupun ganjil; f_e(x) = cosh(x) menentukan suku kosinus dan a_0, sedangkan f_o(x) = sinh(x) menentukan suku sinus. Latihan: Uraikan f(x) = 3x^2 + 2x - 5 menjadi komponen genap dan komponen ganjilnya. Kunci: Bagian genap f_e(x) = 3x^2 - 5 (menyumbang a_0, a_n); bagian ganjil f_o(x) = 2x (menyumbang b_n).</p>
  <h4>Batas Cakupan</h4>
  <p>Pemecahan f_e + f_o tidak menyederhanakan semua fungsi transendental, tetapi selalu memisahkan integral a_n dan b_n.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan asal koefisien campuran dan melengkapi Subbab A-B. Sumber: Boyce &amp; DiPrima (2012), §10.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa fungsi tak simetris masuk ke deret sinus saja lalu menyimpulkan hasilnya salah.</p>

  </details>

  <details>
  <summary><h3>F. Memakai simetri untuk memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai simetri sebagai pemeriksaan hasil perhitungan koefisien.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Koefisien yang harus nol</li>
    <li>Pemeriksaan tanda</li>
    <li>Penelusuran kesalahan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan simetri menjadi uji cepat pasca-hitung: jika f genap tetapi hasil hitung menghasilkan b_n != 0, atau jika f ganjil tetapi a_0 != 0, pasti terjadi kesalahan hitung batas atau tanda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek wajib: (1) f(-x) = f(x) =&gt; wajib b_n = 0; (2) f(-x) = -f(x) =&gt; wajib a_0 = a_n = 0; (3) nilai rata-rata grafik sesuai dengan a_0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika seseorang menghitung deret f(x) = |x| pada [-pi, pi] dan memperoleh suku (2/pi) sin(x), pemeriksaan simetri langsung menolaknya karena |x| genap sehingga b_1 wajib 0. Latihan: Seorang mahasiswa mendapat deret x^2 ~ pi^2/3 + sum (2/n) sin(nx) pada [-pi, pi]. Sebutkan dua kesalahan sekaligus dari hasil itu. Kunci: (1) x^2 genap sehingga koefisien sinus wajib 0; (2) tanda koefisien kosinus yang seharusnya ada (4*(-1)^n/n^2) hilang.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan simetri mendeteksi kesalahan struktur suku, bukan kesalahan faktor konstan pada suku yang memang tidak nol.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 dan menjadi bagian daftar periksa Bab 12. Sumber: Kreyszig (2011), §11.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan koefisien yang seharusnya nol karena dianggap pembulatan kecil.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Syarat Dirichlet dan Kekonvergenan Deret</h2></summary>

<p><strong>Batas bab:</strong> Syarat dinyatakan tanpa pembuktian. Pembuktian kekonvergenan deret Fourier berada di luar cakupan buku ini dan diserahkan pada kajian analisis.</p>

<p><strong>Catatan:</strong> Bab ini menyatakan syarat yang cukup agar deret Fourier konvergen, lalu menjelaskan nilai apa yang dicapai deret di titik kontinu dan di titik loncatan.</p>

  <details>
  <summary><h3>A. Syarat Dirichlet secara ringkas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan syarat cukup kekonvergenan deret Fourier dan memeriksanya pada contoh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi terbatas</li>
    <li>Loncatan berhingga</li>
    <li>Ekstrem berhingga</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat Dirichlet memberikan kondisi cukup agar deret Fourier suatu fungsi f(x) berperiode 2L konvergen di setiap titik: (1) f terintegralkan mutlak pada satu periode, (2) f kontinu sepotong-sepotong dengan sejumlah terhingga titik loncatan berhingga, dan (3) f memiliki sejumlah terhingga titik ekstrem lokal pada satu periode.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek tiga syarat pada [-L, L]: (1) integral_{-L}^L |f(x)| dx &lt; infinity; (2) loncatan f(x^+) - f(x^-) berhingga dan terhitung terhingga; (3) jumlah puncak/lembah berhingga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Gelombang persegi dan fungsi x^2 memenuhi semua syarat Dirichlet pada [-pi, pi]. Sebaliknya, f(x) = 1/x pada [-pi, pi] gagal syarat (1) dan (2) karena tak terbatas di x = 0, dan sin(1/x) gagal syarat (3) karena berosilasi takhingga kali di sekitar 0. Latihan: Periksa apakah f(x) = 1/sqrt(|x|) pada [-1, 1] memenuhi semua syarat Dirichlet. Kunci: Syarat (1) terpenuhi (integral = 4 &lt; infinity), tetapi syarat (2) gagal karena f(x) -&gt; infinity (loncatan tak hingga) di x = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Syarat Dirichlet adalah syarat cukup, bukan syarat perlu (ada fungsi di luar Dirichlet yang tetap konvergen).</p>
  <h4>Keterkaitan</h4>
  <p>Memulai blok konvergensi Bab 6-7. Sumber: Kreyszig (2011), §11.1 Theorem 1 (Representation by a Fourier Series).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap fungsi dengan loncatan tidak memiliki deret Fourier.</p>

  </details>

  <details>
  <summary><h3>B. Nilai deret di titik kontinu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyimpulkan nilai deret di titik kontinu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai fungsi</li>
    <li>Titik dalam selang</li>
    <li>Pemeriksaan contoh</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Di setiap titik x_0 tempat fungsi periodik f kontinu dan memenuhi syarat Dirichlet (termasuk memiliki turunan kiri dan kanan berhingga), deret Fourier konvergen tepat ke nilai fungsi f(x_0).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika f kontinu di x_0: a_0 + sum_{n=1}^infinity [a_n cos(n*pi*x_0/L) + b_n sin(n*pi*x_0/L)] = f(x_0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk gelombang persegi bernilai 1 pada (0, pi), di titik kontinu x_0 = pi/2 deret konvergen tepat ke f(pi/2) = 1. Latihan: Berapakah nilai limit deret Fourier fungsi f(x) = x^2 (periode 2*pi dari [-pi, pi]) di titik x = pi/3 dan di titik x = pi? Kunci: Karena perluasan periodik x^2 kontinu di seluruh R (f(-pi) = f(pi) = pi^2), di x = pi/3 konvergen ke pi^2/9 dan di x = pi konvergen ke pi^2.</p>
  <h4>Batas Cakupan</h4>
  <p>Menuntut turunan sepihak berhingga di x_0 (kondisi Dirichlet / kontinu sepotong-sepotong mulus).</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan dengan Subbab C untuk titik loncatan. Sumber: Kreyszig (2011), §11.1 Theorem 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan nilai deret dari satu suku pertama sehingga hasilnya jauh menyimpang.</p>

  </details>

  <details>
  <summary><h3>C. Nilai deret di titik loncatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai deret di titik loncatan sebagai rata-rata dua nilai sisi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai kiri dan kanan</li>
    <li>Rata-rata</li>
    <li>Perbedaan dengan nilai fungsi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Di setiap titik ketidakkontinuan loncat berhingga x_0 (termasuk di titik ujung x = +/-L jika perluasan periodiknya melompat), deret Fourier konvergen ke nilai rata-rata limit kiri dan limit kanan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>S(x_0) = [f(x_0^-) + f(x_0^+)] / 2, dengan f(x_0^-) = lim_{x-&gt;x_0^-} f(x) dan f(x_0^+) = lim_{x-&gt;x_0^+} f(x).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f(x) = x pada (-pi, pi) yang diperluas periodik 2*pi, di titik x = pi limit kirinya pi dan limit kanannya f(-pi^+) = -pi, sehingga deret Fourier konvergen ke (pi + (-pi))/2 = 0 (terbukti karena semua suku sin(n*pi) = 0!). Latihan: Jika f(x) = 0 pada (-2, 0) dan f(x) = 6 pada (0, 2) berperiode 4, tentukan nilai konvergensi deret Fourier-nya di x = 0 dan x = 2. Kunci: Di x = 0: (0 + 6)/2 = 3; di x = 2 (perluasan dari -2^+ = 0 dan 2^- = 6): (6 + 0)/2 = 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk ketidakkontinuan loncat berhingga (jump discontinuity).</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai langsung pada identitas deret bilangan Bab 20 Subbab A. Sumber: Kreyszig (2011), §11.1 Theorem 1; Boyce &amp; DiPrima (2012), §10.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai nilai fungsi di titik loncatan, padahal deretnya menuju rata-rata dua sisi.</p>

  </details>

  <details>
  <summary><h3>D. Kekonvergenan seragam pada selang tanpa loncatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa kekonvergenan lebih baik pada selang tanpa loncatan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selang tertutup tanpa loncatan</li>
    <li>Pendekatan menyeluruh</li>
    <li>Gejala dekat loncatan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret Fourier konvergen seragam (uniformly convergent) pada seluruh R apabila f kontinu di semua titik (termasuk menyambung kontinu di ujung +/-L sehingga f(-L) = f(L)) dan f' kontinu sepotong-sepotong; dalam kasus ini koefisien meluruh minimal secepat O(1/n^2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika f kontinu pada R, f(L) = f(-L), dan f' kontinu sepotong-sepotong, maka sum(|a_n| + |b_n|) konvergen dan S_N(x) -&gt; f(x) seragam (Uji M Weierstrass).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Gelombang segitiga f(x) = |x| pada [-pi, pi] memiliki f(-pi) = f(pi) = pi dan f' = +/-1 (kontinu sepotong-sepotong); koefisien kosinusnya berorde 1/n^2 sehingga konvergen seragam tanpa lonjakan Gibbs. Latihan: Apakah deret Fourier f(x) = x pada [-pi, pi] konvergen seragam pada seluruh R? Kunci: Tidak, karena perluasan periodiknya melompat dari +pi ke -pi di x = pi (tidak kontinu di titik ujung), sehingga koefisien hanya meluruh seperti 1/n.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konvergensi dalam norma L^2 untuk fungsi tak kontinu secara abstrak.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa fungsi kontinu bebas dari fenomena Gibbs (Bab 11). Sumber: Boyce &amp; DiPrima (2012), §10.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pendekatan selalu rapat di dekat loncatan seperti di tengah selang.</p>

  </details>

  <details>
  <summary><h3>E. Uji cepat sebelum memakai deret</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa kelayakan pemakaian deret Fourier dengan uji cepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan syarat</li>
    <li>Pemeriksaan titik loncatan</li>
    <li>Pemeriksaan paritas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji cepat pra-komputasi memeriksa keterbatasan integral, titik loncatan dalam (-L, L), serta kesamaan nilai ujung f(-L^+) dan f(L^-) untuk memprediksi laju peluruhan koefisien (1/n vs 1/n^2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek f(-L^+) = f(L^-) dan kekontinuan di (-L, L). 2. Jika ada loncatan, koefisien meluruh ~1/n dan nilai di loncatan adalah rata-rata kiri-kanan. 3. Jika kontinu di seluruh R tetapi ada sudut tajam, koefisien meluruh ~1/n^2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f(x) = x^2 pada [-pi, pi]: f(-pi) = f(pi) = pi^2 (sambungan mulus), ada sudut tajam di x = pi karena f'(pi^-) = 2*pi != f'(-pi^+) = -2*pi, sehingga koefisien meluruh ~1/n^2 (terbukti a_n = 4*(-1)^n/n^2). Latihan: Prediksi laju peluruhan koefisien (1/n atau 1/n^2) untuk f(x) = x^3 pada [-1, 1] yang diperluas periodik 2. Kunci: f(-1) = -1 != f(1) = 1 (ada loncatan periodik di x = +/-1), sehingga koefisien hanya meluruh seperti 1/n.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk peluruhan orde 1/n dan 1/n^2; turunan tingkat tinggi (1/n^3 dst) disinggung di Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 dan langsung memperdalam perilaku di titik loncatan pada Bab 7. Sumber: Kreyszig (2011), §11.1; Boyce &amp; DiPrima (2012), §10.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewati uji cepat lalu menemukan gejala aneh yang sebenarnya sudah diperkirakan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Perilaku Deret pada Titik Ketidaklanjutan</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan bersifat gejala dan pengukuran. Analisis lonjakan secara analitis diserahkan pada kajian lanjut.</p>

<p><strong>Catatan:</strong> Bab ini memusatkan perhatian pada titik tempat fungsi meloncat, tempat deret terpotong memperlihatkan gejala yang tidak muncul di selang kontinu.</p>

  <details>
  <summary><h3>A. Loncatan berhingga dan nilai deretnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan nilai deret di titik loncatan berhingga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Limit kiri dan kanan</li>
    <li>Rata-rata</li>
    <li>Nilai yang berbeda dari fungsi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Loncatan berhingga di x_0 sebesar Delta = f(x_0^+) - f(x_0^-) menyebabkan deret Fourier takhingga konvergen ke nilai tengah [f(x_0^+) + f(x_0^-)]/2, tepat di tengah celah vertikal loncatan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Besar loncatan: Delta = f(x_0^+) - f(x_0^-); nilai limit deret: S(x_0) = f(x_0^-) + Delta/2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada gelombang tangga f(x) = 2 untuk (-pi, 0) dan 8 untuk (0, pi), besar loncatan di x = 0 adalah Delta = 8 - 2 = 6, dan deret konvergen ke (2 + 8)/2 = 5. Latihan: Tentukan nilai deret Fourier di x = 0 dan x = pi untuk f(x) = e^x pada (-pi, pi) (periode 2*pi). Kunci: Di x = 0 fungsi kontinu, nilainya e^0 = 1; di x = pi ada loncatan antara e^pi dan e^-pi, sehingga nilainya (e^pi + e^-pi)/2 = cosh(pi).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau titik loncatan terisolasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 6 Subbab C dengan munculnya lonjakan jumlah parsial pada Subbab B. Sumber: Kreyszig (2011), §11.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap deret meloncat mengikuti fungsi sehingga nilainya didefinisikan sebagai nilai fungsi.</p>

  </details>

  <details>
  <summary><h3>B. Gejala lonjakan di dekat titik loncatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa deret terpotong melampaui nilai fungsi di dekat loncatan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Deret terpotong</li>
    <li>Nilai maksimum berlebih</li>
    <li>Sifat yang tidak hilang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Meskipun jumlah takhingga S(x_0) tepat di tengah loncatan, setiap jumlah parsial terhingga S_N(x) mengalami lonjakan berlebih (overshoot) di kedua sisi titik loncatan x_0 sebelum menyatu kembali ke kurva f(x).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Di sekitar x_0, nilai ekstrem S_N(x) melampaui f(x_0^+) dan turun di bawah f(x_0^-) akibat sifat berosilasi kernel Dirichlet D_N(t) = sin((N + 1/2)t) / (2 sin(t/2)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada gelombang persegi bernilai +/-1 (loncatan Delta = 2 di x = 0), S_5(x) mencapai puncak sekitar 1.18 (melampaui +1) tepat di sebelah kanan x = 0. Latihan: Mengapa lonjakan S_N(x) tidak terjadi pada gelombang segitiga f(x) = |x| di [-pi, pi]? Kunci: Karena gelombang segitiga kontinu di seluruh R (Delta = 0), sehingga deretnya konvergen seragam tanpa overshoot.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan bentuk integral kernel Dirichlet secara panjang.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar langsung pengukuran besar lonjakan pada Subbab C dan Bab 11. Sumber: Boyce &amp; DiPrima (2012), §10.3; Kreyszig (2011), §11.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap lonjakan dapat dihilangkan dengan menambah suku tanpa batas.</p>

  </details>

  <details>
  <summary><h3>C. Mengukur besar lonjakan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengukur besar lonjakan relatif terhadap tinggi loncatan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai puncak</li>
    <li>Tinggi loncatan</li>
    <li>Nisbah tetap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Besar lonjakan (overshoot) di dekat titik loncatan berbanding lurus dengan besar loncatan Delta = |f(x_0^+) - f(x_0^-)|, dengan proporsi limit tetap sekitar 8.95% (≈ 9%) dari total tinggi loncatan Delta.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Overshoot_limit ≈ 0.08949 * |f(x_0^+) - f(x_0^-)| di atas nilai atas dan di bawah nilai bawah (diukur lewat integral sinus (1/pi) int_0^pi (sin t)/t dt - 1/2 ≈ 0.08949).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk gelombang persegi dari -1 ke +1 (Delta = 2), lonjakan puncaknya mencapai 1 + 0.0895*(2) ≈ 1.179 (17.9% di atas 1, atau 8.95% dari tinggi loncatan total 2). Latihan: Jika fungsi melompat dari 0 ke 10 di x = 0, perkirakan puncak maksimum S_N(x) di dekat x = 0^+ untuk N besar. Kunci: Delta = 10, sehingga puncak sekitar 10 + 0.0895 * 10 ≈ 10.895.</p>
  <h4>Batas Cakupan</h4>
  <p>Nilai konstanta Wilbraham-Gibbs ~0.08949 dikutip sebagai hasil integral sinus baku.</p>
  <h4>Keterkaitan</h4>
  <p>Diperdalam secara numerik pada Bab 11 Subbab B-C. Sumber: Kreyszig (2011), §11.1; Dawkins, Paul's Online Math Notes.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira nisbah lonjakan bergantung pada jumlah suku sehingga hasilnya dianggap kesalahan hitung.</p>

  </details>

  <details>
  <summary><h3>D. Pengaruh jumlah suku pada penyempitan lonjakan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bagaimana lonjakan menyempit ketika jumlah suku ditambah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lebar lonjakan</li>
    <li>Titik yang terpengaruh</li>
    <li>Kesimpulan praktis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Saat jumlah suku N diperbesar, tinggi lonjakan tidak mengecil ke nol melainkan tetap ~9% dari Delta, tetapi letak puncak lonjakan semakin bergeser mendekati titik loncatan x_0 dengan jarak sebanding ~pi / N.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada gelombang persegi, puncak pertama S_N(x) muncul di x_puncak ≈ pi / (N + 1) (untuk S_N dengan harmonik hingga N), sehingga lebar pita lonjakan menyempit proporsional dengan 1/N.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada N = 10 puncak overshoot berada di sekitar x ≈ pi/11 ≈ 0.286; saat N = 100 puncak bergeser rapat ke x ≈ pi/101 ≈ 0.031, sementara tingginya tetap ≈ 1.179. Latihan: Jika pada N = 20 puncak lonjakan berjarak 0.15 dari titik loncatan, kira-kira di jarak berapa puncak itu berada saat N = 200? Kunci: Menyempit sekitar 10 kali lipat menjadi sekitar 0.015 dari titik loncatan.</p>
  <h4>Batas Cakupan</h4>
  <p>Menjelaskan konvergensi titik demi titik meski tidak konvergen seragam.</p>
  <h4>Keterkaitan</h4>
  <p>Menjawab paradoks bagaimana S_N tetap konvergen di setiap titik x != x_0. Sumber: Boyce &amp; DiPrima (2012), §10.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai deret terpotong untuk menaksir nilai tepat di dekat loncatan.</p>

  </details>

  <details>
  <summary><h3>E. Kapan lonjakan tidak menjadi masalah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai apakah lonjakan perlu diperhatikan pada suatu pemakaian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keperluan ketelitian</li>
    <li>Jarak dari loncatan</li>
    <li>Pemilihan jumlah suku</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lonjakan di dekat titik loncatan tidak mengganggu aplikasi yang hanya memakai integral fungsi (seperti energi Parseval pada Bab 10 atau perhitungan fluks rata-rata) atau pengamatan di titik yang jauh dari x_0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Karena lebar pita lonjakan menyusut seperti O(1/N), luas galat kuadrat integral_{-L}^L |f(x) - S_N(x)|^2 dx tetap menuju 0 saat N -&gt; infinity.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menghitung energi sinyal gelombang persegi dari S_10 hanya menyisakan galat energi ~2% karena pita lonjakan sangat sempit, sedangkan membaca nilai sesaat S_10(0.05) dekat loncatan memberi galat hampir 18%. Latihan: Apakah lonjakan Gibbs membatalkan keakuratan identitas Parseval? Kunci: Tidak, karena pita lonjakan menyempit menjadi ukuran nol dalam integral energi L^2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemfilteran/penghalusan (seperti jumlahan Cesaro/Fejer atau faktor Lanczos) tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 dan mengantar ekstensi setengah periode pada Bab 8. Sumber: Kreyszig (2011), §11.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai jumlah suku sangat besar untuk mengatasi lonjakan di titik yang sebenarnya jauh.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Ekstensi Ganjil dan Genap (Deret Setengah Periode)</h2></summary>

<p><strong>Batas bab:</strong> Fungsi dianggap ditentukan pada selang 0 sampai L. Pemilihan jenis ekstensi menentukan bentuk deret, dan pilihan itu bukan hasil perhitungan melainkan keputusan pemodelan.</p>

<p><strong>Catatan:</strong> Bab ini menunjukkan cara menguraikan fungsi yang hanya ditentukan pada setengah selang dengan memperpanjangnya secara ganjil atau genap, sehingga diperoleh deret sinus saja atau kosinus saja.</p>

  <details>
  <summary><h3>A. Mengapa ekstensi diperlukan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan alasan ekstensi setengah periode.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi pada setengah selang</li>
    <li>Kebutuhan periode penuh</li>
    <li>Kebebasan memilih</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam masalah fisika (seperti batang sepanjang [0, L]), fungsi f(x) sering hanya didefinisikan pada setengah selang [0, L]. Untuk mengekspresikannya sebagai deret Fourier pada [-L, L], f(x) diperluas secara artifisial ke [-L, 0) dengan cara genap atau ganjil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Diberikan f(x) pada [0, L], pilih ekstensi pada [-L, 0): ekstensi genap f_genap(-x) = f(x) atau ekstensi ganjil f_ganjil(-x) = -f(x) untuk x in (0, L].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Fungsi f(x) = x pada [0, 1] dapat diperluas genap menjadi |x| pada [-1, 1] (deret kosinus) atau diperluas ganjil menjadi x pada [-1, 1] (deret sinus). Latihan: Gambarkan secara kata-kata nilai ekstensi genap dan ganjil di x = -0.5 untuk f(x) = e^x pada [0, 1]. Kunci: Ekstensi genap di x = -0.5 bernilai e^0.5 ≈ 1.6487; ekstensi ganjil di x = -0.5 bernilai -e^0.5 ≈ -1.6487.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk selang awal [0, L]; ekstensi periodik langsung tanpa refleksi dibedakan sebagai periode penuh L.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan sifat simetri Bab 5 secara terbalik. Sumber: Kreyszig (2011), §11.2 Half-Range Expansions.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai deret periode penuh pada data setengah selang lalu mengisi kekosongan dengan tebakan sembarang.</p>

  </details>

  <details>
  <summary><h3>B. Ekstensi genap dan deret kosinus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun deret kosinus setengah periode.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perpanjangan genap</li>
    <li>Koefisien kosinus</li>
    <li>Faktor dua</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ekstensi genap menghasilkan deret kosinus setengah periode (half-range cosine series) yang hanya memuat a_0 dan suku cos(n*pi*x/L), dan sambungannya di x = 0 selalu kontinu (tanpa loncatan jika f kontinu di 0).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>f(x) ~ a_0 + sum_{n=1}^infinity a_n cos(n*pi*x/L), dengan a_0 = (1/L) integral_0^L f(x) dx dan a_n = (2/L) integral_0^L f(x) cos(n*pi*x/L) dx.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f(x) = x pada [0, pi] (L = pi): a_0 = pi/2, a_n = (2/pi) integral_0^pi x cos(nx) dx = 2*((-1)^n - 1)/(n^2 pi), sehingga x ~ pi/2 - (4/pi)*(cos x + cos(3x)/9 + ...). Latihan: Hitung a_0 dan a_1 deret kosinus setengah periode untuk f(x) = 1 pada [0, 2] (L = 2). Kunci: Karena fungsi konstan 1 sudah cocok dengan suku tetap, a_0 = (1/2) integral_0^2 1 dx = 1 dan semua a_n = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyertakan syarat batas Neumann (turunan nol) secara penuh karena PDB parsial menjadi milik cabang Persamaan Diferensial.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Subbab A dan dibandingkan dengan ekstensi ganjil pada Subbab C. Sumber: Kreyszig (2011), §11.2; Boyce &amp; DiPrima (2012), §10.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menggandakan integral sehingga seluruh koefisien menjadi separuh nilai yang benar.</p>

  </details>

  <details>
  <summary><h3>C. Ekstensi ganjil dan deret sinus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun deret sinus setengah periode.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perpanjangan ganjil</li>
    <li>Koefisien sinus</li>
    <li>Nilai nol di titik asal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ekstensi ganjil menghasilkan deret sinus setengah periode (half-range sine series) yang hanya memuat suku sin(n*pi*x/L); deret ini otomatis bernilai 0 di x = 0 dan x = L.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>f(x) ~ sum_{n=1}^infinity b_n sin(n*pi*x/L), dengan b_n = (2/L) integral_0^L f(x) sin(n*pi*x/L) dx.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f(x) = x pada [0, pi] (L = pi): b_n = (2/pi) integral_0^pi x sin(nx) dx = 2*(-1)^(n+1)/n, sehingga x ~ 2*(sin x - (1/2)sin 2x + (1/3)sin 3x - ...). Perhatikan bahwa di x = pi deretnya konvergen ke 0 (bukan pi). Latihan: Hitung b_1 dan b_2 deret sinus setengah periode untuk f(x) = 1 pada (0, 2) (L = 2). Kunci: b_n = (2/2) integral_0^2 1*sin(n*pi*x/2) dx = 2*(1 - (-1)^n)/(n*pi), jadi b_1 = 4/pi dan b_2 = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Bila f(0) != 0 atau f(L) != 0, ekstensi ganjil memicu loncatan dan fenomena Gibbs di titik ujung.</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan dengan Subbab B dan dibandingkan di Subbab E. Sumber: Kreyszig (2011), §11.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengharapkan deret sinus bernilai 1 di titik asal, padahal deretnya selalu nol di sana.</p>

  </details>

  <details>
  <summary><h3>D. Memilih jenis ekstensi sesuai keperluan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih jenis ekstensi berdasarkan perilaku yang diinginkan di titik ujung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perilaku di titik nol</li>
    <li>Perilaku di titik L</li>
    <li>Kemulusan hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan ekstensi genap atau ganjil bergantung pada perilaku fungsi di titik ujung x = 0 dan x = L serta kecepatan peluruhan koefisien yang diinginkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika f(0) != 0 atau f(L) != 0 dan diinginkan konvergensi seragam tanpa loncatan di ujung, pilih ekstensi genap; jika f(0) = f(L) = 0 (syarat batas terjepit/Dirichlet), pilih ekstensi ganjil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk profil suhu awal u(x) = 100 di [0, L], ekstensi genap memberi deret konstan 100 (1 suku!), sedangkan ekstensi ganjil memaksa loncatan di 0 dan L sehingga butuh ratusan suku sinus. Latihan: Untuk simpangan tali gitar f(x) = x(L - x) pada [0, L] yang ujungnya diam (f(0) = f(L) = 0), ekstensi mana yang lebih alami dan mengapa? Kunci: Ekstensi ganjil (deret sinus), karena secara fisis tiap suku sin(n*pi*x/L) otomatis nol di x = 0 dan x = L.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perluasan campuran (Dirichlet di satu ujung, Neumann di ujung lain).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi bagian dari peta keputusan pada Bab 15. Sumber: Kreyszig (2011), §11.2 &amp; §12.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih ekstensi hanya karena perhitungannya lebih mudah tanpa memeriksa perilaku di titik ujung.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan hasil kedua ekstensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan deret dari kedua ekstensi pada selang asalnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesamaan di dalam selang</li>
    <li>Perbedaan di luar selang</li>
    <li>Jumlah suku yang diperlukan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada fungsi yang sama di (0, L), deret kosinus dan deret sinus setengah periode menghasilkan nilai yang identik pada bagian dalam (0, L), tetapi berbeda pada titik ujung x = 0, x = L, dan memiliki laju konvergensi yang berbeda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Di x in (0, L): S_cos(x) = S_sin(x) = f(x) (bila kontinu); di x = 0 dan x = L: S_cos memberi f(0^+) dan f(L^-), sedangkan S_sin selalu memberi 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f(x) = x pada (0, pi), di x = pi/2 deret kosinus pi/2 - (4/pi)(cos(pi/2) + ...) = pi/2 dan deret sinus 2(1 - 0 - 1/3 + 0 + 1/5 - ...) = 2*(pi/4) = pi/2! Namun di x = pi, kosinus memberi pi sedangkan sinus memberi 0. Latihan: Pada selang (0, 1), bandingkan nilai deret kosinus dan deret sinus untuk f(x) = 1 - x di x = 0, x = 0.5, dan x = 1. Kunci: Di x = 0.5 keduanya konvergen ke 0.5; di x = 0 kosinus -&gt; 1 sedangkan sinus -&gt; 0; di x = 1 keduanya -&gt; 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membandingkan pada satu selang [0, L].</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat pemahaman tentang arti perluasan periodik. Sumber: Boyce &amp; DiPrima (2012), §10.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai deret di luar selang asal lalu mengira nilainya tetap benar.</p>

  </details>

  <details>
  <summary><h3>F. Menerapkan ekstensi pada data pengukuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan ekstensi setengah periode pada data yang hanya tersedia pada setengah selang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Data setengah selang</li>
    <li>Pilihan ekstensi</li>
    <li>Tafsiran hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada data pengukuran yang hanya direkam pada satu sisi (misalnya 0 &lt;= t &lt;= T), ekstensi genap atau ganjil memungkinkan pencerminan data secara numerik untuk membentuk sinyal periodik simetris pada [-T, T].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pasangkan setiap data (x_i, y_i) di (0, L) dengan (-x_i, y_i) untuk ekstensi genap atau (-x_i, -y_i) untuk ekstensi ganjil, lalu hitung integral koefisien dengan aturan Trapesium/Simpson pada [0, L].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Data tegangan pada t = [0, 1, 2] adalah [5, 3, 1]. Ekstensi genap pada [-2, 2] mencerminkan [1, 3, 5, 3, 1], dan a_0 = (1/2) T_2([0, 2]) = (1/2)*(0.5)*(5 + 2*3 + 1) = 3.0. Latihan: Dengan data sama [5, 3, 1] pada [0, 2], sebutkan nilai cerminan di t = -1 dan t = -2 jika dipakai ekstensi ganjil. Kunci: Di t = -1 nilainya -3, dan di t = -2 nilainya -1 (dengan catatan terjadi loncatan di t = 0 dari -5 ke +5).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memakai teknik pencerminan dan kuadratur dasar Buku 33.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan integrasi numerik Buku 33 dengan Bab 8 Buku 34. Sumber: Kreyszig (2011), §11.2 &amp; §11.9 (Catatan Aproksimasi Trigonometri).</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih ekstensi tanpa mempertimbangkan tafsiran fisis di luar selang data.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Perpindahan Sumbu Fungsi dan Pengaruhnya pada Deret</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada pergeseran titik awal selang. Perubahan skala sumbu sudah dibahas pada Bab 4 dan tidak diulang.</p>

<p><strong>Catatan:</strong> Bab ini membahas fungsi yang ditentukan pada selang tidak simetris, serta cara menyesuaikan rumus koefisien agar tetap dapat dipakai.</p>

  <details>
  <summary><h3>A. Selang tidak simetris dan akibatnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa selang tidak simetris menuntut penyesuaian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas a sampai b</li>
    <li>Titik tengah selang</li>
    <li>Rumus yang berubah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika fungsi berperiode 2L didefinisikan pada selang tak simetris [a, a + 2L] (seperti [0, 2L] atau [1, 5]), sifat simetri genap/ganjil terhadap x = 0 tidak langsung terlihat, namun integral koefisien tetap sah pada selang sepanjang satu periode mana pun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk f berperiode 2L pada [a, a + 2L]: a_0 = (1/(2L)) integral_a^{a+2L} f(x) dx; a_n = (1/L) integral_a^{a+2L} f(x) cos(n*pi*x/L) dx; b_n = (1/L) integral_a^{a+2L} f(x) sin(n*pi*x/L) dx.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Fungsi f(x) = x pada [0, 2] (periode T = 2, L = 1) berbeda total dengan f(x) = x pada [-1, 1]: pada [0, 2], nilai rata-ratanya a_0 = (1/2) integral_0^2 x dx = 1 != 0, sehingga bukan fungsi ganjil. Latihan: Tentukan L dan nilai a_0 untuk f(x) = x^2 pada selang [0, 2] dengan periode 2. Kunci: 2L = 2 -&gt; L = 1; a_0 = (1/2) integral_0^2 x^2 dx = (1/2)*(8/3) = 4/3.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau fungsi yang memang berperiode penuh 2L pada [a, a + 2L] (berbeda dari ekstensi setengah periode Bab 8).</p>
  <h4>Keterkaitan</h4>
  <p>Memulai pembahasan pergeseran sumbu di Bab 9. Sumber: Dawkins, Paul's Online Math Notes (Fourier Series); Kreyszig (2011), §11.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus selang simetris pada selang bergeser sehingga letak harmoniknya melenceng.</p>

  </details>

  <details>
  <summary><h3>B. Substitusi pergeseran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai substitusi pergeseran agar rumus lama dapat dipakai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peubah baru t</li>
    <li>Batas simetris</li>
    <li>Pengembalian peubah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Substitusi pergeseran t = x - c memindahkan selang [c - L, c + L] menjadi selang simetris [-L, L] di peubah t, yang sering menampakkan simetri ganjil atau genap tersembunyi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan t = x - c (x = t + c), g(t) = f(t + c) pada [-L, L]. Hitung deret g(t), lalu ganti t -&gt; x - c dan uraikan cos(n*pi*(x-c)/L) jika diinginkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f(x) = x pada [0, 2] (titik tengah c = 1, L = 1), substitusi t = x - 1 mengubah f(t + 1) = 1 + t pada [-1, 1]. Suku 1 memberi a_0 = 1 dan suku t (ganjil!) langsung memberi deret sinus dalam t: 1 + (2/pi) sum (-1)^(n+1)/n * sin(n*pi*(x - 1)). Latihan: Gunakan substitusi t = x - 2 untuk f(x) = (x - 2)^2 pada [0, 4] (L = 2). Kunci: Dalam t in [-2, 2], g(t) = t^2 (genap!), sehingga semua koefisien sin(n*pi*t/2) = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya pergeseran koordinat translasi linear satu dimensi.</p>
  <h4>Keterkaitan</h4>
  <p>Menyederhanakan perhitungan koefisien pada selang bergeser. Sumber: Kreyszig (2011), §11.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengembalikan peubah sehingga deret akhirnya masih dinyatakan dalam t.</p>

  </details>

  <details>
  <summary><h3>C. Pengaruh pergeseran pada suku tetap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bagaimana pergeseran mempengaruhi suku tetap deret.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai rata-rata fungsi</li>
    <li>Ketidakubahan rata-rata</li>
    <li>Perubahan bentuk deret</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menggeser grafik secara horizontal tidak mengubah nilai rata-rata satu periode a_0, sedangkan menggeser secara vertikal f(x) + C hanya menambahkan konstanta C pada a_0 tanpa mengubah a_n dan b_n (n &gt;= 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pergeseran horizontal f(x - x_0): a_0 tetap, energi harmonik ke-n (a_n^2 + b_n^2) tetap, hanya fase (perbandingan a_n dan b_n) yang berputar. Pergeseran vertikal f(x) + C: a_0_baru = a_0 + C.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Gelombang persegi bernilai 0 dan 2 (pergeseran vertikal +1 dari -1 dan +1) memiliki a_0 = 1 dan b_n tidak berubah (tetap 4/(n*pi) untuk n ganjil). Latihan: Jika f(x) = 3 + sin(x) digeser secara horizontal menjadi g(x) = f(x - pi/2), berapakah a_0, a_1, dan b_1 untuk g(x)? Kunci: g(x) = 3 + sin(x - pi/2) = 3 - cos(x), sehingga a_0 tetap 3, a_1 = -1, dan b_1 = 0 (energi harmonik ke-1 tetap a_1^2 + b_1^2 = 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya translasi murni tanpa perubahan skala.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan interpretasi energi tetap pada Bab 10. Sumber: Kreyszig (2011), §11.1-11.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah suku tetap setiap kali selang digeser sehingga rata-ratanya salah.</p>

  </details>

  <details>
  <summary><h3>D. Contoh fungsi pada selang bergeser</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung deret fungsi pada selang bergeser secara lengkap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi pada 0 sampai 2</li>
    <li>Suku tetap 1</li>
    <li>Koefisien kosinus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penerapan lengkap pada selang bergeser menggabungkan integrasi langsung pada [a, a + 2L] dengan verifikasi lewat substitusi pergeseran t = x - c.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung koefisien pada [0, 2L] memakai cos(n*pi*x/L) dan sin(n*pi*x/L), lalu periksa konvergensi di titik ujung dan titik tengah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f(x) = x pada [0, 2] (L = 1): a_0 = 1, a_n = integral_0^2 x cos(n*pi*x) dx = 0, b_n = integral_0^2 x sin(n*pi*x) dx = -2/(n*pi). Jadi f(x) ~ 1 - (2/pi) sum sin(n*pi*x)/n. Cek dengan Subbab B: sin(n*pi*(x-1)) = (-1)^n sin(n*pi*x), sehingga (-1)^(n+1)*(-1)^n = -1, hasil identik! Latihan: Tentukan nilai konvergensi deret f(x) = x pada [0, 2] tersebut di titik x = 0 dan x = 1. Kunci: Di x = 0 (loncatan dari 2 ke 0) deret konvergen ke (2+0)/2 = 1; di x = 1 (kontinu) konvergen ke 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Membatasi contoh pada fungsi polinomial derajat rendah pada [0, 2L].</p>
  <h4>Keterkaitan</h4>
  <p>Membuktikan konsistensi dua cara hitung dari Subbab A dan B. Sumber: Dawkins, Paul's Online Math Notes (Fourier Series).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung koefisien kosinus untuk fungsi yang sudah menjadi ganjil setelah pergeseran.</p>

  </details>

  <details>
  <summary><h3>E. Kesalahan lazim pada selang bergeser</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kekeliruan yang sering muncul pada selang bergeser.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas yang tertukar</li>
    <li>Titik tengah yang salah</li>
    <li>Argumen yang keliru</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan paling sering pada selang bergeser [0, 2L] adalah mengasumsikan simetri ganjil/genap terhadap x = 0 (menganggap f(x) = x pada [0, 2] ganjil sehingga a_0 = 0) atau keliru menentukan nilai L sebagai panjang selang penuh alih-alih setengah periode.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Wajib cek: L = (batas_atas - batas_bawah) / 2; hanya selang simetris [-L, L] yang boleh memakai aturan ganjil/genap Bab 5 secara langsung terhadap x = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk periode [0, 4], panjang periode T = 4 sehingga L = 2 (bukan L = 4!). Jika f(x) = x pada [0, 4], mengira f ganjil memberi a_0 = 0 padahal seharusnya a_0 = 2. Latihan: Temukan kesalahan pada perhitungan: 'f(x) = x^2 pada [0, 2] berperiode 2 adalah fungsi genap sehingga b_n = 0'. Kunci: Pada [0, 2] berperiode 2, perluasan periodiknya berbentuk gergaji miring dari 0 ke 4 yang TIDAK genap terhadap x = 0 (nilai di x = -0.5 adalah 1.5^2 = 2.25 != 0.25), sehingga b_n tidak nol.</p>
  <h4>Batas Cakupan</h4>
  <p>Menjadi peringatan khusus untuk selang tak simetris.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 dan melengkapi daftar kesalahan umum Bab 12. Sumber: Dawkins, Paul's Online Math Notes (Fourier Series).</p>
  <h4>Kesalahan umum</h4>
  <p>Mempertahankan argumen lama karena rumusnya sudah dihafal tanpa memeriksa selangnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Identitas Parseval dan Energi Sinyal</h2></summary>

<p><strong>Batas bab:</strong> Perhitungan dilakukan pada periode 2π. Tafsiran energi dipakai sebagai bahasa, tanpa pengembangan teori sinyal yang menjadi milik cabang lain.</p>

<p><strong>Catatan:</strong> Bab ini menyatakan identitas Parseval yang menghubungkan energi fungsi pada satu periode dengan jumlah kuadrat koefisiennya, lalu memakainya menjumlahkan deret bilangan.</p>

  <details>
  <summary><h3>A. Energi fungsi pada satu periode</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung energi fungsi pada satu periode.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integral kuadrat fungsi</li>
    <li>Pembagi periode</li>
    <li>Tafsiran rata-rata kuadrat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam teori sinyal dan ruang L^2, energi (rata-rata kuadrat) fungsi f pada satu periode [-L, L] didefinisikan sebagai integral_(-L)^L [f(x)]^2 dx (atau versi rata-ratanya (1/(2L)) integral_{-L}^L [f(x)]^2 dx).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>E_rata2 = (1/(2L)) integral_{-L}^L [f(x)]^2 dx; untuk periode 2*pi, E_rata2 = (1/(2*pi)) integral_{-pi}^pi [f(x)]^2 dx.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Gelombang persegi bernilai +1 pada (0, pi) dan -1 pada (-pi, 0) memiliki [f(x)]^2 = 1 di hampir semua titik, sehingga energi rata-ratanya (1/(2*pi)) integral_{-pi}^pi 1 dx = 1. Latihan: Hitung energi rata-rata (1/2) integral_{-1}^1 [f(x)]^2 dx untuk f(x) = x pada [-1, 1]. Kunci: (1/2) integral_{-1}^1 x^2 dx = (1/2)*(2/3) = 1/3.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk fungsi terintegralkan kuadrat (L^2) pada satu periode.</p>
  <h4>Keterkaitan</h4>
  <p>Memulai pembahasan teorema Parseval pada Bab 10. Sumber: Kreyszig (2011), §11.5 (Parseval's Identity).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengintegralkan fungsi, bukan kuadratnya, sehingga hasilnya selalu nol untuk fungsi ganjil.</p>

  </details>

  <details>
  <summary><h3>B. Identitas Parseval untuk periode 2π</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan identitas Parseval dan menerapkannya pada contoh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kuadrat suku tetap</li>
    <li>Jumlah kuadrat koefisien</li>
    <li>Faktor seperdua</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Identitas Parseval menyatakan bahwa energi rata-rata fungsi sama dengan jumlah kuadrat komponen koefisien Fourier-nya (teorema Pythagoras takhingga pada ruang fungsi ortogonal).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk periode 2*pi: (1/pi) integral_{-pi}^pi [f(x)]^2 dx = 2 a_0^2 + sum_{n=1}^infinity (a_n^2 + b_n^2) (setara (1/(2*pi)) integral_{-pi}^pi [f(x)]^2 dx = a_0^2 + (1/2) sum (a_n^2 + b_n^2)). Untuk periode 2L, ganti pi dengan L.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada gelombang persegi +/-1 (a_0=0, a_n=0, b_{2k+1} = 4/((2k+1)*pi)), ruas kiri = (1/pi)*(2*pi) = 2; ruas kanan = sum_{k=0}^infinity 16/((2k+1)^2 pi^2) = (16/pi^2)*(pi^2/8) = 2 (cocok!). Latihan: Terapkan identitas Parseval untuk f(x) = 3 + 4 cos(x) - 2 sin(2x) pada [-pi, pi] guna menghitung (1/pi) integral_{-pi}^pi [f(x)]^2 dx tanpa mengintegralkan. Kunci: 2*(3^2) + (4^2 + (-2)^2) = 18 + 16 + 4 = 38.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian kelengkapan basis trigonometri pada ruang L^2 tidak diturunkan penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alat hitung jumlah deret bilangan pada Subbab C. Sumber: Kreyszig (2011), §11.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa faktor seperdua pada jumlah kuadrat sehingga hasilnya dua kali terlalu besar.</p>

  </details>

  <details>
  <summary><h3>C. Menjumlahkan deret bilangan lewat Parseval</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai Parseval untuk memperoleh jumlah deret bilangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Koefisien yang diketahui</li>
    <li>Penyusunan persamaan</li>
    <li>Penyelesaian deret</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan memilih fungsi f(x) berderet Fourier diketahui lalu mengevaluasi kedua ruas identitas Parseval, jumlah eksak deret bilangan pangkat genap (seperti sum 1/n^2 dan sum 1/n^4) dapat diperoleh langsung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung integral ruas kiri (1/L) integral_{-L}^L [f(x)]^2 dx secara eksak. 2. Substitusikan rumus a_0, a_n, b_n ke ruas kanan. 3. Pecahkan nilai deret bilangan takhingga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f(x) = x pada [-pi, pi] (b_n = 2(-1)^(n+1)/n): ruas kiri = (1/pi) integral_{-pi}^pi x^2 dx = 2*pi^2/3; ruas kanan = sum_{n=1}^infinity 4/n^2. Membagi 4 memberi sum 1/n^2 = pi^2/6. Latihan: Gunakan deret f(x) = x^2 pada [-pi, pi] (a_0 = pi^2/3, a_n = 4(-1)^n/n^2) dan Parseval untuk membuktikan sum_{n=1}^infinity 1/n^4 = pi^4/90. Kunci: Ruas kiri = (1/pi) integral_{-pi}^pi x^4 dx = 2*pi^4/5; ruas kanan = 2*(pi^4/9) + sum 16/n^4; maka 16 sum 1/n^4 = (2/5 - 2/9)*pi^4 = (8/45)*pi^4, sehingga sum 1/n^4 = pi^4/90.</p>
  <h4>Batas Cakupan</h4>
  <p>Metode ini hanya menghasilkan jumlah deret berkoefisien kuadrat (pangkat genap).</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai kembali dalam latihan lintas topik Bab 20 Subbab B. Sumber: Kreyszig (2011), §11.5; Boyce &amp; DiPrima (2012), §10.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyusun persamaan dengan koefisien yang salah indeks sehingga deret yang diperoleh keliru.</p>

  </details>

  <details>
  <summary><h3>D. Tafsiran energi sebagai sebaran koefisien</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bagaimana energi tersebar pada harmonik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sebaran per harmonik</li>
    <li>Harmonik dominan</li>
    <li>Penjumlahan seluruh harmonik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap suku (a_n^2 + b_n^2) dalam identitas Parseval menunjukkan porsi energi yang dibawa oleh harmonik ke-n, sehingga memungkinkan kita mengukur berapa persen energi sinyal yang tertangkap oleh N harmonik pertama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Fraksi energi N harmonik pertama: R_N = [2 a_0^2 + sum_{n=1}^N (a_n^2 + b_n^2)] / [(1/L) integral_{-L}^L f(x)^2 dx].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada gelombang persegi +/-1, harmonik ke-1 saja (b_1 = 4/pi) sudah membawa energi (16/pi^2)/2 = 8/pi^2 ≈ 81.06% dari total energi sinyal; dengan harmonik ke-1 dan ke-3 tercapai 81.06% + 9.01% = 90.07%! Latihan: Hitung persentase energi pada suku harmonik pertama (n = 1) untuk f(x) = x pada [-pi, pi] (b_1 = 2, total energi (1/pi) int x^2 dx = 2*pi^2/3). Kunci: b_1^2 / (2*pi^2/3) = 4 / (2*pi^2/3) = 6 / pi^2 ≈ 60.79%.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau sebaran energi diskret pada frekuensi harmonik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar langsung analisis spektrum pada Bab 17. Sumber: Kreyszig (2011), §11.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira harmonik pertama selalu menyumbang seluruh energi.</p>

  </details>

  <details>
  <summary><h3>E. Memakai Parseval sebagai pemeriksaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai Parseval untuk memeriksa kebenaran koefisien hasil hitung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesamaan dua ruas</li>
    <li>Penyimpangan kecil</li>
    <li>Penelusuran kesalahan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Identitas Parseval berfungsi sebagai uji kesalahan numerik atau aljabar yang kuat: jika jumlah kuadrat koefisien terhitung melebihi total energi integral [f(x)]^2, pasti ada koefisien yang salah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji ketidaksamaan Bessel (berlaku untuk N terhingga): 2 a_0^2 + sum_{n=1}^N (a_n^2 + b_n^2) &lt;= (1/L) integral_{-L}^L [f(x)]^2 dx.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f(x) = x pada [-1, 1], (1/1) integral_{-1}^1 x^2 dx = 2/3 ≈ 0.6667. Jika hasil hitung memberi b_1 = 1 (b_1^2 = 1 &gt; 0.6667), ketidaksamaan Bessel langsung mendeteksi kesalahan hitung (seharusnya b_1 = 2/pi ≈ 0.6366, b_1^2 ≈ 0.4053 &lt;= 0.6667). Latihan: Apakah mungkin suatu fungsi memiliki energi total (1/pi) int f^2 dx = 5, sementara a_0 = 2 dan b_1 = 1? Kunci: Tidak mungkin, karena 2*a_0^2 + b_1^2 = 2*(4) + 1 = 9 &gt; 5, melanggar ketidaksamaan Bessel.</p>
  <h4>Batas Cakupan</h4>
  <p>Ketidaksamaan Bessel tidak memeriksa tanda (+/-) koefisien karena semua koefisien dikuadratkan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 dan melengkapi teknik verifikasi koefisien Bab 12. Sumber: Kreyszig (2011), §11.5 Bessel's Inequality.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan selisih besar karena dianggap kesalahan pembulatan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Fenomena Gibbs pada Pendekatan Deret Terpotong</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan bersifat pengukuran dan penafsiran. Penurunan nilai lonjakan secara analitis tidak dilakukan.</p>

<p><strong>Catatan:</strong> Bab ini menelaah lonjakan yang muncul ketika deret Fourier terpotong dipakai mendekati fungsi berloncatan, beserta akibat praktisnya.</p>

  <details>
  <summary><h3>A. Apa yang dimaksud fenomena Gibbs</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan apa yang dimaksud fenomena Gibbs dan kapan gejalanya muncul.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lonjakan di dekat loncatan</li>
    <li>Deret terpotong</li>
    <li>Tidak hilang dengan menambah suku</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fenomena Gibbs adalah munculnya lonjakan berlebih (overshoot) sekitar 8.95% dari tinggi loncatan Delta di kedua sisi ketidakkontinuan loncat pada jumlah parsial deret Fourier S_N(x) yang tidak menghilang saat N -&gt; infinity.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>lim_{N-&gt;infinity} maks S_N(x) = f(x_0^+) + 0.08949 * |f(x_0^+) - f(x_0^-)| (dan simetris di bawah f(x_0^-)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada gelombang persegi bernilai 0 dan 1 (Delta = 1), puncak S_N di sebelah kanan x = 0 mendekati 1.0895 meski N dinaikkan dari 50 ke 5000. Latihan: Mengapa fenomena Gibbs disebut kegagalan konvergensi seragam, bukan kegagalan konvergensi titik demi titik? Kunci: Karena di setiap titik tetap x != x_0, S_N(x) tetap konvergen ke f(x), tetapi sup_x |S_N(x) - f(x)| tidak menuju nol.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas fenomena Gibbs satu dimensi pada loncatan terisolasi.</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam pengamatan Bab 7 Subbab B-D secara kuantitatif. Sumber: Kreyszig (2011), §11.1; Boyce &amp; DiPrima (2012), §10.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap lonjakan sebagai kesalahan perhitungan yang dapat dihilangkan.</p>

  </details>

  <details>
  <summary><h3>B. Mengukur lonjakan pada beberapa jumlah suku</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tabel lonjakan untuk beberapa jumlah suku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah suku</li>
    <li>Nilai puncak</li>
    <li>Lebar lonjakan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mengukur lonjakan pada beberapa jumlah suku terhingga (misalnya N = 1, 3, 9, 25) pada gelombang persegi menunjukkan bagaimana puncak overshoot menyempit mendekati titik loncatan sekaligus menstabilkan amplitudo lonjakannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk gelombang persegi S_M(x) = (4/pi) sum_{k=0}^{M-1} sin((2k+1)x)/(2k+1), titik ekstrem pertama muncul di x_1 = pi / (2M).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk M = 1 (hanya sin x): puncak di x = pi/2 adalah 4/pi ≈ 1.2732 (lebih tinggi dari batas limit 1.1790!). Untuk M = 3 (harmonik 1,3,5): puncak pertama di x = pi/6 memberi (4/pi)*(0.5 + 1/3 + 0.5/5) = (4/pi)*(0.9333) ≈ 1.1884. Latihan: Hitung letak dan tinggi puncak pertama gelombang persegi S_M untuk M = 2 (dua suku ganjil: sin x + (1/3) sin 3x). Kunci: Letak di x = pi/4; S_2(pi/4) = (4/pi)*(sqrt(2)/2 + (1/3)*sqrt(2)/2) = (4/pi)*(2 sqrt(2)/3) ≈ 1.2004.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan eksak difokuskan pada gelombang persegi ganjil.</p>
  <h4>Keterkaitan</h4>
  <p>Mengonfirmasi secara hitung rumus pergeseran lokasi puncak Bab 7 Subbab D. Sumber: Boyce &amp; DiPrima (2012), §10.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur puncak pada jarak yang terlalu jauh sehingga lonjakannya tidak terlihat.</p>

  </details>

  <details>
  <summary><h3>C. Batas nilai lonjakan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan batas nilai lonjakan relatif terhadap tinggi loncatan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nisbah tetap</li>
    <li>Kira-kira 1,179</li>
    <li>Tidak bergantung jumlah suku</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas nilai lonjakan Gibbs berasal dari limit integral sinus Dirichlet: G = (2/pi) integral_0^pi (sin t)/t dt ≈ 1.17898, yang berarti puncak melampaui nilai satu sisi sebesar (G - 1)/2 ≈ 0.08949 atau ~9% dari loncatan total Delta.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tinggi puncak = nilai_sisi + 0.08949 * |f(x_0^+) - f(x_0^-)|.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika gelombang persegi berayun dari -5 ke +5 (Delta = 10), lonjakan di atas +5 mencapai 5 + 0.08949*10 ≈ 5.895 dan lembah di bawah -5 mencapai -5.895. Latihan: Suatu sinyal tangga melompat dari 2 V ke 12 V. Berapa tegangan puncak teratas akibat fenomena Gibbs untuk N sangat besar? Kunci: Delta = 10 V; puncak = 12 + 0.08949*10 ≈ 12.895 V.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penurunan integral Si(pi) dengan kuadratur (dibahas di Buku 33).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi acuan numerik saat membaca grafik sinyal terpotong di Bab 21. Sumber: Kreyszig (2011), §11.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap nisbah lonjakan bergantung pada jumlah suku yang dipakai.</p>

  </details>

  <details>
  <summary><h3>D. Akibat praktis pada penaksiran nilai</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan akibat lonjakan pada penaksiran nilai fungsi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik dekat loncatan</li>
    <li>Kelebihan taksiran</li>
    <li>Pilihan jumlah suku</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Secara praktis, penaksiran nilai fungsi menggunakan S_N(x) di dalam jendela jarak |x - x_0| &lt; pi/N dari titik loncatan tidak boleh diandalkan karena tercemar osilasi Gibbs hingga 9% dari loncatan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hindari evaluasi S_N(x) pada jarak &lt; 2*pi/N dari ketidakkontinuan; jika harus mengevaluasi dekat x_0, naikkan N sehingga |x - x_0| &gt;&gt; pi/N.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika titik uji berjarak 0.05 dari loncatan x = 0, memakai N = 20 memberi pi/20 ≈ 0.157 &gt; 0.05 sehingga titik uji berada tepat di zona lonjakan; memilih N = 200 (pi/200 ≈ 0.0157 &lt; 0.05) mendorong lonjakan keluar dari titik uji. Latihan: Tentukan N minimum agar zona lonjakan utama pi/N berada lebih dekat dari 0.01 radian dari titik loncatan. Kunci: pi/N &lt; 0.01 -&gt; N &gt; 100*pi ≈ 314.16, jadi minimal N = 315.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode jendela (windowing/Hann/Hamming) dari pemrosesan sinyal.</p>
  <h4>Keterkaitan</h4>
  <p>Mengantisipasi kesalahan interpretasi nilai S_N pada Bab 15 dan Bab 21. Sumber: Kreyszig (2011), §11.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai deret terpotong untuk menaksir nilai tepat di dekat loncatan lalu menyalahkan rumus koefisien.</p>

  </details>

  <details>
  <summary><h3>E. Membedakan lonjakan dari kesalahan koefisien</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan lonjakan Gibbs dari kesalahan perhitungan koefisien.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola lonjakan</li>
    <li>Penyimpangan menyeluruh</li>
    <li>Pemeriksaan Parseval</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lonjakan akibat fenomena Gibbs selalu terlokalisasi di tepi loncatan dan menyempit ~1/N, sedangkan kesalahan koefisien menghasilkan penyimpangan global di seluruh selang [-L, L] bahkan di titik yang jauh dari loncatan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji pembeda: hitung S_N di titik tengah kontinu yang jauh dari loncatan (mis. x = L/2) dan cek ketidaksamaan Bessel; jika di x = L/2 jauh meleset saat N naik, kesalahan ada pada rumus koefisien.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada gelombang persegi +/-1, S_10(pi/2) = (4/pi)*(1 - 1/3 + 1/5 - 1/7 + 1/9) ≈ 1.063 dan S_20 mendekati 1.000; jika hasilnya justru 0.50 di pi/2, berarti koefisiennya salah faktor 2. Latihan: Di dekat x = 0 terlihat S_50(0.03) = 1.17 pada gelombang persegi +/-1, sedangkan S_50(1.5) = 0.998. Apakah ini fenomena Gibbs atau kesalahan koefisien? Kunci: Fenomena Gibbs, karena penyimpangan ~17% hanya muncul sangat dekat x = 0 (pi/50 ≈ 0.06) sedangkan di titik jauh x = 1.5 nilainya sudah akurat ~1.</p>
  <h4>Batas Cakupan</h4>
  <p>Diagnosis bersifat kualitatif dan titik-uji.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 dan langsung masuk ke daftar kesalahan umum Bab 12. Sumber: Boyce &amp; DiPrima (2012), §10.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah nilai koefisien untuk menghilangkan lonjakan sehingga deretnya justru salah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan Umum Deret Fourier</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan bersifat pemeriksaan praktis. Setiap kekeliruan ditampilkan dengan contoh hitung yang memperlihatkan akibatnya.</p>

<p><strong>Catatan:</strong> Bab ini mengumpulkan kekeliruan yang paling sering muncul pada perhitungan deret Fourier, mulai dari periode yang keliru sampai penulisan deret yang tidak lengkap.</p>

  <details>
  <summary><h3>A. Salah menentukan periode</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan periode fungsi dengan benar sebelum menghitung koefisien.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Panjang satu gelombang penuh</li>
    <li>Batas integral</li>
    <li>Pembagi koefisien</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Salah menentukan setengah periode L (misalnya memakai L = T alih-alih L = T/2) menggeser seluruh frekuensi harmonik n*pi*x/L menjadi keliru dua kali lipat atau setengahnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu hitung T = x_akhir - x_awal terlebih dahulu, lalu tetapkan L = T / 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk fungsi berperiode pada [0, 6], T = 6 sehingga L = 3 dan basisnya cos(n*pi*x/3), bukan cos(n*pi*x/6). Latihan: Tentukan L yang benar untuk fungsi berperiode pada [-5, 5] dan untuk fungsi pada [2, 10]. Kunci: Untuk [-5, 5], T = 10 -&gt; L = 5; untuk [2, 10], T = 8 -&gt; L = 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada satu periode dasar T = 2L.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat Bab 4 Subbab A dan Bab 9 Subbab E. Sumber: Dawkins, Paul's Online Math Notes (Fourier Series).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil setengah panjang grafik sebagai periode sehingga harmoniknya terlalu rapat.</p>

  </details>

  <details>
  <summary><h3>B. Memakai batas integral yang tidak sesuai periode</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memasang batas integral yang tepat untuk periode yang dipilih.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas selebar satu periode</li>
    <li>Selang simetris</li>
    <li>Kesetaraan hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Memakai batas integral [-pi, pi] ketika fungsi berperiode 2L != 2*pi, atau memakai [0, L] tanpa faktor pengali 2 pada fungsi tanpa simetri, menghasilkan koefisien yang keliru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan panjang selang integrasi tepat 2L (misalnya [-L, L] atau [a, a + 2L]), dan pengali luarnya tepat 1/(2L) untuk a_0 serta 1/L untuk a_n, b_n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika fungsi berperiode T = 4 didefinisikan sebagai x pada [0, 4], menghitung a_0 dengan (1/2) integral_0^2 x dx salah batas; yang benar adalah (1/4) integral_0^4 x dx = 2. Latihan: Perbaiki rumus b_n untuk f(x) = e^x pada [0, 6] (periode 6): tertulis b_n = (1/6) integral_0^6 e^x sin(n*pi*x/6) dx. Kunci: T = 6 sehingga L = 3; rumus yang benar adalah b_n = (1/3) integral_0^6 e^x sin(n*pi*x/3) dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memeriksa batas integral satu dimensi.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Subbab A dalam rangkaian pemeriksaan kesalahan Bab 12. Sumber: Kreyszig (2011), §11.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai batas 0 sampai π untuk fungsi berperiode 2π lalu mengira hasilnya sudah benar.</p>

  </details>

  <details>
  <summary><h3>C. Lupa faktor seperdua pada suku tetap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menempatkan faktor seperdua pada suku tetap secara benar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus suku tetap</li>
    <li>Bentuk deret</li>
    <li>Pemeriksaan rata-rata</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam literatur terdapat dua konvensi suku tetap: f ~ a_0 + sum(...) dengan a_0 = (1/(2L)) int f dx, dan f ~ a_0/2 + sum(...) dengan a_0 = (1/L) int f dx. Mencampur rumus konvensi satu dengan deret konvensi lain membuat suku tetap salah faktor 2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan pasangan yang konsisten: [suku tetap = a_0, pembagi = 2L] ATAU [suku tetap = a_0/2, pembagi = L].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f(x) = 4 (konstan), nilai rata-rata harus 4. Dengan pembagi 2L: a_0 = (1/(2L))(4*2L) = 4, lalu ditulis 4 + 0. Jika ditulis a_0/2 = 2 + 0, hasilnya salah faktor 2! Latihan: Jika suatu buku mendefinisikan a_0 = (1/pi) integral_{-pi}^pi f(x) dx dan diperoleh a_0 = 6, berapa suku tetap yang harus ditulis di depan deret Fourier? Kunci: a_0/2 = 6/2 = 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Menegaskan konsistensi konvensi di seluruh Buku 34.</p>
  <h4>Keterkaitan</h4>
  <p>Menjawab kebingungan umum saat membandingkan Kreyszig (a_0) dengan sebagian buku teks lain (a_0/2). Sumber: Kreyszig (2011), §11.1; Boyce &amp; DiPrima (2012), §10.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis suku tetap penuh di depan deret sehingga seluruh nilai deret menjadi dua kali terlalu besar.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung koefisien untuk fungsi yang seharusnya nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghindari perhitungan koefisien yang seharusnya nol karena paritas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan paritas</li>
    <li>Penghematan kerja</li>
    <li>Pemeriksaan hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menghitung b_n untuk fungsi genap atau a_0, a_n untuk fungsi ganjil tanpa memanfaatkan simetri membuang waktu dan sering memicu kesalahan tanda aljabar saat integrasi parsial.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum menulis integral, uji f(-x) = f(x) atau f(-x) = -f(x) pada selang simetris [-L, L] dan nolkan koefisien yang gugur secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f(x) = x cos(x) pada [-pi, pi], f(-x) = -x cos(-x) = -f(x) (ganjil!), sehingga a_0 = a_n = 0 langsung tanpa integrasi parsial. Latihan: Apakah fungsi f(x) = |x| sin(x) pada [-pi, pi] genap atau ganjil, dan koefisien mana yang otomatis nol? Kunci: |x| genap dan sin(x) ganjil, sehingga hasil kalinya ganjil; otomatis a_0 = 0 dan seluruh a_n = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku pada selang simetris [-L, L].</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 5 ke efisiensi latihan Bab 13. Sumber: Kreyszig (2011), §11.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung koefisien yang seharusnya nol lalu memaksakan hasilnya menjadi nol.</p>

  </details>

  <details>
  <summary><h3>E. Menulis deret tanpa suku yang lengkap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan deret lengkap beserta tanda kurung dan faktor di luarnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktor bersama</li>
    <li>Tanda kurung</li>
    <li>Indeks yang benar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan penulisan akhir terjadi ketika koefisien khusus seperti n = 1 terpisah akibat penyebut (n^2 - 1), atau ketika menulis rumus umum suku ganjil saja tanpa memverifikasi kasus n genap atau n = 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika penyebut rumus umum mengandung (n - k) atau (n^2 - k^2), hitung koefisien indeks n = k secara terpisah langsung dari integral aslinya!</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat menghitung a_n untuk f(x) = cos(x) pada ekstensi atau f(x) = sin(x) pada [0, pi], rumus umum b_n = (2/pi) int_0^pi sin(x) sin(nx) dx menghasilkan penyebut (1 - n^2) yang bernilai 0/0 pada n = 1! Nilai n = 1 wajib dihitung terpisah: b_1 = (2/pi) int_0^pi sin^2(x) dx = 1. Latihan: Hitung a_1 secara terpisah untuk deret kosinus setengah periode f(x) = cos(x) pada [0, pi]. Kunci: Dari integral langsung, a_1 = (2/pi) int_0^pi cos^2(x) dx = 1 (sedangkan semua a_n untuk n != 1 bernilai 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Menjadi aturan cek wajib pada fungsi yang mengandung suku trigonometri dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 sebelum masuk ke latihan intensif Bab 13. Sumber: Dawkins, Paul's Online Math Notes (Fourier Series).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengeluarkan faktor bersama hanya dari suku pertama sehingga sukunya tidak seimbang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan Menghitung Koefisien Fourier</h2></summary>

<p><strong>Batas bab:</strong> Semua soal dikerjakan pada periode 2π kecuali dinyatakan lain. Penyelesaian dituntut menyertakan bentuk deret akhir, bukan hanya koefisien.</p>

<p><strong>Catatan:</strong> Bab ini melatih perhitungan koefisien secara berjenjang, dari fungsi linear dan kuadrat sampai gelombang berpotongan yang menuntut pemecahan integral menjadi dua bagian.</p>

  <details>
  <summary><h3>A. Latihan fungsi linear</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung koefisien deret untuk fungsi linear pada selang simetris.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi ganjil</li>
    <li>Integrasi bagian demi bagian</li>
    <li>Koefisien 2(−1)ⁿ⁺¹/n</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan fungsi linear f(x) = ax + b pada [-L, L] atau [0, 2L] menguji penerapan integrasi parsial satu tahap serta pemisahan bagian konstan b ke suku tetap a_0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>integral x sin(n*pi*x/L) dx = -(L/(n*pi)) x cos(n*pi*x/L) + (L/(n*pi))^2 sin(n*pi*x/L).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f(x) = 3x + 2 pada [-1, 1] (L = 1): bagian konstan memberi a_0 = 2, bagian 3x ganjil sehingga a_n = 0 dan b_n = 2 integral_0^1 3x sin(n*pi*x) dx = 6*(-1)^(n+1)/(n*pi). Latihan: Hitung deret Fourier untuk f(x) = 2x - 1 pada [-pi, pi]. Kunci: a_0 = -1, a_n = 0, b_n = 4*(-1)^(n+1)/n, sehingga f(x) ~ -1 + 4 sum_{n=1}^infinity ((-1)^(n+1)/n) sin(nx).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada fungsi linear sepotong.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 3-5 dalam latihan bertahap. Sumber: Kreyszig (2011), §11.1-11.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai tanda yang seragam untuk semua indeks sehingga deretnya tidak berselang-seling.</p>

  </details>

  <details>
  <summary><h3>B. Latihan fungsi kuadrat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung koefisien deret untuk fungsi kuadrat pada selang simetris.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi genap</li>
    <li>Suku tetap 2π²/3</li>
    <li>Koefisien 4(−1)ⁿ/n²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan fungsi kuadrat f(x) = ax^2 + bx + c pada [-L, L] melatih integrasi parsial dua kali (atau metode tabular) serta pencatatan penyusutan koefisien 1/n^2 jika sambungannya kontinu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>integral x^2 cos(n*pi*x/L) dx = x^2 (L/(n*pi)) sin(...) + 2x (L/(n*pi))^2 cos(...) - 2 (L/(n*pi))^3 sin(...).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f(x) = 1 - x^2 pada [-1, 1] (genap, L=1): a_0 = 1 - 1/3 = 2/3, b_n = 0, a_n = 2 integral_0^1 (1 - x^2) cos(n*pi*x) dx = 4*(-1)^(n+1)/(n^2 pi^2). Latihan: Hitung koefisien a_0 dan a_n untuk f(x) = x^2 pada [-2, 2] (L = 2). Kunci: a_0 = (1/2) integral_0^2 x^2 dx = 4/3; a_n = (2/2) integral_0^2 x^2 cos(n*pi*x/2) dx = 16*(-1)^n / (n^2 pi^2); b_n = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Polinomial paling tinggi derajat 2 pada selang simetris.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Subbab A ke tingkat integrasi parsial dua tahap. Sumber: Kreyszig (2011), §11.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan integrasi kedua kali sehingga koefisiennya mengandung pangkat yang salah.</p>

  </details>

  <details>
  <summary><h3>C. Latihan fungsi yang bernilai berbeda pada dua selang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah integral untuk fungsi yang rumusnya berbeda pada dua bagian selang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemecahan batas</li>
    <li>Dua integral</li>
    <li>Pemeriksaan suku tetap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi sepotong-sepotong (piecewise) yang bernilai berbeda pada dua atau tiga subselang dalam [-L, L] dihitung dengan memecah integral koefisien sesuai batas subselangnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>integral_{-L}^L f(x) g_n(x) dx = integral_{-L}^c f_1(x) g_n(x) dx + integral_c^L f_2(x) g_n(x) dx.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika f(x) = 0 pada [-pi, 0] dan f(x) = x pada [0, pi]: a_0 = (1/(2*pi)) integral_0^pi x dx = pi/4; a_n = (1/pi) integral_0^pi x cos(nx) dx = ((-1)^n - 1)/(n^2 pi); b_n = (1/pi) integral_0^pi x sin(nx) dx = (-1)^(n+1)/n. Latihan: Hitung a_0 dan a_1 untuk f(x) = 0 pada [-1, 0] dan f(x) = 2 pada [0, 1] (L = 1). Kunci: a_0 = (1/2) integral_0^1 2 dx = 1; a_1 = integral_0^1 2 cos(pi*x) dx = 0 (bahkan semua a_n = 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Maksimal 2-3 subselang dalam satu periode.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji pemecahan integral tanpa asumsi simetri keliru. Sumber: Dawkins, Paul's Online Math Notes (Fourier Series).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai satu rumus untuk seluruh selang sehingga bagian lain fungsi terabaikan.</p>

  </details>

  <details>
  <summary><h3>D. Latihan gelombang persegi dan gigi gergaji</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung koefisien dua gelombang baku dan membandingkan deretnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Koefisien ganjil</li>
    <li>Deret sinus</li>
    <li>Perbandingan bentuk</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gelombang persegi dan gelombang gigi gergaji merupakan sinyal acuan paling umum: gelombang persegi hanya memuat harmonik ganjil beramplitudo ~1/n, sedangkan gigi gergaji memuat semua harmonik n &gt;= 1 beramplitudo ~1/n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persegi +/-A pada [-L, L]: (4A/pi) sum_{k=0}^infinity sin((2k+1)*pi*x/L)/(2k+1). Gigi gergaji A*(x/L) pada [-L, L]: (2A/pi) sum_{n=1}^infinity ((-1)^(n+1)/n) sin(n*pi*x/L).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk gigi gergaji amplitudo A = 3 dengan periode T = 4 (L = 2), f(x) = 1.5 x pada (-2, 2) memiliki deret (6/pi)*(sin(pi*x/2) - (1/2)sin(pi*x) + (1/3)sin(3*pi*x/2) - ...). Latihan: Tulis tiga suku tak nol pertama deret Fourier gelombang persegi bernilai -4 pada (-2, 0) dan +4 pada (0, 2). Kunci: (16/pi)*[sin(pi*x/2) + (1/3)sin(3*pi*x/2) + (1/5)sin(5*pi*x/2)].</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya bentuk standar terpusat di nol.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai langsung pada analisis spektrum Bab 17 dan studi kasus Bab 21. Sumber: Kreyszig (2011), §11.1-11.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan harmonik genap pada gelombang persegi sehingga deretnya keliru.</p>

  </details>

  <details>
  <summary><h3>E. Latihan membaca hasil dan memeriksanya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa hasil koefisien dengan paritas dan nilai di satu titik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan paritas</li>
    <li>Nilai di titik nol</li>
    <li>Kesesuaian tanda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan hasil latihan Bab 13 memadukan tiga uji: uji simetri (Bab 5F), uji nilai di titik kontinu/loncatan (Bab 6B-C), serta uji energi Parseval/Bessel (Bab 10E).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek simetri suku yang muncul. 2. Evaluasi S_3(x_0) di 1-2 titik kunci. 3. Pastikan jumlah kuadrat koefisien &lt;= energi total.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada f(x) = 0 di [-pi, 0] dan x di [0, pi] (Subbab C), di x = 0 loncatannya 0 sehingga S(0) harus 0; cek S(0) = pi/4 + sum ((-1)^n - 1)/(n^2 pi) = pi/4 - (2/pi)*(pi^2/8) = 0 (terbukti!). Latihan: Gunakan nilai di x = pi/2 untuk memverifikasi tiga suku pertama deret gigi gergaji f(x) = x pada [-pi, pi] (b_n = 2(-1)^(n+1)/n). Kunci: f(pi/2) = pi/2 ≈ 1.5708; S_3(pi/2) = 2*(1 - 0 - 1/3) = 4/3 ≈ 1.3333 (dan S_5 memberi 2*(1 - 1/3 + 1/5) = 26/15 ≈ 1.7333, mengapit 1.5708).</p>
  <h4>Batas Cakupan</h4>
  <p>Verifikasi numerik menggunakan 3-5 suku pertama.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 dan berlanjut ke latihan konvergensi Bab 14. Sumber: Kreyszig (2011), §11.1 &amp; §11.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa hasil pada titik loncatan sehingga nilai pembandingnya keliru.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan Terpadu Konvergensi dan Ekstensi</h2></summary>

<p><strong>Batas bab:</strong> Soal dikerjakan pada periode 2π atau periode 2L yang dinyatakan pada tiap butir. Penyelesaian menuntut alasan pemilihan ekstensi, bukan hanya hasil koefisien.</p>

<p><strong>Catatan:</strong> Bab ini menggabungkan syarat kekonvergenan, nilai deret di titik loncatan, dan ekstensi setengah periode dalam rangkaian soal yang menuntut keputusan sebelum perhitungan.</p>

  <details>
  <summary><h3>A. Latihan memeriksa syarat kekonvergenan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa syarat Dirichlet pada beberapa fungsi dan menyimpulkan kekonvergenannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi terbatas</li>
    <li>Jumlah loncatan</li>
    <li>Kesimpulan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan pemeriksaan syarat kekonvergenan menguji tiga syarat Dirichlet dan menentukan apakah konvergensi bersifat titik demi titik saja atau seragam pada R.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa integral |f(x)|, jumlah dan besar loncatan dalam (-L, L) serta di +/-L (f(-L^+) vs f(L^-)), dan banyaknya ekstrem lokal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = |sin(x)| pada [-pi, pi] memenuhi syarat Dirichlet dan f(-pi) = f(pi) = 0 serta f' kontinu sepotong-sepotong, sehingga deretnya konvergen seragam di R. Latihan: Tentukan apakah deret Fourier f(x) = cos(x/2) pada [-pi, pi] konvergen seragam pada R. Kunci: Ya, karena f(-pi) = cos(-pi/2) = 0 dan f(pi) = cos(pi/2) = 0 (menyambung kontinu di ujung) dan f' kontinu pada [-pi, pi].</p>
  <h4>Batas Cakupan</h4>
  <p>Memakai kriteria Dirichlet dan kontinuitas ujung tanpa teori ukuran Lebesgue.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 6 dalam bentuk soal diagnostik. Sumber: Boyce &amp; DiPrima (2012), §10.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan konvergen hanya dari grafik yang tampak rapi tanpa memeriksa keterbatasan.</p>

  </details>

  <details>
  <summary><h3>B. Latihan nilai deret di titik loncatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan nilai deret di beberapa titik loncatan sekaligus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Limit kiri dan kanan</li>
    <li>Rata-rata</li>
    <li>Tabel nilai</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan penentuan nilai limit deret di titik loncatan melatih pembaca membaca limit kiri-kanan perluasan periodik, terutama di titik ujung selang x = +/-L.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>S(x_0) = [f(x_0^-) + f(x_0^+)] / 2; di titik ujung L, f(L^+) = f(-L^+) karena periodisitas 2L.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f(x) = x^2 pada [0, 2] dengan periode 2, di x = 2 limit kirinya 2^2 = 4 dan limit kanannya (dari x = 0^+) adalah 0^2 = 0, sehingga deret konvergen ke (4 + 0)/2 = 2 (dan di x = 4 juga ke 2). Latihan: Tentukan nilai konvergensi deret Fourier f(x) = 1 + x pada (-1, 1) (periode 2) di titik x = 0, x = 1, dan x = 3. Kunci: Di x = 0 (kontinu): 1; di x = 1 (loncatan dari 2 ke 0): (2 + 0)/2 = 1; di x = 3 (sama dengan x = 1 karena periode 2): 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk fungsi kontinu sepotong-sepotong berperiode 2L.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 6 Subbab C dan Bab 7 Subbab A. Sumber: Kreyszig (2011), §11.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai nilai fungsi di titik loncatan karena terlanjur membaca grafiknya.</p>

  </details>

  <details>
  <summary><h3>C. Latihan ekstensi genap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun deret kosinus setengah periode untuk fungsi yang diberikan pada setengah selang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perpanjangan genap</li>
    <li>Integral digandakan</li>
    <li>Deret kosinus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan ekstensi genap membentuk deret kosinus setengah periode pada [0, L] dan memeriksa nilai deret pada [-L, 0] serta di titik x = 0 dan x = L.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>a_0 = (1/L) int_0^L f(x) dx; a_n = (2/L) int_0^L f(x) cos(n*pi*x/L) dx; b_n = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f(x) = sin(x) pada [0, pi], ekstensi genapnya adalah |sin(x)| pada [-pi, pi]: a_0 = 2/pi, a_n = (2/pi) int_0^pi sin(x) cos(nx) dx = -2*(1 + (-1)^n)/((n^2 - 1)*pi) untuk n genap &gt;= 2 (dan a_1 = 0). Latihan: Hitung a_0 dan a_1 deret kosinus setengah periode untuk f(x) = 2x pada [0, 1] (L = 1). Kunci: a_0 = int_0^1 2x dx = 1; a_1 = 2 int_0^1 2x cos(pi*x) dx = -8/pi^2.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya ekstensi genap pada [0, L].</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 8 Subbab B. Sumber: Kreyszig (2011), §11.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menggandakan integral sehingga seluruh koefisien menjadi separuh nilai yang benar.</p>

  </details>

  <details>
  <summary><h3>D. Latihan ekstensi ganjil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun deret sinus setengah periode dan memeriksa nilainya di titik nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perpanjangan ganjil</li>
    <li>Nilai nol di titik asal</li>
    <li>Deret sinus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan ekstensi ganjil membentuk deret sinus setengah periode pada (0, L) dan menguji perilaku loncatan di x = 0 serta x = L bila f(0) != 0 atau f(L) != 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>b_n = (2/L) int_0^L f(x) sin(n*pi*x/L) dx; a_0 = a_n = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f(x) = cos(x) pada (0, pi), b_1 = (2/pi) int_0^pi cos(x) sin(x) dx = 0, dan untuk n genap b_n = 4n / ((n^2 - 1)*pi). Di x = 0 dan x = pi deretnya konvergen ke 0. Latihan: Hitung b_1 dan b_2 deret sinus setengah periode untuk f(x) = 2x pada (0, 1) (L = 1). Kunci: b_n = 2 int_0^1 2x sin(n*pi*x) dx = 4*(-1)^(n+1)/(n*pi), jadi b_1 = 4/pi dan b_2 = -2/pi.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya ekstensi ganjil pada (0, L).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 8 Subbab C. Sumber: Kreyszig (2011), §11.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengharapkan deret sinus bernilai sama dengan fungsi di titik nol.</p>

  </details>

  <details>
  <summary><h3>E. Latihan memilih ekstensi beralasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih jenis ekstensi disertai alasan yang sesuai keperluan soal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perilaku di titik ujung</li>
    <li>Kemulusan yang diinginkan</li>
    <li>Alasan tertulis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan memilih ekstensi beralasan meminta pembaca menentukan antara ekstensi genap, ekstensi ganjil, atau periode penuh L berdasarkan syarat ujung dan kecepatan konvergensi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek f(0) dan f(L). 2. Cek apakah masalah mensyaratkan nilai ujung 0 (sinus) atau kemulusan/turunan nol di ujung (kosinus). 3. Bandingkan orde peluruhan 1/n vs 1/n^2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f(x) = x(2 - x) pada [0, 2] yang bernilai 0 di x=0 dan x=2, baik ekstensi ganjil (kontinu di R, peluruhan 1/n^3!) maupun ekstensi genap (kontinu di R, peluruhan 1/n^2) bebas loncatan, namun ekstensi ganjil meluruh lebih cepat (1/n^3) karena turunan kedua tidak memicu loncatan sudut di x=0. Latihan: Untuk f(x) = 3 - x pada [0, 3], ekstensi mana (genap atau ganjil) yang menghasilkan konvergensi seragam di seluruh R? Kunci: Ekstensi genap, karena f_genap(-3) = f(3) = 0 dan di x = 0 kontinu di nilai 3, tanpa loncatan sama sekali.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada kriteria kontinuitas dan laju peluruhan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 dan menyiapkan peta keputusan Bab 15. Sumber: Boyce &amp; DiPrima (2012), §10.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih ekstensi karena perhitungannya lebih pendek tanpa menuliskan alasan yang dapat diperiksa.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Peta Keputusan: Bentuk Deret Mana yang Dipakai</h2></summary>

<p><strong>Batas bab:</strong> Peta bersifat ringkasan dan tidak menggantikan perhitungan pada bab asal. Rumus koefisien tetap mengikuti Bab 3, Bab 4, dan Bab 8.</p>

<p><strong>Catatan:</strong> Bab ini menyusun peta keputusan untuk memilih antara deret penuh, deret sinus saja, dan deret kosinus saja, berdasarkan selang tempat fungsi diketahui dan perilaku yang diinginkan.</p>

  <details>
  <summary><h3>A. Peta berdasarkan selang tempat fungsi diketahui</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih bentuk deret berdasarkan panjang selang yang tersedia.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selang satu periode</li>
    <li>Selang setengah periode</li>
    <li>Bentuk yang sesuai</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta berdasarkan selang membedakan apakah fungsi diketahui pada selang simetris [-L, L] (deret Fourier penuh), selang bergeser [a, a+2L] (periode 2L pada [a, a+2L]), atau setengah selang [0, L] (pilihan ekstensi genap, ganjil, atau periode L).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selang [-L, L] -&gt; deret penuh (cek simetri); [a, a+2L] -&gt; periode 2L (cek pergeseran t = x - c); [0, L] -&gt; deret kosinus atau sinus setengah periode.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Soal 'Tentukan deret Fourier f(x) = e^x pada [0, 2]' bermakna periode 2 (L = 1, a_0 != 0), sedangkan 'Tentukan deret sinus f(x) = e^x pada (0, 2)' bermakna ekstensi ganjil (L = 2, b_n saja). Latihan: Tentukan nilai L dan jenis deret untuk f(x) = x pada [0, 4] jika diminta (a) deret Fourier periodik 4, dan (b) deret kosinus setengah periode. Kunci: (a) T = 4 -&gt; L = 2 (deret penuh pada [0, 4]); (b) setengah periode -&gt; L = 4 (deret kosinus pada [0, 4]).</p>
  <h4>Batas Cakupan</h4>
  <p>Menghilangkan salah tafsir antara [0, 2L] dan [0, L].</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 4, 8, dan 9. Sumber: Kreyszig (2011), §11.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai deret setengah periode untuk fungsi yang sudah diketahui pada satu periode penuh.</p>

  </details>

  <details>
  <summary><h3>B. Peta berdasarkan simetri fungsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih bentuk deret berdasarkan simetri fungsi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ganjil</li>
    <li>Genap</li>
    <li>Tanpa simetri</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta berdasarkan simetri mengelompokkan fungsi menjadi murni genap (a_0, a_n), murni ganjil (b_n), simetri setengah gelombang f(x+L) = -f(x) (hanya n ganjil), atau tanpa simetri (semua suku).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji f(-x) terhadap f(x) dan f(x + L) terhadap -f(x) sebelum memilih rumus integral.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Gelombang persegi +/-1 memenuhi f(-x) = -f(x) (ganjil) sekaligus f(x + pi) = -f(x) (setengah gelombang), sehingga langsung diketahui hanya b_{2k+1} yang tak nol! Latihan: Jika f(x) pada [-2, 2] adalah fungsi genap yang juga memenuhi f(x + 2) = -f(x), suku-suku apa saja yang dapat muncul? Kunci: Karena genap -&gt; hanya a_0, a_n cos; karena simetri setengah gelombang -&gt; a_0 = 0 dan hanya a_n dengan n ganjil (n = 1, 3, 5, ...).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk simetri dasar pada [-L, L].</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 5 dalam pohon keputusan cepat. Sumber: Kreyszig (2011), §11.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan simetri dari satu potong grafik yang kebetulan tampak simetris.</p>

  </details>

  <details>
  <summary><h3>C. Peta berdasarkan perilaku di titik ujung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih ekstensi berdasarkan perilaku yang diinginkan di titik ujung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai nol di ujung</li>
    <li>Kemiringan nol di ujung</li>
    <li>Pilihan ekstensi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta berdasarkan perilaku titik ujung menentukan apakah sambungan periodik menghasilkan loncatan (f(-L^+) != f(L^-)), sudut tajam (f kontinu tetapi f'(-L^+) != f'(L^-)), atau mulus tingkat tinggi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Loncatan -&gt; koefisien ~1/n (ada Gibbs); kontinu tapi patah -&gt; koefisien ~1/n^2 (konvergen seragam); kontinu sampai f' -&gt; koefisien ~1/n^3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ekstensi genap f(x) = x pada [0, 1] menyambung kontinu di 0 dan 1 dengan sudut tajam, sehingga koefisien kosinusnya berorde 1/n^2 (tanpa Gibbs). Latihan: Bandingkan orde peluruhan koefisien deret Fourier penuh dari f(x) = sin(x) pada [-pi, pi] vs f(x) = cos(x/2) pada [-pi, pi]. Kunci: sin(x) mulus C^infinity (hanya 1 suku b_1 = 1); cos(x/2) kontinu di ujung +/-pi (nilai 0), tetapi turunannya melompat dari +1/2 ke -1/2 di pi, sehingga koefisien meluruh ~1/n^2.</p>
  <h4>Batas Cakupan</h4>
  <p>Sebagai alat prediksi orde tanpa menghitung integral lengkap.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 6 dan Bab 17. Sumber: Boyce &amp; DiPrima (2012), §10.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih ekstensi yang bertentangan dengan syarat batas soal.</p>

  </details>

  <details>
  <summary><h3>D. Peta berdasarkan tuntutan ketelitian di dekat loncatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih bentuk deret dan jumlah suku dengan mempertimbangkan loncatan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jarak ke loncatan</li>
    <li>Jumlah suku</li>
    <li>Bentuk yang lebih mulus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika ketelitian tinggi diperlukan di dekat titik ujung atau titik loncatan, hindari ekstensi yang memicu loncatan (misalnya pilih ekstensi genap bila f(0) != 0) atau tambah jumlah suku N sehingga pita Gibbs pi/N jauh lebih kecil dari jarak pengamatan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika tidak dapat menghindari loncatan Delta, pastikan jarak pengamatan d memenuhi d &gt;&gt; pi/N (atau gunakan N &gt; 10*pi/d).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk mengamati profil dekat x = 0.05 dengan bebas gangguan Gibbs pada sinyal periode 2*pi, dibutuhkan pi/N &lt;&lt; 0.05, misalnya N &gt;= 200. Latihan: Untuk f(x) = 1 + x^2 pada [0, 1], mengapa deret kosinus setengah periode jauh lebih akurat di dekat x = 0 dibanding deret sinus setengah periode? Kunci: Karena f(0) = 1 != 0; deret sinus memaksa nilai 0 di x = 0 sehingga memicu loncatan Delta = 2 dan fenomena Gibbs, sedangkan deret kosinus kontinu di 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memakai teknik penjumlahan Cesaro atau filter spektral.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 8 dan Bab 11 ke keputusan desain analisis. Sumber: Kreyszig (2011), §11.1-11.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih bentuk yang menimbulkan loncatan tambahan lalu mengira lonjakannya kesalahan hitung.</p>

  </details>

  <details>
  <summary><h3>E. Menerapkan peta pada soal baru</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan peta keputusan secara berurutan pada soal yang belum dijumpai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan pemeriksaan</li>
    <li>Keputusan bentuk</li>
    <li>Pencatatan alasan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penerapan peta keputusan pada soal baru menyatukan keempat saringan (selang -&gt; simetri -&gt; titik ujung -&gt; kebutuhan ketelitian) sebelum melakukan integrasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi L dan selang. 2. Cek simetri. 3. Prediksi orde peluruhan dari ujung. 4. Hitung koefisien dan verifikasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Soal 'Uraikan fungsi f(x) = 4 - x^2 pada [0, 2] menjadi deret sinus atau kosinus yang paling cepat konvergen'. Karena f(0) = 4 != 0 dan f(2) = 0, ekstensi genap kontinu di x = 0 dan x = 2 (orde 1/n^2), lebih cepat dan bebas Gibbs dibanding ekstensi ganjil (loncatan di x = 0, orde 1/n). Latihan: Terapkan peta keputusan untuk memilih bentuk deret bagi f(x) = x(pi - x) pada [0, pi] bila disyaratkan bernilai 0 di kedua ujung. Kunci: Ekstensi ganjil (deret sinus, L = pi), karena f(0) = f(pi) = 0 sehingga bebas loncatan dan koefisien b_n = 8/(n^3 pi) (n ganjil) meluruh sangat cepat ~1/n^3.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup bagian peta keputusan sebelum aplikasi fisika Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15 dan mengantar ke aplikasi gelombang Bab 16. Sumber: Kreyszig (2011), §11.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Melompat ke perhitungan tanpa menjalankan pemeriksaan sehingga bentuk deretnya tidak sesuai soal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Aplikasi: Suara, Getaran, dan Sinyal Periodik</h2></summary>

<p><strong>Batas bab:</strong> Tafsiran fisis dibatasi pada gejala yang dapat dijelaskan dengan gelombang periodik sederhana. Analisis sinyal lanjut dan statistika sinyal berada di cabang lain.</p>

<p><strong>Catatan:</strong> Bab ini memakai deret Fourier untuk membaca gejala suara dan getaran: nada dasar, nada tambahan, dan bentuk gelombang yang berbeda meskipun frekuensinya sama.</p>

  <details>
  <summary><h3>A. Nada dasar dan nada tambahan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan hubungan harmonik dengan nada dasar dan nada tambahan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Frekuensi dasar</li>
    <li>Harmonik sebagai nada tambahan</li>
    <li>Amplitudo menentukan warna</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam akustik dan musik, suku harmonik n = 1 (frekuensi f_1) disebut nada dasar (fundamental), sedangkan suku n &gt;= 2 (frekuensi n*f_1) disebut nada tambahan (overtones/harmonics) yang menentukan warna suara (timbre).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>f_n = n * f_1, dengan amplitudo harmonik ke-n adalah A_n = sqrt(a_n^2 + b_n^2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Alat musik berfrekuensi dasar f_1 = 220 Hz (nada A3) menghasilkan gelombang segitiga atau persegi; meski nada dasarnya sama 220 Hz, gelombang persegi punya harmonik ke-3 (660 Hz) beramplitudo 1/3 dari nada dasar, sedangkan segitiga hanya 1/9 sehingga terdengar lebih lembut. Latihan: Jika suatu gelombang periodik memiliki A_1 = 10, A_2 = 0, A_3 = 2, A_4 = 0, A_5 = 1 pada frekuensi dasar 100 Hz, sebutkan frekuensi-frekuensi nada tambahan yang muncul. Kunci: 300 Hz (harmonik ke-3, amplitudo 2) dan 500 Hz (harmonik ke-5, amplitudo 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau bunyi periodik stasioner (bukan transien pukulan).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 1 dan Bab 10 ke konteks akustik. Sumber: Kreyszig (2011), §11.1-11.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap frekuensi dasar ditentukan oleh harmonik terbesar, bukan oleh pengulangan gelombang.</p>

  </details>

  <details>
  <summary><h3>B. Getaran dengan syarat batas tertentu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa syarat batas menentukan pilihan ekstensi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ujung terikat</li>
    <li>Ujung bebas</li>
    <li>Kesesuaian ekstensi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Getaran dawai atau sistem mekanik dengan ujung terjepit di x = 0 dan x = L mensyaratkan simpangan u(0, t) = u(L, t) = 0, sehingga secara alami diekspresikan dalam basis sinus sin(n*pi*x/L) (ekstensi ganjil).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Simpangan awal f(x) = sum_{n=1}^infinity b_n sin(n*pi*x/L), dengan b_n = (2/L) integral_0^L f(x) sin(n*pi*x/L) dx; syarat batas ujung bebas/terisolasi memakai cos(n*pi*x/L).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dawai sepanjang L = 1 m dipetik membentuk segitiga di tengah x = 0.5 dengan simpangan puncak h = 0.01 m: b_n = 8*(0.01)/(n^2 pi^2) * sin(n*pi/2), sehingga mode ke-1 memiliki amplitudo 0.08/pi^2 ≈ 0.0081 m. Latihan: Jika dawai sepanjang L = pi dipetik dengan profil awal f(x) = 0.02 sin(x) + 0.005 sin(3x), tentukan b_1, b_2, dan b_3 tanpa mengintegralkan. Kunci: Karena sudah berbentuk kombinasi sinus baku, langsung terbaca b_1 = 0.02, b_2 = 0, b_3 = 0.005.</p>
  <h4>Batas Cakupan</h4>
  <p>Penyelesaian penuh persamaan gelombang PDE u_tt = c^2 u_xx menjadi milik cabang Persamaan Diferensial.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 8 (ekstensi setengah periode) ke aplikasi fisika dan PDB parsial lanjutan. Sumber: Kreyszig (2011), §12.3 (Wave Equation &amp; Fourier Series).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai deret kosinus pada dawai terikat sehingga simpangannya tidak nol di ujung.</p>

  </details>

  <details>
  <summary><h3>C. Bentuk gelombang berbeda dengan frekuensi sama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bagaimana dua gelombang berfrekuensi sama dapat berbentuk berbeda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fase dan amplitudo harmonik</li>
    <li>Bentuk gelombang</li>
    <li>Contoh pembanding</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua gelombang dengan periode T yang sama (frekuensi dasar sama) dapat memiliki bentuk sangat berbeda karena perbandingan amplitudo dan fase harmoniknya (a_n, b_n) berbeda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sinyal 1 dan 2 berperiode T sama memiliki basis sama {cos(n*omega*t), sin(n*omega*t)}, tetapi spektrum amplitudo A_n = sqrt(a_n^2 + b_n^2) dan fase phi_n = atan2(b_n, a_n) berbeda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Gelombang persegi dan gelombang segitiga berperiode 2*pi sama-sama hanya punya harmonik ganjil, tetapi pada persegi A_n ~ 1/n (berujung tajam/loncatan) sedangkan pada segitiga A_n ~ 1/n^2 (berpuncak runcing tanpa loncatan). Latihan: Bandingkan rasio amplitudo harmonik ke-3 terhadap harmonik ke-1 (A_3 / A_1) untuk gelombang persegi (b_n ~ 1/n) dan gelombang segitiga (a_n ~ 1/n^2). Kunci: Gelombang persegi: A_3/A_1 = 1/3 ≈ 33.3%; gelombang segitiga: A_3/A_1 = 1/9 ≈ 11.1%.</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan dibatasi pada sinyal deterministik periodik.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan analisis spektrum Bab 17. Sumber: Kreyszig (2011), §11.1-11.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap dua gelombang berfrekuensi sama selalu berbentuk sama.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung besar simpangan pada satu waktu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung simpangan gelombang pada satu waktu dari deret terpotongnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai deret terpotong</li>
    <li>Jumlah suku</li>
    <li>Ketelitian hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menghitung simpangan atau nilai sinyal pada waktu t_0 tertentu dari deret Fourier dilakukan dengan memotong deret pada N suku sehingga sisa |S(t_0) - S_N(t_0)| berada di bawah toleransi yang diinginkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>S_N(t_0) = a_0 + sum_{n=1}^N [a_n cos(n*pi*t_0/L) + b_n sin(n*pi*t_0/L)]; pastikan argumen sudut dalam radian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk gelombang segitiga f(x) = |x| pada [-pi, pi] (pi/2 - (4/pi) sum cos((2k+1)x)/(2k+1)^2), di t_0 = pi/3: S_3 = pi/2 - (4/pi)*(cos(pi/3) + cos(pi)/9) = 1.5708 - 1.2732*(0.5 - 0.1111) ≈ 1.0756 (nilai eksak pi/3 ≈ 1.0472). Latihan: Hitung simpangan hampiran S_2(0.5) untuk deret x(1 - x) pada [0, 1] jika diketahui S_2(x) = (8/pi^3)*[sin(pi*x) + (1/27)sin(3*pi*x)]. Kunci: sin(0.5*pi) = 1, sin(1.5*pi) = -1, sehingga S_2(0.5) = (8/pi^3)*(1 - 1/27) = (8/31.0063)*(26/27) ≈ 0.2485 (eksak 0.5*0.5 = 0.2500!).</p>
  <h4>Batas Cakupan</h4>
  <p>Evaluasi di titik jauh dari loncatan agar terhindar dari galat Gibbs.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan deret simbolik ke angka terukur. Sumber: Kreyszig (2011), §11.1-11.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai satu suku saja lalu menyimpulkan bentuk gelombang secara keseluruhan.</p>

  </details>

  <details>
  <summary><h3>E. Membaca gejala dari deret yang sudah dihitung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca gejala fisis dari besaran koefisien yang diperoleh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Harmonik dominan</li>
    <li>Kehadiran harmonik genap</li>
    <li>Tafsiran gejala</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Membaca gejala fisis dari deret yang sudah dihitung meliputi identifikasi komponen searah (DC offset a_0), frekuensi dominan (A_n terbesar), ada tidaknya harmonik genap, serta laju peluruhan ekor deret.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek a_0 (komponen rata-rata/DC). 2. Cek apakah n genap bernilai 0 (simetri setengah gelombang). 3. Cek laju peluruhan A_n (1/n = loncatan; 1/n^2 = sudut patah; 1/n^3 = mulus C^1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika suatu deret hasil pengukuran berbentuk y(t) ~ 5.0 + 3.2 sin(10*pi*t) + 1.06 sin(30*pi*t) + 0.64 sin(50*pi*t), langsung terbaca: rata-rata DC = 5.0, frekuensi dasar 5 Hz (T = 0.2 s), hanya harmonik ganjil, dan amplitudo 3.2/3 ≈ 1.07, 3.2/5 = 0.64 menandakan sinyal berbentuk gelombang persegi! Latihan: Dari deret f(t) ~ 2.0 - 0.8 cos(2*pi*t) - 0.089 cos(6*pi*t), identifikasi nilai rata-rata, periode T, dan indikasi kehalusan sinyalnya. Kunci: Rata-rata a_0 = 2.0; T = 2*pi/(2*pi) = 1 satuan waktu; rasio A_3/A_1 ≈ 1/9 menandakan peluruhan 1/n^2 (gelombang kontinu bersudut patah seperti segitiga).</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis invers kualitatif dari koefisien ke bentuk sinyal.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 dan mengantar langsung ke analisis spektrum Bab 17. Sumber: Kreyszig (2011), §11.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan harmonik kecil padahal kehadirannya menandakan sifat simetri gelombang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Membaca Spektrum dari Besaran Koefisien</h2></summary>

<p><strong>Batas bab:</strong> Spektrum dibaca dari koefisien deret trigonometri, bukan dari transformasi Fourier. Pengolahan sinyal secara rinci berada di cabang lain.</p>

<p><strong>Catatan:</strong> Bab ini memperkenalkan cara membaca sebaran koefisien sebagai spektrum: harmonik mana yang besar, seberapa cepat koefisien menurun, dan apa artinya bagi bentuk gelombang.</p>

  <details>
  <summary><h3>A. Menyusun daftar amplitudo harmonik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun daftar amplitudo harmonik dari koefisien deret.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Amplitudo gabungan</li>
    <li>Indeks harmonik</li>
    <li>Penyusunan tabel</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Spektrum amplitudo deret Fourier mengubah pasangan koefisien (a_n, b_n) menjadi amplitudo tunggal A_n = sqrt(a_n^2 + b_n^2) untuk n &gt;= 1 (dengan A_0 = |a_0|) yang menyatakan kuat setiap harmonik tanpa bergantung pada pergeseran fase.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>A_0 = |a_0|; A_n = sqrt(a_n^2 + b_n^2) untuk n = 1, 2, 3, ..., dengan bentuk fase a_n cos(nx) + b_n sin(nx) = A_n cos(nx - phi_n).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika a_1 = 3 dan b_1 = 4 pada harmonik pertama, maka amplitudo totalnya A_1 = sqrt(3^2 + 4^2) = 5. Latihan: Susun daftar amplitudo A_0, A_1, A_2, A_3 untuk f(x) = 2 + 1.2 cos(x) - 1.6 sin(x) + 0.5 sin(3x). Kunci: A_0 = 2, A_1 = sqrt(1.2^2 + (-1.6)^2) = 2.0, A_2 = 0, A_3 = 0.5.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau spektrum amplitudo; spektrum fase tidak dibahas mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Memulai analisis spektrum Bab 17 dari koefisien Bab 3-4. Sumber: Kreyszig (2011), §11.1 &amp; §11.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan amplitudo kosinus dan sinus secara langsung, padahal keduanya digabungkan secara geometris.</p>

  </details>

  <details>
  <summary><h3>B. Laju penurunan koefisien</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bagaimana laju penurunan koefisien menentukan kemulusan gelombang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan 1/n</li>
    <li>Penurunan 1/n²</li>
    <li>Hubungan dengan kemulusan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laju penurunan A_n terhadap indeks n ditentukan langsung oleh tingkat kemulusan fungsi periodik f: loncatan memberi A_n ~ O(1/n), sudut tajam (f kontinu, f' melompat) memberi A_n ~ O(1/n^2), dan f' kontinu dengan f'' melompat memberi A_n ~ O(1/n^3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika f^(k-1) kontinu di seluruh R dan f^(k) kontinu sepotong-sepotong, maka |a_n|, |b_n| &lt;= C / n^(k+1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Gelombang persegi (k=0, tidak kontinu) meluruh O(1/n); gelombang segitiga (k=1, kontinu, turunan melompat) meluruh O(1/n^2); gelombang parabolik ganjil x(pi - |x|) (k=2, f dan f' kontinu, f'' melompat) meluruh O(1/n^3). Latihan: Bandingkan A_100 relatif terhadap A_1 pada peluruhan 1/n vs 1/n^2 vs 1/n^3. Kunci: O(1/n): 1%; O(1/n^2): 0.01%; O(1/n^3): 0.0001%.</p>
  <h4>Batas Cakupan</h4>
  <p>Merupakan batas asimtotik untuk n besar.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan perbedaan efisiensi pemotongan deret antar jenis gelombang. Sumber: Boyce &amp; DiPrima (2012), §10.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan kemulusan dari besar koefisien pertama saja tanpa memeriksa pola penurunannya.</p>

  </details>

  <details>
  <summary><h3>C. Membaca harmonik dominan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan harmonik dominan dan menjelaskan pengaruhnya pada bentuk gelombang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Amplitudo terbesar</li>
    <li>Sumbangan bentuk</li>
    <li>Contoh pembanding</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Harmonik dominan adalah indeks n dengan amplitudo A_n (atau energi A_n^2) terbesar, yang menanggung porsi utama bentuk dan energi sinyal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cari n* = argmax_{n&gt;=1} A_n dan hitung pangsa energinya A_{n*}^2 / sum A_n^2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada gelombang gigi gergaji b_n = 2(-1)^(n+1)/n, harmonik dominan adalah n = 1 (A_1 = 2) yang menyumbang 6/pi^2 ≈ 60.8% energi; namun pada sinyal cos(3x) + 0.2 sin(x), harmonik dominan adalah n = 3 (bukan n = 1!). Latihan: Dari spektrum A_1 = 0.5, A_2 = 4.0, A_3 = 1.0, A_4 = 0.2, tentukan harmonik dominan dan rasio energinya terhadap jumlah keempat harmonik tersebut. Kunci: Harmonik dominan n = 2 (A_2 = 4.0); energi = 16 / (0.25 + 16 + 1 + 0.04) = 16 / 17.29 ≈ 92.5%.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berdasarkan komponen harmonik n &gt;= 1 (di luar komponen DC A_0).</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan identitas Parseval Bab 10 dalam membaca spektrum. Sumber: Kreyszig (2011), §11.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap harmonik berindeks besar selalu dominan karena indeksnya besar.</p>

  </details>

  <details>
  <summary><h3>D. Spektrum gelombang yang berbeda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan spektrum beberapa gelombang baku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gelombang persegi</li>
    <li>Gelombang gigi gergaji</li>
    <li>Gelombang segitiga</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Membandingkan spektrum gelombang persegi, segitiga, gigi gergaji, dan penyearah gelombang penuh memperlihatkan sidik jari spektral masing-masing: ada/tidaknya A_0, harmonik genap, dan kemiringan peluruhan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persegi: hanya n ganjil, A_n ~ 1/n; Segitiga: hanya n ganjil, A_n ~ 1/n^2; Gigi gergaji: semua n, A_n ~ 1/n; |sin(x)| (penyearah penuh): a_0 = 2/pi, hanya n genap, A_n ~ 1/n^2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika spektrum hanya memiliki garis di n = 0, 2, 4, 6 dengan penurunan ~1/n^2, sinyal berasal dari fungsi genap berperiode setengah seperti |sin(x)|. Latihan: Dua sinyal memiliki semua harmonik n = 1, 2, 3, ..., tetapi sinyal X meluruh 1/n sementara sinyal Y meluruh 1/n^2. Manakah yang memiliki ketidakkontinuan loncat? Kunci: Sinyal X (peluruhan 1/n menunjukkan adanya loncatan pada periode penuhnya, seperti gigi gergaji).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk empat keluarga gelombang periodik baku.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan bentuk grafik Bab 5D dengan spektrum diskret. Sumber: Kreyszig (2011), §11.1-11.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan spektrum gelombang persegi dan segitiga karena keduanya hanya memiliki harmonik ganjil.</p>

  </details>

  <details>
  <summary><h3>E. Memakai spektrum untuk menaksir jumlah suku</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai spektrum untuk menaksir jumlah suku yang diperlukan mencapai ketelitian tertentu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Amplitudo sisa</li>
    <li>Penjumlahan ekor deret</li>
    <li>Perkiraan jumlah suku</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan mengetahui laju peluruhan A_n &lt;= C / n^p, kita dapat menaksir jumlah suku N yang dibutuhkan agar ekor galat seragam sum_{n=N+1}^infinity A_n atau ekor energi sum_{n=N+1}^infinity A_n^2 lebih kecil dari toleransi epsilon.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk peluruhan A_n &lt;= C / n^2: sum_{n=N+1}^infinity C/n^2 &lt;= C / N, sehingga pilih N &gt;= C / epsilon. Untuk energi O(1/n^2): ekor energi sum_{n=N+1}^infinity C^2/n^2 &lt;= C^2 / N.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada gelombang segitiga f(x) = |x| (a_{2k+1} = -4/((2k+1)^2 pi)), agar galat maksimum di titik mana pun &lt; 0.01, ekor |R_N| &lt;= (4/pi) sum_{m&gt;N, ganjil} 1/m^2 &lt;= (4/pi)*(1/(2N)) ≈ 0.64/N &lt; 0.01 -&gt; cukup N ≈ 64 (sekitar 32 suku tak nol), jauh lebih hemat daripada gelombang persegi yang butuh ribuan suku. Latihan: Jika A_n = 10 / n^2 untuk semua n &gt;= 1, taksir batas atas sisa sum_{n=N+1}^infinity A_n untuk N = 100 menggunakan integral int_100^infinity 10/x^2 dx. Kunci: int_100^infinity 10/x^2 dx = 10/100 = 0.10.</p>
  <h4>Batas Cakupan</h4>
  <p>Penaksiran ekor memakai uji integral; untuk deret 1/n yang tidak konvergen mutlak, gunakan penaksiran energi L^2.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai pada Bab 21 Subbab D dalam menentukan jumlah suku studi kasus. Sumber: Boyce &amp; DiPrima (2012), §10.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan ekor deret yang jumlahnya masih di atas toleransi yang diminta.</p>

  </details>

  <details>
  <summary><h3>F. Menyajikan spektrum dalam tabel dan gambar batang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyajikan spektrum dalam tabel dan gambar batang sederhana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumbu indeks</li>
    <li>Tinggi batang</li>
    <li>Pembacaan cepat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penyajian spektrum dalam tabel (n, f_n, A_n, A_n^2, % energi kumulatif) dan diagram batang diskret (line spectrum) pada sumbu frekuensi n*f_1 merangkum struktur sinyal secara visual.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat kolom: Indeks n | Frekuensi | a_n | b_n | A_n = sqrt(a_n^2+b_n^2) | % Energi Kumulatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabel spektrum gelombang persegi +/-1 (3 harmonik pertama): n=1: A_1=1.273 (81.1%); n=2: 0; n=3: A_3=0.424 (90.1%); n=5: A_5=0.255 (93.3%). Latihan: Lengkapi baris n = 1, 2, 3 untuk tabel spektrum f(x) = 1 + 2 cos(x) + 1.5 sin(2x) - 0.5 cos(3x). Kunci: n=0: A_0=1; n=1: A_1=2.0; n=2: A_2=1.5; n=3: A_3=0.5.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya spektrum garis diskret satu sisi (frekuensi tak negatif).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17 dan menyiapkan peralihan ke bentuk kompleks Bab 18. Sumber: Kreyszig (2011), §11.1 &amp; §11.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar batang pada indeks genap untuk gelombang persegi sehingga spektrumnya keliru.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Pendahuluan Deret Fourier Kompleks</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada penulisan bentuk dan hubungan koefisien. Perhitungan dengan bilangan kompleks yang rumit tidak dituntut, dan transformasi Fourier tidak dibahas.</p>

<p><strong>Catatan:</strong> Bab ini memperkenalkan bentuk kompleks deret Fourier yang memakai eksponensial imajiner, lalu menunjukkan hubungannya dengan bentuk trigonometri yang telah dibahas.</p>

  <details>
  <summary><h3>A. Rumus Euler sebagai jembatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai rumus Euler untuk mengubah sinus dan kosinus menjadi eksponensial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Eksponensial imajiner</li>
    <li>Bagian nyata dan imajiner</li>
    <li>Penggunaan pada deret</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus Euler e^(i*theta) = cos(theta) + i sin(theta) (dengan i^2 = -1) menyatakan cos(theta) dan sin(theta) sebagai kombinasi eksponensial kompleks, menjadi jembatan antara deret Fourier trigonometri dan kompleks.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>e^(i*theta) = cos(theta) + i sin(theta); cos(theta) = [e^(i*theta) + e^(-i*theta)] / 2; sin(theta) = [e^(i*theta) - e^(-i*theta)] / (2i).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan rumus Euler, cos(nx) = (e^(inx) + e^(-inx))/2 dan sin(nx) = (e^(inx) - e^(-inx))/(2i), sehingga suku a_n cos(nx) + b_n sin(nx) langsung berubah menjadi [(a_n - i b_n)/2] e^(inx) + [(a_n + i b_n)/2] e^(-inx). Latihan: Nyatakan 4 cos(2x) + 6 sin(2x) dalam bentuk kombinasi e^(i*2x) dan e^(-i*2x). Kunci: (2 - 3i) e^(i*2x) + (2 + 3i) e^(-i*2x).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memakai bilangan kompleks dasar dan rumus Euler tanpa teori fungsi analitik kompleks penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Memulai Bab 18 dan menghubungkan trigonometri Bab 1-3 ke bentuk eksponensial. Sumber: Kreyszig (2011), §11.4 Complex Fourier Series.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar tanda pada eksponen negatif sehingga suku imajinernya tidak meniadakan.</p>

  </details>

  <details>
  <summary><h3>B. Bentuk kompleks deret dan koefisiennya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan bentuk kompleks deret Fourier beserta koefisiennya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Indeks dari −∞ sampai ∞</li>
    <li>Pembagi 2π</li>
    <li>Koefisien kompleks</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret Fourier kompleks menjumlahkan eksponensial kompleks dari n = -infinity sampai +infinity dengan satu rumus tunggal koefisien c_n yang memanfaatkan ortogonalitas &lt;e^(inx), e^(imx)&gt; = 2*pi*delta_{nm}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk periode 2L: f(x) ~ sum_{n=-infinity}^infinity c_n e^(i*n*pi*x/L), dengan c_n = (1/(2L)) integral_{-L}^L f(x) e^(-i*n*pi*x/L) dx untuk semua n in Z.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk periode 2*pi, c_0 = (1/(2*pi)) integral_{-pi}^pi f(x) dx = a_0; untuk n != 0, integral hanya melibatkan satu fungsi eksponensial e^(-inx) yang sangat mudah diintegralkan. Latihan: Tulis rumus c_n untuk fungsi berperiode T = 4 (L = 2) dan hitung c_0 jika f(x) = 3 pada [-2, 2]. Kunci: c_n = (1/4) integral_{-2}^2 f(x) e^(-i*n*pi*x/2) dx; c_0 = (1/4)*3*4 = 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas bentuk kompleks pada periode terhingga 2L (bukan Transformasi Fourier takhingga).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Subbab A dan menghubungkan c_n ke (a_n, b_n) pada Subbab C. Sumber: Kreyszig (2011), §11.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai pembagi π, bukan 2π, sehingga seluruh koefisien menjadi dua kali terlalu besar.</p>

  </details>

  <details>
  <summary><h3>C. Hubungan koefisien kompleks dengan koefisien trigonometri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan koefisien kompleks dengan koefisien kosinus dan sinus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setengah selisih</li>
    <li>Setengah jumlah</li>
    <li>Indeks negatif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk fungsi bernilai real f(x), koefisien kompleks c_n dan koefisien trigonometri (a_n, b_n) saling terkait oleh rumus simetri konjugat c_{-n} = conj(c_n).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>c_0 = a_0; untuk n &gt;= 1: c_n = (a_n - i b_n)/2 dan c_{-n} = (a_n + i b_n)/2; sebaliknya a_n = c_n + c_{-n} = 2 Re(c_n) dan b_n = i*(c_n - c_{-n}) = -2 Im(c_n).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari c_1 = 2 - 3i dan c_{-1} = 2 + 3i (fungsi real): a_1 = 2 Re(c_1) = 4, b_1 = -2 Im(c_1) = -2*(-3) = 6, dan c_1*e^(ix) + c_{-1}*e^(-ix) = 4 cos(x) + 6 sin(x). Latihan: Jika suatu fungsi real memiliki a_2 = -5 dan b_2 = 2, tentukan c_2 dan c_{-2}. Kunci: c_2 = (-5 - 2i)/2 = -2.5 - i; c_{-2} = -2.5 + i.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus c_{-n} = conj(c_n) khusus untuk fungsi f(x) bernilai real.</p>
  <h4>Keterkaitan</h4>
  <p>Memastikan peralihan bolak-balik antar dua representasi pada Bab 19-20. Sumber: Kreyszig (2011), §11.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap koefisien indeks negatif selalu nol sehingga deretnya kehilangan separuh suku.</p>

  </details>

  <details>
  <summary><h3>D. Kelebihan bentuk kompleks secara ringkas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan kelebihan bentuk kompleks untuk penulisan dan perhitungan lanjut.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penulisan yang ringkas</li>
    <li>Satu rumus koefisien</li>
    <li>Kemudahan pada turunan dan integral</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk kompleks menyatukan tiga rumus (a_0, a_n, b_n) menjadi satu rumus c_n, menyederhanakan integrasi fungsi eksponensial (seperti e^(ax)), serta menyederhanakan operasi pergeseran waktu dan Parseval (sum |c_n|^2 = (1/(2L)) int |f|^2 dx).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Integrasi e^(ax) e^(-inx) = e^((a - in)x) / (a - in) menghindari dua kali integrasi parsial berulang yang dibutuhkan pada a_n dan b_n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menghitung deret Fourier f(x) = e^x pada (-pi, pi) dengan bentuk kompleks hanya butuh 1 integral dasar e^((1-in)x)/(1-in) alih-alih dua integrasi parsial untuk cos(nx) dan sin(nx). Latihan: Mengapa identitas Parseval dalam bentuk kompleks berbentuk (1/(2L)) int_{-L}^L |f(x)|^2 dx = sum_{n=-infinity}^infinity |c_n|^2 tanpa faktor 2 di depan c_0^2? Kunci: Karena |c_n|^2 + |c_{-n}|^2 = 2*(a_n^2 + b_n^2)/4 = (a_n^2 + b_n^2)/2, sedangkan |c_0|^2 = a_0^2 sudah terhitung tepat satu kali di n = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konvolusi atau transformasi Fourier diskret (DFT/FFT).</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan kembali Parseval Bab 10 dengan bentuk kompleks. Sumber: Kreyszig (2011), §11.4-11.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai bentuk kompleks lalu melupakan bahwa hasil akhir harus dikembalikan ke bilangan nyata.</p>

  </details>

  <details>
  <summary><h3>E. Menghitung satu contoh sampai selesai</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung deret kompleks satu gelombang sederhana secara lengkap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Koefisien indeks ganjil</li>
    <li>Penulisan deret</li>
    <li>Pemeriksaan nilai</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perhitungan lengkap deret Fourier kompleks dari awal sampai konversi kembali ke bentuk trigonometri real menguji penguasaan aljabar bilangan kompleks dan konjugatnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung c_n = (1/(2L)) int_{-L}^L f(x) e^(-i*n*pi*x/L) dx. 2. Gunakan e^(+/- i n pi) = (-1)^n dan kalikan konjugat penyebut bila perlu. 3. Cek c_0 terpisah jika penyebut menjadi 0 pada n = 0. 4. Konversi ke a_n = 2 Re(c_n) dan b_n = -2 Im(c_n).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f(x) = e^x pada (-pi, pi): c_n = (1/(2*pi)) [e^((1-in)x)/(1-in)]_{-pi}^pi = (-1)^n sinh(pi) / (pi*(1 - i*n)) = (-1)^n sinh(pi)*(1 + i*n) / (pi*(1 + n^2)). Dari sini langsung terbaca: a_0 = sinh(pi)/pi, a_n = 2*(-1)^n sinh(pi)/(pi*(1+n^2)), dan b_n = -2*n*(-1)^n sinh(pi)/(pi*(1+n^2)). Latihan: Hitung c_0 dan c_n (n != 0) untuk gelombang persegi f(x) = 1 di (0, pi) dan -1 di (-pi, 0). Kunci: c_0 = 0; c_n = (1/(2*pi))*(-int_{-pi}^0 e^(-inx) dx + int_0^pi e^(-inx) dx) = (1 - (-1)^n)/(i*n*pi) = -i*(1 - (-1)^n)/(n*pi) (cocok dengan b_n = -2 Im(c_n) = 2*(1 - (-1)^n)/(n*pi)!).</p>
  <h4>Batas Cakupan</h4>
  <p>Contoh difokuskan pada fungsi eksponensial dan tangga pada [-pi, pi].</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 18 dan dirangkum bersama bentuk trigonometri di Bab 19. Sumber: Kreyszig (2011), §11.4 Example 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil bagian nyata, bukan bagian imajiner, sehingga hasilnya nol.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Tinjauan Terpadu Deret Fourier</h2></summary>

<p><strong>Batas bab:</strong> Tinjauan bersifat ringkasan dan tidak menambah rumus baru. Rincian tiap rumus tetap berada pada bab asalnya.</p>

<p><strong>Catatan:</strong> Bab ini menyatukan seluruh gagasan Buku 34 dalam satu tinjauan: dari gagasan superposisi sampai bentuk kompleks, beserta hal yang perlu diperiksa pada setiap tahap.</p>

  <details>
  <summary><h3>A. Alur dari gelombang ke deret</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menceritakan alur penyusunan deret Fourier dari awal sampai akhir.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gagasan superposisi</li>
    <li>Ortogonalitas</li>
    <li>Perhitungan koefisien</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Alur kerja terpadu dari gelombang ke deret menyusun tahapan berurutan: identifikasi periode/selang -&gt; pilih ekstensi/pergeseran -&gt; cek syarat Dirichlet -&gt; hitung koefisien (simetri/kompleks) -&gt; verifikasi hasil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>5 Tahap Baku: (1) Tetapkan T=2L; (2) Uji simetri &amp; sambungan ujung; (3) Pilih bentuk trigonometri atau kompleks; (4) Hitung koefisien + kasus khusus n; (5) Uji titik kontinu/loncatan &amp; Bessel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Diberikan sinyal gergaji pada [0, 2]: (1) T=2 -&gt; L=1; (2) tidak simetris di 0, geser t=x-1 menjadi ganjil; (3) pilih trigonometri sinus dalam t; (4) b_n = 2(-1)^(n+1)/(n*pi); (5) uji di x=1 menghasilkan 1. Latihan: Urutkan langkah yang benar sebelum menghitung integral koefisien untuk fungsi f(x) = |x| - 1 pada [-2, 2]. Kunci: (1) T=4 -&gt; L=2; (2) uji simetri -&gt; genap (b_n = 0); (3) hitung a_0 dan a_n pada [0, 2] dengan pengali 1/2 dan 2/2; (4) cek di x = 0 dan x = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Merangkum alur pengerjaan Buku 34 secara konseptual.</p>
  <h4>Keterkaitan</h4>
  <p>Memulai bab tinjauan terpadu Bab 19. Sumber: Kreyszig (2011), §11.1-11.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewati tahap pemeriksaan ortogonalitas lalu memakai rumus koefisien tanpa alasan.</p>

  </details>

  <details>
  <summary><h3>B. Rumus pokok dalam satu tempat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan rumus pokok deret Fourier beserta syarat pemakaiannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus suku tetap</li>
    <li>Rumus kosinus dan sinus</li>
    <li>Pembagi dan batas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kumpulan rumus pokok menyatukan seluruh rumus koefisien periode 2*pi, periode 2L, setengah periode genap/ganjil, bentuk kompleks, dan Parseval dalam satu acuan tunggal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periode 2L: a_0=(1/(2L)) int_{-L}^L f dx, a_n=(1/L) int_{-L}^L f cos(n*pi*x/L) dx, b_n=(1/L) int_{-L}^L f sin(n*pi*x/L) dx; Kompleks: c_n=(1/(2L)) int_{-L}^L f e^(-i*n*pi*x/L) dx; Parseval: (1/L) int_{-L}^L f^2 dx = 2 a_0^2 + sum(a_n^2 + b_n^2) = 2 sum |c_n|^2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Membandingkan pembagi 2L pada a_0 = (1/(2L)) int_{-L}^L f dx dengan pembagi L pada ekstensi genap a_0 = (1/L) int_0^L f dx: keduanya konsisten karena f genap memenuhi int_{-L}^L f dx = 2 int_0^L f dx! Latihan: Tulis rumus Parseval dalam bentuk koefisien c_n untuk periode T = 2*pi (L = pi). Kunci: (1/(2*pi)) integral_{-pi}^pi |f(x)|^2 dx = sum_{n=-infinity}^infinity |c_n|^2.</p>
  <h4>Batas Cakupan</h4>
  <p>Semua rumus mengasumsikan konvensi a_0 (bukan a_0/2).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi lembar rujukan utama untuk Bab 20 dan Bab 21. Sumber: Kreyszig (2011), §11.1-11.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur pembagi 2π dan 2L sehingga rumusnya tidak konsisten dengan periode yang dipakai.</p>

  </details>

  <details>
  <summary><h3>C. Hal yang wajib diperiksa sebelum menghitung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun daftar pemeriksaan sebelum perhitungan koefisien dimulai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Periode dan selang</li>
    <li>Paritas fungsi</li>
    <li>Titik loncatan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daftar periksa pra-hitung memastikan tidak ada kesalahan dasar sebelum memulai integrasi panjang: nilai L, simetri, titik loncatan/singularitas, serta penyebut khusus seperti n = 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek 4 butir: (1) L = T/2; (2) simetri pada [-L, L]; (3) integral mutlak &lt; infinity; (4) pisahkan n yang membuat penyebut rumus umum nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebelum mengintegralkan f(x) = sin(2x) cos(nx) pada [0, pi], cek penyebut (4 - n^2) akan nol di n = 2, sehingga kasus n = 2 wajib dipisahkan. Latihan: Periksa apakah f(x) = ln|x| pada [-1, 1] memenuhi syarat integrabilitas mutlak Dirichlet. Kunci: integral_{-1}^1 |ln|x|| dx = 2 integral_0^1 (-ln x) dx = 2 [x - x ln x]_0^1 = 2 &lt; infinity, sehingga terintegralkan mutlak (meski tak terbatas di x = 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya pemeriksaan pra-komputasi dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 6E dan Bab 12. Sumber: Dawkins, Paul's Online Math Notes (Fourier Series).</p>
  <h4>Kesalahan umum</h4>
  <p>Melewati pemeriksaan titik loncatan lalu memakai nilai deret di titik itu sebagai nilai fungsi.</p>

  </details>

  <details>
  <summary><h3>D. Kesetaraan bentuk trigonometri dan kompleks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa kedua bentuk deret menghasilkan gelombang yang sama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus Euler</li>
    <li>Hubungan koefisien</li>
    <li>Pemeriksaan nilai</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesetaraan aljabar penuh antara bentuk trigonometri dan kompleks memastikan kedua cara menghasilkan fungsi limit dan distribusi energi yang identik untuk fungsi real.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>c_n e^(i*n*pi*x/L) + c_{-n} e^(-i*n*pi*x/L) = a_n cos(n*pi*x/L) + b_n sin(n*pi*x/L) bila c_n = (a_n - i b_n)/2 dan c_{-n} = (a_n + i b_n)/2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Suku n = +/-1 dengan c_1 = -2i/pi dan c_{-1} = +2i/pi menghasilkan (-2i/pi)(cos x + i sin x) + (2i/pi)(cos x - i sin x) = (4/pi) sin x. Latihan: Ubah suku kompleks (-3 + 4i) e^(i*3x) + (-3 - 4i) e^(-i*3x) menjadi bentuk a_3 cos(3x) + b_3 sin(3x). Kunci: a_3 = 2*(-3) = -6; b_3 = -2*(4) = -8, jadi -6 cos(3x) - 8 sin(3x).</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus fungsi bernilai real.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan Bab 18 Subbab C dan D. Sumber: Kreyszig (2011), §11.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan bagian nyata kedua bentuk lalu menyimpulkan keduanya tidak setara.</p>

  </details>

  <details>
  <summary><h3>E. Peta kesulitan soal deret Fourier</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperkirakan tingkat kesulitan soal dari ciri fungsinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi mulus</li>
    <li>Fungsi berloncatan</li>
    <li>Fungsi berganti rumus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta kesulitan soal membedakan tingkat tuntutan teknis soal deret Fourier: Level 1 (simetri langsung, 0-1 integrasi), Level 2 (integrasi parsial 1-2x atau selang [0, 2L]), Level 3 (identitas Parseval &amp; penjumlahan deret), dan Level 4 (analisis spektrum/sinyal).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan strategi bertingkat: kuasai Level 1-2 sebelum masuk ke pembuktian identitas deret bilangan (Level 3) dan studi kasus sinyal (Level 4).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Soal gelombang persegi adalah Level 1, f(x) = x^2 pada [0, 2] adalah Level 2, membuktikan sum 1/n^4 = pi^4/90 adalah Level 3. Latihan: Klasifikasikan tingkat soal 'Gunakan deret Fourier f(x) = |x| pada [-pi, pi] untuk menghitung nilai eksak sum_{k=0}^infinity 1/(2k+1)^2'. Kunci: Level 2-3 (menghitung deret fungsi genap sederhana lalu mengevaluasi di x = 0 untuk identitas deret bilangan).</p>
  <h4>Batas Cakupan</h4>
  <p>Klasifikasi pedagogis untuk latihan mandiri.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 19 dan membuka latihan aplikasi Bab 20. Sumber: Kreyszig (2011), §11.1-11.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua soal deret Fourier sama panjangnya sehingga perencanaan waktu meleset.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Latihan Aplikasi Lintas Topik: Transformasi dan Identitas Fourier</h2></summary>

<p><strong>Batas bab:</strong> Latihan dibatasi pada identitas yang muncul dari titik tertentu dan dari identitas Parseval. Pembahasan transformasi Fourier sebagai alat lanjut tidak dilakukan.</p>

<p><strong>Catatan:</strong> Bab ini memakai deret Fourier untuk memperoleh identitas bilangan dan memeriksa kesetaraan nilai, sekaligus melatih peralihan antara bentuk trigonometri dan bentuk kompleks.</p>

  <details>
  <summary><h3>A. Identitas dari nilai deret di satu titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperoleh identitas bilangan dengan memasukkan satu nilai ke dalam deret Fourier.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan titik</li>
    <li>Deret bilangan</li>
    <li>Penyelesaian identitas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mengevaluasi deret Fourier yang sudah terhitung pada satu titik x_0 (titik kontinu atau loncatan) menurut Teorema Konvergensi Dirichlet menghasilkan identitas jumlah deret bilangan takhingga secara eksak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan x = x_0 ke S(x) = f(x_0) (jika kontinu) atau [f(x_0^-) + f(x_0^+)]/2 (jika loncatan), lalu selesaikan untuk bentuk sum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari x^2 ~ pi^2/3 + 4 sum_{n=1}^infinity ((-1)^n / n^2) cos(nx) pada [-pi, pi]: di x = pi (kontinu di nilai pi^2), pi^2 = pi^2/3 + 4 sum 1/n^2 =&gt; sum 1/n^2 = pi^2/6. Latihan: Substitusikan x = 0 pada deret f(x) = |x| ~ pi/2 - (4/pi) sum_{k=0}^infinity cos((2k+1)x)/(2k+1)^2 untuk menentukan nilai sum_{k=0}^infinity 1/(2k+1)^2. Kunci: 0 = pi/2 - (4/pi) sum 1/(2k+1)^2 =&gt; sum_{k=0}^infinity 1/(2k+1)^2 = pi^2/8.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk deret bilangan konvergen yang dapat diturunkan dari titik uji fungsi.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 6 Subbab B-C dalam latihan identitas bilangan. Sumber: Kreyszig (2011), §11.1-11.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan titik loncatan lalu memakai nilai fungsi, bukan rata-rata dua sisinya.</p>

  </details>

  <details>
  <summary><h3>B. Identitas dari Parseval</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperoleh identitas jumlah kuadrat lewat Parseval.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Energi rata-rata</li>
    <li>Kuadrat koefisien</li>
    <li>Penyelesaian deret</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan identitas Parseval memanfaatkan kesamaan energi untuk memperoleh jumlah deret kuadrat koefisien (seperti sum 1/n^4 atau sum 1/(2k+1)^4) yang tidak bisa didapat dari substitusi satu titik saja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1/L) integral_{-L}^L [f(x)]^2 dx = 2 a_0^2 + sum_{n=1}^infinity (a_n^2 + b_n^2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari deret f(x) = |x| pada [-pi, pi] (a_0 = pi/2, a_{2k+1} = -4/((2k+1)^2 pi)): ruas kiri = (1/pi)*(2 pi^3/3) = 2*pi^2/3; coba dengan f(x) = pi*x - x^2 di [0, pi] (deret sinus b_n = 8/(n^3 pi) untuk n ganjil) memberi sum 1/(2k+1)^6 = pi^6/960. Latihan: Gunakan f(x) = x pada [-1, 1] (b_n = 2(-1)^(n+1)/(n*pi)) dan Parseval untuk menghitung sum_{n=1}^infinity 1/n^2. Kunci: Ruas kiri = integral_{-1}^1 x^2 dx = 2/3; ruas kanan = sum 4/(n^2 pi^2); jadi sum 1/n^2 = (2/3)*(pi^2/4) = pi^2/6.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada fungsi polinomial hingga derajat 2 agar integral kuadrat mudah dihitung.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 10 Subbab C dalam soal lintas topik. Sumber: Kreyszig (2011), §11.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa faktor seperdua sehingga deret yang diperoleh bernilai dua kali terlalu besar.</p>

  </details>

  <details>
  <summary><h3>C. Latihan peralihan ke bentuk kompleks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah deret trigonometri ke bentuk kompleks dan sebaliknya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus Euler</li>
    <li>Penggabungan suku</li>
    <li>Pemeriksaan hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan peralihan ke bentuk kompleks melatih mengubah deret trigonometri ke bentuk sum c_n e^(i*n*pi*x/L) dan menghitung c_n langsung dari integral eksponensial untuk fungsi yang mengandung e^(ax).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>c_n = (a_n - i b_n)/2 untuk n &gt;= 1, c_{-n} = conj(c_n) untuk f real, dan c_0 = a_0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Gelombang segitiga f(x) = |x| memiliki a_0 = pi/2 dan a_{2k+1} = -4/((2k+1)^2 pi), b_n = 0; dalam bentuk kompleks c_0 = pi/2, c_{2k+1} = c_{-(2k+1)} = -2/((2k+1)^2 pi), dan c_{2k} = 0. Latihan: Ubah deret f(x) = 3 + 2 cos(pi*x) - 4 sin(2*pi*x) ke bentuk kompleks sum c_n e^(i*n*pi*x). Kunci: c_0 = 3, c_1 = c_{-1} = 1, c_2 = 2i, c_{-2} = -2i (karena -4 sin = -4*(e^(i2pix) - e^(-i2pix))/(2i) = 2i e^(i2pix) - 2i e^(-i2pix)).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk sinyal real terhingga atau berkoefisien eksplisit.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 18 Subbab B-C. Sumber: Kreyszig (2011), §11.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan suku tanpa memasangkan indeks negatifnya sehingga deretnya tidak setara.</p>

  </details>

  <details>
  <summary><h3>D. Latihan membandingkan dua cara memperoleh nilai</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan nilai yang diperoleh dari deret dan dari rumus tertutup.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai dari deret</li>
    <li>Nilai dari rumus</li>
    <li>Kesimpulan kesetaraan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Membandingkan dua cara memperoleh nilai yang sama (misalnya integrasi parsial langsung vs substitusi pergeseran, atau substitusi titik vs Parseval) melatih kemampuan memeriksa konsistensi hasil secara mandiri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan masalah dengan Metode A (mis. trigonometri [-L, L]) dan Metode B (mis. kompleks atau pemetaan u = pi*x/L), lalu buktikan kedua ekspresi identik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menghitung sum 1/(2k+1)^2 dengan x = 0 pada |x| (Subbab A) dan dengan Parseval pada gelombang persegi +/-1 (Bab 10B) sama-sama menghasilkan pi^2/8. Latihan: Hitung a_0 untuk f(x) = (x - 1)^2 pada [0, 2] dengan (a) integrasi langsung pada [0, 2] dan (b) pergeseran t = x - 1 ke [-1, 1]. Kunci: (a) (1/2)*[(x-1)^3/3]_0^2 = (1/2)*(2/3) = 1/3; (b) (1/2) integral_{-1}^1 t^2 dt = 1/3 (identik).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada verifikasi silang antar metode Buku 34.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat keandalan perhitungan dari Bab 4, 9, 10, dan 18. Sumber: Kreyszig (2011), §11.1-11.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan deret terpotong dengan nilai fungsi di titik loncatan sehingga selisihnya selalu besar.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menyusun deret dari grafik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun deret dari grafik fungsi tanpa rumus tertulis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembacaan grafik</li>
    <li>Penentuan rumus bagian</li>
    <li>Perhitungan koefisien</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menyusun deret Fourier langsung dari gambar grafik periodik menuntut pembaca mengekstrak persamaan garis lurus f(x) pada setiap segmen, menentukan periode 2L, membaca simetri, dan menghitung koefisiennya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Baca T = 2L dari sumbu mendatar. 2. Tulis rumus analitik tiap segmen garis pada [-L, L] atau [0, 2L]. 3. Cek simetri grafik. 4. Hitung a_0, a_n, b_n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Grafik berupa pulsa segitiga simetris bernilai 0 pada [-2, -1] dan [1, 2], naik linear dari (-1, 0) ke (0, 1) dan turun dari (0, 1) ke (1, 0): periode T = 4 (L = 2), fungsi genap (b_n = 0), a_0 = (1/2)*(luas segitiga = 1) = 1/2, dan a_n = integral_0^1 (1 - x) cos(n*pi*x/2) dx = 4*(1 - cos(n*pi/2))/(n^2 pi^2). Latihan: Grafik fungsi ganjil periode 2 bernilai +3 pada (0, 1) dan -3 pada (-1, 0). Tulis persamaan f(x) dan suku pertamanya. Kunci: L = 1, f(x) = 3 (0 &lt; x &lt; 1) dan -3 (-1 &lt; x &lt; 0); suku pertamanya b_1 sin(pi*x) = (12/pi) sin(pi*x).</p>
  <h4>Batas Cakupan</h4>
  <p>Grafik dibatasi pada segmen garis lurus dan kurva kuadrat sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 20 dan menjadi bekal langsung studi kasus sinyal Bab 21. Sumber: Kreyszig (2011), §11.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca grafik pada satu bagian saja lalu memakai rumusnya untuk seluruh selang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Studi Kasus: Menganalisis Sinyal Periodik dengan Deret Fourier</h2></summary>

<p><strong>Batas bab:</strong> Studi kasus dibatasi pada satu sinyal kotak simetris. Pola pengerjaannya dapat dipindahkan ke sinyal lain, tetapi tidak dibahas sebagai algoritme umum.</p>

<p><strong>Catatan:</strong> Bab ini menuntun satu analisis lengkap: dari pembacaan sinyal berbentuk kotak, perhitungan koefisien, sampai penentuan jumlah suku yang memadai untuk pengamatan tertentu.</p>

  <details>
  <summary><h3>A. Membaca sinyal dan menetapkan model</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah keterangan sinyal menjadi fungsi periodik yang siap diolah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tinggi dan lebar pulsa</li>
    <li>Periode</li>
    <li>Penulisan fungsi bagian</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tahap pertama studi kasus mengubah deskripsi sinyal listrik atau mekanik terukur (amplitudo, periode/frekuensi, siklus kerja/duty cycle, dan offset DC) menjadi fungsi sepotong-sepotong f(t) pada satu periode.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan periode T = 1/f_0 (L = T/2), amplitudo puncak, nilai dasar, dan definisi f(t) pada [-L, L] atau [0, T].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sinyal jam digital 50 Hz bertegangan 0 V pada paruh pertama dan +5 V pada paruh kedua memiliki T = 0.02 s (L = 0.01 s), f(t) = 0 pada (-0.01, 0) dan 5 pada (0, 0.01). Latihan: Modelkan sinyal kotak simetris frekuensi 100 Hz yang berayun antara -3 V dan +3 V pada [-L, L]. Kunci: T = 0.01 s -&gt; L = 0.005 s; f(t) = -3 untuk t in (-0.005, 0) dan +3 untuk t in (0, 0.005).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya sinyal periodik ideal dengan tepi vertikal sempurna.</p>
  <h4>Keterkaitan</h4>
  <p>Memulai alur studi kasus akhir Bab 21. Sumber: Kreyszig (2011), §11.1-11.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan periode dari lebar pulsa sehingga panjang gelombang penuhnya salah.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa simetri dan memilih bentuk deret</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih bentuk deret berdasarkan simetri sinyal yang dimodelkan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Simetri terhadap sumbu tegak</li>
    <li>Simetri terhadap titik asal</li>
    <li>Bentuk deret</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Memeriksa simetri sinyal setelah mengurangi komponen rata-rata DC a_0 langsung menyederhanakan sinyal kotak 0..V menjadi komponen konstan V/2 ditambah gelombang persegi ganjil murni +/-V/2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>f(t) = a_0 + g(t), dengan a_0 = (V_maks + V_min)/2 (untuk duty cycle 50%) dan g(t) ganjil murni.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sinyal 0 V dan +5 V memiliki a_0 = 2.5 V, sedangkan sisanya g(t) bernilai -2.5 V di (-L, 0) dan +2.5 V di (0, L) bersifat ganjil sehingga seluruh a_n = 0 (n &gt;= 1). Latihan: Untuk sinyal 2 V (paruh negatif) dan 10 V (paruh positif) pada [-L, L], tentukan a_0 dan apakah ada koefisien a_n (n &gt;= 1) yang tak nol. Kunci: a_0 = (2 + 10)/2 = 6 V; sisanya +/-4 V bersifat ganjil sehingga seluruh a_n = 0 untuk n &gt;= 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Duty cycle 50% menghasilkan g(t) ganjil murni; duty cycle selain 50% memunculkan pula suku kosinus.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 5 dan Bab 9 Subbab C dalam penyederhanaan sinyal. Sumber: Kreyszig (2011), §11.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih deret sinus untuk sinyal genap sehingga suku tetapnya hilang.</p>

  </details>

  <details>
  <summary><h3>C. Menghitung koefisien sinyal kotak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung koefisien deret sinyal kotak secara lengkap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku tetap</li>
    <li>Koefisien kosinus</li>
    <li>Indeks yang lenyap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menghitung koefisien sinyal kotak g(t) beramplitudo A = (V_maks - V_min)/2 menghasilkan deret sinus murni berharmonik ganjil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>f(t) ~ a_0 + (4A/pi) sum_{k=0}^infinity [sin((2k+1)*pi*t/L) / (2k+1)], dengan hanya harmonik ganjil n = 1, 3, 5, ... yang hadir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk sinyal 0..5 V (T = 0.02 s, L = 0.01 s, a_0 = 2.5, A = 2.5): f(t) ~ 2.5 + (10/pi)*(sin(100*pi*t) + (1/3)sin(300*pi*t) + (1/5)sin(500*pi*t) + ...). Latihan: Hitung nilai koefisien b_1, b_2, b_3, dan b_5 untuk sinyal kotak -3 V sampai +3 V (A = 3). Kunci: b_1 = 12/pi ≈ 3.8197, b_2 = 0, b_3 = 4/pi ≈ 1.2732, b_5 = 12/(5*pi) ≈ 0.7639.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk sinyal kotak dengan duty cycle 50%.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan evaluasi energi dan penentuan jumlah suku pada Subbab D. Sumber: Kreyszig (2011), §11.1-11.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus koefisien sinus untuk sinyal genap sehingga hasilnya nol di semua indeks.</p>

  </details>

  <details>
  <summary><h3>D. Menentukan jumlah suku untuk pengamatan tertentu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan jumlah suku yang memadai untuk pengamatan di titik tertentu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jarak dari loncatan</li>
    <li>Amplitudo harmonik</li>
    <li>Ketelitian yang diminta</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penentuan jumlah suku N pada studi kasus sinyal kotak memakai kriteria energi Parseval (berapa % energi sinyal yang harus dipertahankan) dan jarak pengamatan terhadap titik transisi t = 0 (menghindari pita Gibbs).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Fraksi energi g(t) dari M harmonik ganjil pertama: E_M / E_total = (8/pi^2) sum_{k=0}^{M-1} 1/(2k+1)^2; jarak aman lonjakan Gibbs: |t| &gt; pi*L / (2M).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mempertahankan 3 harmonik ganjil (n = 1, 3, 5) menangkap (8/pi^2)*(1 + 1/9 + 1/25) ≈ 93.3% energi komponen AC (dan &gt;96% total energi sinyal 0..5 V termasuk DC!), sedangkan di t = 0.005 s (tengah pulsa) S_5 = 2.5 + (10/pi)*(1 - 1/3 + 1/5) = 5.258 V. Latihan: Berapa % energi komponen AC (tanpa DC) yang tertangkap bila hanya 2 harmonik ganjil pertama (n = 1 dan n = 3) dipertahankan? Kunci: (8/pi^2)*(1 + 1/9) = 0.81057*(1.1111) ≈ 90.06%.</p>
  <h4>Batas Cakupan</h4>
  <p>Kriteria berdasarkan energi L^2, bukan batas galat titik maksimum (karena sinyal kotak tidak konvergen seragam).</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 10, Bab 11, dan Bab 17D-E. Sumber: Kreyszig (2011), §11.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai jumlah suku yang sama untuk semua titik pengamatan tanpa memeriksa jaraknya ke loncatan.</p>

  </details>

  <details>
  <summary><h3>E. Menafsirkan hasil analisis sinyal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan hasil analisis dalam bahasa sinyal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Harmonik dominan</li>
    <li>Pengaruh lebar pulsa</li>
    <li>Kesimpulan analisis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penafsiran hasil analisis sinyal membaca makna fisis dari komponen DC, harmonik dominan, lonjakan Gibbs di tepi transisi, dan implikasi penyaringan (filtering) harmonik tinggi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hubungkan temuan matematis ke gejala nyata: a_0 = tegangan rata-rata; harmonik ke-3 dan ke-5 membentuk tepi curam; memotong harmonik di atas N membulatkan sudut kotak dan memunculkan dering (ringing) Gibbs ~9%.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada sinyal 0..5 V, lonjakan Gibbs sekitar 0.0895 * 5 ≈ 0.45 V di atas 5 V (mencapai ~5.45 V) dan -0.45 V di bawah 0 V menjelaskan mengapa saluran komunikasi berlebar pita terbatas mengalami dering di tepi pulsa. Latihan: Jika saluran transmisi meloloskan DC hingga 250 Hz pada sinyal kotak 50 Hz (0..5 V), harmonik mana saja yang lolos dan berapa % energi AC yang tersisa? Kunci: Frekuensi 50 Hz (n=1), 150 Hz (n=3), dan 250 Hz (n=5) lolos; energi AC tersisa ≈ 93.3%.</p>
  <h4>Batas Cakupan</h4>
  <p>Penafsiran bersifat matematis-fisis dasar tanpa rancangan tapis elektronik (cakupan Bidang 04 Kelistrikan).</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan analisis Fourier Buku 34 dengan aplikasi rekayasa. Sumber: Kreyszig (2011), §11.1 &amp; §11.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan gejala hanya dari satu harmonik tanpa memeriksa kehadiran harmonik lain.</p>

  </details>

  <details>
  <summary><h3>F. Menyusun laporan analisis singkat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun laporan analisis sinyal beserta batas keberlakuannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model sinyal</li>
    <li>Bentuk deret</li>
    <li>Batas keberlakuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laporan analisis singkat merangkum model periodik, simetri, rumus deret eksplisit, tabel spektrum 5 harmonik pertama, analisis energi Parseval, serta catatan batas lonjakan Gibbs, dan menutup Buku 34 sebagai jembatan menuju Persamaan Diferensial (Buku 35-37).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Format 5 bagian: (1) Model f(t) &amp; periode T; (2) Simetri &amp; bentuk deret; (3) Tabel spektrum (n, f_n, A_n, % energi); (4) Verifikasi titik tengah &amp; catatan Gibbs; (5) Kesimpulan analisis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Laporan lengkap sinyal 0..5 V (50 Hz) menyajikan f(t) ~ 2.5 + (10/pi) sum sin((2k+1)*100*pi*t)/(2k+1), energi total (1/T) int f^2 dt = 12.5 (DC = 6.25, AC = 6.25), 3 harmonik ganjil menangkap 93.3% energi AC, dan overshoot Gibbs dibatasi ~5.45 V di dekat t = 0. Latihan: Verifikasi kecocokan Parseval untuk sinyal 0..5 V di atas: hitung jumlah DC^2 + energi AC total dan cocokkan dengan (1/0.02) integral_0^0.02 f(t)^2 dt. Kunci: Integral = (1/0.02)*integral_0.01^0.02 25 dt = 12.5; sementara a_0^2 + (1/2) sum b_n^2 = 2.5^2 + (1/2)*(100/pi^2)*(pi^2/8) = 6.25 + 6.25 = 12.5 (cocok tepat!).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup seluruh rangkaian rumpun 05 (Barisan, Deret, dan Aproksimasi) dan menyerahkan persamaan diferensial penuh ke Buku 35-37.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 21 dan Buku 34 secara tuntas, membuka rumpun 06 (Kalkulus Terapan dan Lanjutan: Buku 35). Sumber: Kreyszig (2011), §11.1-11.5; Boyce &amp; DiPrima (2012), §10.2-10.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyerahkan deret tanpa menyebut batas keberlakuannya di dekat loncatan.</p>

  </details>

</details>


<h2>Daftar Pustaka Utama</h2>
<ul>
  <li>Kreyszig, E. (2011). <em>Advanced Engineering Mathematics</em> (ed. ke-10, Bab 11: Fourier Analysis). John Wiley &amp; Sons. (<a href="https://iqti.iisc.ac.in/wp-content/uploads/2021/06/FourierAnalysis_Kreyszig.pdf">Materi Analisis Fourier Kreyszig</a>)</li>
  <li>Boyce, W. E., &amp; DiPrima, R. C. (2012). <em>Elementary Differential Equations and Boundary Value Problems</em> (ed. ke-10, Bab 10: Partial Differential Equations and Fourier Series). John Wiley &amp; Sons.</li>
  <li>Dawkins, P. <em>Paul's Online Math Notes: Differential Equations (Fourier Series)</em>. Lamar University. (<a href="https://tutorial.math.lamar.edu/Classes/DE/FourierSeries.aspx">tutorial.math.lamar.edu</a>)</li>
  <li>Strang, G., &amp; Herman, E. (2016). <em>Calculus Volume 2</em>. OpenStax, Rice University. (<a href="https://openstax.org/books/calculus-volume-2/pages/1-introduction">OpenStax Calculus Vol. 2</a>)</li>
</ul>
