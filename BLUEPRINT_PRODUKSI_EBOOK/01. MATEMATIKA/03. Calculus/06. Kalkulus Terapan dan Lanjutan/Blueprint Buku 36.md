<h1>Pengantar Persamaan Diferensial Orde Tinggi</h1>

<p><strong>Catatan:</strong> Batas: persamaan diferensial linier orde tinggi dan penerapan dasarnya; pengantar orde satu menjadi milik Buku 35, sistem menjadi milik Buku 37, metode lanjut serta persamaan diferensial parsial menjadi milik cabang Persamaan Diferensial.</p>

<h2>Daftar Bab Buku 36</h2>

<p><strong>Batas Cakupan:</strong> Buku ini melanjutkan persamaan diferensial ke orde tinggi. Rangkaiannya meliputi pengurangan orde, persamaan karakteristik dengan akar real, berulang, dan kompleks, orde tiga ke atas, metode koefisien tak tentu untuk gaya polinomial, eksponen, dan trigonometri, bentuk Euler-Cauchy, getaran bebas dan teredam, osilasi terdorong serta resonansi, rangkaian RLC, kestabilan dan perilaku jangka panjang, aplikasi teknik, kesalahan umum, latihan terpadu, latihan aplikasi, tinjauan peta metode, jembatan ke sistem, serta studi kasus getaran teredam.</p>

<details>
<summary><h2>Bab 1: Pengantar PDB Orde Tinggi dan Teknik Pengurangan Orde</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada persamaan linear. Persamaan tak linear orde tinggi hanya disinggung sebagai batas cakupan dan tidak diselesaikan.</p>

<p><strong>Catatan:</strong> Bab ini memperkenalkan persamaan diferensial linear orde tinggi, menjelaskan struktur solusinya, lalu melatih teknik pengurangan orde ketika satu solusi sudah diketahui.</p>

  <details>
  <summary><h3>A. Struktur solusi persamaan linear orde dua</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa solusi umum persamaan linear orde dua memuat dua konstanta.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Solusi homogen</li>
    <li>Solusi khusus</li>
    <li>Penjumlahan keduanya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Solusi umum persamaan linear tak homogen adalah jumlah solusi homogen dan satu solusi khusus. Solusi homogen memuat dua konstanta karena persamaannya berorde dua.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan persamaan homogennya, cari satu solusi khusus, lalu jumlahkan keduanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y'' + y = 0 memiliki solusi homogen dengan dua konstanta, yaitu c₁ cos t + c₂ sin t. Latihan: sebutkan bentuk solusi umum y'' + 4y = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bukti kelengkapan solusi; struktur diterima sebagai sifat persamaan linear.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan PDB orde satu Buku 35 dan membuka struktur orde tinggi. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Second Order ODEs*, pengurangan orde dan struktur solusi.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari solusi khusus lebih dahulu lalu lupa menambahkan solusi homogennya.</p>

  </details>

  <details>
  <summary><h3>B. Persamaan homogen dan prinsip superposisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan prinsip superposisi pada persamaan homogen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah dua solusi</li>
    <li>Kelipatan solusi</li>
    <li>Kebebasan linear</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada persamaan homogen, jumlah dua solusi dan kelipatan suatu solusi juga merupakan solusi. Karena itu seluruh solusi dapat disusun dari dua solusi bebas linear.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa persamaan homogennya, ambil dua solusi, susun kombinasinya, lalu periksa kebebasan linearnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cos t dan sin t keduanya solusi y'' + y = 0 sehingga kombinasinya juga solusi. Latihan: periksa apakah e^{t} dan e^{2t} bebas linear.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai determinan Wronski secara formal; pemeriksaan kebebasan dilakukan lewat nisbah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi dasar pembentukan solusi umum. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.1 persamaan linear orde dua dan pengurangan orde.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan solusi dari dua persamaan berbeda lalu menganggapnya solusi.</p>

  </details>

  <details>
  <summary><h3>C. Pengurangan orde dengan satu solusi diketahui</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai satu solusi yang diketahui untuk menurunkan orde persamaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi y = u y₁</li>
    <li>Persamaan untuk u</li>
    <li>Penurunan orde</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila satu solusi y₁ diketahui, substitusi y = u y₁ mengubah persamaan menjadi persamaan orde satu untuk u'. Dengan demikian orde persamaan turun satu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan y = u y₁, sederhanakan, selesaikan persamaan untuk u', lalu integrasikan untuk memperoleh solusi kedua.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada t²y'' − 2y = 0 dengan y₁ = t², substitusi y = u t² menurunkan orde menjadi persamaan untuk u'. Latihan: kerjakan substitusi itu sampai selesai.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan solusi y₁; solusi pertama dianggap sudah diketahui.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi teknik utama bab ini. Sumber: Paul's Online Math Notes, *Differential Equations — Reduction of Order*, teknik pengurangan orde.</p>
  <h4>Kesalahan umum</h4>
  <p>Mensubstitusikan y = u y₁ tanpa menghitung turunan keduanya secara lengkap.</p>

  </details>

  <details>
  <summary><h3>D. Rumus solusi kedua secara ringkas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai rumus solusi kedua yang memuat integral faktor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus dengan integral</li>
    <li>Faktor bobot</li>
    <li>Pemeriksaan hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Solusi kedua dapat ditulis sebagai y₁ dikali integral dari faktor bobot yang bergantung pada koefisien persamaan. Rumus itu mempercepat pekerjaan bila koefisiennya sederhana.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan y₁, susun faktor bobotnya, integralkan, lalu kalikan dengan y₁ dan periksa hasilnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk y'' − y = 0 dengan y₁ = e^{t}, solusi keduanya e^{−t}. Latihan: tentukan solusi kedua untuk y'' − 4y = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menurunkan rumus secara penuh; pemakaiannya yang dilatih.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan menjadi jalan pintas perhitungan. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.1 catatan orde tinggi dan syarat awalnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan faktor y₁ di depan integral sehingga solusi keduanya hilang.</p>

  </details>

  <details>
  <summary><h3>E. Menyusun solusi umum orde dua</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun solusi umum dari dua solusi bebas linear.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kombinasi linear</li>
    <li>Dua konstanta</li>
    <li>Penerapan syarat awal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Solusi umum orde dua adalah kombinasi linear dua solusi bebas linear dengan dua konstanta. Kedua konstanta ditentukan dari dua syarat awal, yaitu nilai fungsi dan nilai turunannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan dua solusi bebas, susun kombinasinya, lalu tentukan kedua konstanta dari syarat awal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y = c₁ cos t + c₂ sin t dengan y(0) = 1 dan y'(0) = 0 memberi c₁ = 1 dan c₂ = 0. Latihan: tentukan konstanta untuk y(0) = 0 dan y'(0) = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas syarat batas di dua titik berbeda; syarat awal di satu titik dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 1 dan menyambung ke persamaan karakteristik Bab 2. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.1 persamaan linear orde dua dan pengurangan orde.</p>
  <h4>Kesalahan umum</h4>
  <p>Menentukan dua konstanta dari satu syarat awal sehingga solusinya belum tertentu.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Persamaan Karakteristik: Akar Real dan Akar Berulang</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada koefisien tetap dan akar real. Akar kompleks dibahas pada Bab 3.</p>

<p><strong>Catatan:</strong> Bab ini menyelesaikan persamaan linear homogen berkoefisien tetap dengan menurunkan persamaan karakteristiknya dan membaca solusi dari akar-akarnya.</p>

  <details>
  <summary><h3>A. Menurunkan persamaan karakteristik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan persamaan karakteristik dari persamaan diferensialnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi e^{rt}</li>
    <li>Polinomial karakteristik</li>
    <li>Derajat sama dengan orde</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Substitusi y = e^{rt} mengubah persamaan linear berkoefisien tetap menjadi polinomial dalam r. Polinomial itu berderajat sama dengan orde persamaannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan e^{rt}, sederhanakan, lalu tulis polinomial karakteristiknya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y'' − 4y' − 12y = 0 memberi r² − 4r − 12 = 0. Latihan: turunkan persamaan karakteristik y'' + 5y' + 6y = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas persamaan berkoefisien tidak tetap; koefisien tetap dianggap syarat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan struktur solusi Bab 1 dan menjadi alat utama bab ini. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Second Order ODEs*, penyelesaian dengan akar real dan berulang.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan persamaan karakteristik dari turunan yang salah sehingga derajatnya tidak sesuai.</p>

  </details>

  <details>
  <summary><h3>B. Akar real berbeda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun solusi umum ketika akar karakteristiknya real dan berbeda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua akar berbeda</li>
    <li>Dua eksponensial</li>
    <li>Kebebasan linear</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Akar real berbeda r₁ dan r₂ memberi dua solusi e^{r₁t} dan e^{r₂t} yang bebas linear. Solusi umumnya adalah kombinasi linear keduanya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Faktorkan polinomialnya, tentukan kedua akar, lalu susun kombinasi eksponensialnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: r² − 4r − 12 = 0 memberi akar −2 dan 6 sehingga y = c₁e^{−2t} + c₂e^{6t}. Latihan: selesaikan y'' + 5y' + 6y = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas akar yang sangat berdekatan; kasus itu tetap dianggap berbeda.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi kasus paling sederhana. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.1 persamaan karakteristik akar real.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar tanda akar sehingga eksponensialnya salah arah pertumbuhan.</p>

  </details>

  <details>
  <summary><h3>C. Akar real berulang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani akar real berulang dengan faktor tambahan t.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Akar ganda</li>
    <li>Faktor t</li>
    <li>Solusi kedua</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila akar karakteristik berulang, satu solusi eksponensial tidak cukup karena keduanya sama. Solusi kedua diperoleh dengan mengalikan eksponensial itu dengan t.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan akar gandanya, tulis solusi pertama, lalu kalikan dengan t untuk solusi kedua.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: r² + 4r + 4 = 0 memberi akar −2 berulang sehingga y = (c₁ + c₂t)e^{−2t}. Latihan: selesaikan y'' − 6y' + 9y = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menurunkan asal faktor t; faktor itu dipakai sebagai hasil pengurangan orde.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi kasus khusus penting. Sumber: Paul's Online Math Notes, *Differential Equations — Real Roots*, akar real tunggal dan akar berulang.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan dua solusi yang sama sehingga kombinasinya hanya memberi satu konstanta.</p>

  </details>

  <details>
  <summary><h3>D. Membaca perilaku solusi dari tanda akar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca perilaku jangka panjang solusi dari tanda akar karakteristik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Akar negatif</li>
    <li>Akar positif</li>
    <li>Perilaku menuju nol</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Akar negatif memberi suku yang meluruh menuju nol, sedangkan akar positif memberi suku yang tumbuh. Bila salah satu akar positif, solusinya tumbuh meskipun suku lain meluruh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan tanda akar, tafsirkan tiap sukunya, lalu simpulkan perilaku keseluruhan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada akar −2 dan 6, suku e^{6t} mendominasi sehingga solusinya tumbuh. Latihan: tentukan perilaku untuk akar −1 dan −5.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas akar nol; kasus itu dianggap terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan C serta menjadi tafsiran kualitatif. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.6 akar real persamaan karakteristik.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan peluruhan hanya karena satu akar negatif.</p>

  </details>

  <details>
  <summary><h3>E. Menerapkan syarat awal pada akar real</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan dua syarat awal pada solusi dengan akar real.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi t = 0</li>
    <li>Turunan solusi</li>
    <li>Penyelesaian dua persamaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penerapan dua syarat awal menghasilkan dua persamaan linear untuk kedua konstanta. Persamaan itu diselesaikan bersama-sama, bukan satu per satu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan syarat pertama ke solusi, turunkan untuk syarat kedua, lalu selesaikan kedua persamaannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y = c₁e^{−2t} + c₂e^{6t} dengan y(0) = 1 dan y'(0) = 0 memberi c₁ = 3/4 dan c₂ = 1/4. Latihan: tentukan konstanta untuk y(0) = 0 dan y'(0) = 8.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sistem persamaan yang singular; dua syarat dianggap bebas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 2 dan menyambung ke akar kompleks Bab 3. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Second Order ODEs*, penyelesaian dengan akar real dan berulang.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan syarat kedua pada solusi, bukan pada turunannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Akar Kompleks Orde Dua: Solusi Berosilasi</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada persamaan homogen berkoefisien tetap. Gaya luar dan resonansi dibahas pada Bab 11.</p>

