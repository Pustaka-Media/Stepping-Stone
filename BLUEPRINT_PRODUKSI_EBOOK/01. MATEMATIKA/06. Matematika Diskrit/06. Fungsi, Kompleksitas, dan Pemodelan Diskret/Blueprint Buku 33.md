<h1>Fungsi Lantai dan Atap</h1>
<h2>Daftar Bab Buku 33</h2>
<p><strong>Batas Cakupan:</strong> Fungsi lantai (floor) dan fungsi atap (ceiling) beserta grafik, pertidaksamaan, sifat dasar, identitas penting, pembagian bulat, perangkap selisih satu, pemetaan penomoran, dan aplikasi pengemasan serta transportasi. Sistem bilangan basis menjadi milik cabang Aritmatika, teorema binomial menjadi milik Buku 07, dan topik lanjutan teori bilangan berada di cabang Teori Bilangan.</p>

<details>
<summary><h2>Bab 1: Gagasan fungsi lantai</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan fungsi lantai (floor) floor(x) sebagai bilangan bulat terbesar yang tidak melebihi x, lengkap dengan notasi, nilai pada bilangan negatif, dan grafiknya.</p>
  <details>
  <summary><h3>A. Definisi fungsi lantai</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan nilai floor(x) untuk bilangan bulat, pecahan positif, dan pecahan negatif.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi formal: floor(x) = max{n in Z : n &lt;= x}.</li><li>Notasi kurung sudut bawah.</li><li>Perilaku pada bilangan bulat (tetap tidak berubah).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>floor(x) adalah bilangan bulat terbesar yang kurang dari atau sama dengan x. Untuk setiap x real berlaku floor(x) &lt;= x &lt; floor(x) + 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) tempatkan x pada garis bilangan, (2) bila x bilangan bulat langsung kembalikan x, (3) bila bukan, geser ke kiri menuju bilangan bulat terdekat.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> floor(3,7) = 3, floor(5) = 5, floor(-2,3) = -3 (bukan -2, karena -3 &lt; -2,3 &lt; -2).<br><strong>Latihan:</strong> Hitung floor(0,99) dan floor(-0,01). <strong>Kunci:</strong> 0 dan -1.</p>
  <h4>Batas Cakupan</h4><p>Fungsi atap (ceiling) dibahas terpisah pada Bab 2.</p>
  <h4>Keterkaitan</h4><p>Fondasi utama untuk seluruh identitas lantai-atap pada Bab 3-4. <strong>Sumber:</strong> Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <em>Concrete Mathematics</em> (2nd ed., Bab 3). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan klasik ialah membulatkan floor(-2,3) menjadi -2 karena mengira lantai selalu membuang tanda desimal ke arah nol.</p>
  </details>
  <details>
  <summary><h3>B. Bagian pecahan dan dekomposisi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memecah sembarang bilangan real x menjadi bagian bulat floor(x) dan bagian pecahan {x}.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi {x} = x - floor(x).</li><li>Rentang wajib: 0 &lt;= {x} &lt; 1 untuk seluruh x real.</li><li>Aplikasi pada bilangan negatif.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Setiap x in R dapat ditulis secara tunggal sebagai x = floor(x) + {x} dengan floor(x) in Z dan 0 &lt;= {x} &lt; 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) hitung floor(x), (2) kurangkan x - floor(x), (3) pastikan hasilnya berada pada selang [0, 1).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk x = -3,2: floor(-3,2) = -4, sehingga {-3,2} = -3,2 - (-4) = 0,8.<br><strong>Latihan:</strong> Tentukan {4,75} dan {-0,25}. <strong>Kunci:</strong> 0,75 dan 0,75.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fungsi bagian pecahan dalam analisis Fourier.</p>
  <h4>Keterkaitan</h4><p>Mempermudah pembuktian sifat geser bilangan bulat pada Bab 3. <strong>Sumber:</strong> Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <em>Concrete Mathematics</em> (2nd ed., Bab 3). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Menulis {-3,2} = -0,2 padahal bagian pecahan {x} selalu bernilai non-negatif.</p>
  </details>
  <details>
  <summary><h3>C. Grafik fungsi lantai (tangga)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca dan menggambar grafik fungsi tangga y = floor(x) dengan titik penuh di kiri dan titik kosong di kanan.</p>
  <h4>Poin bahasan</h4><ul><li>Interval konstan [n, n+1) dengan nilai y = n.</li><li>Titik lompatan (diskontinuitas) di setiap bilangan bulat.</li><li>Sifat fungsi monoton tak turun.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap n in Z, floor(x) = n jika dan hanya jika n &lt;= x &lt; n + 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) gambar garis mendatar setinggi n dari x=n hingga x=n+1, (2) beri bulatan penuh di (n, n) dan bulatan kosong di (n+1, n).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada x=2, kurva melompat dari nilai 1 (mendekati 2 dari kiri) menjadi nilai tepat 2.<br><strong>Latihan:</strong> Pada selang x mana berlaku floor(x) = -2? <strong>Kunci:</strong> -2 &lt;= x &lt; -1.</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau grafik dasar y = floor(x) tanpa transformasi skala rumit.</p>
  <h4>Keterkaitan</h4><p>Memberi intuisi visual batas pertidaksamaan Bab 3A. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 2.3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Tertukar meletakkan bulatan penuh di kanan dan bulatan kosong di kiri sehingga nilai di bilangan bulat menjadi salah.</p>
  </details>
  <details>
  <summary><h3>D. Menyelesaikan pertidaksamaan lantai dasar</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah persamaan floor(x) = n menjadi interval pertidaksamaan kontinu n &lt;= x &lt; n + 1.</p>
  <h4>Poin bahasan</h4><ul><li>Ekuivalensi: floor(x) = n iff n &lt;= x &lt; n+1.</li><li>Ekuivalensi: floor(x) &lt; n iff x &lt; n.</li><li>Ekuivalensi: floor(x) &gt;= n iff x &gt;= n.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Empat aturan emas (untuk n in Z, x in R): floor(x) &lt; n &lt;=&gt; x &lt; n; floor(x) &gt;= n &lt;=&gt; x &gt;= n; floor(x) &lt;= n &lt;=&gt; x &lt; n+1; floor(x) &gt; n &lt;=&gt; x &gt;= n+1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) pastikan n bilangan bulat, (2) terapkan aturan emas sesuai tanda pertidaksamaan, (3) uji satu titik di dalam dan di batas interval.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Selesaikan floor(2x) = 3: 3 &lt;= 2x &lt; 4 -&gt; 1,5 &lt;= x &lt; 2.<br><strong>Latihan:</strong> Selesaikan floor(x/3) = 2! <strong>Kunci:</strong> 2 &lt;= x/3 &lt; 3 -&gt; 6 &lt;= x &lt; 9.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan terbatas pada pertidaksamaan linear satu variabel.</p>
  <h4>Keterkaitan</h4><p>Kunci utama untuk membuktikan identitas Bab 4. <strong>Sumber:</strong> Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <em>Concrete Mathematics</em> (2nd ed., Bab 3). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Menulis floor(x) = 3 sebagai 3 &lt;= x &lt;= 4 (memasukkan angka 4 padahal floor(4)=4).</p>
  </details>
  <details>
  <summary><h3>E. Latihan fungsi lantai positif dan negatif</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih perhitungan cepat floor(x) pada pecahan, akar, dan ekspresi campuran positif-negatif.</p>
  <h4>Poin bahasan</h4><ul><li>Penaksiran akar tak eksak seperti floor(sqrt(50)).</li><li>Penggunaan nilai aproksimasi pi dan e.</li><li>Perhitungan berantai ekspresi sederhana.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk m in N, floor(sqrt(m)) = k iff k^2 &lt;= m &lt; (k+1)^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) apit nilai di dalam lantai di antara dua bilangan bulat berurutan, (2) pilih batas bawahnya.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> 7^2=49 &lt;= 50 &lt; 64=8^2, maka floor(sqrt(50)) = 7. Juga floor(-pi) = -4.<br><strong>Latihan:</strong> Hitung floor(e) + floor(-e) (dengan e ≈ 2,718)! <strong>Kunci:</strong> 2 + (-3) = -1.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penjumlahan lantai berindeks (sum floor).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan ketelitian sebelum masuk ke fungsi atap Bab 2. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 2.3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Menjawab floor(e) + floor(-e) = 0 karena menyangka keduanya saling meniadakan seperti x + (-x).</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan batas selang lantai</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum empat aturan emas pertidaksamaan lantai dan contoh batas inklusif-eksklusifnya.</p>
  <h4>Poin bahasan</h4><ul><li>floor(x) = n &lt;=&gt; n &lt;= x &lt; n+1.</li><li>floor(x) &lt; n &lt;=&gt; x &lt; n dan floor(x) &gt;= n &lt;=&gt; x &gt;= n.</li><li>Pengecekan batas kiri penuh dan kanan kosong.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Selang setengah terbuka [n, n+1) memuat n tetapi tidak memuat n+1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) pastikan n bulat, (2) ubah tanda lantai menjadi pertidaksamaan kontinu, (3) uji titik ujung.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> floor(x) &lt;= 5 ekuivalen dengan x &lt; 6.<br><strong>Latihan:</strong> Tentukan selang untuk floor(x) &gt; 2! <strong>Kunci:</strong> x &gt;= 3.</p>
  <h4>Batas Cakupan</h4><p>Hanya merangkum pertidaksamaan dasar fungsi lantai Bab 1.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 sebagai persiapan langsung Bab 2. <strong>Sumber:</strong> Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <em>Concrete Mathematics</em> (2nd ed., Bab 3). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Menulis floor(x) &lt;= 5 sebagai x &lt;= 5 padahal x = 5,9 juga memenuhi floor(5,9) = 5.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Gagasan fungsi atap</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan fungsi atap (ceiling) ceil(x) sebagai bilangan bulat terkecil yang tidak kurang dari x, grafik tangganya, serta simetrinya terhadap fungsi lantai.</p>
  <details>
  <summary><h3>A. Definisi fungsi atap</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan nilai ceil(x) untuk bilangan bulat, desimal positif, dan desimal negatif.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi formal: ceil(x) = min{n in Z : n &gt;= x}.</li><li>Rentang pertidaksamaan: ceil(x) - 1 &lt; x &lt;= ceil(x).</li><li>Perilaku pada bilangan bulat (tetap sama).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>ceil(x) adalah bilangan bulat terkecil yang lebih besar dari atau sama dengan x.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) bila x bulat kembalikan x, (2) bila bukan bulat geser ke kanan menuju bilangan bulat terdekat.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> ceil(3,1) = 4, ceil(5) = 5, ceil(-2,7) = -2 (karena -2 &gt; -2,7).<br><strong>Latihan:</strong> Hitung ceil(0,01) dan ceil(-0,99). <strong>Kunci:</strong> 1 dan 0.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencampurkan pembulatan atap dengan pembulatan ke bilangan bulat terdekat (round half up).</p>
  <h4>Keterkaitan</h4><p>Melengkapi fungsi lantai Bab 1. <strong>Sumber:</strong> Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <em>Concrete Mathematics</em> (2nd ed., Bab 3). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan ceil(-2,7) menjadi -3 karena mengira atap selalu menambah besar nilai mutlak.</p>
  </details>
  <details>
  <summary><h3>B. Grafik dan interval fungsi atap</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggambar grafik tangga y = ceil(x) dengan titik kosong di kiri dan titik penuh di kanan.</p>
  <h4>Poin bahasan</h4><ul><li>Interval konstan (n-1, n] bernilai n.</li><li>Arah bulatan penuh berlawanan dengan grafik fungsi lantai.</li><li>Titik potong kedua grafik tepat di semua bilangan bulat.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap n in Z, ceil(x) = n jika dan hanya jika n - 1 &lt; x &lt;= n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) gambar ruas garis mendatar setinggi n pada (n-1, n], (2) beri bulatan kosong di kiri dan penuh di kanan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada x=3, kurva bernilai tepat 3 dan untuk semua x di (2, 3] tetap bernilai 3.<br><strong>Latihan:</strong> Pada selang x mana berlaku ceil(x) = -1? <strong>Kunci:</strong> -2 &lt; x &lt;= -1.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas grafik dasar y = ceil(x).</p>
  <h4>Keterkaitan</h4><p>Memperjelas perbedaan batas selang terbuka-tertutup terhadap Bab 1C. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 2.3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan selang ceil(x) = n dengan selang floor(x) = n.</p>
  </details>
  <details>
  <summary><h3>C. Pertidaksamaan atap dasar</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah pernyataan ceil(x) terhadap bilangan bulat n menjadi pertidaksamaan real biasa.</p>
  <h4>Poin bahasan</h4><ul><li>ceil(x) &gt; n &lt;=&gt; x &gt; n.</li><li>ceil(x) &lt;= n &lt;=&gt; x &lt;= n.</li><li>ceil(x) &lt; n &lt;=&gt; x &lt;= n - 1; ceil(x) &gt;= n &lt;=&gt; x &gt; n - 1.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk n in Z dan x in R: ceil(x) = n &lt;=&gt; n - 1 &lt; x &lt;= n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) pilih aturan batas atap yang tepat, (2) selesaikan pertidaksamaan linear untuk x, (3) verifikasi titik ujung.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Selesaikan ceil(2x) = 5: 4 &lt; 2x &lt;= 5 -&gt; 2 &lt; x &lt;= 2,5.<br><strong>Latihan:</strong> Selesaikan ceil(x/4) = 3! <strong>Kunci:</strong> 2 &lt; x/4 &lt;= 3 -&gt; 8 &lt; x &lt;= 12.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada pertidaksamaan linear satu variabel.</p>
  <h4>Keterkaitan</h4><p>Pasangan langsung Bab 1D. <strong>Sumber:</strong> Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <em>Concrete Mathematics</em> (2nd ed., Bab 3). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan titik kiri n-1 ke dalam himpunan solusi ceil(x) = n.</p>
  </details>
  <details>
  <summary><h3>D. Hubungan refleksi floor(-x) dan -ceil(x)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan sifat pencerminan floor(-x) = -ceil(x) dan ceil(-x) = -floor(x).</p>
  <h4>Poin bahasan</h4><ul><li>Alasan geometris: mencerminkan garis bilangan membalik arah “kiri” dan “kanan”.</li><li>Bukti aljabar singkat dua baris.</li><li>Pemanfaatan praktis untuk mengubah hitung negatif ke positif.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk seluruh x in R berlaku floor(-x) = -ceil(x) dan ceil(-x) = -floor(x).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) tulis floor(-x) = -ceil(x), (2) hitung ceil(x) pada angka positif, (3) bubuhkan tanda negatif di depan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> floor(-4,2) = -ceil(4,2) = -5. Dan ceil(-4,2) = -floor(4,2) = -4.<br><strong>Latihan:</strong> Hitung ceil(-7/3) memakai sifat refleksi! <strong>Kunci:</strong> -floor(7/3) = -floor(2,33) = -2.</p>
  <h4>Batas Cakupan</h4><p>Berlaku universal untuk seluruh x real, bulat maupun pecahan.</p>
  <h4>Keterkaitan</h4><p>Menyederhanakan seluruh kasus negatif di Bab 3 dan 4. <strong>Sumber:</strong> Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <em>Concrete Mathematics</em> (2nd ed., Bab 3). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Salah mengira floor(-x) = -floor(x); itu hanya benar jika x bilangan bulat.</p>
  </details>
  <details>
  <summary><h3>E. Latihan cepat membedakan lantai dan atap</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan pasangan (floor(x), ceil(x)) untuk berbagai nilai real positif, negatif, dan bulat.</p>
  <h4>Poin bahasan</h4><ul><li>Jika x bulat: floor(x) = ceil(x) = x.</li><li>Jika x bukan bulat: ceil(x) - floor(x) = 1.</li><li>Aplikasi cepat pada akar dan pecahan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Selisih ceil(x) - floor(x) = 0 jika x in Z, dan 1 jika x not in Z.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) cek apakah x bilangan bulat, (2) bila bukan, pastikan selisih atap minus lantai tepat 1.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> x=11/4 (2,75): floor=2, ceil=3, selisih=1. x=-11/4 (-2,75): floor=-3, ceil=-2, selisih=1.<br><strong>Latihan:</strong> Hitung ceil(sqrt(10)) - floor(sqrt(10)). <strong>Kunci:</strong> 4 - 3 = 1.</p>
  <h4>Batas Cakupan</h4><p>Hanya membandingkan nilai tunggal tanpa penjumlahan deret.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan fondasi sifat dasar Bab 3. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 2.3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Mendapat selisih 2 atau 0 pada bilangan pecahan akibat salah arah pembulatan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Sifat dasar lantai dan atap</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas sifat aljabar dasar yang selalu berlaku bagi lantai dan atap: geseran bilangan bulat, kemonotonan, serta ketidaksamaan penjumlahan.</p>
  <details>
  <summary><h3>A. Sifat geser bilangan bulat</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa bilangan bulat n dapat keluar masuk secara bebas dari dalam tanda floor atau ceil.</p>
  <h4>Poin bahasan</h4><ul><li>floor(x + n) = floor(x) + n untuk semua n in Z.</li><li>ceil(x + n) = ceil(x) + n untuk semua n in Z.</li><li>Peringatan: TIDAK berlaku untuk pengali n (floor(nx) != n floor(x)).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk x in R dan n in Z: floor(x + n) = floor(x) + n dan ceil(x + n) = ceil(x) + n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) pisahkan suku bilangan bulat dari ekspresi di dalam kurung, (2) keluarkan langsung ke luar tanda lantai/atap.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> floor(x + 5) = floor(x) + 5. Sebaliknya, pada x=0,6: floor(2*0,6) = floor(1,2) = 1 != 2*floor(0,6) = 0.<br><strong>Latihan:</strong> Sederhanakan ceil(y - 3) + floor(y + 3). <strong>Kunci:</strong> ceil(y) + floor(y).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk penjumlahan/pengurangan bilangan bulat n.</p>
  <h4>Keterkaitan</h4><p>Sifat aljabar paling sering dipakai dalam pembuktian Bab 4. <strong>Sumber:</strong> Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <em>Concrete Mathematics</em> (2nd ed., Bab 3). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Mengeluarkan angka pecahan 0,5 atau pengali 2 ke luar tanda floor secara sembarangan.</p>
  </details>
  <details>
  <summary><h3>B. Sifat monoton tak turun</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan sifat jika x &lt;= y maka floor(x) &lt;= floor(y) dan ceil(x) &lt;= ceil(y).</p>
  <h4>Poin bahasan</h4><ul><li>Mengapa pertidaksamaan tegas x &lt; y melunak menjadi &lt;= di dalam floor/ceil.</li><li>Contoh penyanggah: 1,2 &lt; 1,8 tetapi floor(1,2) = floor(1,8) = 1.</li><li>Aplikasi untuk menaksir batas bawah dan atas.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika x &lt;= y, maka floor(x) &lt;= floor(y) dan ceil(x) &lt;= ceil(y).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) bangun pertidaksamaan pada argumen real, (2) kenakan floor atau ceil dengan tanda &lt;=.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Karena 3,1 &lt; pi &lt; 3,2, maka floor(pi) = 3 dan ceil(pi) = 4.<br><strong>Latihan:</strong> Benarkah jika x &lt; y maka ceil(x) &lt; ceil(y)? <strong>Kunci:</strong> Salah; untuk x=2,1 dan y=2,9 keduanya memiliki ceil = 3.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas invers fungsi monoton karena lantai/atap tidak injektif.</p>
  <h4>Keterkaitan</h4><p>Digunakan untuk membandingkan ekspresi kompleks di Bab 4 dan 9. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 2.3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Mempertahankan tanda kurang dari tegas (&lt;) setelah mengenakan fungsi lantai atau atap.</p>
  </details>
  <details>
  <summary><h3>C. Ketidaksamaan penjumlahan lantai dan atap</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji dan membuktikan batas untuk floor(x + y) dibanding floor(x) + floor(y).</p>
  <h4>Poin bahasan</h4><ul><li>floor(x) + floor(y) &lt;= floor(x + y) &lt;= floor(x) + floor(y) + 1.</li><li>ceil(x) + ceil(y) - 1 &lt;= ceil(x + y) &lt;= ceil(x) + ceil(y).</li><li>Kapan selisihnya 0 dan kapan 1 (bergantung pada {x} + {y} &gt;= 1).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Karena x+y = floor(x)+floor(y)+{x}+{y} dan 0 &lt;= {x}+{y} &lt; 2, maka floor(x+y) = floor(x)+floor(y) + floor({x}+{y}).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) hitung bagian pecahan {x} dan {y}, (2) cek apakah {x}+{y} &gt;= 1 untuk menentukan bonus +1.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> x=1,6, y=2,7: floor(x)+floor(y)=1+2=3, tetapi floor(4,3)=4 (karena 0,6+0,7=1,3&gt;=1).<br><strong>Latihan:</strong> Untuk x=1,3 dan y=2,4, berapa ceil(x+y) vs ceil(x)+ceil(y)? <strong>Kunci:</strong> ceil(3,7)=4, sedangkan ceil(1,3)+ceil(2,4)=2+3=5 (selisih -1).</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada penjumlahan dua bilangan real.</p>
  <h4>Keterkaitan</h4><p>Menghindari kesalahan linierisasi pada soal cerita gabungan Bab 14 dan 15. <strong>Sumber:</strong> Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <em>Concrete Mathematics</em> (2nd ed., Bab 3). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Menganggap floor(x + y) selalu sama dengan floor(x) + floor(y).</p>
  </details>
  <details>
  <summary><h3>D. Sifat idempoten lantai dan atap bersarang</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa mengenakan lantai atau atap dua kali tidak mengubah hasil: floor(floor(x)) = floor(x).</p>
  <h4>Poin bahasan</h4><ul><li>floor(floor(x)) = floor(x) dan ceil(ceil(x)) = ceil(x).</li><li>floor(ceil(x)) = ceil(x) dan ceil(floor(x)) = floor(x).</li><li>Alasan: keluaran lapis pertama sudah pasti bilangan bulat.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap x in R, karena n = floor(x) in Z maka floor(n) = ceil(n) = n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah cepat: (1) kenali operasi terdalam yang sudah menghasilkan bilangan bulat, (2) hapus pembungkus lantai/atap di luarnya.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> ceil(floor(4,8)) = ceil(4) = 4; floor(ceil(-1,2)) = floor(-1) = -1.<br><strong>Latihan:</strong> Sederhanakan floor(ceil(floor(x + 2))). <strong>Kunci:</strong> floor(x) + 2.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk sarang langsung tanpa penambahan pecahan di antaranya.</p>
  <h4>Keterkaitan</h4><p>Sifat dasar yang menyederhanakan ekspresi bertingkat Bab 4. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 2.3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Menyangka floor(ceil(x)) berubah menjadi x kembali.</p>
  </details>
  <details>
  <summary><h3>E. Mengubah lantai ke atap pada bilangan bulat dan non-bulat</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan rumus konversi ceil(x) = floor(x + 1) - 1? Tidak, uji kondisi x bulat vs non-bulat!</p>
  <h4>Poin bahasan</h4><ul><li>Untuk x bukan bulat: ceil(x) = floor(x) + 1.</li><li>Untuk x bulat: ceil(x) = floor(x).</li><li>Rumus aman tanpa syarat kasus untuk integer a dan b &gt; 0: ceil(a/b) = floor((a + b - 1)/b).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk semua bilangan bulat a dan bilangan bulat positif b: ceil(a/b) = floor((a + b - 1) / b) dan floor(a/b) = ceil((a - b + 1) / b).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) pastikan a dan b keduanya bulat dengan b &gt; 0, (2) ganti ceil(a/b) dengan floor((a+b-1)/b) dalam perhitungan integer komputer.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> a=10, b=3: ceil(10/3) = 4; floor((10+3-1)/3) = floor(12/3) = 4. Untuk a=9, b=3: ceil(3)=3; floor(11/3)=3.<br><strong>Latihan:</strong> Hitung ceil(17/5) dengan rumus konversi ke lantai! <strong>Kunci:</strong> floor((17+5-1)/5) = floor(21/5) = 4.</p>
  <h4>Batas Cakupan</h4><p>Sangat berguna di pemrograman integer (Bab 5).</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan ke identitas penting Bab 4 dan pembagian bulat Bab 5. <strong>Sumber:</strong> Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <em>Concrete Mathematics</em> (2nd ed., Bab 3). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus ceil(x) = floor(x) + 1 secara membabi buta pada x yang sudah bulat (misal ceil(5)=6, salah!).</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Identitas penting</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas identitas klasik lantai dan atap dari Concrete Mathematics: pembagian bersarang, sifat kelipatan n, dan penulisan ulang floor(2x).</p>
  <details>
  <summary><h3>A. Pembagian bersarang floor(floor(x)/m)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan dan menerapkan identitas floor(floor(x)/m) = floor(x/m) untuk bilangan bulat positif m.</p>
  <h4>Poin bahasan</h4><ul><li>Identitas berlaku untuk semua x real dan m bulat positif.</li><li>Versi atap serupa: ceil(ceil(x)/m) = ceil(x/m).</li><li>Kegunaan dalam penyederhanaan pembagian berulang.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap x in R dan m in Z^+ berlaku floor(floor(x)/m) = floor(x/m) dan ceil(ceil(x)/m) = ceil(x/m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) kenali pembagian lantai oleh bilangan bulat positif m, (2) hapus lantai bagian dalam langsung.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> x=25,7, m=3: floor(floor(25,7)/3) = floor(25/3) = 8; langsung floor(25,7/3) = floor(8,567) = 8.<br><strong>Latihan:</strong> Sederhanakan floor(floor(floor(x)/2)/3)! <strong>Kunci:</strong> floor(x/6).</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku bila m bukan bilangan bulat positif (misalnya m=0,5).</p>
  <h4>Keterkaitan</h4><p>Salah satu identitas paling kuat dari Bab 3 Concrete Mathematics. <strong>Sumber:</strong> Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <em>Concrete Mathematics</em> (2nd ed., Bab 3). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Mengira floor(ceil(x)/m) juga sama dengan floor(x/m); ini bisa berbeda saat x bukan bulat.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung kelipatan m di antara 1 dan n</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan banyaknya bilangan bulat dari 1 sampai n yang habis dibagi m menggunakan floor(n/m).</p>
  <h4>Poin bahasan</h4><ul><li>Banyak kelipatan m dalam [1, n] adalah floor(n/m).</li><li>Banyak kelipatan m dalam [a, b] adalah floor(b/m) - floor((a-1)/m).</li><li>Kegunaan dalam pencacahan dan inklusi-eksklusi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>|{k in [1, n] : m | k}| = floor(n/m) untuk m, n in Z^+.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) hitung batas atas floor(b/m), (2) kurangi dengan floor((a-1)/m) untuk mengecualikan batas bawah.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Berapa kelipatan 7 antara 1 dan 100? floor(100/7) = 14. Antara 50 dan 100: floor(100/7) - floor(49/7) = 14 - 7 = 7.<br><strong>Latihan:</strong> Berapa banyak bilangan kelipatan 6 antara 20 dan 60 (inklusif)? <strong>Kunci:</strong> floor(60/6) - floor(19/6) = 10 - 3 = 7.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rumus Legendre pangkat prima dalam n!.</p>
  <h4>Keterkaitan</h4><p>Menerapkan lantai langsung pada teori bilangan elementer. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 2.3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan floor(a/m) bukannya floor((a-1)/m) sehingga kelipatan yang tepat jatuh di titik a ikut terbuang.</p>
  </details>
  <details>
  <summary><h3>C. Identitas dua kali floor(x) + floor(x + 1/2)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan dan memverifikasi identitas klasik floor(2x) = floor(x) + floor(x + 1/2).</p>
  <h4>Poin bahasan</h4><ul><li>Uji dua kasus: {x} &lt; 1/2 dan {x} &gt;= 1/2.</li><li>Perluasan umum ke Teorema Hermite untuk m suku.</li><li>Penerapan praktis pada pembulatan ke bilangan bulat terdekat.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap x in R: floor(x) + floor(x + 1/2) = floor(2x).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) uji apakah {x} &lt; 0,5 atau &gt;= 0,5, (2) substitusikan ke kedua ruas untuk memverifikasi kesamaan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> x=3,7: floor(3,7)+floor(4,2) = 3+4 = 7; floor(2*3,7) = floor(7,4) = 7. x=3,2: 3+3=6 = floor(6,4).<br><strong>Latihan:</strong> Verifikasi untuk x=-1,3! <strong>Kunci:</strong> floor(-1,3)+floor(-0,8) = -2 + (-1) = -3; floor(-2,6) = -3 (cocok!).</p>
  <h4>Batas Cakupan</h4><p>Bukti umum Hermite untuk m &gt;= 3 hanya disebut sebagai perluasan.</p>
  <h4>Keterkaitan</h4><p>Memperkaya teknik identitas lantai. <strong>Sumber:</strong> Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <em>Concrete Mathematics</em> (2nd ed., Bab 3). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Menyangka floor(2x) selalu sama dengan 2 * floor(x).</p>
  </details>
  <details>
  <summary><h3>D. Pembulatan ke bilangan bulat terdekat</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatakan aturan pembulatan standar (half up) menggunakan floor(x + 1/2).</p>
  <h4>Poin bahasan</h4><ul><li>round(x) = floor(x + 1/2) untuk kasus x &gt;= 0.</li><li>Perilaku tepat di titik tengah 2,5 -&gt; 3 dan 3,5 -&gt; 4.</li><li>Perbandingan dengan aturan round half to even.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk x &gt;= 0, fungsi pembulatan setengah ke atas ditulis round(x) = floor(x + 0,5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) tambahkan 0,5 ke nilai x, (2) kenakan fungsi lantai.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> round(3,4) = floor(3,9) = 3; round(3,5) = floor(4,0) = 4.<br><strong>Latihan:</strong> Berapa hasil floor(-2,5 + 0,5)? <strong>Kunci:</strong> floor(-2,0) = -2 (membulatkan ke arah +infinity).</p>
  <h4>Batas Cakupan</h4><p>Batas penggunaan untuk pembulatan ke kelipatan k dibahas di Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan lantai dengan operasi pembulatan sehari-hari. <strong>Sumber:</strong> Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <em>Concrete Mathematics</em> (2nd ed., Bab 3). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa floor(x + 0,5) membulatkan angka -2,5 ke -2 (bukan -3).</p>
  </details>
  <details>
  <summary><h3>E. Latihan membuktikan identitas pendek</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan tiga pembuktian identitas pendek dengan memecah x = n + theta (n in Z, 0 &lt;= theta &lt; 1).</p>
  <h4>Poin bahasan</h4><ul><li>Metode standar dekomposisi x = floor(x) + {x}.</li><li>Uji nilai contoh sebelum memulai bukti umum.</li><li>Verifikasi seluruh subkasus batas interval theta.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Tulis x = n + theta dengan n in Z dan 0 &lt;= theta &lt; 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) substitusi x = n + theta, (2) keluarkan n memakai Bab 3A, (3) evaluasi sisa theta berdasarkan kasus.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Buktikan n = floor(n/2) + ceil(n/2) untuk n in Z. Jika n=2k: k+k=2k. Jika n=2k+1: k+(k+1)=2k+1. Terbukti!<br><strong>Latihan:</strong> Hitung floor(13/2) dan ceil(13/2) lalu jumlahkan. <strong>Kunci:</strong> 6 + 7 = 13.</p>
  <h4>Batas Cakupan</h4><p>Identitas pembuktian dibatasi pada dua kasus paritas atau dua selang pecahan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 4 sebelum masuk ke pembagian bulat Bab 5. <strong>Sumber:</strong> Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022), <em>Introduction to Algorithms</em> (4th ed., Bab 3). MIT Press.</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji 2 atau 3 angka lalu mengklaim identitas sudah terbukti untuk seluruh bilangan real.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Pembagian bulat</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan floor dan ceil secara langsung dengan operasi pembagian bulat (div), sisa bagi (mod), dan pembagian n objek menjadi kelompok hampir sama besar.</p>
  <details>
  <summary><h3>A. Hasil bagi bulat dan operator mod</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung hasil bagi bulat q = floor(a/b) dan sisa bagi r = a - b * floor(a/b) untuk b &gt; 0.</p>
  <h4>Poin bahasan</h4><ul><li>Algoritma pembagian: a = b q + r dengan 0 &lt;= r &lt; b.</li><li>Konsistensi definisi mod pada bilangan negatif (konvensi Knuth).</li><li>Hubungan a habis dibagi b iff a mod b = 0.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk a in Z, b in Z^+: q = floor(a/b) dan a mod b = a - b * floor(a/b).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) hitung a/b, (2) ambil lantai sebagai q, (3) hitung r = a - b*q, (4) pastikan 0 &lt;= r &lt; b.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> a=17, b=5: q=floor(3,4)=3, r=17-15=2. Untuk a=-17, b=5: q=floor(-3,4)=-4, r=-17-(-20)=3.<br><strong>Latihan:</strong> Hitung floor(-23/4) dan (-23) mod 4! <strong>Kunci:</strong> q=-6 dan r=-23-(-24)=1.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada konvensi matematis (floor), berbeda dari konvensi pemotongan menuju nol di beberapa bahasa pemrograman.</p>
  <h4>Keterkaitan</h4><p>Definisi standar div/mod pada Matematika Diskrit. <strong>Sumber:</strong> Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <em>Concrete Mathematics</em> (2nd ed., Bab 3). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Menjawab (-17) mod 5 = -2 dalam definisi Knuth padahal sisa r wajib non-negatif (0 &lt;= r &lt; 5).</p>
  </details>
  <details>
  <summary><h3>B. Membagi n objek menjadi k bagian seimbang</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membagi n barang ke k wadah agar selisih isi antar wadah paling banyak 1 unit.</p>
  <h4>Poin bahasan</h4><ul><li>Ada r = n mod k wadah yang berisi ceil(n/k).</li><li>Ada k - r wadah yang berisi floor(n/k).</li><li>Cek jumlah total: r * ceil(n/k) + (k-r) * floor(n/k) = n.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika n = k q + r (0 &lt;= r &lt; k), maka r bagian bernilai q+1 dan k-r bagian bernilai q.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) hitung q = floor(n/k), (2) hitung sisa r = n - k*q, (3) beri 1 objek tambahan kepada r wadah pertama.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Membagi 23 buku ke 4 rak: q=5, r=3. Jadi 3 rak berisi 6 buku dan 1 rak berisi 5 buku (3*6 + 1*5 = 23).<br><strong>Latihan:</strong> Bagi 50 siswa ke 8 kelompok seimbang! <strong>Kunci:</strong> q=6, r=2 -&gt; 2 kelompok berisi 7 siswa dan 6 kelompok berisi 6 siswa.</p>
  <h4>Batas Cakupan</h4><p>Objek diasumsikan diskrit tak dapat dipotong.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung Bab 5A pada alokasi seimbang. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 2.3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan semua sisa 3 buku ke satu rak sehingga menghasilkan distribusi tidak seimbang (8, 5, 5, 5).</p>
  </details>
  <details>
  <summary><h3>C. Pembulatan hasil bagi ke atas pada wadah</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan minimum banyaknya wadah berkapasitas k untuk menampung seluruh n objek menggunakan ceil(n/k).</p>
  <h4>Poin bahasan</h4><ul><li>Jika n habis dibagi k: tepat n/k wadah.</li><li>Jika bersisa r &gt; 0: perlu tambahan 1 wadah ekstra sehingga ceil(n/k).</li><li>Konversi aman integer: floor((n + k - 1)/k).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Banyak wadah minimum untuk n objek dengan kapasitas k per wadah adalah ceil(n/k) = floor((n + k - 1)/k).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) bagi n dengan k, (2) bila terdapat sisa berapa pun kecilnya, bulatkan ke atas.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> 101 botol dimasukkan ke dus isi 12: 101/12 = 8,417 -&gt; ceil = 9 dus.<br><strong>Latihan:</strong> Berapa halaman minimum untuk 73 foto bila 1 halaman memuat 8 foto? <strong>Kunci:</strong> ceil(73/8) = 10 halaman.</p>
  <h4>Batas Cakupan</h4><p>Menyiapkan konsep utama bagi Bab 8, Bab 14, dan studi kasus bus Bab 18.</p>
  <h4>Keterkaitan</h4><p>Aplikasi klasik fungsi atap dalam logistik. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 2.3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pembulatan biasa (8,4 -&gt; 8 dus) sehingga 5 botol tersisa tanpa wadah.</p>
  </details>
  <details>
  <summary><h3>D. Pembulatan ke bawah pada paket penuh</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan maksimum banyaknya paket utuh berukuran k yang dapat dibuat dari n bahan menggunakan floor(n/k).</p>
  <h4>Poin bahasan</h4><ul><li>Sisa bahan kurang dari k tidak cukup membentuk satu paket utuh.</li><li>Total bahan terpakai = k * floor(n/k).</li><li>Sisa bahan = n mod k.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Banyak paket penuh = floor(n/k), sisa = n - k * floor(n/k).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) bagi n dengan k, (2) buang bagian desimal (ambil lantai), (3) hitung sisa bahan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Dari 50 meter kain dibuat baju butuh 3 meter per potong: floor(50/3) = 16 potong, sisa 2 meter.<br><strong>Latihan:</strong> Dari 95 butir telur, berapa lusin penuh (isi 12) yang dapat dijual? <strong>Kunci:</strong> floor(95/12) = 7 lusin penuh, sisa 11 butir.</p>
  <h4>Batas Cakupan</h4><p>Berpasangan erat dengan Bab 7 dan Bab 12.</p>
  <h4>Keterkaitan</h4><p>Kontras langsung terhadap fungsi atap Bab 5C. <strong>Sumber:</strong> Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <em>Concrete Mathematics</em> (2nd ed., Bab 3). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan ke atas 95/12 ≈ 7,9 menjadi 8 lusin padahal kurang 1 telur.</p>
  </details>
  <details>
  <summary><h3>E. Latihan memilih floor atau ceil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis empat skenario pembagian bulat untuk memutuskan secara tepat pemakaian floor vs ceil.</p>
  <h4>Poin bahasan</h4><ul><li>“Maksimum paket penuh yang bisa dibuat” -&gt; floor.</li><li>“Minimum wadah agar semuanya muat” -&gt; ceil.</li><li>Verifikasi menggunakan perkalian balik k*hasil.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Uji verifikasi: pada ceil pastikan k*w &gt;= n &gt; k*(w-1); pada floor pastikan k*p &lt;= n &lt; k*(p+1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) tentukan apakah sisa harus dibuang (floor) atau ditampung (ceil), (2) hitung nilai, (3) verifikasi batas perkalian balik.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> 41 peserta naik perahu isi 6 orang: wajib ditampung semua -&gt; ceil(41/6) = 7 perahu (kapasitas 42 &gt;= 41).<br><strong>Latihan:</strong> Harga 1 tiket Rp15.000, uang Rp100.000: pakai floor atau ceil untuk jumlah tiket? <strong>Kunci:</strong> floor(100.000/15.000) = 6 tiket (sisa Rp10.000).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pemetaan logika keputusan floor vs ceil.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan ketajaman untuk menghindari perangkap selisih satu di Bab 6. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 2.3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Tertukar memakai ceil untuk anggaran uang sehingga mencoba membeli tiket yang tidak cukup uangnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Perangkap selisih satu</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas tuntas off-by-one error (kesalahan selisih satu) dalam menghitung banyak bilangan bulat pada selang, jumlah tiang-pagar, dan penomoran indeks.</p>
  <details>
  <summary><h3>A. Banyak bilangan bulat dalam selang [a, b]</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung dengan tepat banyaknya bilangan bulat di antara batas a dan b untuk selang tertutup, terbuka, dan setengah terbuka.</p>
  <h4>Poin bahasan</h4><ul><li>Tertutup [a, b]: b - a + 1 bilangan bulat.</li><li>Setengah terbuka [a, b) atau (a, b]: b - a bilangan bulat.</li><li>Terbuka (a, b): b - a - 1 bilangan bulat (untuk a &lt; b).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk bilangan real umum a &lt;= b, banyak bilangan bulat di [a, b] adalah floor(b) - ceil(a) + 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) periksa apakah batas a dan b inklusif atau eksklusif, (2) untuk batas bulat gunakan rumus +1/0/-1, (3) uji dengan contoh kecil seperti [3, 5].</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Dari halaman 15 sampai 28 (inklusif): 28 - 15 + 1 = 14 halaman.<br><strong>Latihan:</strong> Berapa banyak bilangan bulat yang memenuhi 2,3 &lt;= n &lt;= 7,8? <strong>Kunci:</strong> floor(7,8) - ceil(2,3) + 1 = 7 - 3 + 1 = 5 (yaitu 3, 4, 5, 6, 7).</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada selang satu dimensi.</p>
  <h4>Keterkaitan</h4><p>Menangani sumber utama off-by-one error di matematika diskrit. <strong>Sumber:</strong> Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <em>Concrete Mathematics</em> (2nd ed., Bab 3). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Menghitung 28 - 15 = 13 halaman sehingga kurang satu halaman.</p>
  </details>
  <details>
  <summary><h3>B. Masalah tiang dan jarak pagar</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan jumlah tiang (titik) dari jumlah bentangan (interval) pada garis lurus maupun lingkaran tertutup.</p>
  <h4>Poin bahasan</h4><ul><li>Garis lurus: banyak tiang = banyak bentangan + 1.</li><li>Lingkaran tertutup: banyak tiang = banyak bentangan.</li><li>Aplikasi pada pohon tepi jalan dan jadwal lonceng.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pada panjang L dengan jarak antar-tiang d (d | L): garis lurus butuh L/d + 1 tiang; lintasan tertutup butuh L/d tiang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) tentukan apakah lintasan terbuka atau tertutup, (2) hitung jumlah bentangan L/d, (3) tambahkan +1 hanya jika terbuka dan kedua ujung diberi tiang.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jalan 100 m ditanami pohon tiap 10 m dari ujung ke ujung: 100/10 + 1 = 11 pohon.<br><strong>Latihan:</strong> Taman melingkar keliling 100 m diberi lampu tiap 10 m. Berapa lampu? <strong>Kunci:</strong> 100/10 = 10 lampu (tanpa +1).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk jarak seragam.</p>
  <h4>Keterkaitan</h4><p>Contoh klasik paling intuitif untuk perangkap selisih satu. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 2.3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan +1 pada lintasan melingkar sehingga dua lampu bertumpuk di titik awal-akhir.</p>
  </details>
  <details>
  <summary><h3>C. Jarak hari, bulan, dan tanggal kalender</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung lama kegiatan dalam satuan hari (selisih vs inklusif) tanpa meleset satu hari.</p>
  <h4>Poin bahasan</h4><ul><li>Lama menginap (selisih malam): tanggal selesai - tanggal mulai.</li><li>Lama acara inklusif (hari ke-1 sampai hari terakhir): selesai - mulai + 1.</li><li>Aplikasi pada jadwal cuti dan masa berlaku tiket.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Malam = t_2 - t_1; Hari inklusif = t_2 - t_1 + 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) klarifikasi apakah tanggal awal dan akhir keduanya dihitung, (2) gunakan +1 untuk hari inklusif dan 0 untuk malam.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Seminar dari tanggal 12 sampai 15 Juni berlangsung 15 - 12 + 1 = 4 hari (3 malam).<br><strong>Latihan:</strong> Cuti dimulai 5 Agustus dan selesai 9 Agustus inklusif; masuk kerja lagi tanggal 10. Berapa hari cuti? <strong>Kunci:</strong> 9 - 5 + 1 = 5 hari.</p>
  <h4>Batas Cakupan</h4><p>Di dalam satu bulan yang sama (tanpa pergantian bulan kabisat).</p>
  <h4>Keterkaitan</h4><p>Menerapkan aturan selang Bab 6A pada penanggalan harian. <strong>Sumber:</strong> Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <em>Concrete Mathematics</em> (2nd ed., Bab 3). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Menghitung 15 - 12 = 3 hari untuk seminar tanggal 12, 13, 14, 15.</p>
  </details>
  <details>
  <summary><h3>D. Indeks berbasis nol vs berbasis satu</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi panjang dan posisi indeks antara penomoran mulai 1 (manusia) dan penomoran mulai 0 (komputer).</p>
  <h4>Poin bahasan</h4><ul><li>Berbasis 1: elemen ke-1 sampai ke-n memiliki panjang n.</li><li>Berbasis 0: indeks 0 sampai n-1 memiliki panjang n.</li><li>Rumus posisi blok pada halaman/baris (dibahas lanjut Bab 16).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Indeks 0-based = indeks 1-based - 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) pastikan basis indeks awal (0 atau 1), (2) pada 0-based batas atas eksklusif adalah n.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Daftar 10 item di indeks 0..9. Elemen ke-7 berada di indeks 6.<br><strong>Latihan:</strong> Berapa banyak item dari indeks 4 hingga indeks 11 (inklusif)? <strong>Kunci:</strong> 11 - 4 + 1 = 8 item.</p>
  <h4>Batas Cakupan</h4><p>Hanya pengantar konversi satu dimensi.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan penomoran halaman dan kursi Bab 16. <strong>Sumber:</strong> Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022), <em>Introduction to Algorithms</em> (4th ed., Bab 3). MIT Press.</p>
  <h4>Kesalahan umum</h4><p>Menganggap indeks 0 sampai 10 hanya berisi 10 item (padahal 11 item).</p>
  </details>
  <details>
  <summary><h3>E. Uji cepat menggunakan kasus terkecil n=1 dan n=2</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan teknik uji sanity dengan memasukkan angka kecil n=1 atau n=2 untuk menangkap perangkap selisih satu seketika.</p>
  <h4>Poin bahasan</h4><ul><li>Ganti angka besar (misal 1000) dengan 1 atau 2.</li><li>Hitung manual dengan jari.</li><li>Bandingkan dengan rumus yang dicurigai.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rumus hitung umum wajib menghasilkan nilai tepat pada kasus dasar kecil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) uji rumus pada n=1 dan n=2, (2) jika meleset 1, sesuaikan +1 atau -1 lalu uji ulang pada n=3.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Ragu apakah banyak halaman dari 101 sampai 250 adalah 149 atau 150? Uji pada 101 sampai 102 (jelas 2 halaman = 102-101+1). Maka 250-101+1 = 150 halaman.<br><strong>Latihan:</strong> Uji dengan angka kecil: berapa banyak kelipatan 5 dari 10 sampai 25 inklusif? <strong>Kunci:</strong> 10, 15, 20, 25 = 4 (rumus: 25/5 - 10/5 + 1 = 5 - 2 + 1 = 4).</p>
  <h4>Batas Cakupan</h4><p>Teknik audit mental cepat untuk semua soal pencacahan.</p>
  <h4>Keterkaitan</h4><p>Menutup bab perangkap selisih satu dengan alat verifikasi andal. <strong>Sumber:</strong> Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <em>Concrete Mathematics</em> (2nd ed., Bab 3). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Langsung mempercayai pengurangan mental pada angka besar tanpa mengujinya pada rentang kecil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Lantai pada banyak objek</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan fungsi lantai untuk menghitung maksimum objek penuh yang dapat diproduksi, dibeli, atau dikelompokkan dari sumber daya terbatas.</p>
  <details>
  <summary><h3>A. Membeli barang dengan anggaran tetap</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan jumlah maksimum item berharga p yang dapat dibeli dengan uang U memakai floor(U/p).</p>
  <h4>Poin bahasan</h4><ul><li>Tidak bisa membeli pecahan barang.</li><li>Sisa kembalian = U - p * floor(U/p).</li><li>Contoh dengan diskon atau biaya admin tetap.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jumlah maksimum barang = floor((U - B_tetap) / p) untuk U &gt;= B_tetap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) kurangi biaya tetap jika ada, (2) bagi dengan harga satuan p, (3) ambil lantai dan hitung kembalian.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Uang Rp50.000, ongkir Rp8.000, harga buku Rp12.000. Sisa belanja = Rp42.000. Maksimum buku = floor(42.000/12.000) = 3 buku, kembalian Rp6.000.<br><strong>Latihan:</strong> Jika ongkir gratis dan harga buku Rp11.500, berapa buku maksimum dengan Rp50.000? <strong>Kunci:</strong> floor(50.000/11.500) = 4 buku (sisa Rp4.000).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pajak persentase majemuk.</p>
  <h4>Keterkaitan</h4><p>Menerapkan floor dalam kehidupan ekonomi sehari-hari. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 2.3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Membagi langsung Rp50.000 dengan harga barang sebelum menyisihkan ongkir wajib Rp8.000.</p>
  </details>
  <details>
  <summary><h3>B. Pembuatan produk dengan beberapa bahan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jumlah maksimum produk utuh ketika dibutuhkan beberapa bahan sekaligus (reagen pembatas).</p>
  <h4>Poin bahasan</h4><ul><li>Hitung floor(stok_i / butuh_i) untuk setiap bahan i.</li><li>Ambil nilai minimum di antara semua bahan.</li><li>Identifikasi bahan pembatas (limiting factor).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Maksimum produk = min_i floor(S_i / r_i).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) hitung rasio floor tiap bahan, (2) ambil angka terkecil, (3) hitung sisa masing-masing bahan setelah produksi.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> 1 kue butuh 2 telur dan 300 g tepung. Tersedia 15 telur dan 2.000 g tepung. Telur: floor(15/2)=7; tepung: floor(2000/300)=6. Maksimum = min(7, 6) = 6 kue.<br><strong>Latihan:</strong> Berapa sisa telur dan sisa tepung sesudah membuat 6 kue? <strong>Kunci:</strong> Sisa telur = 15-12 = 3 butir; sisa tepung = 2.000-1.800 = 200 g.</p>
  <h4>Batas Cakupan</h4><p>Asumsi satu jenis produk tanpa substitusi bahan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan lantai dengan konsep leher botol produksi. <strong>Sumber:</strong> Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <em>Concrete Mathematics</em> (2nd ed., Bab 3). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Menghitung total stok lalu merata-ratakan tanpa mengecek bahan mana yang habis duluan.</p>
  </details>
  <details>
  <summary><h3>C. Memotong batang atau tali menjadi potongan sama</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung banyak potongan utuh panjang d dari batang panjang L menggunakan floor(L/d).</p>
  <h4>Poin bahasan</h4><ul><li>Sisa potongan lebih pendek dari d tidak dapat digabung jika syarat utuh.</li><li>Panjang sisa = L - d * floor(L/d).</li><li>Perbedaan antara jumlah potongan dan jumlah gergajian (Bab 6B).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Potongan utuh = floor(L / d); sisa = L mod d.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) samakan satuan L dan d (misal keduanya cm), (2) hitung floor(L/d).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pipa 600 cm dipotong menjadi ruas 75 cm: floor(600/75) = 8 ruas tepat (sisa 0). Bila panjang ruas 80 cm: floor(600/80) = 7 ruas (sisa 40 cm).<br><strong>Latihan:</strong> Berapa kali gergaji dibutuhkan untuk memotong pipa 600 cm menjadi 7 ruas 80 cm dan 1 sisa 40 cm? <strong>Kunci:</strong> 7 kali potong (karena ada sisa 40 cm).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan ketebalan mata gergaji (kerf).</p>
  <h4>Keterkaitan</h4><p>Menerapkan lantai dan pengurangan satuan konsisten. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 2.3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan sisa dua batang terpisah menjadi satu potongan utuh padahal tidak boleh disambung.</p>
  </details>
  <details>
  <summary><h3>D. Siklus lengkap yang telah berlalu</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan berapa banyak siklus penuh (minggu, jam, putaran) yang selesai dalam selang waktu T.</p>
  <h4>Poin bahasan</h4><ul><li>Banyak siklus penuh = floor(T / P).</li><li>Posisi saat ini di dalam siklus berikutnya = T mod P.</li><li>Aplikasi pada jadwal rotasi shift.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Siklus selesai = floor(T / P); sisa posisi = T - P * floor(T / P).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) bagi durasi T dengan panjang periode P, (2) ambil lantai untuk siklus penuh, (3) baca sisa untuk posisi saat ini.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> 100 hari sama dengan floor(100/7) = 14 minggu penuh dan sisa 2 hari.<br><strong>Latihan:</strong> Jika hari ini Senin, hari apa 100 hari lagi? <strong>Kunci:</strong> Senin + 2 hari = Rabu.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tahun kabisat.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan lantai dengan aritmatika jam/mod. <strong>Sumber:</strong> Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <em>Concrete Mathematics</em> (2nd ed., Bab 3). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Mengira 100 hari lagi jatuh pada hari Senin karena hanya membulatkan ke 14 minggu.</p>
  </details>
  <details>
  <summary><h3>E. Latihan campuran lantai banyak objek</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan tiga skenario gabungan yang melibatkan satuan uang, stok bahan, dan potongan panjang.</p>
  <h4>Poin bahasan</h4><ul><li>Identifikasi batas lantai pada tiap skenario.</li><li>Pengecekan satuan sebelum membagi.</li><li>Pencatatan jumlah utuh dan sisa secara lengkap.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Gunakan selalu q = floor(a/b) dan r = a - b q.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) samakan satuan, (2) hitung floor, (3) tuliskan jumlah utuh dan sisa yang tersisa.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Dari 5 m pita dibuat hiasan butuh 35 cm: floor(500/35) = 14 hiasan, sisa 10 cm.<br><strong>Latihan:</strong> Berapa menit penuh dan detik sisa dalam 1.000 detik? <strong>Kunci:</strong> floor(1000/60) = 16 menit, sisa 40 detik.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pemakaian lantai dalam konteks diskrit.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7 sebelum masuk ke aplikasi atap Bab 8. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 2.3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengonversi 5 meter menjadi 500 cm sebelum membagi dengan 35 cm.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Atap pada pembagian objek</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan fungsi atap untuk menentukan jumlah minimum kemasan, kendaraan, rak, dan waktu batch yang dibutuhkan agar tidak ada objek yang tertinggal.</p>
  <details>
  <summary><h3>A. Minimum kotak dan kemasan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jumlah minimum kotak berkapasitas k untuk mengemas n barang menggunakan ceil(n/k).</p>
  <h4>Poin bahasan</h4><ul><li>Satu barang sisa tetap membutuhkan satu kotak baru.</li><li>Kotak terakhir berisi r = n mod k (atau k jika habis dibagi).</li><li>Kapasitas kosong di kotak terakhir = k - r (jika r &gt; 0).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jumlah kotak = ceil(n/k) = floor((n + k - 1)/k).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) hitung n/k, (2) bulatkan ke atas ke bilangan bulat terdekat.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> 250 kue dimasukkan ke kotak isi 16: 250/16 = 15,625 -&gt; ceil = 16 kotak. Sisa ruang kosong di kotak ke-16 = 256 - 250 = 6 kue.<br><strong>Latihan:</strong> Berapa kotak isi 12 untuk 144 gelas? <strong>Kunci:</strong> tepat 12 kotak (tidak perlu tambah 1 karena habis dibagi!).</p>
  <h4>Batas Cakupan</h4><p>Asumsi seluruh barang identik tanpa kendala dimensi ruang 3D.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung Bab 5C. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 2.3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan +1 setelah pembagian tepat bulat (144/12 = 12 malah ditulis 13).</p>
  </details>
  <details>
  <summary><h3>B. Minimum perjalanan dan batch proses</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung berapa kali perjalanan truk atau putaran mesin diperlukan untuk menyelesaikan seluruh n muatan.</p>
  <h4>Poin bahasan</h4><ul><li>Banyak trip = ceil(total beban / kapasitas sekali angkut).</li><li>Total waktu = banyak trip * durasi satu trip.</li><li>Dampak menambah sedikit kapasitas truk terhadap penurunan jumlah trip.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Total waktu = ceil(N / K) * t_batch.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) hitung jumlah trip memakai ceil, (2) kalikan dengan durasi satu trip.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Lift berkapasitas 8 orang harus mengangkut 35 orang (2 menit/trip pulang-pergi): ceil(35/8) = 5 trip, total waktu = 10 menit.<br><strong>Latihan:</strong> Jika kapasitas lift naik menjadi 9 orang, berapa trip yang dibutuhkan? <strong>Kunci:</strong> ceil(35/9) = 4 trip (hemat 2 menit).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan waktu tunggu muat/bongkar berbeda antar trip.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ceil dengan penjadwalan waktu operasi. <strong>Sumber:</strong> Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022), <em>Introduction to Algorithms</em> (4th ed., Bab 3). MIT Press.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan langsung (35/8) * 2 = 8,75 menit seolah-olah lift dapat jalan 0,75 kali.</p>
  </details>
  <details>
  <summary><h3>C. Pengemasan dua tahap (bertingkat)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan fungsi atap dua kali berturut-turut untuk barang -&gt; kotak kecil -&gt; peti besar.</p>
  <h4>Poin bahasan</h4><ul><li>Tahap 1: banyak kotak kecil = ceil(n / k_1).</li><li>Tahap 2: banyak peti besar = ceil(kotak_kecil / k_2).</li><li>Keterkaitan dengan identitas ceil(ceil(x)/m) = ceil(x/m).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>ceil(ceil(n / k_1) / k_2) = ceil(n / (k_1 * k_2)) untuk k_1, k_2 in Z^+.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) hitung kotak kecil, (2) hitung peti besar, (3) verifikasi kesamaan dengan pembagian langsung n/(k_1*k_2).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> 200 kaleng -&gt; dus isi 6 -&gt; palet isi 10 dus. Tahap 1: ceil(200/6)=34 dus. Tahap 2: ceil(34/10)=4 palet. Cek langsung: ceil(200/60) = ceil(3,33) = 4 palet.<br><strong>Latihan:</strong> Berapa palet jika 1 palet memuat 8 dus? <strong>Kunci:</strong> ceil(34/8) = 5 palet (cek: ceil(200/48)=5).</p>
  <h4>Batas Cakupan</h4><p>Berlaku bila barang hanya boleh dipindah per kotak utuh.</p>
  <h4>Keterkaitan</h4><p>Aplikasi nyata identitas Bab 4A versi atap. <strong>Sumber:</strong> Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <em>Concrete Mathematics</em> (2nd ed., Bab 3). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua tahap pembulatan atap berpotensi meleset dibanding satu tahap.</p>
  </details>
  <details>
  <summary><h3>D. Tarif bertingkat (parkir dan kurir)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung biaya parkir atau ongkos kirim yang dibulatkan ke atas per jam atau per kilogram penuh.</p>
  <h4>Poin bahasan</h4><ul><li>Contoh: 2 jam 10 menit dihitung sebagai ceil(2,17) = 3 jam.</li><li>Struktur tarif: jam pertama + (ceil(t) - 1) * tarif tambahan.</li><li>Perhitungan berat volumetrik dan kg berikutnya.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk durasi t &gt; 0 jam: Biaya = T_1 + (ceil(t) - 1) * T_lanjut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) ubah durasi ke jam atau berat ke kg, (2) bulatkan ke atas memakai ceil, (3) terapkan rumus tarif.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Parkir: jam pertama Rp5.000, tiap jam berikutnya Rp3.000. Lama 2 jam 15 menit (2,25 jam) -&gt; ceil = 3 jam -&gt; Rp5.000 + 2*Rp3.000 = Rp11.000.<br><strong>Latihan:</strong> Ongkir Rp12.000/kg dibulatkan ke atas. Berapa biaya kirim paket 3,05 kg? <strong>Kunci:</strong> ceil(3,05) = 4 kg -&gt; Rp48.000.</p>
  <h4>Batas Cakupan</h4><p>Tarif tanpa masa tenggang (grace period).</p>
  <h4>Keterkaitan</h4><p>Contoh komersial paling akrab untuk fungsi atap. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 2.3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pembulatan biasa 3,05 kg -&gt; 3 kg padahal aturan ekspedisi membulatkan ke atas.</p>
  </details>
  <details>
  <summary><h3>E. Latihan pembagian objek dengan ceil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan soal pembagian kotak, perjalanan, dan tarif untuk mematangkan pemakaian ceil.</p>
  <h4>Poin bahasan</h4><ul><li>Cek kondisi batas habis dibagi vs bersisa 1.</li><li>Hitung kapasitas terbuang di wadah terakhir.</li><li>Verifikasi menggunakan perkalian balik.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Wadah w tepat bila (w-1)*k &lt; n &lt;= w*k.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) terapkan ceil(n/k), (2) cek (w-1)*k &lt; n &lt;= w*k.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> 121 kursi perlu ditata dalam baris isi 10: ceil(121/10) = 13 baris (12 baris penuh + 1 kursi di baris ke-13).<br><strong>Latihan:</strong> Jika tiap baris diubah menjadi isi 11, berapa baris minimum? <strong>Kunci:</strong> ceil(121/11) = 11 baris tepat.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pemakaian atap tunggal dan bertingkat.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8 sebelum masuk ke data ukur Bab 9. <strong>Sumber:</strong> Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <em>Concrete Mathematics</em> (2nd ed., Bab 3). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa menambah hanya 1 objek dari 120 menjadi 121 langsung menambah kebutuhan 1 baris penuh.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Lantai dan atap pada data ukur</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan lantai dan atap pada pembulatan data hasil pengukuran untuk batas bawah aman (konservatif) dan batas atas aman.</p>
  <details>
  <summary><h3>A. Batas bawah dan batas atas pengukuran</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatakan interval ketidakpastian nilai asli x bila dibaca dengan ketelitian satuan tertentu.</p>
  <h4>Poin bahasan</h4><ul><li>Pengukuran dibaca floor(x) = n berarti x in [n, n+1).</li><li>Pengukuran dibaca ceil(x) = n berarti x in (n-1, n].</li><li>Penerapan pada pengukuran suhu, tinggi, dan waktu.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika x diukur ke bawah menghasilkan n, maka n &lt;= x &lt; n+1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) kenali arah pembulatan alat ukur, (2) tuliskan selang batas nilai asli x.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Timer menampilkan detik bulat lantai “45 detik”, maka waktu sebenarnya adalah 45,0 &lt;= t &lt; 46,0 detik.<br><strong>Latihan:</strong> Tinggi badan dicatat menggunakan pembulatan lantai cm menjadi 168 cm. Berapa tinggi asli maksimumnya? <strong>Kunci:</strong> Mendekati tetapi kurang dari 169 cm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rambatan ketidakpastian statistik (standar deviasi).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pertidaksamaan Bab 1D/2C dengan data pengukuran nyata. <strong>Sumber:</strong> Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <em>Concrete Mathematics</em> (2nd ed., Bab 3). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Menyangka nilai lantai 45 berarti waktu sebenarnya berada di [44,5; 45,5).</p>
  </details>
  <details>
  <summary><h3>B. Pembulatan ke kelipatan k terdekat ke bawah atau atas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membulatkan angka x ke kelipatan k terdekat ke bawah menggunakan k * floor(x/k) dan ke atas memakai k * ceil(x/k).</p>
  <h4>Poin bahasan</h4><ul><li>Lantai kelipatan k: k * floor(x/k).</li><li>Atap kelipatan k: k * ceil(x/k).</li><li>Contoh kelipatan Rp500, Rp1.000, dan 5 menit.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>floor_k(x) = k * floor(x/k) dan ceil_k(x) = k * ceil(x/k) untuk k &gt; 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) bagi x dengan k, (2) kenakan floor atau ceil, (3) kalikan kembali dengan k.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Harga Rp14.300 dibulatkan ke atas ke kelipatan Rp500: 500 * ceil(14.300/500) = 500 * ceil(28,6) = 500 * 29 = Rp14.500.<br><strong>Latihan:</strong> Bulatkan 37 menit ke bawah ke kelipatan 15 menit! <strong>Kunci:</strong> 15 * floor(37/15) = 15 * 2 = 30 menit.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk kelipatan k positif tetap.</p>
  <h4>Keterkaitan</h4><p>Perluasan langsung Bab 1-2 ke satuan kelipatan praktis. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 2.3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan balik hasil floor/ceil dengan k sehingga hanya mendapatkan indeks 29 bukan Rp14.500.</p>
  </details>
  <details>
  <summary><h3>C. Pembulatan aman konservatif (beban vs kapasitas)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih floor untuk kapasitas tersedia dan ceil untuk perkiraan beban agar keputusan teknik memiliki margin aman.</p>
  <h4>Poin bahasan</h4><ul><li>Kapasitas aman = dibulatkan ke bawah (floor).</li><li>Kebutuhan/beban aman = dibulatkan ke atas (ceil).</li><li>Perhitungan margin cadangan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Sistem aman bila ceil_k(Beban) &lt;= floor_k(Kapasitas).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) bulatkan nilai beban ke atas, (2) bulatkan nilai kapasitas ke bawah, (3) bandingkan keduanya.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Beban kabel 41,2 kg (kelipatan 5 ke atas -&gt; 45 kg), daya tahan tiang 48,7 kg (kelipatan 5 ke bawah -&gt; 45 kg). Masih memenuhi syarat aman.<br><strong>Latihan:</strong> Bagaimana jika daya tahan tiang 44,9 kg? <strong>Kunci:</strong> floor_5(44,9) = 40 kg &lt; 45 kg (tidak memenuhi margin konservatif).</p>
  <h4>Batas Cakupan</h4><p>Hanya ilustrasi aturan pembulatan konservatif sederhana.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan nilai praktis pemilihan arah pembulatan. <strong>Sumber:</strong> Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022), <em>Introduction to Algorithms</em> (4th ed., Bab 3). MIT Press.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan kapasitas ke atas sehingga memberi rasa aman palsu.</p>
  </details>
  <details>
  <summary><h3>D. Memotong angka desimal (truncation) vs lantai</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan pemotongan desimal menuju nol dari fungsi lantai pada angka negatif.</p>
  <h4>Poin bahasan</h4><ul><li>Untuk x &gt;= 0: trunc(x) = floor(x).</li><li>Untuk x &lt; 0: trunc(x) = ceil(x), berbeda dari floor(x)!</li><li>Contoh nyata pada suhu minus derajat Celsius.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>trunc(x) = floor(x) bila x &gt;= 0, dan trunc(x) = ceil(x) bila x &lt; 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) cek tanda x, (2) bila negatif, bedakan dengan tegas antara “potong desimal” (-2) dan “lantai” (-3).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk suhu -2,8 C: trunc(-2,8) = -2, floor(-2,8) = -3, ceil(-2,8) = -2.<br><strong>Latihan:</strong> Untuk x = -0,4, bandingkan trunc(x), floor(x), dan ceil(x). <strong>Kunci:</strong> trunc=0, floor=-1, ceil=0.</p>
  <h4>Batas Cakupan</h4><p>Menghindari kebingungan lintas konvensi kalkulator dan kode.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan pembagian bulat negatif Bab 5A. <strong>Sumber:</strong> Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <em>Concrete Mathematics</em> (2nd ed., Bab 3). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Menganggap fungsi int() pada komputer selalu sama dengan floor() untuk bilangan negatif.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat aturan pembulatan data ukur</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun catatan singkat standar pembulatan yang dipilih pada laporan data ukur.</p>
  <h4>Poin bahasan</h4><ul><li>Mencantumkan jenis (floor/ceil/round), kelipatan k, dan satuan.</li><li>Contoh dua baris data asli dan data olahan.</li><li>Mencegah salah tafsir pihak pembaca laporan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Format: “Nilai dibulatkan dengan [floor/ceil] ke kelipatan [k] [satuan]”.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) tulis aturan pembulatan di bawah judul tabel, (2) pastikan semua baris mengikuti aturan yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> “Lama panggilan dibulatkan ke atas (ceil) ke kelipatan 1 menit: 2,1 mnt -&gt; 3 mnt.”<br><strong>Latihan:</strong> Apa yang terjadi jika satu tabel mencampur aturan floor untuk data A dan ceil untuk data B tanpa catatan? <strong>Kunci:</strong> Data menjadi tidak sebanding dan menyesatkan pembaca.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada dokumentasi konsistensi pembulatan.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan tabel kasus pembulatan Bab 10. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 2.3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Menyajikan tabel hasil akhir tanpa menyebutkan arah pembulatan yang dipakai.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Tabel kasus pembulatan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun tabel perbandingan langsung antara floor, ceil, trunc, dan round pada bilangan positif, negatif, bulat, dan titik tengah setengah.</p>
  <details>
  <summary><h3>A. Tabel empat mode pembulatan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengisi tabel perbandingan floor(x), ceil(x), trunc(x), dan round(x) untuk enam nilai uji x berbeda.</p>
  <h4>Poin bahasan</h4><ul><li>Kolom: x, floor(x), ceil(x), trunc(x), round(x).</li><li>Perbedaan perilaku mencolok pada bilangan negatif.</li><li>Kesamaan seluruh kolom pada bilangan bulat.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Mode round(x) memakai pembulatan ke bilangan bulat terdekat (half up untuk positif: floor(x + 0,5)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) uji x = -2,7; -2,5; -0,3; 0,3; 2,5; 2,7; (2) isi keempat kolom secara teliti; (3) soroti sel yang berbeda.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk x = -2,7: floor=-3, ceil=-2, trunc=-2, round=-3. Untuk x = 2,7: floor=2, ceil=3, trunc=2, round=3.<br><strong>Latihan:</strong> Isi baris untuk x = -0,3. <strong>Kunci:</strong> floor=-1, ceil=0, trunc=0, round=0.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aturan pembulatan statistik half-to-even secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Merangkum perbedaan Bab 1, 2, 4D, dan 9D dalam satu tabel acuan. <strong>Sumber:</strong> Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <em>Concrete Mathematics</em> (2nd ed., Bab 3). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan trunc(-2,7) dengan floor(-2,7) pada tabel perbandingan.</p>
  </details>
  <details>
  <summary><h3>B. Tabel kelipatan dan pecahan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel nilai floor(n/k) dan ceil(n/k) beserta sisa bagi untuk pola pembagian periodik.</p>
  <h4>Poin bahasan</h4><ul><li>Kolom: n, n/k, floor(n/k), ceil(n/k), n mod k.</li><li>Mengamati lompatan floor di kelipatan k dan lompatan ceil tepat sesudah kelipatan k.</li><li>Pemanfaatan untuk memprediksi kapasitas wadah.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk k=4, nilai floor(n/4) berubah di n=4, 8, 12; sedangkan ceil(n/4) berubah di n=5, 9, 13.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) susun baris n=1..8 dengan k=4, (2) tandai baris tempat floor=ceil.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> n=4: floor=1, ceil=1, mod=0. n=5: floor=1, ceil=2, mod=1.<br><strong>Latihan:</strong> Pada nilai n mana saja di antara 1 sampai 12 berlaku floor(n/4) = ceil(n/4)? <strong>Kunci:</strong> n = 4, 8, 12.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada pembagi bulat positif k.</p>
  <h4>Keterkaitan</h4><p>Memperjelas pola periodik Bab 5A-5D. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 2.3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Mengira floor(n/4) dan ceil(n/4) melompat di angka n yang sama.</p>
  </details>
  <details>
  <summary><h3>C. Tabel keputusan pemilihan fungsi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun matriks panduan cepat kapan harus memilih floor, ceil, atau round sesuai kata kunci soal.</p>
  <h4>Poin bahasan</h4><ul><li>“Maksimum penuh / sisa dibuang / siklus selesai” -&gt; floor.</li><li>“Minimum wadah / semua muat / tarif dibulatkan ke atas” -&gt; ceil.</li><li>“Terdekat” -&gt; round.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Setiap aturan pembulatan dipilih berdasarkan konsekuensi sisa terhadap batasan masalah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) identifikasi kata kunci batasan, (2) cocokkan dengan kolom tabel, (3) tulis alasan singkat.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> “Tentukan minimum truk agar seluruh 53 ton pasir terangkut” -&gt; kata kunci “minimum” + “seluruh terangkut” -&gt; ceil.<br><strong>Latihan:</strong> “Berapa maksimum loyang penuh dari 25 butir telur bila 1 loyang butuh 4 butir?” -&gt; fungsi apa? <strong>Kunci:</strong> floor(25/4) = 6 loyang penuh.</p>
  <h4>Batas Cakupan</h4><p>Digunakan sebagai daftar periksa cepat sebelum menghitung soal cerita.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 5E dengan seluruh latihan Bab 12-18. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 2.3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Memilih ceil hanya karena sisa desimal lebih dari 0,5 (menggunakan logika round pada soal kapasitas).</p>
  </details>
  <details>
  <summary><h3>D. Memeriksa hasil dengan tabel silang</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi keabsahan setiap nilai di tabel menggunakan pertidaksamaan dasar lantai dan atap.</p>
  <h4>Poin bahasan</h4><ul><li>Uji lantai: floor(x) &lt;= x &lt; floor(x) + 1.</li><li>Uji atap: ceil(x) - 1 &lt; x &lt;= ceil(x).</li><li>Uji selisih: ceil(x) - floor(x) in {0, 1}.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Nilai n dinyatakan sah sebagai floor(x) jika dan hanya jika n in Z dan n &lt;= x &lt; n+1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah audit: (1) cek hasil berupa bilangan bulat, (2) uji pertidaksamaan batas kiri dan kanan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Klaim floor(-1,2) = -1 diuji: apakah -1 &lt;= -1,2? SALAH. Koreksi: -2 &lt;= -1,2 &lt; -1.<br><strong>Latihan:</strong> Uji klaim ceil(4,0) = 5. <strong>Kunci:</strong> SALAH; 5 - 1 = 4 tidak kurang tegas dari 4,0. Nilai benar: 4.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada audit mandiri numerik.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan ketelitian untuk katalog kesalahan Bab 11. <strong>Sumber:</strong> Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <em>Concrete Mathematics</em> (2nd ed., Bab 3). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa tanda kurang dari tegas (&lt;) pada batas kanan lantai.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat tabel pembulatan untuk pelaporan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan ringkasan aturan dan hasil tabel agar mudah dibaca ulang oleh tim operasional.</p>
  <h4>Poin bahasan</h4><ul><li>Cantumkan definisi simbol yang digunakan.</li><li>Tunjukkan satu baris contoh perhitungan lengkap.</li><li>Pisahkan kolom nilai mentah dari kolom nilai bulat.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kolom wajib: Data Mentah, Aturan, Hasil Bulat, Sisa / Ruang Kosong.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) beri judul tabel jelas, (2) tuliskan rumus yang dipakai di catatan kaki tabel.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> 37 unit | ceil(37/10) | 4 dus | 3 slot kosong.<br><strong>Latihan:</strong> Lengkapi baris untuk 37 unit dengan aturan floor(37/10)! <strong>Kunci:</strong> 37 unit | floor(37/10) | 3 dus penuh | 7 unit sisa.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas format ekspor spreadsheet.</p>
  <h4>Keterkaitan</h4><p>Standar penyajian Bab 14 dan 18. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 2.3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan kolom nilai mentah sehingga hasil pembulatan tidak dapat diaudit kembali.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Kesalahan umum pembulatan</h2></summary>
