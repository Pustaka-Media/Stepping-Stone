<h1>Lingkaran pada Bidang Koordinat</h1>

<h2>Daftar Bab Buku 12</h2>

<p><strong>Batas Cakupan:</strong> Buku "Lingkaran pada Bidang Koordinat" membahas secara menyeluruh geometri analitik lingkaran pada bidang Cartesius R²: persamaan pusat titik asal dan pusat sembarang, bentuk umum serta konversi ke bentuk baku dan parametrik, kedudukan titik, garis singgung di satu titik, garis singgung bergradien tertentu, garis singgung dari titik luar, kuasa titik, garis kuasa dan titik kuasa, kedudukan dua lingkaran beserta garis singgung persekutuan, titik potong garis dan lingkaran, titik potong dua lingkaran, berkas lingkaran, lingkaran melalui tiga titik, lingkaran dalam segitiga di koordinat, serta pemodelan terapan pada radar dan jangkauan sinyal seluler. Materi prasyarat koordinat titik dan jarak dari Buku 10 ("Titik dan Garis pada Bidang Koordinat"), persamaan garis lurus dari Buku 11 ("Persamaan Garis Lurus"), serta pembahasan irisan kerucut non-lingkaran pada Buku 13 ("Irisan Kerucut") tidak diulang di sini.</p>

<details>
<summary><h2>Bab 1: Persamaan lingkaran pusat titik asal</h2></summary>

<p><strong>Catatan:</strong> Bab ini membangun persamaan lingkaran berpusat di O(0,0) langsung dari definisi jarak Euklides, mengeksplorasi sifat simetri empat kuadran, serta menafsirkan jari-jari dan pemodelan lintasan melingkar.</p>

  <details>
  <summary><h3>A. Definisi sebagai tempat kedudukan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan lingkaran sebagai himpunan titik berjarak konstan terhadap satu pusat tetap O(0,0) dan menguji keanggotaan suatu titik pada kurva tersebut.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep tempat kedudukan (locus) pada bidang Cartesius dua dimensi</li>
    <li>Peran titik pusat O(0,0) sebagai acuan tetap dan jari-jari r lebih dari 0 sebagai jarak konstan</li>
    <li>Pembedaan antara keliling lingkaran (kurva satu dimensi) dan cakram lingkaran (daerah dua dimensi)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lingkaran berpusat di O(0,0) dengan jari-jari r lebih dari 0 didefinisikan secara formal sebagai himpunan L = {(x, y) ∈ R² | d((x, y), (0, 0)) = r}. Titik pusat O(0,0) bukan merupakan anggota himpunan L.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Syarat domain: jari-jari r harus bernilai real positif (r lebih dari 0); bila r = 0 hanya diperoleh satu titik tunggal {(0,0)}.</li>
    <li>Gunakan notasi himpunan {(x,y) | jarak ke O = r} untuk membedakan kurva keliling dari daerah dalam (cakram).</li>
    <li>Uji keanggotaan titik P(x0, y0) dengan membandingkan jaraknya ke O(0,0) terhadap nilai r.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Misalkan pusat lingkaran di O(0,0) dan jari-jari r = 5. Untuk menguji apakah titik A(-3, 4) dan B(2, 4) termasuk dalam tempat kedudukan tersebut, hitung jarak masing-masing ke O(0,0). Jarak OA = √((-3)² + 4²) = √(9 + 16) = √25 = 5 = r, sehingga A terletak pada lingkaran. Jarak OB = √(2² + 4²) = √20 ≈ 4,47 ≠ 5, sehingga B bukan anggota tempat kedudukan lingkaran. Latihan: tentukan nilai k agar titik C(k, -2√6) berjarak 5 satuan dari O(0,0); jawabannya k² + 24 = 25 menghasilkan k = 1 atau k = -1.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan dibatasi pada definisi geometris dan himpunan titik berpusat di titik asal O(0,0); pergeseran pusat ke (a,b) dibahas pada Bab 2.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan rumus jarak Euklides dari Buku 10 sebagai fondasi menurunkan persamaan aljabar kurva. Sumber: Lehmann, C. H. (1942), Analytic Geometry, Bab IV hlm. 99–101.</p>

  <h4>Kesalahan umum</h4>
  <p>Sering kali siswa menganggap titik pusat O(0,0) ikut menjadi bagian dari himpunan titik lingkaran, padahal jarak pusat ke dirinya sendiri adalah 0 ≠ r.</p>

  </details>

  <details>
  <summary><h3>B. Jarak titik ke pusat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan persamaan aljabar lingkaran pusat asal melalui pengkuadratan rumus jarak Euklides dan membuktikan kesetaraan kedua bentuk.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penerapan teorema Pythagoras pada segitiga siku-siku yang dibentuk proyeksi titik P(x,y) ke sumbu X</li>
    <li>Penghilangan tanda akar kuadrat melalui pengkuadratan kedua ruas secara ekuivalen</li>
    <li>Verifikasi bahwa tidak ada solusi palsu (extraneous root) saat r lebih dari 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sembarang titik P(x,y) di bidang Cartesius, jarak Euklides ke pusat asal O(0,0) dinyatakan oleh d(P, O) = √((x - 0)² + (y - 0)²) = √(x² + y²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Mulai dari persamaan jarak √(x² + y²) = r dengan syarat r lebih dari 0.</li>
    <li>Kuadratkan kedua ruas untuk memperoleh x² + y² = r².</li>
    <li>Karena √(x² + y²) ≥ 0 dan r lebih dari 0, implikasi berlaku dua arah (ekuivalen): titik memenuhi persamaan kuadrat jika dan hanya jika jaraknya tepat r.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Diketahui sebuah titik bergerak P(x,y) selalu menjaga jarak 7 satuan dari titik pangkal O(0,0). Dari definisi jarak, √((x - 0)² + (y - 0)²) = 7. Pengkuadratan kedua ruas memberikan x² + y² = 49. Verifikasi balik pada titik (0, -7): √(0² + (-7)²) = √49 = 7, terpenuhi. Latihan: turunkan persamaan tempat kedudukan titik yang jaraknya ke O(0,0) adalah 2√3 satuan; diperoleh x² + y² = (2√3)² = 12.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus hanya pada penurunan persamaan dari pusat (0,0); belum membahas penguraian bentuk umum Ax + By + C.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani jarak dua titik pada Buku 10 dengan bentuk aljabar baku lingkaran pada subbab C. Sumber: Kindle, J. H. (1950), Schaum's Outline of Plane and Solid Analytic Geometry, Bab 4 hlm. 35.</p>

  <h4>Kesalahan umum</h4>
  <p>Keliru menuliskan ruas kanan tetap r alih-alih r² setelah menghilangkan tanda akar kuadrat, misalnya menulis x² + y² = 7 untuk jari-jari 7.</p>

  </details>

  <details>
  <summary><h3>C. Bentuk x kuadrat tambah y kuadrat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis sifat simetri persamaan x² + y² = r² terhadap sumbu X, sumbu Y, garis y = x, serta titik asal O(0,0).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji simetri aljabar dengan mengganti x menjadi -x dan y menjadi -y</li>
    <li>Penentuan titik potong lingkaran dengan sumbu X dan sumbu Y</li>
    <li>Pemanfaatan simetri delapan bagian (oktan) untuk membangkitkan pasangan titik bulat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk baku x² + y² = r² adalah persamaan berderajat dua dalam x dan y tanpa suku campuran xy serta berkoefisien kuadratik identik bernilai 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Simetri sumbu X: mengganti y → -y menghasilkan x² + (-y)² = r² (persamaan tak berubah).</li>
    <li>Simetri sumbu Y: mengganti x → -x menghasilkan (-x)² + y² = r² (persamaan tak berubah).</li>
    <li>Titik potong sumbu X (set y = 0): (±r, 0); titik potong sumbu Y (set x = 0): (0, ±r).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan lingkaran x² + y² = 100. Titik potongnya dengan sumbu koordinat adalah (10,0), (-10,0), (0,10), dan (0,-10). Karena (6,8) memenuhi 6² + 8² = 36 + 64 = 100, sifat simetri oktan langsung menjamin bahwa (±6, ±8) dan (±8, ±6) semuanya terletak pada lingkaran yang sama—total 8 titik berkoordinat bulat tambahan selain 4 titik potong sumbu. Latihan: daftarkan seluruh titik berkoordinat bulat pada x² + y² = 25 (terdapat 12 titik).</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis simetri hanya berlaku bila pusat tepat di (0,0); lingkaran tergeser tidak simetris terhadap kedua sumbu koordinat secara bersamaan.</p>

  <h4>Keterkaitan</h4>
  <p>Sifat simetri ini mempercepat sketsa kurva dan menjadi dasar koordinat trigonometris (r cos θ, r sin θ) di Bab 4. Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), Precalculus: Mathematics for Calculus, Bab 1.8 hlm. 90–92.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa persamaan 2x² + 3y² = 12 juga lingkaran karena tidak memiliki suku xy; padahal koefisien x² dan y² berbeda (elips).</p>

  </details>

  <details>
  <summary><h3>D. Jari-jari dari persamaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan panjang jari-jari r, diameter d, dan keliling dari persamaan bentuk ax² + ay² = k dengan menormalisasi koefisien kuadratik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Normalisasi persamaan ax² + ay² = k menjadi x² + y² = k/a dengan syarat a ≠ 0 dan k/a lebih dari 0</li>
    <li>Ekstraksi akar kuadrat positif r = √(k/a) serta penyederhanaan bentuk radikal</li>
    <li>Identifikasi kasus tidak terdefinisi ketika k/a ≤ 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dari persamaan terstandardisasi x² + y² = k/a (a ≠ 0), nilai r² = k/a menyatakan kuadrat jari-jari, sedangkan jari-jari fisik selalu diambil akar prinsipal positif r = √(k/a).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Bagi kedua ruas persamaan ax² + ay² = k dengan a (pastikan a ≠ 0).</li>
    <li>Periksa tanda ruas kanan: jika k/a lebih dari 0 maka lingkaran nyata dengan r = √(k/a); jika k/a = 0 hanya berupa titik (0,0); jika k/a kurang dari 0 tidak ada tempat kedudukan real.</li>
    <li>Hitung diameter d = 2r dan batas domain variabel: -r ≤ x ≤ r serta -r ≤ y ≤ r.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Tentukan jari-jari dan batas nilai x serta y dari lingkaran 3x² + 3y² = 147. Pertama, bagi kedua ruas dengan 3 sehingga menjadi x² + y² = 49. Karena 49 lebih dari 0, diperoleh r = √49 = 7, diameter d = 14, serta domain -7 ≤ x ≤ 7 dan -7 ≤ y ≤ 7. Sebagai pembanding, persamaan 4x² + 4y² = 72 memberi x² + y² = 18 sehingga r = √18 = 3√2. Latihan: tentukan r untuk 5x² + 5y² - 80 = 0 (hasil: r = 4).</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada persamaan yang tidak memuat suku linear x maupun y; suku linear dipelajari mulai Bab 2 dan 3.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan kemampuan aljabar normalisasi koefisien sebelum menangani bentuk umum Ax² + Ay² + Bx + Cy + D = 0 pada Bab 3. Sumber: Purcell, E. J., Varberg, D., &amp; Rigdon, S. E. (2007), Calculus, Bab 0.4 hlm. 22–24.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membagi ruas kanan dengan koefisien a saat menyederhanakan ax² + ay² = k, sehingga keliru menyimpulkan r = √k.</p>

  </details>

  <details>
  <summary><h3>E. Contoh jari-jari tiga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan soal kontekstual lintasan dan daerah aman berjari-jari 3 satuan pada pusat O(0,0) serta menyusun pertidaksamaan batasnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penerjemahan deskripsi fisik ke model persamaan x² + y² = 9</li>
    <li>Menentukan koordinat absis atau ordinat yang belum diketahui pada lingkaran r = 3</li>
    <li>Menginterpretasikan nilai x² + y² kurang dari 9 sebagai daerah interior</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lingkaran berjari-jari 3 satuan di pusat asal memiliki persamaan x² + y² = 9, dengan cakram tertutup x² + y² ≤ 9 merepresentasikan seluruh titik berjarak paling jauh 3 satuan dari pusat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Substitusi r = 3 ke bentuk baku menghasilkan x² + y² = 9.</li>
    <li>Jika absis x0 diketahui (dengan |x0| ≤ 3), ordinat titik pada lingkaran adalah y = ±√(9 - x0²).</li>
    <li>Uji posisi titik uji (xp, yp): bandingkan xp² + yp² terhadap 9.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah penyiram air taman berputar di pusat O(0,0) dengan jangkauan tepat 3 meter. Persamaan batas siramannya adalah x² + y² = 9. Jika sebuah pot bunga diletakkan pada garis x = 2 meter tepat di batas siraman pada kuadran I, maka 2² + y² = 9 memberi y² = 5 sehingga y = √5 ≈ 2,236 m. Sementara pot lain di titik (-2, 2) memiliki (-2)² + 2² = 8 kurang dari 9, artinya berada di dalam area siraman (terbasahi). Latihan: tentukan koordinat titik pada lingkaran x² + y² = 9 yang absisnya sama dengan dua kali ordinatnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh ini berfokus pada satu pusat stasioner di (0,0) dan satu radius tunggal; konfigurasi multi-sumber dibahas pada Bab 17–18.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan konsep persamaan keliling dengan pertidaksamaan cakram yang diperdalam di Bab 5. Sumber: Fuller, G., &amp; Tarwater, D. (1992), Analytic Geometry, Bab 2.1 hlm. 53–55.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mengambil akar positif y = √(9 - x0²) saat soal tidak membatasi kuadran tertentu, padahal ada dua titik simetris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Persamaan lingkaran pusat sembarang</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperluas persamaan lingkaran dari titik asal ke pusat sembarang P(a,b) melalui pergeseran sumbu koordinat, konstruksi dari diameter, hingga kondisi menyinggung sumbu.</p>

  <details>
  <summary><h3>A. Rumus jarak ke pusat baru</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan persamaan lingkaran berpusat di P(a,b) dengan menggeser sumbu koordinat atau menerapkan rumus jarak antara dua titik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep translasi sumbu x' = x - a dan y' = y - b menuju pusat baru P(a,b)</li>
    <li>Penerapan jarak antara titik sembarang Q(x,y) dan pusat tetap P(a,b)</li>
    <li>Keabsahan rumus untuk semua nilai real a dan b di seluruh kuadran</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lingkaran berpusat di P(a,b) dengan jari-jari r lebih dari 0 adalah tempat kedudukan titik Q(x,y) yang memenuhi √((x - a)² + (y - b)²) = r.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tetapkan koordinat pusat P(a,b) dan jari-jari r lebih dari 0.</li>
    <li>Gunakan transformasi translasi x' = x - a dan y' = y - b sehingga (x')² + (y')² = r².</li>
    <li>Substitusikan kembali untuk mendapatkan (x - a)² + (y - b)² = r².</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Tentukan persamaan lingkaran yang berpusat di P(3, -4) dengan jari-jari r = 6. Jarak dari titik sembarang Q(x,y) ke P(3, -4) adalah √((x - 3)² + (y - (-4))²) = 6. Mengkuadratkan kedua ruas menghasilkan (x - 3)² + (y + 4)² = 36. Uji dengan titik (3, 2): (3 - 3)² + (2 + 4)² = 0 + 36 = 36, benar. Latihan: susun persamaan lingkaran berpusat di (-5, 1) dengan jari-jari √10.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada penurunan bentuk baku terfaktor dari informasi pusat dan jari-jari yang sudah diketahui.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas Bab 1 melalui prinsip translasi bidang pada sistem koordinat Cartesius. Sumber: Riddle, D. F. (1996), Analytic Geometry, Bab 4.1 hlm. 136–138.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah tanda saat menyubstitusikan koordinat pusat negatif, misalnya menulis (y - 4)² alih-alih (y + 4)² untuk b = -4.</p>

  </details>

  <details>
  <summary><h3>B. Bentuk kurung kuadrat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membaca koordinat pusat (a,b) dan jari-jari r secara langsung dari persamaan bentuk baku (x - a)² + (y - b)² = r².</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi tanda berlawanan antara suku di dalam kurung (x - a) dan nilai absis pusat a</li>
    <li>Penanganan kasus khusus ketika a = 0 atau b = 0 (pusat pada salah satu sumbu)</li>
    <li>Penentuan titik-titik ekstrem utara, selatan, timur, dan barat pada lingkaran</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk baku (standar) persamaan lingkaran adalah (x - a)² + (y - b)² = r², di mana (a,b) adalah pusat dan r = √(r²) lebih dari 0 adalah jari-jari.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Samakan bagian dalam kurung dengan nol: x - a = 0 → x = a dan y - b = 0 → y = b untuk memperoleh pusat (a,b).</li>
    <li>Ambil akar kuadrat positif dari konstanta ruas kanan untuk memperoleh r.</li>
    <li>Empat titik ekstrem lingkaran adalah (a ± r, b) dan (a, b ± r).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari persamaan (x + 7)² + (y - 2)² = 64, tuliskan ulang menjadi (x - (-7))² + (y - 2)² = 8². Jadi pusatnya adalah P(-7, 2) dan jari-jarinya r = 8. Empat titik ekstremnya adalah (1, 2), (-15, 2), (-7, 10), dan (-7, -6). Nilai x terbentang pada [-15, 1] dan y pada [-6, 10]. Latihan: baca pusat, jari-jari, dan rentang nilai x serta y dari x² + (y + 5)² = 20.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk persamaan yang sudah berbentuk penjumlahan dua kuadrat sempurna; teknik melengkapkan kuadrat dibahas di Bab 4.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bentuk acuan utama saat mempelajari rumus bagi adil garis singgung berpusat (a,b) pada Bab 6. Sumber: Thomas, G. B., Weir, M. D., &amp; Hass, J. (2014), Thomas' Calculus, Bab 1.2 hlm. 16–18.</p>

  <h4>Kesalahan umum</h4>
  <p>Membaca pusat dari (x + 7)² + (y - 2)² = 64 sebagai (7, -2) karena langsung menyalin angka tanpa membalik tanda.</p>

  </details>

  <details>
  <summary><h3>C. Menentukan jari-jari</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun persamaan lingkaran apabila koordinat pusat P(a,b) dan satu titik Q(x1,y1) yang dilalui lingkaran diketahui.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung nilai kuadrat jari-jari r² langsung dari jarak P ke Q tanpa harus menyederhanakan akar terlebih dahulu</li>
    <li>Menguji konsistensi bahwa Q ≠ P agar r lebih dari 0</li>
    <li>Menyusun bentuk baku setelah r² ditemukan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika titik Q(x1, y1) terletak pada lingkaran berpusat P(a,b), maka kuadrat jari-jarinya ditentukan secara tunggal oleh r² = (x1 - a)² + (y1 - b)² lebih dari 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung r² = (x1 - a)² + (y1 - b)² dengan syarat (x1, y1) ≠ (a, b).</li>
    <li>Masukkan a, b, dan r² ke dalam bentuk (x - a)² + (y - b)² = r².</li>
    <li>Jika diminta panjang jari-jari, barulah ambil r = √r².</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Susunlah persamaan lingkaran berpusat di P(-2, 5) yang melalui titik Q(4, -3). Hitung kuadrat jari-jarinya: r² = (4 - (-2))² + (-3 - 5)² = 6² + (-8)² = 36 + 64 = 100. Jadi jari-jarinya r = 10, dan persamaan bakunya adalah (x + 2)² + (y - 5)² = 100. Verifikasi: substitusi Q(4,-3) menghasilkan 6² + (-8)² = 100, tepat. Latihan: tentukan persamaan lingkaran berpusat di (1, 1) yang melalui titik asal O(0,0).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan fokus pada kasus pusat diketahui dan satu titik keliling diketahui; kasus tiga titik keliling tanpa pusat dibahas di Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan jarak dua titik dengan konstruksi persamaan lingkaran baku serta dipakai lagi pada syarat titik luar di Bab 5. Sumber: Lehmann, C. H. (1942), Analytic Geometry, Bab IV hlm. 102.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung r = √100 = 10 lalu lupa mengkuadratkannya kembali saat menulis ruas kanan persamaan baku, sehingga tertulis = 10 bukan = 100.</p>

  </details>

  <details>
  <summary><h3>D. Contoh pusat di kuadran dua</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan persamaan lingkaran melalui ujung-ujung diameter atau berpusat di kuadran II beserta verifikasi letaknya terhadap sumbu koordinat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menentukan pusat P(a,b) sebagai titik tengah ruas garis diameter AB</li>
    <li>Menghitung r sebagai setengah panjang diameter AB</li>
    <li>Memeriksa apakah lingkaran berpusat di kuadran II memotong sumbu X atau sumbu Y</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika segmen AB dengan A(x1, y1) dan B(x2, y2) merupakan diameter lingkaran, maka pusatnya adalah P((x1+x2)/2, (y1+y2)/2) dan r² = ((x2-x1)² + (y2-y1)²)/4.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung pusat P(a,b) = ((x1+x2)/2, (y1+y2)/2); pastikan a kurang dari 0 dan b lebih dari 0 untuk kuadran II.</li>
    <li>Hitung r² = (x1 - a)² + (y1 - b)².</li>
    <li>Cek perpotongan sumbu: memotong sumbu Y jika |a| ≤ r, dan memotong sumbu X jika |b| ≤ r.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah lingkaran memiliki diameter dengan titik ujung A(-8, 1) dan B(0, 7). Titik pusatnya P((-8+0)/2, (1+7)/2) = (-4, 4), yang berada di kuadran II (a = -4 kurang dari 0, b = 4 lebih dari 0). Kuadrat jari-jarinya r² = (0 - (-4))² + (7 - 4)² = 16 + 9 = 25, sehingga r = 5. Persamaannya adalah (x + 4)² + (y - 4)² = 25. Karena |-4| = 4 kurang dari 5 dan |4| = 4 kurang dari 5, lingkaran ini memotong kedua sumbu koordinat. Latihan: cari persamaan lingkaran berdiameter C(-6, 2) dan D(-2, 8).</p>

  <h4>Batas Cakupan</h4>
  <p>Penggunaan sifat sudut keliling 90° untuk diameter ((x-x1)(x-x2)+(y-y1)(y-y2)=0) hanya dikenalkan sekilas; perluasannya tidak menggantikan fokus bentuk baku.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai rumus titik tengah dari Buku 10 dan menyiapkan analisis posisi lingkaran terhadap sumbu pada subbab E. Sumber: Kindle, J. H. (1950), Schaum's Outline of Plane and Solid Analytic Geometry, Bab 4 hlm. 36–37.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan panjang diameter AB penuh sebagai jari-jari r, sehingga ruas kanan menjadi 4 kali lebih besar dari semestinya.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa dengan gambar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun persamaan lingkaran yang menyinggung sumbu X, sumbu Y, atau kedua sumbu koordinat sekaligus dan memeriksa kewajaran sketsanya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan r = |b| bila lingkaran menyinggung sumbu X di titik (a, 0)</li>
    <li>Hubungan r = |a| bila lingkaran menyinggung sumbu Y di titik (0, b)</li>
    <li>Kasus lingkaran menyinggung kedua sumbu koordinat sehingga |a| = |b| = r</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lingkaran berpusat P(a,b) menyinggung sumbu X jika jarak pusat ke sumbu X sama dengan jari-jari (r = |b|), dan menyinggung sumbu Y jika r = |a|.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Menyinggung sumbu X: r = |b| dengan b ≠ 0, titik singgungnya di (a, 0).</li>
    <li>Menyinggung sumbu Y: r = |a| dengan a ≠ 0, titik singgungnya di (0, b).</li>
    <li>Menyinggung kedua sumbu di kuadran tertentu: pusat berbentuk (±r, ±r) sesuai tanda kuadran.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Tentukan persamaan lingkaran di kuadran IV yang berjari-jari 4 dan menyinggung sumbu X maupun sumbu Y. Di kuadran IV, absis positif dan ordinat negatif, sehingga pusatnya harus P(4, -4) dengan r = 4. Persamaannya adalah (x - 4)² + (y + 4)² = 16. Titik singgung pada sumbu X adalah (4, 0) dan pada sumbu Y adalah (0, -4). Uji: (4-4)² + (0+4)² = 16, tepat. Latihan: tentukan persamaan lingkaran berpusat di (-3, 5) yang menyinggung sumbu X.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau singgungan terhadap sumbu koordinat x = 0 dan y = 0; singgungan terhadap garis miring y = mx + c dibahas pada Bab 7.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan intuitif antara konsep jarak tegak lurus ke garis lurus (Buku 11) dan garis singgung lingkaran (Bab 6–7). Sumber: Fuller, G., &amp; Tarwater, D. (1992), Analytic Geometry, Bab 2.1 hlm. 56–58.</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar antara r = |a| dan r = |b|: saat menyinggung sumbu X, siswa kerap menyamakan jari-jari dengan absis |a| bukan ordinat |b|.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Bentuk umum persamaan lingkaran</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan bentuk baku menjadi bentuk umum polinomial berderajat dua x² + y² + Ax + By + C = 0, menguji syarat eksistensi lingkaran nyata, dan menormalisasi koefisien tak tunggal.</p>

  <details>
  <summary><h3>A. Menguraikan bentuk kuadrat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah persamaan baku (x - a)² + (y - b)² = r² menjadi bentuk umum x² + y² + Ax + By + C = 0 secara tepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspansi aljabar (x - a)² = x² - 2ax + a² dan (y - b)² = y² - 2by + b²</li>
    <li>Pengelompokan suku-suku sejenis dan pemindahan r² ke ruas kiri</li>
    <li>Pemetaan parameter A = -2a, B = -2b, dan C = a² + b² - r²</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk umum persamaan lingkaran pada bidang Cartesius adalah x² + y² + Ax + By + C = 0 dengan A, B, C ∈ R yang memenuhi A² + B² - 4C lebih dari 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Jabarkan (x - a)² + (y - b)² - r² = 0.</li>
    <li>Susun ulang menurut derajat variabel: x² + y² - 2ax - 2by + (a² + b² - r²) = 0.</li>
    <li>Tetapkan A = -2a, B = -2b, dan C = a² + b² - r².</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Ubah (x - 5)² + (y + 3)² = 16 ke bentuk umum. Penjabaran memberikan (x² - 10x + 25) + (y² + 6y + 9) = 16, lalu x² + y² - 10x + 6y + 34 - 16 = 0, sehingga diperoleh x² + y² - 10x + 6y + 18 = 0. Di sini A = -10, B = 6, dan C = 18. Cek balik: (-10)² + 6² - 4(18) = 100 + 36 - 72 = 64 lebih dari 0. Latihan: nyatakan lingkaran berpusat di (-1, -4) berjari-jari 3√2 dalam bentuk umum.</p>

  <h4>Batas Cakupan</h4>
  <p>Konversi hanya dilakukan dari bentuk baku ke bentuk umum; kebalikannya (melengkapkan kuadrat) dibahas pada Bab 4.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan bentuk aljabar polinomial L(x,y) = 0 yang digunakan untuk menghitung kuasa titik (Bab 9) dan garis kuasa (Bab 10). Sumber: Lehmann, C. H. (1942), Analytic Geometry, Bab IV hlm. 103–104.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa suku tengah -2ax atau 2by saat menjabarkan kuadrat suku dua, atau keliru memindahkan r² tanpa mengubah tanda.</p>

  </details>

  <details>
  <summary><h3>B. Koefisien x dan y</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi ciri khas aljabar persamaan lingkaran di antara persamaan kuadrat dua variabel umum ax² + bxy + cy² + dx + ey + f = 0.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat mutlak koefisien x² sama dengan koefisien y² (a = c ≠ 0)</li>
    <li>Syarat mutlak tidak adanya suku perkalian silang xy (b = 0)</li>
    <li>Peran koefisien linear A dan B dalam menentukan posisi pergeseran pusat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan derajat dua ax² + bxy + cy² + dx + ey + f = 0 hanya dapat merepresentasikan lingkaran apabila a = c ≠ 0, b = 0, dan setelah dibagi a syarat jari-jari nyata terpenuhi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Periksa apakah suku xy absen (b = 0).</li>
    <li>Periksa apakah koefisien x² dan y² bernilai sama dan tak nol (a = c ≠ 0).</li>
    <li>Jika A = 0 pada x² + y² + Ax + By + C = 0, pusat berada di sumbu Y; jika B = 0, pusat berada di sumbu X.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Periksa keempat persamaan berikut: (1) 2x² + 2y² - 8x + 4y - 10 = 0, (2) x² + y² + xy - 4 = 0, (3) 3x² - 3y² + 6x = 0, (4) x² + 4y² - 2x = 0. Persamaan (1) memenuhi syarat koefisien x² dan y² sama (2 = 2 ≠ 0) tanpa suku xy, dengan pusat (2, -1) dan r² = 4 + 1 + 5 = 10 lebih dari 0, sehingga merupakan lingkaran. Persamaan (2) bukan lingkaran karena ada suku xy; (3) tanda koefisien berlawanan (hiperbola); (4) koefisien berbeda (elips). Latihan: tentukan nilai p agar px² + (2p - 3)y² + 6x - 8y = 0 berpeluang menjadi lingkaran (p = 3).</p>

  <h4>Batas Cakupan</h4>
  <p>Identifikasi mendalam mengenai elips, parabola, dan hiperbola berada di Buku 13; di sini cukup membedakan mana yang termasuk lingkaran dan mana yang bukan.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan batas klasifikasi kurva kuadratik antara Buku 12 (Lingkaran) dan Buku 13 (Irisan Kerucut). Sumber: Fuller, G., &amp; Tarwater, D. (1992), Analytic Geometry, Bab 2.2 hlm. 59–60.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya melihat pangkat dua pada x dan y tanpa memeriksa apakah tanda kedua koefisien sama dan apakah suku xy bernilai nol.</p>

  </details>

  <details>
  <summary><h3>C. Syarat lingkaran nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengklasifikasikan persamaan x² + y² + Ax + By + C = 0 menjadi lingkaran nyata, lingkaran titik, atau himpunan kosong berdasarkan nilai diskriminan jari-jari.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan nilai D_L = A²/4 + B²/4 - C = (A² + B² - 4C)/4</li>
    <li>Tiga kasus: D_L lebih dari 0 (lingkaran nyata), D_L = 0 (lingkaran titik), D_L kurang dari 0 (lingkaran imajiner)</li>
    <li>Menentukan batas parameter C agar persamaan menghasilkan lingkaran nyata</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk x² + y² + Ax + By + C = 0, besaran r² = (A² + B²)/4 - C menentukan eksistensi geometris kurva pada bidang real R².</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung nilai Δ_R = A² + B² - 4C.</li>
    <li>Jika Δ_R lebih dari 0, kurva berupa lingkaran nyata dengan jari-jari r = ½√(A² + B² - 4C).</li>
    <li>Jika Δ_R = 0, hanya satu titik (-A/2, -B/2) yang memenuhi; jika Δ_R kurang dari 0, himpunan penyelesaian di R² adalah kosong.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Tentukan rentang nilai k agar persamaan x² + y² - 6x + 8y + k = 0 merepresentasikan lingkaran nyata. Dengan A = -6, B = 8, dan C = k, syarat Δ_R lebih dari 0 memberi (-6)² + 8² - 4k lebih dari 0, yakni 36 + 64 - 4k lebih dari 0, atau 100 lebih dari 4k sehingga k kurang dari 25. Pada k = 25, persamaan menjadi (x - 3)² + (y + 4)² = 0 yang hanya dipenuhi oleh titik tunggal (3, -4). Untuk k = 30, tidak ada pasangan bilangan real (x, y) yang memenuhi. Latihan: uji jenis kurva dari x² + y² + 4x - 2y + 5 = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkaran imajiner (r² kurang dari 0) tidak digambar di bidang real dan tidak dibahas dalam konteks geometri kompleks.</p>

  <h4>Keterkaitan</h4>
  <p>Syarat A² + B² - 4C lebih dari 0 menjadi prasyarat wajib sebelum menerapkan rumus garis singgung atau kuasa titik. Sumber: Kindle, J. H. (1950), Schaum's Outline of Plane and Solid Analytic Geometry, Bab 4 hlm. 36.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan bahwa konstanta C selalu berbanding lurus dengan jari-jari atau harus bernilai negatif; padahal C bisa positif selama C kurang dari (A² + B²)/4.</p>

  </details>

  <details>
  <summary><h3>D. Menentukan pusat dari bentuk umum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengekstrak koordinat pusat (-A/2, -B/2) dari bentuk umum x² + y² + Ax + By + C = 0 secara langsung dan memahami asal rumusnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembuktian bahwa A = -2a dan B = -2b menghasilkan a = -A/2 dan b = -B/2</li>
    <li>Kemandirian letak pusat terhadap konstanta C</li>
    <li>Kasus lingkaran yang melalui titik asal O(0,0) ketika C = 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada persamaan x² + y² + Ax + By + C = 0, koordinat titik pusat lingkaran adalah P(-A/2, -B/2) selama A² + B² - 4C lebih dari 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Pastikan koefisien x² dan y² sudah bernilai 1.</li>
    <li>Ambil koefisien x yaitu A dan koefisien y yaitu B (perhatikan tanda positif/negatifnya).</li>
    <li>Hitung koordinat pusat P(-A/2, -B/2).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Tentukan pusat lingkaran x² + y² + 12x - 14y + 21 = 0. Diperoleh A = 12 dan B = -14, sehingga pusatnya P(-12/2, -(-14)/2) = (-6, 7). Cek syarat nyata: (-6)² + 7² - 21 = 36 + 49 - 21 = 64 lebih dari 0, jadi pusat (-6, 7) sah dengan r = 8. Sebagai kasus khusus, x² + y² - 8x + 6y = 0 memiliki C = 0, berpusat di (4, -3) dan pasti melalui O(0,0) dengan r = 5. Latihan: tentukan pusat lingkaran x² + y² - 5x + 7y - 1 = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus (-A/2, -B/2) tidak boleh langsung diterapkan sebelum koefisien x² dan y² dinormalisasi menjadi 1.</p>

  <h4>Keterkaitan</h4>
  <p>Koordinat pusat ini menjadi input langsung untuk menghitung jarak antar-pusat pada Bab 11 dan garis sentral pada Bab 10. Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), Precalculus: Mathematics for Calculus, Bab 1.8 hlm. 93.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memberi tanda minus di depan A/2 dan B/2 sehingga pusat terbalik kuadrannya.</p>

  </details>

  <details>
  <summary><h3>E. Contoh koefisien bukan satu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menormalisasi persamaan lingkaran berbentuk kx² + ky² + Dx + Ey + F = 0 (k ≠ 0, k ≠ 1) sebelum menentukan pusat, jari-jari, dan titik potong.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah pembagian seluruh suku dengan k (termasuk suku konstanta F)</li>
    <li>Penentuan A = D/k, B = E/k, C = F/k dengan operasi pecahan yang cermat</li>
    <li>Penerapan pada persamaan dengan koefisien pecahan atau bilangan bulat besar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk persamaan kx² + ky² + Dx + Ey + F = 0 dengan k ≠ 0, bentuk umum terstandardisasi diperoleh dengan membagi seluruh persamaan oleh k sehingga A = D/k, B = E/k, dan C = F/k.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Verifikasi bahwa koefisien x² dan y² sama-sama k ≠ 0.</li>
    <li>Bagi semua suku dengan k: x² + y² + (D/k)x + (E/k)y + (F/k) = 0.</li>
    <li>Hitung pusat (-D/(2k), -E/(2k)) dan r = √((D² + E² - 4kF)/(4k²)).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Tentukan pusat dan jari-jari lingkaran 4x² + 4y² - 16x + 24y - 44 = 0. Bagi seluruh suku dengan 4 sehingga menjadi x² + y² - 4x + 6y - 11 = 0. Dari sini A = -4, B = 6, dan C = -11. Pusatnya adalah (-(-4)/2, -6/2) = (2, -3), sedangkan r² = 2² + (-3)² - (-11) = 4 + 9 + 11 = 24, sehingga r = √24 = 2√6. Latihan: normalisasi dan cari pusat serta jari-jari dari 2x² + 2y² + 6x - 10y + 9 = 0 (pusat (-3/2, 5/2), r = 2).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada persamaan dua variabel berkoefisien seragam k; kasus koefisien berbeda bukan lingkaran.</p>

  <h4>Keterkaitan</h4>
  <p>Sangat penting saat mengerjakan berkas lingkaran L1 + λL2 = 0 pada Bab 14 karena hasil penjumlahannya memiliki koefisien (1 + λ) di depan x² dan y². Sumber: Riddle, D. F. (1996), Analytic Geometry, Bab 4.1 hlm. 139–140.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mengambil pusat (-D/2, -E/2) tanpa membagi D dan E dengan k terlebih dahulu, yang menghasilkan pusat meleset sebesar faktor k.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Menentukan pusat dan jari-jari</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih pengubahan bentuk umum menjadi bentuk baku melalui teknik melengkapkan kuadrat sempurna, ekstraksi jari-jari radikal, uji parameter eksistensi, dan konversi ke bentuk parametrik.</p>

  <details>
  <summary><h3>A. Melengkapkan kuadrat sempurna</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah persamaan umum lingkaran ke bentuk baku menggunakan teknik melengkapkan kuadrat sempurna secara aljabar tanpa bergantung pada hafalan rumus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengelompokan suku x bersama x dan suku y bersama y di ruas kiri</li>
    <li>Penambahan (A/2)² dan (B/2)² secara seimbang pada kedua ruas persamaan</li>
    <li>Pemfaktoran menjadi (x + A/2)² + (y + B/2)² = r²</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Melengkapkan kuadrat sempurna mengubah ekspresi x² + Ax menjadi (x + A/2)² - (A/2)² sehingga dua kuadrat sempurna dalam x dan y dapat dibentuk secara simultan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Pindahkan konstanta C ke ruas kanan: (x² + Ax) + (y² + By) = -C.</li>
    <li>Tambahkan (A/2)² + (B/2)² pada kedua ruas agar keseimbangan persamaan terjaga.</li>
    <li>Faktorkan ruas kiri menjadi (x + A/2)² + (y + B/2)² = (A/2)² + (B/2)² - C.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Ubah x² + y² + 10x - 8y + 5 = 0 ke bentuk baku. Kelompokkan: (x² + 10x) + (y² - 8y) = -5. Setengah dari 10 adalah 5 (kuadratnya 25) dan setengah dari -8 adalah -4 (kuadratnya 16). Tambahkan 25 + 16 ke kedua ruas: (x² + 10x + 25) + (y² - 8y + 16) = -5 + 25 + 16, sehingga (x + 5)² + (y - 4)² = 36. Diperoleh pusat (-5, 4) dan jari-jari r = 6. Latihan: lengkapkan kuadrat untuk x² + y² - 3x + 5y - 1/2 = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Teknik hanya diterapkan pada bentuk polinomial lingkaran terstandardisasi (koefisien x² dan y² bernilai 1).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pembuktian rumus (-A/2, -B/2) di Bab 3 sekaligus teknik aljabar yang dipakai kembali untuk parabola dan elips di Buku 13. Sumber: Purcell, E. J., Varberg, D., &amp; Rigdon, S. E. (2007), Calculus, Bab 0.4 hlm. 23.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan (A/2)² dan (B/2)² di ruas kiri tetapi lupa menambahkannya di ruas kanan, sehingga nilai r² salah.</p>

  </details>

  <details>
  <summary><h3>B. Membaca pusat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan letak kuadran atau posisi pada sumbu dari pusat lingkaran setelah pengubahan bentuk umum, termasuk untuk koefisien pecahan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membaca pusat (a,b) dari hasil pemfaktoran (x - a)² + (y - b)² = r²</li>
    <li>Penentuan kuadran I, II, III, IV atau sumbu koordinat berdasarkan tanda a dan b</li>
    <li>Penanganan pusat berkoordinat rasional pecahan ketika A atau B bernilai ganjil</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pusat lingkaran (a,b) adalah titik tetap yang berjarak sama terhadap seluruh titik pada kurva; letaknya terhadap kuadran ditentukan oleh tanda (a, b).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Jika diperoleh (x + p)² + (y - q)² = r², maka a = -p dan b = q.</li>
    <li>Cek kuadran: I (+,+), II (-,+), III (-,-), IV (+,-); jika salah satu nol maka berada pada sumbu.</li>
    <li>Periksa ulang dengan menyubstitusikan A = -2a dan B = -2b ke persamaan awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Diketahui persamaan x² + y² - 7x + 3y - 10 = 0. Melengkapkan kuadrat memberi (x - 7/2)² + (y + 3/2)² = 10 + 49/4 + 9/4 = 98/4 = 49/2. Pusat lingkaran adalah P(7/2, -3/2) = (3,5; -1,5), yang terletak di kuadran IV karena x lebih dari 0 dan y kurang dari 0. Jarak pusat ke sumbu X adalah 1,5 dan ke sumbu Y adalah 3,5. Latihan: tentukan posisi kuadran pusat dari 3x² + 3y² + 15x - 12y - 6 = 0 (pusat (-5/2, 2), kuadran II).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rotasi sumbu karena persamaan lingkaran tidak mengandung suku xy.</p>

  <h4>Keterkaitan</h4>
  <p>Memanfaatkan sistem kuadran dari Buku 10 untuk memvalidasi lokasi pusat hasil aljabar. Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), Precalculus: Mathematics for Calculus, Bab 1.8 hlm. 93–94.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah membagi koefisien ganjil, misalnya menganggap setengah dari -7 adalah -3,5 tetapi mengkuadratkannya menjadi -12,25 alih-alih +49/4.</p>

  </details>

  <details>
  <summary><h3>C. Menghitung jari-jari</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung jari-jari lingkaran secara eksak dalam bentuk bilangan bulat, pecahan, maupun bentuk akar paling sederhana.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi r = √(a² + b² - C) maupun r = ½√(A² + B² - 4C)</li>
    <li>Penyederhanaan bentuk akar √(m·k²) = k√m</li>
    <li>Perhitungan luas L = πr² dan keliling K = 2πr dalam bentuk eksak π</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jari-jari r adalah bilangan real positif yang kuadratnya sama dengan ruas kanan bentuk baku, yakni r = √(a² + b² - C).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Pilih metode tercepat: gunakan r = √(a² + b² - C) bila pusat (a,b) sudah diketahui bulat.</li>
    <li>Gunakan r = ½√(A² + B² - 4C) bila A atau B ganjil agar terhindar dari pecahan berulang.</li>
    <li>Sederhanakan akar dengan mengekstrak faktor kuadrat sempurna terbesar.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung jari-jari dan luas lingkaran x² + y² + 6x - 10y - 14 = 0. Pusatnya adalah (-3, 5). Dengan rumus r = √((-3)² + 5² - (-14)) = √(9 + 25 + 14) = √48. Faktorkan 48 = 16 × 3, sehingga r = 4√3 satuan. Luas lingkaran adalah πr² = 48π satuan luas dan kelilingnya 8π√3 satuan panjang. Sebagai pembanding untuk A ganjil, x² + y² + 3x - 4y - 2 = 0 memberi r = ½√(9 + 16 - 4(-2)) = ½√33. Latihan: hitung jari-jari eksak 2x² + 2y² - 4x + 8y - 14 = 0 (r = √12 = 2√3).</p>

  <h4>Batas Cakupan</h4>
  <p>Semua perhitungan tetap mempertahankan bentuk eksak radikal dan π kecuali soal meminta pendekatan desimal.</p>

  <h4>Keterkaitan</h4>
  <p>Nilai jari-jari eksak ini dibutuhkan untuk memeriksa kedudukan titik (Bab 5) dan dua lingkaran (Bab 11). Sumber: Thomas, G. B., Weir, M. D., &amp; Hass, J. (2014), Thomas' Calculus, Bab 1.2 hlm. 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan faktor ½ saat memakai rumus r = ½√(A² + B² - 4C), sehingga jari-jari terhitung dua kali lipat lebih besar.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa jari-jari positif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan himpunan nilai parameter bebas (seperti m atau k) agar persamaan lingkaran memiliki jari-jari r lebih dari 0 atau memenuhi batas jari-jari tertentu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pertidaksamaan kuadrat atau linear dari syarat a² + b² - C lebih dari 0</li>
    <li>Penentuan nilai minimum jari-jari lingkaran yang bergantung pada satu parameter</li>
    <li>Pemeriksaan tanda pada koefisien x² dan y² bila ikut mengandung parameter</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah keluarga persamaan berparameter t merepresentasikan lingkaran nyata jika dan hanya jika koefisien kuadratiknya tak nol dan sama serta fungsi kuadrat jari-jari r²(t) lebih dari 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Ekspresikan pusat (a(t), b(t)) dan C(t) dalam parameter t.</li>
    <li>Susun pertidaksamaan r²(t) = a(t)² + b(t)² - C(t) lebih dari 0.</li>
    <li>Selesaikan pertidaksamaan kuadrat/linear untuk mendapatkan interval nilai t yang sah.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Tentukan semua nilai real m agar x² + y² - 2mx + 4(m - 1)y + 5m² - 4 = 0 merupakan lingkaran nyata, lalu cari jari-jari maksimumnya. Pusatnya adalah (m, -2m + 2). Maka r²(m) = m² + (-2m + 2)² - (5m² - 4) = m² + 4m² - 8m + 4 - 5m² + 4 = -8m + 8. Syarat r²(m) lebih dari 0 menghasilkan -8m + 8 lebih dari 0, sehingga m kurang dari 1. Tidak ada batas atas untuk r saat m menuju -∞. Untuk contoh kuadratik, jika C = 2m² + 12, maka r²(m) = 3m² - 8m - 8 lebih dari 0. Latihan: tentukan nilai p agar x² + y² + 2px - 4py + 6p - 3 = 0 berjari-jari 3.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis fungsi r²(t) terbatas pada pertidaksamaan aljabar polinomial derajat satu dan dua tanpa kalkulus diferensial.</p>

  <h4>Keterkaitan</h4>
  <p>Pertidaksamaan parameter ini muncul kembali saat menyaring nilai λ yang valid pada berkas lingkaran Bab 14. Sumber: Kindle, J. H. (1950), Schaum's Outline of Plane and Solid Analytic Geometry, Bab 4 hlm. 38.</p>

  <h4>Kesalahan umum</h4>
  <p>Menuliskan syarat r² ≥ 0 alih-alih r² lebih dari 0 saat soal menuntut lingkaran nyata (tidak termasuk lingkaran titik).</p>

  </details>

  <details>
  <summary><h3>E. Contoh bentuk umum berkurung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonversi persamaan lingkaran antara bentuk umum, bentuk baku berkurung, dan persamaan parametrik trigonometris x = a + r cos θ, y = b + r sin θ.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi bentuk baku (x - a)² + (y - b)² = r² ke persamaan parametrik</li>
    <li>Eliminasi parameter θ dengan identitas cos²θ + sin²θ = 1 untuk kembali ke bentuk baku</li>
    <li>Menentukan koordinat titik pada sudut tertentu θ pada lingkaran berpusat sembarang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan parametrik lingkaran berpusat P(a,b) dan jari-jari r lebih dari 0 adalah x(θ) = a + r cos θ, y(θ) = b + r sin θ untuk parameter sudut 0 ≤ θ kurang dari 2π.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Untuk mengubah bentuk umum ke parametrik: cari pusat (a,b) dan r terlebih dahulu.</li>
    <li>Tuliskan x = a + r cos θ dan y = b + r sin θ.</li>
    <li>Untuk kembali ke bentuk Kartesius: tulis cos θ = (x - a)/r, sin θ = (y - b)/r, lalu kuadratkan dan jumlahkan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Nyatakan lingkaran x² + y² - 4x + 6y - 3 = 0 dalam bentuk baku dan parametrik, lalu tentukan titik pada θ = 60°. Melengkapkan kuadrat memberi (x - 2)² + (y + 3)² = 4 + 9 + 3 = 16, sehingga pusat (2, -3) dan r = 4. Persamaan parametriknya adalah x = 2 + 4 cos θ dan y = -3 + 4 sin θ. Pada θ = 60°: x = 2 + 4(1/2) = 4 dan y = -3 + 4(√3/2) = -3 + 2√3. Verifikasi: (4 - 2)² + (-3 + 2√3 + 3)² = 4 + 12 = 16, tepat. Latihan: ubah x = -1 + 5 cos θ, y = 4 + 5 sin θ menjadi bentuk umum.</p>

  <h4>Batas Cakupan</h4>
  <p>Parameter sudut θ dibatasi pada lingkaran penuh [0, 2π) tanpa membahas lintasan gerak bergantung waktu t yang kompleks.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan geometri analitik lingkaran dengan trigonometri dasar (Bab 14 Trigonometri di bidang yang sama) dan menjadi pengantar bentuk parametrik irisan kerucut di Buku 13. Sumber: Leithold, L. (1996), The Calculus 7, Bab 10.1 hlm. 752–754.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar posisi cos θ dan sin θ (x = a + r sin θ) yang mengubah orientasi sudut acuan sumbu X positif tanpa disadari.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Kedudukan titik terhadap lingkaran</h2></summary>