<p><strong>Catatan:</strong> Bab ini membahas akar karakteristik berbentuk kompleks, yang menghasilkan solusi berosilasi dengan amplitudo yang meluruh atau tumbuh.</p>

  <details>
  <summary><h3>A. Akar kompleks dan bentuk eksponensial kompleks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan akar kompleks persamaan karakteristik dan menuliskan solusinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bagian nyata</li>
    <li>Bagian imajiner</li>
    <li>Rumus Euler</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Akar berbentuk −p ± qi memberi solusi eksponensial kompleks. Dengan rumus Euler, solusi itu diubah menjadi pasangan kosinus dan sinus yang dikalikan e^{−pt}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan akar kompleksnya, tulis eksponensialnya, terapkan rumus Euler, lalu susun solusi realnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: r² + 2r + 5 = 0 memberi akar −1 ± 2i sehingga solusinya e^{−t}(c₁ cos 2t + c₂ sin 2t). Latihan: selesaikan y'' + 4y' + 13y = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bilangan kompleks dari awal; pembaca dianggap sudah mengenalnya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan akar real Bab 2 dan menjadi dasar solusi berosilasi. Sumber: Paul's Online Math Notes, *Differential Equations — Complex Roots*, penurunan solusi dari akar kompleks.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang bagian imajiner akar sehingga solusi sinus dan kosinusnya hilang.</p>

  </details>

  <details>
  <summary><h3>B. Frekuensi dan laju peluruhan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca frekuensi osilasi dan laju peluruhan dari akar kompleks.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bagian imajiner sebagai frekuensi</li>
    <li>Bagian nyata sebagai peluruhan</li>
    <li>Tetapan waktu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bagian imajiner akar menentukan frekuensi osilasi, sedangkan bagian nyata menentukan laju peluruhan amplitudo. Bagian nyata negatif memberi osilasi yang mengecil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Baca bagian imajiner dan nyata, tafsirkan sebagai frekuensi dan peluruhan, lalu hitung tetapan waktunya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: akar −1 ± 2i memberi frekuensi 2 dan peluruhan e^{−t} dengan tetapan waktu 1. Latihan: tafsirkan akar −0,5 ± 3i.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas hubungan frekuensi dengan satuan sudut; frekuensi sudut dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi tafsiran praktis. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Second Order ODEs*, bentuk amplitudo-fase pada solusi berosilasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar peran bagian nyata dan imajiner sehingga frekuensinya salah.</p>

  </details>

  <details>
  <summary><h3>C. Bentuk amplitudo dan fase</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan solusi berosilasi dalam bentuk amplitudo dan fase.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Amplitudo gabungan</li>
    <li>Sudut fase</li>
    <li>Penulisan ringkas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kombinasi kosinus dan sinus dengan frekuensi sama dapat ditulis sebagai satu kosinus dengan amplitudo dan sudut fase. Bentuk itu lebih mudah ditafsirkan secara fisis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung amplitudo dari akar jumlah kuadrat koefisien, hitung fasenya, lalu tulis bentuk ringkasnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cos 2t + sin 2t dapat ditulis sebagai √2 cos(2t − π/4). Latihan: tulis 3 cos t + 4 sin t dalam bentuk amplitudo-fase.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penentuan kuadran fase secara rinci; contoh dipilih pada kuadran pertama.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi bentuk yang dipakai pada getaran. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.6 akar kompleks dan solusi berosilasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung amplitudo dengan menjumlahkan koefisien, bukan akar jumlah kuadratnya.</p>

  </details>

  <details>
  <summary><h3>D. Syarat awal pada solusi berosilasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan syarat awal pada solusi berosilasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai awal</li>
    <li>Kecepatan awal</li>
    <li>Penyelesaian konstanta</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat awal pada solusi berosilasi menentukan amplitudo dan fase osilasinya. Nilai awal menentukan posisi, sedangkan turunan pada titik awal menentukan kecepatan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan nilai awal, turunkan untuk kecepatan awal, lalu selesaikan kedua konstantanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada y = c₁ cos 2t + c₂ sin 2t dengan y(0) = 1 dan y'(0) = 0 diperoleh c₁ = 1 dan c₂ = 0. Latihan: tentukan konstanta untuk y(0) = 0 dan y'(0) = 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas syarat awal yang memberi osilasi nol; kasus itu tetap ditangani rumus yang sama.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan C serta menjadi penerapan syarat awal. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.1 akar kompleks persamaan karakteristik.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kecepatan awal sehingga fasenya keliru.</p>

  </details>

  <details>
  <summary><h3>E. Membaca grafik solusi berosilasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca grafik solusi berosilasi beserta selubungnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selubung eksponensial</li>
    <li>Periode osilasi</li>
    <li>Jumlah osilasi sebelum meredam</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Grafik solusi berosilasi terkurung dalam selubung eksponensial yang meluruh. Periodenya ditentukan frekuensi, sedangkan banyaknya osilasi sebelum amplitudonya kecil ditentukan laju peluruhan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gambar selubungnya, tentukan periodenya, lalu hitung berapa osilasi yang terjadi sebelum amplitudonya tinggal sepersepuluh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada akar −1 ± 2i, amplitudo tinggal sepersepuluh setelah sekitar 2,3 satuan waktu, yaitu kira-kira 0,73 periode. Latihan: hitung untuk akar −0,5 ± 2i.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penggambaran dengan perangkat lunak; gambar tangan pada beberapa titik dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 3 dan menyambung ke karakteristik orde tiga Bab 4. Sumber: Paul's Online Math Notes, *Differential Equations — Complex Roots*, penurunan solusi dari akar kompleks.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap amplitudo osilasi tetap karena hanya melihat satu puncak.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Karakteristik Orde Tiga ke Atas dan Osilasi yang Dibangkitkannya</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada koefisien tetap yang polinomialnya dapat difaktorkan dengan tangan. Polinomial berderajat tinggi yang menuntut metode numerik tidak dibahas.</p>

<p><strong>Catatan:</strong> Bab ini memperluas cara kerja persamaan karakteristik ke orde tiga dan lebih, termasuk akar berulang dan pasangan kompleks yang muncul bersamaan.</p>

  <details>
  <summary><h3>A. Menurunkan polinomial derajat tiga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan polinomial karakteristik orde tiga dan memfaktorkannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Derajat tiga</li>
    <li>Pemfaktoran bertahap</li>
    <li>Akar pertama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Polinomial orde tiga diturunkan dengan cara yang sama seperti orde dua. Pemfaktoran dimulai dengan menebak satu akar bulat, lalu membagi untuk memperoleh faktor kuadrat sisanya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Turunkan polinomialnya, tebak satu akar bulat, bagi polinomialnya, lalu faktorkan sisa kuadratnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: r³ − 6r² + 11r − 6 = 0 memiliki akar 1, 2, dan 3. Latihan: faktorkan r³ − r = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas rumus akar kubik; pemfaktoran dengan akar bulat dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan akar real Bab 2 dan menjadi perluasan orde. Sumber: Paul's Online Math Notes, *Differential Equations — Higher Order Homogeneous*, akar real dan kompleks pada orde tinggi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menebak akar tanpa memeriksanya sehingga pemfaktoran berikutnya gagal.</p>

  </details>

  <details>
  <summary><h3>B. Kombinasi akar real dan berulang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun solusi ketika akar orde tinggi bercampur real dan berulang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Akar real berbeda</li>
    <li>Akar berulang</li>
    <li>Faktor t berpangkat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap akar real berbeda menyumbang satu eksponensial, sedangkan akar real berulang berpangkat m menyumbang eksponensial yang dikalikan polinomial derajat m − 1 dalam t.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kelompokkan akar menurut nilainya, hitung pangkat kebersamaannya, lalu susun suku sesuai pangkat itu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: akar 2 berulang dua kali menyumbang (c₁ + c₂t)e^{2t}. Latihan: susun suku untuk akar −1 berulang tiga kali.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas akar berulang berpangkat sangat tinggi; contoh dibatasi sampai pangkat tiga.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan akar berulang Bab 2. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Higher Order ODEs*, akar berulang dan pasangan kompleks pada orde tinggi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan satu suku untuk akar berulang sehingga jumlah konstantanya kurang.</p>

  </details>

  <details>
  <summary><h3>C. Pasangan kompleks pada orde tinggi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani pasangan akar kompleks yang muncul pada orde tinggi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pasangan konjugat</li>
    <li>Suku kosinus dan sinus</li>
    <li>Beberapa pasangan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap pasangan akar kompleks menyumbang suku kosinus dan sinus dengan amplitudo eksponensial. Bila ada dua pasangan berbeda, muncul dua frekuensi sekaligus sehingga solusinya merupakan jumlah dua osilasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cari pasangan kompleksnya, susun suku osilasinya, lalu jumlahkan bila ada lebih dari satu pasangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: akar ±2i dan ±3i memberi solusi dengan osilasi berfrekuensi 2 dan 3. Latihan: susun solusi untuk akar ±i dan akar real 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fenomena layangan antar dua frekuensi; jumlah osilasi yang ditunjukkan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan akar kompleks Bab 3 pada orde tinggi. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.6 catatan orde lebih tinggi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan dua pasangan kompleks menjadi satu suku sehingga salah satu frekuensinya hilang.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung jumlah konstanta</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan jumlah konstanta solusi umum orde tinggi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Derajat polinomial</li>
    <li>Jumlah akar</li>
    <li>Jumlah syarat awal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah konstanta solusi umum sama dengan derajat polinomial karakteristik, yaitu orde persamaannya. Jumlah syarat awal yang diperlukan juga sama dengan angka itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa derajat polinomial, hitung jumlah akarnya beserta kebersamaannya, lalu tentukan jumlah konstanta.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: orde tiga memerlukan tiga konstanta dan tiga syarat awal. Latihan: tentukan jumlah syarat untuk persamaan orde empat.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas syarat awal yang saling bergantung; syarat dianggap bebas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A sampai C dan menjadi pemeriksaan kelengkapan. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.1 perluasan ke orde tiga.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan solusi orde tiga dengan dua konstanta saja.</p>

  </details>

  <details>
  <summary><h3>E. Membaca perilaku jangka panjang orde tinggi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan suku yang mendominasi perilaku jangka panjang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Akar dengan bagian nyata terbesar</li>
    <li>Peluruhan tercepat</li>
    <li>Dominasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perilaku jangka panjang ditentukan oleh akar dengan bagian nyata terbesar. Bila bagian nyata itu negatif, seluruh solusi meluruh; bila positif, solusi tumbuh mengikuti suku tersebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan bagian nyata semua akar, tandai yang terbesar, lalu simpulkan perilaku keseluruhan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: akar −1, −2, dan 0,5 membuat solusi tumbuh karena suku e^{0,5t} mendominasi. Latihan: tentukan perilaku untuk akar −1, −1, dan −3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kasus bagian nyata nol secara rinci; kasus itu disebut sebagai batas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 4 dan menyambung ke koefisien tak tentu Bab 5. Sumber: Paul's Online Math Notes, *Differential Equations — Higher Order Homogeneous*, akar real dan kompleks pada orde tinggi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan peluruhan dari akar terkecil, bukan dari bagian nyata terbesar.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Metode Koefisien Tak Tentu: Gaya Polinomial</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada koefisien tetap dan gaya polinomial. Gaya eksponen dan trigonometri dibahas pada Bab 6.</p>

<p><strong>Catatan:</strong> Bab ini memperkenalkan metode koefisien tak tentu untuk persamaan tak homogen dengan gaya berupa polinomial, termasuk keharusan mengalikan tebakan dengan t ketika gaya itu menyerupai solusi homogen.</p>

  <details>
  <summary><h3>A. Gagasan menebak bentuk solusi khusus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan gagasan metode koefisien tak tentu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk tebakan</li>
    <li>Koefisien belum diketahui</li>
    <li>Pencocokan koefisien</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Metode ini menebak bentuk solusi khusus dengan koefisien yang belum diketahui, lalu mensubstitusikannya ke persamaan. Koefisien ditentukan dengan mencocokkan suku sejenis di kedua ruas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tebak bentuk sesuai gaya, substitusikan, cocokkan koefisien, lalu tulis solusi khususnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk gaya 3e^{5t} ditebak bentuk Ae^{5t} dan diperoleh A = −3/7 pada persamaan y'' − 4y' − 12y = 3e^{5t}. Latihan: tebak bentuk untuk gaya 4t.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas alasan kebenaran metode; pemakaiannya yang dilatih.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan solusi homogen Bab 2 sampai Bab 4 dan membuka persamaan tak homogen. Sumber: Paul's Online Math Notes, *Differential Equations — Undetermined Coefficients*, tebakan untuk gaya polinomial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menebak bentuk yang tidak memuat semua pangkat sehingga koefisiennya tidak dapat ditentukan.</p>

  </details>

  <details>
  <summary><h3>B. Tebakan untuk gaya polinomial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tebakan lengkap untuk gaya polinomial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Derajat tertinggi</li>
    <li>Semua pangkat ikut</li>
    <li>Koefisien tak tentu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tebakan untuk gaya polinomial harus memuat semua pangkat sampai derajat tertingginya, meskipun gaya aslinya tidak memuat sebagian pangkat itu. Kelengkapan tebakan diperlukan agar pencocokan koefisien berhasil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan derajat gaya, tulis tebakan dengan semua pangkat, substitusikan, lalu cocokkan koefisiennya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Gaya 4t ditebak dengan At + B, bukan hanya At. Latihan: susun tebakan untuk gaya t² − 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas gaya polinomial berderajat sangat tinggi; derajat sampai tiga dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi aturan penting metode. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.2 metode koefisien tak tentu.</p>
  <h4>Kesalahan umum</h4>
  <p>Menebak hanya suku yang muncul pada gaya sehingga pencocokan gagal.</p>

  </details>

  <details>
  <summary><h3>C. Tebakan yang perlu dikalikan t</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali keadaan yang menuntut tebakan dikalikan t.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gaya menyerupai solusi homogen</li>
    <li>Perkalian dengan t</li>
    <li>Pemeriksaan hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila bentuk tebakan sudah muncul sebagai solusi homogen, tebakan itu dikalikan t agar tidak lenyap saat disubstitusikan. Bila masih muncul, perkalian diulang sesuai pangkat kebersamaannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah bentuk tebakan muncul pada solusi homogen, bila ya kalikan dengan t, lalu substitusikan dan cocokkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gaya konstan pada persamaan yang solusi homogennya memuat konstanta menuntut tebakan At. Latihan: tentukan tebakan untuk gaya t pada y'' − y = t.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perkalian berulang lebih dari dua kali; contoh dibatasi pada satu pengulangan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi kekeliruan yang paling sering terjadi. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.7 solusi khusus untuk gaya polinomial.</p>
  <h4>Kesalahan umum</h4>
  <p>Tetap memakai tebakan semula sehingga substitusi menghasilkan persamaan yang mustahil.</p>

  </details>

  <details>
  <summary><h3>D. Mencocokkan koefisien dan menyusun solusi lengkap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencocokkan koefisien dan menyusun solusi lengkap dengan syarat awal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencocokan suku</li>
    <li>Solusi lengkap</li>
    <li>Dua syarat awal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setelah koefisien tebakan ditentukan, solusi lengkap diperoleh dengan menambahkan solusi homogen. Syarat awal diterapkan pada solusi lengkap itu, bukan pada solusi homogennya saja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan koefisien, jumlahkan dengan solusi homogen, terapkan syarat awal, lalu tulis jawabannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Persamaan y'' − 4y' − 12y = 3e^{5t} memberi y = c₁e^{−2t} + c₂e^{6t} − (3/7)e^{5t}. Latihan: tentukan konstanta untuk y(0) = 1 dan y'(0) = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas gaya yang berubah terhadap waktu; gaya dianggap tetap bentuknya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A sampai C serta menjadi penyelesaian lengkap. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Forced Second Order ODEs*, tebakan polinomial dan pengaruh akar nol.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan syarat awal pada solusi homogen sebelum solusi khusus ditambahkan.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa solusi khusus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa solusi khusus dengan substitusi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi ke persamaan</li>
    <li>Pemeriksaan koefisien</li>
    <li>Kesalahan tanda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Solusi khusus diperiksa dengan mensubstitusikannya ke persamaan tak homogen. Bila ruas kanan tidak sesuai gaya yang diberikan, ada kekeliruan pada koefisien atau pada tebakan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan solusi khusus, sederhanakan, bandingkan dengan gaya, lalu telusuri kekeliruan bila tidak sesuai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Solusi khusus y = −(3/7)e^{5t} memberi ruas kiri 3e^{5t} sehingga jawabannya benar. Latihan: periksa solusi khusus untuk gaya 4t.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan dengan perangkat lunak; pemeriksaan tangan dilatih.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 5 dan menyambung ke gaya eksponen dan trigonometri Bab 6. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.2 metode koefisien tak tentu.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa solusi khusus pada persamaan homogennya sehingga hasilnya selalu nol.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Metode Koefisien Tak Tentu: Gaya Eksponen dan Trigonometri</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada gaya tunggal berbentuk eksponen atau sinus-kosinus. Gaya gabungan dibahas secara ringkas pada subbab terakhir.</p>

