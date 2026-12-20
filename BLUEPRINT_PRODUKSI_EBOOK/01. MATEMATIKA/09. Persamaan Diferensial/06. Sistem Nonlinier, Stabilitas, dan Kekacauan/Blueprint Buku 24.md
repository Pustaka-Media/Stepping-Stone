<h1>Siklus Batas dan Teorema Poincare-Bendixson</h1>

<h2>Daftar Bab Buku 24</h2>

<p><strong>Batas Cakupan:</strong> eksistensi siklus batas, teorema Poincare-Bendixson, kriteria Bendixson-Dulac, serta indeks keseimbangan pada bidang fase; bifurkasi siklus Hopf menjadi milik Buku 25, dinamika kacau dimensi tinggi menjadi milik Buku 26, osilator Van der Pol serta pendekatan rata-ratanya menjadi milik Buku 27, dan interpretasi ekologi model interaksi menjadi milik cabang Matematika Terapan Buku 10.</p>

<details>
<summary><h2>Bab 1: Gagasan siklus batas</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun konsep dasar siklus batas sebagai lintasan tertutup terisolasi pada bidang fase otonom dua dimensi, membedakannya dari lintasan periodik biasa serta melatih identifikasi daerah dan lintasan melalui contoh koordinat kutub.</p>

  <details>
  <summary><h3>A. Lintasan tertutup terisolasi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mengkaji subbab ini, pembaca mampu menguraikan aspek lintasan tertutup terisolasi pada topik siklus batas terisolasi pada sistem otonom planar secara tepat dan sistematis.</p>
  <h4>Poin bahasan</h4><p>Pembahasan menitikberatkan pada lintasan tertutup terisolasi dalam kerangka siklus batas terisolasi pada sistem otonom planar (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Lintasan tertutup γ pada sistem planar otonom x′ = f(x) disebut siklus batas apabila terdapat lingkungan terbuka U yang memuat γ sehingga tidak ada lintasan tertutup lain di dalam U. Notasi r dan θ menyatakan jari-jari serta sudut kutub dengan r nonnegatif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah sistem ke koordinat kutub lewat r r′ = x x′ + y y′ dan r² θ′ = x y′ − y x′. Cari akar positif r* dari fungsi radial g(r) = 0, lalu pastikan nilai θ′ tidak nol pada lingkaran r = r* agar lintasan benar-benar berputar mengelilingi titik asal.</p>
  <h4>Contoh &amp; latihan</h4><p>Sistem kutub r′ = r(1 − r²), θ′ = 1 memiliki lintasan tertutup tunggal pada lingkaran satuan r = 1. Untuk r₀ = 0,5 diperoleh r(1) ≈ 0.8433, sedangkan untuk r₀ = 2,0 diperoleh r(1) ≈ 1.0550; kedua lintasan mendekati r = 1 tanpa menyinggungnya (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk sistem otonom planar kelas C¹ di luar titik seimbang; bifurkasi kemunculan siklus batas (Hopf) dibahas pada Buku 25.</p>
  <h4>Keterkaitan</h4><p>Menjadi pijakan utama untuk membedakan siklus batas dari pusat kontinu pada Bab 2 dan merancang daerah terperangkap pada Bab 4–5.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan setiap kurva tertutup di bidang fase dengan siklus batas padahal syarat isolasi terhadap lintasan periodik tetangga belum diperiksa.</p>
  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca diharapkan sanggup menerapkan aspek contoh kasus pada topik siklus batas terisolasi pada sistem otonom planar dengan perhitungan analitik yang terukur.</p>
  <h4>Poin bahasan</h4><p>Rangkaian argumen disusun di sekitar contoh kasus dalam kerangka siklus batas terisolasi pada sistem otonom planar (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Lintasan tertutup γ pada sistem planar otonom x′ = f(x) disebut siklus batas apabila terdapat lingkungan terbuka U yang memuat γ sehingga tidak ada lintasan tertutup lain di dalam U. Notasi r dan θ menyatakan jari-jari serta sudut kutub dengan r nonnegatif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah sistem ke koordinat kutub lewat r r′ = x x′ + y y′ dan r² θ′ = x y′ − y x′. Cari akar positif r* dari fungsi radial g(r) = 0, lalu pastikan nilai θ′ tidak nol pada lingkaran r = r* agar lintasan benar-benar berputar mengelilingi titik asal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada osilator harmonik r′ = 0, θ′ = 1, setiap lingkaran r = c bersifat periodik sehingga tidak ada lintasan yang terisolasi; berbeda dengan r′ = r(1 − r²), θ′ = 1 yang hanya memiliki satu orbit tertutup di r = 1 (Perko, 2001).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk sistem otonom planar kelas C¹ di luar titik seimbang; bifurkasi kemunculan siklus batas (Hopf) dibahas pada Buku 25.</p>
  <h4>Keterkaitan</h4><p>Menjadi pijakan utama untuk membedakan siklus batas dari pusat kontinu pada Bab 2 dan merancang daerah terperangkap pada Bab 4–5.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan setiap kurva tertutup di bidang fase dengan siklus batas padahal syarat isolasi terhadap lintasan periodik tetangga belum diperiksa.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Subbab ini membekali pembaca untuk membuktikan aspek memeriksa hasil pada topik siklus batas terisolasi pada sistem otonom planar melalui contoh dan uji tanda yang sahih.</p>
  <h4>Poin bahasan</h4><p>Inti penalaran diarahkan kepada memeriksa hasil dalam kerangka siklus batas terisolasi pada sistem otonom planar (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Lintasan tertutup γ pada sistem planar otonom x′ = f(x) disebut siklus batas apabila terdapat lingkungan terbuka U yang memuat γ sehingga tidak ada lintasan tertutup lain di dalam U. Notasi r dan θ menyatakan jari-jari serta sudut kutub dengan r nonnegatif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah sistem ke koordinat kutub lewat r r′ = x x′ + y y′ dan r² θ′ = x y′ − y x′. Cari akar positif r* dari fungsi radial g(r) = 0, lalu pastikan nilai θ′ tidak nol pada lingkaran r = r* agar lintasan benar-benar berputar mengelilingi titik asal.</p>
  <h4>Contoh &amp; latihan</h4><p>Sistem r′ = r(r² − 1), θ′ = 1 memiliki orbit tertutup r = 1 yang tidak stabil karena r′ bernilai negatif untuk r di dalam (0, 1) dan positif untuk r lebih dari 1 (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk sistem otonom planar kelas C¹ di luar titik seimbang; bifurkasi kemunculan siklus batas (Hopf) dibahas pada Buku 25.</p>
  <h4>Keterkaitan</h4><p>Menjadi pijakan utama untuk membedakan siklus batas dari pusat kontinu pada Bab 2 dan merancang daerah terperangkap pada Bab 4–5.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan setiap kurva tertutup di bidang fase dengan siklus batas padahal syarat isolasi terhadap lintasan periodik tetangga belum diperiksa.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Fokus capaian subbab ini adalah menguasai aspek menyimpulkan pada topik siklus batas terisolasi pada sistem otonom planar secara tepat dan sistematis.</p>
  <h4>Poin bahasan</h4><p>Alur analisis bertumpu pada menyimpulkan dalam kerangka siklus batas terisolasi pada sistem otonom planar (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Lintasan tertutup γ pada sistem planar otonom x′ = f(x) disebut siklus batas apabila terdapat lingkungan terbuka U yang memuat γ sehingga tidak ada lintasan tertutup lain di dalam U. Notasi r dan θ menyatakan jari-jari serta sudut kutub dengan r nonnegatif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah sistem ke koordinat kutub lewat r r′ = x x′ + y y′ dan r² θ′ = x y′ − y x′. Cari akar positif r* dari fungsi radial g(r) = 0, lalu pastikan nilai θ′ tidak nol pada lingkaran r = r* agar lintasan benar-benar berputar mengelilingi titik asal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem r′ = r(1 − r²)(4 − r²), θ′ = 1 terdapat dua siklus batas konsentris pada r = 1 dan r = 2 yang dipisahkan oleh anulus terbuka (1, 2) sehingga masing-masing terisolasi (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk sistem otonom planar kelas C¹ di luar titik seimbang; bifurkasi kemunculan siklus batas (Hopf) dibahas pada Buku 25.</p>
  <h4>Keterkaitan</h4><p>Menjadi pijakan utama untuk membedakan siklus batas dari pusat kontinu pada Bab 2 dan merancang daerah terperangkap pada Bab 4–5.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan setiap kurva tertutup di bidang fase dengan siklus batas padahal syarat isolasi terhadap lintasan periodik tetangga belum diperiksa.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menandai daerah</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melalui subbab ini, pembaca dapat memverifikasi aspek latihan menandai daerah pada topik siklus batas terisolasi pada sistem otonom planar dengan perhitungan analitik yang terukur.</p>
  <h4>Poin bahasan</h4><p>Pokok pengujian ditekankan pada latihan menandai daerah dalam kerangka siklus batas terisolasi pada sistem otonom planar (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Lintasan tertutup γ pada sistem planar otonom x′ = f(x) disebut siklus batas apabila terdapat lingkungan terbuka U yang memuat γ sehingga tidak ada lintasan tertutup lain di dalam U. Notasi r dan θ menyatakan jari-jari serta sudut kutub dengan r nonnegatif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah sistem ke koordinat kutub lewat r r′ = x x′ + y y′ dan r² θ′ = x y′ − y x′. Cari akar positif r* dari fungsi radial g(r) = 0, lalu pastikan nilai θ′ tidak nol pada lingkaran r = r* agar lintasan benar-benar berputar mengelilingi titik asal.</p>
  <h4>Contoh &amp; latihan</h4><p>Daerah cincin A = {(r, θ) : 0,5 ≤ r ≤ 1,5} menangkap lintasan r′ = r(1 − r²), θ′ = 1 karena medan radial mengarah masuk pada kedua lingkaran batasnya (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk sistem otonom planar kelas C¹ di luar titik seimbang; bifurkasi kemunculan siklus batas (Hopf) dibahas pada Buku 25.</p>
  <h4>Keterkaitan</h4><p>Menjadi pijakan utama untuk membedakan siklus batas dari pusat kontinu pada Bab 2 dan merancang daerah terperangkap pada Bab 4–5.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan setiap kurva tertutup di bidang fase dengan siklus batas padahal syarat isolasi terhadap lintasan periodik tetangga belum diperiksa.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa lintasan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target kompetensi subbab ini ialah menafsirkan aspek memeriksa lintasan pada topik siklus batas terisolasi pada sistem otonom planar melalui contoh dan uji tanda yang sahih.</p>
  <h4>Poin bahasan</h4><p>Uraian mendalam mencakup memeriksa lintasan dalam kerangka siklus batas terisolasi pada sistem otonom planar (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Lintasan tertutup γ pada sistem planar otonom x′ = f(x) disebut siklus batas apabila terdapat lingkungan terbuka U yang memuat γ sehingga tidak ada lintasan tertutup lain di dalam U. Notasi r dan θ menyatakan jari-jari serta sudut kutub dengan r nonnegatif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah sistem ke koordinat kutub lewat r r′ = x x′ + y y′ dan r² θ′ = x y′ − y x′. Cari akar positif r* dari fungsi radial g(r) = 0, lalu pastikan nilai θ′ tidak nol pada lingkaran r = r* agar lintasan benar-benar berputar mengelilingi titik asal.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk memverifikasi isolasi di sekitar r = 1 pada r′ = r(1 − r²), θ′ = 1, pilih lingkungan U = {0,8 ≤ r ≤ 1,2} dan periksa bahwa tidak ada nilai r ≠ 1 di U yang menghasilkan r′ = 0 (Hirsch et al., 2013).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk sistem otonom planar kelas C¹ di luar titik seimbang; bifurkasi kemunculan siklus batas (Hopf) dibahas pada Buku 25.</p>
  <h4>Keterkaitan</h4><p>Menjadi pijakan utama untuk membedakan siklus batas dari pusat kontinu pada Bab 2 dan merancang daerah terperangkap pada Bab 4–5.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan setiap kurva tertutup di bidang fase dengan siklus batas padahal syarat isolasi terhadap lintasan periodik tetangga belum diperiksa.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Beda siklus batas dan pusat</h2></summary>
<p><strong>Catatan:</strong> Bab ini mempertajam pembedaan antara siklus batas terisolasi dan keluarga kontinu orbit periodik (pusat) melalui uji energi Hamiltonian, tanda fungsi radial, serta perilaku terhadap gangguan kecil parameter.</p>

  <details>
  <summary><h3>A. Contoh pembanding</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca diharapkan sanggup menerapkan aspek contoh pembanding pada topik perbedaan siklus batas terisolasi dan pusat konservatif beserta batas berlakunya.</p>
  <h4>Poin bahasan</h4><p>Inti penalaran diarahkan kepada contoh pembanding dalam kerangka perbedaan siklus batas terisolasi dan pusat konservatif (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Titik seimbang p disebut pusat apabila setiap lingkungan terbuka di sekitarnya terisi penuh oleh keluarga kontinu lintasan tertutup konsentris. Berbeda dengan itu, siklus batas mempunyai lingkungan bebas orbit tertutup lain dan dapat menarik atau menolak lintasan tetangga.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji keberadaan integral pertama H(x, y) dengan H′ = Hₓ P + Hᵧ Q. Jika H′ bernilai nol identik di suatu daerah tanpa titik seimbang, kurva tingkat H = C membentuk orbit periodik tak terisolasi; jika H′ berubah tanda melewati satu kurva tertutup terisolasi, periksa indikasi siklus batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Bandingkan osilator konservatif x′ = y, y′ = −x (dengan integral pertama H = (x² + y²)/2 = C) terhadap sistem disipatif x′ = y + x(1 − x² − y²), y′ = −x + y(1 − x² − y²). Yang pertama menghasilkan keluarga pusat tak terisolasi, sedangkan yang kedua menarik lintasan menuju satu siklus batas r = 1 (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada pembedaan kualitatif pada bidang fase; analisis stabilitas titik seimbang linear mengacu pada Buku 22.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep isolasi Bab 1 dan mendasari klarifikasi kesalahan umum antara pusat dan siklus pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengira orbit tertutup Lotka–Volterra atau pendulum tanpa redaman adalah siklus batas tahan gangguan hanya karena grafiknya melingkar tertutup.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Subbab ini membekali pembaca untuk membuktikan aspek memeriksa hasil pada topik perbedaan siklus batas terisolasi dan pusat konservatif tanpa melanggar hipotesis domain.</p>
  <h4>Poin bahasan</h4><p>Alur analisis bertumpu pada memeriksa hasil dalam kerangka perbedaan siklus batas terisolasi dan pusat konservatif (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Titik seimbang p disebut pusat apabila setiap lingkungan terbuka di sekitarnya terisi penuh oleh keluarga kontinu lintasan tertutup konsentris. Berbeda dengan itu, siklus batas mempunyai lingkungan bebas orbit tertutup lain dan dapat menarik atau menolak lintasan tetangga.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji keberadaan integral pertama H(x, y) dengan H′ = Hₓ P + Hᵧ Q. Jika H′ bernilai nol identik di suatu daerah tanpa titik seimbang, kurva tingkat H = C membentuk orbit periodik tak terisolasi; jika H′ berubah tanda melewati satu kurva tertutup terisolasi, periksa indikasi siklus batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada osilator kubik konservatif x″ + x + x³ = 0, energi H(x, y) = y²/2 + x²/2 + x⁴/4 tetap konstan di sepanjang lintasan sehingga setiap tingkat energi E positif membentuk kurva tertutup kontinu tanpa isolasi (Perko, 2001).</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada pembedaan kualitatif pada bidang fase; analisis stabilitas titik seimbang linear mengacu pada Buku 22.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep isolasi Bab 1 dan mendasari klarifikasi kesalahan umum antara pusat dan siklus pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengira orbit tertutup Lotka–Volterra atau pendulum tanpa redaman adalah siklus batas tahan gangguan hanya karena grafiknya melingkar tertutup.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Fokus capaian subbab ini adalah menguasai aspek menyimpulkan pada topik perbedaan siklus batas terisolasi dan pusat konservatif dalam konteks sistem otonom planar.</p>
  <h4>Poin bahasan</h4><p>Pokok pengujian ditekankan pada menyimpulkan dalam kerangka perbedaan siklus batas terisolasi dan pusat konservatif (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Titik seimbang p disebut pusat apabila setiap lingkungan terbuka di sekitarnya terisi penuh oleh keluarga kontinu lintasan tertutup konsentris. Berbeda dengan itu, siklus batas mempunyai lingkungan bebas orbit tertutup lain dan dapat menarik atau menolak lintasan tetangga.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji keberadaan integral pertama H(x, y) dengan H′ = Hₓ P + Hᵧ Q. Jika H′ bernilai nol identik di suatu daerah tanpa titik seimbang, kurva tingkat H = C membentuk orbit periodik tak terisolasi; jika H′ berubah tanda melewati satu kurva tertutup terisolasi, periksa indikasi siklus batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Tambahkan redaman kecil ε x′ pada x″ + x = 0: untuk ε = 0 titik asal berupa pusat, tetapi untuk ε kecil positif seluruh lintasan melingkar masuk ke asal sehingga pusat linear bersifat rapuh struktural (Hirsch et al., 2013).</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada pembedaan kualitatif pada bidang fase; analisis stabilitas titik seimbang linear mengacu pada Buku 22.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep isolasi Bab 1 dan mendasari klarifikasi kesalahan umum antara pusat dan siklus pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengira orbit tertutup Lotka–Volterra atau pendulum tanpa redaman adalah siklus batas tahan gangguan hanya karena grafiknya melingkar tertutup.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melalui subbab ini, pembaca dapat memverifikasi aspek mencatat hasil pada topik perbedaan siklus batas terisolasi dan pusat konservatif beserta batas berlakunya.</p>
  <h4>Poin bahasan</h4><p>Uraian mendalam mencakup mencatat hasil dalam kerangka perbedaan siklus batas terisolasi dan pusat konservatif (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Titik seimbang p disebut pusat apabila setiap lingkungan terbuka di sekitarnya terisi penuh oleh keluarga kontinu lintasan tertutup konsentris. Berbeda dengan itu, siklus batas mempunyai lingkungan bebas orbit tertutup lain dan dapat menarik atau menolak lintasan tetangga.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji keberadaan integral pertama H(x, y) dengan H′ = Hₓ P + Hᵧ Q. Jika H′ bernilai nol identik di suatu daerah tanpa titik seimbang, kurva tingkat H = C membentuk orbit periodik tak terisolasi; jika H′ berubah tanda melewati satu kurva tertutup terisolasi, periksa indikasi siklus batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Catat hasil uji pada x′ = −y + x(1 − x² − y²), y′ = x + y(1 − x² − y²): nilai H′ = d/dt[(x² + y²)/2] = r²(1 − r²) berubah tanda tepat di r = 1, bukan nol identik, sehingga r = 1 adalah siklus batas stabil (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada pembedaan kualitatif pada bidang fase; analisis stabilitas titik seimbang linear mengacu pada Buku 22.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep isolasi Bab 1 dan mendasari klarifikasi kesalahan umum antara pusat dan siklus pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengira orbit tertutup Lotka–Volterra atau pendulum tanpa redaman adalah siklus batas tahan gangguan hanya karena grafiknya melingkar tertutup.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa lintasan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target kompetensi subbab ini ialah menafsirkan aspek memeriksa lintasan pada topik perbedaan siklus batas terisolasi dan pusat konservatif tanpa melanggar hipotesis domain.</p>
  <h4>Poin bahasan</h4><p>Pembahasan menitikberatkan pada memeriksa lintasan dalam kerangka perbedaan siklus batas terisolasi dan pusat konservatif (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Titik seimbang p disebut pusat apabila setiap lingkungan terbuka di sekitarnya terisi penuh oleh keluarga kontinu lintasan tertutup konsentris. Berbeda dengan itu, siklus batas mempunyai lingkungan bebas orbit tertutup lain dan dapat menarik atau menolak lintasan tetangga.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji keberadaan integral pertama H(x, y) dengan H′ = Hₓ P + Hᵧ Q. Jika H′ bernilai nol identik di suatu daerah tanpa titik seimbang, kurva tingkat H = C membentuk orbit periodik tak terisolasi; jika H′ berubah tanda melewati satu kurva tertutup terisolasi, periksa indikasi siklus batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem Lotka–Volterra klasik x′ = x(α − βy), y′ = y(−γ + δx), fungsi V(x, y) = δx − γ ln x + βy − α ln y konstan sepanjang solusi sehingga orbit mangsa-pemangsa merupakan pusat nonlinear, bukan siklus batas (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada pembedaan kualitatif pada bidang fase; analisis stabilitas titik seimbang linear mengacu pada Buku 22.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep isolasi Bab 1 dan mendasari klarifikasi kesalahan umum antara pusat dan siklus pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengira orbit tertutup Lotka–Volterra atau pendulum tanpa redaman adalah siklus batas tahan gangguan hanya karena grafiknya melingkar tertutup.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Siklus batas stabil dan tak stabil</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengklasifikasikan siklus batas berdasarkan arah pendekatan lintasan tetangga menjadi stabil (penarik), tak stabil (penolak), dan semistabil, dilengkapi uji turunan radial dan peta kembali Poincaré sederhana.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Subbab ini membekali pembaca untuk membuktikan aspek contoh kasus pada topik klasifikasi stabilitas orbital siklus batas dengan perhitungan analitik yang terukur.</p>
  <h4>Poin bahasan</h4><p>Pokok pengujian ditekankan pada contoh kasus dalam kerangka klasifikasi stabilitas orbital siklus batas (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Siklus batas γ disebut stabil (attracting) apabila setiap lintasan yang bermula cukup dekat dengan γ mendekatinya saat t menuju +∞; disebut tak stabil (repelling) apabila mendekati γ saat t menuju −∞; disebut semistabil apabila menarik dari satu sisi dan menolak dari sisi lainnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk sistem kutub terpisah r′ = g(r), θ′ = h(r) dengan h(r*) ≠ 0, evaluasi tanda g′(r*) di akar g(r*) = 0. Nilai g′(r*) negatif menjamin stabilitas orbital, positif menunjukkan ketidakstabilan, sedangkan g′(r*) = 0 menuntut uji tanda g(r) di kiri dan kanan r*.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada r′ = r(1 − r²), θ′ = 1 diperoleh g′(1) = 1 − 3(1)² = −2 yang negatif, sehingga siklus batas r = 1 stabil asimtotik orbital (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Membahas klasifikasi stabilitas radial dan geometris dasar; teori eksponen Floquet umum berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 1–2 dan mempersiapkan syarat arah aliran masuk pada batas daerah terperangkap di Bab 4–6.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan ketidakstabilan dari satu uji titik awal tanpa memeriksa kedua sisi (interior dan eksterior) lingkaran siklus batas.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Fokus capaian subbab ini adalah menguasai aspek memeriksa hasil pada topik klasifikasi stabilitas orbital siklus batas melalui contoh dan uji tanda yang sahih.</p>
  <h4>Poin bahasan</h4><p>Uraian mendalam mencakup memeriksa hasil dalam kerangka klasifikasi stabilitas orbital siklus batas (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Siklus batas γ disebut stabil (attracting) apabila setiap lintasan yang bermula cukup dekat dengan γ mendekatinya saat t menuju +∞; disebut tak stabil (repelling) apabila mendekati γ saat t menuju −∞; disebut semistabil apabila menarik dari satu sisi dan menolak dari sisi lainnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk sistem kutub terpisah r′ = g(r), θ′ = h(r) dengan h(r*) ≠ 0, evaluasi tanda g′(r*) di akar g(r*) = 0. Nilai g′(r*) negatif menjamin stabilitas orbital, positif menunjukkan ketidakstabilan, sedangkan g′(r*) = 0 menuntut uji tanda g(r) di kiri dan kanan r*.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada r′ = r(r² − 1), θ′ = 1 diperoleh g′(1) = 3(1)² − 1 = +2 yang positif; lintasan di dalam menuju nol dan lintasan di luar menjauh ke takhingga sehingga r = 1 tak stabil (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Membahas klasifikasi stabilitas radial dan geometris dasar; teori eksponen Floquet umum berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 1–2 dan mempersiapkan syarat arah aliran masuk pada batas daerah terperangkap di Bab 4–6.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan ketidakstabilan dari satu uji titik awal tanpa memeriksa kedua sisi (interior dan eksterior) lingkaran siklus batas.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melalui subbab ini, pembaca dapat memverifikasi aspek menyimpulkan pada topik klasifikasi stabilitas orbital siklus batas secara tepat dan sistematis.</p>
  <h4>Poin bahasan</h4><p>Pembahasan menitikberatkan pada menyimpulkan dalam kerangka klasifikasi stabilitas orbital siklus batas (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Siklus batas γ disebut stabil (attracting) apabila setiap lintasan yang bermula cukup dekat dengan γ mendekatinya saat t menuju +∞; disebut tak stabil (repelling) apabila mendekati γ saat t menuju −∞; disebut semistabil apabila menarik dari satu sisi dan menolak dari sisi lainnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk sistem kutub terpisah r′ = g(r), θ′ = h(r) dengan h(r*) ≠ 0, evaluasi tanda g′(r*) di akar g(r*) = 0. Nilai g′(r*) negatif menjamin stabilitas orbital, positif menunjukkan ketidakstabilan, sedangkan g′(r*) = 0 menuntut uji tanda g(r) di kiri dan kanan r*.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada r′ = r(1 − r²)², θ′ = 1 nilai g(r) selalu taknegatif untuk r positif kecuali nol di r = 1; lintasan dari dalam mendekati r = 1 sedangkan lintasan dari luar menjauhi r = 1 sehingga r = 1 semistabil (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Membahas klasifikasi stabilitas radial dan geometris dasar; teori eksponen Floquet umum berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 1–2 dan mempersiapkan syarat arah aliran masuk pada batas daerah terperangkap di Bab 4–6.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan ketidakstabilan dari satu uji titik awal tanpa memeriksa kedua sisi (interior dan eksterior) lingkaran siklus batas.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target kompetensi subbab ini ialah menafsirkan aspek mencatat hasil pada topik klasifikasi stabilitas orbital siklus batas dengan perhitungan analitik yang terukur.</p>
  <h4>Poin bahasan</h4><p>Rangkaian argumen disusun di sekitar mencatat hasil dalam kerangka klasifikasi stabilitas orbital siklus batas (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Siklus batas γ disebut stabil (attracting) apabila setiap lintasan yang bermula cukup dekat dengan γ mendekatinya saat t menuju +∞; disebut tak stabil (repelling) apabila mendekati γ saat t menuju −∞; disebut semistabil apabila menarik dari satu sisi dan menolak dari sisi lainnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk sistem kutub terpisah r′ = g(r), θ′ = h(r) dengan h(r*) ≠ 0, evaluasi tanda g′(r*) di akar g(r*) = 0. Nilai g′(r*) negatif menjamin stabilitas orbital, positif menunjukkan ketidakstabilan, sedangkan g′(r*) = 0 menuntut uji tanda g(r) di kiri dan kanan r*.</p>
  <h4>Contoh &amp; latihan</h4><p>Sistem konsentris r′ = r(1 − r²)(4 − r²), θ′ = 1 memiliki dua siklus batas: di r = 1 turunan radial g′(1) ≈ -6.00 (stabil) dan di r = 2 turunan radial g′(2) ≈ 24.00 (tak stabil) (Perko, 2001).</p>
  <h4>Batas Cakupan</h4><p>Membahas klasifikasi stabilitas radial dan geometris dasar; teori eksponen Floquet umum berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 1–2 dan mempersiapkan syarat arah aliran masuk pada batas daerah terperangkap di Bab 4–6.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan ketidakstabilan dari satu uji titik awal tanpa memeriksa kedua sisi (interior dan eksterior) lingkaran siklus batas.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menandai daerah</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mengkaji subbab ini, pembaca mampu menguraikan aspek latihan menandai daerah pada topik klasifikasi stabilitas orbital siklus batas melalui contoh dan uji tanda yang sahih.</p>
  <h4>Poin bahasan</h4><p>Inti penalaran diarahkan kepada latihan menandai daerah dalam kerangka klasifikasi stabilitas orbital siklus batas (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Siklus batas γ disebut stabil (attracting) apabila setiap lintasan yang bermula cukup dekat dengan γ mendekatinya saat t menuju +∞; disebut tak stabil (repelling) apabila mendekati γ saat t menuju −∞; disebut semistabil apabila menarik dari satu sisi dan menolak dari sisi lainnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk sistem kutub terpisah r′ = g(r), θ′ = h(r) dengan h(r*) ≠ 0, evaluasi tanda g′(r*) di akar g(r*) = 0. Nilai g′(r*) negatif menjamin stabilitas orbital, positif menunjukkan ketidakstabilan, sedangkan g′(r*) = 0 menuntut uji tanda g(r) di kiri dan kanan r*.</p>
  <h4>Contoh &amp; latihan</h4><p>Tandai daerah r pada sistem r′ = r(1 − r²)(4 − r²)(9 − r²): pada r′ = r(1 − r²)(4 − r²)(9 − r²), tanda r′ berturut-turut positif di (0, 1), negatif di (1, 2), positif di (2, 3), dan negatif di (3, ∞); maka r = 1 dan r = 3 stabil sedangkan r = 2 tak stabil (Hirsch et al., 2013).</p>
  <h4>Batas Cakupan</h4><p>Membahas klasifikasi stabilitas radial dan geometris dasar; teori eksponen Floquet umum berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 1–2 dan mempersiapkan syarat arah aliran masuk pada batas daerah terperangkap di Bab 4–6.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan ketidakstabilan dari satu uji titik awal tanpa memeriksa kedua sisi (interior dan eksterior) lingkaran siklus batas.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Teorema Poincare-Bendixson</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan Teorema Poincaré–Bendixson secara lengkap beserta hipotesis kekompakan, invariansi positif, dan ketiadaan titik seimbang pada daerah terperangkap di bidang fase dua dimensi.</p>

  <details>
  <summary><h3>A. Pernyataan dan syarat</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Fokus capaian subbab ini adalah menguasai aspek pernyataan dan syarat pada topik teorema Poincaré–Bendixson pada daerah kompak planar tanpa melanggar hipotesis domain.</p>
  <h4>Poin bahasan</h4><p>Pembahasan menitikberatkan pada pernyataan dan syarat dalam kerangka teorema Poincaré–Bendixson pada daerah kompak planar (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Daerah R pada bidang fase disebut terperangkap (trapping region) apabila R tertutup dan terbatas (kompak) serta setiap lintasan yang bermula pada batas ∂R bergerak masuk ke interior R saat waktu bertambah. Himpunan limit-ω berisi seluruh titik yang didekati lintasan sepanjang barisan waktu menuju +∞.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi empat syarat berurutan: (1) sistem otonom planar kelas C¹, (2) R tertutup dan terbatas, (3) medan vektor pada ∂R tidak mengarah ke luar (invarian positif), dan (4) tidak ada titik seimbang di dalam R. Bila keempatnya terpenuhi, minimal satu lintasan periodik tertutup wajib berada di R.</p>
  <h4>Contoh &amp; latihan</h4><p>Misalkan R = {(r, θ) : 0,5 ≤ r ≤ 2} untuk r′ = r(1 − r²), θ′ = 1. R tertutup, terbatas (kompak), invarian positif, dan bebas titik seimbang karena θ′ = 1 ≠ 0; maka Teorema Poincaré–Bendixson menjamin adanya minimal satu orbit periodik di dalam R (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Berlaku khusus pada bidang dua dimensi atau silinder/bola yang homeomorfik; sistem tiga dimensi dengan perilaku kacau dibahas pada Buku 26.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat stabilitas siklus (Bab 3) dengan teknik konstruksi batas daerah terperangkap (Bab 5–6) dan aplikasi biokimia (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Lupa mengeluarkan titik seimbang tak stabil di dalam cakram terperangkap sehingga syarat bebas titik seimbang pada hipotesis teorema terlanggar.</p>
  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melalui subbab ini, pembaca dapat memverifikasi aspek contoh kasus pada topik teorema Poincaré–Bendixson pada daerah kompak planar dalam konteks sistem otonom planar.</p>
  <h4>Poin bahasan</h4><p>Rangkaian argumen disusun di sekitar contoh kasus dalam kerangka teorema Poincaré–Bendixson pada daerah kompak planar (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Daerah R pada bidang fase disebut terperangkap (trapping region) apabila R tertutup dan terbatas (kompak) serta setiap lintasan yang bermula pada batas ∂R bergerak masuk ke interior R saat waktu bertambah. Himpunan limit-ω berisi seluruh titik yang didekati lintasan sepanjang barisan waktu menuju +∞.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi empat syarat berurutan: (1) sistem otonom planar kelas C¹, (2) R tertutup dan terbatas, (3) medan vektor pada ∂R tidak mengarah ke luar (invarian positif), dan (4) tidak ada titik seimbang di dalam R. Bila keempatnya terpenuhi, minimal satu lintasan periodik tertutup wajib berada di R.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada model glikolisis Sel&#x27;kov x′ = −x + ay + x²y, y′ = b − ay − x²y dengan a = 0,08 dan b = 0,6, titik seimbang tunggal berada di (x*, y*) ≈ (0,600; 1,3636) dengan jejak Jacobian tr ≈ +0,1964 dan determinan det = +0,4400 (sumber tak stabil). Mengeluarkan cakram kecil di sekitar (x*, y*) menghasilkan daerah kompak terperangkap bebas titik seimbang yang memuat siklus batas (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Berlaku khusus pada bidang dua dimensi atau silinder/bola yang homeomorfik; sistem tiga dimensi dengan perilaku kacau dibahas pada Buku 26.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat stabilitas siklus (Bab 3) dengan teknik konstruksi batas daerah terperangkap (Bab 5–6) dan aplikasi biokimia (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Lupa mengeluarkan titik seimbang tak stabil di dalam cakram terperangkap sehingga syarat bebas titik seimbang pada hipotesis teorema terlanggar.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target kompetensi subbab ini ialah menafsirkan aspek memeriksa hasil pada topik teorema Poincaré–Bendixson pada daerah kompak planar beserta batas berlakunya.</p>
  <h4>Poin bahasan</h4><p>Inti penalaran diarahkan kepada memeriksa hasil dalam kerangka teorema Poincaré–Bendixson pada daerah kompak planar (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Daerah R pada bidang fase disebut terperangkap (trapping region) apabila R tertutup dan terbatas (kompak) serta setiap lintasan yang bermula pada batas ∂R bergerak masuk ke interior R saat waktu bertambah. Himpunan limit-ω berisi seluruh titik yang didekati lintasan sepanjang barisan waktu menuju +∞.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi empat syarat berurutan: (1) sistem otonom planar kelas C¹, (2) R tertutup dan terbatas, (3) medan vektor pada ∂R tidak mengarah ke luar (invarian positif), dan (4) tidak ada titik seimbang di dalam R. Bila keempatnya terpenuhi, minimal satu lintasan periodik tertutup wajib berada di R.</p>
  <h4>Contoh &amp; latihan</h4><p>Periksa hipotesis dimensi: sistem Lorenz tiga dimensi memiliki daerah kompak terperangkap tanpa titik seimbang stabil tetapi menghasilkan atraktor aneh (chaotic), bukan siklus batas, karena teorema ini hanya berlaku pada bidang dua dimensi (Hirsch et al., 2013).</p>
  <h4>Batas Cakupan</h4><p>Berlaku khusus pada bidang dua dimensi atau silinder/bola yang homeomorfik; sistem tiga dimensi dengan perilaku kacau dibahas pada Buku 26.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat stabilitas siklus (Bab 3) dengan teknik konstruksi batas daerah terperangkap (Bab 5–6) dan aplikasi biokimia (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Lupa mengeluarkan titik seimbang tak stabil di dalam cakram terperangkap sehingga syarat bebas titik seimbang pada hipotesis teorema terlanggar.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mengkaji subbab ini, pembaca mampu menguraikan aspek menyimpulkan pada topik teorema Poincaré–Bendixson pada daerah kompak planar tanpa melanggar hipotesis domain.</p>
  <h4>Poin bahasan</h4><p>Alur analisis bertumpu pada menyimpulkan dalam kerangka teorema Poincaré–Bendixson pada daerah kompak planar (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Daerah R pada bidang fase disebut terperangkap (trapping region) apabila R tertutup dan terbatas (kompak) serta setiap lintasan yang bermula pada batas ∂R bergerak masuk ke interior R saat waktu bertambah. Himpunan limit-ω berisi seluruh titik yang didekati lintasan sepanjang barisan waktu menuju +∞.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi empat syarat berurutan: (1) sistem otonom planar kelas C¹, (2) R tertutup dan terbatas, (3) medan vektor pada ∂R tidak mengarah ke luar (invarian positif), dan (4) tidak ada titik seimbang di dalam R. Bila keempatnya terpenuhi, minimal satu lintasan periodik tertutup wajib berada di R.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika satu lintasan bermula di dalam daerah kompak invarian positif R dan tidak mendekati titik seimbang mana pun saat t → +∞, maka himpunan limit-ω lintasan tersebut wajib berupa lintasan periodik tertutup di R (Perko, 2001).</p>
  <h4>Batas Cakupan</h4><p>Berlaku khusus pada bidang dua dimensi atau silinder/bola yang homeomorfik; sistem tiga dimensi dengan perilaku kacau dibahas pada Buku 26.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat stabilitas siklus (Bab 3) dengan teknik konstruksi batas daerah terperangkap (Bab 5–6) dan aplikasi biokimia (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Lupa mengeluarkan titik seimbang tak stabil di dalam cakram terperangkap sehingga syarat bebas titik seimbang pada hipotesis teorema terlanggar.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menandai daerah</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca diharapkan sanggup menerapkan aspek latihan menandai daerah pada topik teorema Poincaré–Bendixson pada daerah kompak planar dalam konteks sistem otonom planar.</p>
  <h4>Poin bahasan</h4><p>Pokok pengujian ditekankan pada latihan menandai daerah dalam kerangka teorema Poincaré–Bendixson pada daerah kompak planar (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Daerah R pada bidang fase disebut terperangkap (trapping region) apabila R tertutup dan terbatas (kompak) serta setiap lintasan yang bermula pada batas ∂R bergerak masuk ke interior R saat waktu bertambah. Himpunan limit-ω berisi seluruh titik yang didekati lintasan sepanjang barisan waktu menuju +∞.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi empat syarat berurutan: (1) sistem otonom planar kelas C¹, (2) R tertutup dan terbatas, (3) medan vektor pada ∂R tidak mengarah ke luar (invarian positif), dan (4) tidak ada titik seimbang di dalam R. Bila keempatnya terpenuhi, minimal satu lintasan periodik tertutup wajib berada di R.</p>
  <h4>Contoh &amp; latihan</h4><p>Tandai bahwa untuk sistem x′ = y + x(1 − r²), y′ = −x + y(1 − r²), cakram penuh D = {r ≤ 2} tidak boleh langsung dipakai sebagai R tanpa melubangi titik asal (0, 0) karena titik asal adalah titik seimbang (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Berlaku khusus pada bidang dua dimensi atau silinder/bola yang homeomorfik; sistem tiga dimensi dengan perilaku kacau dibahas pada Buku 26.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat stabilitas siklus (Bab 3) dengan teknik konstruksi batas daerah terperangkap (Bab 5–6) dan aplikasi biokimia (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Lupa mengeluarkan titik seimbang tak stabil di dalam cakram terperangkap sehingga syarat bebas titik seimbang pada hipotesis teorema terlanggar.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa lintasan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Subbab ini membekali pembaca untuk membuktikan aspek memeriksa lintasan pada topik teorema Poincaré–Bendixson pada daerah kompak planar beserta batas berlakunya.</p>
  <h4>Poin bahasan</h4><p>Uraian mendalam mencakup memeriksa lintasan dalam kerangka teorema Poincaré–Bendixson pada daerah kompak planar (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Daerah R pada bidang fase disebut terperangkap (trapping region) apabila R tertutup dan terbatas (kompak) serta setiap lintasan yang bermula pada batas ∂R bergerak masuk ke interior R saat waktu bertambah. Himpunan limit-ω berisi seluruh titik yang didekati lintasan sepanjang barisan waktu menuju +∞.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi empat syarat berurutan: (1) sistem otonom planar kelas C¹, (2) R tertutup dan terbatas, (3) medan vektor pada ∂R tidak mengarah ke luar (invarian positif), dan (4) tidak ada titik seimbang di dalam R. Bila keempatnya terpenuhi, minimal satu lintasan periodik tertutup wajib berada di R.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji kembali ketertutupan R: anulus terbuka {0,5 kurang dari r kurang dari 2} tidak memenuhi syarat kompak karena batasnya tidak disertakan sehingga lintasan limit dapat berada di luar himpunan (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Berlaku khusus pada bidang dua dimensi atau silinder/bola yang homeomorfik; sistem tiga dimensi dengan perilaku kacau dibahas pada Buku 26.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat stabilitas siklus (Bab 3) dengan teknik konstruksi batas daerah terperangkap (Bab 5–6) dan aplikasi biokimia (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Lupa mengeluarkan titik seimbang tak stabil di dalam cakram terperangkap sehingga syarat bebas titik seimbang pada hipotesis teorema terlanggar.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Menyusun daerah terperangkap</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan strategi sistematis menyusun daerah terperangkap (annulus, poligon, dan daerah berbatas nullcline) agar memenuhi seluruh syarat Teorema Poincaré–Bendixson.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melalui subbab ini, pembaca dapat memverifikasi aspek contoh kasus pada topik konstruksi geometris daerah terperangkap kompak melalui contoh dan uji tanda yang sahih.</p>
  <h4>Poin bahasan</h4><p>Inti penalaran diarahkan kepada contoh kasus dalam kerangka konstruksi geometris daerah terperangkap kompak (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Anulus terperangkap A = {r₁ ≤ r ≤ r₂} merupakan daerah kompak berlubang yang dibatasi dua kurva tertutup sederhana bersarang. Vektor normal dalam n_in adalah vektor tegak lurus batas yang menunjuk ke arah interior daerah R.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk batas lingkaran r = c, periksa tanda f · r_hat = (x P + y Q)/r; positif di batas dalam dan negatif di batas luar menjamin aliran masuk. Untuk batas garis lurus a x + b y = d, hitung hasil kali titik (P, Q) · n_in pada seluruh segmen.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk sistem r′ = r(1 − r² + 0,2 cos θ), θ′ = 1, nilai radial dibatasi oleh r(0,8 − r²) ≤ r′ ≤ r(1,2 − r²). Lingkaran dalam r = 0,8 memiliki r′ positif (masuk ke anulus) dan lingkaran luar r = 1,2 memiliki r′ negatif (masuk ke anulus), sehingga A = {0,8 ≤ r ≤ 1,2} adalah daerah terperangkap (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Membahas konstruksi analitik elemen dasar (lingkaran, persegi panjang, poligon); optimasi numerik daerah invarian berada di cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Menjadi penerapan langsung Teorema Poincaré–Bendixson (Bab 4) dan mengantar ke analisis terperinci medan vektor batas (Bab 6).</p>
  <h4>Kesalahan umum</h4><p>Memilih jari-jari batas luar terlalu kecil sehingga di sebagian sudut θ nilai radial r′ masih mengarah keluar menembus batas.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target kompetensi subbab ini ialah menafsirkan aspek memeriksa hasil pada topik konstruksi geometris daerah terperangkap kompak secara tepat dan sistematis.</p>
  <h4>Poin bahasan</h4><p>Alur analisis bertumpu pada memeriksa hasil dalam kerangka konstruksi geometris daerah terperangkap kompak (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Anulus terperangkap A = {r₁ ≤ r ≤ r₂} merupakan daerah kompak berlubang yang dibatasi dua kurva tertutup sederhana bersarang. Vektor normal dalam n_in adalah vektor tegak lurus batas yang menunjuk ke arah interior daerah R.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk batas lingkaran r = c, periksa tanda f · r_hat = (x P + y Q)/r; positif di batas dalam dan negatif di batas luar menjamin aliran masuk. Untuk batas garis lurus a x + b y = d, hitung hasil kali titik (P, Q) · n_in pada seluruh segmen.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada model glikolisis x′ = −x + ay + x²y, y′ = b − ay − x²y, batas atas disusun dengan segmen vertikal x = b/a dan garis miring x + y = c untuk c cukup besar karena (x + y)′ = b − x bernilai negatif ketika x melebihi b (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Membahas konstruksi analitik elemen dasar (lingkaran, persegi panjang, poligon); optimasi numerik daerah invarian berada di cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Menjadi penerapan langsung Teorema Poincaré–Bendixson (Bab 4) dan mengantar ke analisis terperinci medan vektor batas (Bab 6).</p>
  <h4>Kesalahan umum</h4><p>Memilih jari-jari batas luar terlalu kecil sehingga di sebagian sudut θ nilai radial r′ masih mengarah keluar menembus batas.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mengkaji subbab ini, pembaca mampu menguraikan aspek menyimpulkan pada topik konstruksi geometris daerah terperangkap kompak dengan perhitungan analitik yang terukur.</p>
  <h4>Poin bahasan</h4><p>Pokok pengujian ditekankan pada menyimpulkan dalam kerangka konstruksi geometris daerah terperangkap kompak (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Anulus terperangkap A = {r₁ ≤ r ≤ r₂} merupakan daerah kompak berlubang yang dibatasi dua kurva tertutup sederhana bersarang. Vektor normal dalam n_in adalah vektor tegak lurus batas yang menunjuk ke arah interior daerah R.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk batas lingkaran r = c, periksa tanda f · r_hat = (x P + y Q)/r; positif di batas dalam dan negatif di batas luar menjamin aliran masuk. Untuk batas garis lurus a x + b y = d, hitung hasil kali titik (P, Q) · n_in pada seluruh segmen.</p>
  <h4>Contoh &amp; latihan</h4><p>Sistem x′ = x − y − x³ − x y², y′ = x + y − y³ − x² y memenuhi (r²)′ = 2r²(1 − r²); anulus {0,5 ≤ r ≤ 1,5} menangkap lintasan karena (r²)′ positif pada r = 0,5 dan negatif pada r = 1,5 (Perko, 2001).</p>
  <h4>Batas Cakupan</h4><p>Membahas konstruksi analitik elemen dasar (lingkaran, persegi panjang, poligon); optimasi numerik daerah invarian berada di cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Menjadi penerapan langsung Teorema Poincaré–Bendixson (Bab 4) dan mengantar ke analisis terperinci medan vektor batas (Bab 6).</p>
  <h4>Kesalahan umum</h4><p>Memilih jari-jari batas luar terlalu kecil sehingga di sebagian sudut θ nilai radial r′ masih mengarah keluar menembus batas.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca diharapkan sanggup menerapkan aspek mencatat hasil pada topik konstruksi geometris daerah terperangkap kompak melalui contoh dan uji tanda yang sahih.</p>
  <h4>Poin bahasan</h4><p>Uraian mendalam mencakup mencatat hasil dalam kerangka konstruksi geometris daerah terperangkap kompak (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Anulus terperangkap A = {r₁ ≤ r ≤ r₂} merupakan daerah kompak berlubang yang dibatasi dua kurva tertutup sederhana bersarang. Vektor normal dalam n_in adalah vektor tegak lurus batas yang menunjuk ke arah interior daerah R.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk batas lingkaran r = c, periksa tanda f · r_hat = (x P + y Q)/r; positif di batas dalam dan negatif di batas luar menjamin aliran masuk. Untuk batas garis lurus a x + b y = d, hitung hasil kali titik (P, Q) · n_in pada seluruh segmen.</p>
  <h4>Contoh &amp; latihan</h4><p>Catat bahwa bila titik seimbang di dalam daerah adalah spiral tak stabil (Re λ positif), gunakan lingkaran sangat kecil berjari-jari ε di sekitar titik itu sehingga medan vektor mengarah keluar dari lubang dan masuk ke daerah anulus R (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Membahas konstruksi analitik elemen dasar (lingkaran, persegi panjang, poligon); optimasi numerik daerah invarian berada di cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Menjadi penerapan langsung Teorema Poincaré–Bendixson (Bab 4) dan mengantar ke analisis terperinci medan vektor batas (Bab 6).</p>
  <h4>Kesalahan umum</h4><p>Memilih jari-jari batas luar terlalu kecil sehingga di sebagian sudut θ nilai radial r′ masih mengarah keluar menembus batas.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa lintasan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Subbab ini membekali pembaca untuk membuktikan aspek memeriksa lintasan pada topik konstruksi geometris daerah terperangkap kompak secara tepat dan sistematis.</p>
  <h4>Poin bahasan</h4><p>Pembahasan menitikberatkan pada memeriksa lintasan dalam kerangka konstruksi geometris daerah terperangkap kompak (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Anulus terperangkap A = {r₁ ≤ r ≤ r₂} merupakan daerah kompak berlubang yang dibatasi dua kurva tertutup sederhana bersarang. Vektor normal dalam n_in adalah vektor tegak lurus batas yang menunjuk ke arah interior daerah R.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk batas lingkaran r = c, periksa tanda f · r_hat = (x P + y Q)/r; positif di batas dalam dan negatif di batas luar menjamin aliran masuk. Untuk batas garis lurus a x + b y = d, hitung hasil kali titik (P, Q) · n_in pada seluruh segmen.</p>
  <h4>Contoh &amp; latihan</h4><p>Verifikasi lintasan batas pada poligon lima sisi Sel&#x27;kov: pastikan pada setiap sisi lurus, hasil kali titik f · n_in tidak negatif agar tidak ada lintasan yang lolos ke luar daerah (Hirsch et al., 2013).</p>
  <h4>Batas Cakupan</h4><p>Membahas konstruksi analitik elemen dasar (lingkaran, persegi panjang, poligon); optimasi numerik daerah invarian berada di cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Menjadi penerapan langsung Teorema Poincaré–Bendixson (Bab 4) dan mengantar ke analisis terperinci medan vektor batas (Bab 6).</p>
  <h4>Kesalahan umum</h4><p>Memilih jari-jari batas luar terlalu kecil sehingga di sebagian sudut θ nilai radial r′ masih mengarah keluar menembus batas.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Medan vektor pada batas daerah</h2></summary>
<p><strong>Catatan:</strong> Bab ini memfokuskan pemeriksaan tanda hasil kali titik medan vektor terhadap vektor normal pada batas daerah terperangkap, baik pada batas lengkung maupun segmen lurus berpotongan.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target kompetensi subbab ini ialah menafsirkan aspek contoh kasus pada topik uji hasil kali titik medan vektor pada batas daerah dalam konteks sistem otonom planar.</p>
  <h4>Poin bahasan</h4><p>Pokok pengujian ditekankan pada contoh kasus dalam kerangka uji hasil kali titik medan vektor pada batas daerah (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Produk titik aliran terhadap normal luar ditulis f · n_out = P n_x + Q n_y. Daerah invarian positif menuntut f · n_out takpositif pada seluruh batas luar mulus dan taknegatif pada batas lubang dalam yang dikecualikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji batas: (1) parametrisasi setiap kurva atau segmen batas, (2) tentukan vektor normal luar n_out = ∇G untuk batas tingkat G(x, y) = c dengan G membesar ke luar, (3) hitung tanda minimum dan maksimum dari f · n_out sepanjang segmen.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada batas luar lingkaran x² + y² = R², normal luar adalah n_out = (x, y). Untuk sistem x′ = x − y − x(x² + y²), y′ = x + y − y(x² + y²), diperoleh f · n_out = r²(1 − r²), yang bernilai −24 negatif pada R = 2 sehingga aliran mengarah masuk (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk batas mulus sepotong-sepotong tanpa titik seimbang tepat di batas; penanganan sudut dilakukan dengan memeriksa kedua normal segmen berdampingan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 5 dan menjadi landasan teknis untuk pengisian Tabel Pemeriksaan Daerah (Bab 12) serta latihan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Terbalik memakai tanda normal luar untuk batas lubang dalam sehingga arah aliran keluar dari titik seimbang dianggap lolos keluar daerah.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mengkaji subbab ini, pembaca mampu menguraikan aspek memeriksa hasil pada topik uji hasil kali titik medan vektor pada batas daerah beserta batas berlakunya.</p>
  <h4>Poin bahasan</h4><p>Uraian mendalam mencakup memeriksa hasil dalam kerangka uji hasil kali titik medan vektor pada batas daerah (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Produk titik aliran terhadap normal luar ditulis f · n_out = P n_x + Q n_y. Daerah invarian positif menuntut f · n_out takpositif pada seluruh batas luar mulus dan taknegatif pada batas lubang dalam yang dikecualikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji batas: (1) parametrisasi setiap kurva atau segmen batas, (2) tentukan vektor normal luar n_out = ∇G untuk batas tingkat G(x, y) = c dengan G membesar ke luar, (3) hitung tanda minimum dan maksimum dari f · n_out sepanjang segmen.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada persegi [−2, 2] × [−2, 2] untuk sistem dengan x′ = −x + y, y′ = −x − y, pada sisi kanan x = 2 berlaku x′ = −2 + y ≤ 0 untuk y ≤ 2 sehingga arah aliran masuk atau menyinggung ke dalam (Perko, 2001).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk batas mulus sepotong-sepotong tanpa titik seimbang tepat di batas; penanganan sudut dilakukan dengan memeriksa kedua normal segmen berdampingan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 5 dan menjadi landasan teknis untuk pengisian Tabel Pemeriksaan Daerah (Bab 12) serta latihan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Terbalik memakai tanda normal luar untuk batas lubang dalam sehingga arah aliran keluar dari titik seimbang dianggap lolos keluar daerah.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca diharapkan sanggup menerapkan aspek menyimpulkan pada topik uji hasil kali titik medan vektor pada batas daerah tanpa melanggar hipotesis domain.</p>
  <h4>Poin bahasan</h4><p>Pembahasan menitikberatkan pada menyimpulkan dalam kerangka uji hasil kali titik medan vektor pada batas daerah (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Produk titik aliran terhadap normal luar ditulis f · n_out = P n_x + Q n_y. Daerah invarian positif menuntut f · n_out takpositif pada seluruh batas luar mulus dan taknegatif pada batas lubang dalam yang dikecualikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji batas: (1) parametrisasi setiap kurva atau segmen batas, (2) tentukan vektor normal luar n_out = ∇G untuk batas tingkat G(x, y) = c dengan G membesar ke luar, (3) hitung tanda minimum dan maksimum dari f · n_out sepanjang segmen.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pada segmen batas ditemukan titik singgung tempat f · n_out = 0, periksa apakah lintasan berikutnya langsung masuk ke interior atau menembus keluar (Hirsch et al., 2013).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk batas mulus sepotong-sepotong tanpa titik seimbang tepat di batas; penanganan sudut dilakukan dengan memeriksa kedua normal segmen berdampingan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 5 dan menjadi landasan teknis untuk pengisian Tabel Pemeriksaan Daerah (Bab 12) serta latihan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Terbalik memakai tanda normal luar untuk batas lubang dalam sehingga arah aliran keluar dari titik seimbang dianggap lolos keluar daerah.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Subbab ini membekali pembaca untuk membuktikan aspek mencatat hasil pada topik uji hasil kali titik medan vektor pada batas daerah dalam konteks sistem otonom planar.</p>
  <h4>Poin bahasan</h4><p>Rangkaian argumen disusun di sekitar mencatat hasil dalam kerangka uji hasil kali titik medan vektor pada batas daerah (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Produk titik aliran terhadap normal luar ditulis f · n_out = P n_x + Q n_y. Daerah invarian positif menuntut f · n_out takpositif pada seluruh batas luar mulus dan taknegatif pada batas lubang dalam yang dikecualikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji batas: (1) parametrisasi setiap kurva atau segmen batas, (2) tentukan vektor normal luar n_out = ∇G untuk batas tingkat G(x, y) = c dengan G membesar ke luar, (3) hitung tanda minimum dan maksimum dari f · n_out sepanjang segmen.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada garis miring x + y = M dalam model kimia, gunakan n_out = (1, 1) sehingga f · n_out = x′ + y′ = b − x. Selama x melebihi b pada segmen tersebut, aliran pasti menuju ke bawah-kiri (masuk daerah) (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk batas mulus sepotong-sepotong tanpa titik seimbang tepat di batas; penanganan sudut dilakukan dengan memeriksa kedua normal segmen berdampingan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 5 dan menjadi landasan teknis untuk pengisian Tabel Pemeriksaan Daerah (Bab 12) serta latihan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Terbalik memakai tanda normal luar untuk batas lubang dalam sehingga arah aliran keluar dari titik seimbang dianggap lolos keluar daerah.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menandai daerah</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Fokus capaian subbab ini adalah menguasai aspek latihan menandai daerah pada topik uji hasil kali titik medan vektor pada batas daerah beserta batas berlakunya.</p>
  <h4>Poin bahasan</h4><p>Inti penalaran diarahkan kepada latihan menandai daerah dalam kerangka uji hasil kali titik medan vektor pada batas daerah (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Produk titik aliran terhadap normal luar ditulis f · n_out = P n_x + Q n_y. Daerah invarian positif menuntut f · n_out takpositif pada seluruh batas luar mulus dan taknegatif pada batas lubang dalam yang dikecualikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji batas: (1) parametrisasi setiap kurva atau segmen batas, (2) tentukan vektor normal luar n_out = ∇G untuk batas tingkat G(x, y) = c dengan G membesar ke luar, (3) hitung tanda minimum dan maksimum dari f · n_out sepanjang segmen.</p>
  <h4>Contoh &amp; latihan</h4><p>Tandai daerah batas yang gagal: bila pada suatu busur batas ditemukan f · n_out positif, perbesar batas atau ubah sudut garis miring sampai f · n_out takpositif di seluruh keliling luar (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk batas mulus sepotong-sepotong tanpa titik seimbang tepat di batas; penanganan sudut dilakukan dengan memeriksa kedua normal segmen berdampingan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 5 dan menjadi landasan teknis untuk pengisian Tabel Pemeriksaan Daerah (Bab 12) serta latihan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Terbalik memakai tanda normal luar untuk batas lubang dalam sehingga arah aliran keluar dari titik seimbang dianggap lolos keluar daerah.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Indeks titik seimbang</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan indeks Poincaré untuk titik seimbang terisolasi sebagai invarian topologis yang mengukur jumlah putaran vektor medan saat mengitari titik tersebut berlawanan arah jarum jam.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mengkaji subbab ini, pembaca mampu menguraikan aspek contoh kasus pada topik indeks Poincaré pada titik seimbang terisolasi secara tepat dan sistematis.</p>
  <h4>Poin bahasan</h4><p>Pembahasan menitikberatkan pada contoh kasus dalam kerangka indeks Poincaré pada titik seimbang terisolasi (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Indeks Poincaré I_C(f) dari kurva tertutup sederhana C yang tidak memuat titik seimbang didefinisikan sebagai Δφ/(2π), yakni jumlah putaran bersih vektor f(x, y) berlawanan arah jarum jam ketika (x, y) mengitari C sekali penuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus integral garis: I_C(f) = (1/(2π)) ∮_C (P dQ − Q dP)/(P² + Q²). Untuk titik seimbang terisolasi hiperbolik, gunakan aturan cepat I(p) = sgn(det J(p)) sehingga simpul/spiral/pusat bernilai +1 dan pelana bernilai −1.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk simpul stabil f(x, y) = (−x, −y) pada lingkaran satuan (cos t, sin t), sudut vektor berputar satu kali penuh berlawanan arah jarum jam sehingga indeks I = +1 (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk medan vektor planar kontinu tanpa titik nol pada kurva C; tidak membahas teorema Poincaré–Hopf pada manifold berdimensi lebih tinggi.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat bagi sifat penjumlahan indeks kurva tertutup (Bab 8) dan pembuktian syarat perlu keberadaan siklus batas (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Mengira simpul stabil dan simpul tak stabil memiliki tanda indeks berlawanan, padahal pembalikan tanda vektor pada bidang tidak mengubah indeks +1.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca diharapkan sanggup menerapkan aspek memeriksa hasil pada topik indeks Poincaré pada titik seimbang terisolasi dengan perhitungan analitik yang terukur.</p>
  <h4>Poin bahasan</h4><p>Rangkaian argumen disusun di sekitar memeriksa hasil dalam kerangka indeks Poincaré pada titik seimbang terisolasi (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Indeks Poincaré I_C(f) dari kurva tertutup sederhana C yang tidak memuat titik seimbang didefinisikan sebagai Δφ/(2π), yakni jumlah putaran bersih vektor f(x, y) berlawanan arah jarum jam ketika (x, y) mengitari C sekali penuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus integral garis: I_C(f) = (1/(2π)) ∮_C (P dQ − Q dP)/(P² + Q²). Untuk titik seimbang terisolasi hiperbolik, gunakan aturan cepat I(p) = sgn(det J(p)) sehingga simpul/spiral/pusat bernilai +1 dan pelana bernilai −1.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk titik pelana f(x, y) = (x, −y) pada lingkaran satuan (cos t, sin t), vektor (cos t, −sin t) berputar searah jarum jam satu kali penuh sehingga indeks I = −1 (Perko, 2001).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk medan vektor planar kontinu tanpa titik nol pada kurva C; tidak membahas teorema Poincaré–Hopf pada manifold berdimensi lebih tinggi.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat bagi sifat penjumlahan indeks kurva tertutup (Bab 8) dan pembuktian syarat perlu keberadaan siklus batas (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Mengira simpul stabil dan simpul tak stabil memiliki tanda indeks berlawanan, padahal pembalikan tanda vektor pada bidang tidak mengubah indeks +1.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Subbab ini membekali pembaca untuk membuktikan aspek menyimpulkan pada topik indeks Poincaré pada titik seimbang terisolasi melalui contoh dan uji tanda yang sahih.</p>
  <h4>Poin bahasan</h4><p>Inti penalaran diarahkan kepada menyimpulkan dalam kerangka indeks Poincaré pada titik seimbang terisolasi (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Indeks Poincaré I_C(f) dari kurva tertutup sederhana C yang tidak memuat titik seimbang didefinisikan sebagai Δφ/(2π), yakni jumlah putaran bersih vektor f(x, y) berlawanan arah jarum jam ketika (x, y) mengitari C sekali penuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus integral garis: I_C(f) = (1/(2π)) ∮_C (P dQ − Q dP)/(P² + Q²). Untuk titik seimbang terisolasi hiperbolik, gunakan aturan cepat I(p) = sgn(det J(p)) sehingga simpul/spiral/pusat bernilai +1 dan pelana bernilai −1.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk pusat linear f(x, y) = (−y, x), vektor tetap tegak lurus jari-jari dan berputar satu putaran penuh berlawanan jarum jam sehingga I = +1; kesimpulan yang sama berlaku untuk spiral dan simpul tak stabil (Hirsch et al., 2013).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk medan vektor planar kontinu tanpa titik nol pada kurva C; tidak membahas teorema Poincaré–Hopf pada manifold berdimensi lebih tinggi.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat bagi sifat penjumlahan indeks kurva tertutup (Bab 8) dan pembuktian syarat perlu keberadaan siklus batas (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Mengira simpul stabil dan simpul tak stabil memiliki tanda indeks berlawanan, padahal pembalikan tanda vektor pada bidang tidak mengubah indeks +1.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Fokus capaian subbab ini adalah menguasai aspek mencatat hasil pada topik indeks Poincaré pada titik seimbang terisolasi secara tepat dan sistematis.</p>
  <h4>Poin bahasan</h4><p>Alur analisis bertumpu pada mencatat hasil dalam kerangka indeks Poincaré pada titik seimbang terisolasi (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Indeks Poincaré I_C(f) dari kurva tertutup sederhana C yang tidak memuat titik seimbang didefinisikan sebagai Δφ/(2π), yakni jumlah putaran bersih vektor f(x, y) berlawanan arah jarum jam ketika (x, y) mengitari C sekali penuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus integral garis: I_C(f) = (1/(2π)) ∮_C (P dQ − Q dP)/(P² + Q²). Untuk titik seimbang terisolasi hiperbolik, gunakan aturan cepat I(p) = sgn(det J(p)) sehingga simpul/spiral/pusat bernilai +1 dan pelana bernilai −1.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada titik singular takhiperbolik dipol f(x, y) = (x² − y², 2xy) (sepadan dengan bilangan kompleks z²), sudut vektor berputar dua kali lebih cepat daripada sudut posisi sehingga indeksnya I = +2 (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk medan vektor planar kontinu tanpa titik nol pada kurva C; tidak membahas teorema Poincaré–Hopf pada manifold berdimensi lebih tinggi.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat bagi sifat penjumlahan indeks kurva tertutup (Bab 8) dan pembuktian syarat perlu keberadaan siklus batas (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Mengira simpul stabil dan simpul tak stabil memiliki tanda indeks berlawanan, padahal pembalikan tanda vektor pada bidang tidak mengubah indeks +1.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menandai daerah</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melalui subbab ini, pembaca dapat memverifikasi aspek latihan menandai daerah pada topik indeks Poincaré pada titik seimbang terisolasi dengan perhitungan analitik yang terukur.</p>
  <h4>Poin bahasan</h4><p>Pokok pengujian ditekankan pada latihan menandai daerah dalam kerangka indeks Poincaré pada titik seimbang terisolasi (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Indeks Poincaré I_C(f) dari kurva tertutup sederhana C yang tidak memuat titik seimbang didefinisikan sebagai Δφ/(2π), yakni jumlah putaran bersih vektor f(x, y) berlawanan arah jarum jam ketika (x, y) mengitari C sekali penuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus integral garis: I_C(f) = (1/(2π)) ∮_C (P dQ − Q dP)/(P² + Q²). Untuk titik seimbang terisolasi hiperbolik, gunakan aturan cepat I(p) = sgn(det J(p)) sehingga simpul/spiral/pusat bernilai +1 dan pelana bernilai −1.</p>
  <h4>Contoh &amp; latihan</h4><p>Klasifikasikan titik seimbang pada bidang dari tanda determinan Jacobian det(J): setiap titik hiperbolik dengan det(J) positif (simpul atau spiral) berindeks +1, sedangkan det(J) negatif (pelana) berindeks −1 (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk medan vektor planar kontinu tanpa titik nol pada kurva C; tidak membahas teorema Poincaré–Hopf pada manifold berdimensi lebih tinggi.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat bagi sifat penjumlahan indeks kurva tertutup (Bab 8) dan pembuktian syarat perlu keberadaan siklus batas (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Mengira simpul stabil dan simpul tak stabil memiliki tanda indeks berlawanan, padahal pembalikan tanda vektor pada bidang tidak mengubah indeks +1.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa lintasan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target kompetensi subbab ini ialah menafsirkan aspek memeriksa lintasan pada topik indeks Poincaré pada titik seimbang terisolasi melalui contoh dan uji tanda yang sahih.</p>
  <h4>Poin bahasan</h4><p>Uraian mendalam mencakup memeriksa lintasan dalam kerangka indeks Poincaré pada titik seimbang terisolasi (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Indeks Poincaré I_C(f) dari kurva tertutup sederhana C yang tidak memuat titik seimbang didefinisikan sebagai Δφ/(2π), yakni jumlah putaran bersih vektor f(x, y) berlawanan arah jarum jam ketika (x, y) mengitari C sekali penuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus integral garis: I_C(f) = (1/(2π)) ∮_C (P dQ − Q dP)/(P² + Q²). Untuk titik seimbang terisolasi hiperbolik, gunakan aturan cepat I(p) = sgn(det J(p)) sehingga simpul/spiral/pusat bernilai +1 dan pelana bernilai −1.</p>
  <h4>Contoh &amp; latihan</h4><p>Periksa invariansi homotopi: mengubah bidang vektor secara kontinu tanpa membentuk nol pada kurva tertutup tidak mengubah nilai bilangan bulat indeksnya (Perko, 2001).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk medan vektor planar kontinu tanpa titik nol pada kurva C; tidak membahas teorema Poincaré–Hopf pada manifold berdimensi lebih tinggi.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat bagi sifat penjumlahan indeks kurva tertutup (Bab 8) dan pembuktian syarat perlu keberadaan siklus batas (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Mengira simpul stabil dan simpul tak stabil memiliki tanda indeks berlawanan, padahal pembalikan tanda vektor pada bidang tidak mengubah indeks +1.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Menghitung indeks kurva tertutup</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan dan melatih sifat aditivitas indeks Poincaré pada kurva tertutup sederhana yang mengelilingi lebih dari satu titik seimbang, termasuk contoh perhitungan integral sudut eksplisit.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca diharapkan sanggup menerapkan aspek contoh kasus pada topik perhitungan dan sifat aditivitas indeks kurva tertutup beserta batas berlakunya.</p>
  <h4>Poin bahasan</h4><p>Inti penalaran diarahkan kepada contoh kasus dalam kerangka perhitungan dan sifat aditivitas indeks kurva tertutup (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Sifat aditivitas indeks menyatakan bahwa jika kurva tertutup sederhana C berorientasi positif mengelilingi titik seimbang terisolasi p₁, p₂, ..., p_k, maka I_C(f) sama dengan jumlah aljabar seluruh indeks titik tersebut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus aditivitas: I_C(f) = Σ I(p_j) untuk semua titik seimbang p_j di interior C. Jika hanya satu titik p yang berada di dalam C, indeks kurva sama dengan indeks titik itu; jika tidak ada titik seimbang, I_C(f) = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Kurva C yang mengelilingi satu simpul stabil (I = +1) dan satu pelana (I = −1) memiliki indeks total I_C = (+1) + (−1) = 0 (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Kurva C wajib tertutup sederhana (tidak memotong diri sendiri) dan tidak boleh melewati satu pun titik seimbang.</p>
  <h4>Keterkaitan</h4><p>Menggeneralisasi indeks titik tunggal (Bab 7) dan langsung digunakan untuk mengeliminasi kemungkinan orbit tertutup pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menghitung indeks kurva yang memotong tepat melalui sebuah titik pelana sehingga penyebut P² + Q² bernilai nol pada integral garis.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Subbab ini membekali pembaca untuk membuktikan aspek memeriksa hasil pada topik perhitungan dan sifat aditivitas indeks kurva tertutup tanpa melanggar hipotesis domain.</p>
  <h4>Poin bahasan</h4><p>Alur analisis bertumpu pada memeriksa hasil dalam kerangka perhitungan dan sifat aditivitas indeks kurva tertutup (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Sifat aditivitas indeks menyatakan bahwa jika kurva tertutup sederhana C berorientasi positif mengelilingi titik seimbang terisolasi p₁, p₂, ..., p_k, maka I_C(f) sama dengan jumlah aljabar seluruh indeks titik tersebut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus aditivitas: I_C(f) = Σ I(p_j) untuk semua titik seimbang p_j di interior C. Jika hanya satu titik p yang berada di dalam C, indeks kurva sama dengan indeks titik itu; jika tidak ada titik seimbang, I_C(f) = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kurva C yang mengelilingi satu pusat (I = +1), satu simpul tak stabil (I = +1), dan satu pelana (I = −1), sifat aditivitas menghasilkan I_C = 1 + 1 − 1 = +1 (Perko, 2001).</p>
  <h4>Batas Cakupan</h4><p>Kurva C wajib tertutup sederhana (tidak memotong diri sendiri) dan tidak boleh melewati satu pun titik seimbang.</p>
  <h4>Keterkaitan</h4><p>Menggeneralisasi indeks titik tunggal (Bab 7) dan langsung digunakan untuk mengeliminasi kemungkinan orbit tertutup pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menghitung indeks kurva yang memotong tepat melalui sebuah titik pelana sehingga penyebut P² + Q² bernilai nol pada integral garis.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Fokus capaian subbab ini adalah menguasai aspek menyimpulkan pada topik perhitungan dan sifat aditivitas indeks kurva tertutup dalam konteks sistem otonom planar.</p>
  <h4>Poin bahasan</h4><p>Pokok pengujian ditekankan pada menyimpulkan dalam kerangka perhitungan dan sifat aditivitas indeks kurva tertutup (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Sifat aditivitas indeks menyatakan bahwa jika kurva tertutup sederhana C berorientasi positif mengelilingi titik seimbang terisolasi p₁, p₂, ..., p_k, maka I_C(f) sama dengan jumlah aljabar seluruh indeks titik tersebut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus aditivitas: I_C(f) = Σ I(p_j) untuk semua titik seimbang p_j di interior C. Jika hanya satu titik p yang berada di dalam C, indeks kurva sama dengan indeks titik itu; jika tidak ada titik seimbang, I_C(f) = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika daerah di dalam kurva tertutup sederhana C tidak memuat satu pun titik seimbang, deformasi kontinu C menjadi satu titik menghasilkan I_C = 0 (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Kurva C wajib tertutup sederhana (tidak memotong diri sendiri) dan tidak boleh melewati satu pun titik seimbang.</p>
  <h4>Keterkaitan</h4><p>Menggeneralisasi indeks titik tunggal (Bab 7) dan langsung digunakan untuk mengeliminasi kemungkinan orbit tertutup pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menghitung indeks kurva yang memotong tepat melalui sebuah titik pelana sehingga penyebut P² + Q² bernilai nol pada integral garis.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melalui subbab ini, pembaca dapat memverifikasi aspek mencatat hasil pada topik perhitungan dan sifat aditivitas indeks kurva tertutup beserta batas berlakunya.</p>
  <h4>Poin bahasan</h4><p>Uraian mendalam mencakup mencatat hasil dalam kerangka perhitungan dan sifat aditivitas indeks kurva tertutup (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Sifat aditivitas indeks menyatakan bahwa jika kurva tertutup sederhana C berorientasi positif mengelilingi titik seimbang terisolasi p₁, p₂, ..., p_k, maka I_C(f) sama dengan jumlah aljabar seluruh indeks titik tersebut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus aditivitas: I_C(f) = Σ I(p_j) untuk semua titik seimbang p_j di interior C. Jika hanya satu titik p yang berada di dalam C, indeks kurva sama dengan indeks titik itu; jika tidak ada titik seimbang, I_C(f) = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Gunakan substitusi parametrik x = cos t, y = sin t untuk menghitung integral (1/(2π)) ∮ (P dQ − Q dP)/(P² + Q²) pada medan f = (x, −y): pembilang menjadi −dt dan penyebut 1 sehingga I_C = −1 (Perko, 2001).</p>
  <h4>Batas Cakupan</h4><p>Kurva C wajib tertutup sederhana (tidak memotong diri sendiri) dan tidak boleh melewati satu pun titik seimbang.</p>
  <h4>Keterkaitan</h4><p>Menggeneralisasi indeks titik tunggal (Bab 7) dan langsung digunakan untuk mengeliminasi kemungkinan orbit tertutup pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menghitung indeks kurva yang memotong tepat melalui sebuah titik pelana sehingga penyebut P² + Q² bernilai nol pada integral garis.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa lintasan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target kompetensi subbab ini ialah menafsirkan aspek memeriksa lintasan pada topik perhitungan dan sifat aditivitas indeks kurva tertutup tanpa melanggar hipotesis domain.</p>
  <h4>Poin bahasan</h4><p>Pembahasan menitikberatkan pada memeriksa lintasan dalam kerangka perhitungan dan sifat aditivitas indeks kurva tertutup (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Sifat aditivitas indeks menyatakan bahwa jika kurva tertutup sederhana C berorientasi positif mengelilingi titik seimbang terisolasi p₁, p₂, ..., p_k, maka I_C(f) sama dengan jumlah aljabar seluruh indeks titik tersebut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus aditivitas: I_C(f) = Σ I(p_j) untuk semua titik seimbang p_j di interior C. Jika hanya satu titik p yang berada di dalam C, indeks kurva sama dengan indeks titik itu; jika tidak ada titik seimbang, I_C(f) = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Verifikasi arah lintasan: membalik arah pengembaraan kurva C dari berlawanan jarum jam menjadi searah jarum jam membalik tanda perubahan sudut sehingga wajib tetap memakai orientasi positif standar (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Kurva C wajib tertutup sederhana (tidak memotong diri sendiri) dan tidak boleh melewati satu pun titik seimbang.</p>
  <h4>Keterkaitan</h4><p>Menggeneralisasi indeks titik tunggal (Bab 7) dan langsung digunakan untuk mengeliminasi kemungkinan orbit tertutup pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menghitung indeks kurva yang memotong tepat melalui sebuah titik pelana sehingga penyebut P² + Q² bernilai nol pada integral garis.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Indeks dan keberadaan siklus</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengaitkan teori indeks dengan syarat perlu keberadaan siklus batas: setiap orbit tertutup pada bidang fase harus memiliki indeks +1 sehingga wajib mengelilingi setidaknya satu titik seimbang.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Subbab ini membekali pembaca untuk membuktikan aspek contoh kasus pada topik syarat perlu indeks untuk keberadaan orbit tertutup dengan perhitungan analitik yang terukur.</p>
  <h4>Poin bahasan</h4><p>Pokok pengujian ditekankan pada contoh kasus dalam kerangka syarat perlu indeks untuk keberadaan orbit tertutup (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema Indeks untuk Orbit Tertutup menyatakan bahwa untuk setiap lintasan periodik tertutup γ pada bidang fase, nilai indeksnya selalu I_γ = +1, sehingga jumlah indeks semua titik seimbang di interior γ wajib sama dengan +1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji penolakan cepat: daftarkan seluruh kemungkinan himpunan bagian titik seimbang {p_j} yang dapat dilingkupi oleh suatu kurva tertutup di daerah tinjauan. Jika tidak ada himpunan bagian dengan Σ I(p_j) = +1, maka orbit tertutup mustahil ada di sana.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lintasan tertutup γ mana pun, vektor medan f selalu menyinggung γ dan tidak pernah nol sepanjang γ; saat mengitari γ sekali penuh, vektor singgung berputar satu kali penuh sehingga I_γ = +1 (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Teorema indeks memberikan syarat perlu (untuk menolak keberadaan orbit tertutup), bukan syarat cukup untuk menjamin keberadaannya.</p>
  <h4>Keterkaitan</h4><p>Menggenapkan alat topologis Bab 7–8 dan bersinergi dengan uji analitik divergensi Bendixson–Dulac pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan pasti ada siklus batas hanya karena ditemukan satu titik seimbang berindeks +1 di daerah tersebut.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Fokus capaian subbab ini adalah menguasai aspek memeriksa hasil pada topik syarat perlu indeks untuk keberadaan orbit tertutup melalui contoh dan uji tanda yang sahih.</p>
  <h4>Poin bahasan</h4><p>Uraian mendalam mencakup memeriksa hasil dalam kerangka syarat perlu indeks untuk keberadaan orbit tertutup (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema Indeks untuk Orbit Tertutup menyatakan bahwa untuk setiap lintasan periodik tertutup γ pada bidang fase, nilai indeksnya selalu I_γ = +1, sehingga jumlah indeks semua titik seimbang di interior γ wajib sama dengan +1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji penolakan cepat: daftarkan seluruh kemungkinan himpunan bagian titik seimbang {p_j} yang dapat dilingkupi oleh suatu kurva tertutup di daerah tinjauan. Jika tidak ada himpunan bagian dengan Σ I(p_j) = +1, maka orbit tertutup mustahil ada di sana.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah orbit tertutup tidak mungkin hanya mengelilingi satu titik pelana tunggal karena indeks totalnya −1, bertentangan dengan keharusan I_γ = +1 (Perko, 2001).</p>
  <h4>Batas Cakupan</h4><p>Teorema indeks memberikan syarat perlu (untuk menolak keberadaan orbit tertutup), bukan syarat cukup untuk menjamin keberadaannya.</p>
  <h4>Keterkaitan</h4><p>Menggenapkan alat topologis Bab 7–8 dan bersinergi dengan uji analitik divergensi Bendixson–Dulac pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan pasti ada siklus batas hanya karena ditemukan satu titik seimbang berindeks +1 di daerah tersebut.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melalui subbab ini, pembaca dapat memverifikasi aspek menyimpulkan pada topik syarat perlu indeks untuk keberadaan orbit tertutup secara tepat dan sistematis.</p>
  <h4>Poin bahasan</h4><p>Pembahasan menitikberatkan pada menyimpulkan dalam kerangka syarat perlu indeks untuk keberadaan orbit tertutup (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema Indeks untuk Orbit Tertutup menyatakan bahwa untuk setiap lintasan periodik tertutup γ pada bidang fase, nilai indeksnya selalu I_γ = +1, sehingga jumlah indeks semua titik seimbang di interior γ wajib sama dengan +1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji penolakan cepat: daftarkan seluruh kemungkinan himpunan bagian titik seimbang {p_j} yang dapat dilingkupi oleh suatu kurva tertutup di daerah tinjauan. Jika tidak ada himpunan bagian dengan Σ I(p_j) = +1, maka orbit tertutup mustahil ada di sana.</p>
  <h4>Contoh &amp; latihan</h4><p>Akibat langsungnya, apabila sistem planar memiliki satu pelana dan dua simpul stabil (total I = 1 + 1 − 1 = +1), keberadaan orbit tertutup yang mengelilingi ketiga titik tersebut mungkin secara topologis (Hirsch et al., 2013).</p>
  <h4>Batas Cakupan</h4><p>Teorema indeks memberikan syarat perlu (untuk menolak keberadaan orbit tertutup), bukan syarat cukup untuk menjamin keberadaannya.</p>
  <h4>Keterkaitan</h4><p>Menggenapkan alat topologis Bab 7–8 dan bersinergi dengan uji analitik divergensi Bendixson–Dulac pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan pasti ada siklus batas hanya karena ditemukan satu titik seimbang berindeks +1 di daerah tersebut.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target kompetensi subbab ini ialah menafsirkan aspek mencatat hasil pada topik syarat perlu indeks untuk keberadaan orbit tertutup dengan perhitungan analitik yang terukur.</p>
  <h4>Poin bahasan</h4><p>Rangkaian argumen disusun di sekitar mencatat hasil dalam kerangka syarat perlu indeks untuk keberadaan orbit tertutup (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema Indeks untuk Orbit Tertutup menyatakan bahwa untuk setiap lintasan periodik tertutup γ pada bidang fase, nilai indeksnya selalu I_γ = +1, sehingga jumlah indeks semua titik seimbang di interior γ wajib sama dengan +1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji penolakan cepat: daftarkan seluruh kemungkinan himpunan bagian titik seimbang {p_j} yang dapat dilingkupi oleh suatu kurva tertutup di daerah tinjauan. Jika tidak ada himpunan bagian dengan Σ I(p_j) = +1, maka orbit tertutup mustahil ada di sana.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila suatu daerah sederhana memuat tepat nol titik seimbang (indeks 0), tidak ada orbit tertutup yang dapat berada sepenuhnya di dalam daerah itu (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Teorema indeks memberikan syarat perlu (untuk menolak keberadaan orbit tertutup), bukan syarat cukup untuk menjamin keberadaannya.</p>
  <h4>Keterkaitan</h4><p>Menggenapkan alat topologis Bab 7–8 dan bersinergi dengan uji analitik divergensi Bendixson–Dulac pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan pasti ada siklus batas hanya karena ditemukan satu titik seimbang berindeks +1 di daerah tersebut.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menandai daerah</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mengkaji subbab ini, pembaca mampu menguraikan aspek latihan menandai daerah pada topik syarat perlu indeks untuk keberadaan orbit tertutup melalui contoh dan uji tanda yang sahih.</p>
  <h4>Poin bahasan</h4><p>Inti penalaran diarahkan kepada latihan menandai daerah dalam kerangka syarat perlu indeks untuk keberadaan orbit tertutup (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema Indeks untuk Orbit Tertutup menyatakan bahwa untuk setiap lintasan periodik tertutup γ pada bidang fase, nilai indeksnya selalu I_γ = +1, sehingga jumlah indeks semua titik seimbang di interior γ wajib sama dengan +1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji penolakan cepat: daftarkan seluruh kemungkinan himpunan bagian titik seimbang {p_j} yang dapat dilingkupi oleh suatu kurva tertutup di daerah tinjauan. Jika tidak ada himpunan bagian dengan Σ I(p_j) = +1, maka orbit tertutup mustahil ada di sana.</p>
  <h4>Contoh &amp; latihan</h4><p>Tandai contoh aplikasi pada sistem persaingan dua spesies dengan satu pelana internal di kuadran pertama: tidak mungkin muncul siklus batas yang hanya mengelilingi pelana koeksistensi tersebut (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Teorema indeks memberikan syarat perlu (untuk menolak keberadaan orbit tertutup), bukan syarat cukup untuk menjamin keberadaannya.</p>
  <h4>Keterkaitan</h4><p>Menggenapkan alat topologis Bab 7–8 dan bersinergi dengan uji analitik divergensi Bendixson–Dulac pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan pasti ada siklus batas hanya karena ditemukan satu titik seimbang berindeks +1 di daerah tersebut.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Kriteria Bendixon negatif</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan Kriteria Negatif Bendixson dan perluasan Dulac untuk membuktikan ketiadaan lintasan tertutup pada daerah terhubung sederhana melalui tanda divergensi medan vektor.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Fokus capaian subbab ini adalah menguasai aspek contoh kasus pada topik kriteria negatif Bendixson dan perluasan Dulac tanpa melanggar hipotesis domain.</p>
  <h4>Poin bahasan</h4><p>Pembahasan menitikberatkan pada contoh kasus dalam kerangka kriteria negatif Bendixson dan perluasan Dulac (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Domain D pada bidang disebut terhubung sederhana (simply connected) apabila setiap kurva tertutup sederhana di D dapat dikerutkan secara kontinu menjadi satu titik tanpa keluar dari D. Fungsi pembobot Dulac φ(x, y) adalah fungsi C¹ taknol yang dipilih agar ∇·(φf) bertanda tetap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung div(f) = Pₓ + Qᵧ (atau div(φf) = (φP)ₓ + (φQ)ᵧ). Apabila ekspresi tersebut tidak berubah tanda dan tidak bernilai nol identik pada domain terhubung sederhana D, maka tidak ada lintasan periodik tertutup yang termuat seluruhnya di D.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pendulum teredam x′ = y, y′ = −sin x − c y dengan c positif, divergensi ∂P/∂x + ∂Q/∂y = −c selalu negatif di seluruh bidang R² yang terhubung sederhana sehingga tidak mungkin ada orbit tertutup (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Metode ini hanya mampu menolak keberadaan orbit tertutup pada domain terhubung sederhana, tidak dapat membuktikan keberadaannya.</p>
  <h4>Keterkaitan</h4><p>Melengkapi syarat perlu topologis Bab 9 dan membantu mempersempit lokasi pencarian siklus batas pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan Kriteria Bendixson pada domain anulus yang berlubang padahal Teorema Green mensyaratkan domain terhubung sederhana.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melalui subbab ini, pembaca dapat memverifikasi aspek memeriksa hasil pada topik kriteria negatif Bendixson dan perluasan Dulac dalam konteks sistem otonom planar.</p>
  <h4>Poin bahasan</h4><p>Rangkaian argumen disusun di sekitar memeriksa hasil dalam kerangka kriteria negatif Bendixson dan perluasan Dulac (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Domain D pada bidang disebut terhubung sederhana (simply connected) apabila setiap kurva tertutup sederhana di D dapat dikerutkan secara kontinu menjadi satu titik tanpa keluar dari D. Fungsi pembobot Dulac φ(x, y) adalah fungsi C¹ taknol yang dipilih agar ∇·(φf) bertanda tetap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung div(f) = Pₓ + Qᵧ (atau div(φf) = (φP)ₓ + (φQ)ᵧ). Apabila ekspresi tersebut tidak berubah tanda dan tidak bernilai nol identik pada domain terhubung sederhana D, maka tidak ada lintasan periodik tertutup yang termuat seluruhnya di D.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem x′ = x − y − x³, y′ = x + y − y³, divergensi bernilai 2 − 3(x² + y²) yang berubah tanda pada lingkaran x² + y² = 2/3, sehingga Kriteria Bendixson gagal menyimpulkan ketiadaan siklus (Perko, 2001).</p>
  <h4>Batas Cakupan</h4><p>Metode ini hanya mampu menolak keberadaan orbit tertutup pada domain terhubung sederhana, tidak dapat membuktikan keberadaannya.</p>
  <h4>Keterkaitan</h4><p>Melengkapi syarat perlu topologis Bab 9 dan membantu mempersempit lokasi pencarian siklus batas pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan Kriteria Bendixson pada domain anulus yang berlubang padahal Teorema Green mensyaratkan domain terhubung sederhana.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target kompetensi subbab ini ialah menafsirkan aspek menyimpulkan pada topik kriteria negatif Bendixson dan perluasan Dulac beserta batas berlakunya.</p>
  <h4>Poin bahasan</h4><p>Inti penalaran diarahkan kepada menyimpulkan dalam kerangka kriteria negatif Bendixson dan perluasan Dulac (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Domain D pada bidang disebut terhubung sederhana (simply connected) apabila setiap kurva tertutup sederhana di D dapat dikerutkan secara kontinu menjadi satu titik tanpa keluar dari D. Fungsi pembobot Dulac φ(x, y) adalah fungsi C¹ taknol yang dipilih agar ∇·(φf) bertanda tetap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung div(f) = Pₓ + Qᵧ (atau div(φf) = (φP)ₓ + (φQ)ᵧ). Apabila ekspresi tersebut tidak berubah tanda dan tidak bernilai nol identik pada domain terhubung sederhana D, maka tidak ada lintasan periodik tertutup yang termuat seluruhnya di D.</p>
  <h4>Contoh &amp; latihan</h4><p>Gunakan fungsi Dulac φ(x, y) = 1/(xy) pada sistem Lotka–Volterra bersaing x′ = x(a − bx − cy), y′ = y(d − ex − fy) di kuadran pertama terbuka: divergensi ∇·(φf) = −b/y − f/x selalu negatif sehingga mustahil ada siklus batas koeksistensi (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Metode ini hanya mampu menolak keberadaan orbit tertutup pada domain terhubung sederhana, tidak dapat membuktikan keberadaannya.</p>
  <h4>Keterkaitan</h4><p>Melengkapi syarat perlu topologis Bab 9 dan membantu mempersempit lokasi pencarian siklus batas pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan Kriteria Bendixson pada domain anulus yang berlubang padahal Teorema Green mensyaratkan domain terhubung sederhana.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mengkaji subbab ini, pembaca mampu menguraikan aspek mencatat hasil pada topik kriteria negatif Bendixson dan perluasan Dulac tanpa melanggar hipotesis domain.</p>
  <h4>Poin bahasan</h4><p>Alur analisis bertumpu pada mencatat hasil dalam kerangka kriteria negatif Bendixson dan perluasan Dulac (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Domain D pada bidang disebut terhubung sederhana (simply connected) apabila setiap kurva tertutup sederhana di D dapat dikerutkan secara kontinu menjadi satu titik tanpa keluar dari D. Fungsi pembobot Dulac φ(x, y) adalah fungsi C¹ taknol yang dipilih agar ∇·(φf) bertanda tetap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung div(f) = Pₓ + Qᵧ (atau div(φf) = (φP)ₓ + (φQ)ᵧ). Apabila ekspresi tersebut tidak berubah tanda dan tidak bernilai nol identik pada domain terhubung sederhana D, maka tidak ada lintasan periodik tertutup yang termuat seluruhnya di D.</p>
  <h4>Contoh &amp; latihan</h4><p>Catat syarat domain: anulus {0,5 ≤ r ≤ 2} tidak terhubung sederhana (berlubang) sehingga meskipun divergensi bertanda tetap di anulus itu, siklus batas tetap dapat muncul di sana (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Metode ini hanya mampu menolak keberadaan orbit tertutup pada domain terhubung sederhana, tidak dapat membuktikan keberadaannya.</p>
  <h4>Keterkaitan</h4><p>Melengkapi syarat perlu topologis Bab 9 dan membantu mempersempit lokasi pencarian siklus batas pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan Kriteria Bendixson pada domain anulus yang berlubang padahal Teorema Green mensyaratkan domain terhubung sederhana.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menandai daerah</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca diharapkan sanggup menerapkan aspek latihan menandai daerah pada topik kriteria negatif Bendixson dan perluasan Dulac dalam konteks sistem otonom planar.</p>
  <h4>Poin bahasan</h4><p>Pokok pengujian ditekankan pada latihan menandai daerah dalam kerangka kriteria negatif Bendixson dan perluasan Dulac (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Domain D pada bidang disebut terhubung sederhana (simply connected) apabila setiap kurva tertutup sederhana di D dapat dikerutkan secara kontinu menjadi satu titik tanpa keluar dari D. Fungsi pembobot Dulac φ(x, y) adalah fungsi C¹ taknol yang dipilih agar ∇·(φf) bertanda tetap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung div(f) = Pₓ + Qᵧ (atau div(φf) = (φP)ₓ + (φQ)ᵧ). Apabila ekspresi tersebut tidak berubah tanda dan tidak bernilai nol identik pada domain terhubung sederhana D, maka tidak ada lintasan periodik tertutup yang termuat seluruhnya di D.</p>
  <h4>Contoh &amp; latihan</h4><p>Tandai daerah uji D pada sistem x′ = y, y′ = −x + y(x² − 1): divergensi bernilai x² − 1 yang negatif pada jalur |x| kurang dari 1; maka tidak ada orbit tertutup yang seluruhnya berada di dalam jalur vertikal |x| kurang dari 1 (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Metode ini hanya mampu menolak keberadaan orbit tertutup pada domain terhubung sederhana, tidak dapat membuktikan keberadaannya.</p>
  <h4>Keterkaitan</h4><p>Melengkapi syarat perlu topologis Bab 9 dan membantu mempersempit lokasi pencarian siklus batas pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan Kriteria Bendixson pada domain anulus yang berlubang padahal Teorema Green mensyaratkan domain terhubung sederhana.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa lintasan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Subbab ini membekali pembaca untuk membuktikan aspek memeriksa lintasan pada topik kriteria negatif Bendixson dan perluasan Dulac beserta batas berlakunya.</p>
  <h4>Poin bahasan</h4><p>Uraian mendalam mencakup memeriksa lintasan dalam kerangka kriteria negatif Bendixson dan perluasan Dulac (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Domain D pada bidang disebut terhubung sederhana (simply connected) apabila setiap kurva tertutup sederhana di D dapat dikerutkan secara kontinu menjadi satu titik tanpa keluar dari D. Fungsi pembobot Dulac φ(x, y) adalah fungsi C¹ taknol yang dipilih agar ∇·(φf) bertanda tetap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung div(f) = Pₓ + Qᵧ (atau div(φf) = (φP)ₓ + (φQ)ᵧ). Apabila ekspresi tersebut tidak berubah tanda dan tidak bernilai nol identik pada domain terhubung sederhana D, maka tidak ada lintasan periodik tertutup yang termuat seluruhnya di D.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji kembali dengan Teorema Green: jika lintasan tertutup γ membatasi daerah D, maka ∬_D (∂P/∂x + ∂Q/∂y) dA = ∮_γ (P dy − Q dx) = 0 karena pada lintasan berlaku dx = P dt dan dy = Q dt (Perko, 2001).</p>
  <h4>Batas Cakupan</h4><p>Metode ini hanya mampu menolak keberadaan orbit tertutup pada domain terhubung sederhana, tidak dapat membuktikan keberadaannya.</p>
  <h4>Keterkaitan</h4><p>Melengkapi syarat perlu topologis Bab 9 dan membantu mempersempit lokasi pencarian siklus batas pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan Kriteria Bendixson pada domain anulus yang berlubang padahal Teorema Green mensyaratkan domain terhubung sederhana.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Menaksir letak siklus</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggabungkan batas radial daerah terperangkap dan daerah larangan Bendixson untuk melokalisasi pita atau cincin tempat siklus batas mungkin berada.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melalui subbab ini, pembaca dapat memverifikasi aspek contoh kasus pada topik melokalisasi posisi siklus batas dengan batas dalam dan luar melalui contoh dan uji tanda yang sahih.</p>
  <h4>Poin bahasan</h4><p>Inti penalaran diarahkan kepada contoh kasus dalam kerangka melokalisasi posisi siklus batas dengan batas dalam dan luar (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Pita lokalisasi siklus adalah daerah kompak berlubang A = {p : r_min ≤ d(p, p₀) ≤ r_max} yang terbukti secara analitik memuat seluruh lintasan siklus batas γ sehingga amplitudo dan rentang variabelnya dapat ditaksir dari atas dan bawah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cari nilai minimum dan maksimum dari r* di mana f · r_hat = 0 sebagai fungsi sudut θ: r_min ≤ inf_θ r*(θ) dan r_max ≥ sup_θ r*(θ). Pastikan tidak ada titik seimbang lain pada pita [r_min, r_max].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem x′ = x − y − x(x² + y²), y′ = x + y − y(x² + y²), batas divergensi x² + y² = 2/3 dan batas luar r = 1,2 mengunci bahwa jika siklus berada di luar cakram divergensi negatif, ia harus memotong atau berada di luar r = √(2/3) ≈ 0,816 (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada lokalisasi analitik konservatif; perhitungan bentuk persis kurva limit dilakukan secara numerik di luar buku ini.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 5–6 dan Bab 10, sekaligus membuka jalan ke penaksiran amplitudo pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan jari-jari terbesar dari nullcline saja tanpa memeriksa apakah lintasan berbelok lebih jauh di luar nullcline sebelum berbalik arah.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target kompetensi subbab ini ialah menafsirkan aspek memeriksa hasil pada topik melokalisasi posisi siklus batas dengan batas dalam dan luar secara tepat dan sistematis.</p>
  <h4>Poin bahasan</h4><p>Alur analisis bertumpu pada memeriksa hasil dalam kerangka melokalisasi posisi siklus batas dengan batas dalam dan luar (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Pita lokalisasi siklus adalah daerah kompak berlubang A = {p : r_min ≤ d(p, p₀) ≤ r_max} yang terbukti secara analitik memuat seluruh lintasan siklus batas γ sehingga amplitudo dan rentang variabelnya dapat ditaksir dari atas dan bawah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cari nilai minimum dan maksimum dari r* di mana f · r_hat = 0 sebagai fungsi sudut θ: r_min ≤ inf_θ r*(θ) dan r_max ≥ sup_θ r*(θ). Pastikan tidak ada titik seimbang lain pada pita [r_min, r_max].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk sistem polar r′ = r(1 − r² + 0,25 sin 2θ), θ′ = 1, nilai radial terperangkap antara r_min = √0,75 ≈ 0,866 dan r_max = √1,25 ≈ 1,118 sehingga siklus batas pasti terletak sepenuhnya di pita tersebut (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada lokalisasi analitik konservatif; perhitungan bentuk persis kurva limit dilakukan secara numerik di luar buku ini.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 5–6 dan Bab 10, sekaligus membuka jalan ke penaksiran amplitudo pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan jari-jari terbesar dari nullcline saja tanpa memeriksa apakah lintasan berbelok lebih jauh di luar nullcline sebelum berbalik arah.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mengkaji subbab ini, pembaca mampu menguraikan aspek menyimpulkan pada topik melokalisasi posisi siklus batas dengan batas dalam dan luar dengan perhitungan analitik yang terukur.</p>
  <h4>Poin bahasan</h4><p>Pokok pengujian ditekankan pada menyimpulkan dalam kerangka melokalisasi posisi siklus batas dengan batas dalam dan luar (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Pita lokalisasi siklus adalah daerah kompak berlubang A = {p : r_min ≤ d(p, p₀) ≤ r_max} yang terbukti secara analitik memuat seluruh lintasan siklus batas γ sehingga amplitudo dan rentang variabelnya dapat ditaksir dari atas dan bawah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cari nilai minimum dan maksimum dari r* di mana f · r_hat = 0 sebagai fungsi sudut θ: r_min ≤ inf_θ r*(θ) dan r_max ≥ sup_θ r*(θ). Pastikan tidak ada titik seimbang lain pada pita [r_min, r_max].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah siklus batas mengelilingi tepat satu titik seimbang, gunakan garis nullcline x′ = 0 dan y′ = 0 untuk membatasi empat sisi kotak luar yang tidak dapat ditembus keluar (Perko, 2001).</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada lokalisasi analitik konservatif; perhitungan bentuk persis kurva limit dilakukan secara numerik di luar buku ini.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 5–6 dan Bab 10, sekaligus membuka jalan ke penaksiran amplitudo pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan jari-jari terbesar dari nullcline saja tanpa memeriksa apakah lintasan berbelok lebih jauh di luar nullcline sebelum berbalik arah.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca diharapkan sanggup menerapkan aspek mencatat hasil pada topik melokalisasi posisi siklus batas dengan batas dalam dan luar melalui contoh dan uji tanda yang sahih.</p>
  <h4>Poin bahasan</h4><p>Uraian mendalam mencakup mencatat hasil dalam kerangka melokalisasi posisi siklus batas dengan batas dalam dan luar (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Pita lokalisasi siklus adalah daerah kompak berlubang A = {p : r_min ≤ d(p, p₀) ≤ r_max} yang terbukti secara analitik memuat seluruh lintasan siklus batas γ sehingga amplitudo dan rentang variabelnya dapat ditaksir dari atas dan bawah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cari nilai minimum dan maksimum dari r* di mana f · r_hat = 0 sebagai fungsi sudut θ: r_min ≤ inf_θ r*(θ) dan r_max ≥ sup_θ r*(θ). Pastikan tidak ada titik seimbang lain pada pita [r_min, r_max].</p>
  <h4>Contoh &amp; latihan</h4><p>Catat hasil pelokalan dalam format interval jari-jari [r_min, r_max] beserta syarat agar semua titik seimbang di luar daerah tetap terisolasi (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada lokalisasi analitik konservatif; perhitungan bentuk persis kurva limit dilakukan secara numerik di luar buku ini.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 5–6 dan Bab 10, sekaligus membuka jalan ke penaksiran amplitudo pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan jari-jari terbesar dari nullcline saja tanpa memeriksa apakah lintasan berbelok lebih jauh di luar nullcline sebelum berbalik arah.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa lintasan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Subbab ini membekali pembaca untuk membuktikan aspek memeriksa lintasan pada topik melokalisasi posisi siklus batas dengan batas dalam dan luar secara tepat dan sistematis.</p>
  <h4>Poin bahasan</h4><p>Pembahasan menitikberatkan pada memeriksa lintasan dalam kerangka melokalisasi posisi siklus batas dengan batas dalam dan luar (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Pita lokalisasi siklus adalah daerah kompak berlubang A = {p : r_min ≤ d(p, p₀) ≤ r_max} yang terbukti secara analitik memuat seluruh lintasan siklus batas γ sehingga amplitudo dan rentang variabelnya dapat ditaksir dari atas dan bawah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cari nilai minimum dan maksimum dari r* di mana f · r_hat = 0 sebagai fungsi sudut θ: r_min ≤ inf_θ r*(θ) dan r_max ≥ sup_θ r*(θ). Pastikan tidak ada titik seimbang lain pada pita [r_min, r_max].</p>
  <h4>Contoh &amp; latihan</h4><p>Periksa apakah batas dalam hasil estimasi menyentuh titik seimbang: pastikan r_min benar-benar positif di luar lingkungan ε titik seimbang tak stabil (Hirsch et al., 2013).</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada lokalisasi analitik konservatif; perhitungan bentuk persis kurva limit dilakukan secara numerik di luar buku ini.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 5–6 dan Bab 10, sekaligus membuka jalan ke penaksiran amplitudo pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan jari-jari terbesar dari nullcline saja tanpa memeriksa apakah lintasan berbelok lebih jauh di luar nullcline sebelum berbalik arah.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Tabel pemeriksaan daerah</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun format tabel kerja standar untuk memeriksa daerah terperangkap secara sistematis, mencakup kolom identitas daerah, tanda medan di batas, arah putaran, dan kesimpulan akhir.</p>

  <details>
  <summary><h3>A. Kolom daerah</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target kompetensi subbab ini ialah menafsirkan aspek kolom daerah pada topik tabel audit sistematis daerah terperangkap dan batas dalam konteks sistem otonom planar.</p>
  <h4>Poin bahasan</h4><p>Pokok pengujian ditekankan pada kolom daerah dalam kerangka tabel audit sistematis daerah terperangkap dan batas (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel Pemeriksaan Daerah adalah daftar uji terstruktur lima kolom (daerah, sifat topologi, titik seimbang internal, tanda aliran batas, dan putusan Poincaré–Bendixson) untuk memverifikasi keabsahan klaim keberadaan siklus batas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Isi setiap baris secara berurutan: pastikan status kompak terlebih dahulu, hitung jumlah titik seimbang, evaluasi f · n_in pada semua segmen batas, periksa orientasi sudut θ′, lalu tarik kesimpulan Lulus atau Perlu Revisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kolom daerah memuat definisi himpunan seperti A = {0,5 ≤ r ≤ 1,5} beserta status kompak (tertutup dan terbatas) dan jumlah titik seimbang di dalamnya (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Format tabel berlaku untuk sistem planar otonom berbatas lingkaran, elips, atau poligon sederhana.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh prosedur Bab 4–11 menjadi lembar kerja siap pakai untuk latihan Bab 14–15.</p>
  <h4>Kesalahan umum</h4><p>Mengisi kolom kesimpulan sebelum memverifikasi kolom titik seimbang internal dan orientasi batas pada semua segmen.</p>
  </details>

  <details>
  <summary><h3>B. Kolom tanda medan di batas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mengkaji subbab ini, pembaca mampu menguraikan aspek kolom tanda medan di batas pada topik tabel audit sistematis daerah terperangkap dan batas beserta batas berlakunya.</p>
  <h4>Poin bahasan</h4><p>Uraian mendalam mencakup kolom tanda medan di batas dalam kerangka tabel audit sistematis daerah terperangkap dan batas (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel Pemeriksaan Daerah adalah daftar uji terstruktur lima kolom (daerah, sifat topologi, titik seimbang internal, tanda aliran batas, dan putusan Poincaré–Bendixson) untuk memverifikasi keabsahan klaim keberadaan siklus batas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Isi setiap baris secara berurutan: pastikan status kompak terlebih dahulu, hitung jumlah titik seimbang, evaluasi f · n_in pada semua segmen batas, periksa orientasi sudut θ′, lalu tarik kesimpulan Lulus atau Perlu Revisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kolom tanda medan di batas mencatat nilai f · n_out = r′ pada r = 0,5 (positif 0,375 menuju dalam anulus) dan pada r = 1,5 (negatif −1,875 menuju dalam anulus) (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Format tabel berlaku untuk sistem planar otonom berbatas lingkaran, elips, atau poligon sederhana.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh prosedur Bab 4–11 menjadi lembar kerja siap pakai untuk latihan Bab 14–15.</p>
  <h4>Kesalahan umum</h4><p>Mengisi kolom kesimpulan sebelum memverifikasi kolom titik seimbang internal dan orientasi batas pada semua segmen.</p>
  </details>

  <details>
  <summary><h3>C. Contoh pengisian</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca diharapkan sanggup menerapkan aspek contoh pengisian pada topik tabel audit sistematis daerah terperangkap dan batas tanpa melanggar hipotesis domain.</p>
  <h4>Poin bahasan</h4><p>Pembahasan menitikberatkan pada contoh pengisian dalam kerangka tabel audit sistematis daerah terperangkap dan batas (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel Pemeriksaan Daerah adalah daftar uji terstruktur lima kolom (daerah, sifat topologi, titik seimbang internal, tanda aliran batas, dan putusan Poincaré–Bendixson) untuk memverifikasi keabsahan klaim keberadaan siklus batas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Isi setiap baris secara berurutan: pastikan status kompak terlebih dahulu, hitung jumlah titik seimbang, evaluasi f · n_in pada semua segmen batas, periksa orientasi sudut θ′, lalu tarik kesimpulan Lulus atau Perlu Revisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh pengisian untuk r′ = r(1 − r²), θ′ = 1 menghasilkan baris: daerah A = {0,5 ≤ r ≤ 1,5} | kompak: Ya | titik seimbang di A: 0 | f·n_in batas dalam: +0,375 | f·n_in batas luar: +1,875 | kesimpulan: Memuat siklus batas (Perko, 2001).</p>
  <h4>Batas Cakupan</h4><p>Format tabel berlaku untuk sistem planar otonom berbatas lingkaran, elips, atau poligon sederhana.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh prosedur Bab 4–11 menjadi lembar kerja siap pakai untuk latihan Bab 14–15.</p>
  <h4>Kesalahan umum</h4><p>Mengisi kolom kesimpulan sebelum memverifikasi kolom titik seimbang internal dan orientasi batas pada semua segmen.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa arah putaran batas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Subbab ini membekali pembaca untuk membuktikan aspek memeriksa arah putaran batas pada topik tabel audit sistematis daerah terperangkap dan batas dalam konteks sistem otonom planar.</p>
  <h4>Poin bahasan</h4><p>Rangkaian argumen disusun di sekitar memeriksa arah putaran batas dalam kerangka tabel audit sistematis daerah terperangkap dan batas (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel Pemeriksaan Daerah adalah daftar uji terstruktur lima kolom (daerah, sifat topologi, titik seimbang internal, tanda aliran batas, dan putusan Poincaré–Bendixson) untuk memverifikasi keabsahan klaim keberadaan siklus batas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Isi setiap baris secara berurutan: pastikan status kompak terlebih dahulu, hitung jumlah titik seimbang, evaluasi f · n_in pada semua segmen batas, periksa orientasi sudut θ′, lalu tarik kesimpulan Lulus atau Perlu Revisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kolom pemeriksaan arah putaran memastikan θ′ bernilai positif (berlawanan jarum jam) atau negatif (searah jarum jam) di seluruh A tanpa berhenti di θ′ = 0 (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Format tabel berlaku untuk sistem planar otonom berbatas lingkaran, elips, atau poligon sederhana.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh prosedur Bab 4–11 menjadi lembar kerja siap pakai untuk latihan Bab 14–15.</p>
  <h4>Kesalahan umum</h4><p>Mengisi kolom kesimpulan sebelum memverifikasi kolom titik seimbang internal dan orientasi batas pada semua segmen.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Fokus capaian subbab ini adalah menguasai aspek mencatat hasil pada topik tabel audit sistematis daerah terperangkap dan batas beserta batas berlakunya.</p>
  <h4>Poin bahasan</h4><p>Inti penalaran diarahkan kepada mencatat hasil dalam kerangka tabel audit sistematis daerah terperangkap dan batas (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel Pemeriksaan Daerah adalah daftar uji terstruktur lima kolom (daerah, sifat topologi, titik seimbang internal, tanda aliran batas, dan putusan Poincaré–Bendixson) untuk memverifikasi keabsahan klaim keberadaan siklus batas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Isi setiap baris secara berurutan: pastikan status kompak terlebih dahulu, hitung jumlah titik seimbang, evaluasi f · n_in pada semua segmen batas, periksa orientasi sudut θ′, lalu tarik kesimpulan Lulus atau Perlu Revisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Catat hasil baris gagal bila ditemukan titik seimbang di dalam A atau segmen batas yang bocor keluar, lalu tulis tindakan koreksi jari-jari atau lubang pengecualiannya (Hirsch et al., 2013).</p>
  <h4>Batas Cakupan</h4><p>Format tabel berlaku untuk sistem planar otonom berbatas lingkaran, elips, atau poligon sederhana.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh prosedur Bab 4–11 menjadi lembar kerja siap pakai untuk latihan Bab 14–15.</p>
  <h4>Kesalahan umum</h4><p>Mengisi kolom kesimpulan sebelum memverifikasi kolom titik seimbang internal dan orientasi batas pada semua segmen.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Kesalahan umum siklus batas</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas enam kekeliruan paling sering muncul dalam analisis siklus batas—seperti mengira pusat sebagai siklus, salah menyusun batas, atau lupa memeriksa titik seimbang internal—beserta cara memperbaikinya.</p>

  <details>
  <summary><h3>A. Menganggap pusat sebagai siklus</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mengkaji subbab ini, pembaca mampu menguraikan aspek menganggap pusat sebagai siklus pada topik diagnosis dan perbaikan kesalahan umum siklus batas secara tepat dan sistematis.</p>
  <h4>Poin bahasan</h4><p>Pembahasan menitikberatkan pada menganggap pusat sebagai siklus dalam kerangka diagnosis dan perbaikan kesalahan umum siklus batas (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Kegagalan validasi siklus terjadi ketika satu atau lebih syarat hipotesis teorema (isolasi, kekompakan, invariansi positif, ketiadaan titik seimbang, atau keterhubungan sederhana) diabaikan dalam penalaran kualitatif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur koreksi empat langkah: (1) identifikasi hipotesis yang dilanggar, (2) tunjukkan contoh penyangkal atau titik batas yang bocor, (3) modifikasi domain (lubangi, perluas, atau pisahkan), (4) ulangi uji tanda aliran dan titik seimbang.</p>
  <h4>Contoh &amp; latihan</h4><p>Menganggap orbit tertutup osilator harmonik x″ + x = 0 sebagai siklus batas keliru karena orbitnya membentuk keluarga kontinu r = c tanpa satu pun yang terisolasi; perbaikannya adalah memeriksa turunan H′ atau tanda radial g(r) (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Menyasar kekeliruan konseptual dan aljabar pada sistem planar otonom; kesalahan numerik integrasi waktu dibahas di cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan verifikasi kritis antara teori Bab 1–12 dan paket latihan Bab 14–16.</p>
  <h4>Kesalahan umum</h4><p>Menghapus tanda minus pada turunan fungsi radial sehingga siklus batas stabil salah dilaporkan sebagai penolak.</p>
  </details>

  <details>
  <summary><h3>B. Salah menyusun daerah</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca diharapkan sanggup menerapkan aspek salah menyusun daerah pada topik diagnosis dan perbaikan kesalahan umum siklus batas dengan perhitungan analitik yang terukur.</p>
  <h4>Poin bahasan</h4><p>Rangkaian argumen disusun di sekitar salah menyusun daerah dalam kerangka diagnosis dan perbaikan kesalahan umum siklus batas (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Kegagalan validasi siklus terjadi ketika satu atau lebih syarat hipotesis teorema (isolasi, kekompakan, invariansi positif, ketiadaan titik seimbang, atau keterhubungan sederhana) diabaikan dalam penalaran kualitatif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur koreksi empat langkah: (1) identifikasi hipotesis yang dilanggar, (2) tunjukkan contoh penyangkal atau titik batas yang bocor, (3) modifikasi domain (lubangi, perluas, atau pisahkan), (4) ulangi uji tanda aliran dan titik seimbang.</p>
  <h4>Contoh &amp; latihan</h4><p>Menyusun cakram penuh {r ≤ 2} untuk r′ = r(1 − r²), θ′ = 1 keliru karena titik asal (0, 0) adalah titik seimbang; perbaikannya adalah melubangi titik asal menjadi anulus {0,5 ≤ r ≤ 2} (Perko, 2001).</p>
  <h4>Batas Cakupan</h4><p>Menyasar kekeliruan konseptual dan aljabar pada sistem planar otonom; kesalahan numerik integrasi waktu dibahas di cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan verifikasi kritis antara teori Bab 1–12 dan paket latihan Bab 14–16.</p>
  <h4>Kesalahan umum</h4><p>Menghapus tanda minus pada turunan fungsi radial sehingga siklus batas stabil salah dilaporkan sebagai penolak.</p>
  </details>

  <details>
  <summary><h3>C. Lupa memeriksa titik di dalam</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Subbab ini membekali pembaca untuk membuktikan aspek lupa memeriksa titik di dalam pada topik diagnosis dan perbaikan kesalahan umum siklus batas melalui contoh dan uji tanda yang sahih.</p>
  <h4>Poin bahasan</h4><p>Inti penalaran diarahkan kepada lupa memeriksa titik di dalam dalam kerangka diagnosis dan perbaikan kesalahan umum siklus batas (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Kegagalan validasi siklus terjadi ketika satu atau lebih syarat hipotesis teorema (isolasi, kekompakan, invariansi positif, ketiadaan titik seimbang, atau keterhubungan sederhana) diabaikan dalam penalaran kualitatif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur koreksi empat langkah: (1) identifikasi hipotesis yang dilanggar, (2) tunjukkan contoh penyangkal atau titik batas yang bocor, (3) modifikasi domain (lubangi, perluas, atau pisahkan), (4) ulangi uji tanda aliran dan titik seimbang.</p>
  <h4>Contoh &amp; latihan</h4><p>Lupa memeriksa titik seimbang pada sudut ekstrem di poligon Sel&#x27;kov dapat melanggar syarat bebas titik seimbang; selalu selesaikan x′ = 0 dan y′ = 0 di seluruh interior daerah sebelum menarik kesimpulan (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Menyasar kekeliruan konseptual dan aljabar pada sistem planar otonom; kesalahan numerik integrasi waktu dibahas di cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan verifikasi kritis antara teori Bab 1–12 dan paket latihan Bab 14–16.</p>
  <h4>Kesalahan umum</h4><p>Menghapus tanda minus pada turunan fungsi radial sehingga siklus batas stabil salah dilaporkan sebagai penolak.</p>
  </details>

  <details>
  <summary><h3>D. Cara memperbaiki</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Fokus capaian subbab ini adalah menguasai aspek cara memperbaiki pada topik diagnosis dan perbaikan kesalahan umum siklus batas secara tepat dan sistematis.</p>
  <h4>Poin bahasan</h4><p>Alur analisis bertumpu pada cara memperbaiki dalam kerangka diagnosis dan perbaikan kesalahan umum siklus batas (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Kegagalan validasi siklus terjadi ketika satu atau lebih syarat hipotesis teorema (isolasi, kekompakan, invariansi positif, ketiadaan titik seimbang, atau keterhubungan sederhana) diabaikan dalam penalaran kualitatif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur koreksi empat langkah: (1) identifikasi hipotesis yang dilanggar, (2) tunjukkan contoh penyangkal atau titik batas yang bocor, (3) modifikasi domain (lubangi, perluas, atau pisahkan), (4) ulangi uji tanda aliran dan titik seimbang.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk memperbaiki batas yang bocor pada r′ = r(1 − r² + 0,3 cos θ), naikkan batas luar dari r = 1 menjadi r = 1,3 sehingga 1 − r² + 0,3 cos θ ≤ 1 − 1,69 + 0,3 = −0,39 negatif di semua sudut (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Menyasar kekeliruan konseptual dan aljabar pada sistem planar otonom; kesalahan numerik integrasi waktu dibahas di cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan verifikasi kritis antara teori Bab 1–12 dan paket latihan Bab 14–16.</p>
  <h4>Kesalahan umum</h4><p>Menghapus tanda minus pada turunan fungsi radial sehingga siklus batas stabil salah dilaporkan sebagai penolak.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menandai daerah</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melalui subbab ini, pembaca dapat memverifikasi aspek latihan menandai daerah pada topik diagnosis dan perbaikan kesalahan umum siklus batas dengan perhitungan analitik yang terukur.</p>
  <h4>Poin bahasan</h4><p>Pokok pengujian ditekankan pada latihan menandai daerah dalam kerangka diagnosis dan perbaikan kesalahan umum siklus batas (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Kegagalan validasi siklus terjadi ketika satu atau lebih syarat hipotesis teorema (isolasi, kekompakan, invariansi positif, ketiadaan titik seimbang, atau keterhubungan sederhana) diabaikan dalam penalaran kualitatif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur koreksi empat langkah: (1) identifikasi hipotesis yang dilanggar, (2) tunjukkan contoh penyangkal atau titik batas yang bocor, (3) modifikasi domain (lubangi, perluas, atau pisahkan), (4) ulangi uji tanda aliran dan titik seimbang.</p>
  <h4>Contoh &amp; latihan</h4><p>Latihan menandai daerah: pada x′ = y, y′ = −x + y(1 − x² − y²), lingkari daerah yang gagal menjadi domain Bendixson (cakram penuh yang melewati lingkaran satuan r = 1) (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Menyasar kekeliruan konseptual dan aljabar pada sistem planar otonom; kesalahan numerik integrasi waktu dibahas di cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan verifikasi kritis antara teori Bab 1–12 dan paket latihan Bab 14–16.</p>
  <h4>Kesalahan umum</h4><p>Menghapus tanda minus pada turunan fungsi radial sehingga siklus batas stabil salah dilaporkan sebagai penolak.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa lintasan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target kompetensi subbab ini ialah menafsirkan aspek memeriksa lintasan pada topik diagnosis dan perbaikan kesalahan umum siklus batas melalui contoh dan uji tanda yang sahih.</p>
  <h4>Poin bahasan</h4><p>Uraian mendalam mencakup memeriksa lintasan dalam kerangka diagnosis dan perbaikan kesalahan umum siklus batas (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Kegagalan validasi siklus terjadi ketika satu atau lebih syarat hipotesis teorema (isolasi, kekompakan, invariansi positif, ketiadaan titik seimbang, atau keterhubungan sederhana) diabaikan dalam penalaran kualitatif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur koreksi empat langkah: (1) identifikasi hipotesis yang dilanggar, (2) tunjukkan contoh penyangkal atau titik batas yang bocor, (3) modifikasi domain (lubangi, perluas, atau pisahkan), (4) ulangi uji tanda aliran dan titik seimbang.</p>
  <h4>Contoh &amp; latihan</h4><p>Periksa ulang lintasan uji dengan membandingkan tanda komponen kecepatan pada titik sampel batas atas, bawah, kiri, dan kanan agar tidak ada kesalahan aljabar tanda (Hirsch et al., 2013).</p>
  <h4>Batas Cakupan</h4><p>Menyasar kekeliruan konseptual dan aljabar pada sistem planar otonom; kesalahan numerik integrasi waktu dibahas di cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan verifikasi kritis antara teori Bab 1–12 dan paket latihan Bab 14–16.</p>
  <h4>Kesalahan umum</h4><p>Menghapus tanda minus pada turunan fungsi radial sehingga siklus batas stabil salah dilaporkan sebagai penolak.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan identifikasi siklus</h2></summary>
<p><strong>Catatan:</strong> Bab ini berisi paket latihan terstruktur untuk mengidentifikasi keberadaan, jumlah, dan stabilitas siklus batas pada sistem sederhana, sistem dua titik seimbang, dan soal campuran.</p>

  <details>
  <summary><h3>A. Soal sistem sederhana</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca diharapkan sanggup menerapkan aspek soal sistem sederhana pada topik latihan identifikasi siklus batas dan stabilitasnya beserta batas berlakunya.</p>
  <h4>Poin bahasan</h4><p>Inti penalaran diarahkan kepada soal sistem sederhana dalam kerangka latihan identifikasi siklus batas dan stabilitasnya (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Klasifikasi lengkap sebuah sistem pada latihan ini mencakup status keberadaan siklus, lokasi tepat atau pita batasnya, tipe stabilitas (stabil, tak stabil, semistabil), serta keberadaan atau ketiadaan pusat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kerjakan dengan urutan: ubah ke koordinat kutub bila simetris, atau uji divergensi Bendixson untuk menolak lebih dulu; kemudian gunakan indeks Poincaré dan Poincaré–Bendixson bila ada indikasi osilasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal sistem sederhana: selidiki r′ = r(4 − r²), θ′ = 1. Jawab: terdapat satu siklus batas stabil di r = 2 karena g(r) positif untuk r di (0, 2) dan negatif untuk r melebihi 2 (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Latihan dibatasi pada sistem polinomial dan kutub planar yang dapat diselesaikan secara analitik tanpa simulasi komputer.</p>
  <h4>Keterkaitan</h4><p>Menguji penguasaan langsung materi Bab 1–3, Bab 9–10, dan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Langsung melompat ke kesimpulan stabilitas tanpa memeriksa apakah θ′ bisa bernilai nol di suatu sudut pada r = r*.</p>
  </details>

  <details>
  <summary><h3>B. Soal sistem dua titik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Subbab ini membekali pembaca untuk membuktikan aspek soal sistem dua titik pada topik latihan identifikasi siklus batas dan stabilitasnya tanpa melanggar hipotesis domain.</p>
  <h4>Poin bahasan</h4><p>Alur analisis bertumpu pada soal sistem dua titik dalam kerangka latihan identifikasi siklus batas dan stabilitasnya (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Klasifikasi lengkap sebuah sistem pada latihan ini mencakup status keberadaan siklus, lokasi tepat atau pita batasnya, tipe stabilitas (stabil, tak stabil, semistabil), serta keberadaan atau ketiadaan pusat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kerjakan dengan urutan: ubah ke koordinat kutub bila simetris, atau uji divergensi Bendixson untuk menolak lebih dulu; kemudian gunakan indeks Poincaré dan Poincaré–Bendixson bila ada indikasi osilasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal sistem dua titik: analisis x′ = x(1 − x² − y²) − y, y′ = y(1 − x² − y²) + x dan bandingkan terhadap sistem dua cabang r′ = r(r − 1)(3 − r), θ′ = 1 yang memiliki siklus tak stabil r = 1 dan siklus stabil r = 3 (Perko, 2001).</p>
  <h4>Batas Cakupan</h4><p>Latihan dibatasi pada sistem polinomial dan kutub planar yang dapat diselesaikan secara analitik tanpa simulasi komputer.</p>
  <h4>Keterkaitan</h4><p>Menguji penguasaan langsung materi Bab 1–3, Bab 9–10, dan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Langsung melompat ke kesimpulan stabilitas tanpa memeriksa apakah θ′ bisa bernilai nol di suatu sudut pada r = r*.</p>
  </details>

  <details>
  <summary><h3>C. Soal campuran</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Fokus capaian subbab ini adalah menguasai aspek soal campuran pada topik latihan identifikasi siklus batas dan stabilitasnya dalam konteks sistem otonom planar.</p>
  <h4>Poin bahasan</h4><p>Pokok pengujian ditekankan pada soal campuran dalam kerangka latihan identifikasi siklus batas dan stabilitasnya (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Klasifikasi lengkap sebuah sistem pada latihan ini mencakup status keberadaan siklus, lokasi tepat atau pita batasnya, tipe stabilitas (stabil, tak stabil, semistabil), serta keberadaan atau ketiadaan pusat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kerjakan dengan urutan: ubah ke koordinat kutub bila simetris, atau uji divergensi Bendixson untuk menolak lebih dulu; kemudian gunakan indeks Poincaré dan Poincaré–Bendixson bila ada indikasi osilasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal campuran: tentukan sistem mana yang memiliki siklus batas di antara (i) x′ = y, y′ = −x, (ii) x′ = y, y′ = −x − y, dan (iii) r′ = r(1 − r²)², θ′ = 1. Hanya (iii) yang memiliki siklus batas (semistabil di r = 1) (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Latihan dibatasi pada sistem polinomial dan kutub planar yang dapat diselesaikan secara analitik tanpa simulasi komputer.</p>
  <h4>Keterkaitan</h4><p>Menguji penguasaan langsung materi Bab 1–3, Bab 9–10, dan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Langsung melompat ke kesimpulan stabilitas tanpa memeriksa apakah θ′ bisa bernilai nol di suatu sudut pada r = r*.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melalui subbab ini, pembaca dapat memverifikasi aspek pembahasan pada topik latihan identifikasi siklus batas dan stabilitasnya beserta batas berlakunya.</p>
  <h4>Poin bahasan</h4><p>Uraian mendalam mencakup pembahasan dalam kerangka latihan identifikasi siklus batas dan stabilitasnya (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Klasifikasi lengkap sebuah sistem pada latihan ini mencakup status keberadaan siklus, lokasi tepat atau pita batasnya, tipe stabilitas (stabil, tak stabil, semistabil), serta keberadaan atau ketiadaan pusat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kerjakan dengan urutan: ubah ke koordinat kutub bila simetris, atau uji divergensi Bendixson untuk menolak lebih dulu; kemudian gunakan indeks Poincaré dan Poincaré–Bendixson bila ada indikasi osilasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pembahasan sistematis memaparkan setiap langkah transformasi kutub, pencarian akar g(r) = 0, uji tanda g′(r*), dan verifikasi tidak adanya titik seimbang di luar titik asal (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Latihan dibatasi pada sistem polinomial dan kutub planar yang dapat diselesaikan secara analitik tanpa simulasi komputer.</p>
  <h4>Keterkaitan</h4><p>Menguji penguasaan langsung materi Bab 1–3, Bab 9–10, dan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Langsung melompat ke kesimpulan stabilitas tanpa memeriksa apakah θ′ bisa bernilai nol di suatu sudut pada r = r*.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa lintasan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target kompetensi subbab ini ialah menafsirkan aspek memeriksa lintasan pada topik latihan identifikasi siklus batas dan stabilitasnya tanpa melanggar hipotesis domain.</p>
  <h4>Poin bahasan</h4><p>Pembahasan menitikberatkan pada memeriksa lintasan dalam kerangka latihan identifikasi siklus batas dan stabilitasnya (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Klasifikasi lengkap sebuah sistem pada latihan ini mencakup status keberadaan siklus, lokasi tepat atau pita batasnya, tipe stabilitas (stabil, tak stabil, semistabil), serta keberadaan atau ketiadaan pusat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kerjakan dengan urutan: ubah ke koordinat kutub bila simetris, atau uji divergensi Bendixson untuk menolak lebih dulu; kemudian gunakan indeks Poincaré dan Poincaré–Bendixson bila ada indikasi osilasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pemeriksaan lintasan akhir memastikan arah putaran θ′ konsisten dan seluruh lintasan uji dari r₀ = 0,5 maupun r₀ = 2,5 mematuhi perilaku asimtotik yang disimpulkan (Hirsch et al., 2013).</p>
  <h4>Batas Cakupan</h4><p>Latihan dibatasi pada sistem polinomial dan kutub planar yang dapat diselesaikan secara analitik tanpa simulasi komputer.</p>
  <h4>Keterkaitan</h4><p>Menguji penguasaan langsung materi Bab 1–3, Bab 9–10, dan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Langsung melompat ke kesimpulan stabilitas tanpa memeriksa apakah θ′ bisa bernilai nol di suatu sudut pada r = r*.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Latihan daerah terperangkap</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih keterampilan membangun daerah terperangkap dari batas lingkaran, persegi empat, hingga gabungan garis miring untuk membuktikan keberadaan siklus batas.</p>

  <details>
  <summary><h3>A. Soal batas lingkaran</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Subbab ini membekali pembaca untuk membuktikan aspek soal batas lingkaran pada topik latihan konstruksi daerah terperangkap berbagai bentuk dengan perhitungan analitik yang terukur.</p>
  <h4>Poin bahasan</h4><p>Pokok pengujian ditekankan pada soal batas lingkaran dalam kerangka latihan konstruksi daerah terperangkap berbagai bentuk (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas sah adalah kurva tertutup sederhana yang memenuhi syarat ketaksamaan aliran masuk di seluruh titik batas tanpa terkecuali, termasuk pada titik sudut perpotongan dua segmen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk batas lingkaran gunakan evaluasi minimum/maksimum fungsi trigonometri (−1 ≤ sin θ, cos θ ≤ 1). Untuk batas segi empat substitusi langsung nilai tepi x = ±a dan y = ±b ke komponen kecepatan masing-masing.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal batas lingkaran: untuk r′ = r(1 − r² + 0,5 sin θ), θ′ = 1, buktikan anulus {0,5 ≤ r ≤ 1,5} adalah daerah terperangkap karena pada r = 0,5 berlaku r′ ≥ 0,5(0,25) = +0,125 dan pada r = 1,5 berlaku r′ ≤ 1,5(−0,75) = −1,125 (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Latihan menggunakan geometri dasar lingkaran dan segi empat; daerah batas lengkung taksimetris lanjut dibahas pada studi kasus Bab 16.</p>
  <h4>Keterkaitan</h4><p>Memperdalam prosedur konstruksi Bab 5–6 dan tabel kerja Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengecek sisi bawah y = −b dengan vektor normal dalam (0, +1) sehingga salah menyimpulkan tanda y′ negatif sebagai aliran masuk.</p>
  </details>

  <details>
  <summary><h3>B. Soal batas segi empat</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Fokus capaian subbab ini adalah menguasai aspek soal batas segi empat pada topik latihan konstruksi daerah terperangkap berbagai bentuk melalui contoh dan uji tanda yang sahih.</p>
  <h4>Poin bahasan</h4><p>Uraian mendalam mencakup soal batas segi empat dalam kerangka latihan konstruksi daerah terperangkap berbagai bentuk (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas sah adalah kurva tertutup sederhana yang memenuhi syarat ketaksamaan aliran masuk di seluruh titik batas tanpa terkecuali, termasuk pada titik sudut perpotongan dua segmen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk batas lingkaran gunakan evaluasi minimum/maksimum fungsi trigonometri (−1 ≤ sin θ, cos θ ≤ 1). Untuk batas segi empat substitusi langsung nilai tepi x = ±a dan y = ±b ke komponen kecepatan masing-masing.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal batas segi empat: pada sistem dengan x′ = −x + y, y′ = −x − y, verifikasi tanda x′ pada x = ±2 dan tanda y′ pada y = ±2 untuk memeriksa kelayakan persegi [−2, 2]² sebagai daerah invarian positif (Perko, 2001).</p>
  <h4>Batas Cakupan</h4><p>Latihan menggunakan geometri dasar lingkaran dan segi empat; daerah batas lengkung taksimetris lanjut dibahas pada studi kasus Bab 16.</p>
  <h4>Keterkaitan</h4><p>Memperdalam prosedur konstruksi Bab 5–6 dan tabel kerja Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengecek sisi bawah y = −b dengan vektor normal dalam (0, +1) sehingga salah menyimpulkan tanda y′ negatif sebagai aliran masuk.</p>
  </details>

  <details>
  <summary><h3>C. Soal campuran</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melalui subbab ini, pembaca dapat memverifikasi aspek soal campuran pada topik latihan konstruksi daerah terperangkap berbagai bentuk secara tepat dan sistematis.</p>
  <h4>Poin bahasan</h4><p>Pembahasan menitikberatkan pada soal campuran dalam kerangka latihan konstruksi daerah terperangkap berbagai bentuk (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas sah adalah kurva tertutup sederhana yang memenuhi syarat ketaksamaan aliran masuk di seluruh titik batas tanpa terkecuali, termasuk pada titik sudut perpotongan dua segmen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk batas lingkaran gunakan evaluasi minimum/maksimum fungsi trigonometri (−1 ≤ sin θ, cos θ ≤ 1). Untuk batas segi empat substitusi langsung nilai tepi x = ±a dan y = ±b ke komponen kecepatan masing-masing.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal campuran: untuk r′ = r(9 − r²)(r² − 1), θ′ = 1, bentuk dua anulus uji dan tunjukkan hanya anulus luar {2 ≤ r ≤ 4} yang menangkap lintasan ke dalam sedangkan {0,5 ≤ r ≤ 2} menolaknya di batas dalam (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Latihan menggunakan geometri dasar lingkaran dan segi empat; daerah batas lengkung taksimetris lanjut dibahas pada studi kasus Bab 16.</p>
  <h4>Keterkaitan</h4><p>Memperdalam prosedur konstruksi Bab 5–6 dan tabel kerja Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengecek sisi bawah y = −b dengan vektor normal dalam (0, +1) sehingga salah menyimpulkan tanda y′ negatif sebagai aliran masuk.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target kompetensi subbab ini ialah menafsirkan aspek pembahasan pada topik latihan konstruksi daerah terperangkap berbagai bentuk dengan perhitungan analitik yang terukur.</p>
  <h4>Poin bahasan</h4><p>Rangkaian argumen disusun di sekitar pembahasan dalam kerangka latihan konstruksi daerah terperangkap berbagai bentuk (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas sah adalah kurva tertutup sederhana yang memenuhi syarat ketaksamaan aliran masuk di seluruh titik batas tanpa terkecuali, termasuk pada titik sudut perpotongan dua segmen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk batas lingkaran gunakan evaluasi minimum/maksimum fungsi trigonometri (−1 ≤ sin θ, cos θ ≤ 1). Untuk batas segi empat substitusi langsung nilai tepi x = ±a dan y = ±b ke komponen kecepatan masing-masing.</p>
  <h4>Contoh &amp; latihan</h4><p>Pembahasan menguraikan bagaimana memilih konstanta batas luar sekecil mungkin agar tetap menjaga tanda negatif seragam pada seluruh sudut atau segmen lurus (Hirsch et al., 2013).</p>
  <h4>Batas Cakupan</h4><p>Latihan menggunakan geometri dasar lingkaran dan segi empat; daerah batas lengkung taksimetris lanjut dibahas pada studi kasus Bab 16.</p>
  <h4>Keterkaitan</h4><p>Memperdalam prosedur konstruksi Bab 5–6 dan tabel kerja Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengecek sisi bawah y = −b dengan vektor normal dalam (0, +1) sehingga salah menyimpulkan tanda y′ negatif sebagai aliran masuk.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mengkaji subbab ini, pembaca mampu menguraikan aspek mencatat hasil pada topik latihan konstruksi daerah terperangkap berbagai bentuk melalui contoh dan uji tanda yang sahih.</p>
  <h4>Poin bahasan</h4><p>Inti penalaran diarahkan kepada mencatat hasil dalam kerangka latihan konstruksi daerah terperangkap berbagai bentuk (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas sah adalah kurva tertutup sederhana yang memenuhi syarat ketaksamaan aliran masuk di seluruh titik batas tanpa terkecuali, termasuk pada titik sudut perpotongan dua segmen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk batas lingkaran gunakan evaluasi minimum/maksimum fungsi trigonometri (−1 ≤ sin θ, cos θ ≤ 1). Untuk batas segi empat substitusi langsung nilai tepi x = ±a dan y = ±b ke komponen kecepatan masing-masing.</p>
  <h4>Contoh &amp; latihan</h4><p>Catat hasil akhir setiap soal dalam format standar Bab 12 sehingga mudah diaudit ulang terhadap seluruh syarat teorema (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Latihan menggunakan geometri dasar lingkaran dan segi empat; daerah batas lengkung taksimetris lanjut dibahas pada studi kasus Bab 16.</p>
  <h4>Keterkaitan</h4><p>Memperdalam prosedur konstruksi Bab 5–6 dan tabel kerja Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengecek sisi bawah y = −b dengan vektor normal dalam (0, +1) sehingga salah menyimpulkan tanda y′ negatif sebagai aliran masuk.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Soal cerita osilasi berkelanjutan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan fenomena osilasi berkelanjutan nyata—seperti glikolisis sel, rangkaian listrik nonlinear, dan osilator kimia—menjadi model planar dan menguji keberadaan siklus batasnya.</p>

  <details>
  <summary><h3>A. Membaca model</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Fokus capaian subbab ini adalah menguasai aspek membaca model pada topik pemodelan osilasi berkelanjutan dengan siklus batas tanpa melanggar hipotesis domain.</p>
  <h4>Poin bahasan</h4><p>Pembahasan menitikberatkan pada membaca model dalam kerangka pemodelan osilasi berkelanjutan dengan siklus batas (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Osilasi berkelanjutan mandiri (self-sustained oscillation) adalah gerakan periodik dengan amplitudo tertentu yang muncul tanpa gaya dorong periodik dari luar, direpresentasikan secara matematis oleh siklus batas stabil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahapan pemodelan: (1) pastikan variabel keadaan nonnegatif secara fisik, (2) cari titik seimbang dan uji stabilitas linearnya, (3) susun daerah terperangkap di domain fisik yang sah, (4) terapkan Poincaré–Bendixson untuk memastikan keberadaan osilasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Membaca model glikolisis Sel&#x27;kov: x′ = −x + ay + x²y, y′ = b − ay − x²y dengan a = 0,08 dan b = 0,6 merepresentasikan konsentrasi ADP (x) dan F6P (y) takberdimensi (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Membahas pembuktian keberadaan siklus batas pada model planar; pendekatan rata-rata dan osilasi relaksasi tajam Van der Pol menjadi milik Buku 27.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan seluruh teori Bab 4–12 dengan aplikasi nyata dan mendasari kajian kasus interaksi pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menerima daerah terperangkap yang melintasi wilayah konsentrasi negatif x atau y sehingga solusi kehilangan makna fisik.</p>
  </details>

  <details>
  <summary><h3>B. Menganalisis</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melalui subbab ini, pembaca dapat memverifikasi aspek menganalisis pada topik pemodelan osilasi berkelanjutan dengan siklus batas dalam konteks sistem otonom planar.</p>
  <h4>Poin bahasan</h4><p>Rangkaian argumen disusun di sekitar menganalisis dalam kerangka pemodelan osilasi berkelanjutan dengan siklus batas (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Osilasi berkelanjutan mandiri (self-sustained oscillation) adalah gerakan periodik dengan amplitudo tertentu yang muncul tanpa gaya dorong periodik dari luar, direpresentasikan secara matematis oleh siklus batas stabil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahapan pemodelan: (1) pastikan variabel keadaan nonnegatif secara fisik, (2) cari titik seimbang dan uji stabilitas linearnya, (3) susun daerah terperangkap di domain fisik yang sah, (4) terapkan Poincaré–Bendixson untuk memastikan keberadaan osilasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Menganalisis titik seimbang Sel&#x27;kov: diperoleh x* = 0.600, y* ≈ 1.3636, jejak Jacobian tr ≈ 0.1964 (positif) dan det ≈ 0.4400 (positif), sehingga titik seimbang bersifat sumber tak stabil (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Membahas pembuktian keberadaan siklus batas pada model planar; pendekatan rata-rata dan osilasi relaksasi tajam Van der Pol menjadi milik Buku 27.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan seluruh teori Bab 4–12 dengan aplikasi nyata dan mendasari kajian kasus interaksi pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menerima daerah terperangkap yang melintasi wilayah konsentrasi negatif x atau y sehingga solusi kehilangan makna fisik.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target kompetensi subbab ini ialah menafsirkan aspek menyimpulkan pada topik pemodelan osilasi berkelanjutan dengan siklus batas beserta batas berlakunya.</p>
  <h4>Poin bahasan</h4><p>Inti penalaran diarahkan kepada menyimpulkan dalam kerangka pemodelan osilasi berkelanjutan dengan siklus batas (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Osilasi berkelanjutan mandiri (self-sustained oscillation) adalah gerakan periodik dengan amplitudo tertentu yang muncul tanpa gaya dorong periodik dari luar, direpresentasikan secara matematis oleh siklus batas stabil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahapan pemodelan: (1) pastikan variabel keadaan nonnegatif secara fisik, (2) cari titik seimbang dan uji stabilitas linearnya, (3) susun daerah terperangkap di domain fisik yang sah, (4) terapkan Poincaré–Bendixson untuk memastikan keberadaan osilasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Menyimpulkan: karena daerah trapesium kompak berlubang di sekitar (x*, y*) invarian positif dan bebas titik seimbang, Teorema Poincaré–Bendixson menjamin adanya osilasi glikolitik periodik yang stabil (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Membahas pembuktian keberadaan siklus batas pada model planar; pendekatan rata-rata dan osilasi relaksasi tajam Van der Pol menjadi milik Buku 27.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan seluruh teori Bab 4–12 dengan aplikasi nyata dan mendasari kajian kasus interaksi pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menerima daerah terperangkap yang melintasi wilayah konsentrasi negatif x atau y sehingga solusi kehilangan makna fisik.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mengkaji subbab ini, pembaca mampu menguraikan aspek memeriksa pada topik pemodelan osilasi berkelanjutan dengan siklus batas tanpa melanggar hipotesis domain.</p>
  <h4>Poin bahasan</h4><p>Alur analisis bertumpu pada memeriksa dalam kerangka pemodelan osilasi berkelanjutan dengan siklus batas (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Osilasi berkelanjutan mandiri (self-sustained oscillation) adalah gerakan periodik dengan amplitudo tertentu yang muncul tanpa gaya dorong periodik dari luar, direpresentasikan secara matematis oleh siklus batas stabil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahapan pemodelan: (1) pastikan variabel keadaan nonnegatif secara fisik, (2) cari titik seimbang dan uji stabilitas linearnya, (3) susun daerah terperangkap di domain fisik yang sah, (4) terapkan Poincaré–Bendixson untuk memastikan keberadaan osilasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Memeriksa kewajaran biologis: seluruh batas trapesium berada di kuadran pertama x taknegatif dan y taknegatif sehingga konsentrasi kimia tidak pernah bernilai negatif (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Membahas pembuktian keberadaan siklus batas pada model planar; pendekatan rata-rata dan osilasi relaksasi tajam Van der Pol menjadi milik Buku 27.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan seluruh teori Bab 4–12 dengan aplikasi nyata dan mendasari kajian kasus interaksi pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menerima daerah terperangkap yang melintasi wilayah konsentrasi negatif x atau y sehingga solusi kehilangan makna fisik.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menandai daerah</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca diharapkan sanggup menerapkan aspek latihan menandai daerah pada topik pemodelan osilasi berkelanjutan dengan siklus batas dalam konteks sistem otonom planar.</p>
  <h4>Poin bahasan</h4><p>Pokok pengujian ditekankan pada latihan menandai daerah dalam kerangka pemodelan osilasi berkelanjutan dengan siklus batas (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Osilasi berkelanjutan mandiri (self-sustained oscillation) adalah gerakan periodik dengan amplitudo tertentu yang muncul tanpa gaya dorong periodik dari luar, direpresentasikan secara matematis oleh siklus batas stabil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahapan pemodelan: (1) pastikan variabel keadaan nonnegatif secara fisik, (2) cari titik seimbang dan uji stabilitas linearnya, (3) susun daerah terperangkap di domain fisik yang sah, (4) terapkan Poincaré–Bendixson untuk memastikan keberadaan osilasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Latihan menandai daerah: pada kuadran pertama, tunjukkan sisi sumbu x = 0 memiliki x′ = a y ≥ 0 (masuk) dan sisi sumbu y = 0 memiliki y′ = b positif (masuk) (Perko, 2001).</p>
  <h4>Batas Cakupan</h4><p>Membahas pembuktian keberadaan siklus batas pada model planar; pendekatan rata-rata dan osilasi relaksasi tajam Van der Pol menjadi milik Buku 27.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan seluruh teori Bab 4–12 dengan aplikasi nyata dan mendasari kajian kasus interaksi pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menerima daerah terperangkap yang melintasi wilayah konsentrasi negatif x atau y sehingga solusi kehilangan makna fisik.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa lintasan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Subbab ini membekali pembaca untuk membuktikan aspek memeriksa lintasan pada topik pemodelan osilasi berkelanjutan dengan siklus batas beserta batas berlakunya.</p>
  <h4>Poin bahasan</h4><p>Uraian mendalam mencakup memeriksa lintasan dalam kerangka pemodelan osilasi berkelanjutan dengan siklus batas (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Osilasi berkelanjutan mandiri (self-sustained oscillation) adalah gerakan periodik dengan amplitudo tertentu yang muncul tanpa gaya dorong periodik dari luar, direpresentasikan secara matematis oleh siklus batas stabil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahapan pemodelan: (1) pastikan variabel keadaan nonnegatif secara fisik, (2) cari titik seimbang dan uji stabilitas linearnya, (3) susun daerah terperangkap di domain fisik yang sah, (4) terapkan Poincaré–Bendixson untuk memastikan keberadaan osilasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Memeriksa lintasan osilator Van der Pol x″ + μ(x² − 1)x′ + x = 0: untuk μ kecil positif, lintasan berputar mengelilingi asal yang tak stabil menuju siklus batas unik mendekati lingkaran berjari-jari 2 (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Membahas pembuktian keberadaan siklus batas pada model planar; pendekatan rata-rata dan osilasi relaksasi tajam Van der Pol menjadi milik Buku 27.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan seluruh teori Bab 4–12 dengan aplikasi nyata dan mendasari kajian kasus interaksi pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menerima daerah terperangkap yang melintasi wilayah konsentrasi negatif x atau y sehingga solusi kehilangan makna fisik.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Menaksir amplitudo siklus</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas teknik analitik sederhana untuk menaksir amplitudo siklus batas dari batas anulus daerah terperangkap dan keseimbangan energi per satu periode.</p>

  <details>
  <summary><h3>A. Contoh pembanding</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melalui subbab ini, pembaca dapat memverifikasi aspek contoh pembanding pada topik penaksiran amplitudo siklus batas secara analitik melalui contoh dan uji tanda yang sahih.</p>
  <h4>Poin bahasan</h4><p>Inti penalaran diarahkan kepada contoh pembanding dalam kerangka penaksiran amplitudo siklus batas secara analitik (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Amplitudo siklus batas adalah simpangan radial maksimum A = max_t |x(t)| sepanjang satu periode orbit tertutup. Taksiran pita memberikan batas bawah A_min dan batas atas A_max yang menjamin A_min ≤ A ≤ A_max.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk gangguan kecil μ g(x, x′), gunakan syarat keseimbangan energi ∮ g(x, x′) dx = 0 sepanjang lingkaran energi x = r cos t, y = −r sin t guna memperoleh persamaan aljabar bagi r.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh pembanding pada osilator Van der Pol x″ + μ(x² − 1)x′ + x = 0 untuk μ kecil positif: pendekatan harmonik x(t) = r cos t menuntut kerja bersih redaman nol sepanjang satu siklus, yaitu ∫₀^{2π} (r² cos² t − 1) r² sin² t dt = 0, sehingga menghasilkan r ≈ 2.0 (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Taksiran energi berlaku untuk kelemahan taklinear μ jauh lebih kecil dari 1; metode skala ganda dan rata-rata lengkap dibahas di Buku 27.</p>
  <h4>Keterkaitan</h4><p>Memperluas hasil lokalisasi Bab 11 dan menyediakan angka pembanding cepat bagi kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan taksiran lingkaran r ≈ 2 untuk osilator Van der Pol ketika μ sangat besar, padahal bentuk siklus telah berubah tajam menjadi gelombang relaksasi.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa kewajaran</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target kompetensi subbab ini ialah menafsirkan aspek memeriksa kewajaran pada topik penaksiran amplitudo siklus batas secara analitik secara tepat dan sistematis.</p>
  <h4>Poin bahasan</h4><p>Alur analisis bertumpu pada memeriksa kewajaran dalam kerangka penaksiran amplitudo siklus batas secara analitik (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Amplitudo siklus batas adalah simpangan radial maksimum A = max_t |x(t)| sepanjang satu periode orbit tertutup. Taksiran pita memberikan batas bawah A_min dan batas atas A_max yang menjamin A_min ≤ A ≤ A_max.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk gangguan kecil μ g(x, x′), gunakan syarat keseimbangan energi ∮ g(x, x′) dx = 0 sepanjang lingkaran energi x = r cos t, y = −r sin t guna memperoleh persamaan aljabar bagi r.</p>
  <h4>Contoh &amp; latihan</h4><p>Memeriksa kewajaran batas: untuk r′ = r(1 − r² + 0,2 cos θ), θ′ = 1, amplitudo pasti berada di antara √0,8 ≈ 0,894 dan √1,2 ≈ 1,095; nilai tebakan di luar selang ini pasti keliru (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Taksiran energi berlaku untuk kelemahan taklinear μ jauh lebih kecil dari 1; metode skala ganda dan rata-rata lengkap dibahas di Buku 27.</p>
  <h4>Keterkaitan</h4><p>Memperluas hasil lokalisasi Bab 11 dan menyediakan angka pembanding cepat bagi kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan taksiran lingkaran r ≈ 2 untuk osilator Van der Pol ketika μ sangat besar, padahal bentuk siklus telah berubah tajam menjadi gelombang relaksasi.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mengkaji subbab ini, pembaca mampu menguraikan aspek menyimpulkan pada topik penaksiran amplitudo siklus batas secara analitik dengan perhitungan analitik yang terukur.</p>
  <h4>Poin bahasan</h4><p>Pokok pengujian ditekankan pada menyimpulkan dalam kerangka penaksiran amplitudo siklus batas secara analitik (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Amplitudo siklus batas adalah simpangan radial maksimum A = max_t |x(t)| sepanjang satu periode orbit tertutup. Taksiran pita memberikan batas bawah A_min dan batas atas A_max yang menjamin A_min ≤ A ≤ A_max.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk gangguan kecil μ g(x, x′), gunakan syarat keseimbangan energi ∮ g(x, x′) dx = 0 sepanjang lingkaran energi x = r cos t, y = −r sin t guna memperoleh persamaan aljabar bagi r.</p>
  <h4>Contoh &amp; latihan</h4><p>Menyimpulkan rentang osilasi: ketiadaan fluktuasi besar pada suku gangguan menjamin bahwa batas bawah dan atas anulus mengapit amplitudo sejati cukup ketat (Perko, 2001).</p>
  <h4>Batas Cakupan</h4><p>Taksiran energi berlaku untuk kelemahan taklinear μ jauh lebih kecil dari 1; metode skala ganda dan rata-rata lengkap dibahas di Buku 27.</p>
  <h4>Keterkaitan</h4><p>Memperluas hasil lokalisasi Bab 11 dan menyediakan angka pembanding cepat bagi kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan taksiran lingkaran r ≈ 2 untuk osilator Van der Pol ketika μ sangat besar, padahal bentuk siklus telah berubah tajam menjadi gelombang relaksasi.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca diharapkan sanggup menerapkan aspek mencatat hasil pada topik penaksiran amplitudo siklus batas secara analitik melalui contoh dan uji tanda yang sahih.</p>
  <h4>Poin bahasan</h4><p>Uraian mendalam mencakup mencatat hasil dalam kerangka penaksiran amplitudo siklus batas secara analitik (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Amplitudo siklus batas adalah simpangan radial maksimum A = max_t |x(t)| sepanjang satu periode orbit tertutup. Taksiran pita memberikan batas bawah A_min dan batas atas A_max yang menjamin A_min ≤ A ≤ A_max.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk gangguan kecil μ g(x, x′), gunakan syarat keseimbangan energi ∮ g(x, x′) dx = 0 sepanjang lingkaran energi x = r cos t, y = −r sin t guna memperoleh persamaan aljabar bagi r.</p>
  <h4>Contoh &amp; latihan</h4><p>Catat hasil taksiran dalam format [A_min, A_max] beserta asumsi kecilnya parameter taklinear μ atau konstanta gangguan (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Taksiran energi berlaku untuk kelemahan taklinear μ jauh lebih kecil dari 1; metode skala ganda dan rata-rata lengkap dibahas di Buku 27.</p>
  <h4>Keterkaitan</h4><p>Memperluas hasil lokalisasi Bab 11 dan menyediakan angka pembanding cepat bagi kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan taksiran lingkaran r ≈ 2 untuk osilator Van der Pol ketika μ sangat besar, padahal bentuk siklus telah berubah tajam menjadi gelombang relaksasi.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa lintasan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Subbab ini membekali pembaca untuk membuktikan aspek memeriksa lintasan pada topik penaksiran amplitudo siklus batas secara analitik secara tepat dan sistematis.</p>
  <h4>Poin bahasan</h4><p>Pembahasan menitikberatkan pada memeriksa lintasan dalam kerangka penaksiran amplitudo siklus batas secara analitik (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Amplitudo siklus batas adalah simpangan radial maksimum A = max_t |x(t)| sepanjang satu periode orbit tertutup. Taksiran pita memberikan batas bawah A_min dan batas atas A_max yang menjamin A_min ≤ A ≤ A_max.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk gangguan kecil μ g(x, x′), gunakan syarat keseimbangan energi ∮ g(x, x′) dx = 0 sepanjang lingkaran energi x = r cos t, y = −r sin t guna memperoleh persamaan aljabar bagi r.</p>
  <h4>Contoh &amp; latihan</h4><p>Periksa konsistensi lintasan: pada sistem r′ = r(4 − r² − 0,5 sin² θ), θ′ = 1, nilai r² terperangkap di [3,5; 4,5] sehingga amplitudo siklus berada pada interval [1,871; 2,121] (Hirsch et al., 2013).</p>
  <h4>Batas Cakupan</h4><p>Taksiran energi berlaku untuk kelemahan taklinear μ jauh lebih kecil dari 1; metode skala ganda dan rata-rata lengkap dibahas di Buku 27.</p>
  <h4>Keterkaitan</h4><p>Memperluas hasil lokalisasi Bab 11 dan menyediakan angka pembanding cepat bagi kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan taksiran lingkaran r ≈ 2 untuk osilator Van der Pol ketika μ sangat besar, padahal bentuk siklus telah berubah tajam menjadi gelombang relaksasi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus siklus pada model interaksi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menutup buku dengan kajian kasus terpadu mengenai keberadaan dan stabilitas siklus batas pada model interaksi populasi mangsa-pemangsa dengan respons fungsional jenuh.</p>

  <details>
  <summary><h3>A. Membaca data</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target kompetensi subbab ini ialah menafsirkan aspek membaca data pada topik kajian kasus siklus batas pada model interaksi populasi dalam konteks sistem otonom planar.</p>
  <h4>Poin bahasan</h4><p>Pokok pengujian ditekankan pada membaca data dalam kerangka kajian kasus siklus batas pada model interaksi populasi (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Model interaksi planar disebut memiliki paradoks pengayaan apabila peningkatan kapasitas dukung sumber daya K justru mendestabilkan titik seimbang koeksistensi dan memicu osilasi siklus batas beramplitudo besar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur audit terpadu: (1) uji domain biologis N, P taknegatif, (2) cari semua titik seimbang dan indeksnya, (3) terapkan Kriteria Dulac untuk menguji ketiadaan siklus pada parameter kecil, (4) bangun daerah terperangkap dan terapkan Poincaré–Bendixson ketika titik internal tak stabil.</p>
  <h4>Contoh &amp; latihan</h4><p>Membaca data model mangsa-pemangsa bertumbuh logistik (tipe Rosenzweig–MacArthur): berbeda dari Lotka–Volterra murni yang menghasilkan pusat netral, kapasitas dukung K dan kejenuhan pemangsa memungkinkan munculnya siklus batas stabil (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Membatasi pembahasan pada model dua spesies otonom; interaksi tiga spesies dengan perilaku kacau dibahas pada Buku 26 dan tafsir ekologi lanjut pada Matematika Terapan Buku 10.</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh materi Bab 1–17 serta menjadi jembatan menuju bifurkasi Hopf (Buku 25) dan osilator relaksasi (Buku 27).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa setiap osilasi populasi pasti stabil terhadap gangguan lingkungan tanpa membedakan orbit netral Lotka–Volterra dari siklus batas stabil.</p>
  </details>

  <details>
  <summary><h3>B. Menganalisis</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mengkaji subbab ini, pembaca mampu menguraikan aspek menganalisis pada topik kajian kasus siklus batas pada model interaksi populasi beserta batas berlakunya.</p>
  <h4>Poin bahasan</h4><p>Uraian mendalam mencakup menganalisis dalam kerangka kajian kasus siklus batas pada model interaksi populasi (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Model interaksi planar disebut memiliki paradoks pengayaan apabila peningkatan kapasitas dukung sumber daya K justru mendestabilkan titik seimbang koeksistensi dan memicu osilasi siklus batas beramplitudo besar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur audit terpadu: (1) uji domain biologis N, P taknegatif, (2) cari semua titik seimbang dan indeksnya, (3) terapkan Kriteria Dulac untuk menguji ketiadaan siklus pada parameter kecil, (4) bangun daerah terperangkap dan terapkan Poincaré–Bendixson ketika titik internal tak stabil.</p>
  <h4>Contoh &amp; latihan</h4><p>Menganalisis titik seimbang koeksistensi (N*, P*): uji tanda jejak Jacobian tr(J) saat kapasitas dukung K meningkat; ketika tr(J) berubah dari negatif menjadi positif sedangkan det(J) tetap positif, titik seimbang beralih dari spiral stabil menjadi sumber tak stabil (Perko, 2001).</p>
  <h4>Batas Cakupan</h4><p>Membatasi pembahasan pada model dua spesies otonom; interaksi tiga spesies dengan perilaku kacau dibahas pada Buku 26 dan tafsir ekologi lanjut pada Matematika Terapan Buku 10.</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh materi Bab 1–17 serta menjadi jembatan menuju bifurkasi Hopf (Buku 25) dan osilator relaksasi (Buku 27).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa setiap osilasi populasi pasti stabil terhadap gangguan lingkungan tanpa membedakan orbit netral Lotka–Volterra dari siklus batas stabil.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca diharapkan sanggup menerapkan aspek menyimpulkan pada topik kajian kasus siklus batas pada model interaksi populasi tanpa melanggar hipotesis domain.</p>
  <h4>Poin bahasan</h4><p>Pembahasan menitikberatkan pada menyimpulkan dalam kerangka kajian kasus siklus batas pada model interaksi populasi (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Model interaksi planar disebut memiliki paradoks pengayaan apabila peningkatan kapasitas dukung sumber daya K justru mendestabilkan titik seimbang koeksistensi dan memicu osilasi siklus batas beramplitudo besar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur audit terpadu: (1) uji domain biologis N, P taknegatif, (2) cari semua titik seimbang dan indeksnya, (3) terapkan Kriteria Dulac untuk menguji ketiadaan siklus pada parameter kecil, (4) bangun daerah terperangkap dan terapkan Poincaré–Bendixson ketika titik internal tak stabil.</p>
  <h4>Contoh &amp; latihan</h4><p>Menyimpulkan: karena populasi tetap terbatas oleh kapasitas dukung K dan sumbu x = 0 maupun y = 0 bersifat invarian, daerah kompak di kuadran pertama yang mengecualikan (N*, P*) menangkap lintasan sehingga Teorema Poincaré–Bendixson menjamin adanya siklus batas populasi (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Membatasi pembahasan pada model dua spesies otonom; interaksi tiga spesies dengan perilaku kacau dibahas pada Buku 26 dan tafsir ekologi lanjut pada Matematika Terapan Buku 10.</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh materi Bab 1–17 serta menjadi jembatan menuju bifurkasi Hopf (Buku 25) dan osilator relaksasi (Buku 27).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa setiap osilasi populasi pasti stabil terhadap gangguan lingkungan tanpa membedakan orbit netral Lotka–Volterra dari siklus batas stabil.</p>
  </details>

  <details>
  <summary><h3>D. Menyusun laporan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Subbab ini membekali pembaca untuk membuktikan aspek menyusun laporan pada topik kajian kasus siklus batas pada model interaksi populasi dalam konteks sistem otonom planar.</p>
  <h4>Poin bahasan</h4><p>Rangkaian argumen disusun di sekitar menyusun laporan dalam kerangka kajian kasus siklus batas pada model interaksi populasi (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Model interaksi planar disebut memiliki paradoks pengayaan apabila peningkatan kapasitas dukung sumber daya K justru mendestabilkan titik seimbang koeksistensi dan memicu osilasi siklus batas beramplitudo besar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur audit terpadu: (1) uji domain biologis N, P taknegatif, (2) cari semua titik seimbang dan indeksnya, (3) terapkan Kriteria Dulac untuk menguji ketiadaan siklus pada parameter kecil, (4) bangun daerah terperangkap dan terapkan Poincaré–Bendixson ketika titik internal tak stabil.</p>
  <h4>Contoh &amp; latihan</h4><p>Menyusun laporan analisis: sajikan secara berurutan persamaan model, titik seimbang beserta indeksnya, batas daerah terperangkap, uji Bendixson–Dulac saat K kecil, serta taksiran rentang populasi puncak dan lembah (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Membatasi pembahasan pada model dua spesies otonom; interaksi tiga spesies dengan perilaku kacau dibahas pada Buku 26 dan tafsir ekologi lanjut pada Matematika Terapan Buku 10.</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh materi Bab 1–17 serta menjadi jembatan menuju bifurkasi Hopf (Buku 25) dan osilator relaksasi (Buku 27).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa setiap osilasi populasi pasti stabil terhadap gangguan lingkungan tanpa membedakan orbit netral Lotka–Volterra dari siklus batas stabil.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Fokus capaian subbab ini adalah menguasai aspek mencatat hasil pada topik kajian kasus siklus batas pada model interaksi populasi beserta batas berlakunya.</p>
  <h4>Poin bahasan</h4><p>Inti penalaran diarahkan kepada mencatat hasil dalam kerangka kajian kasus siklus batas pada model interaksi populasi (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Model interaksi planar disebut memiliki paradoks pengayaan apabila peningkatan kapasitas dukung sumber daya K justru mendestabilkan titik seimbang koeksistensi dan memicu osilasi siklus batas beramplitudo besar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur audit terpadu: (1) uji domain biologis N, P taknegatif, (2) cari semua titik seimbang dan indeksnya, (3) terapkan Kriteria Dulac untuk menguji ketiadaan siklus pada parameter kecil, (4) bangun daerah terperangkap dan terapkan Poincaré–Bendixson ketika titik internal tak stabil.</p>
  <h4>Contoh &amp; latihan</h4><p>Mencatat hasil penutup: peralihan stabilitas akibat meningkatnya K menjadi pintu masuk langsung menuju teori bifurkasi Hopf pada Buku 25 dan pemodelan ekologi terapan pada cabang Matematika Terapan Buku 10 (Hirsch et al., 2013).</p>
  <h4>Batas Cakupan</h4><p>Membatasi pembahasan pada model dua spesies otonom; interaksi tiga spesies dengan perilaku kacau dibahas pada Buku 26 dan tafsir ekologi lanjut pada Matematika Terapan Buku 10.</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh materi Bab 1–17 serta menjadi jembatan menuju bifurkasi Hopf (Buku 25) dan osilator relaksasi (Buku 27).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa setiap osilasi populasi pasti stabil terhadap gangguan lingkungan tanpa membedakan orbit netral Lotka–Volterra dari siklus batas stabil.</p>
  </details>

</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
<li>Boyce, W. E., DiPrima, R. C., &amp; Meade, D. B. (2017). <em>Elementary Differential Equations and Boundary Value Problems</em> (Edisi ke-11). Hoboken, NJ: John Wiley &amp; Sons.</li>
<li>Hirsch, M. W., Smale, S., &amp; Devaney, R. L. (2013). <em>Differential Equations, Dynamical Systems, and an Introduction to Chaos</em> (Edisi ke-3). San Diego, CA: Academic Press.</li>
<li>Perko, L. (2001). <em>Differential Equations and Dynamical Systems</em> (Edisi ke-3, Texts in Applied Mathematics, Vol. 7). New York: Springer.</li>
<li>Strogatz, S. H. (2018). <em>Nonlinear Dynamics and Chaos: With Applications to Physics, Biology, Chemistry, and Engineering</em> (Edisi ke-2). Boca Raton, FL: CRC Press.</li>
<li>Teschl, G. (2009). <em>Ordinary Differential Equations and Dynamical Systems</em> (Graduate Studies in Mathematics, Vol. 140). Providence, RI: American Mathematical Society. <a href="https://www.mat.univie.ac.at/~gerald/ftp/book-ode/ode.pdf">https://www.mat.univie.ac.at/~gerald/ftp/book-ode/ode.pdf</a></li>
</ul>
