<h1>Integral Garis pada Medan Vektor</h1>

<p><strong>Catatan:</strong> Batas: integral garis medan vektor — notasi F · dr, penilaian melalui parameter, kerja dan sirkulasi, ketergantungan lintasan; medan konservatif dan potensial skalar menjadi isi Buku 25, sedangkan teorema Green, Stokes, dan Gauss beserta integral permukaan menjadi isi Buku 26 sampai Buku 28.</p>

<h2>Daftar Bab Buku 24</h2>

<p><strong>Batas Cakupan:</strong> Buku ini memindahkan pembaca dari integral garis fungsi skalar ke integral garis medan vektor. Rangkaiannya meliputi pengantar notasi F · dr, tafsir kerja, penilaian dengan parameter, kasus medan tetap, lintasan tertutup, medan pegas dan gravitasi, medan hambatan, sirkulasi, orientasi, kontinuitas medan, pemilihan lintasan, perbandingan lintasan, kesalahan umum, latihan terpadu, jembatan ke teorema Green dan potensial, tinjauan, analisis dimensi, latihan lintas topik, aplikasi gaya dan aliran, serta studi kasus lintasan majemuk.</p>

<details>
<summary><h2>Bab 1: Pengantar Integral Garis Medan Vektor dan Bedanya dengan Skalar</h2></summary>

<p><strong>Batas bab:</strong> Tanpa penilaian integral medan vektor; penilaiannya dibahas pada Bab 3.</p>