<p><strong>Catatan:</strong> Bab ini melanjutkan metode koefisien tak tentu untuk gaya eksponensial dan gaya trigonometri, termasuk keharusan menebak pasangan sinus dan kosinus sekaligus.</p>

  <details>
  <summary><h3>A. Tebakan untuk gaya eksponensial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun dan menentukan tebakan untuk gaya eksponensial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk Ae^{kt}</li>
    <li>Pencocokan koefisien</li>
    <li>Pengali t bila perlu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gaya eksponensial ditebak dengan bentuk eksponensial berkoefisien tak tentu. Bila eksponennya sama dengan akar karakteristik, tebakan dikalikan t.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis tebakan eksponensial, substitusikan, cocokkan koefisiennya, lalu periksa apakah perlu pengali t.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y'' − 4y' − 12y = 3e^{5t} memberi A = −3/7. Latihan: tentukan tebakan untuk gaya e^{−2t} pada persamaan yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas gaya eksponensial berkoefisien variabel; eksponen dianggap tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan gaya polinomial Bab 5 dan menjadi kasus gaya pertama bab ini. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Forced Second Order ODEs*, tebakan pasangan sinus dan kosinus.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai tebakan e^{5t} tanpa koefisien sehingga tidak ada yang dapat dicocokkan.</p>

  </details>

  <details>
  <summary><h3>B. Tebakan pasangan sinus dan kosinus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tebakan yang memuat sinus dan kosinus sekaligus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua koefisien</li>
    <li>Turunan yang bertukar</li>
    <li>Pencocokan bersama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gaya sinus atau kosinus ditebak dengan pasangan sinus dan kosinus, karena turunan sinus menghasilkan kosinus dan sebaliknya. Menebak satu suku saja tidak cukup.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis tebakan berpasangan, turunkan dua kali, substitusikan, lalu selesaikan kedua koefisien bersama-sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y'' − 4y' − 12y = sin 2t memberi A = −1/20 dan B = 1/40. Latihan: tentukan tebakan untuk gaya cos 3t.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas gaya dengan fase awal; bentuk sinus dan kosinus sudah mencakupnya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi kasus gaya kedua. Sumber: Paul's Online Math Notes, *Differential Equations — Undetermined Coefficients*, tebakan untuk eksponen dan sinus-kosinus.</p>
  <h4>Kesalahan umum</h4>
  <p>Menebak hanya A sin 2t sehingga suku kosinusnya tidak dapat dicocokkan.</p>

  </details>

  <details>
  <summary><h3>C. Gaya yang menyerupai solusi homogen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani gaya trigonometri atau eksponen yang frekuensinya sama dengan solusi homogen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Frekuensi sama</li>
    <li>Pengali t</li>
    <li>Pertumbuhan amplitudo</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila frekuensi gaya sama dengan frekuensi solusi homogen, tebakan dikalikan t. Akibatnya amplitudo solusi khusus tumbuh terhadap waktu, gejala yang mendasari resonansi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan frekuensi gaya dengan akar karakteristik, bila sama kalikan tebakan dengan t, lalu cocokkan koefisiennya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y'' + 4y = sin 2t memiliki solusi khusus yang memuat faktor t cos 2t. Latihan: tentukan tebakan untuk y'' + 9y = cos 3t.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas resonansi secara fisis; hal itu menjadi urusan Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi gejala penting pada getaran. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.7 solusi khusus untuk gaya trigonometri.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kesamaan frekuensi sehingga substitusi menghasilkan persamaan mustahil.</p>

  </details>

  <details>
  <summary><h3>D. Gaya gabungan dan prinsip penjumlahan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani gaya yang merupakan jumlah beberapa bentuk.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan gaya</li>
    <li>Solusi khusus tiap bagian</li>
    <li>Penjumlahan hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila gaya merupakan jumlah beberapa bentuk, solusi khususnya adalah jumlah solusi khusus masing-masing bagian. Setiap bagian ditangani dengan tebakannya sendiri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pecah gaya menjadi bagian, tentukan solusi khusus tiap bagian, lalu jumlahkan hasilnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gaya 3e^{5t} + sin 2t ditangani dengan dua tebakan terpisah. Latihan: tentukan solusi khusus untuk gaya t + cos t.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas gaya berjumlah banyak; dua bagian dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan B serta menjadi perluasan metode. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.2 gaya eksponen dan trigonometri.</p>
  <h4>Kesalahan umum</h4>
  <p>Menebak satu bentuk untuk seluruh gaya gabungan sehingga sebagian suku tidak tercakup.</p>

  </details>

  <details>
  <summary><h3>E. Membandingkan dengan variasi parameter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan kapan metode koefisien tak tentu tidak dipakai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelas gaya terbatas</li>
    <li>Koefisien tetap</li>
    <li>Pilihan metode lain</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Metode koefisien tak tentu hanya berlaku untuk kelas gaya yang terbatas dan koefisien tetap. Untuk gaya di luar kelas itu, metode variasi parameter dipakai dan tidak dibahas pada buku ini.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa bentuk gaya dan koefisiennya, bila di luar kelas metode ini gunakan cara lain, lalu catat batasnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gaya berbentuk 1/t tidak termasuk kelas yang dapat ditebak sehingga metode ini tidak berlaku. Latihan: tentukan apakah gaya sec t dapat ditangani metode ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengajarkan variasi parameter; hanya batas metode yang ditandai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 6 dan menyambung ke pengurangan orde lanjutan Bab 7. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Forced Second Order ODEs*, tebakan pasangan sinus dan kosinus.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan tebakan pada gaya yang tidak termasuk kelasnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Metode Hapus dan Pengurangan Orde Lanjutan</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada persamaan linear orde dua dan tiga yang dapat diturunkan ordenya dengan substitusi sederhana.</p>

<p><strong>Catatan:</strong> Bab ini melanjutkan teknik pengurangan orde pada dua keadaan: persamaan yang tidak memuat peubah tak bebas dan persamaan yang tidak memuat peubah bebas.</p>

  <details>
  <summary><h3>A. Persamaan tanpa peubah tak bebas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan orde persamaan yang tidak memuat y secara eksplisit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi v = y′</li>
    <li>Orde turun satu</li>
    <li>Pengembalian peubah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila persamaan tidak memuat y, substitusi v = y' mengubahnya menjadi persamaan orde satu untuk v. Setelah v diperoleh, y didapat dengan integrasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan v = y', selesaikan persamaan untuk v, lalu integrasikan untuk memperoleh y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y'' = 2t dapat diselesaikan dengan substitusi v = y' sehingga v = t² + c dan y = t³/3 + ct + d. Latihan: selesaikan y'' = e^{t}.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas persamaan yang memuat y secara tersamar; bentuk eksplisit dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan pengurangan orde Bab 1 dan menjadi kasus pertama bab ini. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.6 catatan persamaan yang tidak memuat y atau t.</p>
  <h4>Kesalahan umum</h4>
  <p>Mensubstitusikan v = y' tanpa menghapus suku y yang masih ada, sehingga persamaannya tidak lagi orde satu.</p>

  </details>

  <details>
  <summary><h3>B. Persamaan tanpa peubah bebas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan orde persamaan yang tidak memuat t secara eksplisit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi v = y′</li>
    <li>Turunan berantai</li>
    <li>Persamaan orde satu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila persamaan tidak memuat t, substitusi v = y' dengan dv/dt = v dv/dy mengubahnya menjadi persamaan orde satu dalam v terhadap y.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan v dan turunannya, selesaikan persamaan dalam v dan y, lalu integrasikan untuk memperoleh y terhadap t.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y'' = y dapat ditulis v dv/dy = y sehingga v² = y² + c. Latihan: selesaikan persamaan itu untuk c = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan tanda akar secara rinci; tanda dipilih dari syarat awal.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi kasus kedua bab ini. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Higher Order ODEs*, substitusi untuk menurunkan orde.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan v terhadap t, bukan terhadap y, sehingga muncul dua peubah bebas sekaligus.</p>

  </details>

  <details>
  <summary><h3>C. Rumus v dv/dy dan pemeriksaannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai rumus turunan berantai dengan benar dan memeriksanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus turunan berantai</li>
    <li>Substitusi berurutan</li>
    <li>Pemeriksaan dimensi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus y'' = v dv/dy berasal dari aturan rantai pada v yang bergantung pada y dan y bergantung pada t. Pemeriksaan rumus itu dilakukan dengan menurunkan kembali hasilnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis y'' = v dv/dy, substitusikan, selesaikan, lalu periksa dengan menurunkan hasilnya terhadap t.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: v dv/dy = y memberi v² = y² + c, dan menurunkan hasil itu terhadap t mengembalikan persamaan asalnya. Latihan: periksa langkah serupa untuk y'' = −y.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas aturan rantai dari awal; pembaca dianggap sudah mengenalnya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi pemeriksaan langkah. Sumber: Paul's Online Math Notes, *Differential Equations — Reduction of Order*, pengurangan orde dengan substitusi peubah.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar peran y dan t pada turunan berantai sehingga rumusnya terbalik.</p>

  </details>

  <details>
  <summary><h3>D. Memilih substitusi yang tepat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih substitusi berdasarkan peubah mana yang hilang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketiadaan y</li>
    <li>Ketiadaan t</li>
    <li>Ketiadaan keduanya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pilihan substitusi ditentukan oleh peubah yang hilang: tanpa y dipakai v = y', sedangkan tanpa t dipakai v = y' dengan turunan terhadap y. Bila keduanya hilang, persamaan sudah sangat sederhana.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa peubah yang hilang, pilih substitusi yang sesuai, lalu kerjakan sampai selesai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y'' = 2t tidak memuat y sehingga dipakai v = y', sedangkan y'' = y tidak memuat t sehingga dipakai v dv/dy. Latihan: pilih substitusi untuk y'' = y'.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas persamaan yang kehilangan peubah setelah penggantian lain; dua kasus itu dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan B serta menjadi patokan pilihan. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.1 pengurangan orde lanjutan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai substitusi yang sama untuk kedua kasus sehingga langkahnya menjadi berbelit.</p>

  </details>

  <details>
  <summary><h3>E. Menerapkan pengurangan orde pada masalah nilai awal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan masalah nilai awal lewat pengurangan orde.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat awal pada v</li>
    <li>Pengembalian syarat</li>
    <li>Pemeriksaan hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengurangan orde mengubah syarat awal pada y menjadi syarat pada v. Syarat y'(t₀) menjadi nilai v(t₀), dan syarat y(t₀) dipakai setelah integrasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah syarat awal ke bentuk v, selesaikan, integrasikan, lalu terapkan syarat y dan periksa hasilnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y'' = 2t dengan y'(0) = 0 dan y(0) = 1 memberi y = t³/3 + 1. Latihan: selesaikan dengan y'(0) = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas syarat awal di dua titik berbeda; satu titik dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 7 dan menyambung ke persamaan Euler-Cauchy Bab 8. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.6 catatan persamaan yang tidak memuat y atau t.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan syarat y' pada persamaan untuk y sehingga konstantanya keliru.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: PDB Linear Koefisien Variabel: Bentuk Euler-Cauchy</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada selang x positif. Perilaku di sekitar titik nol dan titik singular lain hanya disinggung sebagai batas.</p>

<p><strong>Catatan:</strong> Bab ini membahas satu kelas persamaan berkoefisien variabel yang masih dapat diselesaikan dengan persamaan karakteristik, yaitu bentuk Euler-Cauchy.</p>

  <details>
  <summary><h3>A. Mengenali bentuk Euler-Cauchy</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali persamaan berbentuk Euler-Cauchy.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pangkat x sepadan orde</li>
    <li>Koefisien tetap</li>
    <li>Selang positif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk Euler-Cauchy memiliki koefisien berupa pangkat x yang sepadan dengan orde turunannya, misalnya x²y'' dan xy'. Bentuk itu memungkinkan penyelesaian dengan substitusi pangkat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa kesepadanan pangkat x dengan orde turunan, bila sepadan gunakan bentuk Euler-Cauchy, lalu tetapkan selangnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: x²y'' + 2xy' − 2y = 0 berbentuk Euler-Cauchy. Latihan: periksa apakah x²y'' + xy' + y = 0 berbentuk sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas persamaan berkoefisien variabel lain; hanya bentuk Euler-Cauchy dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan koefisien tetap Bab 2 dan membuka kelas koefisien variabel. Sumber: Paul's Online Math Notes, *Differential Equations — Euler Equations*, bentuk Euler-Cauchy dan penyelesaiannya.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua persamaan berkoefisien variabel dapat diselesaikan dengan cara koefisien tetap.</p>

  </details>

  <details>
  <summary><h3>B. Substitusi pangkat dan persamaan indikatif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan persamaan indikatif dengan substitusi pangkat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi x^r</li>
    <li>Persamaan dalam r</li>
    <li>Akar indikatif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Substitusi y = x^{r} mengubah bentuk Euler-Cauchy menjadi polinomial dalam r yang disebut persamaan indikatif. Akar-akarnya menentukan bentuk solusi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan x^{r}, sederhanakan, susun persamaan indikatifnya, lalu tentukan akarnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: x²y'' + 2xy' − 2y = 0 memberi r² + r − 2 = 0 dengan akar 1 dan −2. Latihan: turunkan persamaan indikatif x²y'' + xy' − y = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penurunan rumus secara umum; substitusi langsung dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi alat utama bab ini. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Euler-Cauchy Equations*, substitusi eksponensial dan akar karakteristiknya.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan x^{r} dua kali tanpa mengalikan pangkat dengan benar sehingga koefisiennya keliru.</p>

  </details>

  <details>
  <summary><h3>C. Akar real berbeda dan berulang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun solusi Euler-Cauchy dari akar real.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pangkat berbeda</li>
    <li>Pangkat berulang</li>
    <li>Faktor ln x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Akar real berbeda memberi solusi berupa pangkat x^{r}. Akar berulang memberi solusi kedua berupa x^{r} ln x, meniru peran faktor t pada koefisien tetap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan akarnya, susun pangkatnya, lalu tambahkan faktor ln x bila akarnya berulang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: akar 1 dan −2 memberi y = c₁x + c₂x^{−2}. Latihan: selesaikan persamaan dengan akar 2 berulang.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas akar yang sangat berdekatan; kasus itu tetap dianggap berbeda.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi kasus pertama solusi. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.1 catatan koefisien variabel khusus.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai faktor x, bukan ln x, pada akar berulang.</p>

  </details>

  <details>
  <summary><h3>D. Akar kompleks pada bentuk Euler-Cauchy</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani akar kompleks pada bentuk Euler-Cauchy.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Akar kompleks</li>
    <li>Pangkat dan logaritma</li>
    <li>Bentuk kosinus dan sinus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Akar kompleks pada persamaan indikatif memberi solusi yang memuat x^{p} dikali kosinus dan sinus dari q ln x. Osilasinya berlangsung terhadap ln x, bukan terhadap x.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan akar kompleksnya, susun pangkat dan logaritmanya, lalu tulis solusi kosinus-sinusnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: akar −1 ± 2i memberi solusi x^{−1}(c₁ cos(2 ln x) + c₂ sin(2 ln x)). Latihan: susun solusi untuk akar ±3i.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas osilasi yang makin rapat ketika x menuju nol; gejala itu disebut sebagai catatan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan akar kompleks Bab 3. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.6 catatan persamaan berkoefisien variabel.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan osilasi terhadap x, bukan terhadap ln x, sehingga bentuk solusinya salah.</p>

  </details>

  <details>
  <summary><h3>E. Batas selang dan titik singular</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa solusi Euler-Cauchy dibatasi pada selang tertentu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selang x positif</li>
    <li>Titik nol sebagai singular</li>
    <li>Penyajian hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk Euler-Cauchy memiliki titik singular di x = 0 sehingga solusinya dinyatakan pada selang x positif atau x negatif, tidak melintasi nol. Selang itu perlu disebut bersama jawabannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan titik singular, pilih selang yang tidak melintasinya, lalu sajikan jawaban bersama selangnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: solusi y = c₁x + c₂x^{−2} berlaku pada x > 0 tanpa melintasi nol. Latihan: tentukan selang bagi jawaban yang memuat ln x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penyelesaian di sekitar titik singular; batas selang yang ditekankan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 8 dan menyambung ke getaran bebas Bab 9. Sumber: Paul's Online Math Notes, *Differential Equations — Euler Equations*, bentuk Euler-Cauchy dan penyelesaiannya.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyajikan jawaban untuk semua x tanpa menyebut titik singularnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Getaran Bebas Tanpa Redaman: Model Pegas-Massa</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada getaran satu massa dengan pegas linear. Redaman dan gaya luar dibahas pada Bab 10 dan Bab 11.</p>

