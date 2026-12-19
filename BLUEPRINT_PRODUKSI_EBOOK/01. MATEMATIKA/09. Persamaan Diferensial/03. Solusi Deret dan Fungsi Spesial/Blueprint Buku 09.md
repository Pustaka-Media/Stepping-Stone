<h1>Titik Singular dan Metode Frobenius</h1>

<h2>Daftar Bab Buku 09</h2>

<p><strong>Batas Cakupan:</strong> titik singular reguler, persamaan indeks, tiga kasus Frobenius, serta perilaku solusi di sekitar singularitas; solusi sekitar titik biasa menjadi milik Buku 08, teori deret daya serta konvergensinya menjadi milik cabang Calculus Buku 30–31.</p>

<details>
<summary><h2>Bab 1: Gagasan titik singular</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan gagasan titik singular pada PDB linear homogen orde dua ketika koefisien terdepan a₂(x) bernilai nol. Pembahasan meliputi bentuk standar, pemisahan akar real dan kompleks, serta pemeriksaan awal persamaan indeks.</p>

  <details>
  <summary><h3>A. Koefisien terdepan nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan seluruh titik singular suatu PDB linear homogen orde dua dari persamaan a₂(x) = 0.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk umum a₂(x)y'' + a₁(x)y' + a₀(x)y = 0</li>
    <li>Normalisasi ke y'' + P(x)y' + Q(x)y = 0 dengan P = a₁/a₂, Q = a₀/a₂</li>
    <li>Akar real dan akar kompleks sebagai kandidat singularitas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik x₀ disebut titik singular bila P(x) = a₁(x)/a₂(x) atau Q(x) = a₀(x)/a₂(x) tidak analitik di x₀ (Boyce, DiPrima, &amp; Meade, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi a₂(x). 2. Selesaikan a₂(x) = 0 di ℂ. 3. Periksa apakah faktor (x − x₀) terhapus oleh a₁(x) dan a₀(x).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada x(x−2)y'' + 3y' + xy = 0, a₂(x) = x(x−2) = 0 memberi titik singular x = 0 dan x = 2. Latihan: Tentukan semua titik singular real dari (x² − 9)y'' + 2xy' − y = 0 (jawaban: x = 3 dan x = −3).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau identifikasi awal titik singular; klasifikasi reguler vs tak reguler dibahas pada Bab 2 dan 3.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat bagi contoh kasus Subbab 1.B dan seluruh uji kereguleran Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap titik dengan a₂(x₀) = 0 selalu tak terhindarkan padahal faktor (x − x₀) kadang habis dibagi oleh a₁ dan a₀.</p>

  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan PDB yang memiliki singularitas real dari yang hanya memiliki singularitas kompleks.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Analisis x(x−2)y'' + 3y' + xy = 0 di x = 0 dan x = 2</li>
    <li>Analisis (x²+1)y'' + xy' − y = 0 dengan akar x = ±i</li>
    <li>Pengaruh singularitas kompleks terhadap jari-jari konvergensi R</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jarak dari pusat ekspansi x₀ ke singularitas kompleks terdekat z_s menentukan batas bawah R = |z_s − x₀| (Zill, 2018).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Faktorkan a₂(x) atas ℂ. 2. Kelompokkan akar real dan akar kompleks. 3. Hitung jarak |z_s − x₀| dari pusat x₀.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada (x²+1)y'' + xy' − y = 0, tidak ada titik singular real, namun akar kompleks x = ±i membatasi deret di x = 0 hingga R = |i − 0| = 1. Latihan: Tentukan jarak singularitas terdekat dari x = 0 untuk (x² + 4)y'' + y' − 2y = 0 (x = ±2i, R = 2).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konstruksi deret daya di sekitar titik biasa (milik Buku 08).</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas Subbab 1.A ke konteks domain kompleks sebelum pemeriksaan Subbab 1.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan (x²+1)y'' + y = 0 memiliki jari-jari konvergensi R = ∞ di x = 0 karena hanya memeriksa akar real.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi apakah calon titik x₀ benar-benar menghasilkan kutub pada P(x) atau Q(x).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyederhanaan pecahan rasional a₁/a₂ dan a₀/a₂</li>
    <li>Pengenalan singularitas yang dapat dihapus</li>
    <li>Validasi lewat substitusi numerik mendekati x₀</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Singularitas dapat dihapus terjadi bila lim_{x→x₀} P(x) dan lim_{x→x₀} Q(x) keduanya berhingga dan analitik (Simmons, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Faktorkan a₂, a₁, a₀. 2. Coret faktor bersama (x − x₀). 3. Periksa kembali penyebut P(x) dan Q(x) yang sudah disederhanakan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada x(x−1)y'' + x y' + x² y = 0, membagi x memberi P = 1/(x−1) dan Q = x/(x−1), sehingga x = 0 bukan titik singular (hanya x = 1). Latihan: Periksa apakah x = 2 singular pada (x−2)y'' + (x²−4)y' + (x−2)y = 0 (bukan singular setelah faktor x−2 dicoret).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku khusus pada koefisien polinomial/rasional sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Memvalidasi daftar titik singular Subbab 1.A–B.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memfaktorkan a₁(x) dan a₀(x) sebelum menyimpulkan sebuah akar penyebut adalah titik singular.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun kesimpulan ringkas lokasi singularitas beserta batas bawah jari-jari konvergensi R.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan titik biasa vs titik singular</li>
    <li>Penentuan selang terbuka konvergensi (x₀ − R, x₀ + R)</li>
    <li>Pemilihan apakah perlu metode deret biasa atau Frobenius</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan titik biasa memuat semua x ∈ ℂ tempat P dan Q sama-sama analitik (Boyce, DiPrima, &amp; Meade, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftarkan seluruh akar P dan Q setelah disederhanakan. 2. Tandai pusat ekspansi x₀. 3. Simpulkan status x₀ dan batas R.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk x(x−2)y'' + 3y' + xy = 0, x = 0 dan x = 2 adalah singular; di sekitar x₀ = 0, jarak ke singular lain (x = 2) memberi R = 2. Latihan: Tentukan batas R di x₀ = 1 untuk x(x−4)y'' + y' + y = 0 (jarak ke 0 adalah 1, ke 4 adalah 3 → R = 1).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung deret solusi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan dari klasifikasi dasar menuju latihan Subbab 1.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih jarak terjauh (3) sebagai R alih-alih jarak terdekat (1).</p>

  </details>

  <details>
  <summary><h3>E. Latihan menguji singularitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyaring lokasi singularitas secara cepat dan akurat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>PDB rasional dengan penyebut kuadrat</li>
    <li>PDB dengan koefisien trigonometri sederhana</li>
    <li>Pengujian di x₀ = 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi sin x / x memiliki deret Taylor 1 − x²/6 + x⁴/120 − ... sehingga analitik di x = 0 (Zill, 2018).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bentuk P(x) dan Q(x). 2. Cari titik nol penyebut. 3. Uji limit untuk potensi singularitas yang dapat dihapus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada x y'' + (sin x)y' + x y = 0, P(x) = sin x / x (analitik di 0, limit 1) dan Q(x) = 1 → x = 0 adalah titik biasa! Latihan: Uji x = 0 pada (x² + 1)y'' + (1/x)y' + y = 0 (singular di x = 0 dan x = ±i).</p>

  <h4>Batas Cakupan</h4>
  <p>Evaluasi fungsi transenden dibatasi pada fungsi elementer umum (sin, cos, exp).</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan Subbab 1.A–D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung x = 0 sebagai titik singular pada xy'' + (sin x)y' + y = 0 tanpa mengecek pembatalan x oleh sin x.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa persamaan indeks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kapan limit p₀ = lim_{x→0} xP(x) dan q₀ = lim_{x→0} x²Q(x) terdefinisi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung limit awal p₀ dan q₀ di x = 0</li>
    <li>Bentuk kuadrat F(r) = r(r−1) + p₀ r + q₀</li>
    <li>Keterkaitan tanda p₀, q₀ terhadap akar r</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan indeks hanya terdefinisi bila kedua limit p₀ dan q₀ ada dan berhingga (Simmons, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bentuk x P(x) dan x² Q(x). 2. Evaluasi limit saat x → 0. 3. Substitusikan ke F(r) = r(r−1) + p₀ r + q₀ = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada x(x−2)y'' + 3y' + xy = 0 di x = 0: p₀ = lim 3/(x−2) = −3/2, q₀ = lim x²/(x−2) = 0 → F(r) = r(r−1) − (3/2)r = r(r − 5/2) = 0 (r = 0, 5/2). Latihan: Hitung p₀, q₀ di x = 0 untuk x²y'' + 2xy' − 6y = 0 (p₀ = 2, q₀ = −6 → r = 2, −3).</p>

  <h4>Batas Cakupan</h4>
  <p>Penurunan rinci F(r) dari deret Frobenius dibahas penuh pada Bab 5.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan pratinjau awal menuju Bab 2 (titik singular reguler).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung p₀ dari limit P(x) langsung tanpa mengalikannya dengan x terlebih dahulu.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Titik singular reguler</h2></summary>

<p><strong>Catatan:</strong> Bab ini memformalkan uji titik singular reguler melalui analitisitas p(x) = (x − x₀)P(x) dan q(x) = (x − x₀)²Q(x), menggunakan contoh klasik persamaan Bessel dan Legendre.</p>

  <details>
  <summary><h3>A. Uji batas koefisien</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan uji analitisitas p(x) dan q(x) pada sembarang titik singular x₀.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi p(x) = (x − x₀)P(x) dan q(x) = (x − x₀)²Q(x)</li>
    <li>Syarat kutub paling tinggi orde 1 pada P dan orde 2 pada Q</li>
    <li>Evaluasi limit berhingga p₀ = p(x₀) dan q₀ = q(x₀)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik singular x₀ bersifat reguler jika p(x) dan q(x) analitik di x₀ (Boyce, DiPrima, &amp; Meade, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Normalisasi PDB. 2. Kalikan P dengan (x−x₀) dan Q dengan (x−x₀)². 3. Pastikan tidak ada kutub tersisa di x₀ dan fungsi memiliki deret Taylor di x₀.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada x²y'' + xy' + (x²−ν²)y = 0 (Bessel) di x₀ = 0, p(x) = 1 dan q(x) = x² − ν², keduanya polinomial (analitik), sehingga x = 0 singular reguler dengan p₀ = 1, q₀ = −ν². Latihan: Uji x = 0 pada x²y'' + (sin x)y' + y = 0 (p(x) = sin x / x → p₀ = 1, q(x) = 1 → q₀ = 1; reguler).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pembuktian teorema Fuchs tentang sifat global titik singular reguler di ∞.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 1 dan menjadi kebalikan dari uji tak reguler Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa limit p₀, q₀ berhingga tanpa mengecek bahwa p dan q analitik (mis. mengandung |x| atau √x).</p>

  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji titik singular tak nol x₀ = ±1 tanpa melakukan substitusi panjang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktorisasi 1 − x² = (1 − x)(1 + x)</li>
    <li>Evaluasi p(x) dan q(x) di x₀ = 1</li>
    <li>Simetri pemeriksaan di x₀ = −1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk Legendre, P(x) = −2x/(1−x²) dan Q(x) = n(n+1)/(1−x²) (Zill, 2018).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Di x₀ = 1, faktorkan 1 − x² = −(x − 1)(x + 1), lalu kalikan P dengan (x − 1) → p(x) = 2x/(x + 1) → p(1) = +1. 2. Kalikan Q dengan (x − 1)² → q(x) = −n(n+1)(x − 1)/(x + 1) → q(1) = 0. 3. Karena kedua limit berhingga dan analitik di x₀ = 1, simpulkan singular reguler.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di x₀ = −1, P(x) = −2x/(1−x²) = −2x/[(1−x)(1+x)], sehingga p(x) = (x+1)P(x) = −2x/(1−x) → p(−1) = −2(−1)/2 = +1; q(x) = (x+1)²Q(x) = n(n+1)(x+1)/(1−x) → q(−1) = 0; maka x = −1 juga singular reguler. Latihan: Uji reguleritas x = 1 pada (x−1)²y'' + (x²−1)y' + 3y = 0 (p₀ = 2, q₀ = 3 → reguler).</p>

  <h4>Batas Cakupan</h4>
  <p>Polinomial Legendre P_n(x) sendiri dipelajari lengkap pada buku Fungsi Spesial.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan uji Subbab 2.A pada titik singular x₀ ≠ 0.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah tanda saat menyederhanakan (x − 1)/(1 − x) menjadi +1 alih-alih −1, sehingga nilai p(1) tertulis −1 padahal seharusnya +1.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi kesalahan pangkat atau tanda saat mengevaluasi p(x₀) dan q(x₀).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengecekan batas atas orde kutub P (≤ 1) dan Q (≤ 2)</li>
    <li>Substitusi uji numerik x = x₀ + 0,01</li>
    <li>Pencocokan terhadap bentuk Cauchy-Euler lokal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan cepat: pada x₀ singular reguler, x₀ merupakan akar berlipat paling banyak 1 dari penyebut P dan 2 dari penyebut Q (Simmons, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek orde kutub masing-masing suku. 2. Evaluasi xP(x) dan x²Q(x) di x = 0,01 untuk mengonfirmasi tanda p₀ dan q₀.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Legendre di x = 1, substitusi x = 1,01 ke (x−1)P(x) = +2(1,01)/2,01 ≈ +1,005 → mendekati +1 (sesuai p₀ = +1). Latihan: Verifikasi q₀ = 0 pada x = 1 dengan x = 1,01 dan n = 2 (q(1,01) ≈ −6(0,01)/2,01 ≈ −0,03 → menuju 0).</p>

  <h4>Batas Cakupan</h4>
  <p>Uji numerik hanya bersifat pendamping; pembuktian tetap melalui penyederhanaan analitik.</p>

  <h4>Keterkaitan</h4>
  <p>Memvalidasi perhitungan Subbab 2.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan faktor negatif saat mengganti (1 − x) menjadi −(x − 1).</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menegaskan bahwa sekurang-kurangnya satu solusi Frobenius selalu eksis di titik singular reguler.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pernyataan ringkas Teorema Frobenius</li>
    <li>Daftar pasangan (p₀, q₀) dari Bessel dan Legendre</li>
    <li>Penentuan batas bawah R = jarak ke singular terdekat lainnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Fuchs/Frobenius menjamin minimal satu solusi berbentuk (x − x₀)^{r₁} ∑ a_n (x − x₀)^n konvergen pada selang terbuka berlubang dengan 0 &lt; |x − x₀| &lt; R; lihat rujukan (Boyce, DiPrima, &amp; Meade, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan x₀ reguler. 2. Cari singularitas terdekat lain x_s. 3. Nyatakan R ≥ |x_s − x₀|.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Bessel di x = 0, tidak ada singularitas lain sehingga R = ∞. Pada Legendre di x = 1, singularitas lain di x = −1 memberi R = |1 − (−1)| = 2. Latihan: Tentukan R pada x = 0 untuk x(x−3)y'' + 2y' − y = 0 (R = 3).</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti konvergensi penuh deret mayoran berada di literatur lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 2 dengan pembanding tak reguler Bab 3 (Boyce, DiPrima, &amp; Meade, 2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan kedua solusi pasti berupa deret Frobenius murni tanpa memeriksa selisih akar indeks.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa persamaan indeks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan F(r) = 0 secara tepat dari nilai (p₀, q₀) titik singular reguler.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bessel: r² − ν² = 0 → r = ±ν</li>
    <li>Legendre di x = 1: r(r−1) + r = r² = 0 → r = 0 ganda</li>
    <li>Verifikasi tanda p₀ pada Legendre di x = ±1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk Legendre di x = 1, P(x) = −2x/(1−x²) = +2x/[(x−1)(x+1)] sehingga p(1) = +1, q(1) = 0, dan F(r) = r(r−1) + r = r² = 0 (akar ganda r = 0) (Zill, 2018).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis (1−x²) = −(x−1)(x+1). 2. Maka P(x) = 2x/[(x−1)(x+1)] → p₀ = +1. 3. Maka F(r) = r(r−1) + 1·r + 0 = r² = 0 → r₁ = r₂ = 0 (akar sama!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Legendre di x = 1 memiliki p₀ = +1, q₀ = 0, sehingga F(r) = r² = 0 (r = 0 ganda; inilah sebabnya solusi kedua Q_n(x) memuat ln|1−x|). Pada Bessel, p₀ = 1, q₀ = −ν² → r² − ν² = 0 → r = ±ν. Latihan: Periksa F(r) di x = −1 untuk Legendre (p₀ = +1, q₀ = 0 → r = 0 ganda).</p>

  <h4>Batas Cakupan</h4>
  <p>Uji langsung menjamin konsistensi tanda pada Subbab 2.B dan 2.E.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan koreksi tanda penting sebelum melangkah ke Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Tanda minus pada faktor 1 − x² = −(x−1)(x+1) sangat mudah terlewat sehingga menghasilkan p₀ = −1 alih-alih +1.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Titik singular tak reguler</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah titik singular tak reguler tempat salah satu atau kedua fungsi p(x) = (x−x₀)P(x) dan q(x) = (x−x₀)²Q(x) gagal analitik, sekaligus menegaskan batas luar metode Frobenius.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan secara eksplisit fungsi mana (p atau q) yang gagal analitik di titik singular tak reguler.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>x³y'' + y' + xy = 0: p(x) = 1/x² gagal di x = 0</li>
    <li>x⁴y'' − y = 0: q(x) = −1/x² gagal di x = 0</li>
    <li>Munculnya singularitas esensial e^(±1/x)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik singular tak reguler memiliki kutub orde ≥ 2 pada P atau orde ≥ 3 pada Q (Bender &amp; Orszag, 1978).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Normalisasi y'' + P(x)y' + Q(x)y = 0. 2. Hitung p(x) = xP(x) dan q(x) = x²Q(x). 3. Bila salah satu meledak ke ∞ atau tak punya deret Taylor, tandai tak reguler.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada x⁴y'' − y = 0, P = 0 (ok) namun Q = −1/x⁴ → q(x) = −1/x² → tak terhingga di x = 0 (tak reguler). Solusinya mengandung e^(±1/x). Latihan: Tunjukkan x²y'' + (1/x)y' + y = 0 tak reguler di x = 0 (p(x) = 1/x² gagal).</p>

  <h4>Batas Cakupan</h4>
  <p>Teknik pencarian deret asimtotik/WKB untuk titik tak reguler berada di luar cakupan Buku 09.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kontras langsung terhadap Bab 2 (singular reguler).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap q(x) = −1/x² masih reguler karena hanya berbentuk pecahan sederhana.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melihat gejala aljabar ketika metode Frobenius dipaksakan pada titik tak reguler.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Munculnya suku x^{r−1} tanpa penyeimbang</li>
    <li>Deret koefisien divergen (jari-jari konvergensi nol)</li>
    <li>Persamaan indeks degenerat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada titik tak reguler, deret formal Frobenius sering memiliki R = 0 atau gagal menghasilkan persamaan kuadrat r (Boyce, DiPrima, &amp; Meade, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Coba substitusi y = x^r ∑ a_n x^n. 2. Identifikasi pangkat paling kecil. 3. Amati hilangnya suku r(r−1) dari pangkat terendah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada x³y'' + y' + xy = 0, substitusi x^r memberi r(r−1)x^{r+1} + r x^{r−1} + x^{r+1} = 0. Pangkat terkecil adalah x^{r−1} dengan koefisien r = 0 (hanya satu akar linear, bukan kuadrat!). Latihan: Tunjukkan x²y'' + y' + y = 0 memberi pangkat terkecil r x^{r−1} = 0 (gagal membentuk indeks kuadrat).</p>

  <h4>Batas Cakupan</h4>
  <p>Demonstrasi sebatas pembuktian mengapa perlu berhenti sebelum menghitung rekursi.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat temuan Subbab 3.A.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksa meneruskan relasi rekursi dari persamaan indeks linear r = 0 padahal solusi sebenarnya bersifat esensial.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyimpulkan dengan tepat kapan harus menghentikan metode Frobenius dan beralih ke referensi lanjutan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kapan stop rule aktif</li>
    <li>Daftar alternatif di luar Buku 09 (substitusi eksponensial, WKB, numerik)</li>
    <li>Pemeriksaan ulang apakah ada titik x₀ lain yang reguler</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Metode WKB dan keseimbangan dominan (*dominant balance*) dibahas rinci oleh Bender &amp; Orszag (1978).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan x₀ benar-benar tak reguler. 2. Hentikan Frobenius di x₀. 3. Rekomendasikan analisis sekitar titik biasa lain atau metode asimtotik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk x⁴y'' − y = 0, x = 0 tak reguler sehingga Frobenius dihentikan; namun x₀ = 1 adalah titik biasa sehingga deret biasa di sekitar x = 1 masih valid dengan R = 1. Latihan: Tentukan apakah x³y'' + y' + y = 0 dapat diekspansi dengan deret biasa di x₀ = 1 (ya, R = 1).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus WKB penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Mengarahkan keputusan praktis dari Subbab 3.A–B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyerah total pada sebuah PDB padahal ekspansi di sekitar titik biasa x₀ ≠ 0 masih sangat layak.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendokumentasikan alasan penolakan metode Frobenius secara transparan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom: PDB, Titik x₀, Uji yang Gagal (p atau q), Rekomendasi Alternatif</li>
    <li>Catatan perilaku esensial bila diketahui</li>
    <li>Penanda batas R = 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Standar pencatatan memisahkan bukti analitik dari dugaan numerik (Zill, 2018).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis ekspresi p(x) dan q(x). 2. Tandai fungsi yang gagal beserta orde kutubnya. 3. Tulis rekomendasi langkah lanjut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'x⁴y'' − y = 0 di x = 0: q(x) = −1/x² (kutub orde 4 pada Q) → Tak Reguler → Stop Frobenius; gunakan transformasi t = 1/x atau WKB.' Latihan: Tulis entri catatan serupa untuk x²y'' + y' + y = 0 di x = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus untuk dokumentasi diagnostik Bab 3.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup analisis sebelum latihan penyaringan Subbab 3.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menulis 'tidak bisa diselesaikan' tanpa menyebut fungsi p(x) atau q(x) mana yang gagal.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menguji singularitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasikan tiga PDB bertingkat tanpa tertukar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji PDB berorde kutub 1, 2, dan 3</li>
    <li>Pemeriksaan pembatalan faktor x</li>
    <li>Verifikasi keputusan metode</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Klasifikasi lengkap mengacu pada definisi Boyce, DiPrima, &amp; Meade (2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Normalisasi tiap PDB. 2. Cek P dan Q (titik biasa?). 3. Jika gagal, cek xP dan x²Q (singular reguler?). 4. Selain itu, tak reguler.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Klasifikasi di x = 0: (a) y'' + (1/x)y' + y = 0 → reguler; (b) y'' + (1/x²)y' + y = 0 → tak reguler; (c) y'' + x y' + y = 0 → biasa. Latihan: Klasifikasikan x³y'' + x²y' + xy = 0 di x = 0 (setelah dibagi x³: P = 1/x, Q = 1/x² → singular reguler!).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada klasifikasi di x = 0.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3 dan membuka konstruksi ansatz Frobenius pada Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menilai x³y'' sebagai tak reguler tanpa melihat bahwa a₁ dan a₀ juga mengandung faktor x.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Tebakan deret Frobenius</h2></summary>

<p><strong>Catatan:</strong> Bab ini membangun ansatz deret Frobenius y(x) = x^r ∑ a_n x^n, menurunkan turunan pertama dan keduanya, serta merapikan pergeseran indeks pangkat sebelum mengekstrak persamaan indeks.</p>

  <details>
  <summary><h3>A. Pangkat tak bulat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan ansatz Frobenius beserta turunan y' dan y'' pada domain x &gt; 0.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk y(x) = ∑_{n=0}^∞ a_n x^{n+r}, a₀ ≠ 0</li>
    <li>Turunan suku demi suku y' dan y''</li>
    <li>Penggunaan |x|^{n+r} bila domain mencakup x &lt; 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat a₀ ≠ 0 memastikan r benar-benar pangkat terendah deret (Boyce, DiPrima, &amp; Meade, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Asumsikan x &gt; 0. 2. Tulis y = ∑ a_n x^{n+r}. 3. Turunkan y' = ∑ (n+r) a_n x^{n+r−1} dan y'' = ∑ (n+r)(n+r−1) a_n x^{n+r−2}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk r = 1/2, tiga suku pertama adalah y = a₀ x^{1/2} + a₁ x^{3/2} + a₂ x^{5/2}; y' = (1/2)a₀ x^{−1/2} + (3/2)a₁ x^{1/2} + (5/2)a₂ x^{3/2}. Latihan: Tulis turunan kedua y'' untuk r = −1/2 hingga suku x^{−1/2} (a₀(3/4)x^{−5/2} + a₁(−1/4)x^{−3/2} + a₂(3/4)x^{−1/2}).</p>

  <h4>Batas Cakupan</h4>
  <p>Justifikasi konvergensi diferensiasi suku demi suku diserahkan ke cabang Calculus.</p>

  <h4>Keterkaitan</h4>
  <p>Memanfaatkan hasil klasifikasi Bab 2 untuk memulai penyelesaian.</p>

  <h4>Kesalahan umum</h4>
  <p>Memulai indeks turunan y' dari n = 1 seperti deret biasa, padahal untuk r ≠ 0 suku n = 0 tidak hilang!</p>

  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyamakan seluruh pangkat x menjadi x^{n+r} dengan pergeseran indeks yang benar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi y, y', y'' ke 2x²y'' + 3xy' − y − xy = 0</li>
    <li>Pergeseran indeks pada suku −x y (k = n + 1)</li>
    <li>Pemisahan suku n = 0 dari n ≥ 1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pergeseran indeks mempertahankan nilai fungsi deret tanpa mengubah urutan suku (Zill, 2018).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kalikan faktor x^k ke dalam tiap sigma. 2. Ganti indeks pada suku x^{n+r+1} dengan m = n + 1 (n = m − 1). 3. Gabungkan semua jumlah untuk n ≥ 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 2x²y'' + 3xy' − (1+x)y = 0, suku x^r (n = 0) memberi [2r(r−1) + 3r − 1] a₀ = 0 → 2r² + r − 1 = 0 → r₁ = 1/2, r₂ = −1. Untuk n ≥ 1 didapat [2(n+r)(n+r−1) + 3(n+r) − 1] a_n − a_{n−1} = 0. Latihan: Geser indeks suku x²y pada ∑ a_n x^{n+r} menjadi bentuk x^{n+r} (∑_{n=2}^∞ a_{n−2} x^{n+r}).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengambilan koefisien dan penyelesaian deret lengkap diteruskan pada Bab 5–9.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Subbab 4.A pada satu PDB konkret.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah batas bawah sigma saat menggeser m = n + 1 (tertulis m = 0 alih-alih m = 1).</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi 2 suku pertama sebelum dan sesudah pergeseran indeks.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspansi manual 2 suku pertama tiap sigma</li>
    <li>Pengecekan koefisien a₀ dan a₁</li>
    <li>Uji konsistensi tanda</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip identitas deret pangkat menuntut koefisien tiap pangkat x^{k+r} identik nol (Simmons, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uraikan dua suku pertama dari sigma sebelum digeser. 2. Uraikan dua suku pertama sesudah digeser. 3. Pastikan hasilnya identik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebelum geser: −x ∑_{n=0}^∞ a_n x^{n+r} = −a₀ x^{r+1} − a₁ x^{r+2}. Sesudah geser: −∑_{n=1}^∞ a_{n−1} x^{n+r} = −a₀ x^{r+1} − a₁ x^{r+2} (identik!). Latihan: Cek kesamaan ∑_{n=0}^∞ a_n x^{n+r+2} dan ∑_{n=2}^∞ a_{n−2} x^{n+r} pada n = 2 dan n = 3.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada pemeriksaan simbolik dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Menghindari kesalahan indeks di Subbab 4.B sebelum menyimpulkan Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menuliskan a_{n+1} alih-alih a_{n−1} saat mengganti n + 1 menjadi n.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan templat dua persamaan hasil substitusi Frobenius.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku n = 0 → F(r) a₀ = 0</li>
    <li>Suku n ≥ 1 → relasi rekursi a_n terhadap a_{n−1}, …</li>
    <li>Alasan a₀ ≠ 0 mengunci nilai r</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>F(r) adalah polinomial kuadrat terhadap r yang hanya bergantung pada koefisien pangkat terendah (Boyce, DiPrima, &amp; Meade, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pisahkan pangkat x^r. 2. Bagi dengan a₀ ≠ 0 untuk memperoleh F(r) = 0. 3. Catat relasi rekursi untuk n ≥ 1 (atau n ≥ 2 bila ada lompatan x²).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 2x²y'' + 3xy' − (1+x)y = 0, diperoleh r₁ = 1/2, r₂ = −1, dan a_n = a_{n−1}/[(n+r)(2n+2r+1)−1]. Latihan: Sederhanakan penyebut rekursi untuk r₁ = 1/2 (n(2n + 3)).</p>

  <h4>Batas Cakupan</h4>
  <p>Kasus lompatan dua tingkat (x²) seperti Bessel dirinci di Bab 7–9.</p>

  <h4>Keterkaitan</h4>
  <p>Menyimpulkan Subbab 4.A–C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyelesaikan F(r) = 0 dengan memilih a₀ = 0 sehingga menghasilkan solusi trivial y ≡ 0.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menguji singularitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi kelayakan ansatz pada dua PDB latihan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji p₀ dan q₀ pada 2x²y'' + 3xy' − (1+x)y = 0</li>
    <li>Perbandingan dengan x³y'' + y = 0</li>
    <li>Validasi syarat a₀ ≠ 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ansatz Frobenius mensyaratkan titik singular reguler (Zill, 2018).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung P(x), Q(x). 2. Uji analitisitas xP dan x²Q di x = 0. 3. Bila lulus, terapkan ansatz.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk 2x²y'' + 3xy' − (1+x)y = 0, p(x) = 3/2 dan q(x) = −(1+x)/2 (reguler, p₀ = 3/2, q₀ = −1/2). Latihan: Pastikan ansatz valid untuk xy'' + (1+x)y' + y = 0 (p₀ = 1, q₀ = 0 → reguler).</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus di x = 0.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan disiplin pra-uji Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membagi dengan koefisien 2 pada 2x²y'' sehingga salah menulis p₀ = 3.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa persamaan indeks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memvalidasi pasangan akar r₁ = 1/2 dan r₂ = −1.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek jumlah akar r₁ + r₂ = 1 − p₀</li>
    <li>Cek hasil kali akar r₁ r₂ = q₀</li>
    <li>Cek substitusi F(1/2) dan F(−1)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Vieta: r₁ + r₂ = 1 − 3/2 = −1/2, r₁ r₂ = −1/2 (Simmons, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi F(1/2) = 2(1/4) + 1/2 − 1 = 0. 2. Evaluasi F(−1) = 2(1) − 1 − 1 = 0. 3. Cek selisih Δr = 3/2 ∉ Z (Kasus 1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kedua akar memenuhi F(r) = 0 dan Δr = 3/2 bukan bilangan bulat sehingga dua deret Frobenius murni dijamin ada. Latihan: Cek F(r) untuk 3x²y'' + 2xy' − (2+x)y = 0 (p₀ = 2/3, q₀ = −2/3 → r = 1, −2/3).</p>

  <h4>Batas Cakupan</h4>
  <p>Penjabaran rinci sifat akar indeks berlanjut di Bab 5.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4 dan membuka Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menghitung 2(1/2)(−1/2) = +1/2 alih-alih −1/2.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Persamaan indeks</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah persamaan indeks F(r) = r(r−1) + p₀ r + q₀ = 0 yang diekstrak dari suku berpangkat terkecil, lengkap dengan klasifikasi tiga kasus berdasarkan selisih akar r₁ − r₂.</p>

  <details>
  <summary><h3>A. Dari suku berpangkat terkecil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan persamaan indeks baik lewat substitusi deret maupun langsung dari rumus p₀, q₀.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspansi p(x) = ∑ p_n x^n dan q(x) = ∑ q_n x^n</li>
    <li>Pengambilan suku n = 0</li>
    <li>Rumus ringkas F(r) = r(r−1) + p₀ r + q₀ = 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Akar r₁, r₂ disebut eksponen singularitas (Boyce, DiPrima, &amp; Meade, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Normalisasi ke x²y'' + x p(x)y' + q(x)y = 0. 2. Baca p₀ = p(0) dan q₀ = q(0). 3. Susun r² + (p₀ − 1)r + q₀ = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada x²y'' + 4xy' + (2 − x²)y = 0, p₀ = 4, q₀ = 2 → r(r−1) + 4r + 2 = r² + 3r + 2 = (r+1)(r+2) = 0 → r₁ = −1, r₂ = −2. Latihan: Tentukan F(r) untuk x²y'' − xy' + (1+x)y = 0 (r² − 2r + 1 = (r−1)² = 0 → r = 1 ganda).</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus untuk PDB orde dua linear homogen.</p>

  <h4>Keterkaitan</h4>
  <p>Memformalkan temuan Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung r₁ = −2 dan r₂ = −1 lalu mengira r₁ &gt; r₂ (padahal −1 &gt; −2!).</p>

  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali Kasus 1 (Δr ∉ Z), Kasus 2 (akar sama), dan Kasus 3 (Δr ∈ Z⁺) dari contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus akar berbeda bulat: r₁ = −1, r₂ = −2 (Δr = 1)</li>
    <li>Kasus akar sama: r₁ = r₂ = 1 (Δ = 0)</li>
    <li>Kasus bukan bulat: r₁ = 1/2, r₂ = −1/3 (Δr = 5/6)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiga kasus Frobenius ditentukan oleh Δr = r₁ − r₂ dengan Re(r₁) ≥ Re(r₂) (Zill, 2018).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung Δ = (p₀ − 1)² − 4q₀. 2. Selesaikan r₁, r₂. 3. Periksa keanggotaan Δr dalam Z.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada x²y'' + 4xy' + (2 − x²)y = 0, Δ = 9 − 8 = 1 → Δr = 1 ∈ Z⁺ (Kasus 3). Pada x²y'' − xy' + (1+x)y = 0, Δ = 4 − 4 = 0 (Kasus 2). Latihan: Klasifikasikan x²y'' + 2xy' − (1/4)y = 0 (r = (−1 ± √2)/2, Δr = √2 ∉ Z, Kasus 1).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan konstruksi deret tiap kasus dipecah ke Bab 6, 7, dan 8.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi peta penentu arah menuju Bab 6–8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira selisih r₁ − r₂ = 1/2 − (−1/2) = 1 masuk Kasus 1 karena akarnya pecahan, padahal selisihnya bulat (Kasus 3)!</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji ketepatan akar tanpa menyelesaikan ulang rumus ABC.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji r₁ + r₂ = 1 − p₀</li>
    <li>Uji r₁ r₂ = q₀</li>
    <li>Uji tanda akar negatif</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Vieta untuk r² + (p₀ − 1)r + q₀ = 0 (Simmons, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jumlahkan r₁ + r₂ dan cocokkan dengan 1 − p₀. 2. Kalikan r₁ r₂ dan cocokkan dengan q₀.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada r₁ = −1, r₂ = −2: jumlah = −3 = 1 − 4 (cocok), kali = 2 = q₀ (cocok). Latihan: Verifikasi apakah r = 2, 1 cocok untuk x²y'' − 2xy' + 2y = 0 (p₀ = −2, q₀ = 2 → 1−(−2) = 3 = 2+1, kali = 2; cocok!).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya memvalidasi F(r), belum memvalidasi koefisien a_n.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin akurasi akar sebelum membangun deret.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan pengubahan tanda −b/a pada rumus jumlah akar kuadrat.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memasangkan setiap nilai Δr ke teorema solusi Frobenius yang tepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Δr ∉ Z → Bab 6</li>
    <li>Δr = 0 → Bab 7</li>
    <li>Δr = N ∈ Z⁺ → Bab 8</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta tiga kasus mengikuti Boyce, DiPrima, &amp; Meade (2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Urutkan r₁ ≥ r₂. 2. Hitung Δr. 3. Arahkan ke prosedur bab yang sesuai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika r₁ = 1/3, r₂ = −2/3 maka Δr = 1 ∈ Z⁺ → masuk Kasus 3 (Bab 8). Latihan: Arahkan r₁ = 1, r₂ = −1/2 (Δr = 3/2 → Bab 6) dan r₁ = r₂ = 0 (Bab 7).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup akar kompleks konjugat berosilasi x^{α} cos(β ln x) secara panjang.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup sintesis Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasangkan r₁ = 1/3, r₂ = −2/3 ke Kasus 1 hanya karena keduanya pecahan.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa persamaan indeks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan tidak ada kesalahan urutan akar atau tanda koefisien.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan r₁ ≥ r₂</li>
    <li>Kebenaran p₀ dan q₀</li>
    <li>Status kasus 1/2/3</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konvensi baku menempatkan r₁ ≥ r₂ (Zill, 2018).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek a₂(x) sudah dinormalisasi. 2. Cek p₀, q₀. 3. Pastikan r₁ ≥ r₂.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk r = −2 dan r = −1, wajib ditetapkan r₁ = −1 dan r₂ = −2 agar Δr = +1 &gt; 0. Latihan: Tentukan r₁ dan r₂ dari akar {−3/2, −1/2} (r₁ = −1/2, r₂ = −3/2, Δr = 1).</p>

  <h4>Batas Cakupan</h4>
  <p>Checklist ringkas Bab 5.</p>

  <h4>Keterkaitan</h4>
  <p>Mengantar langsung ke Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menetapkan r₁ = −3/2 dan r₂ = −1/2 karena melihat angka 3/2 &gt; 1/2 tanpa tanda negatif.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Kasus akar berbeda bukan bulat</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Kasus 1 Frobenius ketika selisih akar indeks r₁ − r₂ bukan bilangan bulat, sehingga dua deret Frobenius murni yang bebas linier selalu diperoleh.</p>

  <details>
  <summary><h3>A. Dua deret bebas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa tidak muncul pembagian dengan nol baik pada r₁ maupun r₂.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyebut F(r₂ + n) ≠ 0 untuk semua n ≥ 1</li>
    <li>Bentuk y₁ = |x|^{r₁} ∑ a_n x^n dan y₂ = |x|^{r₂} ∑ b_n x^n</li>
    <li>Kebebasan linier otomatis karena rasio y₁/y₂ ~ x^{r₁−r₂} bukan konstanta</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Frobenius Kasus 1 (Boyce, DiPrima, &amp; Meade, 2017; Zill, 2018).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung r₁, r₂ dengan Δr ∉ Z. 2. Substitusi r₁ untuk memperoleh relasi a_n. 3. Substitusi r₂ untuk memperoleh relasi b_n. 4. Susun y = c₁ y₁ + c₂ y₂.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 2x²y'' − xy' + (1+x)y = 0, p₀ = −1/2, q₀ = 1/2 → 2r² − 3r + 1 = 0 → r₁ = 1, r₂ = 1/2 (Δr = 1/2 ∉ Z). Keduanya memberi deret murni. Latihan: Buktikan F(r₂ + n) ≠ 0 untuk n = 1, 2, 3 pada r₁ = 1, r₂ = 1/2 (1, 6, 15 ≠ 0).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kasus akar berbeda bilangan bulat.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan peta Kasus 1 dari Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira diperlukan suku ln|x| setiap kali salah satu akar berupa pecahan.</p>

  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung a₁, a₂ dan b₁, b₂ dari satu relasi rekursi umum.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Relasi umum a_n = −a_{n−1} / [(n+r−1)(2n+2r−1)]</li>
    <li>Untuk r₁ = 1: a₁ = −a₀/3, a₂ = +a₀/30</li>
    <li>Untuk r₂ = 1/2: b₁ = −b₀, b₂ = +b₀/6</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cek faktorisasi: 2(n+r)² − 3(n+r) + 1 = (n+r−1)(2n+2r−1) (Simmons, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi a_n untuk r = 1: n=1 → −a₀/(1·3) = −a₀/3; n=2 → −a₁/(2·5) = +a₀/30. 2. Evaluasi b_n untuk r = 1/2: n=1 → −b₀/(1/2·2) = −b₀; n=2 → −b₁/(3/2·4) = +b₀/6.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y₁(x) = x(1 − x/3 + x²/30 − ...) dan y₂(x) = x^{1/2}(1 − x + x²/6 − ...). Latihan: Hitung koefisien suku ketiga a₃ dan b₃ (a₃ = −a₀/630, b₃ = −b₀/90).</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas hingga orde n = 3 secara manual.</p>

  <h4>Keterkaitan</h4>
  <p>Penjabaran operasional Subbab 6.A.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memfaktorkan 2 pada (2n + 2r − 1) sehingga penyebut a₁ keliru menjadi 2.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi koefisien a₁, b₁ dan ketidaksamaan nol Wronskian.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji suku x² pada y₁(x) = x − x²/3</li>
    <li>Uji Wronskian dominan W(x, x^{1/2}) = −(1/2)x^{1/2}</li>
    <li>Pencocokan pangkat Abel W ~ x^{−p₀} = x^{1/2}</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Identitas Abel: W(x) = c exp(−∫ (−1/(2x)) dx) = c x^{1/2} (Boyce, DiPrima, &amp; Meade, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Substitusi y₁ = x − x²/3 ke 2x²y'' − xy' + (1+x)y. 2. Cek suku x²: 2(−2/3) − (−2/3) + (−1/3 + 1) = −4/3 + 2/3 + 2/3 = 0. 3. Hitung W(x, x^{1/2}).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: W(x, x^{1/2}) = x(1/2 x^{−1/2}) − 1(x^{1/2}) = −(1/2)x^{1/2} ≠ 0 untuk x &gt; 0 (cocok dengan Abel p₀ = −1/2!). Latihan: Verifikasi suku x^{3/2} pada y₂ = x^{1/2} − x^{3/2} (0 = 0).</p>

  <h4>Batas Cakupan</h4>
  <p>Uji hanya pada 2 suku awal.</p>

  <h4>Keterkaitan</h4>
  <p>Memvalidasi hasil Subbab 6.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menghitung turunan x^{1/2} sehingga Wronskian terlihat nol.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum solusi umum y(x) = c₁ y₁ + c₂ y₂ dan perilaku di x → 0^+.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penulisan c₁ y₁ + c₂ y₂</li>
    <li>Domain konvergensi (0, ∞)</li>
    <li>Keduanya terbatas menuju 0 saat x → 0^+</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas konvergensi mengikuti jarak ke singularitas terdekat lainnya (Zill, 2018).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gabungkan y₁ dan y₂ dengan konstanta sembarang c₁, c₂. 2. Cek tidak ada singularitas lain selain x = 0. 3. Catat perilaku x → 0^+.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y(x) = c₁ x(1 − x/3 + x²/30 − ...) + c₂ x^{1/2}(1 − x + x²/6 − ...), valid untuk 0 &lt; x &lt; ∞; keduanya → 0 saat x → 0^+. Latihan: Tulis solusi umum dan perilaku x → 0^+ untuk 2x²y'' + xy' − y = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Belum membahas penerapan syarat batas fisik.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum Kasus 1 sebelum beralih ke Bab 7 (akar sama).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan a₀ dan b₀ ke satu konstanta tunggal c₁.</p>

  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun ringkasan teknis satu blok untuk Kasus 1.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rekam (p₀, q₀, r₁, r₂, Δr)</li>
    <li>Rekam relasi rekursi umum dan 3 suku pertama</li>
    <li>Rekam hasil uji Abel</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keterlacakan merujuk pada Boyce, DiPrima, &amp; Meade (2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat identitas PDB dan akar. 2. Catat formula a_n, b_n. 3. Catat nilai uji Wronskian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: '2x²y'' − xy' + (1+x)y = 0: r₁ = 1, r₂ = 1/2 (Δr = 1/2); W ~ −(1/2)x^{1/2}; R = ∞.' Latihan: Tulis catatan ringkas serupa untuk 3x²y'' + 5xy' + (3x − 1)y = 0 (r₁ = 1/3, r₂ = −1).</p>

  <h4>Batas Cakupan</h4>
  <p>Format pendamping belajar Kasus 1.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 dan membuka Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Tidak mencatat nilai a₀ = 1 dan b₀ = 1 sebagai normalisasi suku pertama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Kasus akar sama</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas Kasus 2 Frobenius saat akar indeks kembar (r₁ = r₂). Solusi kedua wajib mengandung suku logaritmik y₁(x) ln|x| yang diturunkan melalui diferensiasi terhadap parameter r.</p>

  <details>
  <summary><h3>A. Tambahan logaritma</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan ansatz solusi kedua Kasus 2 dengan tepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kegagalan memperoleh solusi kedua dari r₂ karena r₂ = r₁</li>
    <li>Turunan ∂/∂r [x^r] = x^r ln x</li>
    <li>Bentuk y₂(x) = y₁(x) ln|x| + |x|^{r₁} ∑_{n=1}^∞ b_n x^n</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Metode Frobenius dengan parameter r: y₂ = [∂y(x,r)/∂r]_{r=r₁} (Boyce, DiPrima, &amp; Meade, 2017; Simmons, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bangun y(x, r) = x^r ∑ a_n(r) x^n menggunakan relasi rekursi. 2. Evaluasi y₁ = y(x, r₁). 3. Turunkan terhadap r lalu evaluasi di r = r₁ untuk memperoleh y₂.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Karena a_n(r) tetap bergantung pada r, diferensiasi terhadap r menghasilkan y₁ ln x + x^{r₁} ∑ a_n'(r₁) x^n. Latihan: Tunjukkan ∂/∂r (x^r / (r+1)) pada r = 0 sama dengan ln x − 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas penurunan konseptual; contoh numerik Bessel orde nol dibahas di Subbab 7.B.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan peta Kasus 2 dari Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap solusi kedua cukup x y₁(x) seperti pada PDB koefisien konstan, alih-alih y₁(x) ln|x|.</p>

  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung koefisien J₀(x) hingga x⁴ dan konstanta logaritmik b₂, b₄.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Akar ganda r₁ = r₂ = 0</li>
    <li>Deret J₀(x) = 1 − x²/4 + x⁴/64 − ...</li>
    <li>Koefisien b₂ = +1/4 dan b₄ = −3/128</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan harmonik H_m = 1 + 1/2 + ... + 1/m (Zill, 2018).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Relasi rekursi: (n+r)² a_n = −a_{n−2}. 2. Untuk r = 0, a_{2m} = (−1)^m / [4^m (m!)²]. 3. Turunan terhadap r memberi b_{2m} = (−1)^{m+1} H_m / [4^m (m!)²].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk m = 1 (x²): a₂ = −1/4, b₂ = +1/(4·1)·1 = +1/4. Untuk m = 2 (x⁴): a₄ = +1/64, b₄ = −(3/2)/(16·4) = −3/128. Latihan: Hitung a₆ dan b₆ untuk Bessel orde nol (a₆ = −1/2304, b₆ = +11/13824).</p>

  <h4>Batas Cakupan</h4>
  <p>Faktor skala normalisasi 2/π dan konstanta Euler-Mascheroni γ pada definisi baku Y₀(x) hanya disinggung sebagai catatan.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan metode Subbab 7.A pada persamaan kanonik Bessel.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa faktor 2 ketika menurunkan 1/(r+2m)² yang menghasilkan −2/(r+2m)³ lalu salah menilai H_m.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji koefisien b₂ = 1/4 langsung di dalam x²y'' + xy' + x²y = 0.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji J₀(x) = 1 − x²/4 + x⁴/64 hingga suku x⁴</li>
    <li>Hitung L[J₀ ln x] = 2x J₀'</li>
    <li>Pastikan L[b₂ x²] + 2x J₀' saling menghilangkan pada orde x²</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Operator Bessel: L[y] = x²y'' + xy' + x²y; L[J₀ ln x] = 2x J₀' (Simmons, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi 2x J₀' = 2x(−x/2) = −x². 2. Evaluasi L[b₂ x²] = (2 + 2) b₂ x² = 4 b₂ x². 3. Samakan 4 b₂ − 1 = 0 → b₂ = +1/4.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Cocok! b₂ = +1/4 tepat membatalkan suku −x² dari 2x J₀'. Latihan: Uji bahwa suku x⁴ dari 4·4·b₄ x⁴ + b₂ x⁴ + 2x(x³/16) = 0 memberi 16 b₄ + 1/4 + 1/8 = 0 → b₄ = −3/128.</p>

  <h4>Batas Cakupan</h4>
  <p>Uji manual berhenti pada orde x⁴.</p>

  <h4>Keterkaitan</h4>
  <p>Memvalidasi hasil Subbab 7.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menghitung 2x J₀' sebagai 2 J₀'/x (lupa faktor pengali x² dari operator Bessel).</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan solusi umum dan menentukan konstanta c₂ pada masalah fisik berhingga.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>y(x) = c₁ J₀(x) + c₂ y₂(x)</li>
    <li>J₀(0) = 1 vs y₂(x) ~ ln x → −∞</li>
    <li>Aturan c₂ = 0 untuk silinder/membran pejal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Domain konvergensi deret Bessel meliputi seluruh (0, ∞) (Boyce, DiPrima, &amp; Meade, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis kombinasi linier c₁ y₁ + c₂ y₂. 2. Evaluasi limit di x → 0^+. 3. Terapkan syarat keterbatasan fisik bila ada.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada getaran membran bundar pejal, y₂ → −∞ saat r → 0 memaksa c₂ = 0 sehingga hanya J₀(λr) yang dipakai. Latihan: Evaluasi J₀(1) menggunakan 3 suku (≈ 1 − 0,25 + 0,015625 = 0,765625; eksak ≈ 0,7652).</p>

  <h4>Batas Cakupan</h4>
  <p>Akar-akar J₀ lebih tinggi berada di buku Fungsi Spesial.</p>

  <h4>Keterkaitan</h4>
  <p>Menyimpulkan inti Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Mempertahankan suku ln x pada domain yang menyertakan pusat x = 0 dengan syarat suhu berhingga.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menguji singularitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa diskriminan Δ = (p₀ − 1)² − 4q₀ = 0 setelah uji reguleritas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji reguleritas xy'' + y' + xy = 0</li>
    <li>Uji reguleritas x²y'' − xy' + (1+x)y = 0</li>
    <li>Cek Δ = 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat akar sama: (p₀ − 1)² = 4q₀ (Zill, 2018).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan reguler. 2. Hitung p₀ dan q₀. 3. Periksa (p₀ − 1)² − 4q₀ = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada xy'' + y' + xy = 0, p₀ = 1, q₀ = 0 → Δ = (1−1)² − 0 = 0 (akar ganda r = 0). Latihan: Cek x²y'' + 5xy' + (4+x)y = 0 (p₀ = 5, q₀ = 4 → Δ = 16 − 16 = 0, r = −2 ganda).</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus untuk uji pra-Kasus 2.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan prasyarat Bab 2 &amp; 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap q₀ = 0 selalu berarti akar ganda padahal butuh p₀ = 1 juga.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa persamaan indeks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonfirmasi nilai r₁ menggunakan rumus cepat (1 − p₀)/2.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus r₁ = (1 − p₀)/2</li>
    <li>Pengecekan q₀ = r₁²</li>
    <li>Verifikasi Bessel ν = 0 dan x²y'' − xy' + (1+x)y = 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat Δ = 0, F(r) = (r − r₁)² = r² − 2r₁ r + r₁² (Simmons, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung r₁ = (1 − p₀)/2. 2. Pastikan r₁² = q₀. 3. Catat bentuk y₁ ln|x|.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada x²y'' + 5xy' + (4+x)y = 0, r₁ = (1−5)/2 = −2 dan (−2)² = 4 = q₀ (cocok!). Latihan: Cek x²y'' + 3xy' + (1+x)y = 0 (r₁ = −1, (−1)² = 1 = q₀).</p>

  <h4>Batas Cakupan</h4>
  <p>Audit khusus Kasus 2.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 menuju Kasus 3 pada Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis r₁ = (p₀ − 1)/2 (tanda terbalik).</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Kasus akar berbeda bulat</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas Kasus 3 Frobenius saat selisih akar indeks berupa bilangan bulat positif (r₁ − r₂ = N ∈ Z⁺). Solusi pertama dari r₁ selalu eksis, sedangkan solusi kedua dapat memiliki C ≠ 0 maupun C = 0.</p>

  <details>
  <summary><h3>A. Dua kemungkinan bentuk</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan kapan konstanta logaritmik C bernilai nol dan kapan tidak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Akar besar r₁ selalu menghasilkan solusi deret murni y₁</li>
    <li>Pada r₂, penyebut F(r₂ + N) = 0 muncul di langkah n = N</li>
    <li>Bila ruas kanan = 0 → C = 0; bila ≠ 0 → C ≠ 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Frobenius Kasus 3 (Boyce, DiPrima, &amp; Meade, 2017; Zill, 2018).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung y₁ dari r₁. 2. Uji rekursi dengan r₂ sampai n = N = r₁ − r₂. 3. Tentukan apakah 0·a_N = 0 (C = 0) atau kontradiksi (C ≠ 0).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bessel ν = 1/2 (r = ±1/2, N = 1) memberi 0·a₁ = 0 → C = 0. Sebaliknya Bessel ν = 1 (r = ±1, N = 2) memberi 0·a₂ = −a₀ → C ≠ 0. Latihan: Tentukan di n berapa faktor nol muncul untuk r₁ = 3, r₂ = 0 (di n = 3).</p>

  <h4>Batas Cakupan</h4>
  <p>Penghitungan eksplisit C dibahas pada Subbab 8.B dan Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi trio Kasus 1–3 Frobenius.</p>

  <h4>Kesalahan umum</h4>
  <p>Memukul rata bahwa semua selisih bilangan bulat wajib memuat suku ln|x|.</p>

  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan J₁(x) dan menunjukkan perbedaan munculnya suku logaritmik antara ν = 1 dan ν = 1/2.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>J₁(x) = x/2 − x³/16 + x⁵/384 − ...</li>
    <li>Kontradiksi 0·a₂ = −a₀ pada ν = 1</li>
    <li>Koefisien bebas a₁ pada ν = 1/2 menghasilkan cos x/√x dan sin x/√x</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi Bessel orde satu J₁(x) dan Y₁(x) (Simmons, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk ν = 1, rekursi [(n+r)² − 1] a_n = −a_{n−2}. Pada r = 1: n(n+2)a_n = −a_{n−2}. 2. Pada r = −1, n = 2: 0·a₂ = −a₀ (C ≠ 0). 3. Untuk ν = 1/2, r = −1/2, n = 1: 0·a₁ = 0 (C = 0).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ν = 1/2, y₁(x) = x^{1/2}(1 − x²/6 + x⁴/120 − ...) = x^{−1/2} sin x dan y₂(x) = x^{−1/2}(1 − x²/2 + x⁴/24 − ...) = x^{−1/2} cos x. Latihan: Tulis 3 suku pertama J₁(x) dengan normalisasi a₀ = 1/2 (x/2 − x³/16 + x⁵/384).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan bentuk integral Y₁(x).</p>

  <h4>Keterkaitan</h4>
  <p>Mengontraskan dua sub-kasus utama Subbab 8.A.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung rekursi Bessel ν = 1 memakai penyebut n(n+1) alih-alih n(n+2).</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan akurasi koefisien dan kebebasan linier kedua contoh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi J₁(x) = x/2 − x³/16 ke x²y'' + xy' + (x²−1)y</li>
    <li>Uji Wronskian x^{−1/2} sin x dan x^{−1/2} cos x</li>
    <li>Pencocokan terhadap rumus Abel W = c/x</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>W(u sin x, u cos x) = −u² sehingga untuk u = x^{−1/2}, W = −1/x (Boyce, DiPrima, &amp; Meade, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pada x³ dari J₁: (−1/16)(6 + 3 − 1) + 1/2 = −8/16 + 1/2 = 0 (benar!). 2. Hitung W(x^{−1/2} sin x, x^{−1/2} cos x) = −1/x ≠ 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji x³ pada J₁ memberi residu tepat 0. Latihan: Cek residu x⁵ pada J₁(x) = x/2 − x³/16 + x⁵/384 (1/384·(20+5−1) − 1/16 = 24/384 − 1/16 = 0!).</p>

  <h4>Batas Cakupan</h4>
  <p>Verifikasi terbatas pada 3 suku awal.</p>

  <h4>Keterkaitan</h4>
  <p>Memvalidasi Subbab 8.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa suku x²·(x/2) = x³/2 saat menguji koefisien x³ di operator Bessel.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih langkah aman (mulai dari r₁) untuk semua soal Δr = N ∈ Z⁺.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Selalu mulai dari r₁ ≥ r₂</li>
    <li>Uji apakah C = 0 atau C ≠ 0 sebelum membuang r₂</li>
    <li>Dampak pada perilaku di x → 0^+</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ringkasan mengikuti Zill (2018).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan r₁, r₂ dan N = r₁ − r₂. 2. Hitung y₁ dari r₁. 3. Uji r₂ pada n = N untuk status C.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ν = 1, J₁(0) = 0 (terbatas) dan Y₁ ~ −2/(πx) (divergen); pada ν = 1/2, sin x/√x → 0 (terbatas) dan cos x/√x → ∞ (divergen). Latihan: Prediksi keterbatasan di x = 0 untuk r₁ = 2, r₂ = 0 (y₁ → 0, y₂ → konstanta atau divergen).</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan lanjutan selisih 1 dan 2 diberikan di Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 8 menuju pendalaman rekursi Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Memulai dari akar kecil r₂ lalu panik saat bertemu 0·a_N = −a₀.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa persamaan indeks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji cepat apakah suatu PDB termasuk Kasus 3.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat √Δ = N ∈ Z⁺</li>
    <li>Validasi Vieta</li>
    <li>Koreksi bila salah tanda</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>F(r) = (r − r₁)(r − r₂) dengan r₁ − r₂ = √Δ (Simmons, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung Δ = (p₀ − 1)² − 4q₀. 2. Cek apakah √Δ bulat positif. 3. Pastikan r₁ − r₂ = √Δ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bessel ν = 1: p₀ = 1, q₀ = −1 → Δ = 0 + 4 = 4 = 2² → N = 2 (Kasus 3). Latihan: Cek Bessel ν = 3/2: p₀ = 1, q₀ = −9/4 → Δ = 9 = 3² → N = 3 (Kasus 3).</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus untuk audit Kasus 3.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira ν = 3/2 bukan Kasus 3 padahal selisih 3/2 − (−3/2) = 3 ∈ Z⁺.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Relasi rekursi Frobenius</h2></summary>

<p><strong>Catatan:</strong> Bab ini memusatkan perhatian pada penyusunan dan penyelesaian relasi rekursi Frobenius, termasuk penanganan suku awal n = 0, 1, 2 serta pengenalan pola koefisien berderet.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengekstrak relasi rekursi satu langkah dan menghitung 4 suku pertama kedua solusi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Akar indeks r₁ = 1/2 dan r₂ = 0 (Δr = 1/2 ∉ Z)</li>
    <li>Relasi (n+r)(2n+2r−1) a_n = (2n+2r−1) a_{n−1} → a_n = a_{n−1}/(n+r)</li>
    <li>Identifikasi bentuk tertutup e^x dan √x ∑ x^n / (n+1/2)!</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penyederhanaan faktor (2n+2r−1) sah selama faktor tersebut tidak nol untuk n ≥ 1 (Boyce, DiPrima, &amp; Meade, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Substitusi y = ∑ a_n x^{n+r} ke 2xy'' + y' − 2xy' − y = 0. 2. Samakan koefisien x^{n+r−1} untuk n ≥ 1. 3. Faktorkan (2n+2r−1) di kedua ruas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Koefisien x^{n+r−1} memberi [(n+r)(2n+2r−1)] a_n − [2(n+r−1)+1] a_{n−1} = 0 → (n+r)(2n+2r−1) a_n = (2n+2r−1) a_{n−1} → a_n = a_{n−1}/(n+r). Untuk r₂ = 0: a_n = a₀/n! → y₂(x) = e^x! Latihan: Tulis 3 suku pertama y₁(x) untuk r₁ = 1/2 (x^{1/2}(1 + 2x/3 + 4x²/15 + ...)).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada relasi rekursi dua-suku; relasi tiga-suku dibahas singkat pada Subbab 9.B.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan contoh Bab 4–8 dengan keterampilan aljabar rekursi.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoret faktor (2n+2r−1) tanpa mengecek apakah faktor tersebut bisa bernilai nol pada suatu n ≥ 1.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memvalidasi pola rekursi yang tereduksi ke fungsi elementer.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi y = e^x, y' = e^x, y'' = e^x</li>
    <li>Cek suku 2xe^x − 2xe^x = 0 dan e^x − e^x = 0</li>
    <li>Validasi koefisien y₁(x) hingga x^{5/2}</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi tertutup memberikan bukti absolut atas ketepatan relasi rekursi (Zill, 2018).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung 2x e^x + (1−2x)e^x − e^x. 2. Pastikan identik 0. 3. Cek suku x^{3/2} pada y₁ = x^{1/2} + (2/3)x^{3/2}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk y₁ = x^{1/2} + (2/3)x^{3/2}, suku x^{1/2} dari 2xy'' + y' − 2xy' − y adalah 2(2/3)(3/4) + (2/3)(3/2) − 2(1/2) − 1 = 1 + 1 − 1 − 1 = 0 (tepat!). Latihan: Cek suku x^{3/2} dengan a₂ = 4/15.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada pemeriksaan 3 suku pertama.</p>

  <h4>Keterkaitan</h4>
  <p>Memvalidasi Subbab 9.A.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menghitung 2(1/2) = 1 saat menjumlahkan koefisien x^{1/2}.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca struktur lompatan indeks langsung dari pangkat x yang muncul pada p(x) dan q(x).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lompatan 1: a_n bergantung pada a_{n−1}</li>
    <li>Lompatan 2: a_n bergantung pada a_{n−2} (seperti Bessel)</li>
    <li>Tiga-suku: a_n bergantung pada a_{n−1} dan a_{n−2}</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lompatan indeks mengikuti selisih pangkat x pada p(x) dan q(x) (Simmons, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Amati pangkat x pada p(x) dan q(x). 2. Pada lompatan 2, uji koefisien a₁ secara terpisah (biasanya a₁ = 0). 3. Tulis rumus eksplisit untuk indeks genap dan ganjil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Bessel, q(x) = x² − ν² memiliki lompatan 2, sehingga a_{2m} ditentukan dari a₀ dan koefisien ganjil a_{2m+1} = 0. Latihan: Tentukan jenis lompatan indeks untuk x²y'' + xy' + (x³ − 1)y = 0 (lompatan 3: a_n dari a_{n−3}).</p>

  <h4>Batas Cakupan</h4>
  <p>Solusi relasi tiga-suku cukup sampai 4 suku pertama.</p>

  <h4>Keterkaitan</h4>
  <p>Menyimpulkan pola umum dari Subbab 9.A–B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan semua relasi rekursi Frobenius selalu memisahkan koefisien genap dan ganjil.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan hasil rekursi secara rapi untuk keperluan pemeriksaan ulang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tuliskan domain indeks (n ≥ 1 atau n ≥ 2)</li>
    <li>Catat nilai khusus n = 1 bila berbeda</li>
    <li>Catat bentuk tertutup bila teridentifikasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi faktorial ganda atau gamma membantu meringkas pola a_n (Bender &amp; Orszag, 1978).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis F(r+n) a_n = ruas kanan. 2. Pisahkan persamaan n = 1 jika perlu. 3. Tulis minimal 4 suku pertama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: '2xy'' + (1−2x)y' − y = 0: r₂ = 0 → a_n = a_{n−1}/n (n ≥ 1) → y₂ = e^x; r₁ = 1/2 → a_n = a_{n−1}/(n+1/2) → y₁ = x^{1/2}(1 + 2x/3 + 4x²/15 + 8x³/105 + ...).' Latihan: Catat pola a_n untuk r₁ = 1/2 pada n = 4 (a₄ = 16/945).</p>

  <h4>Batas Cakupan</h4>
  <p>Notasi fungsi Gamma hanya diperkenalkan sebatas penyingkat.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan latihan Subbab 9.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menuliskan batas bawah n ≥ 1 sehingga persamaan terlihat meminta a_{−1}.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menguji singularitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan tidak ada kesalahan penyusunan p(x) sebelum menulis rekursi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Normalisasi 2xy'' + (1−2x)y' − y = 0</li>
    <li>Cek p(x) = (1−2x)/2 dan q(x) = −x/2</li>
    <li>Konfirmasi p₀ = 1/2, q₀ = 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada 2xy'' + (1−2x)y' − y = 0, membagi 2x memberi P = (1−2x)/(2x) dan Q = −1/(2x) (Boyce, DiPrima, &amp; Meade, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bagi PDB dengan 2x. 2. Hitung p = xP = 1/2 − x dan q = x²Q = −x/2. 3. Pastikan keduanya polinomial (R = ∞).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: p₀ = 1/2, q₀ = 0 → F(r) = r(r−1) + r/2 = r(r − 1/2) = 0 → r₁ = 1/2, r₂ = 0 (cocok!). Latihan: Pastikan reguleritas x = 0 untuk 2xy'' + (3+x)y' + y = 0 (p₀ = 3/2, q₀ = 0 → r₁ = 0, r₂ = −1/2).</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus verifikasi pra-rekursi.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 dan mengantar ke analisis perilaku dekat singularitas Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira q(x) = −1/(2x) gagal reguler karena lupa mengalikannya dengan x².</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Perilaku solusi dekat singularitas</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah perilaku asimtotik solusi Frobenius di sekitar x = 0⁺ menggunakan suku dominan x^r dan suku logaritmik ln|x|. Pembaca dilatih membedakan solusi yang terbatas, menuju konstanta, maupun divergen tanpa harus menjumlahkan seluruh deret.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan perilaku batas x → 0⁺ untuk kedua solusi bebas linier dari suku pertama deret Frobenius.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi akar indeks r₁ = 1/2 dan r₂ = −1/2 dari persamaan Bessel ν = 1/2</li>
    <li>Evaluasi nilai limit y₁(x) = x^(−1/2) sin x dan y₂(x) = x^(−1/2) cos x saat x → 0⁺</li>
    <li>Interpretasi keterbatasan fisik berdasarkan tanda pangkat r</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suku dominan solusi Frobenius di x → 0⁺ adalah a₀ x^r (Boyce, DiPrima, &amp; Meade, 2017; Simmons, 2016). Notasi f(x) ~ g(x) berarti lim_{x→0⁺} f(x)/g(x) = 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan akar indeks r₁ ≥ r₂. 2. Tulis bentuk asimtotik y₁(x) ~ a₀ x^{r₁}. 3. Bila C ≠ 0 pada kasus akar sama/bulat, bandingkan x^{r₁} ln x terhadap x^{r₂}. 4. Tarik kesimpulan limit saat x → 0⁺.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada x²y'' + xy' + (x² − 1/4)y = 0, r₁ = 1/2 memberi y₁(x) = x^(−1/2) sin x ≈ x^(1/2) − x^(5/2)/6 → 0 (terbatas di x = 0). Sebaliknya r₂ = −1/2 memberi y₂(x) = x^(−1/2) cos x ≈ x^(−1/2) → +∞. Latihan: Tentukan perilaku x → 0⁺ untuk kedua solusi x²y'' + xy' + (x² − 9/4)y = 0 (r₁ = 3/2 → 0, r₂ = −3/2 → ∞).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau perilaku lokal dekat x → 0⁺ pada titik singular reguler; tidak mencakup perilaku jauh x → +∞ atau deret asimtotik titik singular tak reguler.</p>

  <h4>Keterkaitan</h4>
  <p>Meneruskan hasil tiga kasus Frobenius pada Bab 6–8 dan menjadi dasar tabel klasifikasi Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap solusi selalu divergen bila ada pangkat negatif tanpa memeriksa apakah konstanta koefisien solusi kedua bernilai nol pada kondisi batas tertentu.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung galat relatif antara suku dominan Frobenius dan nilai fungsi eksak pada x kecil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan galat relatif pada x = 0,1 dan x = 0,5</li>
    <li>Pembandingan suku orde pertama vs orde kedua x^{r+2}</li>
    <li>Kriteria kecukupan aproksimasi asimtotik lokal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Galat relatif didefinisikan sebagai |y_eksak(x) − y_dom(x)| / |y_eksak(x)| × 100% (Zill, 2018).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung y_eksak(x) dari rumus tertutup atau jumlah parsial 4 suku. 2. Hitung y_dom(x) = a₀ x^r. 3. Evaluasi selisih dan galat relatif. 4. Tambah suku berikutnya bila galat &gt; 2%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk y₁(x) = x^(−1/2) sin x pada x = 0,1: y_dom = √0,1 ≈ 0,316228, sedangkan y_eksak = (sin 0,1)/√0,1 ≈ 0,315701; galat relatif = 0,167%. Pada x = 0,5, y_dom ≈ 0,707107 vs y_eksak ≈ 0,678010 (galat 4,29%). Latihan: Hitung galat relatif y₂(x) = x^(−1/2) cos x ≈ x^(−1/2) pada x = 0,2 (≈ 2,03%).</p>

  <h4>Batas Cakupan</h4>
  <p>Validasi numerik hanya pada selang 0 &lt; x ≤ 0,5; analisis konvergensi global deret daya berada di cabang Calculus.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji akurasi contoh kasus Subbab 10.A sebelum menyimpulkan kriteria keterbatasan pada Subbab 10.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan aproksimasi x^(1/2) dengan x^(−1/2) pada titik x = 0 langsung alih-alih mendekati melalui limit kanan x → 0⁺.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasikan sifat solusi di titik asal (menuju nol, konstanta tak nol, atau divergen) langsung dari pasangan (r₁, r₂, C).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pohon keputusan perilaku berdasarkan tanda r₁ dan r₂</li>
    <li>Pengaruh faktor ln|x| ketika r₁ = 0 atau r₁ − r₂ ∈ Z⁺</li>
    <li>Dampak kondisi fisik berhingga terhadap pemilihan konstanta c₂</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk r₁ = r₂ = 0, lim_{x→0⁺} ln x = −∞ namun lim_{x→0⁺} x^ε ln x = 0 untuk setiap ε &gt; 0 (Boyce, DiPrima, &amp; Meade, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa nilai r₁: jika r₁ &gt; 0 maka y₁ → 0; jika r₁ = 0 maka y₁ → a₀ ≠ 0; jika r₁ &lt; 0 maka |y₁| → ∞. 2. Untuk y₂, cek apakah C ≠ 0 dan r₂ ≤ 0. 3. Jika model fisik menuntut solusi berhingga, tetapkan c₂ = 0 untuk cabang divergen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Bessel orde nol (r₁ = r₂ = 0), J₀(0) = 1 (terbatas) dan Y₀(x) ~ (2/π) ln(x/2) → −∞ (divergen), sehingga masalah silinder pejal mewajibkan c₂ = 0. Latihan: Tentukan pasangan (y₁, y₂) yang berhingga di x = 0 untuk x²y'' + xy' + (x² − 4)y = 0 (J₂ → 0; Y₂ ~ −x^(−2) → −∞).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas keberadaan solusi lemah dalam ruang Sobolev; terbatas pada solusi klasik pada x &gt; 0.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum temuan Subbab 10.A–B untuk pencatatan terstruktur pada Subbab 10.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan x ln x divergen saat x → 0⁺, padahal berdasarkan aturan L'Hôpital limitnya sama dengan 0.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendokumentasikan perilaku kedua solusi secara konsisten dalam format ringkasan teknis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom wajib catatan: PDB, (r₁, r₂), suku dominan y₁/y₂, dan status di x = 0⁺</li>
    <li>Pencatatan rentang x saat galat suku pertama ≤ 1%</li>
    <li>Penandaan cabang solusi yang valid untuk syarat batas berhingga</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Orde suku sisa ditulis dengan notasi Big-O, misalnya y₁(x) = a₀ x^r (1 + O(x)) (Bender &amp; Orszag, 1978).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis PDB dalam bentuk standar. 2. Catat (r₁, r₂) dan selisih Δr = r₁ − r₂. 3. Catat ekspresi asimtotik dua suku pertama. 4. Tandai galat relatif di x = 0,1 dan keputusan keterbatasan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Entri untuk 2xy'' + y' + y = 0: r₁ = 1/2, r₂ = 0; y₁ ~ x^(1/2)(1 − x/3) → 0; y₂ ~ 1 − x → 1; keduanya terbatas di x = 0⁺. Latihan: Buat satu baris catatan serupa untuk xy'' + y' + xy = 0 (r₁ = r₂ = 0; J₀(2√x) → 1 terbatas, Y₀(2√x) ~ ln x → −∞).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku sebagai templat dokumentasi analitik Buku 09, bukan laporan laboratorium eksperimental.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan dari sintesis Subbab 10.C menuju latihan klasifikasi mandiri Subbab 10.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mencantumkan tanda nilai mutlak pada ln|x| ketika domain solusi diperluas ke x &lt; 0.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menguji singularitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyaring titik singular reguler dari tak reguler sebelum menerapkan taksiran suku dominan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Klasifikasi tiga PDB pembanding di x = 0</li>
    <li>Penghitungan p₀ dan q₀ untuk titik reguler</li>
    <li>Penentuan kelayakan metode Frobenius</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji reguleritas menuntut x P(x) dan x² Q(x) analitik di x = 0 (Zill, 2018).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bagi PDB dengan koefisien a₂(x). 2. Evaluasi limit p₀ = lim_{x→0} x P(x) dan q₀ = lim_{x→0} x² Q(x). 3. Jika keduanya ada dan fungsi analitik, lanjutkan ke persamaan indeks; jika tidak, hentikan metode Frobenius.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji x²(x+1)y'' + 2xy' − y = 0 di x = 0: p(x) = 2/(x+1) (analitik, p₀ = 2) dan q(x) = −1/(x+1) (analitik, q₀ = −1) → singular reguler; r² + r − 1 = 0 → r = (−1 ± √5)/2. Latihan: Uji x³y'' + (x+1)y' + xy = 0 di x = 0 (p(x) = (x+1)/x² tidak analitik → tak reguler).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada titik asal x = 0; pergeseran titik singular x₀ ≠ 0 dibahas ringkas sebagai catatan substitusi t = x − x₀.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan prasyarat Bab 2–3 dalam konteks analisis perilaku Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mencari akar indeks untuk titik singular tak reguler sehingga rumus F(r) tidak mencerminkan perilaku solusi sebenarnya.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa persamaan indeks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi hasil akar indeks memakai teorema Vieta (r₁ + r₂ = 1 − p₀ dan r₁r₂ = q₀).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan relasi Vieta untuk validasi cepat akar indeks</li>
    <li>Deteksi otomatis kasus akar sama lewat diskriminan (p₀ − 1)² − 4q₀ = 0</li>
    <li>Pemeriksaan konsistensi perilaku x^r dengan p₀</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan indeks r² + (p₀ − 1)r + q₀ = 0 memiliki jumlah akar 1 − p₀ dan hasil kali q₀ (Simmons, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Baca p₀ dan q₀. 2. Hitung Δ = (p₀ − 1)² − 4q₀. 3. Hitung akar r₁, r₂. 4. Cek ulang r₁ + r₂ = 1 − p₀ dan r₁ r₂ = q₀.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 2x²y'' + 3xy' − (1+x)y = 0, p₀ = 3/2, q₀ = −1/2. Vieta memberi r₁ + r₂ = 1 − 3/2 = −1/2 dan r₁ r₂ = −1/2. Akar r₁ = 1/2, r₂ = −1 memenuhi 1/2 + (−1) = −1/2 dan (1/2)(−1) = −1/2. Latihan: Cek dengan Vieta persamaan x²y'' + 5xy' + 4y = 0 (p₀ = 5, q₀ = 4 → r₁ = r₂ = −2).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku khusus untuk PDB linear homogen orde dua di titik singular reguler.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup pemeriksaan Bab 10 sekaligus menyiapkan data tabel pada Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis jumlah akar sebagai −p₀ alih-alih 1 − p₀ karena lupa suku −r dari turunan r(r − 1).</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Tabel akar indeks dan bentuk</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyusun tabel referensi kerja yang memetakan jenis akar indeks ke bentuk solusi umum Frobenius dan uji kebebasan linier. Setiap kolom dirancang operasional agar pembaca tidak tertukar antara ketiga kasus.</p>

  <details>
  <summary><h3>A. Kolom akar indeks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengekstrak dan menyusun seluruh parameter indeks suatu PDB ke dalam kolom tabel standar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Standar urutan r₁ ≥ r₂ (atau Re(r₁) ≥ Re(r₂))</li>
    <li>Klasifikasi selisih: bukan bulat, nol, atau bilangan bulat positif N</li>
    <li>Pencatatan jenis diskriminan (positif, nol, negatif kompleks)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi Δ = (p₀ − 1)² − 4q₀ dan Δr = r₁ − r₂ (Boyce, DiPrima, &amp; Meade, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Normalisasi ke bentuk x²y'' + x p(x)y' + q(x)y = 0. 2. Ambil p₀ = p(0), q₀ = q(0). 3. Selesaikan F(r) = 0 dan urutkan r₁ ≥ r₂. 4. Hitung Δr = r₁ − r₂.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk Bessel ν = 1/2 (p₀ = 1, q₀ = −1/4), Δ = 1, r₁ = 1/2, r₂ = −1/2, Δr = 1 ∈ Z⁺ (Kasus 3). Latihan: Isi kolom akar indeks untuk 3x²y'' + 5xy' + (3x − 1)y = 0 (p₀ = 5/3, q₀ = −1/3 → r₁ = 1/3, r₂ = −1, Δr = 4/3 ∉ Z).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup akar indeks untuk PDB orde tiga atau lebih tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Mengorganisasi hasil Bab 5 ke dalam struktur kolom tabel sebelum menentukan bentuk solusi pada Subbab 11.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menuliskan r₁ &lt; r₂ sehingga selisih Δr bernilai negatif dan memicu salah klasifikasi kasus.</p>

  </details>

  <details>
  <summary><h3>B. Kolom bentuk solusi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan ansatz lengkap y₁ dan y₂ tanpa menghilangkan suku x^{r₂} atau faktor ln|x|.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus 1 (Δr ∉ Z): dua deret Frobenius murni</li>
    <li>Kasus 2 (Δr = 0): wajib ada ln|x| dengan koefisien 1</li>
    <li>Kasus 3 (Δr = N ∈ Z⁺): faktor C bisa nol atau tak nol tergantung relasi rekursi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk y₂(x) = C y₁(x) ln|x| + |x|^{r₂} ∑_{n=0}^∞ b_n x^n dengan b₀ ≠ 0 (Zill, 2018).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cocokkan Δr terhadap tiga baris baku. 2. Tulis y₁(x) = |x|^{r₁} ∑ a_n x^n. 3. Pilih bentuk y₂(x) yang sesuai. 4. Tandai kolom 'Uji C = 0?' khusus untuk Kasus 3.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk r₁ = r₂ = 0 (Kasus 2), y₁ = ∑ a_n x^n dan y₂ = y₁ ln|x| + ∑_{n=1}^∞ b_n x^n (dengan b₀ = 0 atau disatukan ke y₁). Latihan: Tulis bentuk solusi untuk r₁ = 2, r₂ = 0 (Δr = 2 ∈ Z⁺: y₂ = C y₁ ln|x| + ∑_{n=0}^∞ b_n x^n).</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas bentuk solusi di x &gt; 0 (atau memakai |x| untuk x &lt; 0), belum menghitung koefisien rekursi rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi kolom input Subbab 11.A dan menjadi templat pengisian Subbab 11.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap C wajib tak nol setiap kali r₁ − r₂ adalah bilangan bulat positif, padahal Bessel ν = 1/2 memiliki C = 0.</p>

  </details>

  <details>
  <summary><h3>C. Contoh pengisian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengisi satu tabel pembanding utuh yang merangkum keempat tipe utama Frobenius.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Baris 1: 2x²y'' − xy' + (1+x)y = 0 (Kasus 1, r = 1, 1/2)</li>
    <li>Baris 2: Bessel ν = 0 (Kasus 2, r = 0, 0, C = 1)</li>
    <li>Baris 3–4: Bessel ν = 1/2 (Kasus 3, C = 0) dan ν = 1 (Kasus 3, C ≠ 0)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Simbol J_ν(x) dan Y_ν(x) merujuk pada fungsi Bessel jenis pertama dan kedua (Simmons, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung (p₀, q₀) tiap PDB. 2. Tentukan (r₁, r₂) dan Δr. 3. Tulis bentuk y₁, y₂ serta nilai C (0 atau ≠ 0). 4. Cantumkan catatan perilaku di x → 0⁺.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Baris Bessel ν = 1: p₀ = 1, q₀ = −1 → r₁ = 1, r₂ = −1, Δr = 2; y₁ = J₁(x) ~ x/2 → 0, y₂ = Y₁(x) = C J₁ ln x + x^(−1) ∑ b_n x^n (C ≠ 0, divergen x^(−1)). Latihan: Tambahkan baris ke-5 untuk xy'' + 2y' + xy = 0 (r₁ = 0, r₂ = −1, Δr = 1, C = 0, solusi sin x / x dan cos x / x).</p>

  <h4>Batas Cakupan</h4>
  <p>Nilai koefisien eksplisit J_ν dan Y_ν lanjutan dipelajari pada buku Fungsi Spesial berikutnya.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan struktur Subbab 11.A–B pada empat contoh utama Buku 09.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis y₂ = x^(−1) sin x untuk Bessel ν = 1/2 sebagai C = 0 namun lupa bahwa y₁ = x^(−1/2) sin x dan y₂ = x^(−1/2) cos x.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi bahwa setiap pasangan (y₁, y₂) pada tabel benar-benar membentuk basis ruang solusi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji identitas Abel W(x) = c exp(−∫ P(x) dx)</li>
    <li>Pengecekan kecocokan pangkat awal Wronskian W(x) ~ x^{−p₀}</li>
    <li>Pemeriksaan silang nilai C pada Kasus 3</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Wronskian W(y₁, y₂) = y₁ y₂' − y₁' y₂ ≠ 0 pada x &gt; 0 (Boyce, DiPrima, &amp; Meade, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung y₁ y₂' − y₁' y₂ dari suku dominan. 2. Bandingkan pangkat hasilnya dengan −p₀ dari rumus Abel exp(−∫ p₀/x dx) = x^{−p₀}. 3. Pastikan koefisien depannya tidak nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk Bessel (p₀ = 1), rumus Abel memberi W(x) = c/x. Untuk ν = 1/2, W(x^(−1/2) sin x, x^(−1/2) cos x) = −1/x (cocok, tak nol!). Latihan: Verifikasi pangkat Wronskian untuk 2x²y'' − xy' + (1+x)y = 0 (p₀ = −1/2 → W ~ x^(1/2)).</p>

  <h4>Batas Cakupan</h4>
  <p>Uji suku dominan hanya memastikan kebebasan linier lokal pada (0, R); tidak menentukan interval maksimum analitisitas.</p>

  <h4>Keterkaitan</h4>
  <p>Menvalidasi tabel contoh Subbab 11.C sebelum pemeriksaan persamaan indeks Subbab 11.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tanda minus pada rumus Abel exp(−∫ P(x) dx) sehingga pangkat Wronskian terbalik.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa persamaan indeks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merekonstruksi p₀ dan q₀ dari pasangan akar tabel untuk memastikan tidak ada salah hitung.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rekonstruksi p₀ = 1 − (r₁ + r₂)</li>
    <li>Rekonstruksi q₀ = r₁ r₂</li>
    <li>Pencocokan langsung dengan limit koefisien PDB awal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Identitas polinomial monik (r − r₁)(r − r₂) = r² − (r₁ + r₂)r + r₁ r₂ = r² + (p₀ − 1)r + q₀ (Simmons, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil (r₁, r₂) dari tabel. 2. Hitung jumlah s = r₁ + r₂ dan hasil kali t = r₁ r₂. 3. Pastikan 1 − s = p₀ dan t = q₀. 4. Tandai baris jika ada selisih.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari tabel r₁ = 1/2, r₂ = −1, diperoleh s = −1/2 → p₀ = 1 − (−1/2) = 3/2 dan t = −1/2 → q₀ = −1/2, cocok dengan 2x²y'' + 3xy' − (1+x)y = 0. Latihan: Cek ulang apakah (r₁, r₂) = (2, −1) cocok dengan x²y'' − xy' − 2y = 0 (p₀ = −1, q₀ = −2; s = 1 → 1−1 = 0 ≠ −1, artinya salah!).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku khusus pada koefisien terdepan bentuk standar x²y'' + x p(x)y' + q(x)y = 0.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 dan mempersiapkan pembaca mendeteksi kesalahan khas pada Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencocokkan koefisien q₀ tanpa membagi suku bebas PDB dengan koefisien x².</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan umum Frobenius</h2></summary>

<p><strong>Catatan:</strong> Bab ini menginventarisasi empat kesalahan paling sering terjadi dalam penerapan metode Frobenius beserta prosedur koreksinya. Pembaca dilatih mendiagnosis akar masalah sebelum menghitung ulang deret rekursi.</p>

  <details>
  <summary><h3>A. Lupa memeriksa kereguleran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali PDB yang tampak singular reguler tetapi sebenarnya tak reguler di x = 0.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kekeliruan membaca a₁(x) dan a₀(x) sebelum normalisasi</li>
    <li>Contoh gagalnya deret Frobenius pada titik singular tak reguler</li>
    <li>Daftar periksa 2 langkah wajib pra-Frobenius</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Normalisasi wajib: P(x) = a₁(x)/a₂(x), Q(x) = a₀(x)/a₂(x) (Boyce, DiPrima, &amp; Meade, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bagi seluruh persamaan dengan a₂(x). 2. Kalikan P dengan x dan Q dengan x². 3. Uji apakah kedua fungsi memiliki deret Taylor konvergen di x = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada x³y'' + x²y' + y = 0, membagi dengan x³ memberi P(x) = 1/x dan Q(x) = 1/x³. Maka p(x) = 1 (ok), tetapi q(x) = 1/x (gagal!) sehingga x = 0 tak reguler. Latihan: Perbaiki kesalahan mahasiswa yang menyebut x²y'' + y' + y = 0 reguler di x = 0 (p(x) = 1/x gagal!).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada kesalahan klasifikasi awal; tidak membahas teknik pemecahan titik tak reguler.</p>

  <h4>Keterkaitan</h4>
  <p>Mengulas ulang syarat Bab 2–3 dari sudut pandang pencegahan kesalahan.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mengambil koefisien a₁(0) sebagai p₀ padahal a₂(x) masih mengandung faktor x^k dengan k ≥ 2.</p>

  </details>

  <details>
  <summary><h3>B. Salah menyusun persamaan indeks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan letak salah tanda atau pangkat pada penurunan F(r) = 0.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Salah menulis turunan kedua sebagai r² alih-alih r(r − 1)</li>
    <li>Lupa memasukkan kontribusi x^r dari suku x y' atau y</li>
    <li>Kesalahan pergeseran indeks saat n = 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan indeks baku: F(r) = r(r − 1) + p₀ r + q₀ = 0 (Zill, 2018).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Substitusikan y = x^r (cukup suku pertama a₀ = 1). 2. Hitung r(r−1) a₂₀ + r a₁₀ + a₀₀ = 0. 3. Bandingkan dengan rumus r(r−1) + p₀ r + q₀ = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 2x²y'' − xy' + (1+x)y = 0, suku x^r menghasilkan 2r(r−1) − r + 1 = 0 → 2r² − 3r + 1 = 0 → r = 1, 1/2. Jika salah tulis 2r² − r + 1 = 0, diskriminan menjadi negatif (keliru!). Latihan: Temukan kesalahan yang menghasilkan r² + 2r − 1 = 0 untuk x²y'' + 2xy' − y = 0 (seharusnya r(r−1) + 2r − 1 = r² + r − 1 = 0).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk PDB linear homogen orde dua.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pencegahan kesalahan Bab 5 dan menyiapkan langkah Subbab 12.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyertakan suku x^{r+1} (seperti suku +x y) ke dalam persamaan indeks pangkat terkecil x^r.</p>

  </details>

  <details>
  <summary><h3>C. Salah memilih akar pertama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan mengapa akar besar r₁ selalu menghasilkan deret bebas gagal, sedangkan r₂ dapat memicu pembagian dengan nol.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Munculnya faktor F(r₂ + N) = F(r₁) = 0 di penyebut rekursi</li>
    <li>Contoh kebuntuan koefisien a_N pada akar kecil</li>
    <li>Aturan wajib selalu mulai dari r₁ ≥ r₂</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Relasi rekursi berbentuk F(r + n) a_n = −∑_{k=1}^n [p_k(r+n−k) + q_k] a_{n−k} (Simmons, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Urutkan akar r₁ ≥ r₂. 2. Selalu bangun y₁(x) dari r₁ terlebih dahulu karena F(r₁ + n) ≠ 0 untuk semua n ≥ 1. 3. Baru evaluasi kasus khusus r₂ bila diperlukan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Bessel ν = 1 (r₁ = 1, r₂ = −1), jika memakai r₂ = −1 maka pada n = 2 diperoleh (2−1+1)(2−1−1) a₂ = −a₀ → 0·a₂ = −a₀ (kontradiksi, a₀ ≠ 0!). Memakai r₁ = 1 memberi J₁(x) tanpa kendala. Latihan: Tunjukkan pada n berapa pembagian nol muncul bila memakai r₂ = −2 untuk r₁ = 1, r₂ = −2 (pada n = 3).</p>

  <h4>Batas Cakupan</h4>
  <p>Pada kasus khusus C = 0, ruas kanan juga bernilai nol sehingga a_N menjadi konstanta bebas; rinci di Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori Kasus 3 Bab 8 dengan praktik pencegahan kesalahan.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghentikan pencarian solusi dan menyatakan PDB tidak punya solusi hanya karena a_N gagal saat memakai r₂.</p>

  </details>

  <details>
  <summary><h3>D. Cara memperbaiki</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menelusuri titik kesalahan dan memperbaiki deret tanpa harus mengulang semua dari awal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Diagnostik 4 langkah: normalisasi → F(r) → indeks n → cek C ln|x|</li>
    <li>Substitusi balik 3 suku pertama ke PDB asli</li>
    <li>Koreksi tanda pada koefisien ganjil/genap</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji residu substitusi balik: L[y_N(x)] = O(x^{r + N + 1}) (Bender &amp; Orszag, 1978).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa apakah kontradiksi muncul di n = Δr (tanda harus ganti ke r₁ dan tambah ln|x|). 2. Cek ulang nilai p₀, q₀ dan Vieta. 3. Substitusikan 3 suku pertama ke PDB asli untuk melihat pangkat pertama yang tidak nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika y₁(x) = x(1 − x²/8) disubstitusi ke x²y'' + xy' + (x² − 1)y, suku x¹ memberi (0+1−1) = 0, suku x³ memberi (-6/8 - 3/8 + 1 + 1/8) = 0 (benar!). Bila salah tanda +x²/8, suku x³ menjadi +2 ≠ 0 sehingga salah tanda langsung terdeteksi. Latihan: Koreksi tanda suku kedua pada y₁(x) = 1 + x²/4 untuk Bessel ν = 0 (seharusnya 1 − x²/4).</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada verifikasi koefisien hingga orde N ≤ 4 secara manual.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi panduan perbaikan untuk latihan Bab 13 dan 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mengecek koefisien rekursi tanpa pernah mensubstitusikan balik hasil deret ke persamaan diferensial asli.</p>

  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun log koreksi singkat yang mencatat letak kesalahan, penyebab, dan bukti perbaikan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Format log 4 kolom: Langkah, Kesalahan Terdeteksi, Koreksi, Bukti Verifikasi</li>
    <li>Menghindari pengulangan salah tanda atau salah indeks</li>
    <li>Arsip belajar untuk latihan campuran</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Standar pencatatan mengikuti alur audit aljabar simbolik dasar (Boyce, DiPrima, &amp; Meade, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat langkah yang gagal. 2. Tuliskan penyebab spesifik (mis. lupa membagi x²). 3. Catat rumus yang benar. 4. Lampirkan hasil uji residu substitusi balik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Log untuk Bessel ν = 1: Langkah 'rekursi r₂ = −1' → Error 0·a₂ = −a₀ → Koreksi 'gunakan r₁ = 1 dan tambahkan C J₁ ln x pada y₂' → Bukti 'L[J₁] = O(x⁵)'. Latihan: Tulis 1 baris log koreksi untuk kesalahan lupa ln|x| pada kasus akar sama r₁ = r₂ = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Log bersifat personal untuk pendamping belajar mandiri, bukan format publikasi formal.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 dan mengantar pembaca masuk ke blok latihan intensif Bab 13–14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis 'salah hitung' tanpa merinci baris dan kaidah yang dilanggar sehingga kesalahan serupa mudah terulang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan singular reguler</h2></summary>

<p><strong>Catatan:</strong> Bab ini berisi paket latihan terpandu untuk titik singular reguler mencakup akar berbeda bukan bulat, akar sama, serta soal campuran lengkap dengan verifikasi substitusi balik.</p>

  <details>
  <summary><h3>A. Soal akar berbeda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dua solusi deret bebas linier lengkap beserta bentuk tertutup trigonometri bila ada.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penentuan akar indeks r₁ = 1/2 dan r₂ = 0</li>
    <li>Penurunan rekursi a_n = −a_{n−1}/[2(n+r)(2(n+r)−1)]</li>
    <li>Identifikasi bentuk tertutup cos√x dan sin√x</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Identitas deret sin u = ∑ (−1)^n u^{2n+1}/(2n+1)! dan cos u = ∑ (−1)^n u^{2n}/(2n)! (Zill, 2018).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bagi dengan 4x: p₀ = 1/2, q₀ = 0. 2. Selesaikan r(r−1) + r/2 = 0 → r₁ = 1/2, r₂ = 0. 3. Hitung 4 suku pertama tiap deret. 4. Cocokkan dengan deret fungsi elementer.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 4xy'' + 2y' + y = 0, r₂ = 0 memberi y₂(x) = 1 − x/2! + x²/4! − ... = cos(√x), dan r₁ = 1/2 memberi y₁(x) = √x (1 − x/3! + x²/5! − ...) = sin(√x). Latihan: Selesaikan 4xy'' + 2y' − y = 0 (hasil: cosh(√x) dan sinh(√x)).</p>

  <h4>Batas Cakupan</h4>
  <p>Membatasi Δr ∉ Z atau kasus khusus sederhana; soal Δr ∈ Z⁺ penuh ditangani di Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan metode Bab 6 pada latihan terstruktur.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap 1/2 − 0 bukan kasus berbeda sederhana padahal Δr = 1/2 ∉ Z sehingga dua deret Frobenius murni pasti eksis.</p>

  </details>

  <details>
  <summary><h3>B. Soal akar sama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun y₁(x) dari r = 0 dan suku y₂(x) = y₁(x) ln x + ∑ b_n x^n hingga orde x³.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan y₁(x) = ∑ x^n/(n!)²</li>
    <li>Penentuan b_n lewat diferensiasi terhadap parameter r: b_n = −2 H_n/(n!)²</li>
    <li>Verifikasi dua suku pertama y₂(x)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan harmonik H_n = 1 + 1/2 + ... + 1/n dengan H₁ = 1, H₂ = 3/2 (Simmons, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji x = 0: p₀ = 1, q₀ = 0 → r² = 0 (akar ganda). 2. Turunkan a_n(r) = a₀ / [(r+1)²…(r+n)²]. 3. Evaluasi y₁ = a_n(0) dan y₂ = ∂y/∂r|_{r=0}. 4. Hitung b₁, b₂, b₃.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk xy'' + y' − y = 0, y₁(x) = 1 + x + x²/4 + x³/36 + ... (I₀(2√x)). Turunan ∂a_n/∂r di r = 0 memberi b₁ = −2, b₂ = −3/4, b₃ = −11/108. Latihan: Cari 3 suku pertama y₁(x) untuk xy'' + y' + y = 0 (1 − x + x²/4 − ... = J₀(2√x)).</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas hingga orde n = 3 secara manual; bentuk asimtotik besar x diserahkan ke literatur fungsi Bessel.</p>

  <h4>Keterkaitan</h4>
  <p>Melatih metode Kasus 2 dari Bab 7 secara operasional.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung b₂ = −1/2 alih-alih −3/4 karena lupa menjumlahkan 1 + 1/2 pada bilangan harmonik H₂.</p>

  </details>

  <details>
  <summary><h3>C. Soal campuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi jenis titik dan kasus akar dari 3 PDB berbeda secara mandiri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>PDB-1: 2x²y'' + xy' − (1+2x)y = 0</li>
    <li>PDB-2: x²y'' + 3xy' + (1+x)y = 0</li>
    <li>PDB-3: (x−1)y'' + y' + y = 0 (geser t = x−1)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Substitusi translasi t = x − x₀ menjaga bentuk linear dan sifat analitisitas koefisien (Boyce, DiPrima, &amp; Meade, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan titik singular x₀. 2. Normalisasi dan hitung p₀, q₀. 3. Hitung Δr dan pilih kasus yang tepat. 4. Tulis bentuk solusi umum y(x) = c₁ y₁ + c₂ y₂.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: PDB-1 (2x²y'' + xy' − (1+2x)y = 0): p₀ = 1/2, q₀ = −1/2 → 2r² − r − 1 = 0 → r₁ = 1, r₂ = −1/2 (Δr = 3/2 ∉ Z, Kasus 1). Latihan: Klasifikasikan PDB-2 (p₀ = 3, q₀ = 1 → (r+1)² = 0, Kasus 2 akar ganda r = −1) dan PDB-3 di x₀ = 1 (p₀ = 1, q₀ = 0, Kasus 2 di t = x−1).</p>

  <h4>Batas Cakupan</h4>
  <p>Soal berfokus pada klasifikasi dan 2 suku pertama; tidak mengulang penurunan lengkap Bessel Bab 7–8.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji integrasi materi Bab 2–8 sebelum pembahasan rinci Subbab 13.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengembalikan variabel t = x − 1 ke x pada hasil akhir PDB-3.</p>

  </details>

  <details>
  <summary><h3>D. Pembahasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan proses pengerjaannya terhadap penurunan baku dan mengidentifikasi langkah yang melenceng.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penjabaran koefisien a₁, a₂, a₃ untuk soal akar berbeda dan akar sama</li>
    <li>Pengecekan titik rawan salah tanda pada (−1)^n</li>
    <li>Validasi dengan teorema Vieta</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan koefisien parsial memakai substitusi L[y_k] = O(x^{r+k+1}) (Zill, 2018).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cocokkan p₀ dan q₀. 2. Cocokkan F(r) = 0 dan pasangan akar. 3. Bandingkan relasi rekursi. 4. Uji hasil 3 suku dengan substitusi balik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada PDB-2 (x²y'' + 3xy' + (1+x)y = 0), substitusi y = ∑ a_n x^{n−1} memberi [(n−1)(n−2)+3(n−1)+1] a_n + a_{n−1} = 0 → n² a_n + a_{n−1} = 0 → a_n = (−1)^n a₀/(n!)². Latihan: Verifikasi suku x³ pada y₁ = x^(−1)(1 − x + x²/4 − x³/36).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada kunci soal Bab 13 saja.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi rujukan umpan balik bagi Subbab 13.A–C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap a₁ = −a₀/(1)² bernilai positif ketika menulis suku berderet bolak-balik.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menguji singularitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan jari-jari konvergensi minimal deret Frobenius dari jarak ke titik singular terdekat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktorisasi polinomial koefisien terdepan a₂(x)</li>
    <li>Penghitungan jarak kompleks |z_s − x₀|</li>
    <li>Pembedaan singular real vs kompleks</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika x₀ singular reguler dan x_s singular terdekat lainnya, jari-jari konvergensi deret Frobenius minimal R = |x_s − x₀| (Boyce, DiPrima, &amp; Meade, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Selesaikan a₂(x) = 0 di ℂ. 2. Hapus akar x₀ sendiri. 3. Hitung min |x_s − x₀| sebagai batas bawah R.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada x(x²+4)y'' + y' + y = 0 di x₀ = 0, akar lainnya adalah x = ±2i, sehingga R ≥ |2i − 0| = 2. Latihan: Tentukan batas bawah jari-jari konvergensi di x₀ = 0 untuk x(x−3)(x+1)y'' + 2y' − y = 0 (R ≥ 1).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan teorema konvergensi deret di bidang kompleks secara penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menambah aspek ketelitian domain sebelum melangkah ke Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan akar kompleks x = ±2i sehingga salah menebak jari-jari konvergensi sebagai ∞.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa persamaan indeks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaudit seluruh jawaban akar Bab 13 tanpa mengulang substitusi deret.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek cepat Δ = (p₀ − 1)² − 4q₀</li>
    <li>Cek jumlah dan hasil kali akar</li>
    <li>Klasifikasi ulang tiga kasus</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Relasi Vieta: r₁ + r₂ = 1 − p₀ dan r₁ r₂ = q₀ (Simmons, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Susun daftar (p₀, q₀, r₁, r₂) tiap soal. 2. Hitung r₁ + r₂ dan bandingkan dengan 1 − p₀. 3. Hitung r₁ r₂ dan bandingkan dengan q₀.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk 2x²y'' + xy' − (1+2x)y = 0 (p₀ = 1/2, q₀ = −1/2): r₁ + r₂ = 1 − 1/2 = 1/2 dan r₁ r₂ = −1/2; akar (1, −1/2) cocok. Latihan: Cek ulang x²y'' + 3xy' + (1+x)y = 0 (1 − 3 = −2 = −1 + (−1), 1 = (−1)(−1)).</p>

  <h4>Batas Cakupan</h4>
  <p>Audit khusus soal-soal Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 dan membuka latihan khusus akar bulat pada Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa Δr = 0 mensyaratkan Δ = 0, bukan p₀ = 0.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan akar bulat</h2></summary>

<p><strong>Catatan:</strong> Bab ini memusatkan latihan pada Kasus 3 Frobenius (r₁ − r₂ = N ∈ Z⁺), membandingkan situasi C = 0 (tanpa logaritma) dan C ≠ 0 (memerlukan suku logaritma).</p>

  <details>
  <summary><h3>A. Soal selisih satu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan kapan suku penyebut nol teratasi oleh ruas kanan nol sehingga kedua solusi bebas logaritma.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Akar indeks r₁ = 0 dan r₂ = −1 (Δr = 1)</li>
    <li>Munculnya identitas 0·a₁ = 0 (koefisien bebas)</li>
    <li>Bentuk tertutup y₁ = sin x / x dan y₂ = cos x / x</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Solusi spherical Bessel orde nol j₀(x) = sin x / x dan y₀(x) = −cos x / x (Zill, 2018).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Normalisasi: p₀ = 2, q₀ = 0 → r(r+1) = 0 → r₁ = 0, r₂ = −1. 2. Substitusi r₂ = −1 ke rekursi: n(n−1) a_n = −a_{n−2}. 3. Pada n = 1, 0·a₁ = 0 (C = 0!). 4. Susun dua deret bebas dari a₀ dan a₁.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk xy'' + 2y' + xy = 0 dengan r₂ = −1, a₀ bebas memberi x^(−1)(1 − x²/2! + x⁴/4! − ...) = cos x / x dan a₁ bebas memberi x^(−1)(x − x³/3! + ...) = sin x / x. Latihan: Tunjukkan bahwa xy'' + 2y' − xy = 0 juga memiliki C = 0 dengan solusi sinh x / x dan cosh x / x.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat ortogonalitas spherical Bessel.</p>

  <h4>Keterkaitan</h4>
  <p>Memperdalam Kasus 3 Bab 8 lewat kasus Δr = 1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan suku C ln x secara paksa padahal 0·a₁ = 0 sudah menghasilkan dua parameter bebas a₀ dan a₁.</p>

  </details>

  <details>
  <summary><h3>B. Soal selisih dua</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi kontradiksi 0·b₂ = −a₀ dan menentukan konstanta C serta suku awal Y₁(x).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Akar indeks r₁ = 1 dan r₂ = −1 (Δr = 2)</li>
    <li>Penurunan J₁(x) = ∑ (−1)^n (x/2)^{2n+1} / [n!(n+1)!]</li>
    <li>Munculnya suku logaritmik (C ≠ 0) pada n = 2</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk y₂(x) = C J₁(x) ln|x| + x^(−1) ∑_{n=0}^∞ b_n x^n dengan C ≠ 0 (Boyce, DiPrima, &amp; Meade, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cari y₁ = J₁(x) dari r₁ = 1. 2. Substitusi ansatz y₂ ke Bessel ν = 1. 3. Samakan koefisien x¹ untuk menentukan C = −b₀ (atau C = 2/π pada normalisasi standar). 4. Hitung suku berikutnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan r₁ = 1, n(n+2) a_n = −a_{n−2} → J₁(x) = x/2 − x³/16 + x⁵/384 − ... Pada y₂, koefisien x¹ dari C J₁ ln x memberi kontribusi C = −b₀ sehingga C ≠ 0 wajib ada. Latihan: Tunjukkan bahwa pada x²y'' + xy' + (x² − 4)y = 0 (Δr = 4), kontradiksi muncul di n = 4.</p>

  <h4>Batas Cakupan</h4>
  <p>Normalisasi penuh konstanta Euler-Mascheroni γ pada Y₁(x) tidak diwajibkan secara manual.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi perbandingan C = 0 (Subbab 14.A) dengan C ≠ 0 (Subbab 14.B).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa suku turunan 2x (C J₁'(x)/x) saat menyamakan pangkat x¹ untuk menghitung C.</p>

  </details>

  <details>
  <summary><h3>C. Soal campuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memprediksi apakah suku logaritmik muncul atau lenyap sebelum menyelesaikan seluruh deret.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji persamaan rekursi di n = N = r₁ − r₂</li>
    <li>Skenario selisih N = 1 dan N = 2 campuran</li>
    <li>Validasi lewat substitusi langsung</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kondisi C = 0 terpenuhi bila ruas kanan relasi rekursi pada n = N bernilai identik nol (Simmons, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cari r₁, r₂ dan N = r₁ − r₂. 2. Substitusi r = r₂ ke rekursi hingga n = N. 3. Cek apakah 0·a_N = 0 (C = 0) atau 0·a_N = k ≠ 0 (C ≠ 0).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada x²y'' + xy' + (x² − 1/4)y = 0 (ν = 1/2, r₁ = 1/2, r₂ = −1/2, N = 1): suku x^(−1/2) tidak ada di pengali x², sehingga pada n = 1 didapat 0·a₁ = 0 → C = 0. Latihan: Periksa xy'' + (1−x)y' − y = 0 di x = 0 (r = 0,0) vs x²y'' − 2xy' + (2+x)y = 0 (r₁ = 2, r₂ = 1, N = 1 → C ≠ 0).</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada N ∈ {1, 2, 3}.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Subbab 14.A–B menuju kunci pembahasan Subbab 14.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menebak C = 0 hanya karena N = 1 tanpa memeriksa suku x¹ di koefisien p(x) atau q(x).</p>

  </details>

  <details>
  <summary><h3>D. Pembahasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonfirmasi nilai koefisien C dan tiga suku pertama setiap solusi kasus akar bulat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rincian substitusi C J₁ ln x pada Bessel ν = 1</li>
    <li>Pembandingan struktur 0·a_N = 0 vs ≠ 0</li>
    <li>Verifikasi dua suku pada tiap solusi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rumus turunan (y₁ ln x)'' = y₁'' ln x + 2 y₁'/x − y₁/x² (Boyce, DiPrima, &amp; Meade, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung L[y₁ ln x] = 2x y₁' + (p(x) − 1) y₁ untuk bentuk operator x²y'' + xp y' + q y. 2. Tambahkan L[x^{r₂} ∑ b_n x^n] = 0. 3. Samakan koefisien pangkat x^{r₁} untuk menetapkan C.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk Bessel ν = 1, L[J₁ ln x] = 2x J₁'. Karena J₁ ~ x/2, 2x J₁' ~ x. Pada x^(−1) + b₂ x, suku x¹ adalah b₀ → C + b₀ = 0 ⇒ C = −b₀. Latihan: Verifikasi tanda pada 2xy'' + 4y' + y = 0 (r₁ = 0, r₂ = −1).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada kunci soal Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi umpan balik langsung bagi Subbab 14.A–C.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan suku 1/x² dari turunan kedua ln x saat menghitung operator L[y₁ ln x].</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa persamaan indeks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan kebenaran selisih N = r₁ − r₂ dan p₀, q₀ sebelum lanjut ke soal cerita Bab 15.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan selisih N = √Δ</li>
    <li>Validasi Vieta r₁ + r₂ = 1 − p₀, r₁ r₂ = q₀</li>
    <li>Konfirmasi syarat N ∈ Z⁺</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selisih akar bulat positif terjadi tepat ketika diskriminan Δ = (p₀ − 1)² − 4q₀ adalah kuadrat sempurna bilangan bulat positif N² (Simmons, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung Δ = (p₀ − 1)² − 4q₀. 2. Pastikan √Δ ∈ Z⁺. 3. Verifikasi r₁, r₂ dengan Vieta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk x²y'' + xy' + (x² − 1)y = 0, p₀ = 1, q₀ = −1 → Δ = 0 − 4(−1) = 4 = 2² → N = 2 (benar!). Latihan: Tentukan N dari Δ untuk x²y'' − 3xy' + (3+x)y = 0 (p₀ = −3, q₀ = 3 → Δ = 16 − 12 = 4 → N = 2).</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus untuk audit Kasus 3.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 sebelum penerapan fisik pada Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung Δ = p₀² − 4q₀ (lupa −1 pada p₀ − 1).</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Soal cerita solusi dekat titik nol</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerjemahkan masalah fisika dan teknik dengan simetri radial/sumbu ke PDB bersingularitas di x = 0 (atau r = 0), menyelesaikannya dengan Frobenius, dan menafsirkan solusi secara fisik.</p>

  <details>
  <summary><h3>A. Membaca persamaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca arti fisik tiap suku pada PDB getaran membran, dawai tergantung, dan konduksi panas silinder.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Getaran dawai tergantung: 2xy'' + 2y' + ω²y = 0</li>
    <li>Perpindahan panas silinder tunak: T'' + (1/r)T' = 0</li>
    <li>Membran bundar: r²R'' + rR' + (λ²r² − m²)R = 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Parameter λ = ω/c (bilangan gelombang), m ∈ {0, 1, 2, …} (mode sudut), T(r) suhu (Boyce, DiPrima, &amp; Meade, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi variabel bebas (jarak r atau x) dan terikat (simpangan atau suhu). 2. Cek batas domain r ∈ [0, R₀]. 3. Tentukan syarat batas fisik (mis. berhingga di r = 0).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada perpindahan panas silinder pejal T'' + (1/r)T' = 0, singularitas di r = 0 muncul akibat geometri koordinat silinder (faktor 1/r), bukan cacat material. Latihan: Tulis bentuk standar dan tentukan (p₀, q₀) untuk persamaan dawai tergantung x y'' + y' + (ω²/g) y = 0 (p₀ = 1, q₀ = 0).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada pembacaan model ODE 1D yang sudah diturunkan dari fisika; penurunan PDE 3D berada di cabang Fisika/Kalkulus Lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan metode Bab 1–14 ke konteks fisik nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira singularitas r = 0 berarti besaran fisik selalu meledak menjadi tak hingga, padahal salah satu solusi Frobenius tetap berhingga.</p>

  </details>

  <details>
  <summary><h3>B. Memilih metode</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih strategi tercepat tanpa menghitung deret yang sebenarnya punya bentuk elementer.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kapan cukup integrasi langsung (T'' + T'/r = 0)</li>
    <li>Kapan memakai J₀(2ω√(x/g)) untuk dawai tergantung</li>
    <li>Kapan membuang Y_m(λr) karena syarat berhingga di pusat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Transformasi u = 2√(α x) mengubah xy'' + y' + α y = 0 menjadi Bessel orde nol (Simmons, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek apakah q(r) = 0 (cukup integrasi orde satu). 2. Cek apakah koefisien murni konstanta kali pangkat r (Cauchy-Euler). 3. Bila mengandung r² − m², gunakan Bessel/Frobenius.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: T'' + (1/r)T' = 0 memiliki q = 0 → T(r) = c₁ ln r + c₂ (tanpa perlu deret). Sebaliknya r²R'' + rR' + (λ²r² − 0)R = 0 memerlukan Frobenius Kasus 2 (J₀ dan Y₀). Latihan: Tentukan metode tercepat untuk r²u'' + ru' − 4u = 0 (Cauchy-Euler: r², r^(−2)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup penyelesaian numerik beda hingga.</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan strategi hitung bagi Subbab 15.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan ekspansi deret Frobenius panjang untuk T'' + T'/r = 0 yang bisa diselesaikan dalam dua baris integrasi.</p>

  </details>

  <details>
  <summary><h3>C. Menghitung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung profil simpangan u(x) pada beberapa titik radial/vertikal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung 3 suku J₀(λr) = 1 − (λr)²/4 + (λr)⁴/64</li>
    <li>Terapkan syarat batas u(L) = 0 untuk estimasi mode pertama</li>
    <li>Hitung suhu dinding silinder berongga</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Akar positif pertama fungsi Bessel J₀ adalah z₁ ≈ 2,4048 (Zill, 2018).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Susun deret y₁ dari r₁. 2. Terapkan syarat berhingga di pusat (c₂ = 0). 3. Masukkan syarat batas di r = R₀ untuk mencari λ atau konstanta c₁.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Silinder berongga T(r) = c₁ ln r + c₂ dengan T(1) = 100 °C dan T(e) = 40 °C memberi c₂ = 100, c₁ = −60 → T(r) = 100 − 60 ln r; di r = 2 m, T(2) ≈ 58,41 °C. Latihan: Untuk membran R₀ = 1 m, hitung mode dasar λ₁ ≈ 2,4048 dan nilai J₀(2,4048) dengan 3 suku pertama (≈ 1 − 1,4458 + 0,5225 = 0,0767; butuh suku ke-4 agar mendekati 0).</p>

  <h4>Batas Cakupan</h4>
  <p>Aproksimasi frekuensi eigen hanya sampai orde 3–4 suku.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pemilihan metode Subbab 15.B menuju pemeriksaan fisik Subbab 15.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuang syarat batas r = 0 sehingga mempertahankan suku ln r pada silinder pejal.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai kewajaran hasil hitungan fisik sebelum menyajikannya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan dimensi argumen λr (harus tak berdimensi)</li>
    <li>Uji kesesuaian syarat batas T(1) dan T(e)</li>
    <li>Pemeriksaan keterbatasan simpangan di pusat r = 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Argumen fungsi transenden/Bessel (λr) wajib tak berdimensi: [λ] = m^(−1), [r] = m (Bender &amp; Orszag, 1978).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa satuan tiap parameter. 2. Substitusi titik batas ke rumus akhir. 3. Pastikan nilai solusi tetap berhingga dan monoton/berosilasi sesuai ekspektasi fisik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada T(r) = 100 − 60 ln r: T(1) = 100 °C (cocok), T(e) = 40 °C (cocok), dan karena suhu dalam lebih tinggi maka dT/dr = −60/r &lt; 0 (kalor mengalir keluar, konsisten!). Latihan: Cek satuan suku pertama dan kedua J₀(λr) = 1 − λ²r²/4 (keduanya tak berdimensi).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguji ketidakpastian pengukuran sensor eksperimen.</p>

  <h4>Keterkaitan</h4>
  <p>Memvalidasi hasil Subbab 15.C sebelum dirangkum pada Subbab 15.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan nilai sudut atau jari-jari dalam satuan cm sementara konstanta λ dalam m^(−1).</p>

  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyajikan jawaban soal cerita secara ringkas dan dapat diaudit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ringkasan model &amp; asumsi fisik</li>
    <li>Hasil analitik dan evaluasi numerik kunci</li>
    <li>Alasan penolakan solusi divergen</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Format pencatatan: Model → Akar &amp; Kasus → Solusi Fisik → Verifikasi Batas (Boyce, DiPrima, &amp; Meade, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis ulang persamaan &amp; syarat batas. 2. Sebutkan solusi yang dipertahankan dan yang dibuang beserta alasannya. 3. Cantumkan nilai numerik utama beserta satuan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Model membran bundar R₀ = 1 m (m = 0): R(r) = c₁ J₀(λr) dipilih karena Y₀(r) → −∞ di r = 0; frekuensi dasar sesuai λ₁ ≈ 2,405 m^(−1).' Latihan: Buat ringkasan 3 baris serupa untuk kasus silinder berongga T(r) = 100 − 60 ln r pada r ∈ [1, e] m.</p>

  <h4>Batas Cakupan</h4>
  <p>Format ringkas untuk penutup studi soal cerita Buku 09.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15 dan menjadi dasar estimasi perilaku Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Tidak menjelaskan mengapa salah satu konstanta integrasi ditetapkan nol.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir perilaku di titik nol</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih estimasi cepat perilaku solusi di sekitar x = 0⁺ menggunakan suku pertama/kedua Frobenius dan pembanding persamaan Cauchy-Euler tanpa perlu menyusun relasi rekursi panjang.</p>

  <details>
  <summary><h3>A. Contoh pembanding</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melihat bagaimana mengabaikan suku x² kecil di dekat nol menghasilkan aproksimasi Cauchy-Euler yang akurat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengurangan suku pangkat tinggi saat x ≪ 1</li>
    <li>Pembandingan r = ±ν pada kedua persamaan</li>
    <li>Perhitungan selisih pada x = 0,1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan Cauchy-Euler pembanding: x²y'' + p₀ xy' + q₀ y = 0 memiliki solusi tepat x^{r₁} dan x^{r₂} (Zill, 2018).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ganti p(x) → p₀ dan q(x) → q₀ untuk memperoleh PDB Euler pembanding. 2. Cari akar r₁, r₂. 3. Bandingkan nilai x^{r₁} terhadap deret Frobenius 2 suku.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk ν = 1, Euler memberi y_E = x, sedangkan J₁(x)/(1/2) = x − x³/8 + ... Pada x = 0,1: y_E = 0,100000 dan deret 2 suku = 0,099875 (selisih hanya 0,125%). Latihan: Bandingkan Euler vs 2 suku Frobenius pada x = 0,2 untuk x²y'' + xy' + (x² − 1/4)y = 0 (r₁ = 1/2: 0,44721 vs 0,44423).</p>

  <h4>Batas Cakupan</h4>
  <p>Validitas aproksimasi Euler hanya berlaku lokal di lingkungan kecil x → 0⁺.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat intuisi perilaku lokal Bab 10 melalui pembanding analitik sederhana.</p>

  <h4>Kesalahan umum</h4>
  <p>Mempertahankan aproksimasi Cauchy-Euler hingga x = 2 di mana suku x² sudah mendominasi dan galatnya membesar tajam.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa kewajaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji apakah taksiran lokal di dekat x = 0 masuk akal secara geometris.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji tanda y' dan y'' pada x = 0,05 dan x = 0,1</li>
    <li>Pencegahan salah arah divergen (+∞ vs −∞)</li>
    <li>Kesesuaian dengan nilai koefisien PDB</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dari PDB y'' = −P(x)y' − Q(x)y, tanda y'' di dekat nol ditentukan langsung oleh suku dominan (Simmons, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi y dan y' dari aproksimasi lokal. 2. Substitusi ke persamaan untuk mencari tanda y''. 3. Bandingkan dengan kelengkungan grafik taksiran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada J₀(x) ≈ 1 − x²/4, y(0,1) ≈ 0,9975, y'(0,1) ≈ −0,05, y''(0,1) ≈ −0,5 (cekung ke bawah, cocok dengan maksimum lokal di x = 0). Latihan: Periksa kelengkungan I₀(x) ≈ 1 + x²/4 di x = 0,1 (cekung ke atas, y'' ≈ +0,5).</p>

  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan tanda berlaku di lingkungan tanpa titik balik antara 0 dan x uji.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaudit hasil Subbab 16.A sebelum merumuskan kesimpulan Subbab 16.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menentukan cekung/cembung hanya dari y'(0) tanpa memeriksa tanda y''.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan ambang batas x_maks agar galat aproksimasi lokal tetap di bawah toleransi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penentuan batas x saat |q(x) − q₀| / |q₀| ≤ 5%</li>
    <li>Rangkuman keunggulan efisiensi Euler untuk sketsa cepat</li>
    <li>Transisi ke deret penuh untuk keperluan presisi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ambang aproksimasi orde pertama: suku berikutnya |a_k x^k / a₀| ≤ 0,01 (Boyce, DiPrima, &amp; Meade, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung rasio suku kedua terhadap suku pertama |a_k x^k / a₀|. 2. Selesaikan ketaksamaan ≤ toleransi ε (mis. 0,01). 3. Catat selang aman (0, x_maks].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk J₀(x) = 1 − x²/4 + ..., syarat x²/4 ≤ 0,01 memberi x ≤ 0,20. Untuk x &gt; 0,20 tambahkan suku x⁴/64. Latihan: Tentukan x_maks agar J₁(x)/(x/2) ≈ 1 memiliki galat ≤ 1% (x²/8 ≤ 0,01 → x ≤ 0,283).</p>

  <h4>Batas Cakupan</h4>
  <p>Ambang galat bergantung pada toleransi aplikasi dan tidak menggantikan uji residu penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar kesimpulan Subbab 16.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan aproksimasi satu suku akurat pada semua x ∈ [0, 1] tanpa memeriksa suku koreksi kedua.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merekam hasil estimasi lokal secara rapi dan terukur.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel tiga kolom: Fungsi, Estimasi Lokal, x_maks (galat ≤ 1%)</li>
    <li>Komentar perilaku x → 0⁺</li>
    <li>Rujukan ke persamaan pembanding</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Format selisih absolut |Δy| dan selisih relatif δ = |Δy/y| × 100% (Zill, 2018).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis ekspresi Euler dan 2 suku Frobenius. 2. Hitung x_maks. 3. Rekam nilai di x = 0,1 dan x = 0,2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Entri J₀(x): Euler = 1; Frobenius 2 suku = 1 − x²/4; x_maks(1%) = 0,20; nilai di 0,2 = 0,9900 vs 0,990025 (suku 3 hanya 2,5×10^(−5)). Latihan: Catat entri serupa untuk y(x) = cos√x (Euler = 1; 2 suku = 1 − x/2; x_maks(1%) = 0,02).</p>

  <h4>Batas Cakupan</h4>
  <p>Catatan bersifat referensi cepat lokal.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Subbab 16.C dengan latihan singularitas Subbab 16.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan galat absolut dan galat relatif saat mencatat toleransi 1%.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menguji singularitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menolak pembandingan Euler bila titik bersifat singular tak reguler.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengujian tiga PDB berbeda di x = 0</li>
    <li>Pembedaan antara suku kecil O(x) vs suku singular 1/x</li>
    <li>Keputusan layak/tidak layak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pembanding Cauchy-Euler hanya sah jika p(x) = p₀ + O(x) dan q(x) = q₀ + O(x) di x → 0 (Bender &amp; Orszag, 1978).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Normalisasi ke bentuk x²y'' + xp(x)y' + q(x)y = 0. 2. Periksa limit p(0) dan q(0). 3. Bila keduanya berhingga, tulis Euler pembanding; bila tidak, tolak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: x²y'' + (x + x²)y' + (x³ − 1)y = 0 memiliki p₀ = 1, q₀ = −1 → layak dibandingkan dengan x²y'' + xy' − y = 0. Latihan: Cek x⁴y'' + xy' + y = 0 (q(x) = 1/x² → ∞, tidak layak!).</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus pada titik singular x = 0.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan batas metode estimasi Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan suku negatif atau pecahan dalam p(x) saat menentukan limit p₀.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa persamaan indeks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan persamaan indeks F(r) = 0 identik dengan persamaan karakteristik Cauchy-Euler pembanding.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi y = x^r ke PDB Euler</li>
    <li>Pencocokan langsung dengan F(r) = r(r−1) + p₀ r + q₀</li>
    <li>Validasi dengan Vieta</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Identitas: untuk y = x^r, x²y'' + p₀ xy' + q₀ y = [r(r−1) + p₀ r + q₀] x^r = F(r) x^r (Simmons, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Susun persamaan Euler pembanding. 2. Substitusi y = x^r. 3. Pastikan hasilnya tepat sama dengan F(r) = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk Bessel ν = 1/2, Euler pembanding x²y'' + xy' − (1/4)y = 0 menghasilkan r² − 1/4 = 0 → r = ±1/2 (identik dengan akar indeks). Latihan: Verifikasi kesamaan F(r) untuk 2x²y'' + 3xy' − (1+x)y = 0 dan 2x²y'' + 3xy' − y = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada titik singular reguler di x = 0.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 dan membuka perbandingan terhadap deret biasa pada Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar konstanta q₀ dengan q'(0) saat menyusun Euler pembanding.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Frobenius dan deret biasa</h2></summary>

<p><strong>Catatan:</strong> Bab ini membandingkan secara berdampingan Metode Frobenius (titik singular reguler) dengan Metode Deret Daya Biasa (titik biasa, Buku 08) agar pembaca tahu persis kapan masing-masing wajib digunakan.</p>

  <details>
  <summary><h3>A. Contoh pembanding</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan perbedaan bentuk ansatz, persamaan awal, dan struktur dua solusi bebas linier antara kedua metode.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ansatz deret biasa y = ∑ a_n x^n (a₀, a₁ bebas)</li>
    <li>Ansatz Frobenius y = x^r ∑ a_n x^n (a₀ ≠ 0, r ditentukan F(r) = 0)</li>
    <li>Perbandingan perilaku di x = 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Deret biasa menjamin dua solusi analitik di x = 0 (Boyce, DiPrima, &amp; Meade, 2017); Frobenius mengizinkan pangkat tak bulat atau suku ln|x|.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji analitisitas P(x) dan Q(x) di x = 0. 2. Jika keduanya analitik, gunakan deret daya biasa. 3. Jika gagal tetapi xP dan x²Q analitik, gunakan Frobenius.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada y'' + xy' + y = 0 (titik biasa), kedua solusi mulus di x = 0 dengan a₀, a₁ bebas. Pada x²y'' + xy' + (x² − 1/4)y = 0 (singular reguler), y₂ = x^(−1/2) cos x tak terdiferensialkan/divergen di x = 0 sehingga deret biasa gagal menangkapnya. Latihan: Tentukan apakah y'' + (sin x / x) y = 0 cukup memakai deret biasa di x = 0 (ya, sin x / x analitik dengan limit 1!).</p>

  <h4>Batas Cakupan</h4>
  <p>Deret biasa secara penuh dibahas pada Buku 08; bab ini hanya membandingkan batas keputusan.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 08 dengan seluruh bangunan Buku 09.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap adanya penyebut x pada sin x / x otomatis menjadikan x = 0 titik singular, padahal singularitasnya dapat dihapus.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi kegagalan deret biasa saat dipaksa menyelesaikan persamaan Bessel orde setengah atau orde satu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hilangnya solusi kedua x^(−1/2) cos x pada deret biasa</li>
    <li>Munculnya solusi trivial y ≡ 0</li>
    <li>Bandingkan jumlah konstanta bebas (hanya 0 atau 1, bukan 2)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika titik singular reguler, substitusi y = ∑ a_n x^n hanya dapat menangkap akar indeks r ∈ Z⁺ ∪ {0} (Zill, 2018).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Coba substitusi y = ∑ a_n x^n ke 2x²y'' + xy' − y = 0. 2. Amati koefisien a₀, a₁, a₂. 3. Catat solusi mana yang hilang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memaksa y = ∑ a_n x^n ke 2x²y'' + xy' − y = 0 memberi a₀(−1) = 0 → a₀ = 0, a₁(0) = 0 → a₁ bebas (hanya memberi y₁ = x!). Solusi kedua y₂ = x^(−1/2) hilang sepenuhnya. Latihan: Tunjukkan bahwa y = ∑ a_n x^n pada 4xy'' + 2y' + y = 0 hanya menangkap cos√x dan kehilangan sin√x.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya sebagai bukti diagnostik mengapa Frobenius diperlukan.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan alasan keputusan Subbab 17.A.</p>

  <h4>Kesalahan umum</h4>
  <p>Puas dengan satu solusi polinomial atau deret tunggal tanpa menyadari PDB orde dua membutuhkan dua solusi bebas linier.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih metode dengan tepat berdasarkan uji koefisien P(x), Q(x), p(x), q(x).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>P(x), Q(x) analitik → Deret Biasa (Buku 08)</li>
    <li>p(x), q(x) analitik → Metode Frobenius (Buku 09)</li>
    <li>p(x) atau q(x) gagal → Di luar Frobenius (Buku lanjut/WKB)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Klasifikasi titik mengikuti taksonomi standar Boyce, DiPrima, &amp; Meade (2017) dan Bender &amp; Orszag (1978).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Normalisasi y'' + P(x)y' + Q(x)y = 0. 2. Jalankan Uji 1 (P, Q di x₀). 3. Bila gagal, jalankan Uji 2 (xP, x²Q). 4. Tetapkan metode dan batas konvergensi R.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (x²+1)y'' + y = 0 di x = 0 → Deret Biasa (R = 1). xy'' + y' + y = 0 di x = 0 → Frobenius (R = ∞). x³y'' + y = 0 di x = 0 → Tak Reguler (di luar Frobenius). Latihan: Petakan y'' + (1/x)y' + (1/x)y = 0 (Frobenius) dan y'' + (1/x²)y' + y = 0 (Tak Reguler).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada persamaan linear homogen orde dua.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum perbandingan Subbab 17.A–B untuk pencatatan Subbab 17.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung R dari jarak ke titik asal padahal titik asal sendiri sudah menjadi pusat ekspansi.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuat lembar referensi satu halaman yang membedakan Buku 08 dan Buku 09.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom: Jenis Titik, Syarat Koefisien, Ansatz, Jumlah Solusi Analitik, Contoh Kanonik</li>
    <li>Pencatatan pengecualian Frobenius saat r₁ ∈ Z⁺</li>
    <li>Penanda batas R minimal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ringkasan merujuk pada teorema eksistensi Frobenius dan deret daya (Simmons, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Isi baris Titik Biasa. 2. Isi baris Singular Reguler (3 sub-kasus). 3. Isi baris Singular Tak Reguler sebagai penanda batas luar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Entri Singular Reguler: syarat xP dan x²Q analitik; ansatz x^r ∑ a_n x^n; minimal 1 solusi Frobenius selalu eksis; contoh Bessel x²y'' + xy' + (x² − ν²)y = 0. Latihan: Tambahkan baris pembanding untuk persamaan Airy y'' − xy = 0 (Titik Biasa, R = ∞).</p>

  <h4>Batas Cakupan</h4>
  <p>Lembar ringkas tidak memuat bukti teorema eksistensi Picard-Frobenius.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup catatan perbandingan menuju pemeriksaan indeks Subbab 17.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan titik biasa sebagai kasus Frobenius dengan r = 0 dan r = 1 tanpa mencatat bahwa pada titik biasa tidak ada risiko suku ln x.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa persamaan indeks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan deret biasa sebagai kasus khusus degenerat dari Frobenius.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi p₀ = 0 dan q₀ = 0 pada F(r) = 0</li>
    <li>Hasil r(r − 1) = 0 → r₁ = 1, r₂ = 0</li>
    <li>Penjelasan mengapa C = 0 otomatis pada titik biasa</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Di titik biasa, p(x) = x P(x) = O(x) dan q(x) = x² Q(x) = O(x²), sehingga p₀ = q₀ = 0 (Boyce, DiPrima, &amp; Meade, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung p₀ = lim_{x→0} x P(x) = 0 dan q₀ = lim_{x→0} x² Q(x) = 0. 2. Selesaikan r(r−1) = 0 → r₁ = 1, r₂ = 0 (Δr = 1). 3. Amati pada n = 1 bahwa ruas kanan rekursi = 0 sehingga a₁ bebas (C = 0).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk y'' + y = 0, p₀ = q₀ = 0 → r = 1, 0; relasi n(n−1) a_n = −a_{n−2} memberi 0·a₁ = 0 (a₀ bebas → cos x, a₁ bebas → sin x). Latihan: Verifikasi p₀ = q₀ = 0 dan C = 0 pada persamaan Airy y'' − xy = 0 di x = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya sebagai jembatan konseptual antara Buku 08 dan Buku 09.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17 sebelum kajian kasus terpadu penuh pada Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira r₁ = 1, r₂ = 0 pada titik biasa memunculkan suku ln x karena Δr = 1.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus persamaan dengan singularitas di titik asal</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini memandu satu kajian kasus terpadu dari identifikasi titik singular hingga verifikasi numerik dan penyusunan laporan teknis siap pakai.</p>

  <details>
  <summary><h3>A. Membaca data</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengekstrak koefisien a₂, a₁, a₀, domain, dan titik evaluasi dari pernyataan kasus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi koefisien a₂(x) = x², a₁(x) = x + x², a₀(x) = −1/4</li>
    <li>Uji titik singular di x = 0 (dan cek ketiadaan singular lain)</li>
    <li>Penetapan titik evaluasi numerik x ∈ {0,1; 0,2; 0,5}</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk standar: y'' + (1/x + 1)y' − 1/(4x²) y = 0, sehingga p(x) = 1 + x dan q(x) = −1/4 (Boyce, DiPrima, &amp; Meade, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat koefisien dan syarat masalah. 2. Normalisasi dengan membagi x². 3. Verifikasi p(x) = 1 + x dan q(x) = −1/4 analitik di seluruh ℂ (R = ∞).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di x = 0, p₀ = 1 dan q₀ = −1/4. Karena tidak ada akar lain a₂(x) = 0, deret Frobenius konvergen pada seluruh (0, ∞). Latihan: Lakukan pembacaan data yang sama untuk x²y'' + (x − x²)y' − y = 0 (p(x) = 1 − x, q(x) = −1, R = ∞).</p>

  <h4>Batas Cakupan</h4>
  <p>Kajian berfokus pada satu PDB kasus terpadu; tidak menambah variasi nonlinier.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan seluruh alur kerja Buku 09 dari Bab 1–17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan suku +x² di a₁(x) saat menuliskan p(x) sehingga salah menganggap p(x) = 1 (konstan).</p>

  </details>

  <details>
  <summary><h3>B. Menyelesaikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung secara akurat koefisien a₁, a₂, a₃ untuk kasus r₁ = 1/2 dan r₂ = −1/2.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan indeks r² − 1/4 = 0 → r₁ = 1/2, r₂ = −1/2 (Δr = 1)</li>
    <li>Penurunan rekursi n(n + 2r) a_n = −(n − 1 + r) a_{n−1}</li>
    <li>Evaluasi 4 suku pertama y₁ dan cek status C pada y₂</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk r₁ = 1/2, rekursi menjadi n(n+1) a_n = −(n − 1/2) a_{n−1} (Zill, 2018).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung r₁ = 1/2, r₂ = −1/2. 2. Substitusi r₁ = 1/2: a₁ = −(1/2)/2 a₀ = −a₀/4; a₂ = −(3/2)/6 a₁ = +a₀/16; a₃ = −(5/2)/12 a₂ = −5a₀/384. 3. Uji r₂ = −1/2 pada n = 1: 0·a₁ = −(−1/2)a₀ = a₀/2 ≠ 0 (C ≠ 0!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan a₀ = 1, y₁(x) = x^(1/2)(1 − x/4 + x²/16 − 5x³/384 + ...). Evaluasi di x = 0,1: y₁(0,1) ≈ √0,1 × (1 − 0,025 + 0,000625 − 0,000013) ≈ 0,308516. Latihan: Hitung nilai y₁(0,2) menggunakan 4 suku tersebut (≈ 0,425924).</p>

  <h4>Batas Cakupan</h4>
  <p>Koefisien y₂ dihitung sebatas penentuan C ≠ 0 dan suku dominan x^(−1/2).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan data Subbab 18.A menuju analisis kesimpulan Subbab 18.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menyimpulkan C = 0 tanpa mengevaluasi ruas kanan rekursi −(n − 1 + r₂) a₀ pada n = 1.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum perilaku kualitatif dan kuantitatif kedua solusi pada domain (0, ∞).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>y₁(x) → 0 terbatas seperti x^(1/2)</li>
    <li>y₂(x) → ∞ karena x^(−1/2) dan suku logaritmik C y₁ ln x (C ≠ 0)</li>
    <li>Galat pemotongan suku ke-4 pada x ≤ 0,5</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Estimasi galat deret bolak-balik dibatasi oleh nilai mutlak suku pertama yang diabaikan (Simmons, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan nilai y₁ pada x = 0,1; 0,2; 0,5. 2. Evaluasi rasio suku ke-3 terhadap suku ke-1. 3. Tafsirkan perbedaan terhadap Cauchy-Euler pembanding x^(1/2).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada x = 0,5, y₁(0,5) ≈ √0,5 × (1 − 0,125 + 0,015625 − 0,001628) ≈ 0,628616, turun ~11,10% dari taksiran Euler √0,5 ≈ 0,707107 akibat redaman faktor e^(−x) pada p(x) = 1 + x. Latihan: Hitung batas atas galat pemotongan suku ke-4 di x = 0,2 (|a₃ x³|·√0,2 ≈ 0,000047).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggeneralisasi pola tanda bolak-balik tanpa memeriksa seluruh indeks n.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan perhitungan Subbab 18.B ke pelaporan akhir Subbab 18.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap solusi Euler √x cukup akurat hingga x = 0,5 padahal galatnya sudah melebihi 11%.</p>

  </details>

  <details>
  <summary><h3>D. Menyusun laporan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun laporan teknis singkat yang siap ditinjau rekan sejawat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur 4 bagian: Klasifikasi, Penurunan Frobenius, Tabel Nilai Uji, Verifikasi Residu</li>
    <li>Kejelasan asumsi domain x &gt; 0</li>
    <li>Pencantuman sitasi metode</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Standar pelaporan mengikuti konvensi teknis Boyce, DiPrima, &amp; Meade (2017) dan Bender &amp; Orszag (1978).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Sajikan PDB asli dan hasil normalisasi. 2. Tulis persamaan indeks, relasi rekursi, dan 4 suku deret. 3. Sajikan tabel nilai uji x = 0,1; 0,2; 0,5. 4. Lampirkan uji substitusi balik suku x^(1/2) dan x^(3/2).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji residu x^(3/2) dari y₁ = x^(1/2) − x^(3/2)/4: pada x²y'' + xy' − y/4 muncul (−1/4)(3/4 + 3/2 − 1/4) = −1/2; dari +x²y' muncul +1/2; jumlahnya −1/2 + 1/2 = 0 (terbukti akurat!). Latihan: Susun uji residu serupa untuk suku x^(5/2).</p>

  <h4>Batas Cakupan</h4>
  <p>Format laporan berupa cetak biru teknis, bukan makalah jurnal penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh Bab 18 untuk pencatatan arsip pada Subbab 18.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyajikan tabel angka akhir tanpa menyertakan uji residu untuk membuktikan ketepatan koefisien deret.</p>

  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengarsipkan seluruh hasil terverifikasi dan menyiapkan peralihan ke buku berikutnya pada rumpun 03.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Checklist tuntas: reguleritas, Vieta, rekursi, uji C, nilai uji, dan residu</li>
    <li>Catatan batas buku menuju Fungsi Spesial (Buku 10–12)</li>
    <li>Ringkasan satu paragraf hasil utama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keterlacakan merujuk pada 4 pustaka utama Buku 09 (Boyce dkk., 2017; Zill, 2018; Simmons, 2016; Bender &amp; Orszag, 1978).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan keenam butir checklist bernilai lulus. 2. Simpan ekspresi y₁(x), status C ≠ 0, dan batas galat. 3. Rujuk topik lanjutan (fungsi Bessel, Legendre, dan deret asimtotik) ke Buku 10–12.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ringkasan arsip: 'PDB x²y'' + (x+x²)y' − y/4 = 0: singular reguler di x = 0 (R = ∞), r = ±1/2 (Δr = 1, C ≠ 0); y₁(x) = x^(1/2)(1 − x/4 + x²/16 − 5x³/384 + ...), residu nol hingga x^(3/2), y₁(0,1) ≈ 0,308516, y₁(0,5) ≈ 0,628616.' Latihan: Tulis entri arsip 3 baris untuk kasus latihan x²y'' + (x − x²)y' − y = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Penutup Buku 09; pembahasan khusus sifat ortogonalitas polinomial Legendre dan fungsi Bessel lanjutan berada pada buku berikutnya di rumpun yang sama.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian 18 bab Buku 09.</p>

  <h4>Kesalahan umum</h4>
  <p>Menutup laporan tanpa membedakan dengan jelas mana hasil eksak (deret/akar) dan mana aproksimasi pemotongan suku.</p>

  </details>

</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li>Boyce, W. E., DiPrima, R. C., &amp; Meade, D. B. (2017). <em>Elementary Differential Equations and Boundary Value Problems</em> (11th ed.). Wiley. ISBN 978-1-119-16978-9.</li>
  <li>Zill, D. G. (2018). <em>A First Course in Differential Equations with Modeling Applications</em> (11th ed.). Cengage Learning. ISBN 978-1-305-96572-0.</li>
  <li>Simmons, G. F. (2016). <em>Differential Equations with Applications and Historical Notes</em> (3rd ed.). CRC Press / Chapman &amp; Hall. ISBN 978-1-4987-0259-1.</li>
  <li>Bender, C. M., &amp; Orszag, S. A. (1978). <em>Advanced Mathematical Methods for Scientists and Engineers</em>. McGraw-Hill. ISBN 0-07-004452-X.</li>
</ul>