<p><strong>Catatan:</strong> Bab ini membedakan integral garis medan vektor dari integral skalar pada Buku 21 beserta notasi F · dr.</p>

  <details>
  <summary><h3>A. Beda integral skalar dan integral medan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan kedua integral, lalu menjelaskan peran arah pada masing-masing.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Unsur ds pada integral skalar</li>
    <li>Unsur F · dr pada integral medan</li>
    <li>Contoh satu medan dan satu fungsi skalar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integral skalar mengalikan nilai fungsi dengan panjang potongan busur, sedangkan integral medan mengalikan komponen medan dengan perpindahan berarah. Akibatnya hanya integral medan yang berubah tanda saat arah tempuh dibalik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan bentuk skalar ∫_C f ds = ∫_a^b f(r(t)) ‖r′(t)‖ dt dengan bentuk medan vektor ∫_C F · dr = ∫_a^b F(r(t)) · r′(t) dt. Langkahnya: (1) identifikasi apakah integran berupa skalar f atau vektor F, (2) pilih elemen panjang ds = ‖r′(t)‖ dt atau elemen perpindahan dr = r′(t) dt, lalu (3) periksa apakah pembalikan orientasi mengubah tanda hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ambil C ruas garis dari (0, 0) ke (2, 0) dengan r(t) = ⟨2t, 0⟩, r′(t) = ⟨2, 0⟩, ‖r′(t)‖ = 2, 0 ≤ t ≤ 1. Untuk F = ⟨0, 5⟩, ∫_C F · dr = ∫_0^1 ⟨0, 5⟩ · ⟨2, 0⟩ dt = 0; untuk f = 5, ∫_C f ds = ∫_0^1 5(2) dt = 10. Jika arah C dibalik ke (2, 0) → (0, 0), integral skalar tetap 10 sedangkan integral medan F = ⟨3, 0⟩ berubah dari 6 menjadi −6. Latihan: hitung ∫_C f ds dan ∫_C G · dr untuk f(x, y) = x + 1 dan G = ⟨x, 4⟩ pada ruas dari (0, 0) ke (3, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengulang rumus integral skalar; rumus itu ada pada Buku 21 Bab 2.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai integral skalar Buku 21 Bab 2 dan medan vektor Buku 22 Bab 5. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.2 integral garis medan; Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.2 integral garis skalar vs vektor.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan tanda negatif pada integral skalar saat arahnya dibalik.</p>

  </details>

  <details>
  <summary><h3>B. Notasi F · dr dan arti dr</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan notasi integral medan, lalu menjelaskan arti setiap lambangnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>dr = ⟨dx, dy, dz⟩</li>
    <li>Hasil kali titik dengan medan</li>
    <li>Contoh penulisan integral garis medan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Simbol dr menyatakan vektor perpindahan kecil sepanjang kurva. Hasil kali titik F · dr memilih komponen medan yang searah perpindahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan elemen perpindahan diferensial dr = ⟨dx, dy⟩ = r′(t) dt = ⟨x′(t), y′(t)⟩ dt, sehingga ∫_C F · dr = ∫_C F · T ds = ∫_a^b F(r(t)) · r′(t) dt dengan T = r′(t)/‖r′(t)‖ adalah vektor singgung satuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk F = ⟨3, −2⟩ dan r(t) = ⟨t, t²⟩ pada 0 ≤ t ≤ 2, diperoleh r′(t) = ⟨1, 2t⟩ sehingga F · dr = (3·1 + (−2)(2t)) dt = (3 − 4t) dt. Integrasinya: ∫_0^2 (3 − 4t) dt = [3t − 2t²]_0^2 = 6 − 8 = −2. Latihan: jabarkan F · dr untuk F = ⟨x, 4⟩ pada r(t) = ⟨t², 3t⟩, 0 ≤ t ≤ 1, lalu hitung nilainya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas notasi diferensial bentuk pada lipatan; bentuk diferensial dipakai hanya sebagai notasi.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan hasil kali titik Buku 22 Bab 2. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.2 notasi F · dr; Marsden dan Tromba, <em>Vector Calculus</em>, ed. 6, W. H. Freeman (2012), §7.2 definisi integral garis vektor.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap dr sebagai panjang skalar, sehingga hasil kali titiknya tidak dapat dijalankan.</p>

  </details>

  <details>
  <summary><h3>C. Integral medan sebagai jumlah lokal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan definisi melalui jumlah, lalu menyusun jumlah Riemann untuk satu kurva.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Potongan kurva dan perpindahan kecil</li>
    <li>Hasil kali titik pada tiap potongan</li>
    <li>Contoh ruas dari (0, 0) ke (2, 0)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integral medan adalah limit jumlah hasil kali titik antara medan dan perpindahan pada setiap potongan kurva. Jumlah itu memperlihatkan bahwa hanya komponen searah perpindahan yang menyumbang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aproksimasi jumlah Riemann berarah sepanjang kurva berbunyi ∫_C F · dr = lim_{n→∞} ∑_{i=1}^n F(r(t_i*)) · Δr_i dengan Δr_i = r(t_i) − r(t_{i−1}) ≈ r′(t_i*) Δt_i.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: partisi ruas r(t) = ⟨t, 0⟩ pada 0 ≤ t ≤ 3 menjadi 3 bagian sama panjang (Δr_i = ⟨1, 0⟩) dengan medan F(x, y) = ⟨2x, 1⟩. Menggunakan titik tengah x_i* = 0,5; 1,5; 2,5: jumlah Riemann = (1)(1) + (3)(1) + (5)(1) = 9, tepat sama dengan nilai eksak ∫_0^3 2t dt = 9. Latihan: ulangi aproksimasi 3 subinterval titik tengah untuk F = ⟨x², y⟩ pada ruas (0, 0) ke (3, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kekonvergenan jumlah secara formal; medan pada contoh selalu kontinu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan jumlah Riemann Buku 10 Bab 1. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.2 konstruksi jumlah Riemann integral garis; Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.2 limit jumlah berarah.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan besar medan tanpa memproyeksikannya pada arah perpindahan.</p>

  </details>

  <details>
  <summary><h3>D. Tafsir tanda hasil integral medan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan tanda hasil, lalu menghubungkannya dengan arah medan terhadap lintasan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil positif bila medan searah</li>
    <li>Hasil negatif bila berlawanan arah</li>
    <li>Contoh medan tetap pada ruas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil positif berarti medan bekerja searah perpindahan, sedangkan hasil negatif berarti berlawanan arah. Hasil nol terjadi ketika medan tegak lurus perpindahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tanda hasil ∫_C F · dr ditentukan oleh tanda hasil kali titik F · T = ‖F‖ cos θ sepanjang C: positif jika komponen tangensial F searah T (0 ≤ θ &lt; π/2), negatif jika berlawanan (π/2 &lt; θ ≤ π), dan nol jika saling meniadakan atau tegak lurus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada ruas dari (0, 0) ke (4, 0) dengan r(t) = ⟨t, 0⟩, r′(t) = ⟨1, 0⟩, medan F_1 = ⟨−3, 4⟩ memberi ∫_0^4 (−3) dt = −12 (berlawanan arah gerak), sedangkan F_2 = ⟨2, −5⟩ memberi ∫_0^4 2 dt = +8 (searah gerak). Latihan: tentukan tanda dan nilai ∫_C F · dr untuk F = ⟨−2, 7⟩ sepanjang ruas dari (0, 3) ke (5, 3).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas tafsir fisis pada konteks tertentu; tafsirannya dibatasi pada arah kerja.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab C Bab 3. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.2 tafsir tanda integral garis; Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.2 komponen tangensial dan arah.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang tanda negatif karena menganggap hasil integral selalu besaran panjang.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: medan tegak lurus lintasan di seluruh titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali medan tegak lurus, lalu menjelaskan hasil integralnya nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil kali titik yang lenyap</li>
    <li>Medan yang tidak melakukan kerja</li>
    <li>Contoh medan sentral ⟨x, y⟩ pada busur lingkaran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan yang tegak lurus lintasan di seluruh titiknya memberi hasil kali titik nol sehingga integralnya nol. Keadaan itu dikenali dari arah medan terhadap arah lintasan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika F(r(t)) · r′(t) = 0 untuk setiap t ∈ [a, b], maka ∫_C F · dr = ∫_a^b 0 dt = 0 meskipun ‖F‖ &gt; 0 di seluruh lintasan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan gaya sentral G(x, y) = ⟨x, y⟩ sepanjang busur lingkaran r(t) = ⟨3 cos t, 3 sin t⟩, 0 ≤ t ≤ π/2, memiliki r′(t) = ⟨−3 sin t, 3 cos t⟩. Hasil kali titik G(r(t)) · r′(t) = (3 cos t)(−3 sin t) + (3 sin t)(3 cos t) = 0, sehingga ∫_C G · dr = 0. Latihan: buktikan ∫_C F · dr = 0 untuk F = ⟨−2x, −2y⟩ pada lingkaran berjari-jari 5.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan yang tegak lurus hanya di sebagian lintasan; bentuk itu diuji pada latihan Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup pengantar. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.2 medan tegak lurus lintasan; Griffiths, <em>Introduction to Electrodynamics</em>, ed. 4, Cambridge University Press (2017), §1.3.1 integral garis medan ortogonal.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan integral nol karena medannya nol, padahal medannya dapat bukan nol tetapi tegak lurus.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Tafsir Kerja: Gaya sepanjang Lintasan</h2></summary>

<p><strong>Batas bab:</strong> Tanpa kerja oleh gaya yang bergantung waktu; gaya selalu bergantung posisi saja.</p>

<p><strong>Catatan:</strong> Bab ini menurunkan kerja sebagai penjumlahan gaya sepanjang lintasan kecil.</p>

  <details>
  <summary><h3>A. Kerja sebagai penjumlahan gaya sepanjang lintasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan rumus kerja, lalu menjelaskan mengapa hanya komponen searah yang bekerja.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kerja kecil dW = F · dr</li>
    <li>Hanya komponen searah lintasan</li>
    <li>Contoh gaya miring pada perpindahan datar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kerja pada potongan kecil lintasan sama dengan hasil kali titik gaya dan perpindahan potongan itu. Komponen gaya yang tegak lurus perpindahan tidak melakukan kerja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kerja oleh gaya F sepanjang kurva berarah C didefinisikan sebagai W = ∫_C F · dr = ∫_a^b F(r(t)) · r′(t) dt, yaitu akumulasi komponen gaya tangensial terhadap perpindahan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gaya tetap F = ⟨6, 2⟩ N memindahkan partikel dari (0, 0) ke (3, 4) m sepanjang ruas lurus r(t) = ⟨3t, 4t⟩, 0 ≤ t ≤ 1. Diperoleh r′(t) = ⟨3, 4⟩ dan W = ∫_0^1 (6·3 + 2·4) dt = 26 joule. Latihan: hitung kerja gaya F = ⟨4, −3⟩ N sepanjang ruas dari (1, 2) ke (5, 0) m.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kerja gaya yang berubah terhadap waktu; gaya yang dipakai hanya bergantung posisi.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai integral medan Bab 1 dan hasil kali titik Buku 22 Bab 2. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.2 kerja oleh medan gaya; Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.2 definisi kerja W = ∫ F · dr.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan besar gaya dengan panjang lintasan meskipun arahnya berbeda.</p>

  </details>

  <details>
  <summary><h3>B. Satuan kerja dan konsistensinya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa satuan kerja, lalu menolak hasil yang satuannya tidak konsisten.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satuan joule dari newton meter</li>
    <li>Konsistensi satuan komponen gaya</li>
    <li>Contoh gaya F = ⟨3x, 2⟩ N pada r(t) = ⟨2t, t⟩ m</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kerja bersatuan newton meter atau joule bila gaya dalam newton dan perpindahan dalam meter. Satuan hasil yang tidak sesuai menandakan kekeliruan pada komponen atau batas integral.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi satuan menggunakan [W] = [F] · [dr] = N · m = J (joule) dalam SI, dengan memastikan setiap komponen F bersatuan newton dan parameterisasi r(t) menghasilkan dr bersatuan meter.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan F(x, y) = ⟨3x, 2⟩ dengan koefisien 3 bersatuan N/m dan 2 bersatuan N sepanjang r(t) = ⟨2t, t⟩ m (t dalam detik, 0 ≤ t ≤ 2 s) memberi r′(t) = ⟨2, 1⟩ m/s dan dr = r′(t) dt = ⟨2, 1⟩ dt m, sehingga W = ∫_0^2 (3(2t)(2) + 2(1)) dt = ∫_0^2 (12t + 2) dt = [6t² + 2t]_0^2 = 28 J. Latihan: periksa satuan dan nilai W untuk F = ⟨5y, 1⟩ N pada r(t) = ⟨t, 3t⟩ m, 0 ≤ t ≤ 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas konversi antarsistem satuan; satuan dibiarkan dalam sistem yang dipakai soal.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan satuan medan Buku 22 Bab 14. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.2 satuan kerja dan gaya; Griffiths, <em>Introduction to Electrodynamics</em>, ed. 4, Cambridge University Press (2017), §1.3.1 analisis dimensi integral garis.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan satuan kerja sebagai newton, sehingga besarannya tidak sesuai.</p>

  </details>

  <details>
  <summary><h3>C. Kerja gaya berubah sepanjang garis lurus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kerja gaya berubah, lalu memeriksanya dengan grafik gaya terhadap posisi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integral satu peubah pada garis lurus</li>
    <li>Luas di bawah grafik gaya</li>
    <li>Contoh gaya F = ⟨x², 3y⟩ pada ruas lurus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada lintasan lurus, kerja gaya berubah menjadi integral satu peubah dan setara dengan luas di bawah grafik gaya terhadap posisi. Pemeriksaan dengan luas itu menangkap kekeliruan batas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk gaya berubah F(x, y) pada ruas lurus r(t) = (1 − t)A + tB (0 ≤ t ≤ 1), substitusikan x(t), y(t) ke F lalu integralkan W = ∫_0^1 F(r(t)) · (B − A) dt.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gaya F(x, y) = ⟨x², 3y⟩ N bekerja sepanjang ruas dari A(0, 1) ke B(2, 5) dengan r(t) = ⟨2t, 1 + 4t⟩, r′(t) = ⟨2, 4⟩, 0 ≤ t ≤ 1. Diperoleh W = ∫_0^1 (4t²·2 + 3(1 + 4t)·4) dt = ∫_0^1 (8t² + 48t + 12) dt = [8t³/3 + 24t² + 12t]_0^1 = 8/3 + 36 = 116/3 ≈ 38,67 J. Latihan: hitung kerja F = ⟨2x + 1, y²⟩ sepanjang ruas dari (0, 0) ke (3, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas lintasan melengkung atau medan tiga dimensi; contoh hanya mengevaluasi komponen tangensial pada ruas lurus.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan integral tentu Buku 10 Bab 3. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.2 kerja gaya berubah pada ruas; Marsden dan Tromba, <em>Vector Calculus</em>, ed. 6, W. H. Freeman (2012), §7.2 evaluasi parametrik kerja.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan gaya di titik ujung dengan panjang lintasan, sehingga kerja gaya berubah salah.</p>

  </details>

  <details>
  <summary><h3>D. Kerja pada lintasan melengkung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kerja pada lintasan melengkung, lalu memakai parameterisasinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameterisasi lintasan</li>
    <li>Hasil kali titik dengan turunan parameter</li>
    <li>Contoh lintasan lingkaran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada lintasan melengkung, kerja dihitung dengan mengganti dr oleh turunan parameternya. Sudut antara gaya dan arah lintasan berubah di setiap titik sehingga hasilnya berbeda dari kasus lurus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada kurva lengkung C: r(t) = ⟨x(t), y(t)⟩, a ≤ t ≤ b, hitung W = ∫_a^b [P(x(t), y(t)) x′(t) + Q(x(t), y(t)) y′(t)] dt.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gaya F(x, y) = ⟨y², 2x⟩ N menggerakkan partikel sepanjang parabola r(t) = ⟨t, t²⟩ untuk 0 ≤ t ≤ 2. Dengan r′(t) = ⟨1, 2t⟩ dan F(r(t)) = ⟨t⁴, 2t⟩, kerja W = ∫_0^2 (t⁴·1 + 2t·2t) dt = ∫_0^2 (t⁴ + 4t²) dt = [t⁵/5 + 4t³/3]_0^2 = 32/5 + 32/3 = 256/15 ≈ 17,07 J. Latihan: hitung kerja F = ⟨x, y²⟩ sepanjang r(t) = ⟨t², t⟩ untuk 0 ≤ t ≤ 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas lintasan yang memotong dirinya sendiri; lintasan pada contoh selalu sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan kurva parametrik Buku 21 Bab 1. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.2 kerja pada lintasan melengkung; Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.2 integral garis pada parabola.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai panjang lintasan lurus sebagai pengganti panjang busur lengkung.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: kerja negatif dan gaya penghambat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan kerja negatif, lalu menjelaskan peran gaya penghambat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gaya berlawanan arah perpindahan</li>
    <li>Kerja negatif sebagai pengurangan energi</li>
    <li>Contoh gaya gesek tetap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kerja negatif muncul ketika gaya berlawanan arah dengan perpindahan, misalnya gaya gesek. Kerja semacam itu mengurangi energi benda, bukan menambah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gaya penghambat yang berlawanan dengan kecepatan memenuhi F · r′(t) &lt; 0, sehingga W = ∫_a^b F(r(t)) · r′(t) dt &lt; 0 dan gaya tersebut menyerap energi dari partikel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨−3, −2y⟩ N pada lintasan naik r(t) = ⟨t, 2t⟩, 0 ≤ t ≤ 2, r′(t) = ⟨1, 2⟩: F(r(t)) · r′(t) = −3(1) + (−4t)(2) = −3 − 8t, sehingga W = ∫_0^2 (−3 − 8t) dt = [−3t − 4t²]_0^2 = −6 − 16 = −22 J. Latihan: hitung kerja F = ⟨−x, −5⟩ pada r(t) = ⟨2t, t⟩ untuk 0 ≤ t ≤ 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas energi kinetik secara rinci; tafsiran energi hanya disebut sebagai akibat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian tafsir kerja. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.2 kerja negatif dan arah gaya; Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.2 interpretasi kerja penghambat.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang tanda negatif karena menganggap kerja selalu menambah energi.</p>

  </details>

  <details>
  <summary><h3>F. Kerja pada dua gaya yang bekerja bersamaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjumlahkan kerja beberapa gaya, lalu menjelaskan mengapa hasilnya dapat dihitung terpisah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penjumlahan gaya sebelum atau sesudah integrasi</li>
    <li>Contoh gaya dorong dan gaya gesek</li>
    <li>Pemeriksaan tanda hasil gabungan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Beberapa gaya yang bekerja bersamaan menghasilkan kerja total yang sama dengan jumlah kerja masing-masing gaya. Penjumlahan itu boleh dilakukan sebelum maupun sesudah integrasi karena integral bersifat linear.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Berdasarkan kelinearan integral garis, kerja resultan oleh dua gaya F_1 dan F_2 adalah W_total = ∫_C (F_1 + F_2) · dr = ∫_C F_1 · dr + ∫_C F_2 · dr.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada lintasan r(t) = ⟨t, t⟩, 0 ≤ t ≤ 2, r′(t) = ⟨1, 1⟩, bekerja gaya dorong F_1(x, y) = ⟨6, 2⟩ dan gaya hambat F_2(x, y) = ⟨−1, −2y⟩ (sepanjang r(t) = ⟨t, t⟩ bernilai ⟨−1, −2t⟩). Kerja masing-masing: W_1 = ∫_0^2 (6 + 2) dt = 16 J dan W_2 = ∫_0^2 (−1 − 2t) dt = [−t − t²]_0^2 = −6 J, sehingga W_total = 16 − 6 = 10 J (sama dengan ∫_0^2 ⟨5, 2 − 2t⟩ · ⟨1, 1⟩ dt = ∫_0^2 (7 − 2t) dt = 10 J). Latihan: hitung kerja gabungan F_1 = ⟨4, y⟩ dan F_2 = ⟨−x, 1⟩ pada r(t) = ⟨t, 2t⟩, 0 ≤ t ≤ 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas gaya yang arahnya berubah terhadap waktu; gaya pada contoh tetap arahnya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan kerja gaya hambat Bab 7. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.2 sifat linear integral garis; Marsden dan Tromba, <em>Vector Calculus</em>, ed. 6, W. H. Freeman (2012), §7.2 superposisi medan gaya.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan besar kedua gaya tanpa memperhatikan tandanya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Notasi F · dr dan Evaluasi dengan Parameter</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pemilihan parameterisasi yang rumit; parameter selalu dipilih dari bentuk baku kurva.</p>

<p><strong>Catatan:</strong> Bab ini menilai integral garis medan dengan mensubstitusikan parameter kurva beserta orientasinya.</p>

  <details>
  <summary><h3>A. Langkah penilaian melalui parameter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan langkah penilaian, lalu menyebutkan urutan kerjanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameterisasi, substitusi, hasil kali titik, integral</li>
    <li>Batas parameter yang naik</li>
    <li>Contoh medan pada ruas lurus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penilaian integral medan berjalan dalam empat langkah tetap: parameterisasi kurva, substitusi medan, hasil kali titik dengan turunan parameter, lalu integrasi. Urutan itu mencegah peubah yang tersisa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan prosedur 4 langkah: (1) tulis r(t) dengan a ≤ t ≤ b, (2) hitung r′(t), (3) bentuk skalar g(t) = F(r(t)) · r′(t), dan (4) evaluasi ∫_a^b g(t) dt.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: evaluasi ∫_C F · dr untuk F(x, y) = ⟨x², y − x⟩ sepanjang kurva kubik r(t) = ⟨t, t³⟩, 0 ≤ t ≤ 1. Langkah: r′(t) = ⟨1, 3t²⟩; F(r(t)) = ⟨t², t³ − t⟩; g(t) = t²(1) + (t³ − t)(3t²) = 3t⁵ − 3t³ + t²; hasilnya ∫_0^1 (3t⁵ − 3t³ + t²) dt = 3/6 − 3/4 + 1/3 = 1/12. Latihan: hitung ∫_C F · dr untuk F = ⟨2x − y, x²⟩ pada r(t) = ⟨t, t²⟩, 0 ≤ t ≤ 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas parameterisasi yang menurun; batas parameter selalu naik sehingga arah diatur oleh pemilihan kurva.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai integral medan Bab 1 dan kurva parametrik Buku 21 Bab 1. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.2 evaluasi parametrik empat langkah; Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.2 teorema evaluasi integral medan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengintegralkan hasil kali titik tanpa menghitung turunan parameter, sehingga unsurnya hilang.</p>

  </details>

  <details>
  <summary><h3>B. Penulisan P dx + Q dy</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai bentuk diferensial, lalu menyetarakannya dengan notasi vektor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk P dx + Q dy</li>
    <li>Kesetaraan dengan F · dr</li>
    <li>Contoh lingkaran satuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk P dx + Q dy setara dengan F · dr untuk medan bidang F = ⟨P, Q⟩. Penilaiannya memakai dx dan dy dari parameterisasi kurva.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk F = ⟨P, Q⟩, gunakan kesetaraan ∫_C F · dr = ∫_C P dx + Q dy = ∫_a^b [P(x(t), y(t)) x′(t) + Q(x(t), y(t)) y′(t)] dt.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hitung ∫_C (2y dx + x² dy) sepanjang setengah elips r(t) = ⟨2 cos t, sin t⟩, 0 ≤ t ≤ π. Diperoleh dx = −2 sin t dt, dy = cos t dt, sehingga integran = 2(sin t)(−2 sin t) + (4 cos² t)(cos t) = −4 sin² t + 4 cos³ t. Integrasi pada [0, π]: ∫_0^π (−4 sin² t) dt + ∫_0^π 4(1 − sin² t) cos t dt = −2π + 0 = −2π. Latihan: evaluasi ∫_C (x dy − y² dx) pada r(t) = ⟨cos t, sin t⟩, 0 ≤ t ≤ π/2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bentuk diferensial orde lebih tinggi; bentuk yang dipakai selalu orde satu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan diferensial Buku 10 Bab 4. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.2 bentuk diferensial P dx + Q dy; Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.2 notasi komponen dx dan dy.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti dx dan dy dengan dt tanpa memperhatikan turunan parameternya.</p>

  </details>

  <details>
  <summary><h3>C. Penilaian pada kurva ruang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai integral medan ruang, lalu memeriksa ketiga komponennya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga komponen hasil kali titik</li>
    <li>Parameterisasi heliks</li>
    <li>Contoh medan ⟨z, x, y⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada kurva ruang, hasil kali titik memuat tiga suku yang masing-masing berasal dari satu komponen. Pemeriksaan pada tiap suku mencegah komponen yang terlewat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada ruang ℝ³ dengan F = ⟨P, Q, R⟩ dan r(t) = ⟨x(t), y(t), z(t)⟩, evaluasi ∫_C F · dr = ∫_a^b [P(r(t)) x′(t) + Q(r(t)) y′(t) + R(r(t)) z′(t)] dt.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hitung ∫_C F · dr untuk F(x, y, z) = ⟨y, z, x⟩ sepanjang heliks r(t) = ⟨cos t, sin t, t⟩, 0 ≤ t ≤ 2π. Dengan r′(t) = ⟨−sin t, cos t, 1⟩ dan F(r(t)) = ⟨sin t, t, cos t⟩, diperoleh g(t) = −sin² t + t cos t + cos t. Integrasi pada [0, 2π]: ∫_0^{2π} (−sin² t) dt = −π, ∫_0^{2π} t cos t dt = [t sin t + cos t]_0^{2π} = 0, dan ∫_0^{2π} cos t dt = 0, sehingga hasilnya −π. Latihan: hitung ∫_C ⟨x, y, xz⟩ · dr pada r(t) = ⟨t, t², t³⟩, 0 ≤ t ≤ 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kurva ruang dengan parameterisasi tidak halus; kurva pada contoh selalu halus.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan kurva ruang Buku 21 Bab 2. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.2 integral garis di ruang ℝ³; Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.2 kurva ruang dan heliks.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung hanya dua komponen sehingga sumbangan komponen ketiga hilang.</p>

  </details>

  <details>
  <summary><h3>D. Orientasi pada penilaian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan orientasi, lalu memakai batas yang sesuai arah tempuh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah tempuh dari batas parameter</li>
    <li>Pembalikan tanda pada arah sebaliknya</li>
    <li>Contoh ruas dua arah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Orientasi kurva ditentukan oleh arah pertambahan parameter. Menempuh kurva dalam arah sebaliknya membalik tanda hasil integral medan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Parameterisasi harus mengikuti arah gerak awal → akhir dengan batas integral t dari a ke b (a &lt; b); jika parameterisasi s(u) membalik arah, tanda integral berbalik: ∫_{−C} F · dr = −∫_C F · dr.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hitung ∫_C ⟨x + 1, 2y⟩ · dr dari A(3, 0) ke B(1, 0) sepanjang sumbu-x. Parameterisasi searah gerak: r(t) = ⟨3 − 2t, 0⟩, 0 ≤ t ≤ 1, r′(t) = ⟨−2, 0⟩, sehingga ∫_0^1 (4 − 2t)(−2) dt = [−8t + 2t²]_0^1 = −6. Jika keliru memakai r(t) = ⟨t, 0⟩ dari 1 ke 3, hasilnya +6 (tanda terbalik). Latihan: hitung ∫_C ⟨y, 3x⟩ · dr dari (0, 4) ke (0, 1) sepanjang sumbu-y.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas orientasi pada kurva tertutup; bentuk itu ada pada Bab 5 dan Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan orientasi kurva Buku 21 Bab 5. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.2 orientasi kurva dan batas parameter; Marsden dan Tromba, <em>Vector Calculus</em>, ed. 6, W. H. Freeman (2012), §7.2 arah tempuh parameterisasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik batas parameter tanpa membalik tanda hasilnya.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: parameterisasi yang tidak satu-satu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali parameterisasi tidak satu-satu, lalu menjelaskan hasil yang berlipat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kurva yang tertempuh dua kali</li>
    <li>Hasil integral yang berlipat</li>
    <li>Contoh ruas bolak-balik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameterisasi yang menempuh kurva dua kali membuat integral terhitung dua kali. Keadaan itu dikenali dari batas parameter yang melebihi satu lintasan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Parameterisasi C harus bijektif (satu-satu) pada selang terbuka (a, b) kecuali di titik ujung kurva tertutup; jika kurva ditempuh k kali, nilai integral menjadi k kali integral satu putaran: ∫_{kC} F · dr = k ∫_C F · dr.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk F = ⟨−y, 2x⟩ pada lingkaran satuan r(t) = ⟨cos t, sin t⟩, satu putaran 0 ≤ t ≤ 2π menghasilkan ∫_0^{2π} (sin² t + 2 cos² t) dt = π + 2π = 3π. Jika memakai batas 0 ≤ t ≤ 4π (dua putaran), nilainya menjadi 6π (bukan integral satu kali keliling). Latihan: tentukan hasil ∫_C ⟨3y, −x⟩ · dr pada r(t) = ⟨2 cos t, 2 sin t⟩ untuk 0 ≤ t ≤ 3π (1,5 putaran).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kurva yang menempuh dirinya sendiri tak berhingga kali; bentuk itu tidak muncul pada contoh.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian penilaian. Sumber: Marsden dan Tromba, <em>Vector Calculus</em>, ed. 6, W. H. Freeman (2012), §7.2 syarat parameterisasi sederhana; Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.2 kurva tertutup sederhana.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan hasil dua arah seolah keduanya positif, sehingga hasilnya berlipat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Kerja oleh Medan Kekuatan Konstan pada Lintasan Lurus</h2></summary>

<p><strong>Batas bab:</strong> Tanpa lintasan lengkung pada medan tetap; bentuk itu dibahas sebagai pembanding pada Bab 12.</p>

<p><strong>Catatan:</strong> Bab ini menyelesaikan kasus paling sederhana yang menjadi pemeriksaan akal sehat hasil hitung.</p>

  <details>
  <summary><h3>A. Rumus kerja medan tetap W = F · (B − A)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai rumus kerja medan tetap, lalu menjelaskannya melalui parameterisasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil hanya bergantung titik ujung</li>
    <li>Rumus W = F · (B − A)</li>
    <li>Contoh F = ⟨2, 3⟩ dari (0, 0) ke (1, 4)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada medan tetap, kerja sepanjang lintasan lurus hanya bergantung pada vektor perpindahan ujung ke ujung. Rumusnya W = F · (B − A) sehingga parameterisasi lurus tidak perlu disusun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika F = c tetap di seluruh ruang, maka ∫_C F · dr = c · ∫_C dr = c · (r(b) − r(a)) = F · (B − A) untuk sembarang lintasan mulus sepotong-sepotong dari A ke B.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gaya tetap F = ⟨7, −4, 2⟩ N memindahkan benda dari A(1, 3, −1) ke B(5, 1, 4) m. Vektor perpindahan Δr = B − A = ⟨4, −2, 5⟩ m, sehingga W = ⟨7, −4, 2⟩ · ⟨4, −2, 5⟩ = 28 + 8 + 10 = 46 J. Latihan: hitung kerja gaya tetap F = ⟨−3, 5, 6⟩ N dari P(2, −1, 0) ke Q(4, 3, −2) m.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan tetap yang bekerja pada lintasan lengkung bertingkat; bentuk itu hanya disebut sebagai pembanding.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai kerja Bab 2 dan hasil kali titik Buku 22 Bab 2. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.2 kerja oleh gaya konstan; Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.2 properti medan vektor konstan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan besar medan dengan panjang lintasan, sehingga sudutnya terlewat.</p>

  </details>

  <details>
  <summary><h3>B. Kerja nol pada perpindahan tegak lurus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan perpindahan yang memberi kerja nol, lalu menjelaskannya secara geometris.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil kali titik nol</li>
    <li>Perpindahan tegak lurus medan</li>
    <li>Contoh F = ⟨3, 0⟩ dan perpindahan tegak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kerja medan tetap bernilai nol bila perpindahannya tegak lurus medan. Keadaan itu dapat dipakai sebagai pemeriksaan cepat pada soal serupa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bila F tetap dan perpindahan Δr = B − A memenuhi F · Δr = 0, maka W = ‖F‖ ‖Δr‖ cos(π/2) = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gaya berat F = ⟨0, −20⟩ N bekerja pada benda yang digeser mendatar dari A(−2, 5) ke B(7, 5) m. Karena Δr = ⟨9, 0⟩ m, diperoleh W = ⟨0, −20⟩ · ⟨9, 0⟩ = 0 J. Secara umum, setiap bidang yang tegak lurus vektor F menghasilkan kerja nol. Latihan: temukan perpindahan dari (1, 2) ke (4, y) agar kerja oleh gaya tetap F = ⟨3, −1⟩ bernilai nol.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kerja nol karena perpindahan nol; kasus itu hanya disebut sebagai kasus sepele.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan uji tegak lurus Buku 22 Bab 2. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.2 kerja nol gaya ortogonal; Griffiths, <em>Introduction to Electrodynamics</em>, ed. 4, Cambridge University Press (2017), §1.3.1 perpindahan tegak lurus medan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan kerja nol karena medannya nol, padahal medannya dapat bukan nol.</p>

  </details>

  <details>
  <summary><h3>C. Kerja medan tetap pada lintasan bersegmen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kerja lintasan bersegmen, lalu memeriksanya dengan perpindahan total.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penjumlahan kerja tiap segmen</li>
    <li>Hasil sama dengan perpindahan ujung ke ujung</li>
    <li>Contoh lintasan huruf L</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada medan tetap, kerja lintasan bersegmen sama dengan kerja perpindahan ujung ke ujungnya. Sifat itu menjadi pemeriksaan yang kuat untuk hasil hitung per segmen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk lintasan bersegmen C = C_1 + C_2 + … + C_n dan medan tetap F, W = ∑_{i=1}^n F · Δr_i = F · ∑_{i=1}^n Δr_i = F · (B − A).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gaya tetap F = ⟨4, 3⟩ N menggerakkan partikel dari (0, 0) → (3, 0) → (3, 5) → (1, 5). Kerja tiap segmen: W_1 = ⟨4, 3⟩ · ⟨3, 0⟩ = 12 J, W_2 = ⟨4, 3⟩ · ⟨0, 5⟩ = 15 J, W_3 = ⟨4, 3⟩ · ⟨−2, 0⟩ = −8 J, total W = 12 + 15 − 8 = 19 J. Cek langsung: F · (⟨1, 5⟩ − ⟨0, 0⟩) = 4(1) + 3(5) = 19 J. Latihan: verifikasi penjumlahan segmen untuk F = ⟨−2, 5⟩ dari (1, 1) → (4, 1) → (4, −2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas lintasan yang berbalik arah di tengah; bentuk itu dipecah pada titik baliknya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan penjumlahan lintasan Buku 21 Bab 4. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.2 aditivitas lintasan bersegmen; Marsden dan Tromba, <em>Vector Calculus</em>, ed. 6, W. H. Freeman (2012), §7.2 integral medan tetap pada poligon.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan panjang kedua segmen sebagai pengganti kerja tiap segmen.</p>

  </details>

  <details>
  <summary><h3>D. Pemeriksaan hasil dengan panjang dan sudut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa hasil, lalu memakai batas W ≤ ‖F‖·‖d‖.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas atas hasil kerja</li>
    <li>Sudut yang memperkecil hasil</li>
    <li>Contoh F = ⟨5, 0⟩ N dan perpindahan 10 m</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kerja tidak pernah melebihi hasil kali panjang medan dengan panjang perpindahan. Batas itu dipakai menolak hasil yang terlalu besar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi geometris kerja medan tetap menggunakan rumus W = ‖F‖ ‖B − A‖ cos θ, dengan θ sudut antara F dan Δr = B − A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gaya F = ⟨5, 0⟩ N (‖F‖ = 5 N) menggeser benda sejauh ‖Δr‖ = 10 m pada sudut θ = 60° (cos 60° = 0,5) dengan Δr = ⟨10 cos 60°, 10 sin 60°⟩ = ⟨5, 5√3⟩ m. Rumus sudut memberi W = 5 · 10 · 0,5 = 25 J, sama persis dengan hasil kali titik ⟨5, 0⟩ · ⟨5, 5√3⟩ = 25 J. Latihan: hitung W jika ‖F‖ = 12 N, ‖Δr‖ = 6 m, dan sudut θ = 120°.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas batas bawah hasil kerja; batas bawah hanya bernilai negatif dari batas atas itu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan panjang vektor Buku 22 Bab 1. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.2 verifikasi sudut dan panjang; Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §12.3 hasil kali titik geometris.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima hasil kerja yang melebihi hasil kali kedua panjangnya.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: medan hampir tetap pada lintasan panjang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai batas keberlakuan rumus, lalu memutuskan kapan rumus tetap dipakai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Medan yang berubah sedikit</li>
    <li>Galat yang tumbuh dengan panjang lintasan</li>
    <li>Contoh medan ⟨1 + 0,01x, 0⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus medan tetap hanya berlaku bila perubahannya dapat diabaikan sepanjang lintasan. Pada lintasan sangat panjang, perubahan kecil medan dapat menumpuk menjadi galat besar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk medan F(r) = F_0 + ε G(r) dengan ‖ε G‖ ≪ ‖F_0‖ sepanjang lintasan panjang L, galat aproksimasi medan tetap memenuhi |W − F_0 · Δr| ≤ ∫_C ‖ε G‖ ds ≤ (maks ‖ε G‖) · L.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan gravitasi dekat permukaan bumi F(y) = ⟨0, −mg(1 − 2y/R_E)⟩ pada ketinggian y = 0 sampai h = 1.000 m (R_E ≈ 6,37×10^6 m) menyimpang sebesar ≈ 0,031% di puncak; untuk m = 10 kg, g = 9,8 m/s², pendekatan tetap memberi −98.000 J, sedangkan integral eksak −98.000(1 − 1000/6,37×10^6) ≈ −97.984,6 J (selisih ≈ 15,4 J). Latihan: hitung selisih absolut antara F = ⟨10, 0⟩ dan F_eps = ⟨10 + 0,01x, 0⟩ dari x = 0 ke x = 50 m.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas taksiran galat secara formal; keputusan diambil dari perbandingan perubahan dan panjang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian medan tetap. Sumber: Griffiths, <em>Introduction to Electrodynamics</em>, ed. 4, Cambridge University Press (2017), §1.3.1 aproksimasi medan hampir seragam; Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.2 estimasi batas integral garis.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus medan tetap pada medan yang berubah nyata, sehingga hasilnya menyimpang jauh.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Kerja pada Lintasan Tertutup dan Pengamatan Ketergantungan Lintasan</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pembuktian syarat bebas lintasan; buktinya dan potensial skalar ada pada Buku 25.</p>

<p><strong>Catatan:</strong> Bab ini mengamati hasil integral pada lintasan tertutup dan mulai menimbang ketergantungan lintasan.</p>

  <details>
  <summary><h3>A. Notasi integral pada lintasan tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan integral tertutup, lalu menjelaskan arah putar positif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Simbol ∮ dan arah putar</li>
    <li>Titik awal dan akhir yang sama</li>
    <li>Contoh lingkaran berlawanan jarum jam</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integral pada lintasan tertutup ditulis dengan simbol ∮ dan titik awal yang sama dengan titik akhir. Arah putar positif ditetapkan berlawanan jarum jam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Notasi ∮_C F · dr menandakan kurva tertutup C (titik awal = titik akhir: r(a) = r(b)), dengan panah pada tanda integral umumnya berorientasi positif (berlawanan arah jarum jam pada bidang).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hitung sirkulasi ∮_C F · dr untuk F = ⟨y², 3x⟩ sepanjang lingkaran satuan r(t) = ⟨cos t, sin t⟩, 0 ≤ t ≤ 2π. Dengan r′(t) = ⟨−sin t, cos t⟩, diperoleh ∮_C F · dr = ∫_0^{2π} (−sin³ t + 3 cos² t) dt = 0 + 3π = 3π. Latihan: evaluasi ∮_C ⟨x², 2xy⟩ · dr pada lingkaran berjari-jari 2 berpusat di asal.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas arah putar pada kurva ruang; contoh dibatasi kurva bidang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai penilaian Bab 3 dan orientasi Buku 21 Bab 5. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.2 notasi lintasan tertutup; Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.2 definisi sirkulasi ∮_C F · dr.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan ∮ tetapi batas parameternya tidak menutup satu putaran penuh.</p>

  </details>

  <details>
  <summary><h3>B. Integral tertutup medan tetap selalu nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan hasil nol, lalu memakainya sebagai pemeriksaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perpindahan total nol</li>
    <li>Hasil ∮ F · dr = 0 untuk medan tetap</li>
    <li>Contoh medan tetap pada segitiga</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada medan tetap, perpindahan total satu putaran tertutup adalah nol sehingga integralnya juga nol. Hasil itu dipakai sebagai pemeriksaan pada medan yang hampir tetap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika F = c tetap dan C kurva tertutup dengan r(a) = r(b), maka ∮_C F · dr = F · (r(b) − r(a)) = F · 0 = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk medan tetap F = ⟨9, −5, 3⟩ pada segitiga tertutup (0,0,0) → (2,0,0) → (0,4,1) → (0,0,0): kerja tiap sisi adalah 18, (−18 − 20 + 3 = −35), dan (0 + 20 − 3 = 17), sehingga jumlahnya 18 − 35 + 17 = 0. Latihan: buktikan ∮_C ⟨a, b⟩ · dr = 0 pada persegi panjang [0, L] × [0, H].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan tetap pada lintasan yang tidak tertutup; bentuk itu ada pada Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan rumus medan tetap Bab 4. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.2 integral tertutup medan tetap; Marsden dan Tromba, <em>Vector Calculus</em>, ed. 6, W. H. Freeman (2012), §7.2 sifat tertutup medan konstan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung kerja per segmen lalu lupa menjumlahkan segmen penutupnya.</p>

  </details>

  <details>
  <summary><h3>C. Dua lintasan dengan ujung sama yang hasilnya berbeda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan dua lintasan, lalu menyimpulkan ketergantungan lintasan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil berbeda pada ujung yang sama</li>
    <li>Tafsir ketergantungan lintasan</li>
    <li>Contoh F = ⟨x + y, x²⟩ dan ⟨y², x⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian medan memberi hasil berbeda pada dua lintasan dengan ujung sama. Perbedaan itu menjadi bukti bahwa hasilnya bergantung lintasan, bukan hanya titik ujungnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Suatu medan F bergantung lintasan jika terdapat dua kurva C_1 dan C_2 berujung sama A → B dengan ∫_{C_1} F · dr ≠ ∫_{C_2} F · dr.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji F(x, y) = ⟨x + y, x²⟩ dari A(0, 0) ke B(1, 1). Pada ruas lurus C_1: r(t) = ⟨t, t⟩ (0 ≤ t ≤ 1), ∫_{C_1} F · dr = ∫_0^1 (2t + t²) dt = 1 + 1/3 = 4/3. Untuk F(x, y) = ⟨y², x⟩ dari A(0, 0) ke B(1, 1): pada C_1 (t,t), ∫_0^1 (t² + t) dt = 5/6; pada C_2 (t, t²), ∫_0^1 (t⁴ + t·2t) dt = 1/5 + 2/3 = 13/15 ≠ 5/6! Latihan: bandingkan integral F = ⟨xy, y²⟩ dari (0,0) ke (1,1) melalui (t, t) dan (t, t³).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penyebab aljabar perbedaan itu; penyebabnya dijelaskan pada Buku 25 Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan penilaian Bab 3. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.3 contoh ketergantungan lintasan; Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.3 uji dua lintasan berujung sama.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan hasilnya sama karena kedua lintasan berujung sama.</p>

  </details>

  <details>
  <summary><h3>D. Lintasan tertutup dari dua lintasan berujung sama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun lintasan tertutup, lalu menjelaskan hubungan hasil keduanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggabungan lintasan dan pembalikannya</li>
    <li>Selisih hasil sebagai integral tertutup</li>
    <li>Contoh dua lintasan berbeda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua lintasan berujung sama dapat digabung menjadi lintasan tertutup dengan membalik salah satunya. Integral tertutup itu sama dengan selisih hasil kedua lintasan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dua lintasan C_1 dan C_2 dari A ke B membentuk kurva tertutup C = C_1 − C_2, sehingga ∮_C F · dr = ∫_{C_1} F · dr − ∫_{C_2} F · dr; akibatnya ∫_{C_1} F · dr = ∫_{C_2} F · dr ⟺ ∮_C F · dr = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk F = ⟨y², x⟩ pada contoh Subbab C antara A(0, 0) dan B(1, 1), selisih dua lintasan menghasilkan sirkulasi tertutup ∮_{C_1 − C_2} F · dr = 5/6 − 13/15 = −1/30 ≠ 0. Latihan: jika ∫_{C_1} F · dr = 7 dan ∮_{C_1 − C_2} F · dr = −3, tentukan nilai ∫_{C_2} F · dr.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas lintasan yang berpotongan di tengah; contoh memakai lintasan sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan Subbab A. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.3 ekivalensi bebas lintasan dan integral tertutup nol; Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.3 teorema lintasan tertutup.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan hasil kedua lintasan tanpa membalik salah satunya.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: medan yang hasilnya tampak bebas lintasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji dugaan bebas lintasan, lalu memutuskan berdasarkan dua lintasan uji.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua lintasan uji sebagai pembanding</li>
    <li>Dugaan yang perlu diuji lagi</li>
    <li>Contoh F = ⟨x + y, x²⟩ pada tiga lintasan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesamaan hasil pada dua lintasan belum membuktikan bebas lintasan. Dugaan itu masih perlu diuji pada lintasan lain atau melalui syarat turunan silang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kesamaan nilai integral pada dua lintasan tertentu belum menjamin sifat bebas lintasan; syarat perlu di domain terhubung sederhana adalah ∂Q/∂x − ∂P/∂y = 0 di seluruh domain (dibuktikan di Buku 25).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada medan F(x, y) = ⟨x + y, x²⟩ (lihat cek Subbab C), antara (0, 0) dan (1, 1) ruas lurus r(t) = ⟨t, t⟩ maupun parabola r(t) = ⟨t, t²⟩ keduanya memberi hasil 4/3, namun ∂Q/∂x − ∂P/∂y = 2x − 1 ≠ 0. Jika diuji lintasan patah C_3: (0,0) → (1,0) → (1,1), hasilnya ∫_0^1 x dx + ∫_0^1 1 dy = 1/2 + 1 = 3/2 ≠ 4/3! Latihan: uji medan F = ⟨y, x²⟩ pada ruas (t, t) vs lintasan patah (0,0) → (1,0) → (1,1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bukti bebas lintasan secara lengkap; syaratnya ada pada Buku 25 Bab 2.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup pengamatan ketergantungan lintasan. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.3 syarat turunan silang ∂Q/∂x = ∂P/∂y; Marsden dan Tromba, <em>Vector Calculus</em>, ed. 6, W. H. Freeman (2012), §8.3 medan tidak konservatif.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bebas lintasan dari dua lintasan uji saja.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Kerja pada Medan Pegas dan Gravitasi secara Langsung</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pemakaian fungsi potensial; kerja dihitung langsung dari integral garis.</p>

<p><strong>Catatan:</strong> Bab ini menghitung kerja dua medan terkenal lewat integral garis sebelum teori konservatif dibahas.</p>

  <details>
  <summary><h3>A. Kerja pegas satu arah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kerja pegas, lalu menjelaskan tanda hasilnya saat pegas diregangkan dan dilepas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Medan pegas ⟨−kx, 0⟩</li>
    <li>Kerja saat meregang dan kembali</li>
    <li>Contoh k = 80 N/m dari 0,1 m ke 0,4 m</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan pegas satu arah berbentuk ⟨−k x, 0⟩ dengan k tetapan pegas. Kerjanya negatif saat pegas diregangkan dan positif saat pegas kembali ke posisi setimbang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk pegas berketetapan k sepanjang sumbu-x, gaya pemulih adalah F(x) = ⟨−kx, 0⟩ sehingga kerja pegas dari x_1 ke x_2 adalah W = ∫_{x_1}^{x_2} (−kx) dx = ½k(x_1² − x_2²).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pegas dengan k = 80 N/m diregangkan dari x_1 = 0,1 m ke x_2 = 0,4 m. Kerja gaya pegas W = ∫_{0,1}^{0,4} (−80x) dx = [−40x²]_{0,1}^{0,4} = −40(0,16 − 0,01) = −6 J (kerja agen luar +6 J). Latihan: hitung kerja gaya pegas k = 120 N/m saat pegas ditekan dari x = 0 ke x = −0,25 m.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas osilasi pegas terhadap waktu; gaya yang dipakai hanya bergantung posisi.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai kerja Bab 2 dan integral tentu Buku 10 Bab 3. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.2 kerja gaya pegas Hooke; Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.2 integral garis pegas satu dimensi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan kerja pegas positif saat pegas diregangkan, padahal gayanya berlawanan arah.</p>

  </details>

  <details>
  <summary><h3>B. Kerja pegas pada perpindahan bolak-balik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kerja bolak-balik, lalu menjelaskan hasil nol pada satu putaran penuh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perjalanan pergi dan kembali</li>
    <li>Hasil nol pada putaran penuh</li>
    <li>Contoh k = 50 N/m pergi dan kembali</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kerja pegas pada perjalanan pergi lalu kembali ke titik semula berjumlah nol. Sifat itu berlaku karena medan pegas hanya bergantung posisi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada gerak bolak-balik x_1 → x_2 → x_1, aditivitas memberi W_total = ∫_{x_1}^{x_2} (−kx) dx + ∫_{x_2}^{x_1} (−kx) dx = ½k(x_1² − x_2²) + ½k(x_2² − x_1²) = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pegas k = 50 N/m bergerak dari x = 0 ke x = 0,6 m lalu kembali ke x = 0,2 m. Kerja pergi: −25(0,36) = −9 J; kerja balik: −25(0,04 − 0,36) = +8 J; total kerja = −9 + 8 = −1 J (sama dengan ½·50(0 − 0,04) = −1 J). Bila kembali ke x = 0, totalnya 0 J. Latihan: hitung kerja total pegas k = 40 N/m untuk perjalanan 0,2 → 0,5 → 0,2 m.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas gesekan pada pegas; contoh mengabaikan hambatan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan lintasan tertutup Bab 5. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.2 kerja pegas bolak-balik; Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.2 pembatalan kerja pada siklus.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan besar kerja kedua arah tanpa memperhatikan tandanya.</p>

  </details>

  <details>
  <summary><h3>C. Kerja gravitasi sepanjang lintasan tegak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kerja gravitasi, lalu menjelaskan ketergantungannya pada selisih ketinggian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Medan ⟨0, −mg⟩</li>
    <li>Hasil bergantung selisih ketinggian</li>
    <li>Contoh m = 4 kg, g = 9,8 m/s² dari 2 m ke 7 m</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kerja gravitasi dekat permukaan bergantung pada selisih ketinggian, bukan pada lintasan yang ditempuh. Medannya berbentuk ⟨0, −m g⟩ dengan arah ke bawah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk gravitasi dekat permukaan bumi F = ⟨0, −mg⟩ sepanjang lintasan vertikal y_1 → y_2, W = ∫_{y_1}^{y_2} (−mg) dy = −mg(y_2 − y_1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: balok bermassa m = 4 kg (g = 9,8 m/s²) diangkat vertikal dari y_1 = 2 m ke y_2 = 7 m. Dengan r(t) = ⟨0, 2 + 5t⟩ (0 ≤ t ≤ 1), W = ∫_0^1 ⟨0, −39,2⟩ · ⟨0, 5⟩ dt = −196 J. Saat turun kembali ke y = 2 m, W = +196 J. Latihan: hitung kerja gravitasi pada massa 6 kg yang turun dari ketinggian 12 m ke 3 m.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perubahan g terhadap ketinggian; g dianggap tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan medan tetap Bab 4. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.2 kerja medan gravitasi seragam; Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.2 gaya berat sepanjang lintasan tegak.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung kerja gravitasi positif saat benda naik, padahal gayanya ke bawah.</p>

  </details>

  <details>
  <summary><h3>D. Kerja gravitasi pada lintasan miring</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kerja gravitasi pada lintasan miring, lalu membandingkannya dengan lintasan tegak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil sama dengan lintasan tegak</li>
    <li>Peran komponen mendatar yang tidak bekerja</li>
    <li>Contoh bidang miring</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada lintasan miring, hanya komponen tegak perpindahan yang menghasilkan kerja gravitasi. Hasilnya sama dengan lintasan tegak dengan selisih ketinggian yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada lintasan miring atau lengkung r(t) = ⟨x(t), y(t)⟩ dari y_1 ke y_2, F = ⟨0, −mg⟩ hanya bergantung komponen vertikal: W = ∫_a^b (−mg) y′(t) dt = −mg(y_2 − y_1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: benda 5 kg meluncur sepanjang lintasan parabolik r(t) = ⟨t, 8 − t²⟩ m dari (0, 8) ke (2, 4) (0 ≤ t ≤ 2). Dengan r′(t) = ⟨1, −2t⟩ dan g = 9,8 m/s², W = ∫_0^2 (−49)(−2t) dt = [49t²]_0^2 = +196 J, identik dengan −49(4 − 8) = +196 J. Latihan: hitung kerja gravitasi pada massa 3 kg sepanjang r(t) = ⟨3 cos t, 3 sin t⟩ m dari (3, 0) ke (0, 3).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas gesekan bidang miring; contoh hanya menghitung kerja gravitasi.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan Subbab B Bab 4. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.2 kerja gravitasi pada lintasan miring; Marsden dan Tromba, <em>Vector Calculus</em>, ed. 6, W. H. Freeman (2012), §7.2 kebebasan terhadap bentuk kurva.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai panjang bidang miring sebagai pengganti selisih ketinggian.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: medan gravitasi dua titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kerja gravitasi dua titik, lalu menjelaskan hasilnya pada lintasan melingkar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Medan gravitasi berpangkat dua</li>
    <li>Kerja pada lintasan radial dan orbit lingkaran</li>
    <li>Contoh segmen radial dan orbit lingkaran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan gravitasi dua titik berkekuatan sebanding kebalikan kuadrat jarak. Pada lintasan melingkar mengelilingi pusatnya, kerja medan itu nol karena gayanya selalu menuju pusat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk hukum gravitasi Newton F(r) = −(GMm / ‖r‖³) r pada r ≠ 0 sepanjang lintasan radial atau sembarang kurva dari jarak r_1 ke r_2, W = GMm(1/r_2 − 1/r_1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (1) sepanjang segmen radial r(t) = ⟨t, 0, 0⟩ untuk r_1 ≤ t ≤ r_2 dengan F(x, 0, 0) = ⟨−GMm/x², 0, 0⟩, diperoleh W = ∫_{r_1}^{r_2} (−GMm/x²) dx = GMm(1/r_2 − 1/r_1); untuk GMm = 100 N·m², r_1 = 2 m ke r_2 = 5 m, W = 100(1/5 − 1/2) = −30 J. (2) Untuk orbit lingkaran r(t) = ⟨R cos t, R sin t, 0⟩ (0 ≤ t ≤ 2π) dengan R = 3 m, r′(t) = ⟨−R sin t, R cos t, 0⟩ selalu tegak lurus gaya sehingga F(r(t)) · r′(t) = (−GMm/R³)⟨R cos t, R sin t, 0⟩ · ⟨−R sin t, R cos t, 0⟩ = 0 dan W = 0 J. Latihan: hitung kerja bila benda bergerak dari r_1 = 4 m ke r_2 = 1 m dengan GMm = 80 N·m².</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas energi orbit; perhitungannya dibatasi pada kerja medan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan Subbab D serta menutup rangkaian medan terkenal. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.2 kerja medan gravitasi Newton; Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.2 medan gaya kuadrat terbalik.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan kerja nol karena gaya gravitasinya nol pada orbit.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Kerja pada Medan Hambatan dan Medan Nonkonservatif</h2></summary>

<p><strong>Batas bab:</strong> Tanpa uji turunan silang sebagai syarat; ujinya dibahas pada Buku 25 Bab 2.</p>

<p><strong>Catatan:</strong> Bab ini menghitung kerja medan yang hasilnya berbeda tiap lintasan sebagai pembanding.</p>

  <details>
  <summary><h3>A. Medan hambatan sebanding kecepatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kerja hambatan, lalu menjelaskan mengapa hasilnya selalu negatif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Medan hambatan berlawanan arah gerak</li>
    <li>Kerja selalu negatif</li>
    <li>Contoh F = −v pada ruas lurus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan hambatan selalu berlawanan arah gerak sehingga hasil kali titiknya dengan perpindahan selalu negatif. Kerjanya karena itu mengurangi energi benda di setiap lintasan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk gaya hambatan fluida linear F_h = −c v = −c r′(t) (c &gt; 0), kerja hambatan selalu negatif: W_h = ∫_a^b (−c r′(t)) · r′(t) dt = −c ∫_a^b ‖r′(t)‖² dt &lt; 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: partikel bergerak pada heliks r(t) = ⟨2 cos t, 2 sin t, 3t⟩, 0 ≤ t ≤ π, dengan hambatan F_h = −0,5 r′(t). Diperoleh r′(t) = ⟨−2 sin t, 2 cos t, 3⟩ dan ‖r′(t)‖² = 4 + 9 = 13, sehingga W_h = −0,5 ∫_0^π 13 dt = −6,5π ≈ −20,42 J. Latihan: hitung kerja hambatan F_h = −2 r′(t) sepanjang r(t) = ⟨t, t²⟩ untuk 0 ≤ t ≤ 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas hambatan yang bergantung laju secara kuadratik; contoh memakai hambatan tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai kerja Bab 2 dan tafsir tanda Bab 1. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.2 medan gaya bergantung kecepatan; Marsden dan Tromba, <em>Vector Calculus</em>, ed. 6, W. H. Freeman (2012), §7.2 integral sepanjang kecepatan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan kerja hambatan positif karena menjumlahkan besarnya saja.</p>

  </details>

  <details>
  <summary><h3>B. Kerja berbeda pada lintasan berbeda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan kerja pada dua lintasan, lalu menyimpulkan sifat medannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua lintasan berujung sama</li>
    <li>Hasil yang berbeda</li>
    <li>Contoh F = ⟨x², xy⟩ pada dua lintasan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan nonkonservatif memberi kerja berbeda pada dua lintasan dengan ujung sama. Perbedaan itu dipakai sebagai pemeriksaan sifat medannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada medan nonkonservatif F (dengan ∂Q/∂x ≠ ∂P/∂y), integral sepanjang dua lintasan berbeda dari A ke B menghasilkan W(C_1) ≠ W(C_2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji medan nonkonservatif F(x, y) = ⟨x², xy⟩ dari A(0, 0) ke B(2, 4). Sepanjang ruas lurus C_1: r(t) = ⟨t, 2t⟩ (0 ≤ t ≤ 2), W_1 = ∫_0^2 (t²·1 + 2t²·2) dt = ∫_0^2 5t² dt = 40/3 ≈ 13,33. Sepanjang parabola C_2: r(t) = ⟨t, t²⟩ (0 ≤ t ≤ 2), r′(t) = ⟨1, 2t⟩, W_2 = ∫_0^2 (t²·1 + t³·2t) dt = ∫_0^2 (t² + 2t⁴) dt = 8/3 + 64/5 = 232/15 ≈ 15,47 ≠ 40/3. Latihan: bandingkan kerja F = ⟨y, 2x⟩ dari (0, 0) ke (1, 1) melalui (t, t) dan (t², t).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas ukuran perbedaan kerja; contoh hanya membandingkan tandanya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan pembandingan lintasan Bab 5. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.3 kerja berbeda pada medan nonkonservatif; Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.3 perbandingan lintasan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan medan konservatif dari satu lintasan saja.</p>

  </details>

  <details>
  <summary><h3>C. Kerja pada putaran tertutup medan nonkonservatif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kerja putaran tertutup, lalu menjelaskan hasil bukan nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil bukan nol pada putaran tertutup</li>
    <li>Tafsir energi yang tidak kembali</li>
    <li>Contoh F = ⟨x − y, x + 2y⟩ pada segitiga tertutup</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada medan nonkonservatif, kerja satu putaran tertutup umumnya bukan nol. Hasil itu menunjukkan energi tidak kembali ke nilai semula setelah satu putaran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada lintasan tertutup C untuk medan nonkonservatif F, sirkulasi ∮_C F · dr ≠ 0 sehingga energi mekanik tidak kekal dalam satu siklus penuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hitung kerja F(x, y) = ⟨x − y, x + 2y⟩ pada segitiga tertutup (0, 0) → (2, 0) → (2, 3) → (0, 0). Sisi 1 (y = 0, 0 ≤ x ≤ 2): ∫_0^2 x dx = 2. Sisi 2 (x = 2, 0 ≤ y ≤ 3): ∫_0^3 (2 + 2y) dy = 6 + 9 = 15. Sisi 3 (r(t) = ⟨2 − 2t, 3 − 3t⟩, 0 ≤ t ≤ 1): ∫_0^1 [(t − 1)(−2) + (8 − 8t)(−3)] dt = ∫_0^1 (22t − 22) dt = [11t² − 22t]_0^1 = −11. Total ∮_C F · dr = 2 + 15 − 11 = 6 ≠ 0 (konsisten dengan Teorema Green: (1 − (−1)) × ½(2)(3) = 6). Latihan: hitung kerja tertutup F = ⟨y², x⟩ pada persegi [0, 1] × [0, 1] berlawanan jarum jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kerja putaran pada medan dengan singularitas di dalamnya; bentuk itu ada pada Buku 26 Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan lintasan tertutup Bab 5. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.3 kerja siklus nonkonservatif; Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.3 sirkulasi tak nol.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua integral tertutup bernilai nol tanpa memeriksa medannya.</p>

  </details>

  <details>
  <summary><h3>D. Medan gesek kinetik pada lintasan bolak-balik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kerja gesek bolak-balik, lalu menjelaskan hasil yang berlipat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hambatan yang selalu berlawanan gerak</li>
    <li>Kerja berlipat pada perjalanan bolak-balik</li>
    <li>Contoh gesek tetap 2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan gesek selalu berlawanan arah gerak sehingga kerja pada perjalanan pergi dan kembali berjumlah negatif dua kali, bukan nol. Sifat itu membedakannya dari medan pegas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gaya gesek kinetik bermagnitudo konstan f_k selalu berlawanan arah T = r′(t)/‖r′(t)‖: F_k = −f_k T, sehingga W_k = ∫_C (−f_k T) · T ds = −f_k L(C), sebanding langsung dengan panjang total lintasan L(C).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: balok ditarik pada lintasan setengah lingkaran berjari-jari R = 3 m (panjang L_1 = 3π m) lalu dikembalikan melalui diameter lurus (panjang L_2 = 6 m) dengan f_k = 5 N. Kerja gesek pergi −5(3π) = −15π J dan balik −5(6) = −30 J, sehingga total kerja gesek pada siklus tertutup adalah −15π − 30 ≈ −77,12 J ≠ 0. Latihan: hitung kerja gesek total f_k = 8 N sepanjang keliling persegi bersisi 4 m.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perbedaan gesek statik dan kinetik; contoh memakai gesek kinetik tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan perbandingan pegas Bab 6. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.2 kerja gesek kinetik; Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.2 integral terhadap panjang busur ds.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengharapkan kerja gesek bolak-balik nol karena lintasannya tertutup.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: medan yang hampir konservatif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengukur penyimpangan kecil, lalu memutuskan pemakaian pendekatan konservatif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyimpangan yang kecil</li>
    <li>Keputusan berdasarkan toleransi</li>
    <li>Contoh medan dengan suku kecil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian medan nonkonservatif memiliki penyimpangan yang sangat kecil sehingga dapat diperlakukan sebagai konservatif dalam batas toleransi tertentu. Keputusannya bergantung pada besar penyimpangan yang masih diterima.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika F = ∇φ + δH dengan ‖δH‖ kecil, maka ∮_C F · dr = δ ∮_C H · dr: nilainya kecil pada satu putaran namun membesar linear menjadi N · δ ∮_C H · dr setelah N siklus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ambil medan F(x, y) = ⟨2x − 0,05y, 2y + 0,05x⟩ pada lingkaran satuan r(t) = ⟨cos t, sin t⟩. Bagian konservatif ⟨2x, 2y⟩ menyumbang 0 pada siklus tertutup, sedangkan gangguan δH = ⟨−0,05y, 0,05x⟩ menyumbang ∫_0^{2π} 0,05(sin² t + cos² t) dt = 0,1π ≈ 0,314 per putaran, atau 3,14 J setelah 10 putaran. Latihan: hitung kerja satu putaran dan 20 putaran untuk F = ⟨x, y⟩ + 0,02⟨−y, x⟩ pada lingkaran berjari-jari 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas taksiran galat baku; keputusan diambil dari perbandingan langsung.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian medan nonkonservatif. Sumber: Marsden dan Tromba, <em>Vector Calculus</em>, ed. 6, W. H. Freeman (2012), §7.2 dekomposisi lintasan tertutup; Griffiths, <em>Introduction to Electrodynamics</em>, ed. 4, Cambridge University Press (2017), §1.3.1 akumulasi sirkulasi pada siklus berulang.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap medan konservatif hanya karena kerja putarannya kecil, tanpa menyebut toleransinya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Pendahuluan Sirkulasi dan Medan Kekuatan Putar</h2></summary>

<p><strong>Batas bab:</strong> Tanpa hubungan sirkulasi dengan curl melalui teorema; hubungan itu ada pada Buku 27.</p>

<p><strong>Catatan:</strong> Bab ini memperkenalkan integral garis tertutup sebagai sirkulasi pada medan berputar.</p>

  <details>
  <summary><h3>A. Sirkulasi sebagai ukuran putaran menyeluruh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung sirkulasi, lalu menjelaskan bedanya dari putaran lokal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sirkulasi sebagai integral tertutup</li>
    <li>Ukuran menyeluruh, bukan lokal</li>
    <li>Contoh aliran berputar tegar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sirkulasi adalah integral garis medan sepanjang kurva tertutup. Nilainya mengukur putaran menyeluruh sepanjang kurva, bukan putaran pada satu titik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sirkulasi sepanjang kurva tertutup berorientasi C adalah Γ = ∮_C F · dr = ∫_a^b F(r(t)) · r′(t) dt dengan r(a) = r(b), yang mengukur kecenderungan putaran makroskopik sepanjang kurva.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hitung sirkulasi F(x, y) = ⟨−2y, 3x⟩ pada lingkaran r(t) = ⟨R cos t, R sin t⟩, 0 ≤ t ≤ 2π, r′(t) = ⟨−R sin t, R cos t⟩. Diperoleh Γ = ∫_0^{2π} (2R² sin² t + 3R² cos² t) dt = 2πR² + 3πR² = 5πR². Untuk R = 1, Γ = 5π; untuk R = 2, Γ = 20π. Latihan: hitung sirkulasi F = ⟨−y, 4x⟩ pada lingkaran berjari-jari 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sirkulasi pada kurva ruang; contoh dibatasi kurva bidang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai integral tertutup Bab 5 dan tafsir putaran Buku 23 Bab 7. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.2 sirkulasi medan vektor; Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.2 integral garis tertutup.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sirkulasi bergantung panjang kurva saja, padahal juga bergantung medannya.</p>

  </details>

  <details>
  <summary><h3>B. Sirkulasi pada medan seragam dan radial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyimpulkan sirkulasi nol, lalu menjelaskan alasannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Medan seragam pada kurva tertutup</li>
    <li>Medan radial pada lingkaran berpusat</li>
    <li>Contoh dua medan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan seragam memberi sirkulasi nol pada kurva tertutup mana pun, dan medan radial memberi sirkulasi nol pada lingkaran berpusat. Keduanya tidak memiliki komponen searah keliling.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk medan seragam F = ⟨a, b⟩ pada kurva tertutup C, ∮_C F · dr = F · 0 = 0; untuk medan radial F = g(r)⟨x, y⟩ pada lingkaran r(t) = ⟨R cos t, R sin t⟩, F · r′(t) = g(R)R²(−cos t sin t + sin t cos t) = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada lingkaran r(t) = ⟨4 cos t, 4 sin t⟩, 0 ≤ t ≤ 2π, medan seragam F_1 = ⟨5, −2⟩ memberi ∫_0^{2π} (−20 sin t − 8 cos t) dt = 0, dan medan radial F_2 = ⟨x, y⟩/(x² + y²) memiliki F_2(r(t)) · r′(t) = (1/16)⟨4 cos t, 4 sin t⟩ · ⟨−4 sin t, 4 cos t⟩ = 0. Latihan: periksa sirkulasi medan F = ⟨3x, 3y⟩ pada lingkaran berjari-jari 5.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kurva tertutup yang tidak berpusat pada asal; bentuk itu diuji pada latihan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan pola medan Buku 22 Bab 13. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.2 sirkulasi medan seragam dan radial; Griffiths, <em>Introduction to Electrodynamics</em>, ed. 4, Cambridge University Press (2017), §1.3.1 integral tertutup medan sentral.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan sirkulasi nol karena medannya nol, padahal hanya arahnya yang tegak lurus.</p>

  </details>

  <details>
  <summary><h3>C. Sirkulasi dan pemilihan arah putar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan tanda sirkulasi, lalu menghubungkannya dengan arah putar medan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanda positif pada arah berlawanan jarum jam</li>
    <li>Tanda negatif pada arah sebaliknya</li>
    <li>Contoh dua arah putar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sirkulasi bertanda positif bila medan mendukung arah putar berlawanan jarum jam, dan negatif bila mendukung arah sebaliknya. Tanda itu menyatakan arah putaran medannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika orientasi kurva tertutup C dibalik menjadi −C (searah jarum jam pada bidang), maka ∮_{−C} F · dr = −∮_C F · dr.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan F(x, y) = ⟨y, −3x⟩ pada lingkaran satuan berlawanan jarum jam r(t) = ⟨cos t, sin t⟩ (0 ≤ t ≤ 2π) memberi Γ = ∫_0^{2π} (−sin² t − 3 cos² t) dt = −π − 3π = −4π. Jika arah lingkaran dibalik searah jarum jam r(t) = ⟨cos t, −sin t⟩, hasilnya berbalik menjadi +4π. Latihan: tentukan tanda dan nilai sirkulasi F = ⟨−4y, x⟩ untuk orientasi searah jarum jam pada lingkaran berjari-jari 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penetapan arah pada kurva yang tidak sederhana; contoh memakai lingkaran.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan orientasi Bab 3. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.2 pengaruh orientasi pada sirkulasi; Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.2 konvensi arah putar.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang tanda negatif karena menganggap sirkulasi besaran panjang.</p>

  </details>

  <details>
  <summary><h3>D. Sirkulasi pada medan putar tak seragam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung sirkulasi medan tak seragam, lalu membandingkan hasil dua jari-jari.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kekuatan putar yang bergantung jarak</li>
    <li>Perbandingan dua jari-jari</li>
    <li>Contoh F = ⟨−y, x⟩/r</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada medan putar tak seragam, sirkulasi bergantung pada jari-jari kurvanya. Perbandingan dua jari-jari memperlihatkan pola ketergantungan itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada medan putar tak seragam F = f(r)⟨−y, x⟩ dengan r = √(x² + y²), lingkaran r(t) = ⟨R cos t, R sin t⟩ menghasilkan Γ(R) = ∫_0^{2π} f(R) R² (sin² t + cos² t) dt = 2π R² f(R).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk medan vorteks F(x, y) = ⟨−y, x⟩ / r² (f(R) = 1/R²) pada lingkaran berjari-jari R, diperoleh Γ(R) = 2π R² (1/R²) = 2π (konstan, tak bergantung R &gt; 0). Sebaliknya, untuk f(R) = 1/R, Γ(R) = 2πR yang membesar linear terhadap R. Latihan: hitung Γ(R) untuk F = ⟨−y, x⟩ / (x² + y²)² pada R = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan dengan singularitas di dalam kurva; bentuk itu ada pada Buku 26 Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan pola sirkular Buku 22 Bab 13. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.2 medan vorteks dan sirkulasi; Marsden dan Tromba, <em>Vector Calculus</em>, ed. 6, W. H. Freeman (2012), §7.2 integral garis medan tak seragam.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sirkulasi selalu sebanding jari-jari, padahal sebagian medan memberi nilai tetap.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: sirkulasi nol dengan medan berputar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan sirkulasi nol, lalu memakai dua putaran berlawanan sebagai pemeriksaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Putaran berlawanan yang saling meniadakan</li>
    <li>Kurva tertutup berlekuk</li>
    <li>Contoh kurva berbentuk angka delapan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian kurva tertutup berlekuk menghasilkan sirkulasi nol meskipun medan berputar, karena bagian yang satu meniadakan bagian lainnya. Keadaan itu dikenali dari arah putaran pada kedua lengkungannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kurva tertutup yang melintasi diri (misalnya kurva angka delapan C = C_1 ∪ C_2 dengan orientasi berlawanan pada dua simpul) dapat menghasilkan ∮_C F · dr = ∮_{C_1} F · dr + ∮_{C_2} F · dr = 0 meskipun F berputar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ambil kurva simetris r(t) = ⟨sin t, sin 2t⟩, 0 ≤ t ≤ 2π (kurva Lissajous angka delapan) dengan medan F = ⟨−y, x⟩: pada simpul kanan orientasinya searah jarum jam dan simpul kiri berlawanan jarum jam, sehingga integrasi ∫_0^{2π} [−sin 2t cos t + sin t (2 cos 2t)] dt bernilai 0 karena simetri ganjil pada [0, 2π] (atau dua lingkaran berjari-jari 1 bersinggungan yang dilintasi berlawanan arah memberi 2π − 2π = 0). Latihan: hitung sirkulasi F = ⟨−y, 2x⟩ pada dua lingkaran berjari-jari 1 dengan arah berlawanan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kurva dengan bilangan lilit yang lebih besar dari satu; bentuk itu tidak muncul.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian sirkulasi. Sumber: Marsden dan Tromba, <em>Vector Calculus</em>, ed. 6, W. H. Freeman (2012), §7.2 kurva tertutup melintasi diri; Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.2 aditivitas sirkulasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan medan tidak berputar karena sirkulasinya nol pada satu kurva berlekuk.</p>

  </details>

  <details>
  <summary><h3>F. Sirkulasi pada lintasan bersegmen tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung sirkulasi segi banyak, lalu memeriksanya dengan arah putar bakunya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Segi banyak sebagai lintasan tertutup</li>
    <li>Arah putar berlawanan jarum jam</li>
    <li>Contoh persegi satuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sirkulasi pada segi banyak dihitung per sisi lalu dijumlahkan dengan tanda sesuai arah putarnya. Arah berlawanan jarum jam dipakai sebagai arah baku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk lintasan poligonal tertutup C = C_1 + … + C_n, jumlahkan integral tiap sisi berarah: ∮_C F · dr = ∑_{k=1}^n ∫_{C_k} F · dr.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hitung sirkulasi F(x, y) = ⟨2y, 5x⟩ pada persegi panjang [0, 3] × [0, 2] berlawanan jarum jam. Sisi bawah (y = 0, x: 0→3): 0; sisi kanan (x = 3, y: 0→2): ∫_0^2 15 dy = 30; sisi atas (y = 2, x: 3→0): ∫_3^0 4 dx = −12; sisi kiri (x = 0, y: 2→0): 0. Total Γ = 0 + 30 − 12 + 0 = 18. Latihan: hitung sirkulasi F = ⟨y², 4x⟩ pada persegi [0, 2] × [0, 2] berlawanan jarum jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas segi banyak yang tidak beraturan; contoh memakai persegi dan segitiga.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan penjumlahan segmen Bab 4. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.2 sirkulasi pada lintasan poligonal; Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.2 penjumlahan segmen tertutup.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan panjang sisi sebagai pengganti sirkulasinya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Ketergantungan pada Orientasi dan Pembalikan Arah Lintasan</h2></summary>

<p><strong>Batas bab:</strong> Tanpa aturan orientasi pada permukaan; aturan itu dibahas pada Buku 27.</p>

<p><strong>Catatan:</strong> Bab ini menunjukkan pengaruh arah tempuh pada hasil integral garis medan vektor.</p>

  <details>
  <summary><h3>A. Aturan ∫_{−C} F · dr = −∫_C F · dr</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai aturan pembalikan, lalu menjelaskan asalnya dari hasil kali titik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembalikan tanda turunan parameter</li>
    <li>Aturan ∫_{−C} = −∫_C</li>
    <li>Contoh ruas lurus dua arah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menempuh kurva dalam arah sebaliknya membalik tanda turunan parameternya sehingga hasil integral medan berubah tanda. Aturan itu ditulis ∫_{−C} F · dr = −∫_C F · dr.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pembalikan orientasi kurva C menjadi −C memenuhi identitas ∫_{−C} F · dr = −∫_C F · dr karena vektor singgung satuan T berbalik menjadi −T.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk F(x, y) = ⟨3x², y⟩ sepanjang parabola C: r(t) = ⟨t, t²⟩, 0 ≤ t ≤ 1, diperoleh ∫_C F · dr = ∫_0^1 (3t²·1 + t²·2t) dt = [t³ + t⁴/2]_0^1 = 3/2. Pada −C: s(u) = ⟨1 − u, (1 − u)²⟩, 0 ≤ u ≤ 1, s′(u) = ⟨−1, −2(1 − u)⟩, hasilnya −3/2. Latihan: hitung ∫_C F · dr dan ∫_{−C} F · dr untuk F = ⟨x + y, 2y⟩ pada ruas dari (0, 1) ke (2, 3).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas orientasi pada kurva ruang tertutup; contoh dibatasi kurva bidang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai penilaian Bab 3 dan orientasi Buku 21 Bab 5. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.2 sifat pembalikan orientasi; Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.2 teorema orientasi ∫_{−C} F · dr.</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik batas parameter tanpa membalik tanda hasil integralnya.</p>

  </details>

  <details>
  <summary><h3>B. Perbandingan dengan integral skalar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan kedua integral, lalu menjelaskan mengapa hanya integral medan berubah tanda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integral skalar tidak bergantung arah</li>
    <li>Integral medan bergantung arah</li>
    <li>Contoh fungsi f = 1 pada satu ruas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integral skalar menjumlahkan panjang busur tanpa arah sehingga tidak berubah tanda. Integral medan memuat hasil kali titik dengan perpindahan berarah sehingga berubah tanda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Berbeda dari integral medan vektor, integral garis skalar tidak bergantung orientasi: ∫_{−C} f ds = +∫_C f ds karena elemen panjang ds = ‖r′(t)‖ dt selalu tak negatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada ruas vertikal dari (0, 0) ke (0, 4) dengan f(x, y) = y dan F(x, y) = ⟨0, y⟩: ∫_C f ds = ∫_0^4 y dy = 8 dan ∫_{−C} f ds = +8, sedangkan ∫_C F · dr = +8 dan ∫_{−C} F · dr = −8. Latihan: hitung ∫_C f ds, ∫_{−C} f ds, ∫_C F · dr, dan ∫_{−C} F · dr untuk f = 2x dan F = ⟨2x, 1⟩ pada ruas (1, 0) ↔ (4, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengulang definisi integral skalar; definisinya ada pada Buku 21 Bab 2.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan integral skalar Buku 21 Bab 2. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.2 perbandingan orientasi skalar dan vektor; Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.2 sifat invarian ds.</p>
  <h4>Kesalahan umum</h4>
  <p>Memberi tanda negatif pada integral skalar saat arahnya dibalik.</p>

  </details>

  <details>
  <summary><h3>C. Pengaruh orientasi pada lintasan bersegmen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung lintasan bersegmen, lalu menjumlahkan kerja dengan tanda yang tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanda tiap segmen sesuai arahnya</li>
    <li>Penjumlahan aljabar segmen</li>
    <li>Contoh lintasan pergi dan kembali</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada lintasan bersegmen, setiap segmen membawa tandanya sendiri sesuai arah tempuhnya. Penjumlahan dilakukan secara aljabar, bukan dengan menjumlahkan besarnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada kurva gabungan C = C_1 + C_2, orientasi setiap segmen wajib berkesinambungan (ujung C_1 adalah awal C_2); membalik satu segmen saja menghasilkan ∫_{C_1} F · dr − ∫_{C_2} F · dr ≠ ∫_C F · dr.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan F(x, y) = ⟨2x, y²⟩ menempuh C_1: (0,0)→(2,0) lalu C_2: (2,0)→(2,3). Nilai benar: ∫_{C_1} F · dr = ∫_0^2 2x dx = 4 dan ∫_{C_2} F · dr = ∫_0^3 y² dy = 9, total 13. Jika C_2 keliru dibalik dari (2,3)→(2,0), hasilnya menjadi 4 − 9 = −5. Latihan: periksa total integral F = ⟨y, x²⟩ pada (0,0)→(1,0)→(1,2) dan bandingkan jika segmen kedua terbalik.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas lintasan yang memotong dirinya sendiri; contoh memakai lintasan sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan penjumlahan segmen Bab 4. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.2 konsistensi orientasi lintasan bersegmen; Marsden dan Tromba, <em>Vector Calculus</em>, ed. 6, W. H. Freeman (2012), §7.2 penyambungan kurva mulus sepotong-sepotong.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan besar kerja tiap segmen sehingga hasilnya berlipat.</p>

  </details>

  <details>
  <summary><h3>D. Orientasi baku lintasan tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan orientasi baku, lalu menyesuaikan tanda hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah berlawanan jarum jam sebagai baku</li>
    <li>Penyesuaian bila arahnya berlawanan</li>
    <li>Contoh lingkaran dua arah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Orientasi baku lintasan tertutup bidang adalah berlawanan jarum jam. Bila soal memakai arah sebaliknya, hasil integral dikalikan negatif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Orientasi baku (positif) kurva tertutup sederhana pada bidang ℝ² adalah berlawanan arah jarum jam (daerah interior berada di sebelah kiri saat bergerak sepanjang kurva).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada lingkaran berjari-jari 3, orientasi positif r_+(t) = ⟨3 cos t, 3 sin t⟩ (0 ≤ t ≤ 2π) untuk medan F = ⟨−y, 2x⟩ menghasilkan ∫_0^{2π} (9 sin² t + 18 cos² t) dt = 9π + 18π = 27π, sedangkan orientasi negatif r_−(t) = ⟨3 cos t, −3 sin t⟩ menghasilkan −27π. Latihan: tulis parameterisasi orientasi positif untuk elips (x/4)² + (y/2)² = 1 dan hitung ∮_C ⟨−y, x⟩ · dr.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas orientasi baku pada kurva ruang; aturan untuk permukaan ada pada Buku 27 Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab C Bab 8. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.2 konvensi orientasi positif; Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.4 orientasi kurva batas.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai hasil arah sebaliknya sebagai nilai baku, sehingga tandanya tertukar.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: lintasan yang arahnya berubah di tengah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah lintasan, lalu menjumlahkan hasil dengan tanda yang tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik balik sebagai pemecah</li>
    <li>Tanda berbeda pada tiap bagian</li>
    <li>Contoh lintasan bolak-balik sebagian</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lintasan yang berbalik arah di tengah harus dipecah pada titik baliknya. Setiap bagian membawa tandanya sendiri sehingga hasil akhirnya tidak dapat dihitung sebagai satu integral.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika sebuah lintasan ditempuh maju lalu berbalik arah pada sebagian ruas (tidak satu-satu), pecah menjadi sublintasan searah C = C_+ + C_− sehingga bagian yang tumpang tindih saling meniadakan: ∫_C F · dr = ∫_{C_+} F · dr + ∫_{C_−} F · dr.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: partikel bergerak sepanjang sumbu-x dengan r(t) = ⟨t − t², 0⟩ untuk 0 ≤ t ≤ 1 (dari x = 0 ke puncak x = 1/4 saat t = 1/2, lalu kembali ke x = 0) dalam medan F = ⟨3x², 1⟩. Karena C_− = −C_+, ∫_0^1 3(t − t²)²(1 − 2t) dt = [(t − t²)³]_0^1 = 0. Sebaliknya, panjang tempuh total (integral skalar ds) tidak nol, yaitu 2(1/4) = 1/2. Latihan: hitung ∫_C ⟨4x, 0⟩ · dr untuk r(t) = ⟨sin t, 0⟩, 0 ≤ t ≤ π.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas lintasan dengan banyak titik balik; contoh dibatasi dua titik balik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian orientasi. Sumber: Marsden dan Tromba, <em>Vector Calculus</em>, ed. 6, W. H. Freeman (2012), §7.2 pembatalan lintasan bolak-balik; Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.2 pembagian selang mulus.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengintegralkan lintasan berbalik arah sebagai satu parameter naik.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Pengaruh Kontinuitas Medan terhadap Hasil Integral</h2></summary>

<p><strong>Batas bab:</strong> Tanpa teori ukuran; pembahasan dibatasi pada diskontinuitas titik dan garis.</p>

<p><strong>Catatan:</strong> Bab ini menganalisis dampak titik dan wilayah diskontinuitas medan pada keberadaan hasil integral.</p>

  <details>
  <summary><h3>A. Syarat kontinuitas pada lintasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa syarat, lalu memutuskan keberadaan integralnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen kontinu pada lintasan</li>
    <li>Parameterisasi yang halus</li>
    <li>Contoh medan bersuku 1/x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integral medan ada bila komponennya kontinu pada seluruh lintasan dan parameterisasinya halus. Pelanggaran syarat itu membuat hasilnya tidak dapat dijamin.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat cukup keberadaan ∫_C F · dr sebagai integral Riemann adalah komponen P, Q, R kontinu (atau kontinu sepotong-sepotong terbatas) pada kurva mulus sepotong-sepotong C.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan F(x, y) = ⟨x / (y² + 1), e^x⟩ kontinu di seluruh ℝ² karena penyebut y² + 1 ≥ 1 ≠ 0. Pada ruas r(t) = ⟨t, 0⟩ (0 ≤ t ≤ 2), integralnya terdefinisi baik: ∫_0^2 t dt = 2. Latihan: tentukan domain kekontinuan medan F(x, y) = ⟨ln(x² + 1), 1/(y − 3)⟩ dan periksa apakah ruas (0, 0) → (1, 2) sah.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas integral tak wajar secara rinci; contoh memakai titik singular yang dilewati.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai integral medan Bab 1 dan kontinuitas Buku 06 Bab 2. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.2 syarat kontinuitas integran; Marsden dan Tromba, <em>Vector Calculus</em>, ed. 6, W. H. Freeman (2012), §7.2 eksistensi integral garis.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengintegralkan medan melewati titik singular tanpa memeriksa batasnya.</p>

  </details>

  <details>
  <summary><h3>B. Titik singular di luar lintasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan keberadaan integral, lalu menjelaskan peran letak singularitas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Singularitas di luar lintasan</li>
    <li>Integral tetap ada</li>
    <li>Contoh medan kebalikan jarak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Singularitas yang berada di luar lintasan tidak mengganggu integral karena medan tetap kontinu pada lintasan itu. Letak singularitas, bukan keberadaannya, yang menentukan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika titik singular S berada di luar lintasan C (jarak minimum d(S, C) &gt; 0), maka F kontinu di seluruh C dan ∫_C F · dr tetap terdefinisi dan berhingga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan F(x, y) = ⟨−y, x⟩ / (x² + y²) memiliki singularitas di S(0, 0), tetapi pada segmen lurus C dari (2, 0) ke (2, 2) (r(t) = ⟨2, t⟩, 0 ≤ t ≤ 2), jarak ke asal selalu ≥ 2. Integralnya: ∫_0^2 2 / (4 + t²) dt = [arctan(t/2)]_0^2 = π/4. Latihan: hitung ∫_C ⟨x, y⟩ / (x² + y²) · dr sepanjang ruas dari (1, 1) ke (3, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas singularitas pada kurva ruang; contoh dibatasi medan bidang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan daerah asal Buku 23 Bab 1. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.2 singularitas di luar kurva; Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.3 domain medan dengan lubang.</p>
  <h4>Kesalahan umum</h4>
  <p>Menolak perhitungan karena ada singularitas, padahal letaknya di luar lintasan.</p>

  </details>

  <details>
  <summary><h3>C. Lintasan yang melewati titik singular</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah lintasan, lalu menjelaskan mengapa hasilnya tidak ada atau tak wajar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemecahan lintasan di titik singular</li>
    <li>Integral tak wajar yang menyimpang</li>
    <li>Contoh medan ⟨1/x, 0⟩ dan ⟨1/√x, 0⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lintasan yang melewati titik singular harus dipecah di titik itu. Bila integral pada bagian yang mendekati singularitas menyimpang, integral keseluruhannya tidak ada.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bila kurva C melewati titik singular x_0 di mana ‖F‖ → ∞, integral garis harus diperlakukan sebagai integral tak wajar lim_{ε→0⁺} ∫_{C_ε} F · dr dan dapat divergen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk F(x, y) = ⟨1/x, 0⟩ pada ruas r(t) = ⟨t, 0⟩ dari t = 0 ke t = 1, titik t = 0 adalah singularitas. Integral tak wajarnya lim_{ε→0⁺} ∫_ε^1 (1/t) dt = lim_{ε→0⁺} (−ln ε) = +∞ (divergen). Sebaliknya, F = ⟨1/√x, 0⟩ konvergen ke lim_{ε→0⁺} [2√t]_ε^1 = 2. Latihan: uji kekonvergenan ∫_C ⟨1/x², 0⟩ · dr pada ruas (0, 0) → (2, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas nilai utama Cauchy; bentuk itu di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab B serta integral tak wajar Buku 11 Bab 5. Sumber: Marsden dan Tromba, <em>Vector Calculus</em>, ed. 6, W. H. Freeman (2012), §7.2 integral garis tak wajar; Griffiths, <em>Introduction to Electrodynamics</em>, ed. 4, Cambridge University Press (2017), §1.3.1 perlakuan singularitas pada lintasan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima hasil berhingga dari integral yang sebenarnya menyimpang.</p>

  </details>

  <details>
  <summary><h3>D. Diskontinuitas satu titik di tengah lintasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai dampak diskontinuitas titik, lalu menghitung bagian yang masih sah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai medan yang melompat di satu titik</li>
    <li>Dampak pada hasil integral</li>
    <li>Contoh medan yang diubah di satu titik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perubahan nilai medan pada satu titik tidak mengubah hasil integral karena satu titik tidak berpengaruh pada integral. Keadaan itu berbeda dari singularitas yang membuat medan tak terdefinisi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perubahan nilai medan F pada sejumlah berhingga titik (diskontinuitas terhapuskan/loncat terbatas) tidak mengubah nilai ∫_C F · dr, karena himpunan berhingga titik berukuran nol pada selang [a, b].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: definisikan F(x, y) = ⟨3x, 0⟩ untuk x ≠ 1 dan F(1, 0) = ⟨99, 0⟩ pada ruas r(t) = ⟨t, 0⟩, 0 ≤ t ≤ 2. Nilai integralnya tetap ∫_0^1 3t dt + ∫_1^2 3t dt = [3t²/2]_0^2 = 6, sama persis tanpa lonjakan di x = 1. Latihan: hitung ∫_C F · dr jika F = ⟨2, 0⟩ pada [0, 3] kecuali F(1, 0) = ⟨−50, 0⟩ dan F(2, 0) = ⟨100, 0⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perubahan pada seluruh ruas; bentuk itu termasuk singularitas garis.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab C Bab 3. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.2 kekontinuan sepotong-sepotong; Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.2 diskontinuitas berhingga.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap satu titik yang diubah membalik seluruh hasil integral.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: diskontinuitas sepanjang garis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani diskontinuitas garis, lalu memutuskan pemecahan lintasannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Medan yang tak terdefinisi pada satu garis</li>
    <li>Pemecahan lintasan di garis itu</li>
    <li>Contoh medan sepotong yang terputus di x = 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan yang tak terdefinisi sepanjang garis membuat lintasan yang memotong garis itu harus dipecah. Bagian lintasan di kedua sisi garis dihitung terpisah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika F mengalami diskontinuitas sepanjang garis batas (misalnya x = c) yang dipotong lintasan C pada titik potong t_0, pecah integral pada t_0: ∫_a^b = ∫_a^{t_0} + ∫_{t_0}^b; jika C berimpit dengan garis diskontinuitas, pilih batas sepihak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan F(x, y) = ⟨2, 0⟩ untuk x &lt; 1 dan ⟨5, 0⟩ untuk x ≥ 1 sepanjang ruas r(t) = ⟨t, 0⟩, 0 ≤ t ≤ 3 memotong garis x = 1 di t_0 = 1. Integralnya dipecah: ∫_0^1 2 dt + ∫_1^3 5 dt = 2 + 10 = 12. Latihan: hitung ∫_C F · dr dari (0, 0) ke (2, 2) sepanjang y = x untuk F = ⟨y, 0⟩ bila x &lt; 1 dan F = ⟨0, 3x⟩ bila x &gt; 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan dengan himpunan singular yang rumit; contoh memakai satu garis lurus.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian kontinuitas. Sumber: Marsden dan Tromba, <em>Vector Calculus</em>, ed. 6, W. H. Freeman (2012), §7.2 medan terdefinisi sepotong-sepotong; Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.2 aditivitas domain potong.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung lintasan yang memotong garis singular sebagai satu integral.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Aplikasi Teknik: Memilih Lintasan yang Paling Sederhana</h2></summary>

<p><strong>Batas bab:</strong> Tanpa penggantian lintasan pada medan nonkonservatif; penggantian itu hanya sah bila medannya bebas lintasan.</p>

<p><strong>Catatan:</strong> Bab ini melatih memilih lintasan parametrik paling ringan tanpa mengubah hasil permasalahan yang sah.</p>

  <details>
  <summary><h3>A. Kriteria lintasan yang ringan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai kandidat lintasan, lalu memilih yang paling mudah dihitung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameterisasi linear sebagai pilihan pertama</li>
    <li>Kesederhanaan turunan parameter</li>
    <li>Contoh dua kandidat lintasan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lintasan paling ringan memiliki parameterisasi sederhana dengan turunan yang mudah dihitung. Ruas lurus dengan parameter linear biasanya menjadi pilihan pertama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih parameterisasi atau lintasan yang membuat komponen x′(t) atau y′(t) bernilai 0 pada sebagian segmen (misalnya ruas sejajar sumbu koordinat) sehingga bentuk P dx + Q dy tereduksi menjadi satu suku per segmen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menghitung integral medan bebas lintasan F(x, y) = ⟨2x + y, x + 3y²⟩ dari (0, 0) ke (2, 3). Alih-alih memakai kurva rumit r(t) = ⟨2t, 3t²⟩, pilih lintasan patah (0,0)→(2,0)→(2,3): pada segmen mendatar (dy = 0), ∫_0^2 2x dx = 4; pada segmen tegak (dx = 0), ∫_0^3 (2 + 3y²) dy = 6 + 27 = 33, total 37. Latihan: gunakan dua ruas sejajar sumbu untuk menghitung integral F = ⟨3x²y, x³⟩ dari (0, 0) ke (1, 4).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan lintasan yang mengubah nilai integral; lintasan pengganti hanya dipakai bila sah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai penilaian Bab 3 dan parameterisasi Buku 21 Bab 1. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.3 pemilihan lintasan sederhana; Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.3 strategi lintasan patah sejajar sumbu.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih lintasan lengkung hanya karena tampak lebih pendek di sketsa.</p>

  </details>

  <details>
  <summary><h3>B. Syarat sahnya penggantian lintasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa syarat, lalu menolak penggantian yang tidak sah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggantian hanya sah pada medan bebas lintasan</li>
    <li>Ujung yang tetap</li>
    <li>Contoh medan pegas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penggantian lintasan hanya mengubah bentuk hitung bila medannya bebas lintasan. Pada medan nonkonservatif, penggantian itu mengubah hasil sehingga tidak sah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Penggantian lintasan C_1 menjadi C_2 dengan ujung sama hanya sah jika F bebas lintasan (konservatif pada domain memuat kedua kurva); pada medan nonkonservatif (∂Q/∂x ≠ ∂P/∂y), penggantian lintasan mengubah hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk medan nonkonservatif F = ⟨y³, 0⟩ dari (0, 0) ke (1, 1), ruas lurus r(t) = ⟨t, t⟩ memberi ∫_0^1 t³ dt = 1/4, sedangkan lintasan patah (0,0)→(1,0)→(1,1) memberi ∫_0^1 0 dx + ∫_0^1 0 dy = 0 ≠ 1/4! Penggantian lintasan tidak sah di sini. Latihan: periksa apakah lintasan untuk F = ⟨e^x cos y, −e^x sin y⟩ boleh diganti dari busur ke dua ruas lurus.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bukti bebas lintasan; syaratnya dipakai dari Buku 25 Bab 2.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan bebas lintasan Bab 5. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.3 syarat sah penggantian lintasan; Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.3 uji ketergantungan lintasan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti lintasan pada medan nonkonservatif sehingga hasilnya berubah.</p>

  </details>

  <details>
  <summary><h3>C. Penggantian lintasan bersegmen menjadi satu ruas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyederhanakan lintasan, lalu menghitung kerja dengan satu integral.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggabungan segmen pada medan tetap</li>
    <li>Satu integral menggantikan beberapa segmen</li>
    <li>Contoh lintasan huruf L</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada medan tetap atau medan bebas lintasan, lintasan bersegmen dapat diganti satu ruas lurus. Cara itu memangkas perhitungan menjadi satu integral.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk medan tetap atau medan konservatif pada domain cembung, lintasan poligonal n segmen dari A ke B dapat diganti langsung oleh satu ruas lurus r(t) = (1 − t)A + tB, 0 ≤ t ≤ 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan konservatif F(x, y) = ⟨2xy, x²⟩ bergerak melalui 4 segmen dari (0, 0) → (1, 2) → (3, 1) → (2, 4) → (2, 2). Karena ∂Q/∂x = 2x = ∂P/∂y di seluruh ℝ², cukup hitung pada satu ruas langsung r(t) = ⟨2t, 2t⟩ (0 ≤ t ≤ 1): ∫_0^1 [2(2t)(2t)·2 + 4t²·2] dt = ∫_0^1 24t² dt = 8. Latihan: ganti lintasan 3 segmen (1, 0) → (2, 3) → (4, 1) → (3, 0) menjadi satu ruas lurus untuk F = ⟨y, x⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas lintasan yang tidak dapat digabung karena memotong singularitas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan medan tetap Bab 4. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.3 reduksi lintasan bersegmen; Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.3 kebebasan lintasan di ℝ².</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan segmen pada medan nonkonservatif sehingga hasilnya terlalu kecil.</p>

  </details>

  <details>
  <summary><h3>D. Pemilihan parameter pada lingkaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih parameter lingkaran, lalu menghitung integral tanpa kekeliruan arah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameter sudut berlawanan jarum jam</li>
    <li>Turunan parameter yang sederhana</li>
    <li>Contoh lingkaran berpusat (1, 2) berjari-jari 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lingkaran paling mudah diparameterisasi dengan sudut yang bertambah berlawanan jarum jam. Pemilihan itu membuat turunan parameternya sederhana dan arahnya sesuai baku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk lingkaran berpusat (h, k) dan jari-jari R, gunakan r(t) = ⟨h + R cos t, k + R sin t⟩ (0 ≤ t ≤ 2π) agar ‖r(t) − (h, k)‖ = R dan r′(t) = ⟨−R sin t, R cos t⟩ bebas akar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: evaluasi integral F = ⟨−(y − 2), x − 1⟩ pada lingkaran (x − 1)² + (y − 2)² = 9. Dengan r(t) = ⟨1 + 3 cos t, 2 + 3 sin t⟩ dan r′(t) = ⟨−3 sin t, 3 cos t⟩, integrannya menjadi (−3 sin t)(−3 sin t) + (3 cos t)(3 cos t) = 9, sehingga hasilnya ∫_0^{2π} 9 dt = 18π (tanpa akar sama sekali!). Latihan: parameterisasi lingkaran (x + 2)² + y² = 16 dan hitung ∮_C ⟨y, −(x + 2)⟩ · dr.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas parameterisasi elips terotasi atau kurva tingkat implisit umum; contoh hanya memakai lingkaran berjari-jari tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab A Bab 8. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.2 parameterisasi lingkaran bergeser; Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.2 efisiensi koordinat polar pada kurva.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai parameter sudut yang menurun, sehingga tanda hasilnya terbalik.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: lintasan sederhana yang melewati singularitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa lintasan sederhana, lalu menolaknya bila melewati singularitas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesederhanaan yang menutupi masalah</li>
    <li>Pemeriksaan titik singular</li>
    <li>Contoh ruas lurus melalui titik asal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lintasan paling sederhana belum tentu sah bila melewati titik singular medan. Pemeriksaan singularitas harus dijalankan sebelum lintasan dipakai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat mengganti lintasan C_1 dengan C_2 pada medan yang memiliki singularitas di S, kedua lintasan harus dapat dideformasikan satu sama lain tanpa melewati S (homotopik di domain tanpa S).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada medan vorteks F = ⟨−y, x⟩ / (x² + y²) yang singular di (0, 0), meski ∂Q/∂x = ∂P/∂y di ℝ² \ {(0,0)}, lintasan atas C_1: r(t) = ⟨cos t, sin t⟩ (0 ≤ t ≤ π) dari (1, 0) ke (−1, 0) memberi +π, sedangkan lintasan bawah C_2: r(t) = ⟨cos t, −sin t⟩ (0 ≤ t ≤ π) memberi −π ≠ +π karena keduanya mengapit titik singular (0, 0). Latihan: bandingkan integral F pada lintasan lurus (1, 1) → (3, 1) dengan lintasan lengkung yang sama-sama di kuadran I.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas lintasan pengganti yang rumit; contoh memakai busur setengah lingkaran.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian pemilihan lintasan. Sumber: Marsden dan Tromba, <em>Vector Calculus</em>, ed. 6, W. H. Freeman (2012), §8.3 domain tak terhubung sederhana dan singularitas; Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.3 syarat daerah terhubung sederhana.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih lintasan terpendek tanpa memeriksa singularitas medan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Perbandingan Lintasan Berbeda pada Satu Medan</h2></summary>

<p><strong>Batas bab:</strong> Tanpa kesimpulan umum dari dua contoh; simpulan hanya berlaku untuk medan yang diuji.</p>

<p><strong>Catatan:</strong> Bab ini membandingkan hasil integral beberapa lintasan untuk membaca sifat medan secara empiris.</p>

  <details>
  <summary><h3>A. Membandingkan lintasan lurus dan lengkung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dua lintasan, lalu menjelaskan sumber perbedaan hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ruas lurus dan busur</li>
    <li>Perbedaan akibat arah medan</li>
    <li>Contoh F = ⟨x + 2y, 3x⟩ pada lurus dan parabola</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perbedaan hasil antara ruas lurus dan busur berasal dari arah medan sepanjang lintasan. Pada medan nonkonservatif, perbedaan itu tetap ada meski ujungnya sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membandingkan ∫_{C_1} F · dr dan ∫_{C_2} F · dr dari A ke B, susun parameterisasi keduanya dengan batas naik masing-masing, hitung kedua integral terpisah, lalu bandingkan ΔW = W_1 − W_2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk F(x, y) = ⟨x + 2y, 3x⟩ dari (0, 0) ke (2, 2). Pada ruas lurus C_1: r(t) = ⟨t, t⟩ (0 ≤ t ≤ 2), W_1 = ∫_0^2 (3t + 3t) dt = 12. Pada parabola C_2: r(t) = ⟨t, t²/2⟩ (0 ≤ t ≤ 2), r′(t) = ⟨1, t⟩, W_2 = ∫_0^2 [(t + t²)·1 + 3t·t] dt = ∫_0^2 (t + 4t²) dt = 2 + 32/3 = 38/3 ≈ 12,67. Selisih ΔW = −2/3 ≠ 0. Latihan: bandingkan integral F = ⟨y², x²⟩ dari (0, 0) ke (1, 1) melalui (t, t) dan (t, √t).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penyebab aljabar perbedaan itu; sebabnya ada pada Buku 25 Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai penilaian Bab 3 dan pembandingan Bab 5. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.2 perbandingan lintasan lurus dan parabola; Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.2 uji numerik dua kurva.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan kedua lintasan sama karena panjang busurnya sama.</p>

  </details>

  <details>
  <summary><h3>B. Perbandingan beberapa lintasan pada medan bebas lintasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa kesamaan hasil, lalu menjelaskan artinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil sama pada semua lintasan uji</li>
    <li>Hanya bergantung titik ujung</li>
    <li>Contoh F = ⟨2x, 2y⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada medan bebas lintasan, semua lintasan dengan ujung sama memberi hasil yang sama. Kesamaan itu menjadi ciri khas medan semacam ini.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada medan bebas lintasan (F = ∇φ), dua lintasan berbeda dari A ke B selalu menghasilkan nilai sama ∫_{C_1} F · dr = ∫_{C_2} F · dr karena keduanya bernilai φ(B) − φ(A).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan F(x, y) = ⟨3x²y, x³ + 2y⟩ dari (0, 0) ke (1, 2). Pada ruas C_1: r(t) = ⟨t, 2t⟩ (0 ≤ t ≤ 1), W_1 = ∫_0^1 (6t³·1 + (t³ + 4t)·2) dt = ∫_0^1 (8t³ + 8t) dt = 2 + 4 = 6. Pada kurva C_2: r(t) = ⟨t, 2t²⟩ (0 ≤ t ≤ 1), W_2 = ∫_0^1 (6t⁴·1 + (t³ + 4t²)·4t) dt = ∫_0^1 (10t⁴ + 16t³) dt = 2 + 4 = 6. Latihan: verifikasi kesamaan hasil untuk F = ⟨y e^{xy}, x e^{xy}⟩ dari (0, 0) ke (1, 1) melalui dua kurva berbeda.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bukti bebas lintasan; buktinya ada pada Buku 25 Bab 2.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan bebas lintasan Bab 5. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.3 verifikasi kebebasan lintasan; Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.3 perbandingan dua kurva pada medan konservatif.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bebas lintasan hanya dari dua lintasan yang kebetulan sama.</p>

  </details>

  <details>
  <summary><h3>C. Perbandingan hasil pada lintasan tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dua kurva tertutup, lalu membandingkan sirkulasinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua kurva tertutup berbeda</li>
    <li>Perbandingan sirkulasi</li>
    <li>Contoh dua lingkaran berpusat sama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua kurva tertutup pada medan yang sama dapat memberi sirkulasi berbeda bergantung pada besar medan di sepanjang kurvanya. Perbandingan itu memperlihatkan pola ketergantungannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Membalik atau menggeser posisi kurva tertutup C pada medan nonkonservatif dapat mengubah hasil sirkulasi ∮_C F · dr bergantung pada luas bertanda atau posisi daerah yang dilingkupi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hitung sirkulasi F(x, y) = ⟨0, x²⟩ pada persegi satuan C_1 = [0, 1] × [0, 1] dan persegi tergeser C_2 = [1, 2] × [0, 1] (keduanya berlawanan jarum jam). Pada C_1: 0 + ∫_0^1 1² dy + 0 + ∫_1^0 0² dy = 1. Pada C_2: 0 + ∫_0^1 2² dy + 0 + ∫_1^0 1² dy = 4 − 1 = 3. Hasil berbeda karena F bergantung posisi x. Latihan: bandingkan sirkulasi F = ⟨0, x⟩ vs F = ⟨0, x²⟩ pada lingkaran berpusat (0, 0) dan berpusat (2, 0) berjari-jari 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas hubungan sirkulasi dengan luas; hubungan itu ada pada Buku 26 Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan sirkulasi Bab 8. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.2 ketergantungan sirkulasi pada posisi kurva; Marsden dan Tromba, <em>Vector Calculus</em>, ed. 6, W. H. Freeman (2012), §7.2 perbandingan lintasan tertutup.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sirkulasi sama pada semua kurva tertutup medan itu.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan lintasan yang menyimpang dari medan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih lintasan, lalu menjelaskan hasil nol karena arah tegak lurus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lintasan tegak lurus medan</li>
    <li>Hasil nol sebagai pembanding</li>
    <li>Contoh medan radial pada lingkaran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lintasan yang selalu tegak lurus medan memberi hasil nol. Hasil itu dipakai sebagai pembanding untuk lintasan yang sebagian searah medan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Menurut ketaksamaan Cauchy–Schwarz, −‖F‖‖r′‖ ≤ F · r′ ≤ ‖F‖‖r′‖, sehingga untuk lintasan sepanjang L, nilai maksimum integral dicapai saat kurva selalu searah F (T = F/‖F‖).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk medan radial F(x, y) = ⟨x, y⟩ dari (1, 0) ke (3, 0): pada ruas lurus searah medan r(t) = ⟨t, 0⟩ (1 ≤ t ≤ 3), W = ∫_1^3 t dt = 4. Jika menempuh busur setengah lingkaran dari (1, 0) ke (3, 0) dengan r(t) = ⟨2 − cos t, sin t⟩ (0 ≤ t ≤ π), r′(t) = ⟨sin t, cos t⟩, ∫_0^π [(2 − cos t)sin t + sin t cos t] dt = ∫_0^π 2 sin t dt = 4 (tetap 4 karena F radial konservatif). Sebagai pembanding arah tegak lurus, pada lingkaran penuh r(t) = ⟨cos t, sin t⟩ (0 ≤ t ≤ 2π), F(r(t)) · r′(t) = (cos t)(−sin t) + (sin t)(cos t) = 0 sehingga ∫_C F · dr = 0. Sebaliknya, untuk F = ⟨1, y⟩ pada (0, 0) → (2, 0), ruas lurus memberi 2 sedangkan lengkung y = sin(πx/2) memberi ∫_0^2 [1 + (π/2)sin(πx/2)cos(πx/2)] dx = 2 + 0 = 2; jika F = ⟨1 + y², 0⟩, ruas lurus memberi 2 sedangkan parabola y = x(2 − x) memberi ∫_0^2 (1 + x²(2 − x)²) dx = 2 + 16/15 = 46/15. Latihan: bandingkan F = ⟨1 + y, 0⟩ pada y = 0 vs y = x(1 − x) dari (0, 0) ke (1, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas lintasan yang tegak lurus hanya di sebagian titik; bentuk itu dipecah per bagian.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan medan radial Buku 22 Bab 13. Sumber: Marsden dan Tromba, <em>Vector Calculus</em>, ed. 6, W. H. Freeman (2012), §7.2 estimasi dan penyimpangan lintasan; Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.2 komponen tangensial medan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan hasil nol karena medan lemah, padahal arahnya tegak lurus.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: kesimpulan dari dua contoh yang menyesatkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali jebakan reparameterisasi berjejak sama, lalu menguji kurva dengan jejak geometris berbeda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua parameterisasi dengan jejak geometris identik</li>
    <li>Perbedaan jejak vs perbedaan laju tempuh</li>
    <li>Contoh F = ⟨y², x²⟩ pada garis vs parabola</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua parameterisasi berbeda dapat menelusuri jejak geometris yang sama persis sehingga nilainya pasti identik, meski medannya bergantung lintasan. Pengujian yang sah menuntut kurva dengan jejak geometris berbeda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika r_2(u) = r_1(φ(u)) dengan φ monoton naik pada selang yang sama, maka ∫_{C_2} F · dr = ∫_{C_1} F · dr untuk setiap medan F; untuk menguji ketergantungan lintasan, pilih r_3 yang himpunan titiknya berbeda dari C_1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada F(x, y) = ⟨y², x²⟩, r_1(t) = ⟨t, t⟩ memberi ∫_0^1 2t² dt = 2/3, dan r_2(t) = ⟨t², t²⟩ memberi hasil sama 2/3 karena jejak geometrisnya identik! Lintasan berbeda r_3(t) = ⟨t, t²⟩ memberi ∫_0^1 (t⁴ + t²·2t) dt = 1/5 + 1/2 = 7/10 ≠ 2/3. Latihan: buktikan F = ⟨y, x²⟩ tidak bebas lintasan dengan mencari dua kurva berjejak berbeda dari (0, 0) ke (1, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas jumlah lintasan uji yang memadai; contoh memakai tiga lintasan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian perbandingan lintasan. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.3 syarat cukup vs perlu kebebasan lintasan; Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.3 jebakan sampel lintasan terbatas.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira dua rumus parameterisasi berbeda otomatis mewakili dua lintasan geometris yang berlainan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Kesalahan Umum Integral Garis Medan Vektor</h2></summary>

<p><strong>Batas bab:</strong> Tanpa daftar kesalahan pada teorema Green dan Stokes; daftar itu ada pada Buku 26 dan Buku 27.</p>

<p><strong>Catatan:</strong> Bab ini menghimpun kesalahan seperti orientasi terbalik dan lupa mengalikan turunan parameter.</p>

  <details>
  <summary><h3>A. Lupa mengganti dr dengan turunan parameter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali unsur yang hilang, lalu memperbaiki penulisannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>dr harus diganti r′(t) dt</li>
    <li>Gejala hasil yang berdimensi salah</li>
    <li>Contoh medan ⟨x, y⟩ pada ruas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan tersering adalah menulis F · dr lalu mengintegralkan F terhadap t tanpa mengganti dr. Akibatnya hasilnya kehilangan satu pangkat parameter dan satuannya tidak sesuai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan pernah mengintegralkan F(r(t)) terhadap dt tanpa mengalikan titik dengan r′(t): ∫_C F · dr = ∫_a^b F(r(t)) · r′(t) dt ≠ ∫_a^b F(r(t)) dt.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hitung ∫_C ⟨3x, 2y⟩ · dr pada r(t) = ⟨t², t⟩, 0 ≤ t ≤ 1. Cara benar: r′(t) = ⟨2t, 1⟩, sehingga ∫_0^1 ⟨3t², 2t⟩ · ⟨2t, 1⟩ dt = ∫_0^1 (6t³ + 2t) dt = 3/2 + 1 = 5/2. Kesalahan umum melupakan r′(t) (atau menganggap dr = ⟨1, 1⟩ dt) menghasilkan ∫_0^1 (3t² + 2t) dt = 1 + 1 = 2 (salah!). Latihan: temukan dan perbaiki galat jika seseorang menghitung ∫_C ⟨y, x²⟩ · dr pada r(t) = ⟨2t, t³⟩, 0 ≤ t ≤ 1, dengan ⟨1, 1⟩ sebagai pengganti r′(t).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kesalahan notasi diferensial pada bentuk P dx + Q dy; bentuk itu diperiksa sebagai pembanding.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai penilaian Bab 3 dan aturan rantai Buku 10 Bab 2. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.2 evaluasi tepat faktor r′(t); Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.2 kekeliruan lazim diferensial dr.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengintegralkan komponen medan langsung terhadap t tanpa turunan parameternya.</p>

  </details>

  <details>
  <summary><h3>B. Orientasi terbalik pada batas parameter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa arah tempuh, lalu memperbaiki batas parameternya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas sudut yang membalik arah gerak</li>
    <li>Tanda hasil yang terbalik pada busur</li>
    <li>Contoh busur kuadran I dari (0, 2) ke (2, 0)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas parameter yang tidak sesuai arah tempuh membalik tanda hasil. Pemeriksaan arah titik ujungnya menangkap kesalahan itu sebelum integral dihitung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan batas [a, b] memetakan r(a) ke titik awal dan r(b) ke titik akhir; jika t bertambah justru mengarah dari akhir ke awal, balik batas menjadi ∫_b^a atau ubah parameterisasi menjadi r_baru(u) = r(a + b − u).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hitung ∫_C ⟨−y, x⟩ · dr sepanjang busur lingkaran x² + y² = 4 di kuadran I searah jarum jam dari A(0, 2) ke B(2, 0). Parameterisasi searah gerak: r(t) = ⟨2 sin t, 2 cos t⟩ (0 ≤ t ≤ π/2) memberi r′(t) = ⟨2 cos t, −2 sin t⟩, F(r(t)) = ⟨−2 cos t, 2 sin t⟩, sehingga F(r(t)) · r′(t) = −4(cos² t + sin² t) = −4 dan ∫_0^{π/2} (−4) dt = −2π. Jika keliru memakai parameterisasi berlawanan arah jarum jam r(t) = ⟨2 cos t, 2 sin t⟩ dengan batas naik 0 ≤ t ≤ π/2, arahnya berbalik dari (2, 0) ke (0, 2) dan hasilnya +2π (tanda terbalik). Latihan: hitung ∫_C ⟨x, y⟩ · dr sepanjang parabola y = x² dari (2, 4) ke (−1, 1) dengan parameterisasi r(t) = ⟨2 − 3t, (2 − 3t)²⟩ untuk 0 ≤ t ≤ 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas orientasi pada permukaan; aturan itu ada pada Buku 27 Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai orientasi Bab 9 dan penilaian Bab 3. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.2 pemeriksaan arah batas parameter; Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.2 orientasi titik awal dan akhir.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai parameterisasi sudut baku 0 sampai π/2 berlawanan jarum jam untuk semua busur meski arah tempuhnya searah jarum jam.</p>

  </details>

  <details>
  <summary><h3>C. Menukar komponen P dan Q</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa pasangan komponen, lalu memperbaiki hasil kali titiknya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pasangan dx dengan P</li>
    <li>Pasangan dy dengan Q</li>
    <li>Contoh medan ⟨x, 2y⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk P dx + Q dy menuntut pasangan yang tetap antara komponen dan diferensialnya. Menukar pasangan itu mengubah hasil integral meski bentuk medannya sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada bentuk ∫_C P dx + Q dy, selalu pasangkan komponen pertama P dengan dx = x′(t) dt dan komponen kedua Q dengan dy = y′(t) dt: jangan menukar menjadi P dy + Q dx.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk F = ⟨x², 3y⟩ pada r(t) = ⟨t, t²⟩, 0 ≤ t ≤ 1 (dx = dt, dy = 2t dt): bentuk benar ∫_0^1 (t²·1 + 3t²·2t) dt = 1/3 + 3/2 = 11/6. Jika keliru menukar P dan Q (menghitung ∫_0^1 (t²·2t + 3t²·1) dt), hasilnya 1/2 + 1 = 3/2 (salah!). Latihan: evaluasi dengan benar ∫_C (2y dx − x² dy) pada r(t) = ⟨t³, t⟩, 0 ≤ t ≤ 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kesalahan pada medan ruang; bentuk tiga komponen diperiksa pada Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan hasil kali titik Buku 22 Bab 2. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.2 pencocokan P dx + Q dy; Marsden dan Tromba, <em>Vector Calculus</em>, ed. 6, W. H. Freeman (2012), §7.2 pasangan komponen diferensial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan kedua komponen tanpa memperhatikan pasangan diferensialnya.</p>

  </details>

  <details>
  <summary><h3>D. Menganggap hasil integral selalu positif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan tanda, lalu mempertahankan tanda hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kerja negatif yang sah</li>
    <li>Sirkulasi bertanda</li>
    <li>Contoh gaya hambat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil integral medan dapat negatif dan tanda itu bagian dari jawaban. Membuang tanda membuat tafsiran arah kerja menjadi salah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Integral garis medan vektor ∫_C F · dr bernilai bertanda (bisa negatif atau nol bila F berlawanan atau tegak lurus r′(t)); jangan memakai |F · r′(t)| atau ‖F‖‖r′(t)‖ yang khusus untuk kelajuan/integral skalar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan gaya F = ⟨−5, 2⟩ N bekerja sepanjang perpindahan r(t) = ⟨4t, t⟩ m (0 ≤ t ≤ 1). Hasil benar: ∫_0^1 (−20 + 2) dt = −18 J (gaya menghambat gerak). Kesalahan memakai besar vektor ‖F‖‖Δr‖ = √29 · √17 ≈ 22,20 J membuang informasi arah θ &gt; 90°. Latihan: hitung kerja sebenarnya dari F = ⟨−3x, 1⟩ pada r(t) = ⟨t, 2t⟩, 0 ≤ t ≤ 2, dan jelaskan mengapa hasilnya negatif.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas nilai mutlak hasil; nilai mutlak hanya dipakai untuk besar kerja.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai tafsir tanda Bab 1 dan kerja negatif Bab 2. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.2 tanda hasil kerja dan sirkulasi; Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.2 beda F · dr dengan ‖F‖ ds.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan hasil sebagai nilai mutlak sehingga arah kerja hilang.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: dua kesalahan yang saling menghapus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa kesalahan berganda, lalu memakai pemeriksaan titik ujung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan tanda berpasangan</li>
    <li>Pemeriksaan dengan medan tetap</li>
    <li>Contoh lintasan bersegmen</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan tanda pada dua segmen dapat saling menghapus sehingga hasil akhirnya tampak benar. Pemeriksaan dengan medan tetap atau perhitungan per segmen memunculkannya kembali.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu periksa setiap langkah secara terpisah (arah r(t), komponen F, dan tanda r′(t)) karena dua kesalahan tanda sekaligus (misalnya membalik batas sekaligus membalik tanda dot product) menghasilkan nilai akhir yang kebetulan benar untuk kasus khusus tetapi gagal pada soal umum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menghitung ∫_C ⟨x, 0⟩ · dr dari (2, 0) ke (0, 0). Kesalahan ganda: memakai batas salah 0 → 2 (membalik tanda −1) DAN salah tanda F = ⟨−x, 0⟩ (membalik tanda −1 lagi) memberi ∫_0^2 (−x) dx = −2, kebetulan sama dengan hasil benar ∫_2^0 x dx = −2! Namun pada lintasan (2, 1) → (0, 1) dengan F = ⟨x, y⟩, kesalahan ganda itu akan gagal bila y ≠ 0. Latihan: periksa langkah demi langkah perhitungan ∫_C ⟨y, −x⟩ · dr dari (0, 1) ke (1, 0) untuk mendeteksi dua galat yang saling menghapus.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan otomatis; pemeriksaan dilakukan manual per segmen.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian kesalahan umum. Sumber: Marsden dan Tromba, <em>Vector Calculus</em>, ed. 6, W. H. Freeman (2012), §7.2 audit langkah demi langkah; Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.2 verifikasi konsistensi tanda.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima hasil akhir karena tampak wajar, padahal segmennya bertanda salah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan Terpadu Kerja dan Integral Garis Vektor</h2></summary>

<p><strong>Batas bab:</strong> Tanpa latihan pada medan konservatif; latihannya ada pada Buku 25 Bab 7.</p>

<p><strong>Catatan:</strong> Bab ini menggabungkan berbagai bentuk kurva dan medan dalam satu rangkaian latihan.</p>

  <details>
  <summary><h3>A. Latihan pada ruas lurus dan medan polinomial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung integral ruas lurus, lalu memeriksanya dengan parameterisasi linear.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameterisasi linear sederhana</li>
    <li>Medan polinomial berpangkat rendah</li>
    <li>Contoh F = ⟨x², x y⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ruas lurus dengan parameterisasi linear memberi turunan tetap sehingga perhitungannya ringkas. Medan polinomial berpangkat rendah menjadi latihan pemanasan yang tepat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada ruas lurus dari A(x_1, y_1) ke B(x_2, y_2), gunakan r(t) = ⟨x_1 + (x_2 − x_1)t, y_1 + (y_2 − y_1)t⟩ (0 ≤ t ≤ 1) sehingga F(r(t)) · r′(t) menjadi polinomial satu peubah t.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hitung ∫_C ⟨3x² − y, 2xy⟩ · dr dari A(1, 0) ke B(3, 4). Parameterisasi: r(t) = ⟨1 + 2t, 4t⟩, r′(t) = ⟨2, 4⟩, 0 ≤ t ≤ 1. Integran: [3(1 + 2t)² − 4t](2) + 2(1 + 2t)(4t)(4) = 2(3 + 8t + 12t²) + 32t + 64t² = 6 + 48t + 88t². Hasil: ∫_0^1 (6 + 48t + 88t²) dt = 6 + 24 + 88/3 = 178/3. Latihan: hitung ∫_C ⟨x³ + y, x − y²⟩ · dr pada ruas dari (0, 2) ke (2, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan berpangkat tinggi; latihan dibatasi derajat dua.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai penilaian Bab 3 dan ruas lurus Bab 4. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.2 latihan ruas lurus dan polinomial; Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.2 evaluasi polinomial parametrik.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung turunan parameter sebagai ⟨1, 0⟩ untuk lintasan miring.</p>

  </details>

  <details>
  <summary><h3>B. Latihan pada lingkaran dan busur</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung integral pada busur, lalu memeriksa arah putarnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameterisasi sudut</li>
    <li>Batas busur yang sesuai arah</li>
    <li>Contoh F = ⟨x²y, −xy²⟩ pada seperempat busur</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Busur lingkaran dihitung dengan parameter sudut dan batas yang sesuai arahnya. Pemeriksaan arah memastikan tanda hasil sesuai orientasi soal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada busur lingkaran berjari-jari R dan sudut α ≤ t ≤ β, gunakan r(t) = ⟨R cos t, R sin t⟩, r′(t) = ⟨−R sin t, R cos t⟩, lalu sederhanakan identitas trigonometri (cos² t + sin² t = 1, sin 2t = 2 sin t cos t).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hitung ∫_C ⟨x²y, −x y²⟩ · dr pada seperempat lingkaran r(t) = ⟨2 cos t, 2 sin t⟩, 0 ≤ t ≤ π/2. Dengan r′(t) = ⟨−2 sin t, 2 cos t⟩, integran = (8 cos² t sin t)(−2 sin t) + (−8 cos t sin² t)(2 cos t) = −32 cos² t sin² t = −8 sin²(2t) = −4(1 − cos 4t). Integrasinya: ∫_0^{π/2} (−4 + 4 cos 4t) dt = −2π + 0 = −2π. Latihan: evaluasi ∫_C ⟨x + y², x² − y⟩ · dr pada setengah lingkaran atas berjari-jari 3 berlawanan jarum jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas busur yang tidak berpusat di asal; bentuk itu dipakai pada latihan berikutnya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan sirkulasi Bab 8. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.2 latihan busur lingkaran; Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.2 integrasi trigonometri pada kurva.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai batas 0 sampai 2π untuk busur seperempat lingkaran.</p>

  </details>

  <details>
  <summary><h3>C. Latihan pada kurva grafik fungsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung integral pada kurva grafik, lalu memakai parameter x.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameter x dan turunan y</li>
    <li>Batas x yang sesuai</li>
    <li>Contoh F = ⟨y, e^{x²}⟩ pada parabola</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kurva berbentuk grafik fungsi paling mudah diparameterisasi dengan x sebagai parameter. Turunan y terhadap x masuk ke komponen kedua hasil kali titik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk kurva grafik fungsi eksplisit y = g(x) dengan x dari a ke b (a &lt; b), gunakan parameterisasi alami r(x) = ⟨x, g(x)⟩ dan r′(x) = ⟨1, g′(x)⟩ sehingga ∫_C F · dr = ∫_a^b [P(x, g(x)) + Q(x, g(x)) g′(x)] dx.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hitung ∫_C ⟨y, e^{x²}⟩ · dr sepanjang y = x² dari x = 0 ke x = 1. Diperoleh r(x) = ⟨x, x²⟩, r′(x) = ⟨1, 2x⟩, sehingga ∫_0^1 (x² + 2x e^{x²}) dx = [x³/3 + e^{x²}]_0^1 = 1/3 + e − 1 = e − 2/3. Latihan: evaluasi ∫_C ⟨3y, x²⟩ · dr sepanjang y = x³ dari (0, 0) ke (2, 8).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kurva yang berbalik arah terhadap x; kurva pada latihan selalu fungsi x.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan kurva grafik Buku 21 Bab 1. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.2 parameterisasi grafik y = g(x); Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.2 integral garis pada grafik fungsi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai dx = dt pada parameter x sehingga komponen kedua hilang.</p>

  </details>

  <details>
  <summary><h3>D. Latihan pada kurva ruang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung integral kurva ruang, lalu memeriksa ketiga komponennya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameterisasi ruang</li>
    <li>Tiga suku hasil kali titik</li>
    <li>Contoh heliks</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kurva ruang menuntut tiga suku hasil kali titik yang diperiksa satu per satu. Pemeriksaan itu menangkap komponen yang terlewat sebelum integral dihitung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada kurva ruang r(t) = ⟨x(t), y(t), z(t)⟩, susun hasil kali titik tiga komponen F(r(t)) · r′(t) = P x′(t) + Q y′(t) + R z′(t) lalu integralkan terhadap t pada [a, b].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hitung ∫_C ⟨z, −y, 2x⟩ · dr sepanjang kurva ruang terpilin r(t) = ⟨t, t², t³⟩, 0 ≤ t ≤ 1. Dengan r′(t) = ⟨1, 2t, 3t²⟩ dan F(r(t)) = ⟨t³, −t², 2t⟩, diperoleh integran = t³(1) + (−t²)(2t) + 2t(3t²) = t³ − 2t³ + 6t³ = 5t³. Hasilnya: ∫_0^1 5t³ dt = 5/4. Latihan: hitung ∫_C ⟨y z, x z, x y⟩ · dr sepanjang r(t) = ⟨t, 2t, t²⟩ untuk 0 ≤ t ≤ 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kurva ruang dengan parameterisasi tidak halus; kurva pada latihan selalu halus.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan kurva ruang Buku 21 Bab 2. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.2 latihan kurva ruang ℝ³; Marsden dan Tromba, <em>Vector Calculus</em>, ed. 6, W. H. Freeman (2012), §7.2 integral garis tiga dimensi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung dua suku saja sehingga sebagian hasilnya hilang.</p>

  </details>

  <details>
  <summary><h3>E. Latihan lintasan bersegmen dan pemeriksaan akhir</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung lintasan bersegmen, lalu memeriksa hasil dengan medan tetap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penjumlahan kerja per segmen</li>
    <li>Pemeriksaan dengan medan tetap</li>
    <li>Contoh lintasan tiga segmen</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lintasan bersegmen dihitung per segmen lalu dijumlahkan. Pemeriksaan dengan medan tetap yang sama memastikan tanda tiap segmen benar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada lintasan bersegmen C = C_1 + C_2 + … + C_m, hitung ∫_{C_k} F · dr untuk tiap segmen secara terpisah, jumlahkan hasilnya, lalu periksa tanda dan orde besar setiap segmen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hitung ∫_C ⟨x − y, x + y⟩ · dr sepanjang C_1: ruas (0, 0) → (2, 0) dilanjutkan C_2: busur r(t) = ⟨2 cos t, 2 sin t⟩ dari t = 0 ke t = π/2. Pada C_1 (y = 0, 0 ≤ x ≤ 2): ∫_0^2 x dx = 2. Pada C_2: F(r(t)) · r′(t) = (2 cos t − 2 sin t)(−2 sin t) + (2 cos t + 2 sin t)(2 cos t) = 4(sin² t + cos² t) = 4, sehingga ∫_0^{π/2} 4 dt = 2π. Total = 2 + 2π ≈ 8,28. Latihan: hitung integral F = ⟨2y, x²⟩ pada ruas (0, 0) → (1, 0) dilanjutkan ruas (1, 0) → (1, 3).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas lintasan dengan segmen lengkung di tengah; contoh memakai segmen lurus.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian latihan. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.2 latihan lintasan majemuk; Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.2 verifikasi lintasan bersegmen.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan hasil segmen tanpa memeriksa tanda arahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Pendahuluan Hubungan dengan Teorema Green</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pernyataan teorema Green dan syaratnya; keduanya menjadi isi Buku 26 Bab 1.</p>

<p><strong>Catatan:</strong> Bab ini mengaitkan integral garis tertutup dengan teorema Green yang dibahas di Buku 26.</p>

  <details>
  <summary><h3>A. Dugaan hubungan garis dan daerah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengamati hubungan, lalu menjelaskan kecurigaan yang muncul dari dua hitungan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sirkulasi lingkaran dan luasnya</li>
    <li>Hasil yang sebanding luas</li>
    <li>Contoh lingkaran berjari-jari R</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sirkulasi medan putar tegar pada lingkaran sebanding dengan luas daerah di dalamnya. Pengamatan itu memunculkan dugaan bahwa integral garis tertutup dapat dihitung melalui integral lipat dua.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan sirkulasi ∮_C F · dr pada kurva tertutup berorientasi positif C = ∂D dengan besaran yang terakumulasi di daerah interior D: untuk medan putar seragam F = ⟨−ay, bx⟩ pada cakram berjari-jari R, ∮_C F · dr = (a + b) πR² = (a + b) Luas(D).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk F(x, y) = ⟨−3y, 5x⟩ pada lingkaran r(t) = ⟨R cos t, R sin t⟩ (0 ≤ t ≤ 2π), ∮_C F · dr = ∫_0^{2π} (3R² sin² t + 5R² cos² t) dt = 8πR² = 8 · (πR²). Perbandingan ini memunculkan dugaan bahwa sirkulasi batas berhubungan langsung dengan integral lipat dua di dalam daerah D. Latihan: hitung ∮_C ⟨−y, 4x⟩ · dr pada lingkaran berjari-jari R = 3 dan nyatakan sebagai kelipatan luas cakram.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membuktikan hubungan itu; pembuktiannya ada pada Buku 26 Bab 2.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai sirkulasi Bab 8 dan luas daerah Buku 20 Bab 2. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.4 pengantar teorema Green; Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.4 intuisi sirkulasi dan daerah.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sirkulasi selalu dua kali luas, padahal faktor itu bergantung medan.</p>

  </details>

  <details>
  <summary><h3>B. Peran turunan silang pada dugaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan dugaan dengan turunan silang, lalu menjelaskan peran selisih Q_x − P_y.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selisih turunan silang</li>
    <li>Kaitannya dengan hasil sirkulasi</li>
    <li>Contoh medan putar tegar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dugaan hubungan garis dan daerah memuat selisih turunan silang Q_x − P_y sebagai pengganti medan. Untuk medan putar tegar, selisih itu tetap sehingga hasilnya sebanding luas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Turunan silang (komponen-z rotasi/curl 2D) didefinisikan sebagai (∂Q/∂x − ∂P/∂y); dalam hubungan garis–daerah, sirkulasi pada batas C diharapkan sama dengan ∬_D (∂Q/∂x − ∂P/∂y) dA.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk F(x, y) = ⟨−y³, x³ + 2x⟩, turunan silangnya adalah ∂Q/∂x − ∂P/∂y = (3x² + 2) − (−3y²) = 3(x² + y²) + 2. Pada lingkaran satuan r(t) = ⟨cos t, sin t⟩, integral garisnya ∫_0^{2π} (sin⁴ t + cos⁴ t + 2 cos² t) dt = 2π(3/4) + 2π = 7π/2, yang tepat sama dengan ∬_{x²+y²≤1} (3r² + 2) r dr dθ = 2π[3r⁴/4 + r²]_0^1 = 7π/2. Latihan: hitung ∂Q/∂x − ∂P/∂y untuk F = ⟨x²y, 4xy²⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bentuk umum teorema; bentuknya ada pada Buku 26 Bab 1.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan turunan parsial Buku 23 Bab 1. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.4 peran turunan silang Q_x − P_y; Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.4 sirkulasi per satuan luas.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai jumlah turunan silang sebagai pengganti selisihnya.</p>

  </details>

  <details>
  <summary><h3>C. Pemeriksaan dugaan pada daerah persegi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji dugaan, lalu menghitung kedua sisi untuk daerah persegi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sisi garis pada keliling persegi</li>
    <li>Sisi luas pada daerah persegi</li>
    <li>Contoh persegi satuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dugaan hubungan garis dan daerah diuji pada persegi dengan menghitung kedua sisinya. Kesamaan hasil pada bentuk sederhana itu memperkuat dugaan sebelum teoremanya dibuktikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi dugaan Green pada persegi panjang D = [a, b] × [c, d] dilakukan dengan menjumlahkan keempat sisi ∫_{∂D} P dx + Q dy dan mencocokkannya dengan ∫_c^d ∫_a^b (∂Q/∂x − ∂P/∂y) dx dy.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji F(x, y) = ⟨x²y, 3xy⟩ pada persegi [0, 2] × [0, 1] berlawanan jarum jam. Sisi batas: bawah (y = 0) → 0; kanan (x = 2, y: 0→1) → ∫_0^1 6y dy = 3; atas (y = 1, x: 2→0) → ∫_2^0 x² dx = −8/3; kiri (x = 0) → 0. Total sirkulasi = 3 − 8/3 = 1/3. Cek turunan silang: ∂Q/∂x − ∂P/∂y = 3y − x², sehingga ∫_0^1 ∫_0^2 (3y − x²) dx dy = ∫_0^1 (6y − 8/3) dy = 3 − 8/3 = 1/3. Latihan: verifikasi keduanya untuk F = ⟨y², 2x⟩ pada [0, 1] × [0, 2].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas daerah dengan lubang; bentuk itu ada pada Buku 26 Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab B serta integral lipat dua Buku 19 Bab 3. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.4 verifikasi pada persegi panjang; Marsden dan Tromba, <em>Vector Calculus</em>, ed. 6, W. H. Freeman (2012), §8.1 bukti awal teorema Green.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung sisi garis dengan arah yang tidak konsisten pada keempat sisi.</p>

  </details>

  <details>
  <summary><h3>D. Arti penting hubungan bagi perhitungan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih sisi yang lebih mudah, lalu menjelaskan keuntungan hubungan itu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan garis yang sulit diganti luas</li>
    <li>Syarat kelayakan penggantian</li>
    <li>Contoh keliling bersegi banyak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hubungan garis dan daerah memungkinkan penggantian perhitungan keliling yang rumit dengan integral lipat dua yang lebih ringkas. Penggantian itu hanya sah bila syarat teoremanya terpenuhi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hubungan garis–daerah meringkas perhitungan sirkulasi pada lintasan poligonal majemuk (banyak segmen) menjadi satu integral lipat dua ∬_D (∂Q/∂x − ∂P/∂y) dA atas interior D.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menghitung sirkulasi F(x, y) = ⟨2y, 5x⟩ pada segitiga dengan titik sudut (0, 0), (4, 0), dan (0, 3) berlawanan jarum jam. Alih-alih memparameterisasi tiga sisi, turunan silang konstan ∂Q/∂x − ∂P/∂y = 5 − 2 = 3 memberi dugaan 3 × Luas(segitiga) = 3 × (½ · 4 · 3) = 18. Hitung langsung sisi miring r(t) = ⟨4 − 4t, 3t⟩ dan dua sisi sumbu mengonfirmasi total 0 + 18 + 0 = 18. Latihan: hitung ∂Q/∂x − ∂P/∂y untuk F = ⟨−3y + e^x, 2x + cos y⟩ dan perkirakan sirkulasinya pada segitiga berluas 5.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas teorema untuk daerah tak sederhana; bentuk itu ada pada Buku 26 Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai C dan sirkulasi Bab 8. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.4 penyederhanaan lintasan majemuk; Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.4 efisiensi hubungan Green.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai penggantian pada medan yang tidak memenuhi syarat, sehingga hasilnya menyimpang.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: daerah yang memuat singularitas medan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali daerah bermasalah, lalu menyimpulkan batas keberlakuan hubungan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Singularitas di dalam daerah</li>
    <li>Hasil yang tidak sesuai dugaan</li>
    <li>Contoh medan kebalikan jarak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daerah yang memuat singularitas medan tidak memenuhi syarat hubungan garis dan daerah. Hasil kedua sisi dapat berbeda sehingga dugaan tidak berlaku langsung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat berlakunya hubungan Green mewajibkan F dan turunan parsialnya kontinu di seluruh interior D termasuk titik dalamnya; jika D memuat titik singular F, integrasi lipat dua ∬_D (∂Q/∂x − ∂P/∂y) dA tidak sah dipakai langsung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan vorteks F(x, y) = ⟨−y, x⟩ / (x² + y²) memiliki ∂Q/∂x − ∂P/∂y = 0 di setiap titik (x, y) ≠ (0, 0), tetapi tidak terdefinisi di (0, 0). Pada lingkaran satuan C yang melingkupi (0, 0), sirkulasi langsung bernilai ∮_C F · dr = 2π ≠ 0 karena titik singular (0, 0) berada di dalam D. Sebaliknya, pada lingkaran berpusat (3, 0) berjari-jari 1 (tidak memuat asal), F mulus di seluruh interior sehingga sirkulasinya 0. Latihan: periksa apakah (0, 0) berada di dalam lingkaran (x − 2)² + (y − 1)² = 4 untuk medan F di atas.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penanganan lubang secara rinci; penanganannya ada pada Buku 26 Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian pendahuluan Green. Sumber: Marsden dan Tromba, <em>Vector Calculus</em>, ed. 6, W. H. Freeman (2012), §8.1 kegagalan Green pada titik singular; Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.4 syarat keteraturan domain D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan hubungan pada daerah bersingularitas tanpa memeriksa syaratnya.</p>

  </details>

  <details>
  <summary><h3>F. Dugaan serupa untuk bentuk fluks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan dua bentuk teorema, lalu menjelaskan beda integrannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk sirkulasi dan bentuk fluks</li>
    <li>Divergensi sebagai pengganti curl</li>
    <li>Contoh medan radial</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Green memiliki bentuk kedua yang menghubungkan fluks keluar dengan integral lipat dua divergensi. Kedua bentuk itu berbeda pada integrannya, bukan pada daerahnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selain sirkulasi tangensial ∮_C F · dr = ∮_C P dx + Q dy, integral fluks normal keluar kurva tertutup didefinisikan sebagai ∮_C F · n ds = ∮_C (P dy − Q dx), yang pada Buku 26 dihubungkan ke divergensi (∂P/∂x + ∂Q/∂y).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hitung fluks medan F(x, y) = ⟨3x, 2y⟩ keluar dari lingkaran satuan r(t) = ⟨cos t, sin t⟩, 0 ≤ t ≤ 2π, dengan dr_⊥ = ⟨dy, −dx⟩ = ⟨cos t, sin t⟩ dt. Diperoleh ∮_C F · n ds = ∫_0^{2π} (3 cos² t + 2 sin² t) dt = 3π + 2π = 5π, yang sejalan dengan (∂P/∂x + ∂Q/∂y) × Luas = (3 + 2)π = 5π. Latihan: hitung fluks langsung ∮_C (P dy − Q dx) untuk F = ⟨x², y⟩ pada lingkaran satuan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pernyataan resmi bentuk fluks; pernyataannya ada pada Buku 26 Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan divergensi Buku 23 Bab 2. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.4 bentuk fluks teorema Green; Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.4 integral garis normal.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai curl pada bentuk fluks sehingga integrannya salah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Pendahuluan Energi Potensial dan Delegasi ke Buku 25</h2></summary>

<p><strong>Batas bab:</strong> Tanpa prosedur pencarian fungsi potensial; prosedurnya menjadi isi Buku 25 Bab 4.</p>

<p><strong>Catatan:</strong> Bab ini menyinggung potensi skalar sebagai jalan pintas menghitung kerja, dirampungkan di Buku 25.</p>

  <details>
  <summary><h3>A. Gagasan jalan pintas melalui energi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan gagasan potensial, lalu memakainya pada kerja pegas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Energi potensial sebagai cadangan kerja</li>
    <li>Kerja sebagai selisih potensial</li>
    <li>Contoh pegas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila kerja hanya bergantung pada posisi awal dan akhir, kerja itu dapat ditulis sebagai selisih sebuah fungsi skalar. Fungsi itu disebut potensial dan memangkas perhitungan integral garis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika ada fungsi skalar potensial φ(x, y) sehingga F = ∇φ = ⟨∂φ/∂x, ∂φ/∂y⟩, maka integral garis dari A ke B menjadi selisih nilai di ujung: ∫_C F · dr = φ(B) − φ(A) (atau U(A) − U(B) bila memakai energi potensial U = −φ dengan F = −∇U).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk gaya pegas F(x) = ⟨−kx, 0⟩ dengan k = 60 N/m, fungsi energi potensialnya adalah U(x) = ½kx² = 30x². Kerja gaya pegas dari x_1 = 0,2 m ke x_2 = 0,5 m melalui jalan pintas adalah W = U(0,2) − U(0,5) = 30(0,04) − 30(0,25) = 1,2 − 7,5 = −6,3 J, sama dengan ∫_{0,2}^{0,5} (−60x) dx = −6,3 J. Latihan: gunakan selisih potensial φ(x, y) = x²y untuk menghitung kerja F = ⟨2xy, x²⟩ dari (1, 2) ke (3, 4).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pencarian fungsi potensial; caranya ada pada Buku 25 Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai kerja Bab 2 dan kerja pegas Bab 6. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.3 teorema dasar integral garis; Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.3 jalan pintas fungsi potensial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar posisi awal dan akhir pada selisih potensial sehingga tandanya terbalik.</p>

  </details>

  <details>
  <summary><h3>B. Syarat agar jalan pintas berlaku</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa syarat, lalu memutuskan pemakaian potensial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bebas lintasan sebagai syarat</li>
    <li>Uji dua lintasan sebagai pemeriksaan awal</li>
    <li>Contoh medan pegas dan medan putar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jalan pintas potensial hanya berlaku pada medan yang bebas lintasan. Uji dua lintasan atau uji turunan silang menjadi pemeriksaan awal sebelum fungsi potensial dicari.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat perlu bagi keberadaan potensial φ (di mana F = ∇φ) pada domain terhubung sederhana adalah kesamaan turunan silang: ∂Q/∂x = ∂P/∂y (dalam ℝ³, ∇ × F = 0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji medan F_1(x, y) = ⟨2x + y², 2xy − 3⟩ memiliki ∂Q/∂x = 2y = ∂P/∂y sehingga memenuhi syarat awal potensial. Sebaliknya, medan F_2(x, y) = ⟨x², xy⟩ memiliki ∂Q/∂x = y ≠ 0 = ∂P/∂y sehingga tidak mungkin memiliki potensial skalar. Latihan: periksa syarat turunan silang untuk F_3 = ⟨e^x sin y, e^x cos y⟩ dan F_4 = ⟨y², 2x⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas daerah berlubang sebagai penghalang; bentuk itu ada pada Buku 25 Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan bebas lintasan Bab 5. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.3 uji medan konservatif; Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.3 syarat turunan parsial silang.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai potensial pada medan nonkonservatif sehingga hasilnya tidak konsisten.</p>

  </details>

  <details>
  <summary><h3>C. Membaca hasil jalan pintas dari grafik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca selisih potensial, lalu menjelaskan arah penurunan energi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Puncak dan lembah potensial</li>
    <li>Arah penurunan sebagai arah kerja medan</li>
    <li>Contoh kurva potensial</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada grafik potensial, medan bekerja ke arah penurunan potensial. Arah itu menjelaskan tanda kerja tanpa menghitung integral garis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada grafik energi potensial U(x) dengan gaya F_x = −dU/dx, kemiringan kurva U menentukan arah gaya: jika dU/dx &gt; 0 maka F_x &lt; 0, dan kerja dari x_1 ke x_2 adalah W = U(x_1) − U(x_2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: diberikan grafik energi potensial U(x) = x² − 4x + 5. Untuk x &gt; 2, kurva U menanjak (U′(x) = 2x − 4 &gt; 0), sehingga gaya F_x = −(2x − 4) &lt; 0 menarik benda kembali ke titik minimum x = 2. Bergerak dari x_1 = 1 (U = 2) ke x_2 = 4 (U = 5) memberi kerja W = 2 − 5 = −3 J. Latihan: dari U(x) = −x² + 6x, tentukan arah gaya pada x &gt; 3 dan kerja dari x = 0 ke x = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas grafik potensial dua peubah; contoh memakai satu peubah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan grafik fungsi Buku 07 Bab 3. Sumber: Griffiths, <em>Introduction to Electrodynamics</em>, ed. 4, Cambridge University Press (2017), §1.3.3 gradien dan potensial skalar; Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.3 penafsiran grafik potensial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap medan bekerja ke arah kenaikan potensial.</p>

  </details>

  <details>
  <summary><h3>D. Delegasi perhitungan ke Buku 25</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kapan perhitungan dialihkan, lalu menyebutkan bagian yang dipakai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencarian potensial di Buku 25</li>
    <li>Penggunaan potensial untuk kerja</li>
    <li>Contoh soal kerja berliku</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal kerja pada medan bebas lintasan sebaiknya dialihkan ke prosedur potensial Buku 25. Pengalihan itu menghemat perhitungan pada lintasan berliku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buku 24 hanya memperkenalkan gagasan jalan pintas φ(B) − φ(A) untuk mengarahkan kapan integral garis parametrik dapat dipersingkat; metode sistematis mengintegralkan parsial untuk mengkonstruksi φ dari F didelegasikan penuh ke Buku 25.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: diberikan F(x, y) = ⟨3x²y², 2x³y + 4y³⟩ dan potensial yang sudah diketahui φ(x, y) = x³y² + y⁴. Kerja sepanjang kurva rumit r(t) = ⟨t cos(πt), t + sin(πt)⟩ dari t = 0 ke t = 1 cukup dievaluasi di ujung A = r(0) = (0, 0) dan B = r(1) = (−1, 1): W = φ(−1, 1) − φ(0, 0) = ((−1)³(1)² + 1⁴) − 0 = 0. Latihan: gunakan potensial φ(x, y) = x e^y + y² yang sudah diberikan untuk menghitung ∫_C ⟨e^y, x e^y + 2y⟩ · dr dari (1, 0) ke (2, ln 3).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengulang prosedur potensial; prosedurnya sepenuhnya ada pada Buku 25.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai C dan bebas lintasan Bab 12. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.3 penerapan teorema dasar integral garis; Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.3 batasan dan rujukan metode potensial.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalihkan soal medan nonkonservatif ke prosedur potensial yang tidak berlaku.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: potensial yang tidak tunggal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan ketidaktunggalan, lalu memakai selisih potensial sebagai hasil akhir.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penambahan tetapan pada potensial</li>
    <li>Selisih yang tidak terpengaruh tetapan</li>
    <li>Contoh U = x² + C</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi potensial hanya tertentu sampai sebuah tetapan. Karena kerja dihitung dari selisihnya, tetapan itu tidak memengaruhi hasil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika φ_1 dan φ_2 sama-sama potensial dari F (∇φ_1 = ∇φ_2 = F) pada domain terhubung, keduanya hanya berbeda konstanta aditif φ_2 = φ_1 + C, sehingga selisih kerja φ_2(B) − φ_2(A) = φ_1(B) − φ_1(A) tidak berubah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk F(x, y) = ⟨2x, 4y⟩, potensial φ_1(x, y) = x² + 2y² dan φ_2(x, y) = x² + 2y² − 15 memberi hasil identik dari A(1, 0) ke B(2, 3): φ_1(B) − φ_1(A) = (4 + 18) − 1 = 21, dan φ_2(B) − φ_2(A) = 7 − (−14) = 21. Konstanta −15 saling meniadakan pada pengurangan ujung. Latihan: verifikasi kesamaan selisih untuk φ_1 = x sin y + 7 dan φ_2 = x sin y − 12 antara (0, 0) dan (4, π/2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan tetapan berdasarkan acuan energi; pemilihan itu bebas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup pendahuluan potensial. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.3 ketunggalan potensial hingga konstanta; Marsden dan Tromba, <em>Vector Calculus</em>, ed. 6, W. H. Freeman (2012), §8.3 sifat konstanta potensial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap tetapan potensial mengubah hasil kerja.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Tinjauan Kerja, Sirkulasi, dan Lintasan</h2></summary>

<p><strong>Batas bab:</strong> Tanpa rangkuman medan konservatif; rangkumannya ada pada Buku 25 Bab 6.</p>

<p><strong>Catatan:</strong> Bab ini merangkum tiga bacaan integral garis: kerja, sirkulasi, dan ketergantungan lintasan.</p>

  <details>
  <summary><h3>A. Peta tiga bacaan integral garis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih bacaan yang sesuai, lalu menjelaskan alasan pemilihannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kerja untuk lintasan terbuka</li>
    <li>Sirkulasi untuk lintasan tertutup</li>
    <li>Contoh dua soal berbeda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lintasan terbuka biasanya dibaca sebagai kerja, sedangkan lintasan tertutup dibaca sebagai sirkulasi. Pemilihan bacaan menentukan tafsir hasilnya, bukan perhitungannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Peta tiga bacaan integral garis ∫_C F · dr: (1) tafsir kerja W = ∫_C F · dr (kurva terbuka A → B, satuan J), (2) tafsir sirkulasi Γ = ∮_C F · dr (kurva tertutup, mengukur putaran makroskopik), dan (3) evaluasi parametrik ∫_a^b F(r(t)) · r′(t) dt sebagai mesin hitung keduanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk medan F(x, y) = ⟨3x, −y + 2x⟩, bacaan kerja pada ruas (0, 0) → (2, 0) memberi ∫_0^2 3x dx = 6 J; bacaan sirkulasi pada lingkaran satuan memberi ∫_0^{2π} (−3 cos t sin t − sin t cos t + 2 cos² t) dt = 2π; dan keduanya dihitung lewat prosedur parametrik tunggal ∫_a^b F(r(t)) · r′(t) dt. Latihan: tentukan bacaan yang tepat dan hitung hasilnya untuk F = ⟨−y, 5x⟩ pada lingkaran berjari-jari 2 vs ruas (0, 0) → (2, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fluks; fluks dibahas pada Buku 27–28.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai tafsir kerja Bab 2 dan sirkulasi Bab 8. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.2 sintesis kerja, sirkulasi, dan parameterisasi; Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.2 tiga penafsiran integral garis.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca lintasan tertutup sebagai kerja tanpa menyebut sirkulasinya.</p>

  </details>

  <details>
  <summary><h3>B. Ringkasan prosedur penilaian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan prosedur, lalu menyusunnya untuk soal campuran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Empat langkah penilaian</li>
    <li>Pemeriksaan tanda tiap segmen</li>
    <li>Contoh soal campuran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Prosedur penilaian tetap sama untuk semua bentuk kurva: parameterisasi, substitusi, hasil kali titik, integrasi. Perbedaan hanya terletak pada bentuk parameternya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur ringkas 4 langkah evaluasi: (1) parameterisasi r(t), a ≤ t ≤ b sesuai arah gerak, (2) hitung r′(t), (3) substitusi dan dot product g(t) = F(r(t)) · r′(t), (4) hitung ∫_a^b g(t) dt dan periksa tanda/satuannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hitung ∫_C ⟨2y, x² + 1⟩ · dr sepanjang r(t) = ⟨t, 3t⟩, 0 ≤ t ≤ 2. Langkah 1–2: r′(t) = ⟨1, 3⟩. Langkah 3: g(t) = (6t)(1) + (t² + 1)(3) = 3t² + 6t + 3. Langkah 4: ∫_0^2 (3t² + 6t + 3) dt = [t³ + 3t² + 3t]_0^2 = 8 + 12 + 6 = 26. Latihan: jalankan 4 langkah ringkas untuk F = ⟨x − 1, 2y⟩ sepanjang r(t) = ⟨t², t + 1⟩, 0 ≤ t ≤ 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas prosedur untuk kurva tak halus; contoh memakai kurva halus.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai penilaian Bab 3 dan orientasi Bab 9. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.2 ringkasan prosedur parametrik; Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.2 alur kerja evaluasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewati langkah hasil kali titik sehingga diferensialnya tertukar.</p>

  </details>

  <details>
  <summary><h3>C. Ringkasan tanda dan arah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa tanda hasil, lalu menjelaskan sumbernya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanda dari arah tempuh</li>
    <li>Tanda dari arah medan</li>
    <li>Contoh dua sumber tanda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tanda hasil integral medan berasal dari dua sumber: arah tempuh dan arah medan terhadap lintasan. Keduanya diperiksa terpisah agar tidak tertukar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ringkasan aturan tanda: membalik orientasi kurva membalik tanda integral (∫_{−C} F · dr = −∫_C F · dr); komponen tangensial searah r′(t) menyumbang positif, berlawanan menyumbang negatif, dan tegak lurus menyumbang nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada ruas C dari (0, 2) ke (3, 2), r′(t) = ⟨3, 0⟩. Medan F_1 = ⟨4, 9⟩ memberi +12 (searah), F_2 = ⟨−2, 9⟩ memberi −6 (berlawanan), dan F_3 = ⟨0, 9⟩ memberi 0 (tegak lurus); jika arah ruas dibalik ke (3, 2) → (0, 2), hasilnya berturut-turut −12, +6, dan 0. Latihan: tentukan tanda ∫_C ⟨−3, 2⟩ · dr pada ruas (1, 1) → (4, 5) dan pada arah sebaliknya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas aturan tanda pada permukaan; aturan itu ada pada Buku 27.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai orientasi Bab 9 dan tafsir tanda Bab 1. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.2 ringkasan orientasi dan tanda; Marsden dan Tromba, <em>Vector Calculus</em>, ed. 6, W. H. Freeman (2012), §7.2 sifat aljabar orientasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalahkan arah tempuh padahal medannya yang berlawanan arah.</p>

  </details>

  <details>
  <summary><h3>D. Ringkasan sifat ketergantungan lintasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggolongkan medan, lalu memakai uji cepat untuk penggolongannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Medan bergantung lintasan</li>
    <li>Medan bebas lintasan</li>
    <li>Contoh dua medan pembanding</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan digolongkan menjadi bergantung lintasan dan bebas lintasan. Uji cepat dengan dua lintasan atau turunan silang mempercepat penggolongannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ringkasan sifat ketergantungan lintasan: bebas lintasan ⟺ integral setiap kurva tertutup bernilai 0 ⟺ (pada domain terhubung sederhana) ∂Q/∂x = ∂P/∂y; bila ∂Q/∂x ≠ ∂P/∂y, hasil bergantung pada lintasan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bandingkan F_1 = ⟨2x, 3y²⟩ (memiliki ∂Q/∂x − ∂P/∂y = 0, sehingga bebas lintasan dan ∮_C F_1 · dr = 0) dengan F_2 = ⟨y³, x⟩ (memiliki ∂Q/∂x − ∂P/∂y = 1 − 3y², sehingga bergantung lintasan dan ∮_C F_2 · dr umumnya tak nol). Latihan: kelompokkan medan F_A = ⟨y cos(xy), x cos(xy)⟩ dan F_B = ⟨x², x y⟩ sebagai bebas lintasan atau bergantung lintasan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bukti penggolongan; buktinya ada pada Buku 25 Bab 2.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab D Bab 12. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.3 ringkasan sifat ketergantungan lintasan; Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.3 kriteria ekivalensi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggolongkan medan dari satu lintasan saja.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: rangkuman yang menyesatkan pada medan campuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan medan campuran, lalu merangkum tiap bagiannya sendiri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Medan gabungan konservatif dan tidak</li>
    <li>Pemisahan bagian medan</li>
    <li>Contoh medan campuran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan campuran memuat bagian konservatif dan bagian nonkonservatif sekaligus. Rangkuman harus dijalankan per bagian agar simpulannya tidak salah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk medan campuran F = F_konservatif + F_nonkonservatif, gunakan kelinearan: ∫_C F · dr = ∫_C F_konservatif · dr + ∫_C F_nonkonservatif · dr; hanya bagian konservatif yang boleh dievaluasi lewat ujung atau dihapus pada kurva tertutup.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hitung sirkulasi F(x, y) = ⟨3x² + y², 2y − x⟩ pada lingkaran satuan r(t) = ⟨cos t, sin t⟩, 0 ≤ t ≤ 2π. Pisahkan F = ⟨3x², 2y⟩ (konservatif, sirkulasinya 0) + ⟨y², −x⟩ (nonkonservatif). Bagian kedua memberi ∫_0^{2π} (−sin³ t − cos² t) dt = 0 − π = −π, sehingga total sirkulasi −π. Latihan: pisahkan dan hitung ∮_C ⟨2x − 3y, 2y + x⟩ · dr pada lingkaran berjari-jari 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penguraian medan secara umum; penguraian dibatasi bentuk polinomial.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian tinjauan. Sumber: Marsden dan Tromba, <em>Vector Calculus</em>, ed. 6, W. H. Freeman (2012), §8.3 dekomposisi medan campuran; Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.3 sifat linear pada lintasan tertutup.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggolongkan medan campuran dari bagian yang paling menonjol saja.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Analisis Dimensi dan Verifikasi Hasil Integral Garis</h2></summary>

<p><strong>Batas bab:</strong> Tanpa penanganan galat numerik; pemeriksaan dibatasi pada satuan dan batas kasar.</p>

<p><strong>Catatan:</strong> Bab ini memeriksa hasil terhadap satuan dan perkiraan kasar agar kesalahan langkah cepat tertangkap.</p>

  <details>
  <summary><h3>A. Memeriksa satuan hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa satuan, lalu menolak hasil yang satuannya tidak sesuai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satuan medan kali satuan panjang</li>
    <li>Satuan kerja sebagai pembanding</li>
    <li>Contoh medan gaya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Satuan integral medan adalah satuan komponen medan dikali satuan panjang. Pada medan gaya, hasilnya harus bersatuan kerja seperti joule.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa konsistensi satuan dengan [∫_C F · dr] = [F] · [r]: komponen F harus bersatuan gaya (N) atau kecepatan (m/s) agar hasil bersatuan kerja (N·m = J) atau sirkulasi (m²/s).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika medan gaya berbentuk F(x, y) = ⟨α x², β y⟩ N dengan x, y dalam meter, maka α harus bersatuan N/m² dan β bersatuan N/m. Untuk α = 3 N/m² dan β = 4 N/m sepanjang r(t) = ⟨2t, t⟩ m (0 ≤ t ≤ 1), W = ∫_0^1 (3(4t²)·2 + 4t·1) dt = ∫_0^1 (24t² + 4t) dt = 8 + 2 = 10 J (konsisten: (N/m²)·m²·m + (N/m)·m·m = N·m = J). Latihan: tentukan satuan konstanta k dalam medan F = ⟨k x y, 0⟩ N jika x, y dalam cm dan hasil W diinginkan dalam joule.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas konversi satuan antarsistem; satuan dibiarkan pada sistem soal.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai satuan kerja Bab 2 dan penilaian Bab 3. Sumber: Griffiths, <em>Introduction to Electrodynamics</em>, ed. 4, Cambridge University Press (2017), §1.3.1 analisis dimensi integral garis; Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.2 konsistensi satuan kerja dan sirkulasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan satuan hasil sama dengan satuan medan tanpa panjang.</p>

  </details>

  <details>
  <summary><h3>B. Perkiraan kasar melalui panjang dan besar medan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperkirakan hasil, lalu membandingkannya dengan hasil hitung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas atas ‖F‖·panjang lintasan</li>
    <li>Perkiraan melalui nilai rata-rata</li>
    <li>Contoh medan berukuran tetap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil integral tidak melebihi hasil kali panjang lintasan dengan besar medan terbesar. Perkiraan itu menangkap kesalahan pangkat pada hasil hitung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan batas atas Cauchy–Schwarz |∫_C F · dr| ≤ M · L(C), dengan M = maks_{r ∈ C} ‖F(r)‖ dan L(C) = ∫_a^b ‖r′(t)‖ dt adalah panjang kurva, sebagai cek kewajaran orde besar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk F(x, y) = ⟨x, y + 1⟩ sepanjang seperempat lingkaran satuan r(t) = ⟨cos t, sin t⟩ (0 ≤ t ≤ π/2), panjangnya L = π/2 ≈ 1,57 dan ‖F‖ = √(cos² t + (sin t + 1)²) ≤ √(0 + 4) = 2. Jadi |∫_C F · dr| ≤ 2 · (π/2) = π ≈ 3,14. Hitung eksak: ∫_0^{π/2} (−cos t sin t + (sin t + 1) cos t) dt = ∫_0^{π/2} cos t dt = 1, yang memang ≤ 3,14. Latihan: tentukan batas atas |∫_C ⟨3x, 4y⟩ · dr| pada ruas (0, 0) → (3, 4) lalu bandingkan dengan nilai eksaknya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas taksiran galat relatif; perbandingan dilakukan pada batas atas saja.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai panjang vektor Buku 22 Bab 1 dan Subbab A. Sumber: Marsden dan Tromba, <em>Vector Calculus</em>, ed. 6, W. H. Freeman (2012), §7.2 ketaksamaan batas atas integral garis; Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.2 estimasi nilai integral.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima hasil yang melampaui batas atas tanpa memeriksa ulang parameternya.</p>

  </details>

  <details>
  <summary><h3>C. Pemeriksaan dengan medan tetap pembanding</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun pembanding, lalu memakai medan tetap untuk menguji tanda tiap segmen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Medan tetap yang searah lintasan</li>
    <li>Pemeriksaan tanda per segmen</li>
    <li>Contoh lintasan bersegmen</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan tetap yang searah tiap segmen memberi hasil sebesar panjang segmennya. Pembanding itu menguji tanda dan urutan batas pada setiap segmen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika komponen medan pada lintasan dibatasi oleh m_i ≤ F_i(r(t)) ≤ M_i dan x′(t), y′(t) bertanda tetap, maka nilai integral harus terletak di antara integral medan tetap bawah dan atas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hitung ∫_C ⟨x² + 1, 2⟩ · dr pada ruas r(t) = ⟨t, 0⟩, 0 ≤ t ≤ 3. Karena 1 ≤ x² + 1 ≤ 10 pada [0, 3], nilai integral wajib memenuhi ∫_0^3 1 dt ≤ W ≤ ∫_0^3 10 dt, yakni 3 ≤ W ≤ 30. Nilai eksaknya ∫_0^3 (t² + 1) dt = 9 + 3 = 12 berada di dalam rentang [3, 30]. Latihan: gunakan medan tetap pembanding untuk membatasi nilai ∫_C ⟨2 + sin x, 0⟩ · dr dari (0, 0) ke (π, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pembanding lengkung; pembanding selalu medan tetap sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai medan tetap Bab 4 dan Subbab A. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.2 sifat kemonotonan integral; Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.2 verifikasi dengan medan konstan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai pembanding yang tidak searah lintasan sehingga hasilnya nol tanpa makna.</p>

  </details>

  <details>
  <summary><h3>D. Pemeriksaan melalui simetri lintasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai simetri, lalu menjelaskan pemusnahan sumbangan yang berlawanan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Simetri lintasan terhadap sumbu</li>
    <li>Sumbangan yang saling meniadakan</li>
    <li>Contoh setengah lingkaran atas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada lintasan bersimetri, bagian yang berhadapan dapat memberi sumbangan berlawanan yang saling meniadakan. Pemeriksaan itu menjelaskan hasil nol tanpa menghitung integralnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika kurva C simetris terhadap suatu sumbu atau titik asal dan integran g(t) = F(r(t)) · r′(t) bersifat fungsi ganjil terhadap parameter simetris, maka ∫_{−a}^a g(t) dt = 0 tanpa perlu integrasi panjang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hitung ∫_C ⟨x³ y, x⁴⟩ · dr pada setengah lingkaran atas r(t) = ⟨2 cos t, 2 sin t⟩, 0 ≤ t ≤ π. Substitusi u = t − π/2 (sehingga −π/2 ≤ u ≤ π/2) atau cek simetri t ↔ π − t: x(π − t) = −x(t), y(π − t) = y(t), x′(π − t) = x′(t), y′(π − t) = −y′(t). Maka P x′ = x³y x′ berganti tanda (ganjil) dan Q y′ = x⁴ y′ juga berganti tanda (ganjil), sehingga integralnya langsung 0! Latihan: periksa simetri untuk ∫_C ⟨x y², y³⟩ · dr pada setengah lingkaran kanan r(t) = ⟨cos t, sin t⟩, −π/2 ≤ t ≤ π/2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya memakai kurva busur simetris sederhana (setengah lingkaran) tanpa membuktikan simetri kurva tak beraturan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan lintasan tertutup Bab 5. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.2 pemanfaatan simetri lintasan; Marsden dan Tromba, <em>Vector Calculus</em>, ed. 6, W. H. Freeman (2012), §7.2 penyederhanaan integran ganjil.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan hasil nol dari simetri yang tidak dimiliki medannya.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: verifikasi yang lolos meski hasilnya salah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih verifikasi yang saling melengkapi, lalu menolak verifikasi tunggal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi satuan yang tidak cukup</li>
    <li>Perlunya verifikasi kedua</li>
    <li>Contoh hasil yang lolos satuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi satuan dapat lolos meskipun parameternya salah karena kesalahan itu tidak mengubah satuan. Verifikasi kedua melalui pembanding atau perkiraan kasar diperlukan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lolos uji satuan, batas atas M · L, dan tanda belum menjamin ketepatan eksak; selalu periksa titik ujung atau satu segmen kunci karena kesalahan koefisien konstan (misalnya lupa faktor 2) masih bisa berada dalam batas [−ML, ML].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada F = ⟨2x, 0⟩ sepanjang r(t) = ⟨t, 0⟩ (0 ≤ t ≤ 3), nilai eksaknya ∫_0^3 2t dt = 9. Jika seseorang lupa koefisien 2 dan mendapat 4,5: satuannya tetap J, tandanya tetap positif, dan 4,5 masih memenuhi batas |W| ≤ M · L = 6 · 3 = 18! Cek cepat di titik tengah/turunan integran 2t vs t langsung menangkap faktor 2 yang hilang. Latihan: temukan galat koefisien pada hitungan ∫_C ⟨3y², 0⟩ · dr sepanjang r(t) = ⟨t, t⟩ (0 ≤ t ≤ 2) yang menghasilkan 4, meski 0 &lt; 4 &lt; 24.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas daftar verifikasi yang lengkap; contoh memakai dua verifikasi utama.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian verifikasi. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.2 pemeriksaan integritas hasil; Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.2 keterbatasan uji kewajaran.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti pada verifikasi satuan sehingga kesalahan parameter tidak terdeteksi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Latihan Aplikasi Lintas Topik: Parametrisasi Lintasan dan Perhitungan Kerja</h2></summary>

<p><strong>Batas bab:</strong> Tanpa soal yang memerlukan fungsi potensial; soal potensial ada pada Buku 25 Bab 7.</p>

<p><strong>Catatan:</strong> Bab ini menyajikan soal yang menuntut pemilihan cepat antara kerja, sirkulasi, dan estimasi.</p>

  <details>
  <summary><h3>A. Soal pemilihan bacaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih bacaan, lalu menjelaskan dasarnya pada soal cerita.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kata kunci lintasan terbuka dan tertutup</li>
    <li>Pemilihan kerja atau sirkulasi</li>
    <li>Contoh dua soal cerita</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal cerita memuat kata kunci yang menunjukkan jenis lintasannya. Kata kunci itu dipakai memilih bacaan kerja atau sirkulasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi jenis soal terlebih dahulu: kurva terbuka A → B bermakna kerja/perpindahan tangensial, kurva tertutup bermakna sirkulasi, dan bila diketahui potensial atau medan bebas lintasan pilih jalur termudah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (Soal 1) Hitung kerja F = ⟨x, 2y⟩ sepanjang busur r(t) = ⟨cos t, sin t⟩ dari (1, 0) ke (0, 1) — kurva terbuka, dan karena ∂Q/∂x = 0 = ∂P/∂y, bisa langsung lewat (1,0)→(0,0)→(0,1): ∫_1^0 x dx + ∫_0^1 2y dy = −1/2 + 1 = 1/2. (Soal 2) Hitung sirkulasi F = ⟨−y², x²⟩ pada lingkaran satuan — kurva tertutup nonkonservatif, wajib parameterisasi penuh: ∫_0^{2π} (sin³ t + cos³ t) dt = 0. Latihan: klasifikasikan dan selesaikan ∫_C ⟨4y, x⟩ · dr pada ruas (0, 0) → (2, 2) dan pada persegi satuan tertutup.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas soal fluks; fluks dibahas pada Buku 27–28.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai tinjauan Bab 17 dan tafsir kerja Bab 2. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.2–§16.3 klasifikasi soal integral garis; Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.2–§6.3 strategi pemecahan soal.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih sirkulasi untuk lintasan terbuka karena medannya berputar.</p>

  </details>

  <details>
  <summary><h3>B. Soal pemilihan parameterisasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih parameterisasi, lalu menjelaskan alasan pemilihannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kurva grafik dengan parameter x</li>
    <li>Lingkaran dengan parameter sudut</li>
    <li>Contoh dua kurva berbeda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk kurva menentukan pilihan parameterisasi: grafik fungsi memakai x, sedangkan lingkaran memakai sudut. Pilihan itu menjaga turunan parameternya tetap sederhana.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih parameterisasi sesuai geometri kurva: ruas A → B pakai (1 − t)A + tB; grafik y = g(x) pakai ⟨x, g(x)⟩; elips (x/a)² + (y/b)² = 1 pakai ⟨a cos t, b sin t⟩; lingkaran bergeser pakai ⟨h + R cos t, k + R sin t⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hitung ∫_C ⟨y/2, x⟩ · dr sepanjang seperempat elips x²/16 + y²/4 = 1 dari (4, 0) ke (0, 2). Parameterisasi elips: r(t) = ⟨4 cos t, 2 sin t⟩, 0 ≤ t ≤ π/2, r′(t) = ⟨−4 sin t, 2 cos t⟩. Integran: (sin t)(−4 sin t) + (4 cos t)(2 cos t) = −4 sin² t + 8 cos² t. Hasil: ∫_0^{π/2} (−4 sin² t + 8 cos² t) dt = −π + 2π = π. Latihan: pilih parameterisasi untuk kurva x = y² dari (4, −2) ke (1, 1) dan hitung ∫_C ⟨y, 2x⟩ · dr.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas parameterisasi alternatif yang lebih rumit; pilihan dibatasi dua bentuk itu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai pemilihan lintasan Bab 11 dan kurva parametrik Buku 21 Bab 1. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.2 parameterisasi standar kurva; Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.2 pemilihan r(t) pada elips dan parabola.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai parameter sudut untuk kurva yang bukan lingkaran.</p>

  </details>

  <details>
  <summary><h3>C. Soal estimasi sebelum hitung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir hasil, lalu memakai taksiran untuk memeriksa jawaban.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Taksiran tanda hasil</li>
    <li>Taksiran besar hasil</li>
    <li>Contoh medan dan lintasan campuran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Taksiran tanda dan besar hasil dilakukan sebelum perhitungan. Taksiran itu menjadi pembanding cepat bagi jawaban akhir.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum mengintegralkan, buat estimasi tanda dan batas bawah/atas menggunakan tanda F · T pada titik awal, titik tengah, dan titik akhir serta batas |W| ≤ M · L.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk F(x, y) = ⟨3, y⟩ sepanjang r(t) = ⟨t, t²⟩, 0 ≤ t ≤ 2 (L ≈ 4,65, M = √(9 + 16) = 5): di t = 0, F·r′ = 3 &gt; 0; di t = 2, F·r′ = 3 + 16 = 19 &gt; 0, sehingga hasilnya pasti positif dan ≤ 5 × 4,65 = 23,25. Hitung eksak: ∫_0^2 (3 + 2t³) dt = [3t + t⁴/2]_0^2 = 6 + 8 = 14 (sesuai estimasi: positif dan &lt; 23,25). Latihan: estimasi tanda dan batas atas ∫_C ⟨−2, x⟩ · dr pada r(t) = ⟨t, 2t⟩, 0 ≤ t ≤ 3, lalu hitung nilai eksaknya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas taksiran galat; taksiran hanya dipakai sebagai batas kasar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan verifikasi Bab 18. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.2 estimasi tanda dan besar integral; Marsden dan Tromba, <em>Vector Calculus</em>, ed. 6, W. H. Freeman (2012), §7.2 pratinjau geometris F · T.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaksir hasil dari panjang lintasan saja tanpa memperhatikan arah medan.</p>

  </details>

  <details>
  <summary><h3>D. Soal lintasan bersegmen dengan medan berbeda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani medan berbeda per segmen, lalu menjumlahkan hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Medan yang berganti tiap segmen</li>
    <li>Penjumlahan hasil per segmen</li>
    <li>Contoh dua segmen berbeda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian soal memakai medan berbeda pada tiap segmen, misalnya medan gaya yang berganti di batas wilayah. Hasilnya dijumlahkan setelah tiap segmen dihitung dengan medannya sendiri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika kurva bersegmen C = C_1 + C_2 + … + C_n melintasi daerah dengan definisi medan berbeda F_k, evaluasi ∫_{C_k} F_k · dr pada masing-masing segmen dengan definisi medan yang berlaku di segmen tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: partikel bergerak dari (0, 0) → (2, 0) (C_1) lalu (2, 0) → (2, 3) (C_2) dengan F = ⟨3x, y⟩ untuk y = 0 (C_1) dan F = ⟨y², 4x⟩ untuk x = 2 (C_2). Pada C_1: ∫_0^2 3x dx = 6. Pada C_2: ∫_0^3 4(2) dy = 24. Total kerja = 6 + 24 = 30. Latihan: hitung integral dari (0, 0) → (1, 2) → (3, 2) jika F = ⟨x, y⟩ pada segmen pertama dan F = ⟨−2, 3y⟩ pada segmen kedua.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan yang berganti di tengah segmen; batas medan selalu berimpit dengan titik segmen.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan penjumlahan segmen Bab 4. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.2 lintasan bersegmen dengan medan berbeda; Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.2 aditivitas antar-segmen.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai satu medan untuk seluruh lintasan meski medannya berganti.</p>

  </details>

  <details>
  <summary><h3>E. Soal gabungan dan pemeriksaan menyeluruh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan soal gabungan, lalu memeriksa hasilnya dengan tiga cara.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan satuan, tanda, dan besar</li>
    <li>Penyusunan langkah soal gabungan</li>
    <li>Contoh soal lengkap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal gabungan diselesaikan dengan urutan tetap, lalu hasilnya diperiksa melalui satuan, tanda, dan besar. Ketiga pemeriksaan itu menangkap kesalahan yang berbeda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gabungkan tiga tahap: (1) uji awal (konservatif/simetri/kurva tertutup), (2) parameterisasi dan evaluasi tiap bagian, (3) verifikasi hasil dengan batas M · L dan pengecekan satuan/tanda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hitung ∫_C ⟨2x + y, x − 3y²⟩ · dr pada setengah lingkaran atas dari (3, 0) ke (−3, 0) dilanjutkan ruas (−3, 0) ke (3, 0). Perhatikan ini lintasan tertutup berlawanan jarum jam! Pisahkan: ⟨2x, −3y²⟩ konservatif → sirkulasi 0; ⟨y, x⟩ juga konservatif (∂Q/∂x = 1 = ∂P/∂y)! Maka total sirkulasi harus 0. Cek manual: pada busur atas r(t) = ⟨3 cos t, 3 sin t⟩ (0 ≤ t ≤ π, r′(t) = ⟨−3 sin t, 3 cos t⟩), ∫_0^π [(6 cos t + 3 sin t)(−3 sin t) + (3 cos t − 27 sin² t)(3 cos t)] dt = ∫_0^π (−9 sin² t + 9 cos² t − 18 sin t cos t − 81 sin² t cos t) dt = 0 dan ruas bawah ∫_{−3}^3 2x dx = 0, jumlahnya tepat 0. Latihan: selesaikan dan verifikasi ∫_C ⟨3x² − 2y, 4x + y⟩ · dr pada segitiga (0,0)→(2,0)→(0,2)→(0,0).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan dengan perangkat lunak; pemeriksaan dilakukan manual.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian latihan lintas topik. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.2–§16.3 soal terpadu dan verifikasi; Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.2–§6.3 cek silang multi-metode.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewati pemeriksaan tanda sehingga hasil negatif ditulis positif.</p>

  </details>

  <details>
  <summary><h3>F. Soal dengan arah tempuh yang ditentukan sketsa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan arah dari sketsa, lalu menyesuaikan tanda hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembacaan arah dari panah sketsa</li>
    <li>Penyesuaian tanda hasil</li>
    <li>Contoh sketsa berlawanan arah baku</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sketsa soal sering menetapkan arah tempuh yang berlawanan dengan arah baku. Arah itu harus dibaca dari panahnya lalu dipakai menyesuaikan tanda hasil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Baca orientasi langsung dari panah pada sketsa: catat koordinat titik awal A, titik sudut antara, titik akhir B, dan apakah kurva terbuka atau tertutup sebelum menulis r(t) dan batas [a, b].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sketsa menunjukkan busur parabola y = 4 − x² dengan panah bergerak dari kiri ke kanan, dari (−2, 0) menuju (2, 0), dalam medan F(x, y) = ⟨y, 2x⟩. Parameterisasi sesuai panah: r(t) = ⟨t, 4 − t²⟩ dengan t naik dari −2 ke 2, r′(t) = ⟨1, −2t⟩. Integrasi: ∫_{−2}^2 [(4 − t²)·1 + 2t(−2t)] dt = ∫_{−2}^2 (4 − 5t²) dt = [4t − 5t³/3]_{−2}^2 = (8 − 40/3) − (−8 + 40/3) = 16 − 80/3 = −32/3. Latihan: susun parameterisasi dan hitung ∫_C ⟨x², −y⟩ · dr jika sketsa menunjukkan seperempat lingkaran di kuadran II berarah searah jarum jam dari (−3, 0) ke (0, 3).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sketsa tiga dimensi; sketsa pada latihan selalu bidang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan orientasi Bab 9. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.2 pembacaan orientasi dari sketsa; Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.2 penentuan batas dari gambar kurva.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan panah sketsa sehingga tanda hasilnya berlawanan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Aplikasi pada Medan Gaya dan Medan Kecepatan Fluida</h2></summary>

<p><strong>Batas bab:</strong> Tanpa perhitungan fluks permukaan; fluks permukaan ada pada Buku 27 dan Buku 28.</p>

<p><strong>Catatan:</strong> Bab ini menerapkan integral garis pada dua konteks utama: gaya mekanis dan aliran fluida.</p>

  <details>
  <summary><h3>A. Tafsir integral garis pada medan gaya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan hasil, lalu menyebutkan satuannya pada medan gaya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil sebagai kerja</li>
    <li>Satuan joule</li>
    <li>Contoh gaya dorong pada lintasan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada medan gaya, integral garis medan dibaca sebagai kerja dengan satuan joule. Tanda hasilnya menyatakan arah kerja relatif terhadap gerak benda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada medan gaya F(r) dalam satuan newton dan kurva r(t) dalam meter, W = ∫_C F · dr menyatakan usaha mekanik (joule) yang dilakukan gaya terhadap partikel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gaya dorong bervariasi F(x, y) = ⟨12 − 2x, 3y⟩ N bekerja sepanjang jalur r(t) = ⟨t, 2t⟩ m dari t = 0 ke t = 3 s (posisi (0, 0) ke (3, 6) m). Dengan r′(t) = ⟨1, 2⟩, W = ∫_0^3 [(12 − 2t)·1 + 6t·2] dt = ∫_0^3 (12 + 10t) dt = [12t + 5t²]_0^3 = 36 + 45 = 81 J. Latihan: hitung usaha gaya F(x, y) = ⟨5x, −2y + 4⟩ N pada lintasan r(t) = ⟨2t, t²⟩ m, 0 ≤ t ≤ 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perubahan energi kinetik; tafsirannya dibatasi pada kerja.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai kerja Bab 2 dan satuan Bab 18. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.2 aplikasi medan gaya mekanik; Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.2 kerja pada lintasan partikel.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan hasil tanpa satuan sehingga tafsirnya kabur.</p>

  </details>

  <details>
  <summary><h3>B. Tafsir integral garis pada medan kecepatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan hasil, lalu menjelaskan arti sirkulasi pada aliran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil sebagai sirkulasi aliran</li>
    <li>Tafsir putaran menyeluruh</li>
    <li>Contoh aliran berputar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada medan kecepatan, integral garis tertutup dibaca sebagai sirkulasi aliran. Nilainya menyatakan kecenderungan aliran berputar sepanjang kurva itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada medan kecepatan fluida v(r) (satuan m/s), integral garis tertutup Γ = ∮_C v · dr (satuan m²/s) menyatakan sirkulasi aliran sepanjang kurva tertutup C.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan kecepatan aliran di sekitar silinder berputar v(x, y) = ⟨−y, x⟩ / (x² + y²) + ⟨2, 0⟩ m/s pada lingkaran r(t) = ⟨3 cos t, 3 sin t⟩ m (0 ≤ t ≤ 2π). Aliran seragam ⟨2, 0⟩ memberi sirkulasi 0, sedangkan komponen vorteks memberi ∫_0^{2π} [(−3 sin t)(−3 sin t) + (3 cos t)(3 cos t)] / 9 dt = ∫_0^{2π} 1 dt = 2π m²/s. Latihan: hitung sirkulasi medan kecepatan v = ⟨−3y + 1, 2x⟩ m/s pada lingkaran berjari-jari 2 m berlawanan jarum jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas hubungan sirkulasi dengan vortisitas; hubungan itu ada pada Buku 27.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai sirkulasi Bab 8 dan tafsir putaran Buku 23 Bab 7. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.2 sirkulasi medan kecepatan fluida; Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.2 interpretasi aliran pada kurva tertutup.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca sirkulasi sebagai laju aliran, padahal laju aliran diukur melalui fluks.</p>

  </details>

  <details>
  <summary><h3>C. Perpindahan partikel pada aliran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung perpindahan partikel, lalu menjelaskan artinya pada aliran tetap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Garis arus sebagai lintasan partikel</li>
    <li>Integral sepanjang garis arus</li>
    <li>Contoh aliran seragam</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada aliran tetap, partikel mengikuti garis arus sehingga lintasannya ditentukan medan kecepatan. Integral sepanjang garis arus memberi ukuran sepanjang lintasan, dan versi ternormalkan memberi waktu tempuh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bedakan dua integral berbeda pada aliran: lintasan partikel diperoleh dengan menyelesaikan dr/dt = v(r(t)), sedangkan integral garis ∫_C v · dr mengukur kecenderungan aliran searah kurva uji C (bukan jarak tempuh partikel).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada aliran seragam v = ⟨4, 0⟩ m/s, partikel yang dimulai di (0, 0) berpindah ke r(t) = ⟨4t, 0⟩ (posisi saat t = 3 s adalah 12 m). Sementara itu, integral garis v sepanjang kurva uji tegak lurus C: r_uji(s) = ⟨0, s⟩ (0 ≤ s ≤ 5 m) bernilai ∫_0^5 ⟨4, 0⟩ · ⟨0, 1⟩ ds = 0 m²/s, walaupun partikel nyata melintasinya secara tegak lurus. Latihan: untuk v = ⟨2, −1⟩ m/s, cari posisi partikel dari (1, 3) pada t = 2 s dan hitung ∫_C v · dr sepanjang ruas (0, 0) → (1, 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas aliran tak tetap; aliran pada contoh selalu tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan medan seragam Buku 22 Bab 6. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.2 beda kurva arus dengan integral garis; Marsden dan Tromba, <em>Vector Calculus</em>, ed. 6, W. H. Freeman (2012), §7.2 medan kecepatan vs lintasan uji.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap hasil integral langsung sebagai waktu tempuh tanpa menormalkan medan.</p>

  </details>

  <details>
  <summary><h3>D. Kerja dan daya pada medan gaya berubah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan kerja dan daya, lalu menghitung keduanya pada contoh sederhana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kerja sebagai integral garis</li>
    <li>Daya sebagai kerja per waktu</li>
    <li>Contoh gaya berubah pada lintasan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kerja dihitung melalui integral garis medan gaya, sedangkan daya adalah kerja per satuan waktu. Keduanya berbeda satuan dan tidak dapat disamakan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daya sesaat oleh gaya F pada partikel berkecepatan v(t) = r′(t) adalah P_daya(t) = F(r(t)) · r′(t) (watt), sehingga kerja total pada selang waktu [t_1, t_2] adalah W = ∫_{t_1}^{t_2} P_daya(t) dt = ∫_C F · dr.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: partikel bergerak menurut r(t) = ⟨t², 3t⟩ m (0 ≤ t ≤ 2 s) dalam gaya F(x, y) = ⟨2y, x⟩ N. Kecepatannya v(t) = ⟨2t, 3⟩ m/s dan F(r(t)) = ⟨6t, t²⟩ N. Daya sesaat P_daya(t) = 6t(2t) + t²(3) = 15t² watt (pada t = 2 s, P_daya = 60 W). Kerja total W = ∫_0^2 15t² dt = [5t³]_0^2 = 40 J. Latihan: tentukan fungsi daya P_daya(t) dan kerja total pada 0 ≤ t ≤ 3 s untuk F = ⟨x + 1, 2y⟩ N dan r(t) = ⟨2t, t²⟩ m.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas daya sesaat pada medan nonkonservatif umum di ruang tiga dimensi; contoh hanya menghitung P_daya(t) = F · r′(t) pada gerak bidang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan satuan kerja Bab 18. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.2 hubungan daya dan kerja; Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.2 integral daya terhadap waktu.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan kerja dengan daya karena satuannya mirip.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: aliran berputar dengan sirkulasi nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan hasil nol, lalu membedakannya dari aliran tanpa putaran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sirkulasi nol pada aliran berputar</li>
    <li>Pembedaan dengan aliran lurus</li>
    <li>Contoh aliran geser v = ⟨3y², 0⟩ pada persegi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aliran yang tampak berputar dapat memberi sirkulasi nol pada kurva tertentu, misalnya kurva berbentuk angka delapan. Keadaan itu berbeda dari aliran lurus yang sirkulasinya nol pada semua kurva.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aliran dapat berputar (vortisitas tak nol di dalam daerah) tetapi memiliki sirkulasi Γ = ∮_C v · dr = 0 pada kurva C tertentu jika komponen searah keliling saling meniadakan sepanjang C.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tinjau aliran geser kuadratik v(x, y) = ⟨3y², 0⟩ yang memiliki putaran lokal ∂Q/∂x − ∂P/∂y = −6y ≠ 0 (searah jarum jam di y &gt; 0 dan berlawanan jarum jam di y &lt; 0) pada kurva tertutup C berupa persegi simetris [−1, 1] × [−1, 1]. Sisi bawah (y = −1, x: −1 → 1) memberi ∫_{−1}^1 3 dx = 6, sisi atas (y = 1, x: 1 → −1) memberi ∫_1^{−1} 3 dx = −6, dan kedua sisi vertikal memberi 0, sehingga total Γ = 6 − 6 = 0 karena putaran berlawanan di kedua belahan saling meniadakan! Latihan: hitung sirkulasi aliran v = ⟨y², x²⟩ pada lingkaran satuan r(t) = ⟨cos t, sin t⟩ dan jelaskan mengapa hasilnya nol.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bilangan lilit; bentuk itu di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian aplikasi gaya dan aliran. Sumber: Marsden dan Tromba, <em>Vector Calculus</em>, ed. 6, W. H. Freeman (2012), §8.1 sirkulasi nol pada aliran berputar; Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.2 pembatalan putaran berlawanan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan aliran tanpa putaran karena satu kurva memberi sirkulasi nol.</p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Studi Kasus: Menghitung Kerja pada Sistem Lintasan Majemuk</h2></summary>

<p><strong>Batas bab:</strong> Kasus dibatasi pada medan gaya bidang berkomponen polinomial derajat satu dan lintasan majemuk tiga sampai empat bagian.</p>

<p><strong>Catatan:</strong> Bab ini menuntun perhitungan kerja pada lintasan berpotongan beberapa segmen dan lengkung. Spesifikasi kasus: lintasan majemuk dengan satu medan gaya berkomponen polinomial sehingga hasilnya dapat diverifikasi melalui perhitungan per segmen.</p>

  <details>
  <summary><h3>A. Membaca sketsa lintasan majemuk</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca sketsa, lalu menyusun daftar segmen beserta arahnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembacaan titik sudut</li>
    <li>Daftar segmen berarah</li>
    <li>Contoh lintasan tiga segmen</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sketsa lintasan majemuk dibaca dengan mencatat titik sudutnya menurut urutan tempuh. Daftar segmen berarah itu menjadi dasar perhitungan per bagian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada studi kasus lintasan majemuk, baca sketsa dengan mencatat daftar berurut simpul P_0 → P_1 → … → P_n, jenis tiap segmen (ruas lurus atau busur kurva), serta orientasi panah pada setiap bagian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lintasan robot pengelas bergerak dari P_0(0, 0) → P_1(3, 0) (ruas lurus C_1), lalu P_1(3, 0) → P_2(0, 3) (busur seperempat lingkaran berpusat asal C_2), lalu P_2(0, 3) → P_0(0, 0) (ruas lurus C_3). Daftar berurut ini memastikan tidak ada segmen yang terlewat atau terbalik arahnya. Latihan: susun tabel simpul dan jenis kurva untuk lintasan tertutup (0, 0) → (4, 0) → (4, 2) → (0, 2) → (0, 0) dengan bagian atas berupa setengah elips.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya mengenalkan pencatatan sketsa dua ruas lurus dan satu busur kuadran; perhitungan penuh segmen lengkung diuji pada Subbab D.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai penilaian Bab 3 dan kurva bersegmen Bab 4. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.2 dekomposisi lintasan majemuk; Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.2 pembacaan jalur bersegmen.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan arah tempuh sehingga urutan titik sudutnya tertukar.</p>

  </details>

  <details>
  <summary><h3>B. Memilih parameterisasi tiap segmen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih parameter, lalu menyusun integral tiap segmen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameter linear untuk segmen lurus</li>
    <li>Batas parameter yang naik</li>
    <li>Contoh dua segmen tegak lurus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Segmen lurus paling tepat diparameterisasi secara linear dari titik awal ke titik akhir. Batas parameter yang selalu naik menjaga arah tempuh sesuai sketsa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan parameterisasi terpisah untuk tiap segmen: ruas P_k → P_{k+1} memakai r_k(t) = (1 − t)P_k + tP_{k+1} (0 ≤ t ≤ 1), sedangkan busur lingkaran berpusat (h, k) memakai ⟨h + R cos t, k + R sin t⟩ pada selang sudut tepat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: melanjutkan sketsa Subbab A: C_1 memakai r_1(t) = ⟨3t, 0⟩ (0 ≤ t ≤ 1); C_2 memakai r_2(t) = ⟨3 cos t, 3 sin t⟩ (0 ≤ t ≤ π/2); C_3 memakai r_3(t) = ⟨0, 3 − 3t⟩ (0 ≤ t ≤ 1). Semua batas parameter bergerak naik dari kiri ke kanan. Latihan: tuliskan parameterisasi lengkap untuk lintasan (2, 0) → (2, 2) (lurus) dilanjutkan busur lingkaran berpusat (0, 2) dari (2, 2) ke (−2, 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas parameterisasi yang lebih lambat atau lebih cepat; parameter linear dipakai selalu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan parameterisasi Buku 21 Bab 1. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.2 parameterisasi lintasan gabungan; Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.2 penyusunan batas per segmen.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai batas 0 sampai 1 tanpa menyesuaikan panjang segmennya.</p>

  </details>

  <details>
  <summary><h3>C. Menghitung kerja segmen lurus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kerja tiap segmen, lalu memeriksa tandanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil kali titik dengan turunan tetap</li>
    <li>Pemeriksaan tanda per segmen</li>
    <li>Contoh medan gaya polinomial</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada segmen lurus, turunan parameternya tetap sehingga hasil kali titiknya menjadi fungsi linear parameter. Pemeriksaan tanda tiap segmen mencegah kesalahan penjumlahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi kerja pada setiap segmen lurus dengan mensubstitusikan r_k(t) ke F dan menghitung W_k = ∫_0^1 F(r_k(t)) · (P_{k+1} − P_k) dt.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dalam medan gaya F(x, y) = ⟨2x + y, x − y⟩ N pada segmen lurus C_1: r_1(t) = ⟨3t, 0⟩ (r_1′ = ⟨3, 0⟩) dan C_3: r_3(t) = ⟨0, 3 − 3t⟩ (r_3′ = ⟨0, −3⟩) dari Subbab B: W_1 = ∫_0^1 (6t)(3) dt = 9 J, dan W_3 = ∫_0^1 (−(3 − 3t))(−3) dt = ∫_0^1 (9 − 9t) dt = 4,5 J. Latihan: hitung kerja medan F = ⟨x², 2xy⟩ pada segmen lurus dari (1, 1) ke (4, 1) dan dari (4, 1) ke (4, 3).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan yang berganti di antara segmen; medan kasus berlaku di seluruh lintasan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan Subbab A Bab 4. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.2 kerja segmen lurus pada studi kasus; Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.2 perhitungan per bagian.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung kerja segmen dengan panjang segmen sebagai pengganti integralnya.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung kerja segmen lengkung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kerja busur, lalu menggabungkannya dengan segmen lurus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameterisasi busur lingkaran</li>
    <li>Penggabungan dengan segmen lurus</li>
    <li>Contoh busur seperempat lingkaran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Segmen lengkung pada kasus biasanya berupa busur lingkaran berpusat di salah satu titik sudut. Kerjanya dihitung dengan parameter sudut lalu digabungkan dengan segmen lurus lainnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi kerja pada segmen lengkung C_k dengan W_k = ∫_{α}^{β} F(r_k(t)) · r_k′(t) dt, menggunakan identitas trigonometri atau substitusi aljabar sesuai bentuk kurva.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada segmen lengkung C_2: r_2(t) = ⟨3 cos t, 3 sin t⟩ (0 ≤ t ≤ π/2, r_2′ = ⟨−3 sin t, 3 cos t⟩) dengan medan F(x, y) = ⟨2x + y, x − y⟩ N yang sama: F(r_2(t)) · r_2′(t) = (6 cos t + 3 sin t)(−3 sin t) + (3 cos t − 3 sin t)(3 cos t) = −27 cos t sin t − 9 sin² t + 9 cos² t = −(27/2) sin 2t + 9 cos 2t. Integrasi pada [0, π/2]: [ (27/4) cos 2t + (9/2) sin 2t ]_0^{π/2} = (−27/4 + 0) − (27/4 + 0) = −27/2 = −13,5 J. Latihan: hitung kerja medan F = ⟨x², −xy⟩ pada busur parabola r(t) = ⟨t, t²⟩, 0 ≤ t ≤ 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas busur elips; kasus memakai busur lingkaran.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan sirkulasi Bab 8. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.2 kerja segmen lengkung pada studi kasus; Marsden dan Tromba, <em>Vector Calculus</em>, ed. 6, W. H. Freeman (2012), §7.2 integrasi segmen trigonometrik.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai batas sudut yang berlawanan arah sehingga tandanya terbalik.</p>

  </details>

  <details>
  <summary><h3>E. Verifikasi dan laporan kerja majemuk</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi hasil, lalu menyusun laporan singkat kasusnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi dengan perhitungan per segmen</li>
    <li>Pemeriksaan tanda dan satuan</li>
    <li>Contoh laporan kasus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil kerja majemuk diverifikasi dengan menghitung ulang per segmen dan memeriksa tanda serta satuannya. Laporan kasus memuat daftar segmen, kerja tiap segmen, jumlah, dan verifikasinya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlahkan kerja semua segmen W_total = ∑_k W_k, lalu verifikasi hasilnya menggunakan uji batas atas |W_total| ≤ ∑_k M_k L_k, pemeriksaan satuan (J), dan bila tertutup, bandingkan dengan perkiraan ∂Q/∂x − ∂P/∂y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menjumlahkan hasil Subbab C dan D pada lintasan tertutup (0,0)→(3,0)→(0,3)→(0,0) untuk F = ⟨2x + y, x − y⟩: W_total = W_1 + W_2 + W_3 = 9 + (−13,5) + 4,5 = 0 J! Mengapa tepat 0? Karena ∂Q/∂x − ∂P/∂y = 1 − 1 = 0 di seluruh ℝ² (medan ini ternyata konservatif dengan φ = x² + xy − ½y²), sehingga kerja pada lintasan tertutup wajib 0! Pemeriksaan dua arah ini mengonfirmasi akurasi semua segmen. Latihan: jumlahkan dan verifikasi kerja total F = ⟨−y, 2x⟩ pada lintasan gabungan segitiga–busur yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas format laporan teknis; susunannya dibatasi lima bagian itu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup studi kasus buku ini. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, ed. 9, Cengage Learning (2021), §16.2–§16.3 verifikasi akhir lintasan majemuk; Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.2–§6.3 laporan kerja terpadu.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan jumlah kerja tanpa daftar segmen sehingga kesalahan tidak terlacak.</p>

  </details>

</details>