<p><strong>Catatan:</strong> Bab ini memakai persamaan linear orde dua untuk memodelkan getaran benda pada pegas tanpa redaman dan tanpa gaya luar.</p>

  <details>
  <summary><h3>A. Menurunkan persamaan pegas-massa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan persamaan gerak benda pada pegas dari hukum Newton dan hukum Hooke.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hukum Newton</li>
    <li>Hukum Hooke</li>
    <li>Kesetimbangan awal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hukum Newton menggabungkan gaya berat dan gaya pegas. Dengan mengukur simpangan dari posisi setimbang, kedua gaya tetap itu saling meniadakan sehingga persamaannya menjadi mu'' + ku = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis gaya-gayanya, terapkan kesetimbangan, ukur simpangan dari titik setimbang, lalu susun persamaannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pegas dengan k = 4 dan massa 1 memberi u'' + 4u = 0 sehingga frekuensi alaminya 2. Latihan: turunkan persamaan untuk k = 9 dan massa 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pegas tak linear; hukum Hooke dianggap berlaku.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan solusi berosilasi Bab 3 dan menjadi model getaran pertama. Sumber: Paul's Online Math Notes, *Differential Equations — Mechanical Vibrations*, getaran bebas tanpa redaman.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur simpangan dari panjang alami pegas sehingga suku tetap gaya berat tidak hilang.</p>

  </details>

  <details>
  <summary><h3>B. Frekuensi alami dan periode</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung frekuensi alami dan periode getaran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Akar k/m</li>
    <li>Frekuensi sudut</li>
    <li>Periode</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi alami getaran adalah akar dari k/m. Periode getarannya adalah 2π dibagi frekuensi itu, sehingga pegas yang lebih kaku bergetar lebih cepat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung k/m, ambil akarnya, lalu hitung periodenya sebagai 2π dibagi frekuensi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: k = 4 dan m = 1 memberi frekuensi 2 dan periode π. Latihan: hitung periode untuk k = 16 dan m = 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas satuan sudut secara rinci; frekuensi sudut dalam radian per satuan waktu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi besaran khas getaran. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Mechanical Vibrations*, frekuensi alami dan amplitudo getaran.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai periode sebagai frekuensi sehingga nilainya terbalik.</p>

  </details>

  <details>
  <summary><h3>C. Solusi umum dan bentuk amplitudo-fase</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan solusi getaran bebas dalam bentuk amplitudo dan fase.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kosinus dan sinus</li>
    <li>Amplitudo</li>
    <li>Sudut fase</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Solusi umum getaran bebas adalah kombinasi kosinus dan sinus berfrekuensi alami. Kombinasi itu dapat ditulis sebagai satu kosinus dengan amplitudo dan fase tertentu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis solusi umumnya, tentukan amplitudo dan fasenya dari syarat awal, lalu sajikan dalam bentuk ringkas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: u = c₁ cos 2t + c₂ sin 2t dengan u(0) = 1 dan u'(0) = 0 memberi u = cos 2t. Latihan: tentukan amplitudo untuk u(0) = 0 dan u'(0) = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fase negatif secara rinci; fase ditulis dalam rentang satu putaran.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan bentuk amplitudo-fase Bab 3 dan Subbab B. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.6 model pegas-massa tanpa redaman.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan amplitudo sebagai c₁ + c₂ sehingga nilainya terlalu besar.</p>

  </details>

  <details>
  <summary><h3>D. Pengaruh massa dan kekakuan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan pengaruh massa dan kekakuan pada getaran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Massa besar</li>
    <li>Pegas kaku</li>
    <li>Perbandingan periode</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Massa yang lebih besar memperlambat getaran karena frekuensinya berkurang, sedangkan pegas yang lebih kaku mempercepatnya. Keduanya bekerja berlawanan melalui nisbah k/m.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah satu besaran sambil menahan yang lain, hitung frekuensinya, lalu bandingkan hasilnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menggandakan massa membuat frekuensi menjadi 1/√2 kali semula. Latihan: hitung perubahan frekuensi bila kekakuan digandakan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perubahan massa selama getaran; massa dianggap tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi tafsiran praktis. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.3 getaran pegas-massa.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap massa besar mempercepat getaran karena tarikannya lebih kuat.</p>

  </details>

  <details>
  <summary><h3>E. Membaca grafik getaran bebas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca grafik getaran bebas beserta amplitudo dan periodenya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Puncak berulang</li>
    <li>Jarak antar puncak</li>
    <li>Amplitudo tetap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Grafik getaran bebas berupa osilasi dengan amplitudo tetap dan jarak antar puncak sebesar satu periode. Tidak ada peluruhan karena tidak ada redaman.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur jarak antar puncak untuk periode, ukur tinggi puncak untuk amplitudo, lalu periksa apakah amplitudonya tetap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: grafik u = cos 2t memiliki puncak di 0, π, dan 2π dengan amplitudo 1. Latihan: tentukan periode dari grafik u = cos 3t.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas getaran dengan amplitudo berubah; redaman belum dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 9 dan menyambung ke getaran teredam Bab 10. Sumber: Paul's Online Math Notes, *Differential Equations — Mechanical Vibrations*, getaran bebas tanpa redaman.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur periode dari jarak antar dua titik potong nol yang berdekatan, padahal itu setengah periode.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Getaran Teredam: Akar Kompleks Berpenyusut</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada redaman linear sebanding kecepatan. Redaman tak linear dan gaya luar tidak dibahas pada bab ini.</p>

<p><strong>Catatan:</strong> Bab ini menambahkan gaya redaman sebanding kecepatan pada model pegas-massa, lalu membedakan tiga jenis perilaku berdasarkan akar persamaan karakteristiknya.</p>

  <details>
  <summary><h3>A. Persamaan dengan gaya redaman</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun persamaan getaran teredam dari gaya-gaya yang bekerja.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gaya redaman sebanding kecepatan</li>
    <li>Tanda negatif</li>
    <li>Persamaan mu″ + γu′ + ku = 0</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gaya redaman bekerja melawan arah gerak sehingga ditulis −γu'. Persamaan geraknya menjadi mu'' + γu' + ku = 0 dengan ketiga koefisiennya positif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis gaya redaman, gabungkan dengan gaya pegas, lalu susun persamaannya beserta tanda yang benar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: m = 1, γ = 2, dan k = 5 memberi u'' + 2u' + 5u = 0. Latihan: susun persamaan untuk γ = 4 dan k = 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas redaman yang bergantung kecepatan kuadrat; redaman linear dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan getaran bebas Bab 9 dan menjadi model getaran kedua. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Damped Vibrations*, peredaman kurang, kritis, dan lebih.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan gaya redaman bertanda positif sehingga energinya bertambah, bukan berkurang.</p>

  </details>

  <details>
  <summary><h3>B. Peredaman kurang dan osilasi mengecil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali peredaman kurang dan menyusun solusinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Akar kompleks</li>
    <li>Selubung mengecil</li>
    <li>Frekuensi sedikit berubah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peredaman kurang terjadi ketika akar karakteristik masih kompleks. Solusinya berosilasi dengan amplitudo yang mengecil menurut selubung eksponensial.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung diskriminan, bila negatif akarnya kompleks, lalu susun solusi dengan selubung eksponensialnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: u'' + 2u' + 5u = 0 memberi akar −1 ± 2i sehingga solusinya berosilasi dengan selubung e^{−t}. Latihan: selesaikan u'' + 2u' + 2u = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pergeseran frekuensi secara rinci; frekuensi tetap dibaca dari bagian imajiner.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan akar kompleks Bab 3. Sumber: Paul's Online Math Notes, *Differential Equations — Mechanical Vibrations*, tiga jenis peredaman.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap amplitudo tetap karena hanya melihat dua puncak berdekatan.</p>

  </details>

  <details>
  <summary><h3>C. Peredaman kritis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali peredaman kritis dan menyusun solusinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Akar real berulang</li>
    <li>Tanpa osilasi</li>
    <li>Kembali tercepat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peredaman kritis terjadi ketika akar karakteristik real dan berulang. Solusinya tidak berosilasi dan kembali ke kesetimbangan secepat mungkin tanpa melewatinya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung diskriminan, bila nol akarnya berulang, lalu susun solusi dengan faktor t.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: u'' + 4u' + 4u = 0 memberi akar −2 berulang sehingga u = (c₁ + c₂t)e^{−2t}. Latihan: selesaikan u'' + 6u' + 9u = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas peredaman kritis pada sistem tak linear; model linear dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan akar berulang Bab 2. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.6 model redaman pada pegas-massa.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan solusi berosilasi padahal akarnya real berulang.</p>

  </details>

  <details>
  <summary><h3>D. Peredaman lebih</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali peredaman lebih dan menjelaskan perilakunya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Akar real berbeda</li>
    <li>Dua peluruhan</li>
    <li>Lambat kembali</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peredaman lebih terjadi ketika akar karakteristik real dan berbeda. Solusinya meluruh tanpa osilasi, tetapi kembalinya ke kesetimbangan lebih lambat daripada peredaman kritis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung diskriminan, bila positif akarnya real berbeda, lalu susun solusi dari dua eksponensial menurun.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: u'' + 5u' + 4u = 0 memberi akar −1 dan −4 sehingga solusinya meluruh tanpa osilasi. Latihan: selesaikan u'' + 7u' + 6u = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perbandingan waktu kembali secara rinci; perbandingan kualitatif dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A sampai C dan menjadi kasus ketiga. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.3 getaran teredam.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap peredaman lebih selalu kembali lebih cepat karena redamannya lebih besar.</p>

  </details>

  <details>
  <summary><h3>E. Membandingkan tiga jenis peredaman</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan tiga jenis peredaman pada nilai awal yang sama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk grafik</li>
    <li>Jumlah osilasi</li>
    <li>Waktu kembali</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketiga jenis peredaman dibedakan dari bentuk grafiknya: peredaman kurang berosilasi, peredaman kritis kembali tanpa osilasi, dan peredaman lebih kembali dengan lambat tanpa osilasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung akar untuk tiga nilai redaman, gambar grafiknya pada syarat awal sama, lalu bandingkan bentuknya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada m = 1 dan k = 4, redaman γ = 1 memberi osilasi, γ = 4 memberi peredaman kritis, dan γ = 6 memberi peredaman lebih. Latihan: tentukan jenis untuk γ = 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan redaman untuk keperluan teknik; perbandingan bentuk yang ditekankan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 10 dan menyambung ke getaran terdorong Bab 11. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Damped Vibrations*, peredaman kurang, kritis, dan lebih.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan jenis peredaman dari besar redaman saja tanpa membandingkannya dengan kekakuan dan massa.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Osilasi Terdorong dan Resonansi</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada gaya luar berbentuk sinus atau kosinus dengan frekuensi tetap. Gaya luar yang berubah bentuk tidak dibahas.</p>