<p><strong>Catatan:</strong> Bab ini menetapkan kriteria aljabar dan geometris untuk menentukan posisi titik di dalam, pada, atau di luar lingkaran, serta menghitung jarak ekstrem titik ke keliling.</p>

  <details>
  <summary><h3>A. Titik di dalam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan apakah suatu titik berada di interior (di dalam) lingkaran melalui uji jarak ke pusat maupun uji substitusi ruas kiri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kriteria geometris: jarak titik Q ke pusat P lebih kecil daripada jari-jari (d(Q,P) kurang dari r)</li>
    <li>Kriteria aljabar baku: (x1 - a)² + (y1 - b)² kurang dari r²</li>
    <li>Kriteria aljabar umum: x1² + y1² + Ax1 + By1 + C kurang dari 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik Q(x1, y1) dikatakan berada di dalam (interior) lingkaran berpusat P(a,b) berjari-jari r jika 0 ≤ d(Q, P) kurang dari r, atau ekuivalen dengan nilai bentuk umum L(x1, y1) kurang dari 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Substitusikan (x1, y1) ke L(x,y) = (x - a)² + (y - b)² - r² atau x² + y² + Ax + By + C.</li>
    <li>Pastikan koefisien x² dan y² sudah bernilai +1 sebelum menilai tanda.</li>
    <li>Jika L(x1, y1) kurang dari 0, maka titik terletak di dalam lingkaran.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji apakah titik Q(1, -2) berada di dalam lingkaran x² + y² - 4x + 2y - 11 = 0. Substitusikan x = 1 dan y = -2 ke ruas kiri: L(1, -2) = 1² + (-2)² - 4(1) + 2(-2) - 11 = 1 + 4 - 4 - 4 - 11 = -14 kurang dari 0. Karena hasilnya negatif, Q(1, -2) terletak di dalam lingkaran. Verifikasi geometris: pusat P(2, -1) dan r = √(4 + 1 + 11) = 4; jarak PQ = √((1-2)² + (-2+1)²) = √2 ≈ 1,414 kurang dari 4, konsisten. Latihan: tentukan batas nilai m agar titik (m, 1) berada di dalam lingkaran (x - 2)² + (y + 1)² = 13.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada titik interior; tidak mencakup penghitungan panjang garis singgung karena titik di dalam lingkaran tidak memiliki garis singgung real.</p>

  <h4>Keterkaitan</h4>
  <p>Nilai L(x1, y1) kurang dari 0 langsung berhubungan dengan kuasa titik negatif yang dirumuskan pada Bab 9. Sumber: Lehmann, C. H. (1942), Analytic Geometry, Bab IV hlm. 105.</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji tanda pada persamaan yang koefisien x² dan y²-nya negatif (misalnya -x² - y² + 4 = 0), sehingga tanda pertidaksamaan menjadi terbalik.</p>

  </details>

  <details>
  <summary><h3>B. Titik tepat pada lingkaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi keanggotaan titik pada keliling lingkaran dan menentukan koordinat tak diketahui pada titik yang dijamin berada pada lingkaran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kriteria kesamaan tepat: (x1 - a)² + (y1 - b)² = r² atau L(x1, y1) = 0</li>
    <li>Menentukan nilai absis atau ordinat yang hilang dari titik pada keliling</li>
    <li>Verifikasi syarat titik singgung sebelum menyusun persamaan garis singgung</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik Q(x1, y1) terletak tepat pada lingkaran apabila memenuhi L(x1, y1) = 0, yang berarti jaraknya ke pusat P(a,b) persis sama dengan jari-jari r.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Substitusikan koordinat titik Q(x1, y1) ke persamaan lingkaran.</li>
    <li>Jika ruas kiri bernilai 0 (pada bentuk = 0) atau sama dengan r² (pada bentuk baku), titik berada pada lingkaran.</li>
    <li>Jika terdapat satu koordinat tak diketahui (misalnya y1), selesaikan persamaan kuadrat yang muncul.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Diketahui lingkaran L: x² + y² + 6x - 4y - 12 = 0. Titik T(1, k) terletak pada lingkaran L. Substitusikan x = 1 dan y = k: 1² + k² + 6(1) - 4k - 12 = 0, yang menyederhanakan diri menjadi k² - 4k - 5 = 0. Pemfaktoran (k - 5)(k + 1) = 0 menghasilkan k = 5 atau k = -1. Verifikasi: untuk T1(1, 5), 1 + 25 + 6 - 20 - 12 = 0; untuk T2(1, -1), 1 + 1 + 6 + 4 - 12 = 0. Latihan: periksa apakah titik (-7, 2) tepat pada lingkaran (x + 3)² + (y - 5)² = 25.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menentukan apakah titik berada pada kurva atau mencari koordinat titik tersebut; garis singgung di titik ini dibahas pada Bab 6.</p>

  <h4>Keterkaitan</h4>
  <p>Pengecekan L(x1, y1) = 0 adalah langkah verifikasi wajib di Bab 6 sebelum memakai rumus bagi adil garis singgung. Sumber: Fuller, G., &amp; Tarwater, D. (1992), Analytic Geometry, Bab 2.1 hlm. 55.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menggunakan rumus garis singgung di satu titik tanpa memeriksa terlebih dahulu apakah L(x1, y1) benar-benar nol.</p>

  </details>

  <details>
  <summary><h3>C. Titik di luar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi titik di luar (eksterior) lingkaran serta menghitung selisih kuadrat jarak yang menjadi dasar panjang garis singgung.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kriteria geometris d(Q, P) lebih dari r dan kriteria aljabar L(x1, y1) lebih dari 0</li>
    <li>Hubungan d(Q, P)² - r² lebih dari 0 dengan segitiga siku-siku pusat–titik singgung–titik luar</li>
    <li>Penentuan himpunan parameter agar suatu titik tetap berada di luar lingkaran</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik Q(x1, y1) terletak di luar (eksterior) lingkaran L apabila jarak d(Q, P) lebih dari r, atau secara aljabar L(x1, y1) lebih dari 0 pada persamaan terstandardisasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Evaluasi L(x1, y1) = (x1 - a)² + (y1 - b)² - r².</li>
    <li>Jika L(x1, y1) lebih dari 0, titik Q berada di luar lingkaran.</li>
    <li>Nilai positif √L(x1, y1) menyatakan panjang ruas garis singgung dari Q ke lingkaran.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji posisi titik R(8, -1) terhadap lingkaran (x - 2)² + (y - 3)² = 25. Hitung L(8, -1) = (8 - 2)² + (-1 - 3)² - 25 = 36 + 16 - 25 = 27 lebih dari 0. Karena L lebih dari 0, titik R berada di luar lingkaran dengan jarak ke pusat PR = √52 = 2√13 lebih dari 5. Lebih jauh, panjang segmen garis singgung dari R ke lingkaran adalah √27 = 3√3 satuan. Latihan: tentukan nilai p agar titik (p, 2) terletak di luar lingkaran x² + y² - 2x + 4y - 4 = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mengidentifikasi posisi eksterior dan panjang jarak kuadrat; konstruksi dua persamaan garis singgung dibahas di Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat mutlak untuk eksistensi dua garis singgung pada Bab 8 dan kuasa titik positif pada Bab 9. Sumber: Kindle, J. H. (1950), Schaum's Outline of Plane and Solid Analytic Geometry, Bab 4 hlm. 39.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira nilai L(x1, y1) = 27 adalah panjang garis singgung itu sendiri, padahal 27 adalah kuadrat panjangnya (panjang sebenarnya √27).</p>

  </details>

  <details>
  <summary><h3>D. Uji dengan jarak ke pusat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung jarak terdekat dan jarak terjauh antara suatu titik sembarang Q(x1,y1) dengan titik-titik pada keliling lingkaran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Garis hubung pusat P ke titik Q yang memotong keliling pada dua titik ekstrem</li>
    <li>Jarak terdekat |d(P,Q) - r| dan jarak terjauh d(P,Q) + r</li>
    <li>Menentukan koordinat titik pada lingkaran yang terdekat dan terjauh dari Q</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk lingkaran berpusat P(a,b) berjari-jari r dan titik sembarang Q(x1, y1) ≠ P, jarak terdekat dari Q ke keliling adalah |PQ - r| dan jarak terjauhnya adalah PQ + r.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tentukan pusat P(a,b) dan jari-jari r, lalu hitung jarak PQ = √((x1 - a)² + (y1 - b)²).</li>
    <li>Jarak terdekat = |PQ - r| (berlaku baik untuk Q di dalam maupun di luar lingkaran).</li>
    <li>Jarak terjauh = PQ + r; koordinat titik ekstrem diperoleh dengan vektor satuan (Q - P)/PQ.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Diketahui lingkaran (x - 1)² + (y - 2)² = 9 (pusat P(1,2), r = 3) dan titik Q(7, 10). Jarak PQ = √((7 - 1)² + (10 - 2)²) = √(36 + 64) = 10. Karena PQ = 10 lebih dari 3, titik Q berada di luar lingkaran. Jarak terdekat Q ke lingkaran adalah 10 - 3 = 7 satuan, sedangkan jarak terjauhnya adalah 10 + 3 = 13 satuan. Vektor satuan arah PQ adalah (6/10, 8/10) = (0,6; 0,8), sehingga titik terdekat pada keliling adalah (1 + 3(0,6), 2 + 3(0,8)) = (2,8; 4,4). Latihan: hitung jarak terdekat dan terjauh titik (3, 5) ke lingkaran (x - 1)² + (y - 2)² = 25 (di dalam lingkaran).</p>

  <h4>Batas Cakupan</h4>
  <p>Jika Q berimpit dengan pusat P, maka semua titik keliling berjarak sama yaitu r (tidak ada titik tunggal terdekat/terjauh).</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan pertidaksamaan segitiga pada jarak titik yang berguna untuk pemodelan jarak minimum/maksimum radar di Bab 17. Sumber: Coxeter, H. S. M., &amp; Greitzer, S. L. (1967), Geometry Revisited, Bab 2.1 hlm. 27–28.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis jarak terdekat selalu PQ - r tanpa tanda nilai mutlak; bila titik Q di dalam lingkaran (PQ kurang dari r), hasilnya menjadi negatif.</p>

  </details>

  <details>
  <summary><h3>E. Contoh titik pada sumbu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis irisan lingkaran dengan sumbu X dan sumbu Y serta menggambar daerah himpunan penyelesaian pertidaksamaan cakram pada bidang koordinat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menentukan titik potong lingkaran dengan sumbu X (y = 0) dan sumbu Y (x = 0)</li>
    <li>Uji posisi titik-titik uji pada sumbu untuk menentukan arsiran daerah dalam atau luar lingkaran</li>
    <li>Irisan dua pertidaksamaan daerah lingkaran sederhana (cincin/annulus sepusat)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik potong lingkaran dengan sumbu X diperoleh dengan menyubstitusikan y = 0 ke persamaan lingkaran, sedangkan daerah cincin (annulus) didefinisikan oleh r1² ≤ (x - a)² + (y - b)² ≤ r2².</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Untuk sumbu X (y = 0): selesaikan x² + Ax + C = 0; diskriminan A² - 4C menentukan banyak titik potong (2, 1, atau 0).</li>
    <li>Untuk sumbu Y (x = 0): selesaikan y² + By + C = 0; diskriminan B² - 4C menentukan banyak titik potong.</li>
    <li>Gunakan titik uji (0,0) atau titik pada sumbu untuk mengarsir daerah pertidaksamaan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan lingkaran L: x² + y² - 6x - 8y + 9 = 0. Pada sumbu X (y = 0): x² - 6x + 9 = 0 → (x - 3)² = 0, sehingga lingkaran menyinggung sumbu X tepat di (3, 0). Pada sumbu Y (x = 0): y² - 8y + 9 = 0 memberi y = (8 ± √(64 - 36))/2 = 4 ± √7, sehingga memotong sumbu Y di dua titik (0, 4 + √7) dan (0, 4 - √7). Uji titik (0,0): L(0,0) = 9 lebih dari 0, berarti (0,0) berada di luar lingkaran, dan arsiran x² + y² - 6x - 8y + 9 kurang dari 0 berada di dalam kurva. Latihan: tentukan panjang segmen sumbu X yang terletak di dalam lingkaran x² + y² - 2x - 8 = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis pertidaksamaan dibatasi pada satu lingkaran atau dua lingkaran sepusat; irisan cakram tak sepusat dibahas pada Bab 18.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani kedudukan titik dengan penyelesaian persamaan kuadrat yang menjadi inti Bab 12 (titik potong garis dan lingkaran). Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), Precalculus: Mathematics for Calculus, Bab 1.8 hlm. 94–95.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menyimpulkan lingkaran tidak memotong sumbu Y hanya karena tidak ada faktor bulat pada y² + By + C = 0, padahal akar irasional tetap merupakan titik potong nyata selama diskriminan positif.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Garis singgung di satu titik</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan persamaan garis singgung tepat di satu titik pada keliling lingkaran menggunakan sifat tegak lurus jari-jari dan metode bagi adil, dilengkapi garis normal serta verifikasi kuadran.</p>

  <details>
  <summary><h3>A. Jari-jari tegak lurus garis singgung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan dan menerapkan sifat ortogonalitas antara jari-jari ke titik singgung dan garis singgung lingkaran menggunakan gradien.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan gradien jari-jari m_r = (y1 - b)/(x1 - a) dengan gradien garis singgung m_g</li>
    <li>Syarat tegak lurus m_r · m_g = -1 pada garis tidak vertikal maupun tidak horizontal</li>
    <li>Penanganan khusus saat jari-jari vertikal (garis singgung horizontal) atau jari-jari horizontal (garis singgung vertikal)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Garis singgung g di titik T(x1, y1) pada lingkaran berpusat P(a,b) adalah garis tunggal yang melalui T dan tegak lurus terhadap segmen jari-jari PT.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Pastikan T(x1, y1) berada pada lingkaran.</li>
    <li>Jika x1 ≠ a dan y1 ≠ b, hitung m_r = (y1 - b)/(x1 - a), lalu m_g = -1/m_r = -(x1 - a)/(y1 - b).</li>
    <li>Jika x1 = a (jari-jari vertikal), garis singgung adalah y = y1; jika y1 = b (jari-jari horizontal), garis singgung adalah x = x1.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Diketahui lingkaran berpusat di P(2, -1) dengan titik singgung T(5, 3) pada kelilingnya (r² = 3² + 4² = 25). Gradien jari-jari PT adalah m_r = (3 - (-1))/(5 - 2) = 4/3. Karena tegak lurus, gradien garis singgungnya m_g = -3/4. Persamaan garis singgung melalui T(5, 3) adalah y - 3 = (-3/4)(x - 5), atau 3x + 4y = 27. Jika titik singgungnya adalah S(2, 4), maka x1 = a = 2 sehingga garis singgungnya langsung y = 4. Latihan: tentukan persamaan garis singgung di titik (0, 3) pada lingkaran x² + (y - 1)² = 4.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku bila titik T(x1, y1) dijamin terletak tepat pada keliling lingkaran.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan rumus gradien dan syarat garis tegak lurus dari Buku 11 secara langsung pada geometri lingkaran. Sumber: Purcell, E. J., Varberg, D., &amp; Rigdon, S. E. (2007), Calculus, Bab 0.4 hlm. 24.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi dengan nol ketika mencoba menghitung m_g = -(x1 - a)/(y1 - b) pada kasus y1 = b (seharusnya langsung x = x1).</p>

  </details>

  <details>
  <summary><h3>B. Menyusun persamaan singgung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan dan menggunakan rumus bagi adil x·x1 + y·y1 = r² untuk lingkaran berpusat di titik asal O(0,0).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan rumus x·x1 + y·y1 = r² dari y - y1 = (-x1/y1)(x - x1) dengan substitusi x1² + y1² = r²</li>
    <li>Keberlakuan rumus bagi adil sekaligus untuk kasus vertikal dan horizontal</li>
    <li>Penafsiran vektor normal (x1, y1) yang tegak lurus terhadap garis singgung</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk lingkaran x² + y² = r² dan titik singgung T(x1, y1) pada lingkaran, persamaan garis singgungnya adalah x1·x + y1·y = r².</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Verifikasi dahulu bahwa x1² + y1² = r².</li>
    <li>Ganti x² menjadi x1·x dan y² menjadi y1·y.</li>
    <li>Sederhanakan ke bentuk standar ax + by + c = 0 atau y = mx + c.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Tentukan persamaan garis singgung pada lingkaran x² + y² = 169 di titik T(-5, 12). Pertama cek keanggotaan titik: (-5)² + 12² = 25 + 144 = 169, benar terletak pada lingkaran. Gunakan rumus bagi adil: (-5)x + 12y = 169, atau 5x - 12y + 169 = 0. Periksa titik potong garis dengan sumbu Y: (0, 169/12), dan jarak O(0,0) ke garis = |169|/√(5² + (-12)²) = 169/13 = 13 = r, tepat. Latihan: tentukan garis singgung x² + y² = 20 di titik (2, -4).</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus x1·x + y1·y = r² khusus untuk pusat O(0,0); bila pusat bukan (0,0), harus menggunakan bentuk tergeser pada subbab C.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bentuk dasar bagi rumus garis kutub (polar) untuk titik di luar lingkaran pada Bab 8. Sumber: Kindle, J. H. (1950), Schaum's Outline of Plane and Solid Analytic Geometry, Bab 4 hlm. 39–40.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai rumus x1·x + y1·y = r² padahal titik (x1, y1) bukan di lingkaran; dalam kasus titik di luar, persamaan itu menghasilkan tali busur singgung, bukan garis singgung.</p>

  </details>

  <details>
  <summary><h3>C. Contoh titik di kuadran satu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun persamaan garis singgung di titik T(x1, y1) pada lingkaran berpusat sembarang maupun bentuk umum menggunakan metode bagi adil tergeneralisi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus bagi adil bentuk baku: (x1 - a)(x - a) + (y1 - b)(y - b) = r²</li>
    <li>Rumus bagi adil bentuk umum: x1·x + y1·y + ½A(x + x1) + ½B(y + y1) + C = 0</li>
    <li>Penyelesaian contoh nyata titik singgung di kuadran I dan penyederhanaannya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan bagi adil pada polinomial derajat dua mengganti x² → x1·x, y² → y1·y, x → ½(x + x1), dan y → ½(y + y1) untuk memperoleh persamaan garis singgung di T(x1, y1) pada kurva.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Pastikan L(x1, y1) = 0.</li>
    <li>Pada bentuk baku: tulis (x1 - a)(x - a) + (y1 - b)(y - b) = r².</li>
    <li>Pada bentuk umum: tulis x1·x + y1·y + (A/2)(x + x1) + (B/2)(y + y1) + C = 0.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Tentukan persamaan garis singgung lingkaran L: x² + y² - 4x - 6y - 12 = 0 di titik kuadran I yaitu T(6, 6). Verifikasi titik: 6² + 6² - 4(6) - 6(6) - 12 = 36 + 36 - 24 - 36 - 12 = 0, tepat pada lingkaran. Terapkan aturan bagi adil bentuk umum (A = -4, B = -6, C = -12): 6x + 6y - 2(x + 6) - 3(y + 6) - 12 = 0. Jabarkan: 6x + 6y - 2x - 12 - 3y - 18 - 12 = 0 → 4x + 3y - 42 = 0. Cek pusat P(2, 3), r = 5: jarak P ke 4x + 3y - 42 = 0 adalah |8 + 9 - 42|/5 = 25/5 = 5 = r, terbukti menyinggung. Latihan: cari garis singgung (x + 1)² + (y - 2)² = 25 di titik (2, 6).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada penyusunan aljabar garis singgung dari bentuk baku dan umum untuk titik singgung yang sudah diketahui.</p>

  <h4>Keterkaitan</h4>
  <p>Aturan bagi adil ini berlaku pula pada irisan kerucut lainnya di Buku 13 (parabola, elips, hiperbola). Sumber: Lehmann, C. H. (1942), Analytic Geometry, Bab IV hlm. 107–108.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa faktor ½ di depan A dan B pada suku linear sehingga menulis A(x + x1) bukan ½A(x + x1).</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa kemiringan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan persamaan garis normal di titik singgung T(x1, y1) serta memverifikasi hubungan kemiringan garis singgung dan garis normal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi garis normal sebagai garis yang melalui titik singgung dan tegak lurus garis singgung</li>
    <li>Fakta bahwa setiap garis normal lingkaran selalu melewati titik pusat P(a,b)</li>
    <li>Uji hasil kali gradien m_g · m_n = -1 dan jarak pusat ke garis singgung = r</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Garis normal lingkaran di titik T(x1, y1) adalah garis yang melalui T dan pusat lingkaran P(a,b), sehingga memiliki kemiringan m_n = (y1 - b)/(x1 - a) untuk x1 ≠ a.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tentukan pusat lingkaran P(a,b) dan titik singgung T(x1, y1).</li>
    <li>Susun persamaan garis normal melalui P(a,b) dan T(x1, y1): (y - b)/(y1 - b) = (x - a)/(x1 - a) (bila x1 ≠ a dan y1 ≠ b).</li>
    <li>Periksa bahwa m_n · m_g = -1 dan T memenuhi kedua persamaan garis.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari contoh sebelumnya pada lingkaran x² + y² - 4x - 6y - 12 = 0 dengan pusat P(2, 3) dan titik singgung T(6, 6), garis singgungnya adalah 4x + 3y - 42 = 0 (bergradien m_g = -4/3). Garis normalnya melalui P(2, 3) dan T(6, 6), sehingga gradiennya m_n = (6 - 3)/(6 - 2) = 3/4. Persamaan garis normal: y - 3 = (3/4)(x - 2) atau 3x - 4y + 6 = 0. Cek: m_g · m_n = (-4/3)(3/4) = -1, dan T(6,6) memenuhi 3(6) - 4(6) + 6 = 0. Latihan: tentukan garis normal dan garis singgung x² + y² = 50 di titik (-1, 7).</p>

  <h4>Batas Cakupan</h4>
  <p>Konsep garis normal dibatasi pada geometri lingkaran; garis normal pada kurva non-lingkaran memerlukan turunan kalkulus.</p>

  <h4>Keterkaitan</h4>
  <p>Sifat garis normal selalu lewat pusat menjadi dasar menentukan titik potong garis normal dengan sumbu dan konstruksi lingkaran singgung di Bab 11. Sumber: Riddle, D. F. (1996), Analytic Geometry, Bab 4.1 hlm. 142.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap garis normal memiliki gradien yang sama dengan garis singgung, padahal keduanya saling tegak lurus.</p>

  </details>

  <details>
  <summary><h3>E. Contoh titik di kuadran tiga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan kasus garis singgung di titik kuadran III dengan tanda koordinat negatif ganda dan memeriksa kelayakan hasil dengan substitusi ganda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketelitian operasi bilangan bertanda negatif pada rumus bagi adil</li>
    <li>Penafsiran tanda gradien garis singgung di kuadran III terhadap letak pusat</li>
    <li>Verifikasi tiga tahap: titik pada lingkaran, titik pada garis, dan jarak pusat ke garis = r</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik singgung T(x1, y1) di kuadran III memiliki x1 kurang dari 0 dan y1 kurang dari 0; bila pusat lingkaran berada di O(0,0), garis singgung di kuadran III selalu memiliki gradien negatif dan memotong sumbu X serta sumbu Y negatif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tulis (x1 - a) dan (y1 - b) dengan tanda negatif secara eksplisit dalam tanda kurung.</li>
    <li>Jabarkan dan kumpulkan seluruh konstanta di satu sisi dengan cermat.</li>
    <li>Lakukan uji jarak pusat ke garis |ax_p + by_p + c|/√(a² + b²) = r untuk validasi akhir.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Tentukan persamaan garis singgung lingkaran (x + 2)² + (y + 1)² = 52 di titik T(-6, -7) pada kuadran III. Cek titik: (-6 + 2)² + (-7 + 1)² = (-4)² + (-6)² = 16 + 36 = 52, valid. Gunakan rumus bagi adil: (-6 + 2)(x + 2) + (-7 + 1)(y + 1) = 52, yakni -4(x + 2) - 6(y + 1) = 52. Jabarkan: -4x - 8 - 6y - 6 = 52 → -4x - 6y = 66, dibagi -2 menjadi 2x + 3y + 33 = 0. Verifikasi jarak pusat P(-2, -1) ke garis: |2(-2) + 3(-1) + 33|/√(4 + 9) = |26|/√13 = 2√13 = √52 = r, tepat! Latihan: cari garis singgung x² + y² + 8x + 6y = 0 di titik (-7, -7).</p>

  <h4>Batas Cakupan</h4>
  <p>Tetap terbatas pada titik singgung yang diketahui pada lingkaran; kasus titik singgung belum diketahui dibahas pada Bab 7 dan 8.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bahasan garis singgung di satu titik dengan uji ketelitian tanda sebelum beralih ke garis singgung bergradien m di Bab 7. Sumber: Fuller, G., &amp; Tarwater, D. (1992), Analytic Geometry, Bab 2.2 hlm. 61–62.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menyederhanakan tanda negatif ganda ketika mengalikan koefisien negatif dengan (x + 2) atau saat memindahkan konstanta.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Garis singgung bergradien tertentu</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan persamaan sepasang garis singgung bergradien m melalui syarat jarak pusat ke garis sama dengan jari-jari, mencakup garis sejajar, tegak lurus, dan kasus gradien tak terdefinisi.</p>

  <details>
  <summary><h3>A. Kemiringan singgung dan jari-jari</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan syarat jarak tegak lurus dari pusat P(a,b) ke garis g: mx - y + c = 0 agar garis tersebut menyinggung lingkaran berjari-jari r.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus jarak titik P(a,b) ke garis Ax + By + C = 0 yakni |Aa + Bb + C|/√(A² + B²)</li>
    <li>Penyamaan jarak ke pusat dengan jari-jari r (d = r)</li>
    <li>Kesetaraan metode jarak pusat-garis dengan metode diskriminan Δ = 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Garis g: y = mx + c menyinggung lingkaran berpusat P(a,b) dan jari-jari r jika dan hanya jika jarak tegak lurus dari P ke g tepat sama dengan r: |ma - b + c|/√(m² + 1) = r.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Ubahlah garis y = mx + c ke bentuk implisit mx - y + c = 0.</li>
    <li>Substitusikan koordinat pusat (a,b) ke rumus jarak: |ma - b + c|/√(m² + 1) = r.</li>
    <li>Selesaikan persamaan nilai mutlak untuk memperoleh dua nilai intersep c.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Tentukan nilai c agar garis y = 2x + c menyinggung lingkaran (x - 1)² + (y + 3)² = 20. Di sini pusat P(1, -3), r = √20 = 2√5, dan garis berbentuk 2x - y + c = 0. Syarat d = r memberi |2(1) - (-3) + c|/√(2² + (-1)²) = √20, yaitu |5 + c|/√5 = 2√5. Kalikan silang sehingga |5 + c| = 10, yang menghasilkan 5 + c = 10 (c = 5) atau 5 + c = -10 (c = -15). Jadi terdapat dua garis singgung: y = 2x + 5 dan y = 2x - 15. Latihan: cari nilai k agar 3x + 4y = k menyinggung x² + y² = 25 (k = ±25).</p>

  <h4>Batas Cakupan</h4>
  <p>Metode jarak garis ke pusat terbatas pada garis bergradien real m terhingga; garis vertikal x = k dibahas pada subbab D.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan langsung rumus jarak titik ke garis dari Buku 11 dan menyiapkannya untuk penurunan rumus cepat di subbab B–C. Sumber: Lehmann, C. H. (1942), Analytic Geometry, Bab IV hlm. 108–109.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa tanda nilai mutlak |ma - b + c| ketika menyelesaikan persamaan jarak, sehingga kehilangan garis singgung kedua.</p>

  </details>

  <details>
  <summary><h3>B. Garis singgung bergradien m di pusat asal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan dan menggunakan rumus y = mx ± r√(1 + m²) untuk lingkaran x² + y² = r² secara tepat beserta koordinat kedua titik singgungnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan y = mx ± r√(1 + m²) dari |c|/√(m² + 1) = r maupun dari Δ = 0</li>
    <li>Makna tanda ± yang merepresentasikan dua garis singgung sejajar berlawanan sisi</li>
    <li>Menentukan koordinat titik singgung (±mr/√(1+m²), ∓r/√(1+m²))</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk lingkaran x² + y² = r² dan gradien real m yang diberikan, terdapat tepat dua garis singgung sejajar bergradien m dengan persamaan y = mx ± r√(1 + m²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Identifikasi jari-jari r dari x² + y² = r² dan gradien m.</li>
    <li>Hitung faktor √(1 + m²) dan kalikan dengan r.</li>
    <li>Tulis kedua garis: g1: y = mx + r√(1 + m²) dan g2: y = mx - r√(1 + m²).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Carilah persamaan garis singgung lingkaran x² + y² = 25 yang bergradien m = 3/4. Diperoleh r = 5 dan √(1 + m²) = √(1 + 9/16) = √(25/16) = 5/4. Dengan rumus y = mx ± r√(1 + m²), didapat y = (3/4)x ± 5(5/4) = (3/4)x ± 25/4, atau dalam bentuk implisit 3x - 4y + 25 = 0 dan 3x - 4y - 25 = 0. Titik singgungnya masing-masing (-3, 4) dan (3, -4); cek (-3)² + 4² = 25 dan 3(-3) - 4(4) + 25 = 0, tepat. Latihan: tentukan garis singgung x² + y² = 13 bergradien m = -2/3.</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus y = mx ± r√(1 + m²) hanya berlaku untuk pusat tepat di (0,0); tidak boleh dipakai langsung untuk pusat (a,b) ≠ (0,0).</p>

  <h4>Keterkaitan</h4>
  <p>Menurunkan formula cepat yang langsung digeneralisasi ke pusat (a,b) pada subbab berikutnya. Sumber: Kindle, J. H. (1950), Schaum's Outline of Plane and Solid Analytic Geometry, Bab 4 hlm. 40.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menuliskan akar menjadi √(1 - m²) atau lupa mengakarkan 1 + m², serta memaksa memakai rumus pusat asal pada lingkaran berpusat di (a,b).</p>

  </details>

  <details>
  <summary><h3>C. Dua kemungkinan garis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggeneralisasi rumus garis singgung bergradien m untuk pusat sembarang (a,b) menjadi (y - b) = m(x - a) ± r√(1 + m²) melalui translasi sumbu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penerapan translasi x' = x - a, y' = y - b pada y' = mx' ± r√(1 + m²)</li>
    <li>Identifikasi dua garis paralel yang mengapit lingkaran di kedua sisi pusat</li>
    <li>Penentuan intersep sumbu Y dari kedua garis hasil penjabaran</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk lingkaran (x - a)² + (y - b)² = r² dengan gradien m ∈ R, pasangan garis singgungnya dinyatakan oleh y - b = m(x - a) ± r√(1 + m²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tentukan pusat (a,b) dan jari-jari r dari persamaan lingkaran.</li>
    <li>Substitusikan a, b, r, dan m ke y - b = m(x - a) ± r√(1 + m²).</li>
    <li>Uraikan masing-masing tanda + dan - menjadi dua persamaan linear terpisah.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Tentukan persamaan garis singgung lingkaran x² + y² - 4x + 6y - 3 = 0 yang bergradien m = -1. Ubah dahulu ke bentuk baku: (x - 2)² + (y + 3)² = 16, sehingga pusat P(2, -3) dan r = 4. Hitung r√(1 + m²) = 4√(1 + (-1)²) = 4√2. Substitusi ke rumus memberi y - (-3) = -1(x - 2) ± 4√2, yakni y + 3 = -x + 2 ± 4√2, sehingga diperoleh dua garis: x + y + 1 - 4√2 = 0 dan x + y + 1 + 4√2 = 0. Verifikasi jarak pusat (2, -3) ke garis pertama: |2 - 3 + 1 - 4√2|/√2 = 4√2/√2 = 4 = r, valid. Latihan: tentukan garis singgung (x + 3)² + (y - 1)² = 10 bergradien m = 3.</p>

  <h4>Batas Cakupan</h4>
  <p>Jika persamaan lingkaran berbentuk umum, konversi ke pusat (a,b) dan r adalah langkah pendahulu yang wajib.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan rumus translasi dari Bab 2 ke dalam konstruksi garis singgung dan menjadi dasar menentukan kedudukan garis sejajar di Bab 12. Sumber: Fuller, G., &amp; Tarwater, D. (1992), Analytic Geometry, Bab 2.2 hlm. 63.</p>

  <h4>Kesalahan umum</h4>
  <p>Menuliskan y - b = mx ± r√(1 + m²) tanpa menggeser x menjadi (x - a), sehingga mengabaikan komponen absis pusat a.</p>

  </details>

  <details>
  <summary><h3>D. Menyusun persamaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun garis singgung yang sejajar atau tegak lurus dengan suatu garis acuan Ax + By + C = 0, termasuk kasus garis singgung vertikal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menentukan gradien m dari garis acuan yang sejajar (m1 = m2) atau tegak lurus (m1·m2 = -1)</li>
    <li>Penanganan garis acuan horizontal (y = k) dan garis acuan vertikal (x = k) yang tegak lurusnya bergradien tak terdefinisi</li>
    <li>Uji kecocokan hasil dengan dua syarat: hubungan gradien dan jarak ke pusat = r</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Garis singgung sejajar garis ax + by + c = 0 berbentuk ax + by + k = 0 dengan |a·x_p + b·y_p + k|/√(a² + b²) = r, sedangkan yang tegak lurus berbentuk bx - ay + k = 0 dengan jarak yang sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Ekstrak vektor arah/normal dari garis acuan ax + by + c = 0.</li>
    <li>Jika b ≠ 0 dan diminta sejajar: m = -a/b; jika diminta tegak lurus dan a ≠ 0: m = b/a.</li>
    <li>Jika garis singgung vertikal (tegak lurus sumbu X atau garis horizontal): persamaannya langsung x = x_p ± r.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Carilah persamaan garis singgung lingkaran (x - 4)² + (y - 1)² = 9 yang tegak lurus terhadap garis 5x - 12y + 7 = 0. Gradien garis acuan adalah m1 = 5/12, sehingga garis singgung yang tegak lurus memiliki m2 = -12/5. Dengan pusat (4, 1) dan r = 3, hitung r√(1 + m2²) = 3√(1 + 144/25) = 3(13/5) = 39/5. Persamaannya: y - 1 = (-12/5)(x - 4) ± 39/5. Kalikan 5: 5y - 5 = -12x + 48 ± 39, menghasilkan 12x + 5y - 92 = 0 dan 12x + 5y - 14 = 0. Bandingkan dengan garis singgung yang tegak lurus garis horizontal y = 4: garisnya vertikal yakni x = 4 ± 3, yaitu x = 7 dan x = 1. Latihan: cari garis singgung x² + y² + 2x - 6y + 5 = 0 yang sejajar garis 2x - y + 9 = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sudut lancip sembarang selain sejajar (0°) dan tegak lurus (90°) terhadap garis acuan.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan konsep pasangan garis sejajar/tegak lurus dari Buku 11 dengan metode jarak ke pusat. Sumber: Riddle, D. F. (1996), Analytic Geometry, Bab 4.1 hlm. 143–144.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksakan rumus y - b = m(x - a) ± r√(1 + m²) saat garis singgung ternyata vertikal (sejajar sumbu Y), yang seharusnya langsung ditulis x = a ± r.</p>

  </details>

  <details>
  <summary><h3>E. Contoh jalan menyentuh taman</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan persoalan pemodelan jalan lurus atau lintasan tangensial berarah tertentu yang menyentuh batas taman berbentuk lingkaran pada bidang peta koordinat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemodelan batas taman bundar sebagai persamaan lingkaran dan arah jalan sebagai gradien m</li>
    <li>Pemilihan satu dari dua garis singgung berdasarkan syarat kuadran atau posisi melewati sisi tertentu</li>
    <li>Penentuan titik singgung sebagai koordinat gerbang atau titik kontak jalan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam masalah tata letak koordinat, pemilihan satu garis singgung dari pasangan sejajar ditentukan oleh pertidaksamaan sisi (misalnya memotong sumbu Y positif atau lebih dekat ke titik acuan tertentu).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tetapkan pusat taman (a,b), radius R, dan gradien arah jalan m.</li>
    <li>Hitung kedua garis singgung menggunakan y - b = m(x - a) ± R√(1 + m²).</li>
    <li>Seleksi garis yang memenuhi syarat posisi tambahan, lalu cari titik singgungnya melalui garis normal yang tegak lurus.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah taman kota berbentuk lingkaran berpusat di P(3, 2) berjari-jari 50 meter (1 satuan = 10 m, sehingga r = 5, persamaan (x - 3)² + (y - 2)² = 25). Jalan lurus dibangun dengan gradien m = 4/3 dan disyaratkan berada di sisi atas-kiri taman (memotong sumbu Y di atas titik (0, 2)). Rumus memberi y - 2 = (4/3)(x - 3) ± 5√(1 + 16/9) = (4/3)(x - 3) ± 25/3. Untuk tanda +: y = (4/3)x - 2 + 25/3 = (4/3)x + 19/3 (memotong sumbu Y di y = 6,33 lebih dari 2, memenuhi). Untuk tanda -: y = (4/3)x - 31/3 (di sisi bawah-kanan, ditolak). Titik singgung jalan adalah perpotongan y = (4/3)x + 19/3 dan garis normal y - 2 = (-3/4)(x - 3), menghasilkan (-1, 5). Latihan: tentukan koordinat titik kontak jika jalan bergradien m = -3/4 di sisi kanan taman.</p>

  <h4>Batas Cakupan</h4>
  <p>Permukaan jalan dimodelkan sebagai garis lurus berketebalan nol dan taman sebagai lingkaran ideal pada bidang datar.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi contoh pemodelan spasial yang mempersiapkan aplikasi radar dan sinyal pada Bab 17–18. Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), Precalculus: Mathematics for Calculus, Bab 1.8 hlm. 96.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyajikan kedua persamaan garis sebagai jawaban akhir tanpa menyaring syarat posisi fisik yang diminta soal.</p>

  </details>

  <details>
  <summary><h3>F. Jarak garis ke pusat dan verifikasi titik singgung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan koordinat titik singgung tepat dari garis singgung bergradien m yang telah ditemukan dan memverifikasi jarak pusat ke garis sama dengan jari-jari.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyusun garis normal melalui pusat P(a,b) dengan gradien -1/m</li>
    <li>Memotongkan garis singgung dan garis normal untuk menemukan titik singgung T</li>
    <li>Verifikasi bahwa T memenuhi persamaan lingkaran sekaligus persamaan garis singgung</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik singgung T pada garis singgung bergradien m ≠ 0 adalah proyeksi ortogonal pusat P(a,b) ke garis singgung tersebut, yakni perpotongan dengan garis normal y - b = (-1/m)(x - a).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Susun persamaan garis normal melalui P(a,b) bergradien m_n = -1/m (bila m ≠ 0).</li>
    <li>Selesaikan sistem dua persamaan linear antara garis singgung dan garis normal.</li>
    <li>Uji titik T yang diperoleh ke persamaan lingkaran (x - a)² + (y - b)² = r².</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari Bab 7A untuk lingkaran (x - 1)² + (y + 3)² = 20 (pusat P(1, -3), r = 2√5) dan garis singgung y = 2x + 5, tentukan titik singgungnya. Gradien garis singgung adalah m = 2, sehingga garis normal melalui P(1, -3) memiliki gradien m_n = -1/2: y + 3 = (-1/2)(x - 1) → y = -½x - 5/2. Potongkan dengan y = 2x + 5: 2x + 5 = -½x - 5/2 → (5/2)x = -15/2 → x = -3, dan y = 2(-3) + 5 = -1. Jadi titik singgungnya T(-3, -1). Cek ke lingkaran: (-3 - 1)² + (-1 + 3)² = 16 + 4 = 20, tepat! Latihan: tentukan koordinat titik singgung pada garis kedua y = 2x - 15 (hasil: (5, -5)).</p>

  <h4>Batas Cakupan</h4>
  <p>Jika m = 0 (garis singgung horizontal y = b ± r), titik singgungnya langsung (a, b ± r) tanpa perlu menyelesaikan sistem linear.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 dengan menghubungkan kembali rumus jarak ke pusat dengan titik singgung eksak pada Bab 6. Sumber: Thomas, G. B., Weir, M. D., &amp; Hass, J. (2014), Thomas' Calculus, Bab 1.2 hlm. 17–18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyubstitusikan garis singgung langsung ke persamaan kuadrat lingkaran yang berisiko salah hitung aljabar kuadrat, padahal memotongkan dengan garis normal jauh lebih sederhana karena linear.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Garis singgung dari titik luar</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas konstruksi sepasang garis singgung yang ditarik dari titik eksterior P(x1,y1), baik melalui syarat jarak ke pusat, metode garis kutub (polar), panjang segmen singgung, maupun kasus garis singgung vertikal.</p>

  <details>
  <summary><h3>A. Panjang singgung dari titik luar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung panjang segmen garis singgung dari titik eksterior T(x1,y1) ke titik singgung S pada lingkaran menggunakan teorema Pythagoras.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembentukan segitiga siku-siku PST dengan sudut siku-siku di titik singgung S</li>
    <li>Penurunan panjang segmen singgung d_s = √((x1 - a)² + (y1 - b)² - r²)</li>
    <li>Kesamaan panjang kedua segmen garis singgung TS1 = TS2 dari titik luar yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk titik luar T(x1, y1) dengan L(x1, y1) lebih dari 0 terhadap lingkaran L: x² + y² + Ax + By + C = 0, panjang ruas garis singgung dari T ke titik singgung S adalah TS = √(x1² + y1² + Ax1 + By1 + C).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Pastikan titik T(x1, y1) berada di luar lingkaran (L(x1, y1) lebih dari 0).</li>
    <li>Pada bentuk baku: TS = √((x1 - a)² + (y1 - b)² - r²).</li>
    <li>Pada bentuk umum terstandardisasi: TS = √(x1² + y1² + Ax1 + By1 + C).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung panjang garis singgung yang ditarik dari titik T(7, 5) ke lingkaran x² + y² - 2x + 4y - 20 = 0. Pertama uji posisi T: L(7, 5) = 7² + 5² - 2(7) + 4(5) - 20 = 49 + 25 - 14 + 20 - 20 = 60 lebih dari 0, jadi T di luar lingkaran. Panjang segmen singgungnya adalah TS = √60 = 2√15 satuan. Verifikasi dengan pusat P(1, -2) dan r² = 1 + 4 + 20 = 25 (r = 5): jarak TP² = (7 - 1)² + (5 - (-2))² = 36 + 49 = 85; oleh Pythagoras TS = √(TP² - r²) = √(85 - 25) = √60 = 2√15, konsisten. Latihan: tentukan panjang segmen singgung dari (-4, 3) ke x² + y² = 9.</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus hanya bermakna real jika T di luar lingkaran; jika T di dalam lingkaran nilai di bawah akar negatif.</p>

  <h4>Keterkaitan</h4>
  <p>Nilai TS² = L(x1, y1) ini merupakan definisi langsung kuasa titik eksterior yang dibahas menyeluruh di Bab 9. Sumber: Kindle, J. H. (1950), Schaum's Outline of Plane and Solid Analytic Geometry, Bab 4 hlm. 41.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengurangkan r alih-alih r² di dalam tanda akar (menulis √(TP² - r)), atau lupa memeriksa apakah koefisien x² dan y² sudah 1 pada bentuk umum.</p>

  </details>

  <details>
  <summary><h3>B. Menentukan gradien dari titik luar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan persamaan kedua garis singgung dari titik luar T(x1,y1) dengan memisalkan y - y1 = m(x - x1) dan mengenakan syarat jarak ke pusat sama dengan r.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyusunan berkas garis melalui T(x1,y1) berbentuk mx - y + (y1 - mx1) = 0</li>
    <li>Persamaan kuadrat dalam m dari syarat |m(a - x1) - (b - y1)|/√(m² + 1) = r</li>
    <li>Interpretasi bila koefisien m² menjadi nol (munculnya satu garis singgung vertikal)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Garis yang melalui titik luar T(x1, y1) bergradien m memiliki persamaan mx - y + (y1 - mx1) = 0 dan menyinggung lingkaran berpusat P(a,b) berjari-jari r jika |m(a - x1) + (y1 - b)| = r√(m² + 1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tulis persamaan garis sementara: y - y1 = m(x - x1), ubah ke mx - y + (y1 - mx1) = 0.</li>
    <li>Terapkan syarat jarak P(a,b) ke garis = r dan kuadratkan kedua ruas menjadi persamaan kuadrat dalam m.</li>
    <li>Jika diperoleh dua akar m1, m2, substitusikan ke y - y1 = m(x - x1); jika hanya satu akar m1, periksa garis vertikal x = x1.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Carilah persamaan garis singgung lingkaran x² + y² = 10 yang ditarik dari titik T(4, 2). Cek posisi T: 4² + 2² = 20 lebih dari 10 (di luar). Misalkan garis: y - 2 = m(x - 4) → mx - y + (2 - 4m) = 0. Jarak O(0,0) ke garis = √10 memberi |2 - 4m|/√(m² + 1) = √10. Kuadratkan: (2 - 4m)² = 10(m² + 1) → 4 - 16m + 16m² = 10m² + 10 → 6m² - 16m - 6 = 0 → 3m² - 8m - 3 = 0. Faktorkan: (3m + 1)(m - 3) = 0, sehingga m = -1/3 atau m = 3. Kedua garis singgungnya adalah y - 2 = (-1/3)(x - 4) (atau x + 3y - 10 = 0) dan y - 2 = 3(x - 4) (atau 3x - y - 10 = 0). Latihan: tentukan kedua garis singgung (x - 1)² + (y - 2)² = 5 dari titik (4, 3).</p>

  <h4>Batas Cakupan</h4>
  <p>Metode ini selalu menghasilkan persamaan kuadrat paling tinggi derajat dua untuk m; kasus koefisien m² nol dibahas khusus di subbab E.</p>

  <h4>Keterkaitan</h4>
  <p>Memanfaatkan rumus jarak titik ke garis dari Buku 11 dan teknik penyusunan berkas garis melalui satu titik. Sumber: Lehmann, C. H. (1942), Analytic Geometry, Bab IV hlm. 110.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira hanya ada satu garis singgung ketika persamaan kuadrat dalam m tereduksi menjadi persamaan linear (mengabaikan garis vertikal x = x1).</p>

  </details>

  <details>
  <summary><h3>C. Menentukan dua garis singgung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kedua garis singgung dari titik luar T(x1,y1) menggunakan garis kutub (polar) dan tali busur singgung yang memotong lingkaran di dua titik singgung.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep garis kutub (polar): x1·x + y1·y = r² atau (x1 - a)(x - a) + (y1 - b)(y - b) = r² untuk T di luar lingkaran</li>
    <li>Pembuktian bahwa garis kutub melewati kedua titik singgung S1 dan S2 (tali busur singgung)</li>
    <li>Langkah memotongkan garis kutub dengan lingkaran lalu menyusun garis singgung di S1 dan S2</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk titik luar T(x1, y1), persamaan bagi adil (x1 - a)(x - a) + (y1 - b)(y - b) = r² mendefinisikan garis kutub (polar) yang berimpit dengan tali busur penghubung kedua titik singgung S1 dan S2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Susun persamaan garis kutub dari T(x1, y1) terhadap lingkaran menggunakan rumus bagi adil.</li>
    <li>Cari dua titik potong S1 dan S2 antara garis kutub dan lingkaran dengan substitusi.</li>
    <li>Susun persamaan garis melalui T dan S1 serta garis melalui T dan S2 (atau rumus bagi adil di S1 dan S2).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Gunakan metode garis kutub untuk mencari kedua garis singgung lingkaran x² + y² = 25 dari titik T(7, 1). Garis kutubnya adalah 7x + y = 25, sehingga y = 25 - 7x. Substitusikan ke lingkaran: x² + (25 - 7x)² = 25 → 50x² - 350x + 600 = 0 → x² - 7x + 12 = 0 → (x - 3)(x - 4) = 0. Diperoleh dua titik singgung: untuk x = 3 → y = 4, yaitu S1(3, 4); untuk x = 4 → y = -3, yaitu S2(4, -3). Persamaan garis singgung di S1 dan S2 dengan rumus bagi adil adalah 3x + 4y = 25 dan 4x - 3y = 25. Keduanya melewati T(7,1): 3(7)+4(1)=25 dan 4(7)-3(1)=25. Latihan: gunakan metode garis kutub pada x² + y² = 13 dari T(5, 1).</p>

  <h4>Batas Cakupan</h4>
  <p>Metode garis kutub juga berlaku untuk irisan kerucut lain di Buku 13, namun pembahasannya di sini dibatasi pada lingkaran.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan kesatuan aljabar antara rumus bagi adil di Bab 6 dan perpotongan garis-lingkaran di Bab 12. Sumber: Salmon, G. (1879/2005), A Treatise on Conic Sections, Bab VI hlm. 93–95.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira persamaan garis kutub 7x + y = 25 itu sendiri adalah garis singgungnya, padahal ia adalah garis yang menghubungkan kedua titik singgung.</p>

  </details>

  <details>
  <summary><h3>D. Contoh dua tali penarik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung sudut antara dua garis singgung dari titik luar, panjang tali busur singgung S1S2, serta luas layang-layang singgung PS1TS2.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Geometri layang-layang siku-siku PS1TS2 dengan ∠PS1T = ∠PS2T = 90°</li>
    <li>Menentukan sudut θ antara dua garis singgung via sin(θ/2) = r / PT atau tan(θ/2) = r / TS</li>
    <li>Luas layang-layang PS1TS2 = r · TS dan panjang tali busur singgung S1S2 = (2·r·TS) / PT</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Layang-layang singgung PS1TS2 dibentuk oleh pusat P, titik luar T, dan dua titik singgung S1, S2; segmen PT menjadi sumbu simetri dan tali busur S1S2 tegak lurus terhadap PT.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung PT = √((x1 - a)² + (y1 - b)²) dan panjang segmen singgung TS = √(PT² - r²).</li>
    <li>Luas layang-layang PS1TS2 = 2 × (½ · r · TS) = r · TS.</li>
    <li>Panjang tali busur singgung S1S2 = (2 · r · TS) / PT dan sudut apit dua garis singgung memenuhi tan(θ/2) = r / TS.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua tali penarik lurus dipasang dari tiang tambat T(10, 0) menyinggung tangki bundar x² + y² = 36 (pusat P(0,0), r = 6). Jarak PT = 10, sehingga panjang masing-masing tali penarik TS = √(10² - 6²) = √64 = 8 meter. Luas layang-layang PS1TS2 = r · TS = 6 × 8 = 48 satuan luas. Karena dua kali luas layang-layang sama dengan hasil kali diagonalnya (PT · S1S2), diperoleh S1S2 = (2 × 48)/10 = 9,6 meter. Sudut antara kedua tali penarik memenuhi tan(θ/2) = 6/8 = 3/4, sehingga sin θ = 2(3/5)(4/5) = 24/25 (θ ≈ 73,74°). Latihan: hitung luas layang-layang singgung dari titik (5, 5) ke lingkaran x² + y² = 10.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis sudut dibatasi pada satu titik luar dan satu lingkaran; tidak membahas sudut antara dua garis singgung persekutuan dua lingkaran (Bab 11).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan geometri analitik koordinat dengan sifat segitiga siku-siku klasik dan fungsi trigonometri sudut ganda. Sumber: Posamentier, A. S., &amp; Salkind, C. T. (1996), Challenging Problems in Geometry, Bab 1 hlm. 45–47.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan panjang PT sebagai panjang tali singgung TS, atau keliru menulis sin(θ/2) = r/TS padahal r adalah sisi depan dan TS adalah sisi samping sehingga r/TS = tan(θ/2).</p>

  </details>

  <details>
  <summary><h3>E. Contoh titik jauh di luar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menangani kasus khusus titik luar T(x1,y1) di mana salah satu garis singgungnya vertikal (gradien tak terdefinisi) saat diselesaikan dengan metode gradien.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ciri khas titik luar sejajar secara vertikal dengan titik ekstrem kiri/kanan lingkaran (|x1 - a| = r)</li>
    <li>Hilangnya suku m² pada persamaan kuadrat gradien sehingga hanya muncul satu nilai m</li>
    <li>Mengapa garis vertikal x = x1 selalu harus diuji secara eksplisit saat akar m hanya satu</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Apabila absis titik luar T(x1, y1) memenuhi |x1 - a| = r sementara |y1 - b| lebih dari 0, maka salah satu dari dua garis singgung dari T adalah garis vertikal x = x1 yang tidak memiliki gradien terhingga m.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Periksa terlebih dahulu apakah |x1 - a| = r; jika ya, x = x1 pasti merupakan salah satu garis singgung.</li>
    <li>Dalam metode gradien |m(a - x1) + (y1 - b)| = r√(m² + 1), suku m² akan saling menghilangkan karena (a - x1)² = r².</li>
    <li>Selesaikan persamaan linear sisa untuk memperoleh gradien garis singgung kedua.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Tentukan kedua garis singgung lingkaran (x - 2)² + (y - 1)² = 9 dari titik T(5, 7). Di sini pusat P(2, 1) dan r = 3. Perhatikan bahwa T berada di luar karena (5 - 2)² + (7 - 1)² = 9 + 36 = 45 lebih dari 9. Dengan memisalkan y - 7 = m(x - 5) atau mx - y + (7 - 5m) = 0, syarat jarak ke (2, 1) = 3 memberi |2m - 1 + 7 - 5m|/√(m² + 1) = 3, yaitu |6 - 3m| = 3√(m² + 1). Kuadratkan: 36 - 36m + 9m² = 9m² + 9 → 36 - 36m = 9 → 36m = 27 → m = 3/4. Mengapa hanya satu nilai m? Karena x1 - a = 5 - 2 = 3 = r! Garis singgung kedua adalah garis vertikal x = 5, sedangkan garis pertama adalah y - 7 = (3/4)(x - 5) atau 3x - 4y + 13 = 0. Latihan: cari kedua garis singgung (x + 1)² + (y - 3)² = 16 dari titik (-5, -2).</p>

  <h4>Batas Cakupan</h4>
  <p>Menjelaskan lengkap jebakan aljabar gradien tak terhingga pada garis singgung vertikal untuk menghindari hilangnya solusi kedua.</p>

  <h4>Keterkaitan</h4>
  <p>Menyelesaikan teka-teki klasik metode gradien sekaligus mengonfirmasi keunggulan metode garis kutub (subbab C) yang tidak pernah kehilangan garis vertikal. Sumber: Fuller, G., &amp; Tarwater, D. (1992), Analytic Geometry, Bab 2.2 hlm. 64.</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan hanya satu garis singgung (3x - 4y + 13 = 0) karena persamaan kuadrat dalam m menyusut menjadi persamaan linear, padahal dari titik luar selalu ada tepat dua garis singgung.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Kuasa titik terhadap lingkaran</h2></summary>

<p><strong>Catatan:</strong> Bab ini merumuskan kuasa titik terhadap lingkaran K(T) = d² - r², membuktikan invariansi hasil kali segmen garis potong, serta menghubungkannya dengan panjang garis singgung dan bentuk umum.</p>

  <details>
  <summary><h3>A. Definisi kuasa titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan kuasa titik T(x1,y1) terhadap lingkaran L(P,r) sebagai K(T) = TP² - r² dan membuktikan kesamaannya dengan hasil kali ruas garis sekan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi aljabar dan geometris kuasa titik K(T) = d² - r²</li>
    <li>Teorema Sekan-Sekan: TA · TB = konstan untuk setiap garis potong yang melalui T</li>
    <li>Penurunan K(T) = TA · TB pada garis khusus yang melewati pusat P</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kuasa titik T terhadap lingkaran berpusat P dengan jari-jari r adalah bilangan real K(T) = PT² - r², di mana PT adalah jarak titik T ke pusat P.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung kuadrat jarak PT² = (x1 - a)² + (y1 - b)².</li>
    <li>Kurangkan dengan r²: K(T) = PT² - r².</li>
    <li>Untuk garis melalui T yang memotong lingkaran di A dan B, berlaku hasil kali berarah TA · TB = K(T).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Diketahui lingkaran berpusat di P(3, -1) dengan jari-jari r = 4, dan titik T(8, 11). Hitung kuasa titik T terhadap lingkaran tersebut. Jarak kuadrat PT² = (8 - 3)² + (11 - (-1))² = 5² + 12² = 25 + 144 = 169. Maka kuasa titik T adalah K(T) = 169 - 4² = 169 - 16 = 153. Jika sebuah garis melalui T memotong lingkaran di A dan B dengan TA = 9, maka menurut teorema kuasa titik, TB = 153 / 9 = 17, sehingga panjang tali busur AB = 17 - 9 = 8 satuan. Latihan: tentukan kuasa titik (-2, 4) terhadap lingkaran berpusat (1, 0) berjari-jari 6.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan kuasa titik dibatasi pada lingkaran di bidang Euklides dua dimensi (R²), tidak mencakup kuasa titik terhadap bola di R³.</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan landasan teoretis bagi garis kuasa dua lingkaran (Bab 10) dan titik kuasa tiga lingkaran. Sumber: Coxeter, H. S. M., &amp; Greitzer, S. L. (1967), Geometry Revisited, Bab 2.1 hlm. 27–30.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap nilai kuasa titik bergantung pada kemiringan garis potong yang ditarik dari T, padahal nilai TA · TB selalu invarian (konstan) untuk segala arah garis.</p>

  </details>

  <details>
  <summary><h3>B. Nilai kuasa di dalam dan luar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menafsirkan tanda nilai kuasa titik (positif, nol, negatif) terhadap kedudukan titik di luar, pada, atau di dalam lingkaran serta nilai minimumnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>K(T) lebih dari 0 jika dan hanya jika T di luar lingkaran</li>
    <li>K(T) = 0 jika dan hanya jika T tepat pada keliling lingkaran</li>
    <li>K(T) kurang dari 0 jika dan hanya jika T di dalam lingkaran dengan batas bawah -r²</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tanda kuasa titik K(T) = PT² - r² merupakan fungsi posisi: positif pada eksterior, nol pada keliling, dan negatif pada interior dengan interval nilai [-r², +∞).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>K(T) lebih dari 0 ⟺ PT lebih dari r (titik di luar lingkaran).</li>
    <li>K(T) = 0 ⟺ PT = r (titik pada lingkaran).</li>
    <li>-r² ≤ K(T) kurang dari 0 ⟺ 0 ≤ PT kurang dari r (titik di dalam lingkaran).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan lingkaran (x - 1)² + (y + 2)² = 36 (pusat P(1, -2), r = 6). Evaluasi tiga titik: A(7, 6) memiliki K(A) = (7-1)² + (6+2)² - 36 = 36 + 64 - 36 = 64 lebih dari 0 (di luar); B(1, 4) memiliki K(B) = 0² + 6² - 36 = 0 (tepat pada lingkaran); C(3, -1) memiliki K(C) = 2² + 1² - 36 = -31 kurang dari 0 (di dalam). Nilai kuasa terkecil yang mungkin terjadi adalah di pusat P(1, -2) yaitu K(P) = 0 - 36 = -36 = -r². Latihan: tentukan apakah ada titik yang memiliki kuasa -40 terhadap lingkaran tersebut (tidak ada karena -40 kurang dari -36).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membandingkan kuasa terhadap dua lingkaran berbeda (itu topik garis kuasa pada Bab 10).</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan uji posisi titik di Bab 5 dalam satu fungsi skalar tunggal K(T) yang kontinu. Sumber: Posamentier, A. S., &amp; Salkind, C. T. (1996), Challenging Problems in Geometry, Bab 1 hlm. 49.</p>

  <h4>Kesalahan umum</h4>
  <p>Berpikir kuasa titik bisa bernilai negatif tak terbatas; kenyataannya nilai kuasa memiliki batas minimum mutlak sebesar -r².</p>

  </details>

  <details>
  <summary><h3>C. Kuasa pada garis potong</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan hubungan kuasa titik terhadap perpotongan dua tali busur di dalam lingkaran (TA · TB = TC · TD) dan garis singgung-sekan di luar lingkaran (TS² = TA · TB).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus T di dalam: TA · TB = r² - PT² = |K(T)|</li>
    <li>Kasus T di luar: TS² = TA · TB = K(T)</li>
    <li>Menentukan panjang tali busur atau jarak titik potong pada tali busur dalam sistem koordinat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk dua tali busur AB dan CD yang berpotongan di T di dalam lingkaran, berlaku TA · TB = TC · TD = -K(T); sedangkan dari titik luar T dengan garis singgung TS dan sekan TAB berlaku TS² = TA · TB = K(T).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Jika T di dalam lingkaran dan garis melalui T memotong lingkaran di A, B: hitung |K(T)| = r² - PT², lalu TA · TB = |K(T)|.</li>
    <li>Jika T di luar lingkaran dengan garis singgung S dan sekan A, B: TS² = TA · TB = K(T).</li>
    <li>Tali busur terpendek melalui titik dalam T tegak lurus terhadap diameter PT dan panjangnya 2√|K(T)|.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Titik T(2, 1) terletak di dalam lingkaran x² + y² = 25 (r = 5). Kuasa titik T adalah K(T) = 2² + 1² - 25 = -20, sehingga |K(T)| = 20. Setiap tali busur AB yang melewati T(2,1) memenuhi TA · TB = 20. Jika satu tali busur terbagi dengan TA = 4, maka TB = 20/4 = 5 (panjang tali busur 9). Tali busur terpendek yang melalui T(2,1) terbagi dua sama panjang oleh T dengan TA = TB = √20 = 2√5, sehingga panjang minimumnya adalah 4√5. Sebaliknya, dari titik luar U(10, 0), garis singgung memiliki TS² = K(U) = 100 - 25 = 75, sehingga setiap sekan UAB memenuhi UA · UB = 75. Latihan: cari panjang tali busur terpendek melalui (1, -1) pada lingkaran (x - 2)² + (y + 3)² = 16.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis tali busur terpendek/terpanjang hanya bergantung pada jarak pusat ke tali busur tanpa memakai kalkulus optimasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan geometri sintetik tali busur dengan koordinat Cartesius serta menjadi dasar panjang garis singgung persekutuan dan tali busur di Bab 12. Sumber: Coxeter, H. S. M., &amp; Greitzer, S. L. (1967), Geometry Revisited, Bab 2.1 hlm. 28–29.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan TA · TB menjadi bernilai positif tanpa tanda minus saat menyamakannya dengan K(T) di dalam lingkaran; secara aljabar TA dan TB berlawanan arah sehingga hasil kali berarahnya negatif = K(T).</p>

  </details>

  <details>
  <summary><h3>D. Contoh perhitungan kuasa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kuasa titik langsung menggunakan bentuk umum L(x,y) = x² + y² + Ax + By + C beserta syarat normalisasi koefisien kuadratik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembuktian K(x1, y1) = x1² + y1² + Ax1 + By1 + C dengan melengkapkan kuadrat</li>
    <li>Kewajiban membagi koefisien k pada kx² + ky² + Dx + Ey + F = 0 sebelum substitusi</li>
    <li>Perhitungan kuasa suatu titik terhadap dua lingkaran berbeda</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk lingkaran dalam bentuk umum terstandardisasi L(x,y) = x² + y² + Ax + By + C = 0, kuasa titik T(x1, y1) terhadap L adalah K(T) = L(x1, y1) = x1² + y1² + Ax1 + By1 + C.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Pastikan persamaan lingkaran memiliki koefisien x² dan y² sama dengan +1.</li>
    <li>Substitusikan x = x1 dan y = y1 ke ruas kiri bentuk umum.</li>
    <li>Hasil numerik tersebut adalah kuasa titik K(T) tanpa perlu mencari pusat dan jari-jari terlebih dahulu.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung kuasa titik T(-2, 3) terhadap lingkaran 2x² + 2y² - 8x + 12y - 14 = 0. Langkah wajib pertama adalah membagi persamaan dengan 2 sehingga menjadi bentuk terstandardisasi: x² + y² - 4x + 6y - 7 = 0. Sekarang substitusikan T(-2, 3): K(T) = (-2)² + 3² - 4(-2) + 6(3) - 7 = 4 + 9 + 8 + 18 - 7 = 32. Karena 32 lebih dari 0, T berada di luar lingkaran dan panjang garis singgungnya √32 = 4√2. Bila lupa membagi 2, hasilnya keliru menjadi 64! Latihan: hitung kuasa titik (1, -4) terhadap 3x² + 3y² + 6x - 12y + 3 = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku bila persamaan sudah dinormalisasi menjadi +1(x² + y²); jika tandanya -1 atau koefisiennya bukan 1, nilai skalarnya terskala oleh faktor koefisien.</p>

  <h4>Keterkaitan</h4>
  <p>Normalisasi koefisien sebelum evaluasi L(x1, y1) ini adalah syarat mutlak saat mengurangkan L1 - L2 = 0 untuk garis kuasa di Bab 10. Sumber: Lehmann, C. H. (1942), Analytic Geometry, Bab IV hlm. 112.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menyubstitusikan (x1, y1) ke persamaan 2x² + 2y² + ... tanpa menormalisasi koefisien menjadi 1, menghasilkan kuasa yang salah sebesar faktor pengali.</p>

  </details>

  <details>
  <summary><h3>E. Kuasa titik di pusat lingkaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis sifat ekstrem kuasa titik di pusat lingkaran P(a,b), nilai kuadrat jari-jari dari kuasa pusat, serta masalah variasi kuasa titik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi K(P) = -r² tepat di pusat lingkaran P(a,b)</li>
    <li>Menggunakan nilai K(P) sebagai verifikasi cepat kuadrat jari-jari dari bentuk umum</li>
    <li>Menentukan titik berkuasa tertentu pada suatu garis lurus atau sumbu koordinat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Di titik pusat P(a,b), jarak PT = 0 sehingga kuasa titik mencapai nilai minimum globalnya yakni K(P) = -r², yang selalu bernilai negatif untuk setiap lingkaran nyata.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Substitusi pusat P(-A/2, -B/2) ke bentuk umum menghasilkan L(P) = -r².</li>
    <li>Sebaliknya, r² = -K(P) untuk lingkaran nyata.</li>
    <li>Untuk mencari titik pada sumbu X dengan kuasa bernilai k, set y = 0 lalu selesaikan x² + Ax + C = k.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Diketahui lingkaran L: x² + y² - 10x + 4y + 13 = 0. Pusatnya adalah P(5, -2). Evaluasi L(5, -2) = 25 + 4 - 50 - 8 + 13 = -16. Nilai -16 ini adalah kuasa titik di pusat P, sekaligus mengonfirmasi r² = 16 sehingga r = 4. Selanjutnya, tentukan titik-titik pada sumbu X yang memiliki kuasa 20 terhadap lingkaran L. Set y = 0 dan L(x, 0) = 20: x² - 10x + 13 = 20 → x² - 10x - 7 = 0, memberi x = 5 ± √32 = 5 ± 4√2. Latihan: tentukan koordinat titik pada garis y = x yang memiliki kuasa 0 terhadap x² + y² - 6x - 2y + 2 = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas gradien medan skalar K(x,y) menggunakan kalkulus multivariabel; cukup analisis aljabar pada garis lurus.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bab kuasa titik sekaligus membuka konsep tempat kedudukan titik berkuasa sama pada dua lingkaran di Bab 10. Sumber: Riddle, D. F. (1996), Analytic Geometry, Bab 4.2 hlm. 146.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira kuasa titik di pusat lingkaran adalah 0; nilai 0 hanya terjadi di keliling lingkaran, sedangkan di pusat nilainya adalah -r².</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Garis kuasa dua lingkaran</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan persamaan garis kuasa L1 - L2 = 0 sebagai tempat kedudukan titik berkuasa sama terhadap dua lingkaran, membuktikan ketegaklurusannya terhadap garis sentral, serta menentukan titik kuasa tiga lingkaran.</p>

  <details>
  <summary><h3>A. Titik-titik berkuasa sama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan syarat kesamaan kuasa suatu titik T(x,y) terhadap dua lingkaran tak sepusat L1 dan L2 serta membuktikan bahwa tempat kedudukannya berupa garis lurus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan kesamaan kuasa K1(T) = K2(T) pada bidang koordinat</li>
    <li>Hilangnya suku kuadrat x² dan y² saat kedua bentuk umum terstandardisasi disamakan</li>
    <li>Syarat dua lingkaran tidak sepusat (A1 ≠ A2 atau B1 ≠ B2) agar garis kuasa eksis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Garis kuasa (radical axis) dari dua lingkaran tak sepusat L1 dan L2 adalah tempat kedudukan semua titik P(x,y) di bidang yang memiliki kuasa sama terhadap L1 dan L2: L1(x,y) = L2(x,y).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tuliskan L1: x² + y² + A1x + B1y + C1 = 0 dan L2: x² + y² + A2x + B2y + C2 = 0.</li>
    <li>Samakan K1(x,y) = K2(x,y).</li>
    <li>Eliminasi x² + y² menghasilkan persamaan linear (A1 - A2)x + (B1 - B2)y + (C1 - C2) = 0.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Tentukan persamaan tempat kedudukan titik-titik P(x,y) yang berkuasa sama terhadap L1: x² + y² - 4x + 2y - 4 = 0 dan L2: x² + y² + 6x - 8y + 9 = 0. Samakan kuasa keduanya: x² + y² - 4x + 2y - 4 = x² + y² + 6x - 8y + 9. Suku x² + y² saling meniadakan, menyisakan -10x + 10y - 13 = 0 atau 10x - 10y + 13 = 0. Uji pada titik (0, 1,3): K1(0, 1,3) = 1,69 + 2,6 - 4 = 0,29 dan K2(0, 1,3) = 1,69 - 10,4 + 9 = 0,29, sama persis! Latihan: cari garis kuasa x² + y² = 9 dan (x - 4)² + y² = 1 (hasil: x = 3).</p>

  <h4>Batas Cakupan</h4>
  <p>Jika dua lingkaran sepusat (A1 = A2 dan B1 = B2) dengan jari-jari berbeda (C1 ≠ C2), persamaan menyusut menjadi C1 - C2 = 0 (kontradiksi) sehingga tidak ada garis kuasa.</p>

  <h4>Keterkaitan</h4>
  <p>Menggeneralisasi konsep kuasa satu lingkaran di Bab 9 ke relasi dua lingkaran serta menjadi tulang punggung berkas lingkaran di Bab 14. Sumber: Coxeter, H. S. M., &amp; Greitzer, S. L. (1967), Geometry Revisited, Bab 2.2 hlm. 31–33.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba mencari garis kuasa dari dua lingkaran konsentris dan menyimpulkan garisnya adalah 0 = C1 - C2.</p>

  </details>

  <details>
  <summary><h3>B. Menyusun garis kuasa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun persamaan garis kuasa L1 - L2 = 0 dengan terlebih dahulu menormalisasi koefisien kuadratik kedua lingkaran agar bernilai 1.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah normalisasi L1 dan L2 sebelum pengurangan L1 - L2 = 0</li>
    <li>Penentuan titik kuasa tertentu pada sumbu X, sumbu Y, atau garis lain yang memotong garis kuasa</li>
    <li>Uji kesamaan kuasa pada titik yang dipilih di sepanjang garis kuasa</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila lingkaran diberikan sebagai k1(x² + y²) + D1x + E1y + F1 = 0 dan k2(x² + y²) + D2x + E2y + F2 = 0, garis kuasa wajib disusun setelah membagi masing-masing oleh k1 dan k2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Normalisasi L1 sehingga koefisien x² dan y² menjadi 1.</li>
    <li>Normalisasi L2 sehingga koefisien x² dan y² menjadi 1.</li>
    <li>Kurangkan L1 - L2 = 0 untuk mendapatkan garis kuasa g_k.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Diketahui L1: x² + y² + 2x - 2y - 6 = 0 dan L2: 2x² + 2y² - 24x - 8y + 72 = 0. Bagi L2 dengan 2 terlebih dahulu: L2_norm: x² + y² - 12x - 4y + 36 = 0. Kurangkan L1 - L2_norm = 0: (2 - (-12))x + (-2 - (-4))y + (-6 - 36) = 0 → 14x + 2y - 42 = 0 → 7x + y - 21 = 0. Untuk mencari titik kuasa pada sumbu X (y = 0): 7x = 21 → x = 3, titiknya (3, 0). Kuasa titik (3, 0) terhadap L1 adalah 9 + 0 + 6 - 0 - 6 = 9, dan terhadap L2_norm adalah 9 + 0 - 36 - 0 + 36 = 9, identik! Latihan: cari garis kuasa 3x² + 3y² - 6x + 12y - 9 = 0 dan x² + y² + 4x - 2y + 1 = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengurangan L1 - L2 = 0 tetap menghasilkan garis lurus yang sah meskipun kedua lingkaran tidak berpotongan (terpisah).</p>

  <h4>Keterkaitan</h4>
  <p>Menekankan kembali aturan normalisasi dari Bab 3E dan Bab 9D; tanpa normalisasi, x² dan y² tidak akan tereliminasi dengan benar. Sumber: Lehmann, C. H. (1942), Analytic Geometry, Bab IV hlm. 113–114.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mengurangkan L1 - L2 saat L2 masih memiliki koefisien 2 di depan x² dan y², sehingga suku x² + y² masih tersisa dan keliru menghasilkan lingkaran alih-alih garis lurus.</p>

  </details>

  <details>
  <summary><h3>C. Sifat tegak lurus garis pusat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan secara aljabar bahwa garis kuasa selalu tegak lurus terhadap garis sentral (garis hubung pusat kedua lingkaran) menggunakan hasil kali gradien.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gradien garis sentral m_s = (b2 - b1)/(a2 - a1) = (B1 - B2)/(A1 - A2)</li>
    <li>Gradien garis kuasa m_k = -(A1 - A2)/(B1 - B2)</li>
    <li>Pembuktian m_s · m_k = -1 dan kasus khusus pusat sejajar sumbu koordinat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Garis sentral adalah garis lurus yang menghubungkan pusat P1(a1, b1) dan P2(a2, b2); untuk setiap pasangan lingkaran tak sepusat, garis kuasa selalu tegak lurus terhadap garis sentral.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tentukan pusat P1(-A1/2, -B1/2) dan P2(-A2/2, -B2/2).</li>
    <li>Hitung gradien garis sentral m_s = (-B2/2 + B1/2)/(-A2/2 + A1/2) = (B1 - B2)/(A1 - A2) (jika A1 ≠ A2).</li>
    <li>Hitung gradien garis kuasa dari (A1 - A2)x + (B1 - B2)y + (C1 - C2) = 0 yakni m_k = -(A1 - A2)/(B1 - B2), sehingga m_s · m_k = -1.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan L1: (x - 1)² + (y - 2)² = 4 (pusat P1(1, 2)) dan L2: (x - 5)² + (y - 4)² = 9 (pusat P2(5, 4)). Garis sentral P1P2 memiliki gradien m_s = (4 - 2)/(5 - 1) = 2/4 = 1/2. Jabarkan kedua lingkaran: L1: x² + y² - 2x - 4y + 1 = 0 dan L2: x² + y² - 10x - 8y + 32 = 0. Garis kuasanya L1 - L2 = 0 memberi 8x + 4y - 31 = 0, dengan gradien m_k = -8/4 = -2. Cek perkalian gradien: m_s · m_k = (1/2)(-2) = -1, terbukti tegak lurus! Jika pusat sejajar horizontal (y1 = y2), maka garis kuasa menjadi vertikal (x = konstan). Latihan: buktikan garis kuasa x² + y² - 4x = 0 dan x² + y² + 6y - 7 = 0 tegak lurus garis sentralnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembagian rasio jarak antara perpotongan garis kuasa dan garis sentral secara mendalam selain ketegaklurusannya.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan syarat dua garis tegak lurus dari Buku 11 sebagai alat verifikasi otomatis garis kuasa. Sumber: Kindle, J. H. (1950), Schaum's Outline of Plane and Solid Analytic Geometry, Bab 4 hlm. 42.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menyimpulkan gradien garis sentral dan garis kuasa sama karena hanya melihat komponen selisih A1 - A2 dan B1 - B2 tanpa memperhatikan tanda.</p>

  </details>

  <details>
  <summary><h3>D. Contoh dua lingkaran berpotongan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menafsirkan makna geometris garis kuasa pada tiga konfigurasi kedudukan dua lingkaran: berpotongan, bersinggungan, dan saling lepas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada dua lingkaran berpotongan: garis kuasa adalah perpanjangan tali busur persekutuan</li>
    <li>Pada dua lingkaran bersinggungan: garis kuasa adalah garis singgung persekutuan di titik singgung</li>
    <li>Pada dua lingkaran terpisah: garis kuasa berada di antara keduanya dan memuat titik berpanjang garis singgung sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada dua lingkaran yang berpotongan di titik A dan B, kuasa titik A dan B terhadap kedua lingkaran bernilai 0 = 0, sehingga garis kuasa wajib melewati A dan B sebagai tali busur persekutuan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Susun garis kuasa L1 - L2 = 0.</li>
    <li>Jika L1 dan L2 berpotongan di dua titik, garis kuasa melewati kedua titik potong tersebut.</li>
    <li>Jika L1 dan L2 bersinggungan di satu titik, garis kuasa menyinggung kedua lingkaran tepat di titik singgung itu.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Tinjau dua lingkaran berpotongan L1: x² + y² = 25 dan L2: (x - 4)² + (y - 3)² = 16 (atau x² + y² - 8x - 6y + 9 = 0). Garis kuasanya adalah L1 - L2 = 0 → 8x + 6y - 34 = 0 → 4x + 3y = 17. Substitusi y = (17 - 4x)/3 ke x² + y² = 25 menghasilkan 25x² - 136x + 64 = 0 yang berakar dua titik nyata, keduanya dilalui 4x + 3y = 17. Bandingkan dengan dua lingkaran terpisah x² + y² = 1 dan (x - 6)² + y² = 4: garis kuasanya x = 11/4 = 2,75 yang tidak memotong lingkaran mana pun, namun dari setiap titik pada x = 2,75 panjang garis singgung ke L1 dan L2 sama besar. Latihan: tentukan garis kuasa dua lingkaran bersinggungan luar x² + y² = 4 dan (x - 5)² + y² = 9.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis titik potong secara lengkap (koordinat eksak dan panjang tali busur) dikhususkan pada Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani garis kuasa dengan klasifikasi kedudukan dua lingkaran pada Bab 11 dan metode reduksi titik potong pada Bab 13. Sumber: Coxeter, H. S. M., &amp; Greitzer, S. L. (1967), Geometry Revisited, Bab 2.2 hlm. 32–34.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira garis kuasa hanya ada jika dua lingkaran berpotongan atau bersinggungan; padahal dua lingkaran yang terpisah pun tetap memiliki garis kuasa yang terdefinisi jelas.</p>

  </details>

  <details>
  <summary><h3>E. Contoh dua lingkaran terpisah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan titik kuasa (radical center) dari tiga lingkaran tak segaris pusatnya dan menangani kasus ketika ketiga garis kuasa sejajar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi titik kuasa sebagai perpotongan ketiga garis kuasa L1 - L2 = 0, L2 - L3 = 0, dan L1 - L3 = 0</li>
    <li>Pembuktian bahwa tiga garis kuasa berpotongan di satu titik (konkuren) bila ketiga pusat tidak segaris</li>
    <li>Kasus degenerasi ketika ketiga pusat segaris sehingga garis kuasanya saling sejajar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik kuasa (radical center) tiga lingkaran L1, L2, L3 dengan pusat tidak kolinear adalah titik tunggal T yang memiliki kuasa sama terhadap ketiganya: K1(T) = K2(T) = K3(T).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Normalisasi ketiga persamaan lingkaran L1, L2, L3.</li>
    <li>Bentuk dua garis kuasa: g12: L1 - L2 = 0 dan g23: L2 - L3 = 0.</li>
    <li>Cari perpotongan g12 dan g23 dengan eliminasi/substitusi (pastikan tidak sejajar), lalu verifikasi titik potong tersebut memenuhi g13: L1 - L3 = 0.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Tentukan titik kuasa dari tiga lingkaran terpisah: L1: x² + y² + x + y - 14 = 0, L2: x² + y² - 1 = 0, dan L3: x² + y² + 3x - 2y - 26 = 0. Garis kuasa I (L1 - L2 = 0): x + y = 13? Cek konstanta: -14 - (-1) = -13, jadi x + y - 13 = 0 → x + y = 13. Garis kuasa II (L2 - L3 = 0): -3x + 2y + 25 = 0 → 3x - 2y = 25. Eliminasi: dari x + y = 13 kalikan 2 → 2x + 2y = 26; jumlahkan dengan 3x - 2y = 25 menghasilkan 5x = 51 → x = 51/5 = 10,2 dan y = 13 - 10,2 = 2,8. Cek pada L1 - L3 = 0 (-2x + 3y + 12 = 0): -2(10,2) + 3(2,8) + 12 = -20,4 + 8,4 + 12 = 0, tepat! Latihan: cari titik kuasa dari x²+y²=4, (x-4)²+y²=1, dan x²+(y-6)²=9.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konstruksi lingkaran ortogonal terhadap tiga lingkaran dari titik kuasa positif secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menyelesaikan konsep kuasa tiga lingkaran dengan memanfaatkan sistem persamaan linear dua variabel dari Buku 11. Sumber: Salmon, G. (1879/2005), A Treatise on Conic Sections, Bab VI hlm. 98–99.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap titik kuasa selalu memiliki kuasa positif; jika ketiga lingkaran berpotongan atau saling melingkupi di satu area, titik kuasa bisa berada di dalam ketiga lingkaran (kuasa negatif).</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Kedudukan dua lingkaran</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengklasifikasikan seluruh posisi relatif dua lingkaran berdasarkan perbandingan jarak antar-pusat d terhadap jumlah dan selisih jari-jari, menguji keortogonalan, serta menghitung panjang garis singgung persekutuan.</p>

  <details>
  <summary><h3>A. Berpotongan di dua titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi dan membuktikan syarat dua lingkaran berpotongan di dua titik nyata serta menguji syarat dua lingkaran berpotongan tegak lurus (ortogonal).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pertidaksamaan segitiga antar-pusat: |r1 - r2| kurang dari d kurang dari r1 + r2</li>
    <li>Penentuan sudut perpotongan dua lingkaran melalui sudut antara dua jari-jari ke titik potong</li>
    <li>Syarat dua lingkaran saling ortogonal: d² = r1² + r2² atau A1A2 + B1B2 = 2(C1 + C2)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua lingkaran berpusat P1, P2 berjari-jari r1, r2 berpotongan di dua titik berbeda jika dan hanya jika jarak pusat d = P1P2 memenuhi |r1 - r2| kurang dari d kurang dari r1 + r2; keduanya berpotongan ortogonal jika sudut antar garis singgung di titik potong adalah 90°.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tentukan pusat P1, P2 dan jari-jari r1, r2 masing-masing lingkaran.</li>
    <li>Hitung d = √((a2 - a1)² + (b2 - b1)²), lalu cek apakah |r1 - r2| kurang dari d kurang dari r1 + r2.</li>
    <li>Untuk uji ortogonalitas, periksa apakah d² = r1² + r2² (ekuivalen dengan ½(A1A2 + B1B2) = C1 + C2).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji kedudukan dan keortogonalan L1: x² + y² = 9 (P1(0,0), r1 = 3) dan L2: x² + y² - 10x + 16 = 0 (P2(5,0), r2 = √(25 - 16) = 3). Jarak kedua pusat d = 5. Cek selisih dan jumlah jari-jari: |3 - 3| = 0 kurang dari 5 kurang dari 3 + 3 = 6, sehingga kedua lingkaran berpotongan di dua titik. Apakah ortogonal? Cek d² = 25 sedangkan r1² + r2² = 9 + 9 = 18 ≠ 25, jadi tidak ortogonal. Bandingkan dengan L3: (x - 5)² + y² = 16 (r3 = 4): d² = 25 = 3² + 4², maka L1 dan L3 berpotongan ortogonal! Latihan: tentukan nilai c agar x² + y² - 4x + 2y + c = 0 memotong tegak lurus x² + y² = 4.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menguji status perpotongan dan sudut istimewa 90°; koordinat kedua titik potong dihitung pada Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar klasifikasi kedudukan dua cakram radar (Bab 17) dan area tumpang tindih sinyal (Bab 18). Sumber: Lehmann, C. H. (1942), Analytic Geometry, Bab IV hlm. 115–116.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa d kurang dari r1 + r2 tanpa memeriksa batas bawah |r1 - r2| kurang dari d, sehingga lingkaran kecil yang berada seluruhnya di dalam lingkaran besar keliru dianggap berpotongan.</p>

  </details>

  <details>
  <summary><h3>B. Bersinggungan luar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan syarat dua lingkaran bersinggungan luar (d = r1 + r2), koordinat titik singgungnya, dan persamaan garis singgung persekutuan pada titik kontak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kriteria jarak pusat d = r1 + r2 dengan ketiga titik P1, T, P2 kolinear</li>
    <li>Penentuan titik singgung T dengan rumus pembagian ruas garis berbanding r1 : r2</li>
    <li>Garis kuasa L1 - L2 = 0 sebagai garis singgung persekutuan dalam di T</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua lingkaran bersinggungan luar apabila memiliki tepat satu titik persekutuan T dan masing-masing interiornya saling lepas, yang terjadi jika dan hanya jika d = r1 + r2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung d = P1P2 dan bandingkan dengan r1 + r2.</li>
    <li>Jika d = r1 + r2, koordinat titik singgung T adalah ((r2·P1 + r1·P2)/(r1 + r2)).</li>
    <li>Garis singgung persekutuan di titik T langsung diperoleh dari L1 - L2 = 0.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan bahwa L1: (x + 1)² + (y - 2)² = 9 dan L2: (x - 5)² + (y - 10)² = 49 bersinggungan luar, lalu tentukan titik singgungnya. Diperoleh P1(-1, 2), r1 = 3 dan P2(5, 10), r2 = 7. Jarak pusat d = √((5 - (-1))² + (10 - 2)²) = √(36 + 64) = 10. Jumlah jari-jari r1 + r2 = 3 + 7 = 10 = d, terbukti bersinggungan luar. Titik singgung T membagi P1P2 dengan rasio 3 : 7: x_T = (7(-1) + 3(5))/10 = 8/10 = 0,8 dan y_T = (7(2) + 3(10))/10 = 44/10 = 4,4. Verifikasi: (0,8 + 1)² + (4,4 - 2)² = 1,8² + 2,4² = 3,24 + 5,76 = 9, tepat! Latihan: cari jari-jari lingkaran berpusat di (6, 8) yang bersinggungan luar dengan x² + y² = 16.</p>

  <h4>Batas Cakupan</h4>
  <p>Titik singgung hanya untuk persinggungan luar di mana T berada di antara P1 dan P2.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan rumus pembagian segmen garis dari Buku 10 dan menghubungkannya dengan contoh dua radar bersinggungan pada Bab 17D. Sumber: Kindle, J. H. (1950), Schaum's Outline of Plane and Solid Analytic Geometry, Bab 4 hlm. 37.</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar bobot r1 dan r2 dalam rumus pembagian segmen: titik singgung lebih dekat ke pusat lingkaran yang berjari-jari lebih kecil, bukan sebaliknya.</p>

  </details>

  <details>
  <summary><h3>C. Bersinggungan dalam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji kondisi bersinggungan dalam (d = |r1 - r2| ≠ 0) serta menentukan koordinat titik singgungnya melalui pembagian eksternal ruas garis pusat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kriteria jarak pusat d = |r1 - r2| dengan syarat r1 ≠ r2</li>
    <li>Posisi kolinear P1, P2, T di mana pusat lingkaran kecil berada di antara pusat besar dan T</li>
    <li>Rumus titik singgung eksternal T = (r2·P1 - r1·P2)/(r2 - r1)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua lingkaran dengan jari-jari berbeda (r1 ≠ r2) bersinggungan dalam jika lingkaran yang lebih kecil seluruhnya berada di dalam atau pada lingkaran yang lebih besar dengan tepat satu titik persekutuan, yakni d = |r1 - r2|.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Pastikan r1 ≠ r2 dan hitung d = P1P2.</li>
    <li>Jika d = |r1 - r2|, keduanya bersinggungan dalam.</li>
    <li>Jika r1 lebih dari r2, vektor posisi T adalah P1 + (r1/d)(P2 - P1).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Periksa kedudukan L1: x² + y² = 100 (P1(0,0), r1 = 10) dan L2: (x - 3)² + (y - 4)² = 25 (P2(3,4), r2 = 5). Jarak pusat d = √(3² + 4²) = 5. Selisih jari-jari |r1 - r2| = |10 - 5| = 5 = d, sehingga L2 menyinggung L1 di sebelah dalam. Karena r1 lebih dari r2, titik singgung T terletak di perpanjangan P1P2 searah vektor P2 - P1 = (3, 4) sejauh r1 = 10: T = (0,0) + (10/5)(3, 4) = (6, 8). Cek: 6² + 8² = 100 (pada L1) dan (6 - 3)² + (8 - 4)² = 25 (pada L2), tepat. Latihan: tentukan persamaan lingkaran berpusat di (2, 1) yang menyinggung dalam lingkaran (x + 1)² + (y - 5)² = 64.</p>

  <h4>Batas Cakupan</h4>
  <p>Jika r1 = r2 dan d = 0, kedua lingkaran berimpit (identik), bukan bersinggungan dalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan analisis kasus persinggungan sebelum membahas dua lingkaran saling lepas di subbab D. Sumber: Fuller, G., &amp; Tarwater, D. (1992), Analytic Geometry, Bab 2.2 hlm. 65.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai pembagian internal (r2·P1 + r1·P2)/(r1 + r2) pada kasus bersinggungan dalam, sehingga titik yang ditemukan justru berada di antara P1 dan P2 bukan pada keliling.</p>

  </details>

  <details>
  <summary><h3>D. Terpisah tanpa titik bersama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan dua konfigurasi lingkaran yang tidak memiliki titik potong: saling lepas di luar (d lebih dari r1 + r2) dan lingkaran kecil di dalam lingkaran besar (d kurang dari |r1 - r2|), termasuk kasus konsentris.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kondisi saling lepas eksterior: d lebih dari r1 + r2 dengan jarak terpendek antarkeliling d - r1 - r2</li>
    <li>Kondisi interior penuh (tidak berpotongan di dalam): 0 ≤ d kurang dari |r1 - r2| dengan jarak terpendek |r1 - r2| - d</li>
    <li>Kasus khusus konsentris (sepusat): d = 0 dan r1 ≠ r2</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua lingkaran tidak memiliki titik persekutuan apabila d lebih dari r1 + r2 (terpisah eksterior) atau 0 ≤ d kurang dari |r1 - r2| (satu berada sepenuhnya di interior yang lain).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung d, r1 + r2, dan |r1 - r2|.</li>
    <li>Jika d lebih dari r1 + r2: saling lepas di luar; jarak terpendek = d - (r1 + r2), jarak terjauh = d + r1 + r2.</li>
    <li>Jika d kurang dari |r1 - r2|: satu di dalam yang lain tanpa memotong; jarak terpendek antarkeliling = |r1 - r2| - d.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan dua pasangan lingkaran berikut. Pasangan I: L1 berpusat (0,0), r1 = 2 dan L2 berpusat (6, 8), r2 = 3. Jarak pusat d = 10 lebih dari 2 + 3 = 5, berarti saling lepas di luar; jarak terdekat antarkeliling = 10 - 5 = 5 satuan. Pasangan II: L3 berpusat (1, 1), r3 = 8 dan L4 berpusat (2, -1), r4 = 3. Jarak pusat d = √(1² + (-2)²) = √5 ≈ 2,236. Karena d = √5 kurang dari |8 - 3| = 5, L4 seluruhnya berada di dalam L3 tanpa menyentuh; jarak terdekat antarkelilingnya adalah 5 - √5 ≈ 2,764 satuan. Latihan: tentukan jarak terdekat antara x² + y² = 4 dan (x - 5)² + (y - 12)² = 9.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau relasi geometris keliling dua lingkaran; daerah irisan atau selisih cakram dibahas di Bab 18.</p>

  <h4>Keterkaitan</h4>
  <p>Menuntaskan kelima kategori kedudukan dua lingkaran yang nanti menjadi kunci penentuan panjang garis singgung persekutuan pada subbab E. Sumber: Riddle, D. F. (1996), Analytic Geometry, Bab 4.2 hlm. 147–148.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bila d kurang dari r1 + r2 pasti berpotongan atau bersinggungan dalam, padahal jika d kurang dari |r1 - r2| kedua lingkaran sama sekali tidak berpotongan.</p>

  </details>

  <details>
  <summary><h3>E. Jarak pusat dan garis singgung persekutuan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung banyaknya garis singgung persekutuan serta panjang ruas garis singgung persekutuan luar (GSPL) dan persekutuan dalam (GSPD) dari jarak antar-pusat d.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Banyak garis singgung persekutuan pada tiap kategori kedudukan (4, 3, 2, 1, atau 0 garis)</li>
    <li>Penurunan rumus GSPL = √(d² - (r1 - r2)²) untuk d ≥ |r1 - r2|</li>
    <li>Penurunan rumus GSPD = √(d² - (r1 + r2)²) yang hanya ada saat d ≥ r1 + r2</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Garis singgung persekutuan luar (GSPL) menyentuh kedua lingkaran di sisi yang sama terhadap garis sentral dengan panjang √(d² - (r1 - r2)²), sedangkan garis singgung persekutuan dalam (GSPD) memotong garis sentral di antara kedua pusat dengan panjang √(d² - (r1 + r2)²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tentukan jumlah garis singgung persekutuan: terpisah luar (4: 2 GSPL + 2 GSPD), singgung luar (3: 2 GSPL + 1 GSPD berimpit titik), berpotongan (2: 2 GSPL), singgung dalam (1: 1 GSPL), di dalam (0).</li>
    <li>Hitung GSPL = √(d² - (r1 - r2)²).</li>
    <li>Jika d lebih dari r1 + r2, hitung GSPD = √(d² - (r1 + r2)²).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua roda gigi melingkar berpusat di P1(0, 0) dengan r1 = 8 dan P2(15, 20) dengan r2 = 3. Jarak kedua pusat d = √(15² + 20²) = √625 = 25. Karena d = 25 lebih dari 8 + 3 = 11, kedua lingkaran terpisah di luar dan memiliki 4 garis singgung persekutuan. Panjang garis singgung persekutuan luar (GSPL) = √(25² - (8 - 3)²) = √(625 - 25) = √600 = 10√6 ≈ 24,49. Panjang garis singgung persekutuan dalam (GSPD) = √(25² - (8 + 3)²) = √(625 - 121) = √504 = 6√14 ≈ 22,45. Latihan: hitung GSPL dan banyak garis singgung persekutuan dari x² + y² = 16 dan (x - 5)² + y² = 4.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada jumlah dan panjang segmen antara kedua titik singgung; mencari persamaan garis singgung persekutuan via pusat kesebangunan (homoteti) bersifat lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan jarak antar-pusat dengan perhitungan panjang sabuk/tali penghubung dua lingkaran pada geometri terapan. Sumber: Coxeter, H. S. M., &amp; Greitzer, S. L. (1967), Geometry Revisited, Bab 2.2 hlm. 33.</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar rumus GSPL dan GSPD: GSPL memakai selisih jari-jari (r1 - r2)² sedangkan GSPD memakai jumlah jari-jari (r1 + r2)².</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Titik potong garis dan lingkaran</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyelesaikan perpotongan garis lurus dan lingkaran melalui substitusi aljabar, menganalisis diskriminan persamaan kuadrat yang muncul, menghitung panjang tali busur beserta apotema, dan menangani garis sejajar sumbu.</p>

  <details>
  <summary><h3>A. Substitusi persamaan garis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengeliminasi salah satu variabel dari sistem persamaan garis lurus dan lingkaran untuk memperoleh persamaan kuadrat satu variabel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan variabel yang paling mudah disubstitusikan (y dalam x, atau x dalam y) untuk menghindari pecahan</li>
    <li>Penjabaran bentuk kuadrat (mx + c)² secara cermat</li>
    <li>Penyusunan persamaan kuadrat baku px² + qx + r_0 = 0 sebelum pencarian akar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik potong antara garis g: ax + by + c = 0 dan lingkaran L(x,y) = 0 adalah himpunan penyelesaian simultan sistem linear-kuadratik {(x, y) ∈ R² | ax + by + c = 0 dan L(x, y) = 0}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Nyatakan y = -(ax + c)/b (bila b ≠ 0) atau x = -(by + c)/a (bila a ≠ 0 dan koefisiennya lebih sederhana).</li>
    <li>Substitusikan ke persamaan lingkaran L(x,y) = 0 dan jabarkan seluruh suku.</li>
    <li>Sederhanakan dengan membagi faktor persekutuan terbesar sebelum difaktorkan atau memakai rumus abc.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Tentukan titik potong garis x - y + 1 = 0 dengan lingkaran x² + y² - 4x - 2y - 4 = 0. Dari garis, nyatakan y = x + 1 (menghindari pecahan). Substitusikan ke lingkaran: x² + (x + 1)² - 4x - 2(x + 1) - 4 = 0 → x² + (x² + 2x + 1) - 4x - 2x - 2 - 4 = 0 → 2x² - 4x - 5 = 0. Menggunakan rumus kuadratik: x = (4 ± √(16 - 4(2)(-5)))/4 = (4 ± √56)/4 = 1 ± ½√14. Karena y = x + 1, kedua titik potongnya adalah (1 + ½√14, 2 + ½√14) dan (1 - ½√14, 2 - ½√14). Latihan: cari titik potong garis x + y = 7 dan lingkaran x² + y² = 25 (hasil: (3,4) dan (4,3)).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya untuk sistem satu persamaan linear dan satu persamaan lingkaran; perpotongan dua lingkaran dibahas di Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan penyelesaian sistem linear-kuadratik yang juga dipakai pada metode garis kutub (Bab 8C) dan perpotongan dua lingkaran (Bab 13B). Sumber: Purcell, E. J., Varberg, D., &amp; Rigdon, S. E. (2007), Calculus, Bab 0.4 hlm. 25.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menyubstitusikan kembali kedua nilai x yang ditemukan ke persamaan garis untuk mendapatkan pasangannya y, atau memasukkannya ke persamaan lingkaran yang justru memunculkan akar palsu.</p>

  </details>

  <details>
  <summary><h3>B. Diskriminan penentu jumlah titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kedudukan garis terhadap lingkaran (memotong di dua titik, menyinggung di satu titik, atau tidak memotong) menggunakan uji diskriminan Δ = b² - 4ac.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga status diskriminan: Δ lebih dari 0 (memotong di 2 titik), Δ = 0 (menyinggung di 1 titik), Δ kurang dari 0 (lepas/tidak memotong)</li>
    <li>Menentukan batas parameter k pada persamaan garis y = mx + k agar memotong atau lepas</li>
    <li>Perbandingan efisiensi metode diskriminan vs metode jarak pusat ke garis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setelah substitusi garis ke lingkaran menghasilkan persamaan kuadrat Ax² + Bx + C = 0 (A lebih dari 0), tanda diskriminan Δ = B² - 4AC menentukan kardinalitas irisan: 2 titik jika Δ lebih dari 0, 1 titik jika Δ = 0, dan 0 titik jika Δ kurang dari 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Substitusi garis berparameter ke lingkaran hingga berbentuk Ax² + Bx + C = 0.</li>
    <li>Hitung Δ = B² - 4AC.</li>
    <li>Cocokkan dengan syarat soal: Δ lebih dari 0 (memotong), Δ = 0 (menyinggung), Δ ≥ 0 (bertemu paling sedikit satu titik), Δ kurang dari 0 (tidak bertemu).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Tentukan nilai k agar garis y = x + k memotong lingkaran x² + y² = 18 di dua titik berbeda. Substitusi memberi x² + (x + k)² = 18 → 2x² + 2kx + (k² - 18) = 0. Diskriminannya Δ = (2k)² - 4(2)(k² - 18) = 4k² - 8k² + 144 = 144 - 4k². Syarat memotong di dua titik adalah Δ lebih dari 0 → 144 - 4k² lebih dari 0 → k² kurang dari 36 → -6 kurang dari k kurang dari 6. Untuk k = ±6, Δ = 0 (garis menyinggung); untuk |k| lebih dari 6, Δ kurang dari 0 (garis berada di luar lingkaran). Latihan: tentukan batas nilai m agar y = mx tidak memotong lingkaran (x - 5)² + y² = 9.</p>

  <h4>Batas Cakupan</h4>
  <p>Koefisien x² dalam persamaan kuadrat hasil substitusi selalu bernilai 1 + m² lebih dari 0 (tak pernah nol), sehingga derajat kuadrat selalu terjamin.</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan pembuktian aljabar alternatif bagi syarat garis singgung pada Bab 7A–B. Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), Precalculus: Mathematics for Calculus, Bab 1.8 hlm. 95.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah mengenali koefisien A, B, C saat masih ada suku konstan dari jari-jari r² yang belum dipindahkan ke ruas kiri.</p>

  </details>

  <details>
  <summary><h3>C. Kasus garis singgung dan tali busur</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung panjang tali busur yang terbentuk ketika suatu garis memotong lingkaran di dua titik, baik melalui koordinat akar maupun rumus Vieta.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Panjang tali busur dari dua titik potong A(x1,y1) dan B(x2,y2): AB = √((x2 - x1)² + (y2 - y1)²)</li>
    <li>Rumus cepat menggunakan selisih akar Vieta: |x2 - x1| = √Δ / |A| sehingga AB = √(1 + m²) · (√Δ / |A|)</li>
    <li>Verifikasi syarat tali busur terpanjang adalah diameter (panjang = 2r)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tali busur adalah segmen garis lurus yang kedua titik ujungnya A(x1,y1) dan B(x2,y2) terletak pada lingkaran; panjangnya pada garis y = mx + c adalah AB = |x2 - x1|√(1 + m²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Jika akar x1, x2 mudah dihitung, cari titik A dan B lalu hitung jarak AB.</li>
    <li>Jika akar irasional rumit, gunakan sifat kuadrat: (x2 - x1)² = (x1 + x2)² - 4x1x2 = Δ/A².</li>
    <li>Kalikan |x2 - x1| dengan √(1 + m²) untuk memperoleh panjang tali busur AB.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung panjang tali busur yang dipotong oleh garis y = 2x - 1 pada lingkaran x² + y² = 13. Substitusi: x² + (2x - 1)² = 13 → 5x² - 4x - 12 = 0. Diskriminannya Δ = (-4)² - 4(5)(-12) = 16 + 240 = 256. Dengan rumus Vieta: |x2 - x1| = √256 / 5 = 16/5. Karena gradien garis m = 2, panjang tali busur adalah AB = (16/5)√(1 + 2²) = (16/5)√5 satuan. Cek akar langsung: (5x + 6)(x - 2) = 0 memberi A(-6/5, -17/5) dan B(2, 3), jaraknya √((16/5)² + (32/5)²) = (16/5)√(1 + 4) = (16/5)√5, cocok! Latihan: cari panjang tali busur garis x + 2y = 5 pada x² + y² = 10.</p>

  <h4>Batas Cakupan</h4>
  <p>Panjang tali busur tidak terdefinisi untuk Δ ≤ 0 (menyinggung atau lepas); pada Δ = 0 panjangnya 0.</p>

  <h4>Keterkaitan</h4>
  <p>Rumus panjang tali busur ini dipakai langsung dalam menghitung panjang tali busur persekutuan dua lingkaran di Bab 13C. Sumber: Kindle, J. H. (1950), Schaum's Outline of Plane and Solid Analytic Geometry, Bab 4 hlm. 43.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan |x2 - x1| dengan √(1 + m²), sehingga hanya menghitung proyeksi horizontal tali busur pada sumbu X.</p>

  </details>

  <details>
  <summary><h3>D. Contoh jalan memotong taman</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung panjang apotema (jarak pusat ke garis) dan menghubungkannya dengan panjang tali busur melalui teorema Pythagoras L_tb = 2√(r² - d²).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi apotema sebagai jarak tegak lurus d dari pusat lingkaran ke garis tali busur</li>
    <li>Pembuktian bahwa apotema membagi dua tali busur sama panjang di titik tengah M</li>
    <li>Menentukan koordinat titik tengah tali busur sebagai proyeksi pusat P ke garis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Apotema adalah ruas garis tegak lurus dari pusat lingkaran P ke tali busur AB; panjangnya d = |ax_p + by_p + c|/√(a² + b²) memenuhi d² + (AB/2)² = r².</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung jarak pusat P(a,b) ke garis pemotong: d = |Ax_p + By_p + C|/√(A² + B²).</li>
    <li>Jika d kurang dari r, garis memotong lingkaran dan panjang tali busur AB = 2√(r² - d²).</li>
    <li>Titik tengah tali busur M adalah perpotongan garis AB dan garis tegak lurusnya yang melalui pusat P.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah jalur setapak lurus 3x + 4y - 24 = 0 memotong taman bundar (x - 1)² + (y - 2)² = 25 (pusat P(1, 2), r = 5). Hitung panjang jalur yang berada di dalam taman tanpa harus mencari kedua titik potongnya! Jarak pusat P(1, 2) ke garis (apotema) adalah d = |3(1) + 4(2) - 24|/√(3² + 4²) = |3 + 8 - 24|/5 = 13/5 = 2,6. Karena d = 2,6 kurang dari 5, jalur memotong taman. Panjang segmen jalur di dalam taman (tali busur) adalah 2√(5² - 2,6²) = 2√(25 - 6,76) = 2√18,24 = (2/5)√456 = (4/5)√114 ≈ 8,54 satuan. Latihan: tentukan panjang tali busur garis 5x - 12y + 26 = 0 pada x² + y² = 9.</p>

  <h4>Batas Cakupan</h4>
  <p>Metode apotema sangat cepat untuk panjang tali busur, namun jika soal meminta koordinat kedua titik potong, substitusi pada subbab A tetap diperlukan.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan efisiensi rumus jarak titik ke garis (Buku 11) untuk menyelesaikan soal geometri lingkaran secara ringkas. Sumber: Fuller, G., &amp; Tarwater, D. (1992), Analytic Geometry, Bab 2.1 hlm. 58.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan √(r² - d²) dengan 2 saat menghitung panjang tali busur penuh, sehingga yang dihitung hanyalah setengah tali busur.</p>

  </details>

  <details>
  <summary><h3>E. Contoh garis mendatar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan perpotongan lingkaran dengan garis horizontal y = c dan garis vertikal x = k beserta analisis batas irisan sumbu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi langsung y = c ke (x - a)² + (y - b)² = r² menghasilkan (x - a)² = r² - (c - b)²</li>
    <li>Syarat memotong untuk garis mendatar: |c - b| kurang dari r dan untuk garis tegak: |k - a| kurang dari r</li>
    <li>Koordinat titik potong simetris (a ± √(r² - (c - b)²), c)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Garis horizontal y = c memotong lingkaran (x - a)² + (y - b)² = r² jika |c - b| kurang dari r dengan titik potong (a ± √(r² - (c - b)²), c), menyinggung jika |c - b| = r, dan lepas jika |c - b| lebih dari r.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Untuk garis mendatar y = c: hitung Δy = |c - b| dan bandingkan dengan r.</li>
    <li>Jika Δy kurang dari r, absis titik potong adalah x = a ± √(r² - Δy²) dengan panjang tali busur 2√(r² - Δy²).</li>
    <li>Simetris untuk garis vertikal x = k: hitung Δx = |k - a| dan ordinat y = b ± √(r² - Δx²).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Tentukan titik potong dan panjang tali busur garis mendatar y = -1 terhadap lingkaran (x - 3)² + (y - 2)² = 25. Di sini pusat (3, 2) dan r = 5. Jarak vertikal garis ke pusat adalah |-1 - 2| = 3 kurang dari 5. Substitusi y = -1 memberi (x - 3)² + (-3)² = 25 → (x - 3)² = 16 → x - 3 = ±4. Jadi titik potongnya adalah (7, -1) dan (-1, -1), dengan panjang tali busur mendatar 7 - (-1) = 8 satuan (cek: 2√(25 - 9) = 8). Untuk garis vertikal x = 8, jaraknya ke pusat |8 - 3| = 5 = r, sehingga menyinggung tepat di (8, 2). Latihan: tentukan semua titik potong garis y = 4 dengan x² + y² - 6x - 2y - 15 = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada garis bergradien 0 (y = c) dan tak terdefinisi (x = k); garis miring ditangani pada subbab A–D.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 dan menjadi analog langsung dari penentuan titik potong dengan sumbu X (y = 0) dan sumbu Y (x = 0) pada Bab 5E. Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), Precalculus: Mathematics for Calculus, Bab 1.8 hlm. 92.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis x - 3 = 4 saja ketika menyelesaikan (x - 3)² = 16, sehingga kehilangan titik potong sebelah kiri (-1, -1).</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Titik potong dua lingkaran</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyelesaikan sistem dua persamaan lingkaran dengan mereduksi suku kuadratik ke persamaan garis kuasa, menghitung koordinat titik potong dan tali busur persekutuan, memverifikasi hasil, serta menerapkannya pada trilaterasi dua pemancar.</p>

  <details>
  <summary><h3>A. Mengurangi dua persamaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengeliminasi suku kuadratik x² dan y² dari dua persamaan lingkaran terstandardisasi untuk memperoleh persamaan linear penghubung titik potong.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat normalisasi koefisien x² dan y² menjadi 1 sebelum pengurangan</li>
    <li>Pengurangan suku demi suku L1 - L2 = 0 menghasilkan persamaan linear</li>
    <li>Mengapa penyelesaian sistem dua lingkaran ekuivalen dengan sistem garis linear dan satu lingkaran</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk dua lingkaran tak sepusat L1(x,y) = 0 dan L2(x,y) = 0 dengan koefisien kuadratik 1, setiap titik persekutuan (x,y) memenuhi L1 - L2 = 0 sehingga sistem non-linear tereduksi menjadi sistem linear-kuadratik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Jabarkan kedua lingkaran ke bentuk umum x² + y² + A_i x + B_i y + C_i = 0.</li>
    <li>Kurangkan L1 - L2 = 0 untuk memperoleh (A1 - A2)x + (B1 - B2)y + (C1 - C2) = 0.</li>
    <li>Pastikan paling sedikit satu koefisien A1 - A2 atau B1 - B2 tidak nol (lingkaran tidak sepusat).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Diketahui L1: x² + y² = 10 dan L2: (x - 2)² + (y - 2)² = 2. Jabarkan L2: x² + y² - 4x - 4y + 6 = 0, dan tulis L1: x² + y² - 10 = 0. Pengurangan L1 - L2 = 0 memberi 4x + 4y - 16 = 0, disederhanakan menjadi x + y = 4 atau y = 4 - x. Sekarang sistem {L1 = 0, L2 = 0} tepat setara dengan {y = 4 - x, x² + y² = 10}. Substitusi y = 4 - x menghasilkan x² + (4 - x)² = 10 → 2x² - 8x + 6 = 0 → x² - 4x + 3 = 0 → (x - 1)(x - 3) = 0, sehingga titik potongnya (1, 3) dan (3, 1). Latihan: kurangkan x² + y² = 25 dan (x - 5)² + y² = 10 untuk mendapatkan persamaan linearnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Jika kedua lingkaran sepusat (pusat sama), pengurangan menghasilkan konstanta bukan nol = 0 yang berarti tidak ada titik potong.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan operasi L1 - L2 = 0 dari Bab 10 sebagai alat aljabar utama penyelesaian sistem dua lingkaran. Sumber: Lehmann, C. H. (1942), Analytic Geometry, Bab IV hlm. 114–115.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menjabarkan bentuk baku (x - a)² + (y - b)² = r² menjadi bentuk umum sebelum mengurangkan, atau salah mengurangkan tanda negatif konstanta.</p>

  </details>

  <details>
  <summary><h3>B. Memakai garis kuasa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan garis kuasa L1 - L2 = 0 untuk mendeteksi jumlah titik potong dua lingkaran (2, 1, atau 0) tanpa harus menghitung jarak pusat secara terpisah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemotongan garis kuasa g_k dengan lingkaran L1 melalui substitusi</li>
    <li>Tanda diskriminan Δ dari persamaan kuadrat hasil substitusi: Δ lebih dari 0 (2 titik), Δ = 0 (1 titik singgung), Δ kurang dari 0 (tak berpotongan)</li>
    <li>Keuntungan memakai lingkaran dengan persamaan paling sederhana saat substitusi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena setiap titik potong dua lingkaran L1 dan L2 pasti terletak pada garis kuasanya g_k: L1 - L2 = 0, maka L1 ∩ L2 = g_k ∩ L1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Susun persamaan garis kuasa g_k: L1 - L2 = 0.</li>
    <li>Pilih salah satu lingkaran (L1 atau L2) yang bentuknya paling ringkas, lalu substitusikan g_k.</li>
    <li>Evaluasi diskriminan Δ: jika Δ kurang dari 0, langsung simpulkan kedua lingkaran tidak berpotongan di R².</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Periksa apakah L1: x² + y² = 4 dan L2: x² + y² - 8x - 6y + 24 = 0 berpotongan menggunakan garis kuasa. Kurangkan L1 - L2 = 0: 8x + 6y - 28 = 0 → 4x + 3y = 14 → y = (14 - 4x)/3. Substitusi ke lingkaran paling sederhana L1 (x² + y² = 4): x² + ((14 - 4x)/3)² = 4 → 9x² + 196 - 112x + 16x² = 36 → 25x² - 112x + 160 = 0. Cek diskriminan: Δ = (-112)² - 4(25)(160) = 12544 - 16000 = -3456 kurang dari 0. Karena Δ kurang dari 0, tidak ada penyelesaian real—kedua lingkaran tidak berpotongan (terpisah). Latihan: uji dengan cara yang sama L1: x² + y² = 10 dan L2: x² + y² - 4x - 2y = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Saat Δ kurang dari 0, metode ini membuktikan tidak ada titik potong namun tidak langsung membedakan apakah lingkaran terpisah di luar atau satu di dalam yang lain (untuk itu cek jarak pusat di Bab 11).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara langsung konsep garis kuasa Bab 10 dengan analisis diskriminan Bab 12B. Sumber: Kindle, J. H. (1950), Schaum's Outline of Plane and Solid Analytic Geometry, Bab 4 hlm. 42–43.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menyimpulkan bahwa garis kuasa tidak ada ketika Δ kurang dari 0; garis kuasanya tetap ada (4x + 3y = 14), hanya saja garis itu tidak memotong kedua lingkaran.</p>

  </details>

  <details>
  <summary><h3>C. Menghitung titik potong</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung koordinat eksak kedua titik potong dua lingkaran beserta panjang tali busur persekutuan yang menghubungkan keduanya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyelesaian akar kuadrat (rasional maupun irasional) untuk koordinat titik potong</li>
    <li>Menghitung panjang tali busur persekutuan AB = √((x2-x1)² + (y2-y1)²)</li>
    <li>Metode alternatif panjang tali busur persekutuan via apotema pusat P1 ke garis kuasa: 2√(r1² - d1²)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tali busur persekutuan (common chord) dua lingkaran yang berpotongan di A dan B adalah ruas garis AB yang terletak pada garis kuasa dengan panjang L_AB = 2√(r1² - d(P1, g_k)²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Temukan garis kuasa g_k: L1 - L2 = 0 dan substitusikan ke L1 untuk mendapatkan dua titik A(x1,y1) dan B(x2,y2).</li>
    <li>Hitung panjang tali busur persekutuan AB = √((x2 - x1)² + (y2 - y1)²).</li>
    <li>Sebagai pengecekan cepat, hitung d1 = jarak P1 ke g_k lalu cek 2√(r1² - d1²) = AB.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Tentukan koordinat titik potong dan panjang tali busur persekutuan antara L1: x² + y² = 25 dan L2: x² + y² - 14x + 24 = 0. Garis kuasanya L1 - L2 = 0 adalah 14x - 49 = 0 → x = 7/2 = 3,5. Substitusikan x = 7/2 ke L1: (7/2)² + y² = 25 → y² = 25 - 49/4 = 51/4, sehingga y = ±(√51)/2. Kedua titik potongnya adalah A(7/2, (√51)/2) dan B(7/2, -(√51)/2). Panjang tali busur persekutuan AB = (√51)/2 - (-(√51)/2) = √51 satuan. Cek apotema dari P1(0,0) ke garis x = 7/2: d1 = 7/2, sehingga 2√(25 - 49/4) = 2√(51/4) = √51, cocok! Latihan: hitung titik potong dan tali busur persekutuan x² + y² = 20 dan (x - 4)² + (y - 2)² = 10.</p>

  <h4>Batas Cakupan</h4>
  <p>Tali busur persekutuan hanya terdefinisi bila kedua lingkaran berpotongan di dua titik berbeda (Δ lebih dari 0).</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan rumus tali busur Bab 12C–D dengan sistem dua lingkaran dan menjadi input untuk menghitung luas tembereng di Bab 18E. Sumber: Fuller, G., &amp; Tarwater, D. (1992), Analytic Geometry, Bab 2.2 hlm. 66.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira jarak antara kedua titik potong selalu sama dengan jumlah atau selisih jari-jari.</p>

  </details>

  <details>
  <summary><h3>D. Verifikasi titik potong</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi keabsahan titik potong dua lingkaran melalui substitusi balik ke kedua persamaan serta menganalisis sifat simetri terhadap garis sentral.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji substitusi ganda ke persamaan L1(x,y) = 0 dan L2(x,y) = 0</li>
    <li>Pengecekan bahwa titik tengah M dari segmen potong AB selalu terletak tepat pada garis sentral P1P2</li>
    <li>Pengecekan ketegaklurusan AB terhadap garis sentral P1P2</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik (x0, y0) sah menjadi titik potong L1 dan L2 jika dan hanya jika L1(x0, y0) = 0 dan L2(x0, y0) = 0 sekaligus; titik tengah tali busur persekutuan selalu memotong tegak lurus garis sentral.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Substitusikan A(x1,y1) dan B(x2,y2) ke persamaan L1 dan L2 masing-masing (keempat evaluasi harus nol).</li>
    <li>Hitung titik tengah M = ((x1+x2)/2, (y1+y2)/2).</li>
    <li>Pastikan M memenuhi persamaan garis sentral P1P2.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Misalkan dua lingkaran L1: x² + y² - 6x - 4y + 9 = 0 (pusat P1(3,2), r1 = 2) dan L2: x² + y² - 2x - 4y + 1 = 0 (pusat P2(1,2), r2 = 2). Garis kuasa L1 - L2 = 0 menghasilkan -4x + 8 = 0 → x = 2. Substitusi x = 2 ke L1: 4 + y² - 12 - 4y + 9 = 0 → y² - 4y + 1 = 0 → y = 2 ± √3. Jadi A(2, 2 + √3) dan B(2, 2 - √3). Verifikasi pada L2 untuk A: 4 + (7 + 4√3) - 4 - (8 + 4√3) + 1 = 0, tepat! Titik tengah AB adalah M(2, 2). Garis sentral P1P2 melalui (3,2) dan (1,2) adalah y = 2; jelas M(2,2) terletak pada y = 2 dan tali busur x = 2 tegak lurus y = 2. Latihan: verifikasi titik potong (1,3) dan (3,1) pada sistem di subbab A.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas plot grafik komputer; verifikasi bersifat analitik eksak dan geometris.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan konsistensi sifat ortogonalitas garis kuasa dan garis sentral (Bab 10C) sebagai alat cek kualitas solusi. Sumber: Riddle, D. F. (1996), Analytic Geometry, Bab 4.2 hlm. 148.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menguji titik potong ke satu persamaan lingkaran yang dipakai saat substitusi, sehingga kesalahan aritmetika saat menyusun garis kuasa L1 - L2 = 0 tidak terdeteksi.</p>

  </details>

  <details>
  <summary><h3>E. Contoh dua menara pemancar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan masalah penentuan posisi target (trilaterasi dua dimensi) dari jarak terukur terhadap dua stasiun menara pemancar pada peta koordinat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemodelan jarak terukur d1 dan d2 dari stasiun P1 dan P2 sebagai dua lingkaran</li>
    <li>Penemuan dua kandidat lokasi target melalui perpotongan dua lingkaran</li>
    <li>Eliminasi ambiguitas lokasi menggunakan informasi kuadran, arah kompas, atau stasiun ketiga</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam trilaterasi 2D, pengukuran jarak tepat d1 dari stasiun P1(a1,b1) dan d2 dari P2(a2,b2) menempatkan target pada irisan dua lingkaran (x-a1)²+(y-b1)²=d1² dan (x-a2)²+(y-b2)²=d2² yang umumnya menghasilkan maksimal dua titik kandidat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Susun persamaan lingkaran pertama L1 berpusat P1 berjari-jari d1 dan L2 berpusat P2 berjari-jari d2.</li>
    <li>Kurangkan L1 - L2 = 0 untuk mendapatkan garis sumbu lokasi kandidat.</li>
    <li>Selesaikan dua titik potong, lalu pilih satu lokasi aktual berdasarkan kendala wilayah atau stasiun ke-3.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua menara pemancar berdiri di P1(0, 0) dan P2(10, 0) dalam satuan kilometer. Sebuah perangkat mengirim sinyal yang terukur berjarak r1 = 6 km dari P1 dan r2 = 8 km dari P2. Persamaan lingkarannya: L1: x² + y² = 36 dan L2: (x - 10)² + y² = 64 → x² + y² - 20x + 36 = 0. Kurangkan L1 - L2 = 0: 20x - 72 = 0 → x = 3,6 km. Substitusikan ke L1: 3,6² + y² = 36 → y² = 36 - 12,96 = 23,04 → y = ±4,8 km. Jadi perangkat berada di (3,6; 4,8) atau (3,6; -4,8). Jika diketahui perangkat berada di sebelah utara jalan raya sumbu X (y lebih dari 0), lokasi tunggalnya adalah (3,6; 4,8). Latihan: tentukan kandidat posisi jika P1(0,0) jarak 5 km dan P2(6, 2) jarak √13 km.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan pengukuran jarak bebas galat (ideal); kasus zona ketidakpastian akibat galat dibahas secara kualitatif pada Bab 17–18.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penerapan langsung perpotongan dua lingkaran ke dunia nyata yang dilanjutkan dengan pemodelan jaringan seluler di Bab 18. Sumber: Anton, H., &amp; Rorres, C. (2013), Elementary Linear Algebra / Analytic Geometry Applications, Bab 1.</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan salah satu titik potong saja padahal tidak ada syarat tambahan (seperti y lebih dari 0 atau stasiun ke-3) untuk menyingkirkan titik simetris satunya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Berkas lingkaran</h2></summary>

<p><strong>Catatan:</strong> Bab ini membangun keluarga berkas lingkaran L1 + λL2 = 0 melalui dua lingkaran dasar, menganalisis peran parameter λ dan kasus degenerasi λ = -1, serta menentukan anggota berkas dengan syarat titik, pusat, jari-jari, atau keanggotaan khusus.</p>

  <details>
  <summary><h3>A. Keluarga lingkaran lewat dua titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan berkas lingkaran L1 + λL2 = 0 dan membuktikan bahwa setiap anggota berkas melewati titik-titik dasar (perpotongan L1 dan L2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstruksi kombinasi linear L1(x,y) + λ L2(x,y) = 0 dengan λ ∈ R, λ ≠ -1</li>
    <li>Pembuktian bahwa setiap titik potong T di L1 ∩ L2 otomatis memenuhi L1(T) + λ L2(T) = 0 + λ·0 = 0</li>
    <li>Alternatif penulisan berkas menggunakan satu lingkaran dan garis kuasa: L1 + k·g = 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Berkas lingkaran (coaxal system of circles) yang dibentuk oleh dua lingkaran dasar terstandardisasi L1 = 0 dan L2 = 0 adalah keluarga kurva L1 + λL2 = 0 (λ ∈ R, λ ≠ -1) yang seluruh anggotanya berbagi garis kuasa yang sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Pastikan koefisien x² dan y² pada L1 dan L2 sudah bernilai +1.</li>
    <li>Bentuk persamaan berkas: (x² + y² + A1x + B1y + C1) + λ(x² + y² + A2x + B2y + C2) = 0.</li>
    <li>Dapat pula ditulis lebih ringkas sebagai L1 + μ(L1 - L2) = 0 karena garis kuasa g = L1 - L2 hanya berderajat satu.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan dua lingkaran berpotongan L1: x² + y² - 4 = 0 dan L2: x² + y² - 4x - 4y + 4 = 0 (berpotongan di (2,0) dan (0,2)). Berkas lingkarannya adalah (x² + y² - 4) + λ(x² + y² - 4x - 4y + 4) = 0. Ambil λ = 1: diperoleh 2x² + 2y² - 4x - 4y = 0, dibagi 2 menjadi x² + y² - 2x - 2y = 0. Periksa apakah titik dasar (2,0) dan (0,2) dilewati: (2)² + 0 - 4 - 0 = 0 dan 0 + (2)² - 0 - 4 = 0, keduanya tepat dilewati! Latihan: tuliskan persamaan umum berkas lingkaran melalui perpotongan x² + y² = 9 dan x² + y² - 6x + 5 = 0 dalam bentuk L1 + k·g = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas berkas lingkaran tiga dimensi (berkas bola) maupun anggota berkas dengan λ sehingga jari-jari menjadi imajiner.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas konsep titik potong dua lingkaran (Bab 13) menjadi tak hingga banyak lingkaran sefamili dan digunakan untuk metode cepat Bab 15D. Sumber: Salmon, G. (1879/2005), A Treatise on Conic Sections, Bab VI hlm. 100–103.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membagi hasil penjumlahan L1 + λL2 = 0 dengan (1 + λ) saat ingin membaca pusat dan jari-jari anggota berkas.</p>

  </details>

  <details>
  <summary><h3>B. Parameter berkas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis peran nilai parameter λ ∈ R pada bentuk berkas L1 + λL2 = 0, termasuk kasus degenerasi λ = -1, λ = 0, serta batasan agar anggota berkas tetap berupa lingkaran nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perilaku saat λ = 0 (menghasilkan L1) dan tidak pernah menghasilkan L2 untuk λ terhingga (L2 limit λ → ±∞)</li>
    <li>Degenerasi pada λ = -1 yang mereduksi berkas menjadi garis kuasa L1 - L2 = 0</li>
    <li>Koefisien pusat ((A1 + λA2)/(2(1+λ)), (B1 + λB2)/(2(1+λ))) yang selalu segaris di sepanjang garis sentral</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam berkas (1 + λ)(x² + y²) + (A1 + λA2)x + (B1 + λB2)y + (C1 + λC2) = 0, nilai λ = -1 menghilangkan suku kuadratik dan menghasilkan garis kuasa, sedangkan untuk λ ≠ -1 pusat seluruh anggota berkas terletak kolinear pada garis sentral L1 dan L2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Selalu syaratkan λ ≠ -1 agar persamaan tetap berderajat dua (lingkaran).</li>
    <li>Bagi seluruh persamaan dengan (1 + λ) untuk menormalisasi: A(λ) = (A1+λA2)/(1+λ), B(λ) = (B1+λB2)/(1+λ), C(λ) = (C1+λC2)/(1+λ).</li>
    <li>Pastikan syarat lingkaran nyata A(λ)² + B(λ)² - 4C(λ) lebih dari 0 terpenuhi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Tinjau berkas (x² + y² - 9) + λ(x² + y² - 8x + 7) = 0. Untuk λ = -1, persamaannya menjadi 8x - 16 = 0 atau x = 2, yakni garis kuasa kedua lingkaran! Untuk λ ≠ -1, bentuk normalisasinya adalah x² + y² - (8λ/(1+λ))x + (7λ - 9)/(1+λ) = 0. Pusatnya adalah (4λ/(1+λ), 0), yang semuanya terletak pada sumbu X (garis sentral). Untuk λ = 1, pusatnya (2, 0) dengan r² = 4 - (-2/2) = 5 lebih dari 0 (lingkaran nyata). Bagaimana jika nilai λ yang memenuhi tidak ada untuk L2? L2 hanya bisa dicapai jika berkas ditulis simetris αL1 + βL2 = 0 dengan (α, β) = (0, 1). Latihan: tentukan nilai λ pada berkas di atas agar lingkaran berpusat di (1, 0) (hasil: λ = 1/3).</p>

  <h4>Batas Cakupan</h4>
  <p>Jika berkas dibentuk dengan L1 + k·g = 0 (g = garis kuasa), keunggulannya adalah koefisien x² dan y² selalu 1 dan garis kuasa muncul saat k → ∞.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan keistimewaan L1 - L2 = 0 dari Bab 10 sebagai anggota degenerasi berjari-jari tak hingga dari berkas lingkaran. Sumber: Coxeter, H. S. M., &amp; Greitzer, S. L. (1967), Geometry Revisited, Bab 2.3 hlm. 35–37.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi dengan (1 + λ) saat λ = -1, atau mengklaim L2 = 0 tidak termasuk dalam berkas hanya karena tidak ada λ berhingga yang menghasilkan L2.</p>

  </details>

  <details>
  <summary><h3>C. Memilih anggota berkas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan anggota tunggal dari berkas lingkaran L1 + λL2 = 0 yang memenuhi syarat melalui satu titik tertentu P(x0, y0).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi koordinat titik P(x0, y0) ke L1 + λL2 = 0 untuk mencari λ tunggal</li>
    <li>Kasus khusus jika P terletak pada L2 (L2(P) = 0 dan L1(P) ≠ 0) maka anggota berkasnya adalah L2 sendiri</li>
    <li>Kasus terlarang jika P terletak pada garis kuasa L1 - L2 = 0 di mana L1(P) = L2(P) ≠ 0 sehingga λ = -1 (garis kuasa, bukan lingkaran)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Melalui satu titik P(x0, y0) yang bukan titik basis dan tidak berada pada garis kuasa, terdapat tepat satu lingkaran anggota berkas dengan λ = -L1(x0, y0) / L2(x0, y0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung nilai skalar L1(x0, y0) dan L2(x0, y0).</li>
    <li>Jika L2(x0, y0) = 0 dan L1(x0, y0) ≠ 0, jawabannya langsung L2 = 0.</li>
    <li>Jika L2(x0, y0) ≠ 0, hitung λ = -L1(x0, y0)/L2(x0, y0); tolak jika λ = -1 (berarti P di garis kuasa).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Carilah persamaan lingkaran yang melalui perpotongan L1: x² + y² - 2x - 4y + 1 = 0 dan L2: x² + y² - 6x + 2y + 5 = 0 serta melalui titik P(1, 5). Bentuk berkas: L1 + λL2 = 0. Evaluasi di P(1, 5): L1(1, 5) = 1 + 25 - 2 - 20 + 1 = 5; L2(1, 5) = 1 + 25 - 6 + 10 + 5 = 35. Maka 5 + 35λ = 0 → λ = -1/7. Substitusikan λ = -1/7: (x² + y² - 2x - 4y + 1) - (1/7)(x² + y² - 6x + 2y + 5) = 0. Kalikan 7: 6x² + 6y² - 8x - 30y + 2 = 0, dibagi 2 menjadi 3x² + 3y² - 4x - 15y + 1 = 0. Verifikasi di P(1,5): 3 + 75 - 4 - 75 + 1 = 0, tepat! Latihan: cari anggota berkas x² + y² = 4 dan x² + y² - 4x + 2 = 0 yang melalui titik asal O(0,0).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak dapat membentuk lingkaran unik jika titik P yang diberikan adalah salah satu dari dua titik basis (perpotongan L1 dan L2) karena semua anggota berkas melewatinya.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi teknik inti yang langsung diterapkan untuk mencari lingkaran melalui tiga titik pada Bab 15D. Sumber: Kindle, J. H. (1950), Schaum's Outline of Plane and Solid Analytic Geometry, Bab 4 hlm. 44.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba mensubstitusikan titik potong L1 dan L2 ke persamaan berkas untuk mencari λ, yang hanya menghasilkan identitas 0 + λ(0) = 0.</p>

  </details>

  <details>
  <summary><h3>D. Contoh tiga lingkaran sefamili</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan anggota berkas lingkaran yang memenuhi syarat geometris khusus: pusat terletak pada garis tertentu, menyinggung sumbu, atau memiliki jari-jari tertentu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyatakan pusat (a(λ), b(λ)) ke dalam persamaan garis syarat pusat</li>
    <li>Menentukan nilai λ untuk memperoleh anggota berkas berjari-jari minimum atau jari-jari r tertentu</li>
    <li>Menentukan anggota berkas yang menyinggung sumbu X atau sumbu Y</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selain melalui satu titik, sebuah anggota berkas L1 + λL2 = 0 dapat dikunci secara unik oleh satu kendala linear pada koordinat pusat (a(λ), b(λ)) atau kendala kuadratik pada jari-jari r(λ) = r0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Normalisasi berkas menjadi x² + y² + A(λ)x + B(λ)y + C(λ) = 0 dengan λ ≠ -1.</li>
    <li>Ekspresikan pusat a(λ) = -A(λ)/2 dan b(λ) = -B(λ)/2.</li>
    <li>Substitusikan (a(λ), b(λ)) ke garis syarat pusat atau hitung r²(λ) = a(λ)² + b(λ)² - C(λ) = r0², lalu selesaikan untuk λ.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari berkas L1: x² + y² - 4x + 2y - 4 = 0 dan L2: x² + y² + 2x - 6y + 6 = 0, tentukan anggota berkas yang pusatnya terletak pada garis x - y = 0 (yaitu y = x). Susun berkas terstandardisasi untuk λ ≠ -1: A(λ) = (-4 + 2λ)/(1 + λ) dan B(λ) = (2 - 6λ)/(1 + λ). Maka koordinat pusatnya a(λ) = (2 - λ)/(1 + λ) dan b(λ) = (3λ - 1)/(1 + λ). Syarat a(λ) = b(λ) memberi (2 - λ)/(1 + λ) = (3λ - 1)/(1 + λ) → 2 - λ = 3λ - 1 → 4λ = 3 → λ = 3/4. Substitusi λ = 3/4 ke berkas menghasilkan 7x² + 7y² - 10x - 10y + 2 = 0, dengan pusat (5/7, 5/7) yang tepat pada garis y = x. Latihan: tentukan anggota berkas x²+y²-4=0 dan x²+y²-4x=0 yang berjari-jari 5.</p>

  <h4>Batas Cakupan</h4>
  <p>Kendala jari-jari tertentu dapat menghasilkan dua lingkaran anggota berkas (pada kedua sisi garis kuasa) atau tidak ada sama sekali jika lebih kecil dari jari-jari minimum berkas berpotongan.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan analisis parameter berkas (subbab B) dengan rumus pusat-jari-jari (Bab 4). Sumber: Lehmann, C. H. (1942), Analytic Geometry, Bab IV hlm. 117–118.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan (A1 + λA2)/(-2) sebagai absis pusat tanpa membaginya lagi dengan faktor (1 + λ).</p>

  </details>

  <details>
  <summary><h3>E. Berkas melalui satu titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami tiga tipe geometris berkas lingkaran: berkas hiperbolik (dua titik basis), berkas parabolik (bersinggungan di satu titik), dan berkas eliptik (tanpa titik basis nyata dengan titik limit).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Berkas melalui dua titik potong berbeda (hiperbolik)</li>
    <li>Berkas lingkaran saling bersinggungan di satu titik T yang berbagi garis singgung persekutuan (parabolik)</li>
    <li>Berkas lingkaran tak berpotongan beserta dua titik limit (limiting points) berjari-jari nol</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Berkas lingkaran parabolik adalah keluarga semua lingkaran yang saling bersinggungan di satu titik T(x1,y1) dengan garis singgung persekutuan g: ax+by+c=0, berbentuk (x - x1)² + (y - y1)² + k(ax + by + c) = 0 (k ∈ R).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Jika diketahui titik singgung T(x1, y1) dan garis singgung g: ax + by + c = 0, tuliskan berkas lingkaran titik T + k·g = 0: (x - x1)² + (y - y1)² + k(ax + by + c) = 0.</li>
    <li>Setiap nilai k ≠ 0 menghasilkan lingkaran nyata yang menyinggung g tepat di T.</li>
    <li>Untuk menentukan titik limit pada berkas tak berpotongan, cari nilai λ sehingga r²(λ) = 0.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Susunlah persamaan lingkaran yang menyinggung garis 3x + 4y - 10 = 0 tepat di titik T(2, 1) serta melalui titik P(5, 5). Gunakan berkas parabolik dengan lingkaran titik di T(2,1) dan garis kuasa g: (x - 2)² + (y - 1)² + k(3x + 4y - 10) = 0. Substitusikan P(5, 5): (5 - 2)² + (5 - 1)² + k(3(5) + 4(5) - 10) = 0 → 9 + 16 + k(25) = 0 → 25 + 25k = 0 → k = -1. Masukkan k = -1: (x² - 4x + 4) + (y² - 2y + 1) - (3x + 4y - 10) = 0 → x² + y² - 7x - 6y + 15 = 0. Cek: T(2,1) memenuhi 4 + 1 - 14 - 6 + 15 = 0, P(5,5) memenuhi 25 + 25 - 35 - 30 + 15 = 0, dan jarak pusat (3,5; 3) ke garis = |10,5 + 12 - 10|/5 = 12,5/5 = 2,5 = √(12,25 + 9 - 15) = √6,25 = 2,5, tepat! Latihan: cari lingkaran yang menyinggung sumbu X di (4, 0) dan melalui (1, 3).</p>

  <h4>Batas Cakupan</h4>
  <p>Sifat inversi dan transformasi Möbius pada berkas eliptik berada di luar cakupan buku Geometri Analitik dasar ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan metode paling elegan untuk konstruksi lingkaran bersinggungan yang sangat efisien dibanding metode aljabar murni. Sumber: Coxeter, H. S. M., &amp; Greitzer, S. L. (1967), Geometry Revisited, Bab 2.3 hlm. 36–38.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan lingkaran berjari-jari 0 di titik sembarang sebagai dasar berkas parabolik; titik pusat lingkaran nol wajib tepat di titik singgung T(x1,y1).</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Lingkaran melalui tiga titik</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan tiga metode sistematis untuk menentukan lingkaran tunggal yang melalui tiga titik tak segaris: substitusi bentuk umum, perpotongan dua garis sumbu segmen, dan berkas lingkaran, beserta uji kolinearitas dan kasus segitiga siku-siku.</p>

  <details>
  <summary><h3>A. Syarat ketaksegariasan tiga titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji apakah tiga titik A(x1,y1), B(x2,y2), C(x3,y3) tidak segaris (non-kolinear) sebagai syarat mutlak terbentuknya lingkaran luar yang unik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji kesamaan gradien m_AB ≠ m_BC (dengan kehati-hatian pada segmen vertikal)</li>
    <li>Uji determinan luas segitiga bertanda: x1(y2 - y3) + x2(y3 - y1) + x3(y1 - y2) ≠ 0</li>
    <li>Mengapa tiga titik kolinear gagal membentuk sistem persamaan lingkaran yang memiliki solusi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiga titik berbeda A(x1,y1), B(x2,y2), dan C(x3,y3) menentukan tepat satu lingkaran jika dan hanya jika ketiganya tidak segaris (non-kolinear), yakni determinan x1(y2 - y3) + x2(y3 - y1) + x3(y1 - y2) ≠ 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung 2L_segitiga = |x1(y2 - y3) + x2(y3 - y1) + x3(y1 - y2)|.</li>
    <li>Jika nilainya = 0, ketiga titik segaris sehingga tidak ada lingkaran yang melalui ketiganya (lingkaran berdegenerasi menjadi garis lurus).</li>
    <li>Jika nilainya ≠ 0, eksistensi dan ketunggalan lingkaran luar dijamin.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji apakah tiga titik A(1, 2), B(3, 6), dan C(-1, -2) dapat dilalui sebuah lingkaran. Hitung determinan: 1(6 - (-2)) + 3(-2 - 2) + (-1)(2 - 6) = 1(8) + 3(-4) + (-1)(-4) = 8 - 12 + 4 = 0. Karena hasilnya nol (m_AB = (6-2)/(3-1) = 2 dan m_BC = (-2-6)/(-1-3) = 2), ketiga titik segaris pada y = 2x dan tidak ada lingkaran yang melalui ketiganya. Bandingkan dengan A(1, 2), B(3, 6), D(5, 4): determinannya 1(6 - 4) + 3(4 - 2) + 5(2 - 6) = 2 + 6 - 20 = -12 ≠ 0, sehingga ada lingkaran tunggal! Latihan: periksa apakah (0, 1), (2, 5), dan (-3, -5) dapat membentuk lingkaran.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menguji eksistensi lingkaran melalui tiga titik; lingkaran melalui empat titik (segiempat tali busur) memerlukan syarat tambahan uji keanggotaan titik ke-4.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai konsep kolinearitas dari Buku 10–11 sebagai gerbang validasi sebelum menjalankan algoritma konstruksi pada subbab B–D. Sumber: Fuller, G., &amp; Tarwater, D. (1992), Analytic Geometry, Bab 2.1 hlm. 57.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menyusun sistem tiga persamaan untuk tiga titik yang ternyata kolinear, lalu bingung saat eliminasi menghasilkan kontradiksi atau pembagian dengan nol.</p>

  </details>

  <details>
  <summary><h3>B. Menyusun tiga persamaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan persamaan lingkaran x² + y² + Ax + By + C = 0 melalui tiga titik dengan menyusun dan menyelesaikan sistem persamaan linear tiga variabel (SPLTV) untuk A, B, dan C.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi masing-masing (x_i, y_i) ke x² + y² + Ax + By + C = 0 menghasilkan tiga persamaan linear dalam A, B, C</li>
    <li>Eliminasi variabel C secara langsung dengan mengurangkan Persamaan (1) - (2) dan Persamaan (2) - (3)</li>
    <li>Substitusi balik untuk memperoleh C, lalu pengecekan syarat nyata A² + B² - 4C lebih dari 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan mensubstitusikan tiga titik tak segaris (x_i, y_i) ke bentuk umum x² + y² + Ax + By + C = 0, masalah penentuan lingkaran berubah menjadi sistem linear 3×3: x_i A + y_i B + C = -(x_i² + y_i²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tulis tiga persamaan linear: (1) x1 A + y1 B + C = -(x1² + y1²), dan seterusnya untuk titik 2 dan 3.</li>
    <li>Eliminasi C dari pasangan (1)-(2) dan (2)-(3) sehingga tersisa SPLDV dalam A dan B.</li>
    <li>Selesaikan A dan B, lalu substitusi ke salah satu persamaan awal untuk memperoleh C.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Carilah persamaan lingkaran yang melalui A(1, 0), B(0, 1), dan C(3, 4). Substitusikan ke x² + y² + Ax + By + C = 0: (1) 1 + A + C = 0 → A + C = -1; (2) 1 + B + C = 0 → B + C = -1; (3) 25 + 3A + 4B + C = 0 → 3A + 4B + C = -25. Kurangkan (1) - (2): A - B = 0 → A = B. Substitusi B = A dan C = -1 - A ke (3): 3A + 4A + (-1 - A) = -25 → 6A = -24 → A = -4. Jadi B = -4 dan C = -1 - (-4) = 3. Persamaan lingkarannya adalah x² + y² - 4x - 4y + 3 = 0, berpusat di (2, 2) dengan r = √(4 + 4 - 3) = √5. Latihan: gunakan metode SPLTV untuk titik (2, -1), (-1, -2), dan (3, 2).</p>

  <h4>Batas Cakupan</h4>
  <p>SPLTV efisien jika koordinat titik berupa bilangan bulat kecil; bila koordinatnya besar atau pecahan, metode garis sumbu atau berkas sering lebih cepat.</p>

  <h4>Keterkaitan</h4>
  <p>Mengubah masalah geometri kuadratik menjadi aljabar linear murni yang selalu memiliki solusi tunggal bila tiga titik tak segaris. Sumber: Kindle, J. H. (1950), Schaum's Outline of Plane and Solid Analytic Geometry, Bab 4 hlm. 37.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah memindahkan konstanta x_i² + y_i² ke ruas kanan tanpa membalik tanda menjadi negatif.</p>

  </details>

  <details>
  <summary><h3>C. Menyelesaikan pusat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan pusat lingkaran luar segitiga (circumcenter) sebagai perpotongan dua garis sumbu (perpendicular bisector) dari segmen AB dan BC, lalu menghitung jari-jarinya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstruksi titik tengah M_AB dan gradien tegak lurus -1/m_AB untuk garis sumbu segmen AB</li>
    <li>Konstruksi garis sumbu kedua dari segmen BC (atau AC)</li>
    <li>Perpotongan kedua garis sumbu sebagai pusat P(a,b) dan perhitungan r² = PA²</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pusat lingkaran yang melalui A, B, dan C adalah titik perpotongan garis-garis sumbu (garis yang tegak lurus membagi dua sama panjang) sisi-sisi segitiga ABC.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung titik tengah M1 = (A+B)/2 dan gradien AB; susun garis sumbu g1 tegak lurus AB melalui M1.</li>
    <li>Hitung titik tengah M2 = (B+C)/2 dan gradien BC; susun garis sumbu g2 tegak lurus BC melalui M2.</li>
    <li>Potongkan g1 dan g2 untuk mendapat pusat P(a,b), lalu hitung r² = (x1 - a)² + (y1 - b)².</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Gunakan metode garis sumbu untuk mencari lingkaran melalui A(-1, 1), B(3, 1), dan C(3, 5). Perhatikan segmen AB horizontal (y = 1): titik tengahnya M1(1, 1), sehingga garis sumbu g1 adalah garis vertikal x = 1! Segmen BC vertikal (x = 3): titik tengahnya M2(3, 3), sehingga garis sumbu g2 adalah garis horizontal y = 3! Perpotongan g1 dan g2 langsung menghasilkan pusat P(1, 3). Jari-jarinya r = PA = √((-1 - 1)² + (1 - 3)²) = √(4 + 4) = √8. Persamaannya (x - 1)² + (y - 3)² = 8. Untuk kasus umum miring, cara menyusun garis sumbu tetap sama menggunakan y - y_M = (-1/m)(x - x_M). Latihan: cari pusat dan jari-jari melalui (0,0), (4,2), dan (2,4).</p>

  <h4>Batas Cakupan</h4>
  <p>Sangat cepat secara geometris bila salah satu atau dua segmen sejajar sumbu koordinat; tetap berlaku umum untuk setiap segitiga tak degenerasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan geometri klasik segitiga (circumcenter) dengan persamaan garis tegak lurus dari Buku 11. Sumber: Lehmann, C. H. (1942), Analytic Geometry, Bab IV hlm. 104–105.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat garis sumbu yang melalui salah satu titik sudut segitiga (itu garis tinggi atau garis berat), bukan melalui titik tengah segmen.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung dengan berkas lingkaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan persamaan lingkaran melalui tiga titik menggunakan metode berkas lingkaran yang dibentuk dari lingkaran berdiameter AB dan garis AB.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan lingkaran berdiameter AB: (x - x1)(x - x2) + (y - y1)(y - y2) = 0</li>
    <li>Persamaan garis lurus penghubung AB: g_AB(x,y) = 0</li>
    <li>Penyusunan berkas ((x - x1)(x - x2) + (y - y1)(y - y2)) + k · g_AB(x,y) = 0 dan substitusi titik C</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap lingkaran yang melalui A(x1,y1) dan B(x2,y2) dapat dinyatakan sebagai anggota berkas L_AB + k·g_AB = 0, di mana L_AB berdiameter AB dan g_AB adalah garis AB; nilai k dikunci oleh titik ketiga C.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tulis L_AB: (x - x1)(x - x2) + (y - y1)(y - y2) = 0.</li>
    <li>Tulis g_AB: (y2 - y1)(x - x1) - (x2 - x1)(y - y1) = 0.</li>
    <li>Substitusikan koordinat C(x3, y3) ke L_AB + k·g_AB = 0 untuk mendapatkan nilai tunggal k.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Tentukan persamaan lingkaran yang melalui A(1, 2), B(5, 0), dan C(3, 6) dengan metode berkas. Lingkaran berdiameter AB adalah L_AB: (x - 1)(x - 5) + (y - 2)(y - 0) = 0 → x² + y² - 6x - 2y + 5 = 0. Garis melalui A(1,2) dan B(5,0) bergradien -1/2, yakni g_AB: x + 2y - 5 = 0. Bentuk berkasnya: (x² + y² - 6x - 2y + 5) + k(x + 2y - 5) = 0. Substitusikan C(3, 6): (9 + 36 - 18 - 12 + 5) + k(3 + 12 - 5) = 0 → 20 + 10k = 0 → k = -2. Masukkan k = -2: x² + y² - 6x - 2y + 5 - 2x - 4y + 10 = 0 → x² + y² - 8x - 6y + 15 = 0. Cek: A(1,2) → 1+4-8-12+15=0; B(5,0) → 25-40+15=0; C(3,6) → 9+36-24-36+15=0, semua tepat! Latihan: selesaikan ulang contoh subbab B menggunakan metode berkas.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada tiga titik tak segaris; jika C berada di garis g_AB (kolinear), koefisien k akan menjadi 0 tidak dapat menyelesaikan L_AB(C) ≠ 0 (pembagian oleh nol).</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan aplikasi langsung berkas lingkaran Bab 14 untuk meniadakan kebutuhan menyelesaikan SPLTV 3×3. Sumber: Salmon, G. (1879/2005), A Treatise on Conic Sections, Bab VI hlm. 101.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menyusun persamaan lingkaran diameter AB karena tertukar tanda + menjadi - antara suku x dan y.</p>

  </details>

  <details>
  <summary><h3>E. Contoh titik pada sumbu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan kasus cepat lingkaran melalui tiga titik yang membentuk segitiga siku-siku (termasuk titik asal dan titik pada sumbu koordinat) dan memverifikasi ketiganya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat segitiga siku-siku: hipotenusa selalu menjadi diameter lingkaran luar (teorema Thales)</li>
    <li>Kasus khusus titik (0,0), (p,0), dan (0,q) yang langsung memberikan x² + y² - px - qy = 0</li>
    <li>Verifikasi ketiga titik dan pembacaan pusat ((p/2, q/2)) serta jari-jari ½√(p² + q²)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika tiga titik A, B, C membentuk segitiga siku-siku dengan sudut 90° di A (misalnya dua titik pada sumbu X dan Y serta titik ketiga di asal (0,0)), maka sisi miring BC adalah diameter dan pusatnya adalah titik tengah BC.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Periksa apakah dua sisi saling tegak lurus (m1·m2 = -1 atau hasil kali titik vektor AB·AC = 0).</li>
    <li>Jika siku-siku di A, pusat lingkaran adalah titik tengah hipotenusa BC dan r = ½ BC.</li>
    <li>Khusus untuk (0,0), (p,0), (0,q) dengan p,q ≠ 0, persamaan langsung x² + y² - px - qy = 0.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Tentukan persamaan lingkaran yang melalui titik O(0,0), A(6, 0), dan B(0, -8). Karena OA terletak pada sumbu X dan OB pada sumbu Y, ∠AOB = 90°, sehingga AB adalah diameter! Titik tengah AB adalah pusat P((6+0)/2, (0-8)/2) = (3, -4). Kuadrat jari-jarinya r² = 3² + (-4)² = 25 (r = 5). Persamaan bakunya (x - 3)² + (y + 4)² = 25, atau bentuk umum x² + y² - 6x + 8y = 0 (persis pola x² + y² - px - qy = 0 untuk p = 6, q = -8). Verifikasi: (0,0) → 0; (6,0) → 36 - 36 = 0; (0,-8) → 64 - 64 = 0, semua lolos. Latihan: cari lingkaran yang melalui (1, 2), (5, 2), dan (5, 5) dengan uji siku-siku terlebih dahulu.</p>

  <h4>Batas Cakupan</h4>
  <p>Pintasan diameter ini hanya sah bila ketiga titik terbukti membentuk sudut 90°; pada segitiga sembarang tetap harus memakai subbab B, C, atau D.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teorema Thales dari geometri dasar dengan koordinat Cartesius dan menjadi jembatan ke Bab 16D. Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), Precalculus: Mathematics for Calculus, Bab 1.8 hlm. 96.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap segitiga yang memiliki satu titik di (0,0) pasti siku-siku di (0,0); syarat siku-siku hanya berlaku jika dua titik lainnya tepat pada sumbu X dan Y atau vektor sisinya ortogonal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Lingkaran dalam segitiga di koordinat</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan koordinat pusat lingkaran dalam (incenter) dan jari-jari dalam r = L/s suatu segitiga pada bidang koordinat, menentukan titik-titik singgung pada ketiga sisi, serta membandingkan lingkaran dalam dan lingkaran luar pada segitiga khusus.</p>

  <details>
  <summary><h3>A. Pusat dalam dari titik sudut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung koordinat pusat lingkaran dalam (incenter) segitiga ABC pada bidang koordinat menggunakan rumus rata-rata berbobot panjang sisi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penghitungan panjang ketiga sisi a = BC, b = AC, dan c = AB dari koordinat titik sudut</li>
    <li>Rumus pusat dalam I = ((a·x_A + b·x_B + c·x_C)/(a+b+c), (a·y_A + b·y_B + c·y_C)/(a+b+c))</li>
    <li>Bukti konseptual bahwa I adalah perpotongan garis bagi sudut dalam dan selalu berada di interior segitiga</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pusat lingkaran dalam (incenter) I segitiga ABC berpusat di titik potong ketiga garis bagi sudut dalam, yang koordinatnya adalah kombinasi cembung titik sudut berbobot panjang sisi di hadapannya: I = (aA + bB + cC)/(a + b + c).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung panjang sisi-sisi: a = d(B,C), b = d(A,C), c = d(A,B), pastikan a, b, c membentuk segitiga nyata.</li>
    <li>Hitung keliling K = a + b + c.</li>
    <li>Hitung x_I = (a·x_A + b·x_B + c·x_C)/K dan y_I = (a·y_A + b·y_B + c·y_C)/K.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Tentukan koordinat pusat lingkaran dalam segitiga dengan titik sudut A(0, 0), B(4, 0), dan C(0, 3). Panjang sisi di depan A adalah a = BC = √(4² + 3²) = 5; di depan B adalah b = AC = 3; di depan C adalah c = AB = 4. Keliling K = 5 + 3 + 4 = 12. Koordinat pusat dalam I adalah x_I = (5(0) + 3(4) + 4(0))/12 = 12/12 = 1 dan y_I = (5(0) + 3(0) + 4(3))/12 = 12/12 = 1. Jadi pusat lingkaran dalamnya tepat di I(1, 1). Latihan: hitung pusat lingkaran dalam segitiga dengan titik sudut P(0, 0), Q(8, 0), dan R(0, 6).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada lingkaran dalam (incircle) yang selalu di dalam segitiga; lingkaran singgung luar (excircle) tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Memanfaatkan rumus jarak dua titik (Buku 10) dan membedakannya secara tegas dari pusat lingkaran luar (circumcenter, Bab 15C). Sumber: Coxeter, H. S. M., &amp; Greitzer, S. L. (1967), Geometry Revisited, Bab 1.1 hlm. 11–13.</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar pembobotan panjang sisi: mengalikan x_A dengan panjang sisi c (AB) alih-alih panjang sisi a (BC) yang berhadapan dengan sudut A.</p>

  </details>

  <details>
  <summary><h3>B. Jari-jari dalam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung jari-jari lingkaran dalam r = L/s dari luas segitiga L dan setengah keliling s, serta menyusun persamaan lingkaran dalamnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung luas segitiga koordinat L = ½|x_A(y_B - y_C) + x_B(y_C - y_A) + x_C(y_A - y_B)|</li>
    <li>Menghitung setengah keliling s = (a + b + c)/2 dan jari-jari dalam r = L/s</li>
    <li>Verifikasi bahwa jarak dari I ke ketiga garis sisi segitiga bernilai sama dengan r</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jari-jari lingkaran dalam r adalah jarak tegak lurus yang sama dari pusat dalam I ke ketiga sisi segitiga, dirumuskan sebagai r = L / s dengan L luas segitiga dan s = ½(a + b + c).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung luas segitiga L menggunakan rumus determinan koordinat (shoelace formula).</li>
    <li>Hitung setengah keliling s = (a + b + c)/2, lalu tentukan r = L/s.</li>
    <li>Susun persamaan lingkaran dalam: (x - x_I)² + (y - y_I)² = r².</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Melanjutkan segitiga A(0, 0), B(4, 0), C(0, 3) dengan I(1, 1), a = 5, b = 3, c = 4. Setengah keliling s = (5 + 3 + 4)/2 = 6. Luas segitiga L = ½|0(0-3) + 4(3-0) + 0(0-0)| = ½(12) = 6 satuan luas. Maka jari-jari dalam r = L/s = 6/6 = 1. Persamaan lingkaran dalamnya adalah (x - 1)² + (y - 1)² = 1. Cek jarak dari I(1, 1) ke sisi miring BC (3x + 4y - 12 = 0): d = |3(1) + 4(1) - 12|/√(3² + 4²) = |-5|/5 = 1 = r, tepat! Latihan: tentukan persamaan lingkaran dalam segitiga dengan titik sudut (-3, 0), (3, 0), dan (0, 4).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk setiap segitiga tak degenerasi (L lebih dari 0); bila L = 0 (tiga titik segaris), lingkaran dalam tidak eksis.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan rumus luas determinan dan jarak titik ke garis (Buku 11) untuk memvalidasi persamaan lingkaran. Sumber: Posamentier, A. S., &amp; Salkind, C. T. (1996), Challenging Problems in Geometry, Bab 1 hlm. 32–34.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan keliling penuh K = a + b + c sebagai pembagi alih-alih setengah keliling s = (a + b + c)/2, menghasilkan jari-jari setengah dari nilai sebenarnya.</p>

  </details>

  <details>
  <summary><h3>C. Contoh segitiga siku-siku</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan rumus khusus jari-jari dalam segitiga siku-siku r = (a + b - c)/2 pada bidang koordinat dan menguji persinggungan ketiga sisinya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembuktian geometris r = (a + b - c)/2 (dengan c hipotenusa) dari kesamaan dua garis singgung dari titik sudut</li>
    <li>Penentuan cepat pusat dalam segitiga siku-siku yang dua sisinya sejajar sumbu koordinat</li>
    <li>Perhitungan koordinat ketiga titik singgung pada sisi-sisi segitiga</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada segitiga siku-siku dengan panjang kaki siku-siku a, b dan hipotenusa c, jari-jari lingkaran dalam adalah r = (a + b - c)/2, dan jarak titik singgung dari sudut siku-siku tepat sebesar r.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Verifikasi bahwa segitiga siku-siku (misal dengan uji Pythagoras a² + b² = c²).</li>
    <li>Hitung r = (a + b - c)/2.</li>
    <li>Tentukan titik singgung pada tiap sisi sebagai proyeksi tegak lurus pusat I atau dengan jarak (s - a), (s - b), (s - c) dari sudut terkait.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Diketahui segitiga siku-siku dengan titik sudut P(2, 1), Q(14, 1), dan R(2, 6). Panjang sisi horizontal PQ = 12, sisi vertikal PR = 5, dan hipotenusa QR = √(12² + 5²) = 13. Jari-jari dalamnya r = (12 + 5 - 13)/2 = 4/2 = 2. Karena siku-siku di P(2, 1) dengan sisi sejajar sumbu X ke kanan dan sumbu Y ke atas, pusat dalam I terletak pada jarak r = 2 dari kedua kaki siku-siku: I(2 + 2, 1 + 2) = (4, 3). Persamaan lingkaran dalamnya (x - 4)² + (y - 3)² = 4. Titik singgungnya pada PQ adalah (4, 1), pada PR adalah (2, 3), dan pada QR (garis 5x + 12y - 82 = 0) adalah perpotongan dengan garis normal 12x - 5y - 33 = 0, yaitu (796/169, 417/169). Latihan: tentukan persamaan lingkaran dalam dan titik singgung pada kaki siku-siku segitiga (-1, -2), (7, -2), dan (-1, 4).</p>

  <h4>Batas Cakupan</h4>
  <p>Pintasan r = (a + b - c)/2 khusus hanya untuk segitiga siku-siku; segitiga lancip atau tumpul wajib memakai r = L/s.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan kesamaan panjang dua segmen singgung dari sudut segitiga (Bab 8A) dalam konteks lingkaran dalam segitiga. Sumber: Coxeter, H. S. M., &amp; Greitzer, S. L. (1967), Geometry Revisited, Bab 1.1 hlm. 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai rumus r = (a + b - c)/2 pada segitiga sembarang yang bukan siku-siku, atau lupa menggeser koordinat pusat dari titik sudut siku-siku yang bukan di (0,0).</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa singgungan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan dan menghitung jarak antara pusat lingkaran dalam (I) dan pusat lingkaran luar (O) pada segitiga di koordinat, serta memverifikasi teorema Euler d² = R(R - 2r).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan serentak pusat dalam I(x_I, y_I), r dan pusat luar O(x_O, y_O), R pada segitiga koordinat</li>
    <li>Pembuktian verifikasi jarak IO = √(R(R - 2r)) dan ketidaksamaan Euler R ≥ 2r</li>
    <li>Kasus segitiga siku-siku di mana pusat luar O adalah titik tengah hipotenusa</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Euler pada geometri segitiga menyatakan bahwa jarak d antara pusat lingkaran luar (berjari-jari R) dan pusat lingkaran dalam (berjari-jari r) memenuhi d² = R² - 2Rr, yang menyiratkan R ≥ 2r.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tentukan (x_I, y_I) dan r (dari Bab 16A–B) serta (x_O, y_O) dan R (dari Bab 15).</li>
    <li>Hitung jarak IO = √((x_O - x_I)² + (y_O - y_I)²).</li>
    <li>Verifikasi bahwa IO² tepat sama dengan R(R - 2r).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada segitiga siku-siku A(0, 0), B(6, 0), C(0, 8): panjang sisi a = 10, b = 8, c = 6. Pusat lingkaran dalamnya I(2, 2) dengan r = (6 + 8 - 10)/2 = 2. Sementara pusat lingkaran luarnya O adalah titik tengah hipotenusa BC, yakni O(3, 4) dengan jari-jari luar R = ½(10) = 5. Hitung jarak antara kedua pusat: IO = √((3 - 2)² + (4 - 2)²) = √(1 + 4) = √5. Cek rumus Euler: √(R(R - 2r)) = √(5(5 - 2(2))) = √(5 × 1) = √5, sama persis! Ini juga mengonfirmasi syarat keabsahan R = 5 ≥ 2r = 4. Latihan: uji teorema Euler untuk segitiga sama kaki (-4, 0), (4, 0), dan (0, 3).</p>

  <h4>Batas Cakupan</h4>
  <p>Verifikasi berfokus pada pasangan lingkaran dalam dan luar; garis Euler (hubungan O, G, H) di luar fokus utama buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 15 (lingkaran luar) dan Bab 16 (lingkaran dalam) dalam satu kesatuan verifikasi teoretis yang ketat. Sumber: Coxeter, H. S. M., &amp; Greitzer, S. L. (1967), Geometry Revisited, Bab 1.5 hlm. 19–20.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira pusat lingkaran dalam dan pusat lingkaran luar selalu berimpit; keduanya hanya berimpit (d = 0 ⟺ R = 2r) pada segitiga sama sisi.</p>

  </details>

  <details>
  <summary><h3>E. Contoh segitiga sama sisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis posisi dan persamaan lingkaran dalam serta lingkaran luar pada segitiga sama sisi dan segitiga sama kaki di bidang Cartesius.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Berimpitnya pusat dalam, pusat luar, dan titik berat pada segitiga sama sisi (I = O = G)</li>
    <li>Hubungan tepat R = 2r dan r = (s√3)/6 pada segitiga sama sisi bersisi s</li>
    <li>Penentuan simetri sumbu pada segitiga sama kaki di bidang koordinat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada segitiga sama sisi dengan panjang sisi s, titik berat (A+B+C)/3 sekaligus merupakan pusat lingkaran dalam dan lingkaran luar, dengan jari-jari dalam r = (s√3)/6 dan jari-jari luar R = (s√3)/3 = 2r.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Verifikasi ketiga panjang sisi sama: AB = BC = AC = s.</li>
    <li>Hitung pusat tunggal I = O = ((x_A+x_B+x_C)/3, (y_A+y_B+y_C)/3).</li>
    <li>Susun persamaan lingkaran dalam dengan r² = s²/12 dan lingkaran luar dengan R² = s²/3.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Diketahui segitiga sama sisi dengan titik sudut A(-3, 0), B(3, 0), dan C(0, 3√3). Cek panjang sisi: AB = 6, AC = √(3² + (3√3)²) = √(9 + 27) = 6, BC = 6 (terbukti sama sisi s = 6). Pusat dalam sekaligus pusat luarnya adalah titik berat G = ((-3+3+0)/3, (0+0+3√3)/3) = (0, √3). Jari-jari lingkaran dalamnya r = (6√3)/6 = √3, sehingga persamaan lingkaran dalamnya adalah x² + (y - √3)² = 3. Jari-jari lingkaran luarnya R = 2√3, sehingga persamaan lingkaran luarnya x² + (y - √3)² = 12. Latihan: tentukan persamaan lingkaran dalam segitiga sama kaki dengan titik sudut (-5, 0), (5, 0), dan (0, 12).</p>

  <h4>Batas Cakupan</h4>
  <p>Koordinat segitiga sama sisi di bidang rasional selalu melibatkan paling sedikit satu titik berkoordinat irasional (mengandung √3) jika dua titiknya bulat.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bahasan lingkaran segitiga dengan kasus simetri maksimal R = 2r sebelum masuk ke aplikasi radar dan sinyal di Bab 17–18. Sumber: Posamentier, A. S., &amp; Salkind, C. T. (1996), Challenging Problems in Geometry, Bab 1 hlm. 35.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan (A+B+C)/3 sebagai pusat lingkaran dalam pada segitiga sama kaki yang bukan sama sisi; pada segitiga sama kaki pusat dalam dan titik berat hanya berada pada sumbu simetri yang sama namun koordinatnya berbeda.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Penerapan lingkaran pada radar</h2></summary>

<p><strong>Catatan:</strong> Bab ini memodelkan sistem radar 2D pada bidang Cartesius dengan jangkauan sebagai jari-jari dan posisi pemancar sebagai pusat, mencakup uji deteksi target bergerak, konfigurasi dua radar bersinggungan, serta analisis zona buta.</p>

  <details>
  <summary><h3>A. Jangkauan sebagai jari-jari</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memodelkan cakupan radar isotropik sebagai cakram lingkaran (x - a)² + (y - b)² ≤ R² dengan skala satuan koordinat yang konsisten.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penerjemahan radius sapuan maksimum R menjadi parameter jari-jari lingkaran</li>
    <li>Konversi skala peta (misal 1 satuan koordinat = 10 km) sebelum menyusun persamaan</li>
    <li>Pembedaan batas jangkauan efektif (keliling) dan seluruh zona deteksi (cakram tertutup)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jangkauan sapuan sebuah stasiun radar omnidireksional di posisi P(a, b) dengan radius maksimum R dimodelkan oleh cakram tertutup D = {(x, y) ∈ R² | (x - a)² + (y - b)² ≤ R²}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Konversikan seluruh jarak fisik ke satuan grid peta yang seragam.</li>
    <li>Tetapkan pusat P(a,b) dan radius R lebih dari 0.</li>
    <li>Tuliskan pertidaksamaan cakupan (x - a)² + (y - b)² ≤ R².</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah radar pengawas maritim ditempatkan di pelabuhan pada koordinat P(4, -2) pada peta bergrid 1 satuan = 5 km. Jika radar memiliki jangkauan maksimum 65 km, maka jari-jari dalam satuan grid adalah R = 65 / 5 = 13 satuan. Persamaan batas jangkauannya adalah (x - 4)² + (y + 2)² = 169, dan daerah cakupan penuhnya (x - 4)² + (y + 2)² ≤ 169. Luas wilayah laut yang dipantau radar adalah π(65)² = 4225π ≈ 13.273,2 km². Latihan: susun pertidaksamaan cakupan radar di (-3, 5) dengan radius 40 km pada skala 1 satuan = 10 km.</p>

  <h4>Batas Cakupan</h4>
  <p>Model mengasumsikan gelombang radar merambat bebas hambatan (tanpa efek kelengkungan bumi maupun penghalang topografi) di bidang datar.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan model pertidaksamaan cakram dari Bab 1E dan Bab 5 ke dalam skenario pemantauan spasial nyata. Sumber: Anton, H., &amp; Rorres, C. (2013), Elementary Linear Algebra / Analytic Geometry Applications, Bab 1.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan satuan fisik (km) dengan satuan grid peta (misalnya memasukkan R = 65 langsung ke persamaan padahal koordinat pusat dalam grid 5 km).</p>

  </details>

  <details>
  <summary><h3>B. Posisi pusat pemancar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan koordinat optimal stasiun radar agar mampu menjangkau sejumlah titik pengamatan kritis atau menyentuh batas wilayah tertentu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menentukan lokasi stasiun radar di antara dua titik batas menggunakan lingkaran berdiameter</li>
    <li>Menentukan posisi pusat radar yang berjarak sama terhadap tiga pos pantau (circumcenter)</li>
    <li>Menghitung radius minimum yang diperlukan dari pusat tetap agar seluruh titik target tercakup</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Radius minimum R_min dari radar berpusat tetap P(a,b) agar seluruh titik target T_1, ..., T_n terpantau adalah R_min = max_i d(P, T_i); jika posisi P boleh dipilih untuk 3 titik tak segaris, pusat optimal berimpit dengan pusat lingkaran luar atau setengah diameter terpanjang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Untuk pusat tetap P(a,b), hitung d(P, T_i) untuk setiap titik target T_i dan ambil nilai maksimumnya sebagai R_min.</li>
    <li>Untuk mencari pusat P yang berjarak sama ke tiga pos pantau A, B, C, gunakan metode Bab 15.</li>
    <li>Pastikan setiap titik target memenuhi (x_i - a)² + (y_i - b)² ≤ R².</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah radar akan dipasang di titik P pada garis jalan raya y = 2 agar berjarak sama dari dua pulau kecil A(1, 5) dan B(7, -1), lalu jangkauannya harus mencakup pos C(6, 6). Pertama, pusat P(a, 2) berjarak sama ke A dan B: (a - 1)² + (2 - 5)² = (a - 7)² + (2 + 1)² → a² - 2a + 10 = a² - 14a + 58 → 12a = 48 → a = 4, sehingga P(4, 2). Jarak PA = √((4-1)² + (2-5)²) = √18 = 3√2 ≈ 4,24. Jarak PC = √((6-4)² + (6-2)²) = √(4 + 16) = √20 = 2√5 ≈ 4,47. Agar ketiganya tercakup, radius minimum radar harus R_min = √20 satuan. Latihan: tentukan posisi radar di sumbu X yang mencakup (2, 4) dan (8, 2) dengan radius minimum.</p>

  <h4>Batas Cakupan</h4>
  <p>Optimasi dibatasi pada maksimum 3 titik atau pusat pada garis kendala linear sederhana (tanpa pemrograman non-linear umum).</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan konstruksi jarak ke titik (Bab 2C) dan lingkaran luar tiga titik (Bab 15) untuk perancangan lokasi infrastruktur. Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), Precalculus: Mathematics for Calculus, Bab 1.8 hlm. 96.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih R_min dari rata-rata jarak ke target bukan nilai maksimumnya, sehingga target terjauh tidak terjangkau.</p>

  </details>

  <details>
  <summary><h3>C. Titik terdeteksi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji deteksi objek diam maupun menentukan selang waktu/segmen lintasan objek bergerak lurus yang masuk ke dalam jangkauan radar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji posisi objek diam terhadap cakram radar (terdeteksi kuat, di ambang batas, atau di luar jangkauan)</li>
    <li>Pemodelan lintasan kapal/pesawat sebagai garis lurus atau lintasan parametrik x(t), y(t)</li>
    <li>Menentukan titik masuk, titik keluar, serta durasi waktu target berada di dalam jangkauan radar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Target bergerak sepanjang lintasan parametrik (x(t), y(t)) terdeteksi oleh radar P(a,b) berjari-jari R pada himpunan waktu t yang memenuhi (x(t) - a)² + (y(t) - b)² ≤ R².</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Untuk target diam Q(x0, y0), hitung nilai uji (x0 - a)² + (y0 - b)² dan bandingkan dengan R².</li>
    <li>Untuk target bergerak lurus dengan kecepatan konstan (x0 + vx·t, y0 + vy·t), substitusikan ke (x - a)² + (y - b)² = R² untuk mendapat t_masuk dan t_keluar.</li>
    <li>Hitung lama deteksi Δt = t_keluar - t_masuk dan panjang lintasan terpantau.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah radar di O(0, 0) memiliki jangkauan R = 10 km. Sebuah kapal bergerak lurus dari titik awal A(-12, 6) menuju timur sejajar sumbu X dengan kecepatan 4 km/jam, sehingga posisinya pada waktu t jam (t ≥ 0) adalah x(t) = -12 + 4t dan y(t) = 6. Kapal terdeteksi saat (-12 + 4t)² + 6² ≤ 100 → (-12 + 4t)² ≤ 64 → -8 ≤ -12 + 4t ≤ 8 → 4 ≤ 4t ≤ 20 → 1 ≤ t ≤ 5. Jadi kapal masuk radar pada t = 1 jam di (-8, 6), mencapai jarak terdekat di (0, 6) pada t = 3 jam (jarak 6 km), dan keluar radar pada t = 5 jam di (8, 6). Total durasi deteksi = 4 jam sepanjang tali busur 16 km. Latihan: tentukan jarak terdekat dan durasi deteksi jika kapal bergerak sepanjang garis y = x + 2 dari (-10, -8) berkecepatan √2 km/jam.</p>

  <h4>Batas Cakupan</h4>
  <p>Lintasan target dimodelkan bergerak lurus beraturan pada bidang datar tanpa manuver belok.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan secara langsung perpotongan garis dan lingkaran serta panjang tali busur (Bab 12) dalam bentuk kinematika linear sederhana. Sumber: Kindle, J. H. (1950), Schaum's Outline of Plane and Solid Analytic Geometry, Bab 4 hlm. 43.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil akar negatif dari waktu t ketika lintasan dimulai sudah di dalam lingkaran (jika t_masuk kurang dari 0, maka durasi sejak t = 0 adalah t_keluar - 0).</p>

  </details>

  <details>
  <summary><h3>D. Contoh dua radar bersinggungan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang konfigurasi dua stasiun radar yang saling bersinggungan luar maupun beririsan agar membentuk koridor pantau kontinu tanpa celah pada garis penghubungnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat dua radar bersinggungan luar: jarak stasiun d = R1 + R2 untuk kesinambungan di garis sentral</li>
    <li>Koordinat titik transisi (handoff) tepat di titik singgung antara kedua cakupan radar</li>
    <li>Konfigurasi irisan dua radar untuk menjaga lebar koridor pengawasan minimum w di sepanjang jalur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua radar P1(R1) dan P2(R2) bersinggungan luar membentuk cakupan berkesinambungan sepanjang garis P1P2 dengan tepat satu titik serah-terima T di mana d(P1, P2) = R1 + R2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tetapkan posisi P1, P2 dan periksa apakah d(P1, P2) = R1 + R2.</li>
    <li>Tentukan titik serah-terima T = (R2·P1 + R1·P2)/(R1 + R2).</li>
    <li>Jika disyaratkan lebar zona pantau minimal 2h tegak lurus garis sentral, maka d(P1, P2) harus diperpendek hingga √(R1² - h²) + √(R2² - h²).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua radar dipasang di P1(-3, 1) dengan radius R1 = 5 satuan dan P2(9, 6) dengan radius R2 = 8 satuan. Jarak kedua radar adalah d = √((9 - (-3))² + (6 - 1)²) = √(12² + 5²) = √169 = 13 satuan. Karena d = 13 = 5 + 8 = R1 + R2, kedua radar bersinggungan luar! Titik kontak serah-terima sinyalnya adalah T = ((8(-3) + 5(9))/13, (8(1) + 5(6))/13) = (21/13, 38/13). Persamaan garis singgung persekutuan (batas serah-terima) di T adalah L1 - L2 = 0: dari L1: x² + y² + 6x - 2y - 15 = 0 dan L2: x² + y² - 18x - 12y + 53 = 0, didapat 24x + 10y - 68 = 0 → 12x + 5y - 34 = 0. Latihan: tentukan jarak maksimum dua radar berjari-jari 10 km agar koridor di antara keduanya memiliki lebar irisan paling sedikit 12 km (hasil: d = 16 km).</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis dua radar hanya pada konfigurasi stasioner; pengaturan jaringan banyak radar dibahas di Bab 18.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 11B (bersinggungan luar) dan Bab 10 (garis kuasa sebagai garis batas handoff). Sumber: Fuller, G., &amp; Tarwater, D. (1992), Analytic Geometry, Bab 2.2 hlm. 65.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap dua radar bersinggungan luar sudah cukup menutup jalur berlebar tertentu; padahal di sebelah kiri-kanan titik singgung T langsung muncul celah berbentuk baji yang tak terpantau.</p>

  </details>

  <details>
  <summary><h3>E. Daerah jangkauan lemah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memodelkan zona cincin (annulus) jangkauan lemah di tepi radar dan zona buta (blind zone) di dekat pusat akibat sudut elevasi minimum antena.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemodelan zona buta dekat pusat (cone of silence) dengan pertidaksamaan (x - a)² + (y - b)² kurang dari r_min²</li>
    <li>Pemodelan zona jangkauan optimal r_min ≤ d ≤ r_opt dan zona sinyal lemah r_opt kurang dari d ≤ R_maks sebagai annulus</li>
    <li>Menghitung luas masing-masing zona dan menguji posisi titik ke dalam tiga kategori zona</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daerah cincin (annulus) di sekitar pusat P(a,b) antara radius dalam r1 dan radius luar r2 (0 kurang dari r1 kurang dari r2) didefinisikan sebagai A = {(x, y) ∈ R² | r1² ≤ (x - a)² + (y - b)² ≤ r2²} dengan luas π(r2² - r1²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tentukan radius zona buta r_0, batas sinyal kuat r_1, dan batas sinyal maksimum r_2.</li>
    <li>Evaluasi kuadrat jarak d² = (x - a)² + (y - b)² untuk titik uji.</li>
    <li>Klasifikasikan: d kurang dari r_0 (zona buta), r_0 ≤ d ≤ r_1 (kuat), r_1 kurang dari d ≤ r_2 (lemah), d lebih dari r_2 (tak terdeteksi).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah radar di pusat P(2, -3) memiliki zona buta radius r_0 = 2 km, zona deteksi kuat hingga r_1 = 8 km, dan zona deteksi lemah antara 8 km hingga r_2 = 10 km. Wilayah jangkauan lemah memenuhi 64 kurang dari (x - 2)² + (y + 3)² ≤ 100. Luas zona kuat adalah π(8² - 2²) = 60π km², sedangkan luas zona lemah adalah π(10² - 8²) = 36π km². Uji tiga kapal: kapal K1(3, -2) memiliki d² = 1 + 1 = 2 kurang dari 4 (berada di zona buta!); kapal K2(7, 2) memiliki d² = 25 + 25 = 50 ∈ [4, 64] (deteksi kuat); kapal K3(11, -3) memiliki d² = 81 ∈ (64, 100] (jangkauan lemah). Latihan: tentukan batas koordinat pada sumbu X yang masuk ke zona jangkauan lemah radar tersebut (y = 0 → (x-2)² + 9 ∈ (64, 100]).</p>

  <h4>Batas Cakupan</h4>
  <p>Zona lemah dimodelkan sebagai cincin konsentris ideal tanpa mempertimbangkan redaman arah (directional gain).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17 dengan menggabungkan sistem pertidaksamaan lingkaran konsentris dan klasifikasi posisi titik Bab 5. Sumber: Lehmann, C. H. (1942), Analytic Geometry, Bab IV hlm. 105.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung luas zona lemah sebagai π(r_2 - r_1)² alih-alih π(r_2² - r_1²); pada contoh di atas π(10 - 8)² = 4π sangat keliru dibanding 36π.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus jangkauan sinyal</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini mengintegrasikan seluruh konsep lingkaran koordinat ke dalam kajian kasus jaringan menara pemancar seluler: pemetaan grid, klasifikasi wilayah layanan tunggal/tumpang tindih, titik potong batas jangkauan, garis kuasa pembatas sel, dan penaksiran luas irisan.</p>

  <details>
  <summary><h3>A. Memetakan menara pemancar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan jaringan beberapa menara pemancar seluler (BTS) berjari-jari berbeda ke dalam sistem koordinat Cartesius dan menyusun persamaan masing-masing sel layanan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penetapan titik acuan asal O(0,0) dan sumbu arah mata angin (Timur = +X, Utara = +Y)</li>
    <li>Penyusunan persamaan baku dan bentuk umum untuk setiap menara M_i(a_i, b_i) beradius R_i</li>
    <li>Pemeriksaan jarak antar-menara d_ij untuk menentukan pasangan sel yang saling tumpang tindih</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta sel layanan jaringan terdiri atas sekumpulan cakram C_i = {(x,y) | (x - a_i)² + (y - b_i)² ≤ R_i²}; dua sel saling tumpang tindih bila d(M_i, M_j) kurang dari R_i + R_j dan sel tidak saling melingkupi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tetapkan pusat O(0,0) dan tuliskan koordinat setiap menara M_i(a_i, b_i) serta radius R_i.</li>
    <li>Susun persamaan batas sel L_i: (x - a_i)² + (y - b_i)² = R_i².</li>
    <li>Buat matriks/daftar jarak antar-menara d_ij = √((a_j - a_i)² + (b_j - b_i)²) untuk memetakan pasangan sel yang berpotongan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah kawasan kota dipetakan dengan pusat kota O(0,0) (1 satuan = 1 km). Tiga menara pemancar dipasang di M1(0, 0) dengan radius R1 = 5 km, M2(6, 0) dengan radius R2 = 5 km, dan M3(3, 6) dengan radius R3 = 4 km. Persamaan batasnya: L1: x² + y² = 25; L2: (x - 6)² + y² = 25; L3: (x - 3)² + (y - 6)² = 16. Cek jarak antar-menara: d12 = 6 kurang dari 5 + 5 = 10 (M1 dan M2 tumpang tindih); d13 = √(9 + 36) = √45 ≈ 6,71 kurang dari 5 + 4 = 9 (M1 dan M3 tumpang tindih); d23 = √(9 + 36) = √45 ≈ 6,71 kurang dari 5 + 4 = 9 (M2 dan M3 tumpang tindih). Latihan: jika menara keempat M4(-7, 0) beradius 2 km ditambahkan, periksa apakah M4 tumpang tindih dengan M1 (d14 = 7 = 5 + 2, tepat bersinggungan luar!).</p>

  <h4>Batas Cakupan</h4>
  <p>Menggunakan pemodelan sel melingkar ideal (bukan poligon Voronoi atau heksagonal beraturan) sebagai representasi analitik dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 2 (persamaan pusat sembarang) dan Bab 11 (jarak antar-pusat) untuk membangun model jaringan multi-menara. Sumber: Riddle, D. F. (1996), Analytic Geometry, Bab 4.2 hlm. 147.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa batas bawah |R_i - R_j| kurang dari d_ij sebelum menyimpulkan dua sel berpotongan, padahal salah satu sel kecil bisa saja seluruhnya di dalam sel besar.</p>

  </details>

  <details>
  <summary><h3>B. Menentukan wilayah terlayani</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengklasifikasikan titik pengguna pada peta jaringan ke dalam daerah tanpa sinyal, layanan tunggal, irisan dua sel (handover), atau irisan tiga sel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi simultan tanda L_i(x_u, y_u) untuk semua menara pada lokasi pengguna U(x_u, y_u)</li>
    <li>Penerjemahan operasi himpunan (gabungan C1 ∪ C2, irisan C1 ∩ C2, selisih C1 \ C2) ke dalam sistem pertidaksamaan</li>
    <li>Penentuan segmen batas wilayah terlayani pada jalan utama (misalnya sepanjang sumbu X atau garis lurus)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik pengguna U(x_u, y_u) masuk ke wilayah layanan tunggal menara M1 saja jika L1(U) ≤ 0 dan L_i(U) lebih dari 0 untuk semua i ≠ 1; masuk ke wilayah tumpang tindih dua menara jika L1(U) ≤ 0 dan L2(U) ≤ 0 sekaligus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung nilai L_i(U) = (x_u - a_i)² + (y_u - b_i)² - R_i² untuk setiap menara i.</li>
    <li>Hitung banyaknya indeks i yang memenuhi L_i(U) ≤ 0 (0 = blank spot, 1 = tunggal, ≥ 2 = tumpang tindih).</li>
    <li>Untuk mengecek sepanjang jalan g: y = mx + c, potongkan g dengan setiap L_i untuk melihat interval cakupan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Menggunakan jaringan tiga menara pada subbab A: M1(0,0) R1=5, M2(6,0) R2=5, M3(3,6) R3=4. Uji empat pengguna: U1(-2, 2) memberi L1 = 4+4-25 = -17 ≤ 0, L2 = 64+4-25 = 43 lebih dari 0, L3 = 25+16-16 = 25 lebih dari 0 → dilayani M1 saja. U2(3, 1) memberi L1 = 9+1-25 = -15 ≤ 0, L2 = 9+1-25 = -15 ≤ 0, L3 = 0+25-16 = 9 lebih dari 0 → wilayah handover M1 ∩ M2. U3(3, 3) memberi L1 = 9+9-25 = -7 ≤ 0, L2 = -7 ≤ 0, L3 = 0+9-16 = -7 ≤ 0 → terlayani ketiga menara sekaligus! U4(-5, 4) memberi L1 = 16 lebih dari 0, L2 = 112 lebih dari 0, L3 = 52 lebih dari 0 → blank spot (tanpa sinyal). Latihan: uji lokasi (1, 4) dan (7, 3) pada peta jaringan yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memodelkan kekuatan sinyal bertingkat (dBm) selain indikator biner terlayani (≤ R²) dan tidak terlayani (lebih dari R²).</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan uji posisi titik Bab 5 secara kolektif dalam sistem pertidaksamaan multi-lingkaran. Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), Precalculus: Mathematics for Calculus, Bab 1.8 hlm. 95.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menafsirkan L1 ≤ 0 atau L2 ≤ 0 (gabungan seluruh wilayah terlayani) sebagai L1 ≤ 0 dan L2 ≤ 0 (irisan wilayah tumpang tindih).</p>

  </details>

  <details>
  <summary><h3>C. Titik potong jangkauan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan koordinat sudut-sudut wilayah irisan (titik potong batas jangkauan dua menara) dan panjang zona serah-terima sinyal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengurangkan dua persamaan batas cakupan L_i - L_j = 0 untuk mendapatkan garis pembatas irisan</li>
    <li>Menyelesaikan koordinat kedua titik potong batas jangkauan secara eksak</li>
    <li>Mengukur lebar maksimum dan panjang tali busur persekutuan zona tumpang tindih</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Zona irisan dua menara M1 dan M2 berbentuk lensa bikonveks yang dibatasi oleh dua busur lingkaran dan dua titik sudut simetris P_atas dan P_bawah hasil perpotongan L1 = 0 dan L2 = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Bentuk garis kuasa L1 - L2 = 0 dari dua batas sel menara.</li>
    <li>Substitusikan ke salah satu persamaan batas untuk menemukan dua titik sudut lensa P_atas dan P_bawah.</li>
    <li>Hitung lebar lensa sepanjang garis sentral yakni (R1 + R2) - d12, dan panjang tali busur P_atas P_bawah.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Tentukan koordinat titik sudut zona tumpang tindih antara menara M1(0,0) R1 = 5 dan M2(6,0) R2 = 5. Persamaan batasnya L1: x² + y² - 25 = 0 dan L2: x² + y² - 12x + 11 = 0. Kurangkan L1 - L2 = 0: 12x - 36 = 0 → x = 3. Substitusi x = 3 ke L1: 9 + y² = 25 → y² = 16 → y = ±4. Jadi kedua titik sudut lensa jangkauan adalah (3, 4) dan (3, -4). Panjang tali busur pembatasnya adalah 4 - (-4) = 8 km, sedangkan lebar lensa sepanjang sumbu X adalah dari x = 6 - 5 = 1 hingga x = 5, yakni 4 km (sama dengan R1 + R2 - d12 = 10 - 6 = 4 km). Latihan: tentukan kedua titik potong batas jangkauan M1(0,0) R1=5 dengan M3(3,6) R3=4.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada irisan sepasang menara; batas lensa tiga menara sekaligus hanya diidentifikasi batas luarnya.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 13 (titik potong dua lingkaran) untuk memetakan titik kritis batas sel komunikasi. Sumber: Lehmann, C. H. (1942), Analytic Geometry, Bab IV hlm. 115.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menghitung lebar irisan sebagai d12 - |R1 - R2| alih-alih R1 + R2 - d12.</p>

  </details>

  <details>
  <summary><h3>D. Menafsirkan peta sinyal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan garis kuasa dan kuasa titik untuk menentukan sel mana yang paling kuat menjangkau suatu posisi pengguna dan memetakan garis batas perpindahan sel (handover).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penafsiran garis kuasa L_i - L_j = 0 sebagai batas di mana selisih kuadrat jarak ke M_i dan M_j dikompensasi selisih R_i² dan R_j²</li>
    <li>Kasus R1 = R2 di mana garis kuasa berimpit tepat dengan garis sumbu (perpendicular bisector) M1M2</li>
    <li>Menentukan menara yang paling dominan di titik U(x_u, y_u) melalui perbandingan nilai kuasa ternormalisasi atau jarak ke pusat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk dua menara beradius sama R, batas wilayah terdekat adalah garis sumbu M1M2 yang identik dengan garis kuasa L1 - L2 = 0; bila radius berbeda (R1 ≠ R2), titik pada garis kuasa memiliki selisih kuadrat jarak d1² - d2² = R1² - R2² (kuasa sama).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung nilai kuasa L_i(U) = d_i² - R_i² untuk tiap menara (semakin negatif berarti semakin dalam di jangkauan sel i).</li>
    <li>Susun garis kuasa L1 - L2 = 0 sebagai garis batas keseimbangan dua sel.</li>
    <li>Pada kondisi R1 = R2, sisi garis kuasa yang dekat ke M1 memenuhi L1(U) kurang dari L2(U) (sinyal M1 lebih dekat).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Tinjau dua menara dengan radius berbeda: M1(0, 0) beradius R1 = 6 dan M2(8, 0) beradius R2 = 4. Garis kuasa kedua lingkaran adalah (x² + y² - 36) - ((x - 8)² + y² - 16) = 0 → 16x - 84 = 0 → x = 5,25. Perhatikan bahwa meskipun titik tengah M1M2 adalah x = 4, garis batas keseimbangan jangkauan bergeser ke x = 5,25 mendekati menara beradius lebih kecil M2! Untuk pengguna di U(5, 1), jarak ke M1 adalah √26 ≈ 5,10 (85% dari R1, L1 = -10) sedangkan ke M2 adalah √10 ≈ 3,16 (79% dari R2, L2 = -6). Jadi menurut nilai kuasa L1 kurang dari L2 (-10 kurang dari -6), U lebih dalam masuk ke sel M1 secara absolut, sementara garis sumbu jarak fisik tetap di x = 4. Latihan: tentukan garis batas keseimbangan kuasa antara M1(1, 2) R1 = 5 dan M2(5, 6) R2 = 3.</p>

  <h4>Batas Cakupan</h4>
  <p>Model mengasumsikan perambatan sinyal isotropik homogen tanpa penghalang gedung (shadowing).</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan makna fisik garis kuasa (Bab 10) dan kuasa titik (Bab 9) sebagai fungsi skor kedekatan dalam pemetaan spasial. Sumber: Coxeter, H. S. M., &amp; Greitzer, S. L. (1967), Geometry Revisited, Bab 2.2 hlm. 31–33.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira garis kuasa L1 - L2 = 0 selalu membagi dua jarak M1M2 sama panjang; hal itu hanya benar jika R1 = R2.</p>

  </details>

  <details>
  <summary><h3>E. Menaksir luas wilayah terlayani</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung luas eksak daerah irisan dua jangkauan pemancar berbentuk lensa menggunakan selisih luas juring (sektor) dan segitiga, serta luas gabungan total dua menara.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menentukan sudut pusat θ1 dan θ2 pada masing-masing lingkaran dari panjang tali busur persekutuan AB</li>
    <li>Luas tembereng (segmen lingkaran) i: L_seg,i = ½ R_i² (θ_i - sin θ_i) dalam radian (atau (θ_i°/360°)πR_i² - ½ R_i² sin θ_i)</li>
    <li>Luas irisan L_irisan = L_seg,1 + L_seg,2 dan prinsip inklusi-eksklusi luas gabungan = πR1² + πR2² - L_irisan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Luas irisan dua cakram berpusat M1, M2 yang berpotongan di A dan B adalah jumlah luas dua tembereng lingkaran, L_irisan = ½ R1²(θ1 - sin θ1) + ½ R2²(θ2 - sin θ2), di mana θ_i = 2 arcsin(AB / (2 R_i)) dalam radian untuk kasus pusat di luar tali busur lawan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Cari panjang tali busur persekutuan AB dan jarak masing-masing pusat ke tali busur (d1, d2) sehingga d1 + d2 = d12 (atau |d1 - d2| = d12 bila satu pusat melewati tali busur).</li>
    <li>Hitung sudut pusat θ1 = 2 arccos(d1 / R1) dan θ2 = 2 arccos(d2 / R2) (atau θ = 2π - 2 arccos(...) jika pusat berada di sisi seberang).</li>
    <li>Hitung L_irisan = L_seg,1 + L_seg,2, lalu luas total layanan gabungan = πR1² + πR2² - L_irisan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung luas wilayah irisan dan total luas terlayani oleh menara M1(0,0) R1 = 5 dan M2(6,0) R2 = 5 (dari subbab C). Diketahui garis kuasa x = 3 memotong di A(3, 4) dan B(3, -4), sehingga d1 = 3 dan d2 = 3. Karena kedua lingkaran simetris, θ1 = θ2 = θ = 2 arccos(3/5) ≈ 2(0,9273 rad) = 1,8546 rad (106,26°). Juga sin θ = 2(3/5)(4/5) = 24/25 = 0,96. Luas satu tembereng adalah ½(5²)(1,8546 - 0,96) = 12,5(0,8946) ≈ 11,182 km². Maka luas irisan kedua menara adalah 2 × 11,182 = 22,364 km². Luas total wilayah yang terlayani oleh sekurang-kurangnya satu menara adalah π(25) + π(25) - 22,364 = 50π - 22,364 ≈ 157,080 - 22,364 = 134,716 km². Latihan: hitung luas irisan jika jarak dua menara beradius 5 km diperpendek menjadi 5√2 km (θ1 = θ2 = 90° = π/2 rad).</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk penaksiran luas irisan tiga lingkaran sekaligus tanpa simetri khusus memerlukan integrasi numerik atau metode Monte Carlo (di luar lingkup analitik dasar).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian Buku 12 dengan mengintegrasikan koordinat titik potong, jarak apotema, sudut trigonometris, dan luas gabungan wilayah. Sumber: Thomas, G. B., Weir, M. D., &amp; Hass, J. (2014), Thomas' Calculus, Bab 1.2–1.3; Posamentier, A. S., &amp; Salkind, C. T. (1996), Challenging Problems in Geometry, Bab 1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan sudut derajat langsung di dalam rumus ½R²(θ - sin θ) tanpa mengonversi θ ke radian terlebih dahulu, atau lupa menjumlahkan kedua tembereng saat menghitung luas irisan.</p>

  </details>

</details>