<p><strong>Catatan:</strong> Bab ini merinci lima kesalahan paling sering dalam bekerja dengan fungsi lantai, atap, dan pencacahan batas selang beserta perbaikannya.</p>
  <details>
  <summary><h3>A. Tertukar floor dan ceil pada bilangan negatif</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperbaiki kesalahan arah pembulatan untuk bilangan real negatif.</p>
  <h4>Poin bahasan</h4><ul><li>Garis bilangan membantu melihat kiri (lebih kecil) vs kanan (lebih besar).</li><li>floor(-3,1) = -4, bukan -3.</li><li>ceil(-3,1) = -3, bukan -2 atau -4.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Gunakan sifat refleksi Bab 2D: floor(-x) = -ceil(x) untuk menghindari tebakan langsung.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perbaikan: (1) ubah ke bentuk positif melalui sifat refleksi, (2) hitung ceil/floor positif, (3) kembalikan tanda negatif.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> floor(-5,2) = -ceil(5,2) = -6.<br><strong>Latihan:</strong> Perbaiki kesalahan siswa yang menulis ceil(-1,9) = -2. <strong>Kunci:</strong> Salah; -1 &gt; -1,9 sehingga ceil(-1,9) = -1.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada tanda negatif non-bulat.</p>
  <h4>Keterkaitan</h4><p>Mengulas kesalahan utama Bab 1 dan 2. <strong>Sumber:</strong> Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <em>Concrete Mathematics</em> (2nd ed., Bab 3). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Menganggap “ke bawah” berarti mengecilkan nilai mutlak padahal berarti bergerak ke kiri pada garis bilangan.</p>
  </details>
  <details>
  <summary><h3>B. Menggunakan pembulatan biasa padahal perlu ceil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengoreksi kebiasaan memakai round(x) pada soal wadah, kendaraan, atau tiket wajib muat.</p>
  <h4>Poin bahasan</h4><ul><li>Pada n=25 dan kapasitas k=10: 25/10 = 2,5 (round=3); pada n=21: 21/10 = 2,1 (round=2, gagal!).</li><li>Sekalipun sisa 0,1 atau 0,01 tetap memerlukan 1 wadah utuh tambahan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Solusi sah wadah wajib memenuhi k * w &gt;= n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perbaikan: (1) kalikan jawaban dengan kapasitas wadah k, (2) bila k*w &lt; n, berarti kurang dan wajib dinaikkan ke ceil.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> 41 tamu naik mobil isi 10: 41/10=4,1. Jika dibulatkan biasa jadi 4 mobil (kapasitas 40 &lt; 41, 1 tamu tertinggal). Wajib ceil = 5 mobil.<br><strong>Latihan:</strong> Mengapa 91/15 = 6,07 tidak boleh dibulatkan menjadi 6 dus? <strong>Kunci:</strong> Karena 6 x 15 = 90 &lt; 91 (1 barang tidak tertampung).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada konteks kapasitas wajib.</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan fatal pada Bab 8 dan 18. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 2.3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan aturan “di bawah 0,5 dibulatkan ke bawah” tanpa memikirkan sisa barang yang harus ditampung.</p>
  </details>
  <details>
  <summary><h3>C. Melakukan pembulatan terlalu dini di tengah hitung</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bagaimana membulatkan hasil antara dapat menyebabkan hasil akhir meleset.</p>
  <h4>Poin bahasan</h4><ul><li>Kasus penjumlahan dua pecahan sebelum dikenakan ceil atau floor.</li><li>Bandingkan floor(1,6 + 1,6) = 3 vs floor(1,6) + floor(1,6) = 2.</li><li>Aturan: lakukan operasi aljabar terlebih dulu, bulatkan hanya di langkah akhir.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>floor(x + y) tidak sama dengan floor(x) + floor(y) secara umum.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah koreksi: (1) simpan nilai pecahan eksak selama perhitungan antara, (2) kenakan floor/ceil satu kali pada total akhir jika konteks mengizinkan penggabungan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Dua kain sisa 1,6 m dan 1,6 m (jika boleh disambung) total 3,2 m -&gt; floor = 3 m (bukan 1+1 = 2 m).<br><strong>Latihan:</strong> Hitung ceil(1,2 + 1,2) vs ceil(1,2) + ceil(1,2)! <strong>Kunci:</strong> ceil(2,4) = 3, sedangkan 2 + 2 = 4.</p>
  <h4>Batas Cakupan</h4><p>Pengecualian berlaku bila soal memang melarang penggabungan (misal dua dus terpisah).</p>
  <h4>Keterkaitan</h4><p>Menerapkan ketidaksamaan Bab 3C. <strong>Sumber:</strong> Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <em>Concrete Mathematics</em> (2nd ed., Bab 3). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan setiap suku sebelum dijumlahkan sehingga kesalahan akumulasi bertambah.</p>
  </details>
  <details>
  <summary><h3>D. Mengeluarkan pengali bukan penjumlah bilangan bulat</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengoreksi kesalahan aljabar floor(k * x) = k * floor(x).</p>
  <h4>Poin bahasan</h4><ul><li>Sifat geser Bab 3A hanya berlaku untuk penjumlahan n in Z.</li><li>Untuk perkalian, k * floor(x) bisa jauh lebih kecil dari floor(k * x).</li><li>Gunakan contoh penyanggah cepat x = 0,5 dan k = 2.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Uji penyanggah: floor(2 * 0,5) = floor(1) = 1, sedangkan 2 * floor(0,5) = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah koreksi: (1) hitung hasil kali di dalam kurung dulu sebelum mengenakan lantai/atap.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Hitung floor(3 * 1,7): benar = floor(5,1) = 5; salah = 3 * floor(1,7) = 3.<br><strong>Latihan:</strong> Cari contoh penyanggah untuk ceil(2x) = 2 ceil(x)! <strong>Kunci:</strong> x = 0,3: ceil(0,6) = 1, sedangkan 2 ceil(0,3) = 2.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kasus khusus di mana x bilangan bulat.</p>
  <h4>Keterkaitan</h4><p>Menegaskan batas sifat geser Bab 3A. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 2.3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Menarik konstanta 3 keluar dari tanda floor seperti sifat linear biasa.</p>
  </details>
  <details>
  <summary><h3>E. Mengabaikan selisih satu pada batas inklusif</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum kesalahan klasik melupakan +1 pada selang tertutup [a, b] dan tiang garis lurus.</p>
  <h4>Poin bahasan</h4><ul><li>Bandingkan banyak halaman dari 10 ke 20 (11, bukan 10).</li><li>Bedakan panjang jarak vs banyak titik ujung.</li><li>Gunakan selalu uji sanity n=1 dan n=2 (Bab 6E).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Banyak elemen bulat dalam [a, b] adalah b - a + 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah koreksi: (1) gambar garis bilangan pendek untuk contoh kecil, (2) hitung titik secara langsung, (3) cocokkan dengan rumus.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Banyak kursi bernomor 12 sampai 18 adalah 18 - 12 + 1 = 7 kursi.<br><strong>Latihan:</strong> Berapa banyak bilangan bulat dari -3 hingga 3 (inklusif)? <strong>Kunci:</strong> 3 - (-3) + 1 = 7 bilangan.</p>
  <h4>Batas Cakupan</h4><p>Menutup katalog lima kesalahan umum utama.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 6 ke latihan mandiri Bab 12-13. <strong>Sumber:</strong> Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <em>Concrete Mathematics</em> (2nd ed., Bab 3). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Lupa menambahkan +1 saat kedua batas selang sama-sama inklusif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Latihan lantai</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan latihan berjenjang khusus fungsi lantai: perhitungan langsung, penyelesaian persamaan, pencacahan kelipatan, serta alokasi penuh.</p>
  <details>
  <summary><h3>A. Latihan evaluasi langsung floor</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai floor dari enam ekspresi yang memuat pecahan, akar, dan bilangan negatif.</p>
  <h4>Poin bahasan</h4><ul><li>Evaluasi bertahap dari dalam ke luar.</li><li>Penggunaan refleksi untuk angka negatif.</li><li>Pengecekan batas n &lt;= x &lt; n+1.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>n = floor(x) &lt;=&gt; n in Z dan n &lt;= x &lt; n+1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) hitung ekspresi numerik dalam tanda floor, (2) geser ke kiri ke bilangan bulat terdekat.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> floor(1/2 + floor(3/2)) = floor(0,5 + 1) = floor(1,5) = 1.<br><strong>Latihan:</strong> Hitung floor(-7/2) + floor(7/2)! <strong>Kunci:</strong> -4 + 3 = -1.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada evaluasi angka tanpa variabel.</p>
  <h4>Keterkaitan</h4><p>Menguji ulang Bab 1 dan Bab 3. <strong>Sumber:</strong> Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <em>Concrete Mathematics</em> (2nd ed., Bab 3). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Menjawab floor(-7/2) + floor(7/2) = 0.</p>
  </details>
  <details>
  <summary><h3>B. Latihan menyelesaikan persamaan floor(ax + b) = c</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan himpunan solusi x dalam bentuk interval kontinu dari persamaan lantai linear.</p>
  <h4>Poin bahasan</h4><ul><li>Ubah ke c &lt;= ax + b &lt; c + 1.</li><li>Perhatikan pembalikan tanda jika a negatif.</li><li>Verifikasi satu titik di dalam dan di luar batas.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>floor(ax + b) = c &lt;=&gt; c &lt;= ax + b &lt; c + 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) tulis pertidaksamaan ganda, (2) kurangi b, (3) bagi dengan a.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> floor(3x - 1) = 4 -&gt; 4 &lt;= 3x - 1 &lt; 5 -&gt; 5 &lt;= 3x &lt; 6 -&gt; 5/3 &lt;= x &lt; 2.<br><strong>Latihan:</strong> Selesaikan floor(2x + 3) = -1! <strong>Kunci:</strong> -1 &lt;= 2x + 3 &lt; 0 -&gt; -4 &lt;= 2x &lt; -3 -&gt; -2 &lt;= x &lt; -1,5.</p>
  <h4>Batas Cakupan</h4><p>Koefisien a diasumsikan positif (atau dijelaskan singkat bila negatif).</p>
  <h4>Keterkaitan</h4><p>Melatih Bab 1D secara mendalam. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 2.3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Lupa menambahkan +1 hanya di sisi kanan sehingga menulis c &lt;= ax+b &lt;= c+1.</p>
  </details>
  <details>
  <summary><h3>C. Latihan kelipatan dan pembagian lantai</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencacah banyaknya kelipatan m dalam selang tertentu menggunakan rumus selisih lantai.</p>
  <h4>Poin bahasan</h4><ul><li>Penerapan floor(b/m) - floor((a-1)/m).</li><li>Pencacahan kelipatan dua bilangan sekaligus memakai KPK.</li><li>Verifikasi cepat untuk rentang kecil.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Banyak kelipatan m di [a, b] adalah floor(b/m) - floor((a-1)/m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) hitung floor batas atas, (2) hitung floor (batas bawah - 1), (3) kurangkan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Kelipatan 8 dari 100 sampai 200: floor(200/8) - floor(99/8) = 25 - 12 = 13.<br><strong>Latihan:</strong> Berapa kelipatan 3 dan sekaligus 5 (yaitu KPK 15) antara 1 dan 200? <strong>Kunci:</strong> floor(200/15) = 13.</p>
  <h4>Batas Cakupan</h4><p>Hanya menghitung kelipatan bilangan bulat positif.</p>
  <h4>Keterkaitan</h4><p>Menerapkan identitas Bab 4B. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 2.3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Mengira kelipatan 3 dan 5 dihitung dengan menjumlahkan floor(200/3) + floor(200/5).</p>
  </details>
  <details>
  <summary><h3>D. Latihan pembagian objek penuh floor</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan soal produksi maksimum dan pemotongan bahan menggunakan floor.</p>
  <h4>Poin bahasan</h4><ul><li>Hitung jumlah unit utuh maksimum.</li><li>Hitung sisa bahan tak terpakai.</li><li>Identifikasi bahan pembatas bila bahan lebih dari satu.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Maksimum paket = floor(stok / kebutuhan per paket).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) bagi stok dengan kebutuhan, (2) ambil lantai, (3) tulis sisa.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> 140 cm kawat untuk bingkai butuh 18 cm: floor(140/18) = 7 bingkai, sisa 14 cm.<br><strong>Latihan:</strong> Dari 750 ml sirup, berapa gelas penuh isi 120 ml yang dapat disajikan? <strong>Kunci:</strong> floor(750/120) = 6 gelas penuh, sisa 30 ml.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk satu satuan seragam.</p>
  <h4>Keterkaitan</h4><p>Memantapkan aplikasi Bab 7. <strong>Sumber:</strong> Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <em>Concrete Mathematics</em> (2nd ed., Bab 3). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan 750/120 = 6,25 ke atas menjadi 7 gelas.</p>
  </details>
  <details>
  <summary><h3>E. Latihan pembuktian sifat floor sederhana</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis pembuktian singkat menggunakan dekomposisi x = n + theta.</p>
  <h4>Poin bahasan</h4><ul><li>Substitusi x = n + theta (n in Z, 0 &lt;= theta &lt; 1).</li><li>Pisahkan kasus interval theta.</li><li>Simpulkan kedua ruas sama.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Uji untuk semua 0 &lt;= theta &lt; 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) definisikan n dan theta, (2) substitusi ke kedua ruas, (3) tunjukkan kesamaan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Buktikan floor(x) = floor(floor(x)): misal n=floor(x) in Z, maka floor(n)=n=floor(x).<br><strong>Latihan:</strong> Jika n bilangan bulat ganjil, buktikan floor(n/2) = (n-1)/2! <strong>Kunci:</strong> Tulis n = 2k+1, maka floor(k + 1/2) = k = (n-1)/2.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada bukti langsung satu atau dua langkah.</p>
  <h4>Keterkaitan</h4><p>Menutup bab latihan lantai sebelum masuk ke latihan atap Bab 13. <strong>Sumber:</strong> Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <em>Concrete Mathematics</em> (2nd ed., Bab 3). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan contoh satu angka ganjil n=5 sebagai pengganti bukti umum n=2k+1.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan atap</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan latihan berjenjang khusus fungsi atap: evaluasi langsung, persamaan interval, konversi integer ke lantai, serta aplikasi wadah minimum.</p>
  <details>
  <summary><h3>A. Latihan evaluasi langsung ceil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai ceil dari enam ekspresi pecahan, akar, dan negatif.</p>
  <h4>Poin bahasan</h4><ul><li>Pergerakan ke kanan pada garis bilangan.</li><li>Evaluasi bersarang dari dalam ke luar.</li><li>Pengecekan selang n-1 &lt; x &lt;= n.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>n = ceil(x) &lt;=&gt; n in Z dan n-1 &lt; x &lt;= n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) hitung nilai di dalam tanda ceil, (2) bulatkan ke kanan menuju bilangan bulat terdekat.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> ceil(1/2 + ceil(1/2)) = ceil(0,5 + 1) = ceil(1,5) = 2.<br><strong>Latihan:</strong> Hitung ceil(-5/3) + ceil(5/3)! <strong>Kunci:</strong> -1 + 2 = 1.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada evaluasi angka eksak.</p>
  <h4>Keterkaitan</h4><p>Menguji ulang Bab 2. <strong>Sumber:</strong> Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <em>Concrete Mathematics</em> (2nd ed., Bab 3). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Menjawab ceil(-5/3) = -2 karena lupa bahwa -1 &gt; -1,67.</p>
  </details>
  <details>
  <summary><h3>B. Latihan menyelesaikan persamaan ceil(ax + b) = c</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan himpunan solusi x dalam interval setengah terbuka dari persamaan atap linear.</p>
  <h4>Poin bahasan</h4><ul><li>Ubah ke c - 1 &lt; ax + b &lt;= c.</li><li>Verifikasi titik batas kanan termasuk dalam solusi.</li><li>Verifikasi titik batas kiri tidak termasuk.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>ceil(ax + b) = c &lt;=&gt; c - 1 &lt; ax + b &lt;= c.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) tulis pertidaksamaan ganda, (2) selesaikan untuk x, (3) uji titik ujung.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> ceil(2x + 1) = 4 -&gt; 3 &lt; 2x + 1 &lt;= 4 -&gt; 2 &lt; 2x &lt;= 3 -&gt; 1 &lt; x &lt;= 1,5.<br><strong>Latihan:</strong> Selesaikan ceil(x/2) = 5! <strong>Kunci:</strong> 4 &lt; x/2 &lt;= 5 -&gt; 8 &lt; x &lt;= 10.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada bentuk linear satu variabel.</p>
  <h4>Keterkaitan</h4><p>Melatih ulang Bab 2C. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 2.3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Menukar tanda &lt; dan &lt;= sehingga batas kiri ikut masuk dan batas kanan tertinggal.</p>
  </details>
  <details>
  <summary><h3>C. Latihan konversi ceil(a/b) ke floor</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mempraktikkan rumus ceil(a/b) = floor((a + b - 1)/b) untuk berbagai kasus habis dibagi dan bersisa.</p>
  <h4>Poin bahasan</h4><ul><li>Verifikasi pada kasus sisa 0, sisa 1, dan sisa b-1.</li><li>Manfaat dalam pemrograman bilangan bulat bebas floating-point.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>ceil(a/b) = floor((a + b - 1)/b) untuk a in Z, b in Z^+.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) hitung a + b - 1, (2) bagi bulat lantai dengan b, (3) cocokkan dengan nilai ceil langsung.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> a=20, b=6: floor(25/6) = 4; langsung ceil(20/6)=4. Untuk a=18, b=6: floor(23/6)=3; langsung ceil(3)=3.<br><strong>Latihan:</strong> Hitung ceil(53/7) memakai rumus konversi lantai! <strong>Kunci:</strong> floor((53+7-1)/7) = floor(59/7) = 8.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk pembilang dan penyebut bulat dengan b &gt; 0.</p>
  <h4>Keterkaitan</h4><p>Memantapkan rumus konversi Bab 3E. <strong>Sumber:</strong> Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <em>Concrete Mathematics</em> (2nd ed., Bab 3). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengurangi 1 pada pembilang (menulis floor((a+b)/b)) sehingga salah saat a habis dibagi b.</p>
  </details>
  <details>
  <summary><h3>D. Latihan minimum wadah dan batch</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan tiga soal penerapan fungsi atap pada pengiriman, ruang kelas, dan tarif.</p>
  <h4>Poin bahasan</h4><ul><li>Identifikasi kapasitas per wadah k dan total beban n.</li><li>Hitung ceil(n/k) dan sisa ruang kosong.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Sisa ruang kosong = k * ceil(n/k) - n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) hitung ceil(n/k), (2) hitung kapasitas total k * ceil(n/k), (3) kurangi dengan n untuk sisa ruang.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> 85 siswa diuji dalam ruangan berkapasitas 24 kursi: ceil(85/24) = 4 ruangan, sisa kursi kosong = 96 - 85 = 11 kursi.<br><strong>Latihan:</strong> Paket berat 2,15 kg dikenai tarif Rp15.000 per kg dibulatkan ke atas. Hitung biayanya! <strong>Kunci:</strong> ceil(2,15) = 3 kg -&gt; Rp45.000.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengoptimalan ukuran wadah campuran.</p>
  <h4>Keterkaitan</h4><p>Memantapkan aplikasi Bab 8. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 2.3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Menghitung sisa ruang negatif karena memakai floor alih-alih ceil.</p>
  </details>
  <details>
  <summary><h3>E. Latihan pembuktian sifat ceil sederhana</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan sifat sederhana fungsi atap seperti ceil(n/2) = (n+1)/2 untuk bilangan bulat ganjil.</p>
  <h4>Poin bahasan</h4><ul><li>Substitusi bentuk umum n=2k dan n=2k+1.</li><li>Penggunaan sifat refleksi ceil(-x) = -floor(x).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Gunakan n = 2k+1 untuk kasus ganjil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) nyatakan n dalam bentuk 2k+1, (2) bagi 2 menjadi k + 1/2, (3) kenakan ceil untuk mendapat k+1 = (n+1)/2.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Buktikan ceil(n/2) + floor(n/2) = n untuk n=2k+1: (k+1) + k = 2k+1 = n.<br><strong>Latihan:</strong> Jika n=19, verifikasi identitas tersebut! <strong>Kunci:</strong> ceil(9,5) + floor(9,5) = 10 + 9 = 19.</p>
  <h4>Batas Cakupan</h4><p>Bukti berfokus pada sifat paritas dan refleksi.</p>
  <h4>Keterkaitan</h4><p>Menutup bab latihan atap sebelum masuk soal cerita kotak Bab 14. <strong>Sumber:</strong> Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <em>Concrete Mathematics</em> (2nd ed., Bab 3). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Menulis ceil((2k+1)/2) = k alih-alih k+1.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Soal cerita banyak kotak</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengolah soal cerita pengemasan bertahap: kotak tunggal, kotak multi-ukuran, pemesanan karton tambahan, dan perbandingan efisiensi ukuran dus.</p>
  <details>
  <summary><h3>A. Kotak untuk satu jenis barang</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan banyak kotak minimum, kapasitas kosong, dan biaya total kemasan.</p>
  <h4>Poin bahasan</h4><ul><li>Jumlah kotak = ceil(n/k).</li><li>Biaya kemasan = jumlah kotak * harga per kotak.</li><li>Persentase keterisian rata-rata kotak.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Keterisian rata-rata = (n / (k * ceil(n/k))) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) hitung ceil(n/k), (2) hitung biaya dan sisa ruang kosong, (3) hitung persen keterisian.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> 310 buku dikemas dalam dus isi 25 seharga Rp4.000/dus. Jumlah dus = ceil(310/25) = 13 dus (biaya Rp52.000). Ruang kosong = 325-310 = 15 buku.<br><strong>Latihan:</strong> Hitung keterisian rata-rata pada kasus tersebut! <strong>Kunci:</strong> (310 / 325) x 100% = 95,4%.</p>
  <h4>Batas Cakupan</h4><p>Satu ukuran kotak seragam.</p>
  <h4>Keterkaitan</h4><p>Penerapan lengkap fungsi atap pada pengemasan. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 2.3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Membagi 310 dengan 25 = 12,4 lalu mengalikan biaya dengan 12,4 (seolah boleh membeli 0,4 dus).</p>
  </details>
  <details>
  <summary><h3>B. Membandingkan dua ukuran kotak berbeda</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih antara dus kecil atau dus besar berdasarkan total biaya pengemasan untuk sejumlah n barang.</p>
  <h4>Poin bahasan</h4><ul><li>Hitung ceil(n/k1) * harga1 vs ceil(n/k2) * harga2.</li><li>Menyadari bahwa dus lebih murah per unit kapasitas bisa lebih mahal bila banyak ruang terbuang.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pilih i yang meminimumkan ceil(n / k_i) * P_i.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) hitung jumlah dus dan biaya untuk opsi A, (2) hitung untuk opsi B, (3) bandingkan biaya totalnya.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Mengemas 130 cangkir. Dus kecil (isi 20, Rp3.000): ceil(130/20)=7 dus -&gt; Rp21.000. Dus besar (isi 50, Rp6.500): ceil(130/50)=3 dus -&gt; Rp19.500 (lebih hemat!).<br><strong>Latihan:</strong> Bandingkan lagi untuk 110 cangkir! <strong>Kunci:</strong> Dus kecil: 6*3.000=Rp18.000; Dus besar: 3*6.500=Rp19.500 (dus kecil menang!).</p>
  <h4>Batas Cakupan</h4><p>Hanya membandingkan opsi homogen (semua kecil vs semua besar).</p>
  <h4>Keterkaitan</h4><p>Melatih pemikiran keputusan berbasis ceil. <strong>Sumber:</strong> Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <em>Concrete Mathematics</em> (2nd ed., Bab 3). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Memilih dus besar hanya karena harga per cangkir (6.500/50 = Rp130) lebih murah daripada dus kecil (Rp150).</p>
  </details>
  <details>
  <summary><h3>C. Pengemasan bertahap ke peti kirim</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kebutuhan kotak dalam dan peti luar secara berurutan pada pengiriman barang.</p>
  <h4>Poin bahasan</h4><ul><li>Kotak dalam = ceil(n / k_dalam).</li><li>Peti luar = ceil(kotak_dalam / k_luar).</li><li>Verifikasi identitas ceil bersarang Bab 4A.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Total peti = ceil(ceil(n/k_dalam)/k_luar) = ceil(n/(k_dalam*k_luar)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) hitung kotak dalam, (2) hitung peti luar, (3) hitung sisa ruang di kedua level.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> 500 botol -&gt; kotak isi 12 -&gt; peti isi 6 kotak. Kotak = ceil(500/12) = 42 kotak. Peti = ceil(42/6) = 7 peti tepat.<br><strong>Latihan:</strong> Jika jumlah botol bertambah 1 menjadi 501, berapa kotak dan peti? <strong>Kunci:</strong> ceil(501/12) = 42 kotak (masih muat karena 42*12=504), tetap 7 peti.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penggabungan barang berbeda jenis dalam satu kotak.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 8C dalam skenario distribusi penuh. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 2.3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Langsung menaikkan jumlah peti setiap kali n bertambah tanpa mengecek ruang sisa di kotak terakhir.</p>
  </details>
  <details>
  <summary><h3>D. Memisahkan barang berbeda jenis (tanpa campur)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung total kotak jika barang tipe A dan tipe B tidak boleh dicampur dalam satu kotak.</p>
  <h4>Poin bahasan</h4><ul><li>Wajib hitung terpisah: ceil(n_A/k) + ceil(n_B/k).</li><li>Berbeda dari ceil((n_A + n_B)/k) bila keduanya boleh dicampur.</li><li>Menghitung penghematan kotak bila aturan pencampuran dibuka.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Tanpa campur: ceil(n_A/k) + ceil(n_B/k) &gt;= ceil((n_A + n_B)/k).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) hitung ceil tiap tipe terpisah, (2) jumlahkan, (3) bandingkan dengan skenario campur jika diminta.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> 14 baju biru dan 14 baju merah, dus isi 10. Tanpa campur: ceil(1,4)+ceil(1,4)=2+2=4 dus. Boleh campur: ceil(28/10)=3 dus (hemat 1 dus).<br><strong>Latihan:</strong> Jika baju biru 19 dan merah 11, berapa hematnya jika boleh dicampur? <strong>Kunci:</strong> Tanpa campur: 2+2=4; campur: ceil(30/10)=3 (hemat 1 dus).</p>
  <h4>Batas Cakupan</h4><p>Kapasitas dus k sama untuk semua jenis barang.</p>
  <h4>Keterkaitan</h4><p>Menerapkan ketidaksamaan ceil Bab 3C pada aturan logistik. <strong>Sumber:</strong> Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <em>Concrete Mathematics</em> (2nd ed., Bab 3). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan n_A + n_B sebelum membagi padahal soal melarang pencampuran jenis.</p>
  </details>
  <details>
  <summary><h3>E. Menyimpulkan rencana kemasan optimal</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun ringkasan akhir jumlah dus, biaya, keterisian, dan sisa ruang untuk laporan pengemasan.</p>
  <h4>Poin bahasan</h4><ul><li>Rekap opsi terpilih lengkap dengan angkanya.</li><li>Catatan sisa ruang yang tersedia untuk pesanan tambahan.</li><li>Verifikasi akhir seluruh barang muat 100%.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Cek wajib: total kapasitas &gt;= total barang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) tulis opsi terbaik, (2) lampirkan cek kapasitas &gt;= n, (3) sebutkan sisa ruang.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Rekomendasi: gunakan 13 dus isi 25 (Rp52.000) untuk 310 buku; kapasitas 325 buku, tersisa 15 slot.<br><strong>Latihan:</strong> Jika pesanan naik menjadi 326 buku, berapa dus isi 25 yang diperlukan? <strong>Kunci:</strong> ceil(326/25) = 14 dus.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pelaporan logistik diskrit.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan alur menuju penaksiran bahan Bab 15. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 2.3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Melupakan verifikasi kapasitas akhir sehingga pesanan berlebih terlewat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Menaksir kebutuhan bahan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan ceil untuk memesan bahan baku (keramik, cat, kain) dengan cadangan keamanan agar pengerjaan tidak terhenti kekurangan bahan.</p>
  <details>
  <summary><h3>A. Menghitung jumlah kaleng cat minimum</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan jumlah minimum kaleng cat dari luas bidang dibagi daya sebar per kaleng.</p>
  <h4>Poin bahasan</h4><ul><li>Daya sebar kaleng dalam m^2/kaleng.</li><li>Jika ada 2 lapis pengecatan, kalikan luas dengan 2 lebih dulu sebelum ceil.</li><li>Cat tidak dapat dibeli setengah kaleng.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jumlah kaleng = ceil((Luas * jumlah_lapis) / daya_sebar).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) hitung total luas yang dicat x lapis, (2) bagi dengan daya sebar 1 kaleng, (3) kenakan ceil.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Dinding 45 m^2 dicat 2 lapis (total 90 m^2). Daya sebar 1 kaleng = 20 m^2. Kaleng = ceil(90/20) = ceil(4,5) = 5 kaleng.<br><strong>Latihan:</strong> Berapa sisa daya sebar cat dari kaleng ke-5? <strong>Kunci:</strong> 100 - 90 = 10 m^2 (setengah kaleng).</p>
  <h4>Batas Cakupan</h4><p>Belum memasukkan faktor kehilangan akibat penyerapan permukaan kasar.</p>
  <h4>Keterkaitan</h4><p>Aplikasi praktis ceil pada perencanaan bahan bangunan. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 2.3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan per lapis dulu (ceil(45/20)=3 x 2 lapis = 6 kaleng) padahal kedua lapis memakai kaleng yang sama (cukup 5 kaleng).</p>
  </details>
  <details>
  <summary><h3>B. Menghitung kebutuhan ubin atau keramik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jumlah dus keramik yang harus dibeli termasuk tambahan cadangan potongan (waste factor).</p>
  <h4>Poin bahasan</h4><ul><li>Tambahkan persentase cadangan (misal 10%) sebelum membagi isi per dus.</li><li>Total dus = ceil((Luas * (1 + cadangan)) / luas_per_dus).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Dus = ceil((L * (1 + p)) / u) dengan p rasio cadangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) hitung luas + cadangan p%, (2) bagi dengan luas 1 dus, (3) bulatkan ke atas dengan ceil.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Ruang 32 m^2, cadangan 10% -&gt; 35,2 m^2. Tiap dus menutup 1,5 m^2 -&gt; ceil(35,2/1,5) = ceil(23,47) = 24 dus.<br><strong>Latihan:</strong> Jika tanpa cadangan 10%, berapa dus yang dibeli? <strong>Kunci:</strong> ceil(32/1,5) = 22 dus.</p>
  <h4>Batas Cakupan</h4><p>Menggunakan pendekatan luas tanpa tata letak pola diagonal.</p>
  <h4>Keterkaitan</h4><p>Penerapan ceil dengan faktor keamanan. <strong>Sumber:</strong> Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <em>Concrete Mathematics</em> (2nd ed., Bab 3). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Menghitung ceil dulu baru menambahkan 10% sehingga kembali muncul angka desimal dus.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung gulungan kabel atau kain</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan minimum gulungan bahan apabila setiap gulungan harus menutupi beberapa kebutuhan utuh.</p>
  <h4>Poin bahasan</h4><ul><li>Perbedaan antara kasus boleh sambung vs tidak boleh sambung.</li><li>Penggunaan floor untuk potongan per gulungan, lalu ceil untuk jumlah gulungan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Bila potongan tak boleh disambung: gulungan = ceil(total_potongan / floor(L_gulung / L_potong)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) hitung berapa potongan muat di 1 gulungan memakai floor, (2) bagi total kebutuhan potongan dengan angka itu lalu kenakan ceil.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Butuh 25 potong kabel masing-masing 12 m (tak boleh disambung), tersedia gulungan 50 m. Satu gulungan memberi floor(50/12)=4 potong. Maka butuh ceil(25/4) = 7 gulungan.<br><strong>Latihan:</strong> Jika kabel boleh disambung tanpa rugi, cukup berapa gulungan? <strong>Kunci:</strong> Total butuh 300 m -&gt; ceil(300/50) = 6 gulungan.</p>
  <h4>Batas Cakupan</h4><p>Contoh penggabungan elegan antara floor dan ceil dalam satu soal.</p>
  <h4>Keterkaitan</h4><p>Menguji kombinasi Bab 7C dan 8A. <strong>Sumber:</strong> Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <em>Concrete Mathematics</em> (2nd ed., Bab 3). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Langsung membagi 300/50 = 6 gulungan padahal kabel tidak boleh disambung.</p>
  </details>
  <details>
  <summary><h3>D. Memeriksa anggaran pembelian bahan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung biaya total bahan setelah pembulatan ceil dan memastikannya tidak melampaui anggaran.</p>
  <h4>Poin bahasan</h4><ul><li>Anggaran terpakai = jumlah_kemasan_ceil * harga_satuan.</li><li>Sisa anggaran = Anggaran - Anggaran terpakai.</li><li>Keputusan membeli atau mengurangi spesifikasi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kelayakan anggaran: P * ceil(kebutuhan / isi) &lt;= Anggaran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) hitung kemasan ceil, (2) kalikan harga per kemasan, (3) bandingkan dengan anggaran.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> 5 kaleng cat x Rp130.000 = Rp650.000. Jika anggaran Rp700.000, masih tersisa Rp50.000.<br><strong>Latihan:</strong> Jika anggaran Rp600.000, berapa kekurangan dana untuk 5 kaleng cat? <strong>Kunci:</strong> Rp50.000.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan biaya pengiriman.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis bahan Bab 15A-15C dengan cek finansial. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 2.3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Menghitung biaya menggunakan 4,5 kaleng x Rp130.000 = Rp585.000 sehingga terlihat seolah cukup di anggaran Rp600.000.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat daftar belanja bahan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel pesanan bahan akhir yang siap diberikan ke bagian pengadaan.</p>
  <h4>Poin bahasan</h4><ul><li>Kolom: Nama Bahan, Kebutuhan Eksak, Isi/Kemasan, Jumlah Beli (ceil), Estimasi Biaya.</li><li>Catatan sisa bahan berlebih untuk cadangan pemeliharaan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Setiap baris daftar belanja hanya boleh memuat bilangan bulat positif di kolom Jumlah Beli.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) isi semua baris bahan, (2) jumlahkan kolom Estimasi Biaya.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Cat: 90 m^2 | 20 m^2/klg | 5 kaleng | Rp650.000. Keramik: 35,2 m^2 | 1,5 m^2/dus | 24 dus | Rp2.880.000.<br><strong>Latihan:</strong> Hitung total estimasi biaya dua item tersebut! <strong>Kunci:</strong> Rp650.000 + Rp2.880.000 = Rp3.530.000.</p>
  <h4>Batas Cakupan</h4><p>Hanya sebagai lembar kerja estimasi kuantitas.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 15 sebelum masuk penomoran halaman/kursi Bab 16. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 2.3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Mencantumkan angka desimal pada kolom Jumlah Beli.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Lantai dan atap pada penomoran</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan lantai dan atap untuk memetakan nomor urut item ke nomor halaman, baris, kolom, dan blok secara tepat.</p>
  <details>
  <summary><h3>A. Nomor halaman dari nomor urut item</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan di halaman keberapa item ke-i berada apabila setiap halaman memuat k item (penomoran mulai 1).</p>
  <h4>Poin bahasan</h4><ul><li>Rumus 1-based: halaman(i) = ceil(i / k).</li><li>Rentang item pada halaman p: dari (p-1)k + 1 sampai p*k.</li><li>Verifikasi pada item pertama dan terakhir tiap halaman.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk indeks mulai 1: p = ceil(i / k) dan posisi dalam halaman = ((i - 1) mod k) + 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) bagi nomor urut i dengan k, (2) kenakan ceil untuk mendapat nomor halaman.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Tiap halaman memuat 10 item. Item ke-20 ada di ceil(20/10)=2 (posisi ke-10). Item ke-21 ada di ceil(21/10)=3 (posisi ke-1).<br><strong>Latihan:</strong> Item ke-57 dengan k=8 berada di halaman berapa dan posisi keberapa? <strong>Kunci:</strong> ceil(57/8) = halaman 8, posisi ((56 mod 8) + 1) = posisi 1.</p>
  <h4>Batas Cakupan</h4><p>Penomoran dimulai dari 1 (konvensi manusia).</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung Bab 6D dan 8. <strong>Sumber:</strong> Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022), <em>Introduction to Algorithms</em> (4th ed., Bab 3). MIT Press.</p>
  <h4>Kesalahan umum</h4><p>Memakai floor(i/k) + 1 sehingga item kelipatan k (misal item ke-20) salah masuk ke halaman 3.</p>
  </details>
  <details>
  <summary><h3>B. Penomoran berbasis nol (0-based)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan indeks 0-based i ke nomor blok dan offset menggunakan floor(i/k) dan i mod k.</p>
  <h4>Poin bahasan</h4><ul><li>Nomor blok = floor(i / k) (mulai dari 0).</li><li>Offset di dalam blok = i mod k (0 sampai k-1).</li><li>Kesederhanaan rumus dibanding penomoran 1-based.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk indeks 0-based: blok = floor(i/k), offset = i mod k.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) pastikan penomoran mulai 0, (2) hitung floor(i/k) dan sisanya.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Dengan k=8: indeks 0..7 masuk blok 0, indeks 8..15 masuk blok 1. Indeks 19 -&gt; blok floor(19/8)=2, offset 19 mod 8 = 3.<br><strong>Latihan:</strong> Cari blok dan offset indeks 40 dengan k=12! <strong>Kunci:</strong> blok floor(40/12)=3, offset 4.</p>
  <h4>Batas Cakupan</h4><p>Hanya pemetaan satu dimensi ke dua dimensi sederhana.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa sistem komputer lebih memilih indeks mulai 0. <strong>Sumber:</strong> Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022), <em>Introduction to Algorithms</em> (4th ed., Bab 3). MIT Press.</p>
  <h4>Kesalahan umum</h4><p>Mencampur indeks 0-based dengan rumus ceil dari 1-based.</p>
  </details>
  <details>
  <summary><h3>C. Baris dan kolom kursi bioskop atau ujian</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan nomor baris dan nomor kursi untuk peserta bernomor urut i pada ruang berisi k kursi per baris.</p>
  <h4>Poin bahasan</h4><ul><li>Baris (mulai 1) = ceil(i / k).</li><li>Kolom (mulai 1) = ((i - 1) mod k) + 1.</li><li>Pengecekan balik: i = (baris - 1) * k + kolom.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>i = (r - 1) * k + c dengan 1 &lt;= c &lt;= k.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) hitung baris r = ceil(i/k), (2) hitung kolom c, (3) verifikasi balik ke i.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Ruang berisi 6 kursi per baris. Nomor 18: baris ceil(18/6)=3, kolom ((17 mod 6)+1)=6. Cek balik: (2)*6 + 6 = 18.<br><strong>Latihan:</strong> Peserta nomor 31 berada di baris dan kolom berapa bila k=6? <strong>Kunci:</strong> baris 6, kolom 1.</p>
  <h4>Batas Cakupan</h4><p>Asumsi setiap baris memiliki jumlah kursi seragam k.</p>
  <h4>Keterkaitan</h4><p>Variasi praktis pemetaan halaman Bab 16A. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 2.3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Menjawab kolom 0 untuk kelipatan 6 akibat lupa mengganti sisa 0 menjadi k.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung jumlah halaman pada pagination</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan nomor halaman terakhir dan rentang item halaman terakhir pada tampilan daftar.</p>
  <h4>Poin bahasan</h4><ul><li>Total halaman P = ceil(N / k).</li><li>Jumlah item pada halaman terakhir = ((N - 1) mod k) + 1.</li><li>Rentang item halaman p: [(p-1)k + 1, min(pk, N)].</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rentang halaman p adalah (p-1)k + 1 hingga min(p*k, N).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) hitung P = ceil(N/k), (2) hitung awal dan akhir untuk halaman terakhir.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Daftar 53 produk ditampilkan 10/halaman: P = ceil(53/10) = 6 halaman. Halaman 6 berisi item 51..53 (3 item).<br><strong>Latihan:</strong> Berapa rentang item pada halaman 4 jika N=53, k=10? <strong>Kunci:</strong> Item 31 sampai 40.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pagination berbasis kursor.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ceil dengan tampilan data digital. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 2.3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Menulis rentang halaman terakhir 51..60 padahal item ke-54 sampai 60 tidak ada.</p>
  </details>
  <details>
  <summary><h3>E. Latihan konversi posisi timbal-balik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi nomor urut -&gt; (baris, kolom) dan sebaliknya secara cepat tanpa selisih satu.</p>
  <h4>Poin bahasan</h4><ul><li>Arah maju memakai ceil dan mod.</li><li>Arah balik memakai (r-1)*k + c.</li><li>Uji pada item pertama, tengah, dan terakhir.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Dua arah transformasi wajib selalu konsisten satu sama lain.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) hitung (r, c) dari i, (2) masukkan kembali ke (r-1)*k + c dan pastikan kembali ke i.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> k=15, i=45 -&gt; r=3, c=15. Cek balik: 2*15 + 15 = 45.<br><strong>Latihan:</strong> Jika k=15, i=46, tentukan (r, c) dan cek balik! <strong>Kunci:</strong> r=4, c=1; cek balik 3*15+1 = 46.</p>
  <h4>Batas Cakupan</h4><p>Menutup bab penomoran sebelum latihan gabungan Bab 17.</p>
  <h4>Keterkaitan</h4><p>Memastikan nol off-by-one error dalam pemetaan indeks. <strong>Sumber:</strong> Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <em>Concrete Mathematics</em> (2nd ed., Bab 3). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Tidak melakukan uji balik sehingga kesalahan satu kolom terlewat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Gabungan lantai dan atap</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan pembuktian identitas, pertidaksamaan, pembagian bulat, selisih satu, dan penomoran dalam satu rangkaian latihan terpadu.</p>
  <details>
  <summary><h3>A. Ekspresi gabungan floor dan ceil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyederhanakan dan menghitung ekspresi campuran yang memuat floor, ceil, nilai negatif, dan akar.</p>
  <h4>Poin bahasan</h4><ul><li>Urutan evaluasi dari kurung terdalam.</li><li>Pemanfaatan sifat geser, refleksi, dan idempoten.</li><li>Verifikasi akhir tiap langkah antara.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Terapkan sifat Bab 3A, 2D, dan 3D untuk mempermudah sebelum menghitung.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) sederhanakan lapis terdalam, (2) keluarkan bilangan bulat, (3) hitung nilai akhir.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Hitung ceil(floor(2,9) + 0,1) - floor(-1,2). Bagian 1: ceil(2+0,1)=3. Bagian 2: floor(-1,2)=-2. Hasil: 3 - (-2) = 5.<br><strong>Latihan:</strong> Hitung floor(ceil(3,2)/2) + ceil(floor(3,8)/2)! <strong>Kunci:</strong> floor(4/2) + ceil(3/2) = 2 + 2 = 4.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada evaluasi angka eksak.</p>
  <h4>Keterkaitan</h4><p>Menguji integrasi Bab 1-4. <strong>Sumber:</strong> Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <em>Concrete Mathematics</em> (2nd ed., Bab 3). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Salah tanda saat mengurangi bilangan negatif (- (-2)).</p>
  </details>
  <details>
  <summary><h3>B. Soal pertidaksamaan campuran</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan banyak bilangan bulat yang memenuhi pertidaksamaan dengan batas bawah ceil dan batas atas floor.</p>
  <h4>Poin bahasan</h4><ul><li>Ubah batas bawah dan atas menjadi bilangan bulat inklusif.</li><li>Gunakan rumus b_bulat - a_bulat + 1.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Banyak n in Z dengan a &lt;= n &lt;= b adalah floor(b) - ceil(a) + 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) hitung ceil(a), (2) hitung floor(b), (3) kurangkan dan tambah 1.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Banyak n bulat pada sqrt(10) &lt;= n &lt;= sqrt(80): ceil(3,16)=4, floor(8,94)=8. Banyaknya = 8 - 4 + 1 = 5 (4,5,6,7,8).<br><strong>Latihan:</strong> Berapa bilangan bulat antara -2,5 dan 4,2 (inklusif)? <strong>Kunci:</strong> floor(4,2) - ceil(-2,5) + 1 = 4 - (-2) + 1 = 7.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada selang tunggal.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 1, 2, dan 6A. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 2.3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa ceil(-2,5) adalah -2 bukan -3.</p>
  </details>
  <details>
  <summary><h3>C. Kombinasi pembagian seimbang dan pengemasan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan masalah bertingkat yang memakai ceil untuk banyak wadah lalu distribusi seimbang ke tiap wadah.</p>
  <h4>Poin bahasan</h4><ul><li>Langkah 1: tentukan w = ceil(n/k).</li><li>Langkah 2: bagi rata n objek ke w wadah memakai floor(n/w) dan ceil(n/w).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika n objek dibagi ke w = ceil(n/k) wadah secara merata, setiap wadah berisi floor(n/w) atau ceil(n/w).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) hitung w, (2) hitung q = floor(n/w) dan r = n mod w, (3) tulis jumlah wadah berisi q+1 dan q.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> 100 peserta memakai bus isi 40: butuh w = ceil(100/40) = 3 bus. Jika dibagi merata: q=33, r=1 -&gt; 1 bus berisi 34 orang dan 2 bus berisi 33 orang.<br><strong>Latihan:</strong> Jika 130 orang memakai bus isi 45, berapa bus dan bagaimana pembagian meratanya? <strong>Kunci:</strong> w=ceil(130/45)=3 bus; 130 = 3*43 + 1 -&gt; 1 bus isi 44 dan 2 bus isi 43.</p>
  <h4>Batas Cakupan</h4><p>Menyiapkan strategi utama kajian kasus bus Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 5B dan 5C secara sangat praktis. <strong>Sumber:</strong> Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <em>Concrete Mathematics</em> (2nd ed., Bab 3). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Mengisi dua bus penuh (40, 40) dan membiarkan bus ketiga terlalu kosong (20) padahal soal meminta distribusi seimbang.</p>
  </details>
  <details>
  <summary><h3>D. Audit kasus selisih satu</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa dan memperbaiki tiga contoh perhitungan yang meleset 1 unit akibat batas inklusif atau pembulatan salah.</p>
  <h4>Poin bahasan</h4><ul><li>Cek kembali tiap batas selang, banyak tiang, dan nomor halaman.</li><li>Buktikan koreksi dengan contoh uji kecil.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Setiap klaim hitung diskrit harus tahan uji substitusi kasus dasar n=1 dan n=2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) cari penyebab off-by-one, (2) koreksi rumus, (3) verifikasi ulang.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Salah: “Dari 10 ke 20 ada 10 bilangan bulat.” Koreksi: inklusif ada 11 bilangan (20-10+1).<br><strong>Latihan:</strong> Audit: “Item ke-30 di halaman isi 10 ada di halaman floor(30/10)+1 = 4.” <strong>Kunci:</strong> Salah; gunakan ceil(30/10) = 3.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pemecahan masalah cepat.</p>
  <h4>Keterkaitan</h4><p>Menyatukan Bab 6, 11, dan 16. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 2.3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengganti angka hasil tanpa membetulkan rumus penyebab kesalahannya.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan rumus kunci lantai dan atap</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun satu lembar contekan resmi berisi definisi, refleksi, konversi integer, dan rumus selang.</p>
  <h4>Poin bahasan</h4><ul><li>floor(x) dan ceil(x) beserta intervalnya.</li><li>Refleksi: floor(-x) = -ceil(x).</li><li>Konversi: ceil(a/b) = floor((a+b-1)/b).</li><li>Selang bulat: floor(b) - ceil(a) + 1.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Simbol standar: floor(x), ceil(x), {x} = x - floor(x).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) tulis keempat kelompok rumus inti, (2) sertakan satu contoh angka tiap rumus.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Contoh singkat: floor(-2,1)=-3, ceil(10/3)=floor(12/3)=4, kelipatan 5 di [1,20]=floor(20/5)=4.<br><strong>Latihan:</strong> Tambahkan satu contoh pengemasan bertahap ke lembar ringkasan Anda! <strong>Kunci:</strong> Misal 200 kaleng -&gt; dus isi 6 -&gt; palet isi 10 = ceil(ceil(200/6)/10) = 4 palet.</p>
  <h4>Batas Cakupan</h4><p>Berlaku sebagai rujukan cepat untuk studi kasus akhir Bab 18.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh Bab 1-17. <strong>Sumber:</strong> Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <em>Concrete Mathematics</em> (2nd ed., Bab 3). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyertakan syarat domain (misal b &gt; 0 bulat) pada rumus konversi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus pembagian rombongan bus</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menyelesaikan kajian kasus menyeluruh perencanaan armada bus wisata bagi rombongan peserta: jumlah minimum bus, kombinasi bus besar/kecil, pembagian merata, penomoran kursi, serta evaluasi biaya.</p>
  <details>
  <summary><h3>A. Membaca data rombongan dan kapasitas bus</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menginventarisasi jumlah peserta, pendamping, ukuran bus tersedia, dan biaya sewa masing-masing armada.</p>
  <h4>Poin bahasan</h4><ul><li>Data: 185 siswa + 14 guru = 199 peserta total.</li><li>Opsi Bus Besar: kapasitas 48 kursi, sewa Rp4.000.000/bus.</li><li>Opsi Bus Sedang: kapasitas 30 kursi, sewa Rp2.700.000/bus.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Total penumpang N = 185 + 14 = 199 orang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) jumlahkan seluruh penumpang (siswa + guru + pendamping wajib), (2) catat kapasitas dan harga sewa per bus.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Total peserta N = 199 orang (pastikan tidak ada yang tertinggal seperti guru pendamping).<br><strong>Latihan:</strong> Bila ada 1 pemandu wisata tambahan per bus (yang bukan bagian 199), berapa sisa kursi efektif tiap Bus Besar dan Bus Sedang? <strong>Kunci:</strong> Bus Besar efektif 47 kursi; Bus Sedang efektif 29 kursi.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung biaya tol atau bahan bakar terpisah (all-in sewa).</p>
  <h4>Keterkaitan</h4><p>Membuka kajian kasus penutup yang menyatukan seluruh buku. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 2.3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Lupa menjumlahkan 14 guru ke dalam rombongan sehingga menghitung hanya 185 siswa.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung armada homogen (semua besar vs semua sedang)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan fungsi atap untuk menghitung jumlah bus dan total biaya jika hanya menyewa satu tipe bus.</p>
  <h4>Poin bahasan</h4><ul><li>Semua Bus Besar (48 kursi): ceil(199/48) = 5 bus -&gt; Rp20.000.000.</li><li>Semua Bus Sedang (30 kursi): ceil(199/30) = 7 bus -&gt; Rp18.900.000.</li><li>Perbandingan sisa kursi kosong kedua opsi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jumlah bus = ceil(199 / K), Sisa kursi = K * ceil(199 / K) - 199.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) hitung ceil untuk Bus Besar dan Bus Sedang, (2) hitung total sewa, (3) hitung sisa kursi kosong.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Bus Besar: ceil(199/48)=5 (kapasitas 240, kosong 41, Rp20.000.000). Bus Sedang: ceil(199/30)=7 (kapasitas 210, kosong 11, Rp18.900.000).<br><strong>Latihan:</strong> Jika tiap bus wajib menyisakan 1 kursi untuk pemandu tambahan (kapasitas efektif 47 dan 29), apakah jumlah bus berubah? <strong>Kunci:</strong> Besar: ceil(199/47)=5 (tetap 5); Sedang: ceil(199/29)=7 (tetap 7).</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau dua opsi homogen sebelum opsi campuran Bab 18C.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 8A dan 14B pada kasus transportasi nyata. <strong>Sumber:</strong> Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <em>Concrete Mathematics</em> (2nd ed., Bab 3). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Memilih Bus Besar karena harga per kursinya lebih murah (Rp83.333 vs Rp90.000) padahal total sewanya lebih mahal Rp1.100.000.</p>
  </details>
  <details>
  <summary><h3>C. Membandingkan kombinasi bus campuran</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi opsi kombinasi Bus Besar dan Bus Sedang untuk menekan biaya sekaligus mengurangi kursi kosong.</p>
  <h4>Poin bahasan</h4><ul><li>Uji kombinasi b Bus Besar + s Bus Sedang dengan 48b + 30s &gt;= 199.</li><li>Untuk b=1..4, hitung s = ceil((199 - 48b)/30).</li><li>Pilih kombinasi biaya terendah.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>s(b) = max(0, ceil((199 - 48b) / 30)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) masukkan b=4, 3, 2, 1; (2) hitung s memakai ceil; (3) hitung biaya = 4jt*b + 2,7jt*s.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong><br>b=4 (192 kursi), sisa 7 -&gt; s=ceil(7/30)=1 -&gt; Rp16jt + Rp2,7jt = Rp18,7jt.<br>b=3 (144 kursi), sisa 55 -&gt; s=ceil(55/30)=2 -&gt; Rp12jt + Rp5,4jt = Rp17,4jt (TERMURAH, kapasitas 204, kosong 5!).<br>b=2 (96 kursi), sisa 103 -&gt; s=ceil(103/30)=4 -&gt; Rp8jt + Rp10,8jt = Rp18,8jt.<br><strong>Latihan:</strong> Cek b=1! <strong>Kunci:</strong> 199-48=151 -&gt; s=ceil(151/30)=6 -&gt; Rp4jt + Rp16,2jt = Rp20,2jt.</p>
  <h4>Batas Cakupan</h4><p>Hanya menggunakan dua tipe bus standar.</p>
  <h4>Keterkaitan</h4><p>Puncak penerapan fungsi atap untuk optimasi anggaran diskrit. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 2.3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Berhenti di opsi homogen Rp18,9 juta tanpa memeriksa kombinasi campuran Rp17,4 juta yang menghemat Rp1,5 juta.</p>
  </details>
  <details>
  <summary><h3>D. Pembagian merata dan penomoran peserta</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membagi 199 peserta secara proporsional ke 3 Bus Besar dan 2 Bus Sedang terpilih serta menyusun penomoran daftar.</p>
  <h4>Poin bahasan</h4><ul><li>Alokasi: 3 Bus Besar berisi 47 orang (sisa 1 kursi masing-masing) dan 2 Bus Sedang berisi 29 orang (sisa 1 kursi masing-masing).</li><li>Cek total: 3*47 + 2*29 = 141 + 58 = 199 orang!</li><li>Penomoran rentang peserta per bus menggunakan aturan selang inklusif.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rentang Bus 1..5 disusun tanpa celah dan tanpa tumpang tindih: jumlah panjang seluruh selang = 199.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) bagi kursi kosong (5 kursi) secara merata 1 per bus, (2) tetapkan kapasitas isi tiap bus, (3) tulis rentang nomor peserta 1..199.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong><br>Bus Besar 1: no 1-47 (47 org)<br>Bus Besar 2: no 48-94 (47 org)<br>Bus Besar 3: no 95-141 (47 org)<br>Bus Sedang 4: no 142-170 (29 org)<br>Bus Sedang 5: no 171-199 (29 org).<br><strong>Latihan:</strong> Peserta nomor 150 naik bus mana dan duduk di urutan keberapa? <strong>Kunci:</strong> Bus Sedang 4, urutan ke-(150-142+1) = 9.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penempatan guru spesifik atau keluarga.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 5B, 6A, dan 16A dalam satu rencana operasional nyata. <strong>Sumber:</strong> Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022), <em>Introduction to Algorithms</em> (4th ed., Bab 3). MIT Press.</p>
  <h4>Kesalahan umum</h4><p>Salah menghitung panjang rentang 142-170 sebagai 28 orang (lupa +1) sehingga total daftar kurang 1 orang.</p>
  </details>
  <details>
  <summary><h3>E. Menyimpulkan laporan akhir dan penutup buku</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun ringkasan keputusan akhir armada beserta verifikasi anggaran, kapasitas, dan keterkaitan lanjutan.</p>
  <h4>Poin bahasan</h4><ul><li>Keputusan final: 3 Bus Besar + 2 Bus Sedang (Rp17.400.000).</li><li>Verifikasi 5 syarat: semua 199 orang muat, tidak ada selisih satu penomoran, sisa kursi 5 terbagi rata, hemat Rp1,5 juta dari opsi homogen termurah, dan setiap bus siap memuat pemandu di 1 kursi tersisa.</li><li>Penutup cakupan Buku 33.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Penghematan = Rp18.900.000 - Rp17.400.000 = Rp1.500.000 (7,9%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penutupan: (1) verifikasi ulang jumlah peserta dan kapasitas total, (2) sajikan ringkasan eksekutif 3 baris, (3) tutup cakupan buku.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Rekomendasi akhir: sewa 3 Bus Besar + 2 Bus Sedang (total 204 kursi, biaya Rp17.400.000, sisa 1 kursi per bus). Seluruh 199 peserta terakomodasi rapi.<br><strong>Latihan:</strong> Bila jumlah peserta mendadak naik 5 orang menjadi 204, apakah anggaran berubah? <strong>Kunci:</strong> Tidak berubah (204 tepat sama dengan kapasitas penuh), namun pemandu tambahan tidak lagi mendapat kursi cadangan.</p>
  <h4>Batas Cakupan</h4><p>Menandai akhir cakupan Buku 33; penerapan lanjutan floor/ceil pada teori bilangan (rumus Legendre) berada di cabang Teori Bilangan.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian 18 bab Buku 33 secara utuh dan terverifikasi. <strong>Sumber:</strong> Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <em>Concrete Mathematics</em> (2nd ed., Bab 3). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan rekomendasi akhir tanpa memverifikasi kembali jumlah total peserta pada pembagian rentang bus.</p>
  </details>
</details>

<h2>Daftar Pustaka dan Rujukan Utama</h2>
<ul>
  <li>Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <em>Concrete Mathematics</em> (2nd ed., Bab 3). Addison-Wesley. ISBN 978-0-201-55802-9.</li>
  <li>Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 2.3). McGraw-Hill Education. ISBN 978-1-259-67651-2.</li>
  <li>Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022), <em>Introduction to Algorithms</em> (4th ed., Bab 3). MIT Press. ISBN 978-0-262-04630-5.</li>
</ul>