<p><strong>Catatan:</strong> Bab ini menambahkan gaya luar berosilasi pada model getaran, lalu membedakan tanggapan sesaat dan tanggapan tetap, termasuk keadaan resonansi.</p>

  <details>
  <summary><h3>A. Persamaan dengan gaya luar berosilasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun persamaan getaran terdorong dengan gaya luar sinus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gaya luar F(t)</li>
    <li>Bentuk persamaan</li>
    <li>Amplitudo gaya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gaya luar ditambahkan pada ruas kanan sehingga persamaannya menjadi mu'' + γu' + ku = F(t). Bila gayanya sinus, ruas kanan memuat sinus dengan amplitudo dan frekuensi tertentu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis gaya luarnya, tambahkan pada ruas kanan, lalu tandai amplitudo dan frekuensinya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: u'' + 2u' + 5u = 3 cos 2t memiliki gaya luar beramplitudo 3 dan berfrekuensi 2. Latihan: susun persamaan untuk gaya 5 sin t pada model yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas gaya luar yang diberikan sebagai data numerik; bentuk sinus dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan getaran teredam Bab 10 dan menjadi model getaran ketiga. Sumber: Paul's Online Math Notes, *Differential Equations — Mechanical Vibrations*, getaran terdorong dan resonansi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan gaya luar pada ruas kiri sehingga tandanya berbalik.</p>

  </details>

  <details>
  <summary><h3>B. Tanggapan sesaat dan tanggapan tetap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan tanggapan sesaat dari tanggapan tetap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Solusi homogen</li>
    <li>Solusi khusus</li>
    <li>Perilaku jangka panjang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Solusi lengkap terdiri atas tanggapan sesaat dari solusi homogen dan tanggapan tetap dari solusi khusus. Pada sistem teredam, tanggapan sesaat meluruh sehingga jangka panjangnya ditentukan tanggapan tetap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan solusi homogen, tentukan solusi khusus, lalu periksa mana yang bertahan untuk waktu besar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada u'' + 2u' + 5u = 3 cos 2t, suku homogen meluruh sedangkan suku kosinus berfrekuensi 2 bertahan. Latihan: tentukan tanggapan tetap untuk gaya 5 sin t.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sistem tanpa redaman secara terpisah pada subbab ini; redaman dianggap ada.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi kerangka pembacaan. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.7 gaya luar berosilasi pada pegas-massa.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap tanggapan sesaat bertahan selamanya sehingga perilaku jangka panjangnya keliru.</p>

  </details>

  <details>
  <summary><h3>C. Amplitudo tanggapan tetap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung amplitudo tanggapan tetap dan menjelaskan pengaruh frekuensi gaya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyebut bergantung frekuensi</li>
    <li>Puncak amplitudo</li>
    <li>Frekuensi puncak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Amplitudo tanggapan tetap bergantung pada frekuensi gaya melalui penyebut yang memuat selisih kuadrat frekuensi. Amplitudo terbesar terjadi pada frekuensi yang mendekati frekuensi alami.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan tebakan sinus-kosinus, selesaikan koefisiennya, lalu hitung amplitudo gabungannya pada beberapa frekuensi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada model tanpa redaman dengan frekuensi alami 2, amplitudo membesar ketika frekuensi gaya mendekati 2. Latihan: bandingkan amplitudo pada frekuensi 1 dan 1,5.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menurunkan rumus amplitudo secara umum; perhitungan per kasus dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi inti pembacaan getaran terdorong. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.3 getaran terdorong.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap amplitudo terbesar terjadi pada frekuensi nol.</p>

  </details>

  <details>
  <summary><h3>D. Resonansi dan pertumbuhan amplitudo</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan resonansi dan akibatnya pada sistem tanpa redaman.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Frekuensi gaya sama dengan alami</li>
    <li>Pengali t</li>
    <li>Pertumbuhan tanpa batas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Resonansi terjadi ketika frekuensi gaya sama dengan frekuensi alami. Pada sistem tanpa redaman, amplitudonya tumbuh tanpa batas karena solusi khususnya memuat faktor t.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan frekuensi gaya dengan frekuensi alami, bila sama periksa pengali t pada solusi khusus, lalu simpulkan pertumbuhan amplitudonya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: u'' + 4u = sin 2t memiliki solusi khusus yang memuat t cos 2t sehingga amplitudonya tumbuh. Latihan: tentukan frekuensi resonansi untuk u'' + 9u = F(t).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas peredaman sebagai pembatas amplitudo resonansi; hal itu disebut sebagai catatan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan menjadi gejala khas getaran terdorong. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Forced Oscillations*, amplitudo paksa dan resonansi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap amplitudo resonansi tetap karena hanya memeriksa satu waktu.</p>

  </details>

  <details>
  <summary><h3>E. Pengaruh redaman pada resonansi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bagaimana redaman membatasi amplitudo resonansi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembatas amplitudo</li>
    <li>Pergeseran puncak</li>
    <li>Pemilihan redaman</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada sistem teredam, amplitudo resonansi tidak tumbuh tanpa batas karena redaman menyerap energi. Puncaknya juga bergeser sedikit ke frekuensi yang lebih rendah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan amplitudo pada beberapa nilai redaman, catat puncaknya, lalu simpulkan pengaruh redaman.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada model dengan redaman, amplitudo pada frekuensi alami tetap berhingga meskipun lebih besar daripada frekuensi lain. Latihan: bandingkan puncak untuk dua nilai redaman.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas peredaman optimal secara rinci; perbandingan kualitatif dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 11 dan menyambung ke rangkaian RLC Bab 12. Sumber: Paul's Online Math Notes, *Differential Equations — Mechanical Vibrations*, getaran terdorong dan resonansi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap redaman menghilangkan resonansi sepenuhnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Rangkaian RLC dan Analoginya dengan Pegas-Massa</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada rangkaian seri dengan komponen linear dan sumber tegangan tetap bentuknya. Rangkaian paralel dan sumber berubah bentuk tidak dibahas.</p>

<p><strong>Catatan:</strong> Bab ini menunjukkan bahwa rangkaian seri RLC dan sistem pegas-massa memiliki persamaan yang sama bentuknya, sehingga seluruh hasil getaran dapat dipindahkan ke rangkaian listrik.</p>

  <details>
  <summary><h3>A. Menurunkan persamaan rangkaian seri RLC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan persamaan muatan pada rangkaian seri RLC.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hukum Kirchhoff</li>
    <li>Tegangan induktor dan kapasitor</li>
    <li>Persamaan muatan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hukum Kirchhoff pada rangkaian seri menyatakan jumlah tegangan sama dengan sumbernya. Dengan arus sebagai turunan muatan, persamaannya menjadi LQ'' + RQ' + Q/C = E(t).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis tegangan tiap komponen, gunakan I = Q', jumlahkan menurut Kirchhoff, lalu susun persamaannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: L = 1, R = 2, dan C = 1/5 memberi Q'' + 2Q' + 5Q = E(t). Latihan: susun persamaan untuk L = 2, R = 4, dan C = 1/4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas rangkaian berarus searah mantap; sumber bolak-balik yang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan persamaan getaran teredam Bab 10 dan menjadi model rangkaian. Sumber: MIT OpenCourseWare 18.03SC, *Notes: RLC Circuits*, kesetaraan rangkaian listrik dengan sistem mekanis.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai arus sebagai peubah tanpa menghubungkannya dengan turunan muatan sehingga persamaannya salah orde.</p>

  </details>

  <details>
  <summary><h3>B. Padanan besaran listrik dan mekanis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan besaran listrik ke besaran mekanis yang sepadan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Induktansi dan massa</li>
    <li>Hambatan dan redaman</li>
    <li>Kapasitansi dan kekakuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Induktansi sepadan dengan massa, hambatan sepadan dengan koefisien redaman, dan kebalikan kapasitansi sepadan dengan kekakuan pegas. Muatan sepadan dengan simpangan dan arus sepadan dengan kecepatan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel padanan, cocokkan tiap koefisien, lalu pindahkan hasil getaran ke rangkaian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: L = 1 sepadan dengan m = 1, R = 2 sepadan dengan γ = 2, dan 1/C = 5 sepadan dengan k = 5. Latihan: tentukan padanan untuk C = 1/9.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemetaan energi secara rinci; padanan besaran yang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi jembatan antara dua model. Sumber: Paul's Online Math Notes, *Differential Equations — RLC Circuits*, rangkaian seri dan persamaan muatannya.</p>
  <h4>Kesalahan umum</h4>
  <p>Memadankan kapasitansi langsung dengan kekakuan, bukan kebalikannya.</p>

  </details>

  <details>
  <summary><h3>C. Frekuensi alami rangkaian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung frekuensi alami rangkaian tanpa hambatan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Akar 1/(LC)</li>
    <li>Periode listrik</li>
    <li>Pengaruh hambatan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tanpa hambatan, frekuensi alami rangkaian adalah akar dari 1/(LC). Hambatan tidak mengubah frekuensi alami, tetapi meredam osilasinya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung 1/(LC), ambil akarnya, lalu bandingkan dengan frekuensi alami padanan mekanisnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: L = 1 dan C = 1/4 memberi frekuensi alami 2. Latihan: hitung frekuensi alami untuk L = 4 dan C = 1/16.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas frekuensi resonansi rangkaian paralel; rangkaian seri dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan B serta meniru frekuensi alami Bab 9. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.6 model rangkaian seri RLC.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan LC, bukan 1/(LC), sehingga satuannya tidak sesuai.</p>

  </details>

  <details>
  <summary><h3>D. Tiga jenis tanggapan rangkaian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasikan tanggapan rangkaian seperti klasifikasi peredaman.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Diskriminan</li>
    <li>Tanggapan berosilasi</li>
    <li>Tanggapan tanpa osilasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Klasifikasi tanggapan rangkaian mengikuti klasifikasi peredaman: akar kompleks memberi tanggapan berosilasi, akar real berulang memberi tanggapan kritis, dan akar real berbeda memberi tanggapan lambat tanpa osilasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung diskriminan persamaan karakteristiknya, tentukan jenis akarnya, lalu namai tanggapannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Q'' + 2Q' + 5Q = 0 memberi akar −1 ± 2i sehingga tanggapannya berosilasi. Latihan: klasifikasikan Q'' + 6Q' + 9Q = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas peredaman pada rangkaian dengan inti besi; komponen dianggap linear.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan tiga jenis peredaman Bab 10. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.3 rangkaian listrik.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap hambatan besar selalu mempercepat tanggapan, padahal dapat memperlambatnya.</p>

  </details>

  <details>
  <summary><h3>E. Tanggapan rangkaian terhadap sumber berosilasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung tanggapan tetap rangkaian terhadap sumber sinus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tebakan sinus-kosinus</li>
    <li>Amplitudo bergantung frekuensi</li>
    <li>Resonansi listrik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sumber tegangan sinus menghasilkan tanggapan tetap berbentuk sinus-kosinus dengan frekuensi yang sama. Amplitudonya membesar ketika frekuensi sumber mendekati frekuensi alami.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tebak tanggapan sinus-kosinus, selesaikan koefisiennya, lalu hitung amplitudo gabungannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Q'' + 2Q' + 5Q = 3 cos 2t memiliki tanggapan tetap berfrekuensi 2 yang lebih besar daripada tanggapan pada frekuensi 1. Latihan: bandingkan amplitudo untuk sumber cos t.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas impedansi kompleks; metode koefisien tak tentu yang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan tanggapan tetap Bab 11. Sumber: Paul's Online Math Notes, *Differential Equations — RLC Circuits*, rangkaian seri dan persamaan muatannya.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap frekuensi tanggapan berbeda dari frekuensi sumbernya.</p>

  </details>

  <details>
  <summary><h3>F. Memindahkan hasil antara dua model</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memindahkan hasil perhitungan dari satu model ke model lainnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peta besaran</li>
    <li>Peta hasil</li>
    <li>Pemeriksaan satuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena persamaannya sama bentuknya, setiap hasil pada model mekanis dapat dipindahkan ke rangkaian melalui peta besaran. Pemeriksaan satuan memastikan pemetaan dilakukan dengan benar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Petakan besaran, pindahkan hasilnya, lalu periksa satuannya dan bandingkan dengan perhitungan langsung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: peredaman kritis pada m = 1 dan k = 4 terjadi pada γ = 4, sehingga padanannya R = 4 untuk L = 1 dan C = 1/4. Latihan: pindahkan hasil frekuensi alami 3 ke nilai L dan C.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas rangkaian nyata dengan resistansi dalam sumber; model ideal dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 12 dan menyambung ke kestabilan Bab 13. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.6 model rangkaian seri RLC.</p>
  <h4>Kesalahan umum</h4>
  <p>Memindahkan hasil tanpa memeriksa satuan sehingga nilai yang diperoleh tidak bermakna.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Kestabilan dan Perilaku Jangka Panjang Solusi</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada persamaan linear koefisien tetap. Kestabilan sistem tak linear dan bidang fase dibahas pada Buku 37.</p>

<p><strong>Catatan:</strong> Bab ini membaca tanda bagian real akar karakteristik untuk menilai apakah solusi menuju nol, tumbuh, atau tetap berdenyut tanpa meluruh.</p>

  <details>
  <summary><h3>A. Tiga kemungkinan perilaku jangka panjang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan tiga kemungkinan perilaku jangka panjang solusi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menuju nol</li>
    <li>Tumbuh</li>
    <li>Berdenyut tetap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Solusi menuju nol bila semua bagian real akar negatif, tumbuh bila ada bagian real positif, dan berdenyut tanpa meluruh bila bagian real terbesar sama dengan nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung semua akar, periksa tanda bagian realnya, lalu pilih salah satu dari tiga kemungkinan itu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: akar −1 ± 2i memberi solusi yang menuju nol sambil berosilasi. Latihan: tentukan perilaku untuk akar ±3i.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kasus batas dengan akar berulang berbagian real nol; kasus itu disebut sebagai catatan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan akar karakteristik Bab 2 sampai Bab 4 dan membuka pembacaan kestabilan. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Stability*, kestabilan berdasarkan tanda bagian real akar.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan kestabilan hanya dari satu akar, bukan dari semua akar.</p>

  </details>

  <details>
  <summary><h3>B. Kestabilan asimtotik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kestabilan asimtotik dari akar karakteristik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Semua bagian real negatif</li>
    <li>Peluruhan</li>
    <li>Tidak bergantung syarat awal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Solusi disebut stabil asimtotik bila semua bagian real akar negatif, sehingga seluruh solusi menuju nol tanpa memandang syarat awalnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa tanda bagian real semua akar, bila semuanya negatif simpulkan stabil asimtotik, lalu sebutkan laju peluruhannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: u'' + 2u' + 5u = 0 stabil asimtotik karena akarnya −1 ± 2i. Latihan: periksa u'' + 4u' + 4u = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas derajat kestabilan; hanya dua golongan stabil dan tidak stabil yang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi golongan pertama. Sumber: Paul's Online Math Notes, *Differential Equations — Real Eigenvalues*, tanda bagian real akar dan perilaku solusi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap akar berulang berbagian real negatif membuat solusi tidak stabil.</p>

  </details>

  <details>
  <summary><h3>C. Ketidakstabilan dan akar positif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali ketidakstabilan dari adanya akar berbagian real positif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satu akar positif cukup</li>
    <li>Pertumbuhan eksponensial</li>
    <li>Dominasi suku</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kehadiran satu akar berbagian real positif sudah cukup membuat solusi tumbuh, karena sukunya mendominasi untuk t besar. Akar lain yang negatif tidak dapat menahan pertumbuhan itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cari akar berbagian real positif, tandai suku yang tumbuh, lalu simpulkan ketidakstabilannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: akar 0,5 dan −3 memberi solusi yang tumbuh mengikuti e^{0,5t}. Latihan: periksa persamaan dengan akar 0,1 dan −10.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pembatasan pertumbuhan oleh suku tak linear; model linear dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi golongan kedua. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.1 perilaku solusi untuk t besar.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap akar negatif yang lebih besar dapat meniadakan pertumbuhan akar positif.</p>

  </details>

  <details>
  <summary><h3>D. Kasus batas: akar berbagian real nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani kasus batas ketika bagian real akar sama dengan nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Akar imajiner murni</li>
    <li>Berdenyut tetap</li>
    <li>Akar nol</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila bagian real akar sama dengan nol, solusi tidak meluruh dan tidak tumbuh. Akar imajiner murni memberi osilasi dengan amplitudo tetap, sedangkan akar nol memberi suku konstan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah ada akar berbagian real nol, tentukan bentuk sukunya, lalu simpulkan perilaku jangka panjangnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: akar ±3i memberi solusi berosilasi dengan amplitudo tetap. Latihan: tentukan perilaku untuk akar 0 dan −2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas gangguan kecil yang dapat menggeser akar dari sumbu imajiner; hal itu disebut sebagai catatan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A sampai C dan menjadi golongan ketiga. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.6 catatan kestabilan solusi linear.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap akar imajiner murni termasuk stabil asimtotik.</p>

  </details>

  <details>
  <summary><h3>E. Membaca kestabilan dari koefisien</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai kestabilan tanpa memfaktorkan seluruh polinomial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Semua koefisien positif</li>
    <li>Akar berulang</li>
    <li>Pemeriksaan cepat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada persamaan orde dua, kestabilan asimtotik setara dengan kedua koefisien positif. Pada orde lebih tinggi, syarat itu perlu tetapi tidak selalu cukup sehingga pemfaktoran tetap diperlukan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa tanda koefisien lebih dahulu, bila orde dua simpulkan langsung, bila orde lebih tinggi faktorkan untuk memastikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: u'' + 2u' + 5u = 0 memiliki koefisien positif sehingga stabil asimtotik. Latihan: periksa persamaan orde tiga dengan koefisien positif yang memiliki akar positif.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kriteria Routh-Hurwitz secara rinci; pemeriksaan sederhana yang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B sampai D dan menjadi jalan pintas. Sumber: Paul's Online Math Notes, *Differential Equations — Real Eigenvalues*, tanda bagian real akar dan perilaku solusi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan syarat koefisien positif pada orde tinggi seolah-olah cukup.</p>

  </details>

  <details>
  <summary><h3>F. Kestabilan pada model terapan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan kestabilan pada model getaran dan rangkaian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Redaman positif</li>
    <li>Energi mengecil</li>
    <li>Tafsiran fisis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada model getaran dan rangkaian, kestabilan asimtotik setara dengan koefisien redaman positif. Secara fisis, energi sistem mengecil sampai kesetimbangan tercapai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa tanda koefisien redaman, simpulkan kestabilannya, lalu tafsirkan dalam bahasa energi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hambatan positif pada rangkaian RLC membuat muatannya menuju nol. Latihan: tafsirkan rangkaian dengan hambatan nol.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sumber energi luar yang terus bekerja; sistem bebas yang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 13 dan menyambung ke aplikasi teknik Bab 14. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Stability*, kestabilan berdasarkan tanda bagian real akar.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap redaman negatif tetap menstabilkan karena tetap ada redaman.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Aplikasi Teknik: Sistem Mekanis dan Struktural</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada model satu derajat kebebasan dengan parameter tetap. Struktur berderajat banyak dan bahan tak linear tidak dibahas.</p>

<p><strong>Catatan:</strong> Bab ini memindahkan model getaran ke persoalan teknik sederhana, mulai dari pemilihan parameter sampai pembacaan hasil bagi keputusan perancangan.</p>

  <details>
  <summary><h3>A. Dari spesifikasi menjadi model</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun model getaran dari spesifikasi teknik yang diberikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Data massa dan kekakuan</li>
    <li>Redaman terukur</li>
    <li>Penyederhanaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Spesifikasi teknik biasanya memberi massa, kekakuan, dan redaman terukur. Model disusun dengan menetapkan satu koordinat simpangan dan mengabaikan hal yang tidak berpengaruh besar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kumpulkan data, tetapkan koordinat, tuliskan asumsi penyederhanaan, lalu susun persamaannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah mesin bermassa 1 satuan pada penopang berkekakuan 4 dan peredam 2 memberi u'' + 2u' + 4u = 0. Latihan: susun model untuk massa 2 dan kekakuan 8.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas ketidakpastian parameter secara rinci; nilai tunggal dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan model getaran Bab 9 sampai Bab 11 dan menjadi langkah pertama aplikasi. Sumber: Paul's Online Math Notes, *Differential Equations — Mechanical Vibrations*, penerapan model getaran pada sistem nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan berat sebagai suku tetap karena simpangan tidak diukur dari titik setimbang.</p>

  </details>

  <details>
  <summary><h3>B. Memilih redaman untuk perancangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih nilai redaman agar sistem kembali tanpa osilasi berlebih.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peredaman kritis</li>
    <li>Nisbah redaman</li>
    <li>Batas praktis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perancang biasanya menginginkan sistem kembali ke kesetimbangan tanpa osilasi berlebih. Nilai redaman kritis menjadi acuan, sedangkan nilai nyata dipilih sedikit di bawah atau di atasnya sesuai keperluan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung redaman kritis dari massa dan kekakuan, bandingkan dengan redaman tersedia, lalu pilih nilai yang sesuai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada m = 1 dan k = 4, redaman kritis adalah 4 sehingga redaman 3 memberi osilasi kecil. Latihan: tentukan redaman kritis untuk m = 2 dan k = 8.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas biaya peredam; pemilihan dibatasi pada perilaku solusinya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan tiga jenis peredaman Bab 10 dan Subbab A. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.3 penerapan teknik.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap redaman terbesar selalu pilihan terbaik bagi perancangan.</p>

  </details>

  <details>
  <summary><h3>C. Balok dan lendutan sebagai persamaan orde empat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali lendutan balok sebagai persamaan orde empat dengan syarat batas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lendutan dan turunannya</li>
    <li>Syarat batas</li>
    <li>Beban terbagi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lendutan balok memenuhi persamaan orde empat yang menghubungkan turunan keempat lendutan dengan beban terbagi. Penyelesaiannya menuntut empat syarat batas, bukan syarat awal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis persamaan lendutannya, tentukan syarat batas di kedua ujung, lalu integrasikan bertahap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: balok dengan beban seragam dan kedua ujung ditumpu sederhana memiliki lendutan nol di kedua ujung. Latihan: sebutkan syarat batas untuk ujung terjepit.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menyelesaikan lendutan secara penuh; kerangka persamaan dan syarat batasnya yang ditunjukkan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan memperluas orde persamaan pada konteks teknik. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Applications*, pemodelan redaman pada struktur dan mesin.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai syarat awal pada masalah lendutan sehingga empat syaratnya tidak terpenuhi dengan benar.</p>

  </details>

  <details>
  <summary><h3>D. Membaca hasil model bagi keputusan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan hasil model menjadi keputusan perancangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Amplitudo terukur</li>
    <li>Batas aman</li>
    <li>Peringatan resonansi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil model dibaca sebagai amplitudo dan waktu kembali. Bila amplitudo melampaui batas aman atau frekuensi kerja mendekati frekuensi alami, perancangan perlu diubah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung amplitudo dan waktu kembalinya, bandingkan dengan batas, lalu tetapkan apakah parameter perlu diubah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: amplitudo 2 satuan melampaui batas 1,5 sehingga kekakuan perlu dinaikkan. Latihan: tentukan keputusan bila frekuensi kerja 1,9 dan frekuensi alami 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas faktor keamanan menurut standar; batas dipakai sebagai angka contoh.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan C serta menjadi penutup alur aplikasi. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.6 penerapan model orde dua.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca amplitudo pada satu waktu saja tanpa memeriksa puncaknya.</p>

  </details>

  <details>
  <summary><h3>E. Verifikasi model terhadap data</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi model dengan data pengamatan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Data simpangan</li>
    <li>Pencocokan parameter</li>
    <li>Sisa yang besar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi dilakukan dengan membandingkan solusi model terhadap data simpangan. Bila selisihnya besar dan berpola, asumsi model perlu ditinjau, bukan hanya parameternya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan solusi dengan data, hitung selisihnya, lalu telusuri apakah selisih itu berpola atau acak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: solusi model yang meluruh lebih cepat daripada data menandakan redaman terukur terlalu besar. Latihan: tentukan dugaan bila data berosilasi lebih lambat daripada model.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas metode kuadrat terkecil; pencocokan manual dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A sampai D dan menjadi pemeriksaan mutu model. Sumber: Paul's Online Math Notes, *Differential Equations — Mechanical Vibrations*, penerapan model getaran pada sistem nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah parameter berulang kali tanpa memeriksa apakah asumsinya yang keliru.</p>

  </details>

  <details>
  <summary><h3>F. Menyusun laporan singkat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun laporan singkat berisi model, hasil, dan tafsirannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur laporan</li>
    <li>Angka penting</li>
    <li>Pernyataan batas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laporan singkat memuat model beserta asumsinya, hasil perhitungan, dan tafsiran yang menyebut batas keberlakuannya. Angka disajikan secukupnya agar tidak menyesatkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis model dan asumsi, sajikan hasil utama, beri tafsiran, lalu sebutkan batas keberlakuannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: laporan memuat u'' + 2u' + 4u = 0, amplitudo 0,8 satuan, dan catatan bahwa model satu derajat kebebasan. Latihan: susun kerangka laporan untuk model dengan redaman kritis.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas format laporan menurut lembaga tertentu; kerangka umum dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 14 dan menyambung ke kesalahan umum Bab 15. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.3 penerapan teknik.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyajikan hasil tanpa menyebut asumsi sehingga tafsirannya terdengar lebih pasti daripada seharusnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Kesalahan Umum PDB Orde Tinggi</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada kekeliruan yang muncul dari contoh-contoh sebelumnya. Kekeliruan perhitungan aritmetika biasa tidak dibahas.</p>

<p><strong>Catatan:</strong> Bab ini menghimpun kekeliruan yang paling sering muncul pada penyelesaian persamaan linear orde tinggi, mulai dari penulisan akar sampai penerapan syarat awal.</p>

  <details>
  <summary><h3>A. Menulis akar kompleks secara keliru</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali dan menghindari kekeliruan penulisan akar kompleks.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanda bagian imajiner</li>
    <li>Faktor eksponensial</li>
    <li>Pasangan konjugat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kekeliruan lazim adalah menuliskan bagian imajiner dengan tanda yang salah atau melupakan faktor eksponensial dari bagian real akar. Keduanya mengubah bentuk solusi secara menyeluruh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis akar lengkapnya, pisahkan bagian real dan imajiner, lalu susun sukunya dengan memeriksa tanda dan faktornya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: akar −1 ± 2i memberi e^{−t}(c₁ cos 2t + c₂ sin 2t), bukan cos 2t + sin 2t tanpa faktor. Latihan: perbaiki penulisan untuk akar −3 ± i.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kekeliruan pada akar kompleks orde tinggi yang bercampur; contoh orde dua dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan akar kompleks Bab 3 dan menjadi kekeliruan pertama. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.1 kesalahan penulisan akar kompleks.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan bagian imajiner pada faktor eksponensial sehingga solusinya menjadi kompleks.</p>

  </details>

  <details>
  <summary><h3>B. Solusi khusus yang tumpang tindih</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghindari tebakan solusi khusus yang tumpang tindih dengan solusi homogen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan solusi homogen</li>
    <li>Pengali t</li>
    <li>Substitusi yang gagal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tebakan solusi khusus yang sudah muncul pada solusi homogen akan lenyap saat disubstitusikan. Gejalanya adalah persamaan mustahil atau koefisien yang tidak dapat ditentukan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa solusi homogen lebih dahulu, bila bentuk tebakan muncul di sana kalikan dengan t, lalu ulangi substitusinya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gaya sin 2t pada y'' + 4y = sin 2t menuntut tebakan dikalikan t. Latihan: tentukan tebakan untuk gaya e^{−2t} pada y'' − 4y' − 12y = e^{−2t}.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas tumpang tindih berulang lebih dari sekali; satu pengulangan dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan koefisien tak tentu Bab 5 dan Bab 6 serta menjadi kekeliruan kedua. Sumber: Paul's Online Math Notes, *Differential Equations — Undetermined Coefficients*, peringatan tentang tebakan yang tumpang tindih.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap persamaan mustahil berarti soalnya tidak memiliki solusi khusus.</p>

  </details>

  <details>
  <summary><h3>C. Menerapkan syarat awal pada solusi yang salah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan syarat awal pada solusi lengkap, bukan pada bagiannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Solusi lengkap dahulu</li>
    <li>Turunan solusi lengkap</li>
    <li>Pemeriksaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat awal harus diterapkan pada solusi lengkap yang sudah memuat solusi khusus. Menerapkannya pada solusi homogen menghasilkan konstanta yang tidak memenuhi persamaan aslinya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun solusi lengkap, turunkan bila perlu, terapkan syarat awal, lalu periksa hasilnya pada persamaan aslinya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y(0) = 1 pada y = c₁e^{−2t} + c₂e^{6t} − (3/7)e^{5t} memberi c₁ + c₂ = 10/7. Latihan: terapkan y'(0) = 0 pada solusi itu.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas syarat batas dua titik; syarat awal satu titik dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan penyelesaian lengkap Bab 5 dan menjadi kekeliruan ketiga. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.6 kesalahan pada syarat awal dan solusi khusus.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung konstanta dari solusi homogen lalu menambahkan solusi khusus di akhir.</p>

  </details>

  <details>
  <summary><h3>D. Mengabaikan jumlah konstanta yang diperlukan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan jumlah konstanta sesuai orde persamaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah konstanta</li>
    <li>Jumlah syarat</li>
    <li>Pemeriksaan akhir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Solusi umum orde n memuat tepat n konstanta bebas. Kekurangan konstanta biasanya berasal dari akar berulang yang ditulis sebagai satu suku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung orde persamaannya, hitung konstanta pada solusinya, lalu lengkapi bila jumlahnya kurang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: orde tiga yang solusinya hanya memuat dua konstanta menandakan satu akar berulang diabaikan. Latihan: periksa jumlah konstanta pada solusi orde empat.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas ketergantungan antar konstanta; konstanta dianggap bebas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan akar berulang Bab 2 dan Bab 4 serta menjadi kekeliruan keempat. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Common Errors*, daftar kekeliruan mahasiswa pada persamaan orde tinggi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan konstanta baru tanpa dasar sehingga solusinya tidak lagi memenuhi persamaan.</p>

  </details>

  <details>
  <summary><h3>E. Kekeliruan pada Euler-Cauchy</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghindari kekeliruan khas pada bentuk Euler-Cauchy.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktor ln x</li>
    <li>Osilasi terhadap ln x</li>
    <li>Selang berlakunya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada bentuk Euler-Cauchy, akar berulang menuntut faktor ln x, bukan x, dan akar kompleks menghasilkan osilasi terhadap ln x. Kekeliruan pada kedua hal itu mengubah bentuk solusi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa jenis akarnya, gunakan ln x pada kedua kasus itu, lalu sebutkan selang berlakunya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: akar −3 berulang memberi x^{−3}(c₁ + c₂ ln x). Latihan: perbaiki penulisan untuk akar ±2i.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas titik singular selain nol; selang positif dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan bentuk Euler-Cauchy Bab 8 dan menjadi kekeliruan kelima. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.1 kesalahan penulisan akar kompleks.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai faktor x pada akar berulang sehingga solusi keduanya bergantung linear.</p>

  </details>

  <details>
  <summary><h3>F. Membaca kestabilan secara tergesa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghindari kesimpulan kestabilan yang terlalu cepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Semua akar diperiksa</li>
    <li>Bagian real terbesar</li>
    <li>Kasus batas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesimpulan kestabilan harus didasarkan pada semua akar, bukan pada satu akar yang mudah dihitung. Akar negatif yang besar tidak meniadakan pertumbuhan dari akar positif yang kecil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar semua akar, tandai bagian realnya, lalu simpulkan berdasarkan bagian real terbesar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: akar −10 dan 0,1 tetap membuat solusi tumbuh. Latihan: simpulkan untuk akar −1, −2, dan 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kestabilan terhadap gangguan parameter; tanda akar dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 15 dan menyambung ke latihan terpadu Bab 16. Sumber: Paul's Online Math Notes, *Differential Equations — Undetermined Coefficients*, peringatan tentang tebakan yang tumpang tindih.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan stabil karena sebagian besar akar bernilai negatif.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Latihan Terpadu Persamaan Karakteristik dan Solusi Khusus</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada soal yang dapat diselesaikan dengan tangan dalam beberapa langkah. Soal yang menuntut perangkat lunak tidak dipakai.</p>

<p><strong>Catatan:</strong> Bab ini menyatukan homogen, gaya khusus, dan syarat awal dalam satu rangkaian latihan yang menuntut penyelesaian lengkap beserta pemeriksaannya.</p>

  <details>
  <summary><h3>A. Alur penyelesaian lengkap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalani alur penyelesaian lengkap secara berurutan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Homogen dahulu</li>
    <li>Solusi khusus</li>
    <li>Syarat awal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Alur penyelesaian lengkap dimulai dari persamaan homogen, dilanjutkan solusi khusus, dan ditutup penerapan syarat awal. Urutan itu mencegah penerapan syarat awal pada solusi yang belum lengkap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis persamaan homogen, tentukan solusi khususnya, jumlahkan, lalu terapkan syarat awal dan periksa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y'' + y = 2 dengan y(0) = 0 dan y'(0) = 1 memberi y = 2 − 2 cos t + sin t. Latihan: kerjakan alur yang sama untuk y'' + y = 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas soal dengan gaya berubah; gaya tetap bentuknya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan seluruh bab metode dan menjadi kerangka latihan. Sumber: Paul's Online Math Notes, *Differential Equations — Practice Problems*, latihan gabungan homogen dan tak homogen.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan syarat awal sebelum solusi khusus ditentukan.</p>

  </details>

  <details>
  <summary><h3>B. Latihan akar real dan gaya polinomial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan soal dengan akar real dan gaya polinomial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Akar berbeda</li>
    <li>Tebakan polinomial</li>
    <li>Pemeriksaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal jenis ini menggabungkan akar real berbeda dengan tebakan polinomial lengkap. Penyelesaiannya diperiksa dengan mensubstitusikan hasil akhir ke persamaan aslinya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan akar, susun solusi homogen, tebak polinomial lengkap, cocokkan koefisien, lalu periksa hasilnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y'' − 4y' − 12y = 12t memberi y = c₁e^{−2t} + c₂e^{6t} − t + 1/3. Latihan: selesaikan untuk gaya 6t².</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas gaya polinomial berderajat tinggi; derajat satu dan dua dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan koefisien tak tentu Bab 5 dan latihan Subbab A. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.2 latihan campuran.</p>
  <h4>Kesalahan umum</h4>
  <p>Menebak At saja untuk gaya 12t sehingga suku konstantanya tidak tercakup.</p>

  </details>

  <details>
  <summary><h3>C. Latihan akar kompleks dan gaya sinus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan soal dengan akar kompleks dan gaya sinus tanpa resonansi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Akar kompleks</li>
    <li>Pasangan sinus-kosinus</li>
    <li>Amplitudo hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal jenis ini menuntut penanganan akar kompleks pada solusi homogen dan tebakan berpasangan pada solusi khusus. Amplitudo solusi khusus dibaca dari koefisien yang diperoleh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan akar kompleksnya, tebak pasangan sinus-kosinus, cocokkan koefisien, lalu hitung amplitudonya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y'' − 4y' − 12y = sin 2t memberi yₚ = −(1/20) sin 2t + (1/40) cos 2t dengan amplitudo sekitar 0,056. Latihan: kerjakan untuk gaya cos 2t.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas resonansi pada latihan ini; kasus itu ditangani terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan gaya trigonometri Bab 6 dan Latihan Subbab A. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.7 latihan solusi khusus.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung amplitudo dari salah satu koefisien saja, padahal amplitudo gabungan keduanya.</p>

  </details>

  <details>
  <summary><h3>D. Latihan resonansi dengan syarat awal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan soal resonansi beserta syarat awalnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengali t</li>
    <li>Syarat awal</li>
    <li>Pertumbuhan amplitudo</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal resonansi menuntut tebakan yang dikalikan t. Syarat awalnya menentukan konstanta pada solusi homogen, sedangkan pertumbuhan amplitudo berasal dari solusi khususnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan tebakan dengan t, cocokkan koefisien, jumlahkan dengan solusi homogen, lalu terapkan syarat awal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y'' + 4y = sin 2t memberi y = C₂ sin 2t + (C₁ − t/4) cos 2t. Latihan: terapkan y(0) = 1 dan y'(0) = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas redaman sebagai pembatas; sistem tanpa redaman dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan resonansi Bab 11 dan Latihan Subbab A. Sumber: MIT OpenCourseWare 18.03SC, *Problem Sets*, latihan persamaan karakteristik dengan gaya luar.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap solusi khusus resonansi tetap beramplitudo konstan.</p>

  </details>

  <details>
  <summary><h3>E. Latihan Euler-Cauchy dan syarat awal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan soal Euler-Cauchy dengan syarat awal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Akar indikatif</li>
    <li>Bentuk pangkat</li>
    <li>Selang jawaban</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal Euler-Cauchy diselesaikan lewat persamaan indikatif, lalu syarat awal diterapkan pada bentuk pangkatnya. Jawabannya disajikan bersama selang x positif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun persamaan indikatif, tentukan akarnya, terapkan syarat awal, lalu sebutkan selangnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: x²y'' + 2xy' − 2y = 0 memberi y = C₁/x² + C₂x. Latihan: terapkan y(1) = 1 dan y'(1) = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas syarat awal di x negatif; selang positif dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan bentuk Euler-Cauchy Bab 8 dan Latihan Subbab A. Sumber: Paul's Online Math Notes, *Differential Equations — Practice Problems*, latihan gabungan homogen dan tak homogen.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan syarat awal pada x = 0 yang justru titik singularnya.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa jawaban latihan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa jawaban latihan secara sistematis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi balik</li>
    <li>Pemeriksaan syarat</li>
    <li>Pemeriksaan jumlah konstanta</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan sistematis mencakup tiga hal: substitusi balik ke persamaan, pemenuhan syarat awal, dan jumlah konstanta yang sesuai orde. Ketiga hal itu menangkap sebagian besar kekeliruan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan jawaban, periksa syarat awalnya, hitung konstantanya, lalu telusuri bagian yang gagal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jawaban y = 2 − 2 cos t + sin t memenuhi y(0) = 0 dan persamaannya. Latihan: periksa jawaban Latihan Subbab D dengan syarat awal yang diberikan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan dengan perangkat lunak; pemeriksaan tangan dilatih.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 16 dan menyambung ke latihan aplikasi Bab 17. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.2 latihan campuran.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa hanya syarat awal tanpa memeriksa persamaannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Latihan Aplikasi Fisika dan Teknik</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada model satu derajat kebebasan dan rangkaian seri sederhana. Sistem berderajat banyak tidak dibahas.</p>

<p><strong>Catatan:</strong> Bab ini menyelesaikan beberapa sistem fisika dan teknik dari penulisan persamaan sampai tafsir solusinya, dengan penekanan pada pemeriksaan hasil.</p>

  <details>
  <summary><h3>A. Soal getaran tanpa redaman</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan soal getaran tanpa redaman sampai tafsirannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model pegas-massa</li>
    <li>Syarat awal simpangan</li>
    <li>Amplitudo dan periode</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal getaran tanpa redaman menuntut penentuan frekuensi alami dari massa dan kekakuan, lalu penentuan amplitudo dari syarat awal. Jawabannya ditafsirkan sebagai gerak berulang dengan periode tertentu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis persamaan geraknya, tentukan frekuensi, terapkan syarat awal, lalu tafsirkan amplitudo dan periodenya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: model u'' + 4u = 0 dengan u(0) = 1 dan u'(0) = 0 memberi u = cos 2t dengan periode π. Latihan: kerjakan untuk u'(0) = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas gesekan kecil yang selalu ada pada sistem nyata; model ideal dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan model getaran Bab 9 dan menjadi soal aplikasi pertama. Sumber: Paul's Online Math Notes, *Differential Equations — Mechanical Vibrations*, soal terapan getaran.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung amplitudo tanpa menggabungkan kedua konstanta dari syarat awal.</p>

  </details>

  <details>
  <summary><h3>B. Soal getaran teredam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan soal getaran teredam dan menafsirkan jenis peredamannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Klasifikasi akar</li>
    <li>Selubung peluruhan</li>
    <li>Waktu menuju nol</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal teredam menuntut klasifikasi akar lebih dahulu, karena klasifikasi itu menentukan bentuk solusinya. Setelah itu amplitudo atau waktu peluruhannya ditafsirkan sesuai jenis peredaman.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung akar karakteristiknya, klasifikasikan peredamannya, susun solusinya, lalu tafsirkan peluruhannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: u'' + 2u' + 5u = 0 dengan u(0) = 1 dan u'(0) = 0 memberi osilasi yang meluruh dengan selubung e^{−t}. Latihan: tentukan waktu agar amplitudo tinggal 1/10.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas redaman yang berubah terhadap waktu; redaman dianggap tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan getaran teredam Bab 10 dan menjadi soal aplikasi kedua. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.3 soal terapan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklasifikasikan peredaman dari bentuk persamaan tanpa menghitung akarnya.</p>

  </details>

  <details>
  <summary><h3>C. Soal rangkaian RLC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan soal rangkaian RLC dengan sumber tetap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan muatan</li>
    <li>Klasifikasi tanggapan</li>
    <li>Nilai akhir muatan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal rangkaian menuntut penyusunan persamaan muatan dari nilai komponen, lalu klasifikasi tanggapannya. Untuk sumber tetap, muatan akhirnya dapat ditentukan tanpa menyelesaikan persamaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun persamaannya, klasifikasikan akarnya, selesaikan bila perlu, lalu tentukan nilai akhir muatannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rangkaian dengan L = 1, R = 2, dan C = 1/5 memberi Q'' + 2Q' + 5Q = E(t) dengan tanggapan berosilasi. Latihan: tentukan nilai akhir Q untuk E = 10.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sumber bolak-balik berfrekuensi berubah; sumber tetap dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan rangkaian RLC Bab 12 dan menjadi soal aplikasi ketiga. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.6 soal terapan model orde dua.</p>
  <h4>Kesalahan umum</h4>
  <p>Menentukan nilai akhir muatan tanpa memeriksa apakah sistemnya stabil.</p>

  </details>

  <details>
  <summary><h3>D. Soal balok dan syarat batas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun soal lendutan balok beserta syarat batasnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Orde empat</li>
    <li>Syarat batas</li>
    <li>Beban terbagi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal lendutan balok menuntut empat syarat batas, bukan syarat awal. Syarat itu menyatakan lendutan atau turunannya di kedua ujung balok.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis persamaan lendutannya, tetapkan syarat di kedua ujung, lalu integrasikan bertahap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: balok dengan kedua ujung ditumpu sederhana memiliki lendutan nol di kedua ujung. Latihan: sebutkan syarat untuk ujung terjepit pada satu sisi.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menyelesaikan lendutan secara penuh; penyusunan syarat batas yang dilatih.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan aplikasi teknik Bab 14 dan menjadi soal aplikasi keempat. Sumber: MIT OpenCourseWare 18.03SC, *Problem Sets*, soal aplikasi mekanis dan listrik.</p>
  <h4>Kesalahan umum</h4>
  <p>Memberikan syarat awal pada masalah balok sehingga jumlah syaratnya tidak sesuai.</p>

  </details>

  <details>
  <summary><h3>E. Soal resonansi pada sistem nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan soal resonansi dan menafsirkan risikonya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Frekuensi alami</li>
    <li>Frekuensi gaya</li>
    <li>Peringatan perancangan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal resonansi pada sistem nyata menuntut perbandingan frekuensi gaya dengan frekuensi alami. Bila keduanya sama, amplitudonya tumbuh dan perancangan perlu diubah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung frekuensi alami, bandingkan dengan frekuensi gaya, selesaikan bila berbeda, lalu beri peringatan bila sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sistem dengan frekuensi alami 2 yang didorong gaya berfrekuensi 2 mengalami resonansi. Latihan: tentukan frekuensi aman terdekat.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas redaman nyata yang membatasi amplitudo; kasus tanpa redaman dipakai sebagai batas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan resonansi Bab 11 dan Subbab A sampai D. Sumber: Paul's Online Math Notes, *Differential Equations — Mechanical Vibrations*, soal terapan getaran.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap frekuensi gaya sedikit berbeda sudah cukup aman tanpa memperkirakan amplitudonya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Tinjauan Terpadu PDB Orde Tinggi</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan bersifat merangkum dan tidak memperkenalkan metode baru. Perluasan ke sistem menjadi urusan Bab 19.</p>

<p><strong>Catatan:</strong> Bab ini merangkum karakteristik, solusi khusus, dan klasifikasi perilaku dalam satu peta yang dapat dipakai untuk memilih metode dengan cepat.</p>

  <details>
  <summary><h3>A. Peta keputusan memilih metode</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih metode berdasarkan bentuk persamaan yang dihadapi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Koefisien tetap atau variabel</li>
    <li>Homogen atau tak homogen</li>
    <li>Bentuk gaya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan metode bergantung pada tiga pertanyaan berurutan: apakah koefisiennya tetap, apakah persamaannya homogen, dan bila tak homogen, berbentuk apa gayanya. Jawaban itu menunjuk satu jalur penyelesaian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ajukan tiga pertanyaan itu berurutan, catat jawabannya, lalu ikuti jalur yang sesuai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: koefisien tetap, tak homogen, gaya sinus tanpa resonansi menunjuk jalur tebakan berpasangan. Latihan: tentukan jalur untuk persamaan berkoefisien variabel berbentuk Euler-Cauchy.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas persamaan di luar kelas yang dipelajari; jalur untuk kelas itu yang dipetakan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 2 sampai Bab 12 dan menjadi pintu tinjauan. Sumber: MIT OpenCourseWare 18.03SC, *Summary Notes*, peta metode persamaan linear orde tinggi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih metode dari bentuk gaya saja tanpa memeriksa koefisiennya.</p>

  </details>

  <details>
  <summary><h3>B. Peta akar karakteristik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan jenis akar ke bentuk solusi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Real berbeda</li>
    <li>Real berulang</li>
    <li>Kompleks konjugat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tiga jenis akar memberi tiga bentuk solusi: eksponensial berbeda, eksponensial dengan faktor t, dan eksponensial dikalikan kosinus-sinus. Peta ini berlaku untuk orde dua maupun orde lebih tinggi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan jenis akarnya, cocokkan dengan bentuk solusinya, lalu tuliskan sukunya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: akar −2 dan 6 memberi dua eksponensial, sedangkan akar −1 ± 2i memberi kosinus-sinus bereksponensial. Latihan: petakan akar −3 berulang.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas akar yang sangat berdekatan; kasus itu tetap dianggap berbeda.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 2 sampai Bab 4 dan menjadi peta inti. Sumber: Paul's Online Math Notes, *Differential Equations — Second Order ODEs*, ringkasan metode homogen dan tak homogen.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan dua akar berbeda menjadi satu suku karena keduanya negatif.</p>

  </details>

  <details>
  <summary><h3>C. Peta gaya dan tebakan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan bentuk gaya ke bentuk tebakan yang diperlukan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Polinomial</li>
    <li>Eksponen</li>
    <li>Sinus dan kosinus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap kelas gaya memiliki bentuk tebakan baku: polinomial memakai polinomial lengkap, eksponen memakai eksponensial, dan sinus-kosinus memakai pasangan keduanya. Pengali t ditambahkan bila tebakan muncul pada solusi homogen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kenali kelas gayanya, tulis tebakan bakunya, periksa tumpang tindih, lalu cocokkan koefisiennya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gaya sin 2t memakai tebakan A sin 2t + B cos 2t, dan pada persamaan y'' + 4y = sin 2t tebakan itu dikalikan t. Latihan: petakan gaya t²e^{t} bila dianggap gabungan dua kelas.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas gaya di luar tiga kelas itu; batas metode ditandai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 5 dan Bab 6 serta menjadi peta kedua. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.1–17.3 ringkasan bab.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai tebakan polinomial lengkap untuk gaya eksponen.</p>

  </details>

  <details>
  <summary><h3>D. Peta kestabilan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan tanda bagian real akar ke perilaku jangka panjang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Semua negatif</li>
    <li>Ada yang positif</li>
    <li>Semua nol bagian real</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta kestabilan menyatakan bahwa semua bagian real negatif berarti meluruh, adanya bagian real positif berarti tumbuh, dan bagian real nol berarti berdenyut tetap. Peta ini dipakai sebelum menghitung solusi lengkap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung akarnya, tandai bagian realnya, lalu letakkan hasilnya pada salah satu dari tiga golongan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: akar −1 ± 2i masuk golongan meluruh, sedangkan akar ±3i masuk golongan berdenyut tetap. Latihan: letakkan akar 0 dan −2 pada peta.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kestabilan tak linear; tanda akar pada model linear yang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 13 dan menjadi peta ketiga. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.6–4.7 ringkasan metode.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan akar imajiner murni pada golongan meluruh karena bagian realnya kecil.</p>

  </details>

  <details>
  <summary><h3>E. Kaitan dengan model terapan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaitkan setiap metode dengan model terapan yang memakainya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Getaran mekanis</li>
    <li>Rangkaian listrik</li>
    <li>Lendutan balok</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Metode yang dipelajari dipakai berulang pada model terapan: getaran mekanis dan rangkaian listrik memakai orde dua, sedangkan lendutan balok memakai orde empat. Pengenalan model membantu memilih besaran yang ditafsirkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kenali modelnya, tentukan ordenya, pilih metode yang sesuai, lalu tetapkan besaran yang akan ditafsirkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: model pegas-massa memakai orde dua dan menafsirkan simpangan, sedangkan lendutan balok memakai orde empat dan menafsirkan lendutan. Latihan: tentukan besaran yang ditafsirkan pada rangkaian RLC.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas model berderajat banyak; model satu derajat kebebasan dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 9 sampai Bab 14 dan menjadi peta keempat. Sumber: Paul's Online Math Notes, *Differential Equations — Second Order ODEs*, ringkasan metode homogen dan tak homogen.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai metode orde dua pada persamaan orde empat tanpa menambah syarat.</p>

  </details>

  <details>
  <summary><h3>F. Daftar periksa sebelum menutup soal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai daftar periksa untuk memastikan jawaban lengkap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah konstanta</li>
    <li>Syarat awal</li>
    <li>Pemeriksaan substitusi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daftar periksa memuat tiga butir: jumlah konstanta sesuai orde, syarat awal terpenuhi, dan hasil memenuhi persamaan aslinya. Ketiga butir itu menangkap kekeliruan yang paling sering terjadi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung konstanta, periksa syarat awal, substitusikan hasilnya, lalu perbaiki bagian yang gagal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: solusi orde dua dengan tiga konstanta langsung menandakan kekeliruan pada penulisan akar berulang. Latihan: periksa jawaban Latihan Bab 16 dengan daftar ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan dengan perangkat lunak; pemeriksaan tangan dilatih.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 18 dan menyambung ke jembatan sistem Bab 19. Sumber: MIT OpenCourseWare 18.03SC, *Summary Notes*, peta metode persamaan linear orde tinggi.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewati pemeriksaan substitusi karena jawabannya tampak rapi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Jembatan ke Sistem PDB: Fase dan Kestabilan Bersama</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada pengubahan dan pembacaan kestabilan. Analisis bidang fase secara penuh menjadi urusan Buku 37.</p>

<p><strong>Catatan:</strong> Bab ini mengubah persamaan orde tinggi menjadi sistem persamaan orde satu, lalu menunjukkan bahwa kestabilan yang dibaca dari akar karakteristik sepadan dengan kestabilan sistem itu.</p>

  <details>
  <summary><h3>A. Mengubah persamaan orde tinggi menjadi sistem</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah satu persamaan orde tinggi menjadi sistem orde satu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peubah fase</li>
    <li>Turunan berantai</li>
    <li>Jumlah persamaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengubahan dilakukan dengan menetapkan peubah fase sebagai turunan-turunan berturut-turut. Persamaan orde n berubah menjadi sistem n persamaan orde satu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan peubah fase, tulis turunannya, lalu susun sistemnya dan periksa jumlah persamaannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y'' + y = 0 menjadi y' = v dan v' = −y. Latihan: ubah y'' + 3y' + 2y = 0 menjadi sistem.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sistem tak linear; pengubahan pada persamaan linear dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan seluruh metode Bab 2 sampai Bab 13 dan membuka jembatan ke Buku 37. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Converting to First Order Systems*, peubah fase dan kestabilan bersama.</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan peubah fase tanpa menuliskan turunannya sehingga sistemnya tidak lengkap.</p>

  </details>

  <details>
  <summary><h3>B. Membaca titik tetap dari sistem</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan titik tetap sistem hasil pengubahan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan nol</li>
    <li>Titik asal</li>
    <li>Tafsiran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik tetap sistem dicari dengan menetapkan semua turunan sama dengan nol. Untuk persamaan linear homogen, titik tetapnya adalah titik asal pada ruang fase.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan turunan nol, selesaikan sistemnya, lalu tafsirkan titik tetap itu pada model asalnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sistem y' = v dan v' = −y memiliki titik tetap di (0, 0) yang sepadan dengan kesetimbangan. Latihan: cari titik tetap untuk sistem dari y'' + 3y' + 2y = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas titik tetap sistem tak linear; sistem linear dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi langkah pembacaan. Sumber: Paul's Online Math Notes, *Differential Equations — Systems of DEs*, pengubahan persamaan orde tinggi menjadi sistem.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari titik tetap dengan menetapkan peubah fase nol, bukan turunannya.</p>

  </details>

  <details>
  <summary><h3>C. Kesepadanan akar dan kestabilan sistem</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan kesepadanan akar karakteristik dengan kestabilan sistem.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Akar dan nilai eigen</li>
    <li>Tanda bagian real</li>
    <li>Kesimpulan sama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks sistem hasil pengubahan memiliki nilai eigen yang sama dengan akar karakteristik persamaan asalnya. Karena itu kesimpulan kestabilan dari akar karakteristik sepadan dengan kesimpulan dari nilai eigen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun matriks sistemnya, bandingkan nilai eigennya dengan akar karakteristik, lalu simpulkan kestabilannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: persamaan dengan akar −1 ± 2i menghasilkan matriks dengan nilai eigen −1 ± 2i sehingga keduanya stabil. Latihan: bandingkan untuk akar −2 dan −3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas nilai eigen berulang yang tidak diagonalisabel; kasus sederhana dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan kestabilan Bab 13. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.6 catatan pengubahan orde.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kedua sudut pandang dapat memberi kesimpulan berbeda pada sistem yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Gambar fase sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggambar sketsa fase untuk sistem orde dua sederhana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah lintasan</li>
    <li>Bentuk lintasan</li>
    <li>Pusat dan spiral</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sketsa fase memperlihatkan lintasan solusi pada bidang peubah fase. Akar kompleks memberi lintasan spiral menuju atau menjauhi titik asal, sedangkan akar imajiner murni memberi lintasan melingkar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan jenis akarnya, tentukan arah lintasannya, lalu gambar beberapa lintasan dari syarat awal berbeda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: akar ±3i memberi lintasan melingkar mengelilingi titik asal. Latihan: gambar lintasan untuk akar −1 ± 2i.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kestabilan struktural; sketsa sederhana yang dilatih.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan menjadi bekal Buku 37. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Converting to First Order Systems*, peubah fase dan kestabilan bersama.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar lintasan yang saling berpotongan, padahal lintasan solusi tidak berpotongan.</p>

  </details>

  <details>
  <summary><h3>E. Apa yang dilanjutkan di Buku 37</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan hal yang akan dilanjutkan pada buku berikutnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sistem linear</li>
    <li>Bidang fase penuh</li>
    <li>Model multivariabel</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Buku 37 melanjutkan pembahasan sistem linear, analisis bidang fase secara penuh, dan model multivariabel seperti interaksi dua populasi. Bab ini hanya menyiapkan pengubahan dan pembacaan awal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat hal yang sudah diperoleh, tandai yang belum, lalu hubungkan dengan judul bab pada buku berikutnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pengubahan orde tinggi menjadi sistem sudah diperoleh, sedangkan analisis bidang fase penuh belum. Latihan: sebutkan dua model multivariabel yang mungkin dibahas.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas isi Buku 37 secara rinci; hanya kaitannya yang ditunjukkan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 19 dan menyambung ke studi kasus Bab 20. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.1 catatan sistem padanan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pengubahan menjadi sistem sudah menyelesaikan seluruh persoalan sistem.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Studi Kasus: Menganalisis dan Menafsirkan Solusi Orde Tinggi</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada satu sistem satu derajat kebebasan dengan parameter yang diberikan. Perbandingan beberapa rancangan tidak dibahas.</p>

<p><strong>Catatan:</strong> Bab ini menuntun satu analisis lengkap sistem getaran teredam, dari penulisan persamaan sampai simpulan fisik beserta verifikasinya.</p>

  <details>
  <summary><h3>A. Merumuskan persoalan dan parameternya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan persoalan studi kasus beserta parameternya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Data yang diberikan</li>
    <li>Besaran yang dicari</li>
    <li>Asumsi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perumusan dimulai dengan mendaftar data, menetapkan besaran yang dicari, dan menuliskan asumsi. Asumsi menentukan batas keberlakuan seluruh jawaban berikutnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar data, tetapkan yang dicari, tulis asumsi, lalu susun modelnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sistem dengan m = 1, γ = 2, dan k = 5 dicari amplitudo awal dan waktu peluruhannya. Latihan: tentukan besaran yang dicari bila yang diberikan adalah simpangan awal.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas ketidakpastian data; nilai tunggal dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan aplikasi teknik Bab 14 dan menjadi langkah pertama studi kasus. Sumber: Paul's Online Math Notes, *Differential Equations — Mechanical Vibrations*, contoh lengkap getaran teredam.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan jawaban tanpa menyebut asumsi sehingga batasnya tidak jelas.</p>

  </details>

  <details>
  <summary><h3>B. Menyelesaikan dan mengklasifikasikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan persamaan studi kasus dan mengklasifikasikan perilakunya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Akar karakteristik</li>
    <li>Jenis peredaman</li>
    <li>Solusi lengkap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penyelesaian dimulai dari persamaan karakteristik, dilanjutkan klasifikasi peredaman, dan ditutup penyusunan solusi lengkap dengan syarat awal yang diberikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung akar, klasifikasikan peredaman, susun solusi, lalu terapkan syarat awalnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: u'' + 2u' + 5u = 0 memberi akar −1 ± 2i sehingga solusinya berosilasi meluruh. Latihan: klasifikasikan u'' + 4u' + 3u = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas redaman tak linear; model linear dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan getaran teredam Bab 10 dan Subbab A. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.6 studi kasus getaran.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyusun solusi sebelum mengklasifikasikan akarnya sehingga bentuknya keliru.</p>

  </details>

  <details>
  <summary><h3>C. Menghitung besaran yang bermakna</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung besaran bermakna seperti amplitudo awal dan waktu peluruhan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Amplitudo awal</li>
    <li>Selubung peluruhan</li>
    <li>Waktu mencapai ambang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Besaran bermakna dihitung dari solusi yang sudah diperoleh. Amplitudo awal berasal dari syarat awal, sedangkan waktu peluruhan dihitung dari selubung eksponensialnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan amplitudo dari syarat awal, tentukan selubungnya, lalu hitung waktu ketika selubung mencapai ambang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada u'' + 2u' + 5u = 0 dengan u(0) = 1 dan u'(0) = 0, selubung e^{−t} mencapai 1/10 pada t = ln 10 ≈ 2,3026. Latihan: hitung waktu untuk ambang 1/100.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas ambang yang bergantung waktu; ambang tetap dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi inti perhitungan. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.3 contoh terapan lengkap.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung waktu peluruhan dari puncak terakhir, bukan dari selubungnya.</p>

  </details>

  <details>
  <summary><h3>D. Menafsirkan hasil secara fisik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan hasil hitungan secara fisik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah osilasi</li>
    <li>Kecepatan peluruhan</li>
    <li>Batas keberlakuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tafsiran fisik menyebutkan berapa kali sistem berosilasi sebelum mereda, seberapa cepat peluruhannya, dan batas keberlakuan modelnya. Angka-angka itu dihubungkan dengan perilaku benda yang diamati.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hubungkan amplitudo dengan simpangan nyata, hubungkan waktu peluruhan dengan pengamatan, lalu sebutkan batasnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: selubung yang meluruh sepuluh kali dalam 2,3026 satuan waktu berarti sistem berosilasi sekitar 0,733 periode dalam selang itu. Latihan: tafsirkan hasil untuk ambang 1/100.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas ketidakcocokan dengan data nyata; tafsiran pada model dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan menjadi penutup tafsiran. Sumber: MIT OpenCourseWare 18.03SC, *Case Studies*, analisis lengkap sistem getaran teredam.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut jumlah osilasi tanpa menghubungkannya dengan periodenya.</p>

  </details>

  <details>
  <summary><h3>E. Verifikasi dan simpulan studi kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi hasil studi kasus dan menyusun simpulannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi balik</li>
    <li>Pemeriksaan syarat</li>
    <li>Simpulan bersyarat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi dilakukan dengan substitusi balik dan pemeriksaan syarat awal. Simpulan disusun bersyarat pada asumsi yang dipakai agar tidak melampaui batas model.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan hasilnya, periksa syarat awal, lalu susun simpulan yang menyebut asumsinya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: solusi u = e^{−t} cos 2t memenuhi u(0) = 1 dan persamaan aslinya sehingga simpulannya sah pada model itu. Latihan: susun simpulan untuk hasil ambang 1/100.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penerapan hasil pada standar teknik; simpulan pada batas model yang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 20 dan seluruh Buku 36. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.6 studi kasus getaran.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyusun simpulan umum padahal modelnya hanya satu derajat kebebasan.</p>

  </details>

</details>
