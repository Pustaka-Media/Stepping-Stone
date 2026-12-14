<h1>Divergensi dan Curl: Definisi dan Interpretasi</h1>

<p><strong>Catatan:</strong> Batas: divergensi dan curl — definisi, perhitungan, dan interpretasi pada koordinat Kartesius; peran keduanya di dalam teorema Green, Stokes, dan Gauss menjadi milik Buku 26 sampai Buku 28, sedangkan bentuk silinder dan bola diserahkan ke cabang lanjutan.</p>

<h2>Daftar Bab Buku 23</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membangun dua operator turunan medan: divergensi sebagai ∇· dan curl sebagai ∇×, beserta tafsir sumber serta putaran. Rangkaiannya meliputi tinjauan turunan parsial komponen, definisi dan perhitungan kedua operator, tafsir geometris, penerapan pada pola medan khas, sifat dan aturan diferensiasi, identitas divergensi curl, Laplasian, bentuk kutub pengantar, aplikasi kebocoran dan vortisitas, kesalahan umum, latihan terpadu divergensi dan curl, tinjauan persiapan teorema vektor, serta studi kasus analisis medan.</p>

<details>
<summary><h2>Bab 1: Tinjauan Turunan Parsial pada Komponen Medan</h2></summary>

<p><strong>Batas bab:</strong> Tanpa definisi divergensi dan curl; kedua operator itu dibahas pada Bab 2 dan Bab 6.</p>

<p><strong>Catatan:</strong> Bab ini mengulang turunan parsial yang menjadi bahan baku perhitungan divergensi dan curl.</p>

  <details>
  <summary><h3>A. Turunan parsial komponen medan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan komponen medan, lalu menyebutkan peubah yang dipertahankan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan terhadap x, y, dan z</li>
    <li>Peubah lain dianggap tetap</li>
    <li>Contoh P = x² y z</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan parsial komponen medan dihitung terhadap satu peubah dengan peubah lain dianggap tetap. Setiap komponen medan dapat diturunkan terhadap ketiga peubah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih peubah turunannya, lalu anggap peubah lain tetap, kemudian turunkan seperti biasa, misalnya P = x² y z.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: P = x² y z memiliki P_x = 2x y z, P_y = x² z, dan P_z = x² y. Latihan: turunkan Q = x y² terhadap ketiga peubah. Kunci: ∂Q/∂x = y², ∂Q/∂y = 2x y, dan ∂Q/∂z = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas turunan berarah; turunan yang dipakai hanya parsial terhadap sumbu koordinat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai turunan parsial Buku 16 Bab 2 dan komponen medan Buku 22 Bab 11. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.3 (*Partial Derivatives*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §4.3 (*Partial Derivatives*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan terhadap dua peubah sekaligus, sehingga hasilnya bukan turunan parsial.</p>

  </details>

  <details>
  <summary><h3>B. Turunan campuran dan kesamaan urutannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung turunan campuran, lalu memeriksa kesamaan urutannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan kedua campuran</li>
    <li>Kesamaan urutan pada fungsi halus</li>
    <li>Contoh P = x³ y²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan campuran adalah turunan parsial yang dilakukan dua kali terhadap peubah berbeda. Pada fungsi halus, urutan penurunannya tidak mengubah hasilnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama turunkan terhadap satu peubah, lalu turunkan hasilnya terhadap peubah lain, kemudian bandingkan dengan urutan terbalik, misalnya P = x³ y².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: P = x³ y² memberi P_xy = 6x² y dan P_yx = 6x² y sehingga urutannya sama. Latihan: periksa kesamaan itu pada Q = x² y³. Kunci: Q_xy = ∂(2x y³)/∂y = 6x y² dan Q_yx = ∂(3x² y²)/∂x = 6x y², sehingga Q_xy = Q_yx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi yang turunan campurannya tidak sama; fungsi pada contoh selalu halus.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan turunan orde tinggi Buku 16 Bab 3. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.3 (*Partial Derivatives*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §4.3 (*Partial Derivatives*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap urutan selalu berpengaruh, sehingga hasil yang sama dianggap kekeliruan.</p>

  </details>

  <details>
  <summary><h3>C. Menyusun tabel turunan komponen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tabel turunan, lalu memakainya untuk membaca pola medan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel tiga komponen dan tiga peubah</li>
    <li>Pembacaan pola dari tabel</li>
    <li>Contoh F = ⟨x y, y z, z x⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel turunan memuat sembilan entri untuk medan ruang, yaitu tiga komponen dikali tiga peubah. Tabel itu menjadi bahan langsung bagi divergensi dan curl.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama turunkan tiap komponen terhadap tiap peubah, lalu susun tabelnya, kemudian baca pola yang muncul, misalnya F = ⟨x y, y z, z x⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨x y, y z, z x⟩ memberi P_x = y, Q_y = z, dan R_z = x sehingga jumlahnya x + y + z. Latihan: susun tabel untuk F = ⟨x², y², z²⟩. Kunci: P_x = 2x, Q_y = 2y, R_z = 2z, sedangkan seluruh turunan silangnya nol.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan dengan lebih dari tiga komponen; tabel selalu berukuran tiga kali tiga.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi bahan Bab 2 serta Bab 6. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.3 (*Partial Derivatives*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §4.3 (*Partial Derivatives*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar baris komponen dengan kolom peubah, sehingga entri tabelnya berselisih posisi.</p>

  </details>

  <details>
  <summary><h3>D. Turunan pada titik dan nilainya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi turunan pada satu titik, lalu menafsirkan tandanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi titik setelah penurunan</li>
    <li>Tanda turunan sebagai arah perubahan</li>
    <li>Contoh P = x y² di titik (1, 2)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan parsial dapat dievaluasi pada satu titik setelah penurunannya selesai. Tanda hasilnya menunjukkan arah perubahan komponen di titik itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama turunkan komponennya, lalu substitusikan titiknya, kemudian tafsirkan tandanya, misalnya P = x y² di (1, 2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: P = x y² memberi P_x = y² = 4 dan P_y = 2x y = 4 pada titik (1, 2). Latihan: evaluasi kedua turunan itu pada (2, 1). Kunci: pada (2, 1), P_x = 1² = 1 dan P_y = 2(2)(1) = 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas evaluasi turunan pada kurva; evaluasi di sini hanya pada satu titik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan substitusi Buku 15 Bab 1. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.3 (*Partial Derivatives*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §4.3 (*Partial Derivatives*).</p>
  <h4>Kesalahan umum</h4>
  <p>Mensubstitusikan titik sebelum menurunkan, sehingga seluruh turunannya menjadi nol.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: turunan yang lenyap di seluruh medan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali turunan yang lenyap, lalu menjelaskan artinya bagi komponen medan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan nol berarti komponen tetap terhadap peubah itu</li>
    <li>Perbedaan dengan komponen yang nol</li>
    <li>Contoh P = 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan yang lenyap di seluruh medan berarti komponen itu tidak berubah terhadap peubah tersebut. Keadaan itu berbeda dari komponen yang bernilai nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama turunkan komponennya, lalu periksa hasilnya nol, kemudian tafsirkan ketetapannya, misalnya P = 3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: P = 3 memiliki P_x = P_y = P_z = 0 sehingga komponennya tetap di seluruh ruang meskipun nilainya tidak nol. Latihan: periksa turunan P = 2y terhadap x dan y. Kunci: ∂P/∂x = 0 (tetap terhadap x) dan ∂P/∂y = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas turunan yang lenyap hanya pada satu bidang; contoh memakai ketetapan menyeluruh.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian tinjauan turunan. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.3 (*Partial Derivatives*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §4.3 (*Partial Derivatives*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan komponen bernilai nol dari turunannya yang nol, padahal komponennya dapat tetap bukan nol.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Divergensi: Definisi dan Perhitungan</h2></summary>

<p><strong>Batas bab:</strong> Tanpa bentuk divergensi pada koordinat lengkung; bentuk kutub dibahas sebagai pengantar pada Bab 12.</p>

<p><strong>Catatan:</strong> Bab ini mendefinisikan divergensi sebagai operator diferensial ∇· pada koordinat Kartesius, bukan perkalian dengan nilai gradien suatu fungsi, dan melatih perhitungannya pada komponen medan.</p>

  <details>
  <summary><h3>A. Definisi divergensi melalui operator nabla</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan definisi divergensi, lalu membedakannya dari hasil kali titik biasa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>div F = ∇·F</li>
    <li>Jumlah turunan komponen searah</li>
    <li>Contoh F = ⟨x, y, z⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Divergensi medan F = ⟨P, Q, R⟩ adalah jumlah P_x + Q_y + R_z. Operator nabla bekerja sebagai turunan, bukan sebagai vektor yang dikalikan biasa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama turunkan P terhadap x, lalu Q terhadap y, kemudian R terhadap z, dan jumlahkan ketiganya, misalnya F = ⟨x, y, z⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨x, y, z⟩ berdivergensi 1 + 1 + 1 = 3. Latihan: hitung divergensi F = ⟨x², y², z²⟩. Kunci: div F = 2x + 2y + 2z.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas definisi divergensi melalui limit fluks; definisi operator dipakai sebagai titik tolak.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai turunan komponen Bab 1 dan operator nabla Buku 22 Bab 12. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan komponen medan tanpa menurunkannya, sehingga hasilnya bukan divergensi.</p>

  </details>

  <details>
  <summary><h3>B. Perhitungan pada medan dua dimensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung divergensi medan bidang, lalu menjelaskan komponen ketiga yang tidak ada.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>div F = P_x + Q_y pada bidang</li>
    <li>Komponen R yang tidak muncul</li>
    <li>Contoh F = ⟨x², y⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada medan bidang, divergensi hanya memuat dua suku karena komponen ketiganya nol dan tidak bergantung z. Bentuk itu sering dipakai pada aliran lapisan tipis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama turunkan P terhadap x, lalu Q terhadap y, kemudian jumlahkan tanpa suku ketiga, misalnya F = ⟨x², y⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨x², y⟩ berdivergensi 2x + 1. Latihan: hitung divergensi F = ⟨x y, x − y⟩. Kunci: div F = ∂(x y)/∂x + ∂(x − y)/∂y = y − 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas aliran tiga dimensi yang diproyeksikan; medan bidang dipakai apa adanya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan medan bidang Buku 22 Bab 11. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan turunan komponen ketiga meskipun medannya hanya dua dimensi.</p>

  </details>

  <details>
  <summary><h3>C. Divergensi pada medan ruang dengan suku campuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung divergensi medan ruang, lalu memeriksa hasilnya pada satu titik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku turunan yang berbeda peubah</li>
    <li>Pemeriksaan pada satu titik</li>
    <li>Contoh F = ⟨x y z, y² z, z³⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada medan ruang, setiap komponen diturunkan terhadap peubah yang sesuai dengan posisinya. Pemeriksaan pada satu titik memastikan turunannya tidak tertukar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama turunkan tiap komponen terhadap peubah posisinya, lalu jumlahkan, kemudian periksa pada satu titik, misalnya F = ⟨x y z, y² z, z³⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨x y z, y² z, z³⟩ berdivergensi y z + 2y z + 3z², yang pada (1, 2, 1) bernilai 2 + 4 + 3 = 9. Latihan: hitung divergensi di titik (0, 1, 2). Kunci: div F = y z + 2y z + 3z²; pada (0, 1, 2) nilainya 1(2) + 2(1)(2) + 3(4) = 18.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan dengan komponen trigonometri; contoh memakai komponen polinomial.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan tabel turunan Bab 1. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan komponen P terhadap y, padahal seharusnya terhadap x.</p>

  </details>

  <details>
  <summary><h3>D. Divergensi sebagai medan skalar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan divergensi sebagai fungsi skalar, lalu menghitungnya di beberapa titik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil berupa fungsi skalar</li>
    <li>Nilai berbeda di titik berbeda</li>
    <li>Contoh F = ⟨x², y², 0⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Divergensi menghasilkan fungsi skalar yang nilainya dapat berbeda di setiap titik. Karena itu divergensi disebut juga medan skalar turunan dari medan vektor.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung rumus umumnya, lalu evaluasi di dua titik, kemudian bandingkan nilainya, misalnya F = ⟨x², y², 0⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨x², y², 0⟩ berdivergensi 2x + 2y yang bernilai 4 di (1, 1) dan 0 di (1, −1). Latihan: hitung nilainya di (2, 3). Kunci: div F(2, 3) = 2(2) + 2(3) = 10.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan divergensi sebagai medan vektor; hasilnya selalu skalar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai C dan komponen skalar Buku 22 Bab 5. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan hasil divergensi sebagai vektor, sehingga operasi berikutnya salah.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: divergensi nol di seluruh medan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali medan berdivergensi nol, lalu menyebutkan contohnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat jumlah turunan nol</li>
    <li>Contoh medan tak termampatkan</li>
    <li>Contoh F = ⟨y z, x z, x y⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan berdivergensi nol memiliki jumlah turunan komponennya nol di seluruh titik. Medan seperti itu disebut tak termampatkan dan menjadi contoh penting pada aliran fluida.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung divergensinya, lalu periksa hasilnya nol, kemudian tafsirkan sifat tak termampatkannya, misalnya F = ⟨y z, x z, x y⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨y z, x z, x y⟩ berdivergensi 0 + 0 + 0 = 0 sehingga tak termampatkan. Latihan: periksa F = ⟨y z, x z, x y + z⟩. Kunci: div F = 0 + 0 + 1 = 1 ≠ 0, sehingga bukan medan berdivergensi nol.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bukti fisis tak termampatkan; sifat itu hanya dibaca dari nilai divergensinya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian definisi divergensi. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan medan tak termampatkan hanya karena satu suku turunannya nol.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Interpretasi Geometris Divergensi: Sumber dan Serapan</h2></summary>

<p><strong>Batas bab:</strong> Tanpa teorema divergensi; hubungan divergensi dengan fluks permukaan tertutup ada pada Buku 28.</p>

<p><strong>Catatan:</strong> Bab ini menafsirkan divergensi positif, negatif, dan nol sebagai sumber, serapan, dan keseimbangan.</p>

  <details>
  <summary><h3>A. Divergensi positif sebagai sumber</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan divergensi positif, lalu menunjuk titik sumber pada gambar medan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pancaran bersih keluar dari titik</li>
    <li>Contoh medan radial keluar</li>
    <li>Penanda pada gambar panah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Divergensi positif menandakan medan memancar keluar dari titik itu sehingga titik tersebut berperan sebagai sumber. Pada gambar panah, sumber terlihat dari panah yang saling menjauh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung divergensinya, lalu periksa tandanya, kemudian tunjukkan titik sumbernya pada gambar, misalnya medan radial keluar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨x, y⟩ berdivergensi 2 di seluruh bidang sehingga setiap titik berperan sebagai sumber. Latihan: hitung divergensi F = ⟨2x, 3y⟩ dan simpulkan sifatnya. Kunci: div F = 2 + 3 = 5 > 0, sehingga setiap titik berperan sebagai sumber.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas laju sumber per satuan volume secara fisis; tafsirannya dibatasi pada tanda.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai divergensi Bab 2 dan medan radial Buku 22 Bab 13. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap panah yang panjang selalu menandakan sumber, padahal arahnya harus saling menjauh.</p>

  </details>

  <details>
  <summary><h3>B. Divergensi negatif sebagai serapan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan divergensi negatif, lalu menunjuk titik serapan pada gambar medan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengerutan bersih menuju titik</li>
    <li>Contoh medan radial masuk</li>
    <li>Penanda pada gambar panah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Divergensi negatif menandakan medan mengumpul menuju titik itu sehingga titik tersebut berperan sebagai serapan. Pada gambar panah, serapan terlihat dari panah yang saling mendekat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung divergensinya, lalu periksa tandanya negatif, kemudian tunjukkan titik serapannya, misalnya medan radial masuk.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨−x, −y⟩ berdivergensi −2 sehingga setiap titik berperan sebagai serapan. Latihan: hitung divergensi F = ⟨−3x, −y⟩. Kunci: div F = −3 + (−1) = −4 < 0, sehingga setiap titik berperan sebagai serapan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas serapan pada medan yang hanya mengecil pada satu arah; bentuk itu dijelaskan pada Subbab E.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan divergensi Bab 2. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang tanda negatif, sehingga serapan terbaca sebagai sumber.</p>

  </details>

  <details>
  <summary><h3>C. Divergensi nol sebagai keseimbangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan divergensi nol, lalu membedakannya dari medan yang lenyap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keseimbangan aliran masuk dan keluar</li>
    <li>Medan tak lenyap namun berdivergensi nol</li>
    <li>Contoh F = ⟨−y, x⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Divergensi nol menandakan aliran masuk dan keluar di sekitar titik seimbang. Medan seperti itu belum tentu lenyap di titik tersebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung divergensinya, lalu periksa hasilnya nol, kemudian periksa nilai medannya di titik itu, misalnya F = ⟨−y, x⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨−y, x⟩ berdivergensi nol tetapi bernilai ⟨−1, 0⟩ di titik (0, 1) sehingga tidak lenyap. Latihan: periksa divergensi dan nilai medan F = ⟨y, −x⟩. Kunci: div F = 0 + 0 = 0, namun di (0, 1) nilai medannya ⟨1, 0⟩ ≠ ⟨0, 0⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan dengan divergensi nol di sebagian titik saja; contoh memakai divergensi nol menyeluruh.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan B serta medan sirkular Buku 22 Bab 13. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan medan lenyap dari divergensi nol, padahal keduanya tidak berhubungan langsung.</p>

  </details>

  <details>
  <summary><h3>D. Membaca tanda divergensi dari gambar panah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca tanda divergensi dari gambar, lalu memeriksanya dengan perhitungan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kerapatan panah di sekitar titik</li>
    <li>Arah panah pada sisi berlawanan</li>
    <li>Contoh medan dengan sumber di satu sisi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tanda divergensi dapat dibaca dari kerapatan panah: panah yang merenggang menandakan sumber, yang merapat menandakan serapan. Perhitungan dipakai untuk memastikan bacaan itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama amati kerapatan panahnya, lalu tentukan tandanya, kemudian hitung divergensinya sebagai pemeriksaan, misalnya medan dengan sumber di satu sisi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨x², 0⟩ memiliki divergensi 2x sehingga menjadi sumber pada x positif dan serapan pada x negatif. Latihan: baca tanda divergensi F = ⟨0, y²⟩ pada kedua sisi sumbu x. Kunci: div F = 2y, sehingga bertanda positif (sumber) untuk y > 0 dan negatif (serapan) untuk y < 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas gambar medan berskala logaritma; gambar dibaca dengan skala linear.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai C dan pembacaan panah Buku 22 Bab 7. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca kerapatan panah dari satu sisi saja, sehingga tanda divergensinya terbalik.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: divergensi yang berubah tanda di dalam medan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan garis tempat divergensi berganti tanda, lalu menafsirkannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Garis tempat divergensi nol</li>
    <li>Perubahan sumber menjadi serapan</li>
    <li>Contoh F = ⟨x² − y², 0⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian medan memiliki divergensi yang berganti tanda pada suatu garis atau kurva. Garis itu memisahkan wilayah sumber dari wilayah serapan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung rumus divergensinya, lalu cari tempat nilainya nol, kemudian tentukan tanda pada kedua sisinya, misalnya F = ⟨x² − y², 0⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨x² − y², 0⟩ berdivergensi 2x sehingga berganti tanda pada garis x = 0. Latihan: cari garis pergantian tanda untuk F = ⟨x y, 0⟩. Kunci: div F = y, sehingga berganti tanda pada sumbu x (garis y = 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas klasifikasi titik netral yang lebih rumit; contoh memakai garis lurus.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian interpretasi. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap tanda divergensi tetap di seluruh medan karena hanya diuji pada satu titik.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Divergensi pada Medan Seragam, Radial, dan Sirkular</h2></summary>

<p><strong>Batas bab:</strong> Tanpa divergensi medan dengan fungsi jarak sembarang; contoh dibatasi pangkat bulat sederhana.</p>

<p><strong>Catatan:</strong> Bab ini menghitung divergensi tiga pola medan khas untuk memperkuat interpretasi geometrisnya.</p>

  <details>
  <summary><h3>A. Divergensi medan seragam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung divergensi medan seragam, lalu menjelaskan hasilnya nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen tetap sehingga turunannya nol</li>
    <li>Tidak ada sumber maupun serapan</li>
    <li>Contoh F = ⟨2, −3, 5⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan seragam memiliki komponen tetap sehingga seluruh turunan parsialnya nol. Karena itu divergensinya nol dan medan itu tidak memiliki sumber maupun serapan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa ketetapan komponennya, lalu turunkan, kemudian simpulkan hasilnya nol, misalnya F = ⟨2, −3, 5⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨2, −3, 5⟩ berdivergensi 0 + 0 + 0 = 0. Latihan: hitung divergensi F = ⟨−1, 0, 7⟩. Kunci: div F = 0 + 0 + 0 = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan yang seragam hanya pada satu daerah; contoh memakai medan seragam menyeluruh.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai divergensi Bab 2 dan medan seragam Buku 22 Bab 10. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap medan seragam berdivergensi positif karena panahnya panjang, padahal turunannya nol.</p>

  </details>

  <details>
  <summary><h3>B. Divergensi medan radial berpangkat satu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung divergensi medan radial, lalu menghubungkannya dengan dimensi ruang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>div r⃗ = 3 pada ruang</li>
    <li>div r⃗ = 2 pada bidang</li>
    <li>Contoh F = ⟨x, y, z⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan radial r⃗ = ⟨x, y, z⟩ berdivergensi 3 pada ruang tiga dimensi dan 2 pada bidang. Angka itu sama dengan banyaknya komponen yang menyumbang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama turunkan setiap komponen terhadap peubah posisinya, lalu jumlahkan, kemudian bandingkan dengan dimensinya, misalnya F = ⟨x, y, z⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨x, y, z⟩ berdivergensi 3, sedangkan bentuk bidangnya ⟨x, y⟩ berdivergensi 2. Latihan: hitung divergensi F = ⟨2x, 2y, 2z⟩. Kunci: div F = 2 + 2 + 2 = 6.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan radial pada ruang berdimensi lebih dari tiga; dimensi yang dipakai dua dan tiga.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan medan radial Buku 22 Bab 13. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan hanya dua suku, sehingga hasilnya 2 padahal ruangnya tiga dimensi.</p>

  </details>

  <details>
  <summary><h3>C. Divergensi medan radial berpangkat negatif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung divergensi medan kebalikan kuadrat, lalu menjelaskan hasil nol di luar pusat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk r⃗/r³</li>
    <li>div = 0 untuk r bukan nol</li>
    <li>Contoh medan gaya kebalikan kuadrat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan r⃗/r³ berdivergensi nol di setiap titik kecuali pusatnya. Hasil itu menjadi contoh penting medan yang bersumber hanya di satu titik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan komponennya, lalu turunkan dengan aturan hasil bagi, kemudian jumlahkan dan sederhanakan, misalnya medan kebalikan kuadrat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨x, y, z⟩/r³ berdivergensi nol untuk r bukan nol. Latihan: periksa divergensi F = ⟨x, y⟩/r² pada bidang. Kunci: pada bidang dengan r² = x² + y², div(⟨x, y⟩/r²) = (y² − x²)/r⁴ + (x² − y²)/r⁴ = 0 untuk r ≠ 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas nilai divergensi di titik pusat; titik itu dikecualikan dari daerah asal medan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan aturan hasil bagi Buku 04 Bab 6. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap divergensi medan kebalikan kuadrat positif di mana-mana karena panahnya menjauhi pusat.</p>

  </details>

  <details>
  <summary><h3>D. Divergensi medan sirkular</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung divergensi medan sirkular, lalu menjelaskan hasilnya nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen silang tanpa suku searah</li>
    <li>div = 0 meskipun medan berputar</li>
    <li>Contoh F = ⟨−y, x⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan sirkular memiliki komponen yang saling silang sehingga divergensinya nol. Medan itu berputar tanpa menjadi sumber maupun serapan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama turunkan komponen pertamanya terhadap x, lalu komponen keduanya terhadap y, kemudian jumlahkan, misalnya F = ⟨−y, x⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨−y, x⟩ berdivergensi 0 + 0 = 0 meskipun medannya berputar. Latihan: hitung divergensi F = ⟨−2y, 2x⟩. Kunci: div F = 0 + 0 = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan sirkular dengan komponen tambahan searah; bentuk itu diuji pada latihan Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan medan sirkular Buku 22 Bab 13. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan medan berputar selalu berdivergensi besar, padahal hasilnya nol.</p>

  </details>

  <details>
  <summary><h3>E. Tabel pembanding tiga pola</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan tiga pola, lalu memakai tabelnya untuk menebak hasil hitung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel pola dan divergensinya</li>
    <li>Penebakan hasil sebelum menghitung</li>
    <li>Contoh tiga pola sekaligus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel pembanding memuat pola medan beserta divergensinya. Tabel itu dipakai untuk menebak hasil sebelum menghitung penuh sehingga kekeliruan tanda cepat terlihat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kenali polanya, lalu tebak divergensinya dari tabel, kemudian hitung untuk memastikan, misalnya tiga pola sekaligus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pola seragam berdivergensi 0, radial berpangkat satu 3, dan sirkular 0. Latihan: tebak divergensi medan ⟨3x, 3y, 3z⟩ sebelum menghitung. Kunci: tebakan pola radial berskala 3 memberi div F = 3 × 3 = 9 (tepat).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pola medan gabungan; bentuk itu diperiksa pada bab latihan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menjadi rujukan Bab 16. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan tabel untuk pola yang komponennya berbeda pangkat, sehingga tebakannya tidak berlaku.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: medan yang menyerupai radial tetapi bukan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan medan radial sejati, lalu menghindari penerapan rumus yang keliru.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen yang tidak sebanding jarak</li>
    <li>Uji kesebandingan komponen</li>
    <li>Contoh F = ⟨x³, y³, 0⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian medan tampak memancar tetapi komponennya tidak sebanding jarak, sehingga tidak termasuk radial sejati. Rumus divergensi radial tidak berlaku untuk medan seperti itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa kesebandingan komponennya terhadap jarak, lalu tentukan jenisnya, kemudian hitung divergensinya langsung, misalnya F = ⟨x³, y³, 0⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨x³, y³, 0⟩ bukan radial sejati karena komponennya berpangkat tiga, dan divergensinya 3x² + 3y², bukan 2 atau 3. Latihan: periksa F = ⟨2x, 2y, 0⟩. Kunci: F = ⟨2x, 2y, 0⟩ sebanding dengan ⟨x, y, 0⟩ pada bidang xy sehingga radial bidang, dengan div F = 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan yang radial hanya pada satu lingkaran; contoh memakai medan menyeluruh.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan menutup rangkaian pola medan. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai hasil divergensi radial 3 pada medan yang komponennya tidak sebanding jarak.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Sifat dan Aturan Diferensiasi Divergensi</h2></summary>

<p><strong>Batas bab:</strong> Tanpa aturan divergensi hasil kali vektor secara rinci; bentuk itu hanya disebut sebagai aturan tambahan.</p>

<p><strong>Catatan:</strong> Bab ini membahas sifat linear dan interaksi divergensi dengan operasi dasar pada medan.</p>

  <details>
  <summary><h3>A. Kelinearan divergensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai kelinearan, lalu memecah divergensi medan gabungan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>div(F + G) = div F + div G</li>
    <li>div(cF) = c div F</li>
    <li>Contoh dua medan polinomial</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Divergensi bersifat linear sehingga berlaku pada penjumlahan medan dan perkalian dengan konstanta. Sifat itu memungkinkan penghitungan per suku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pecah medan menjadi suku, lalu hitung divergensi tiap suku, kemudian jumlahkan hasilnya, misalnya F = ⟨x, y, 0⟩ dan G = ⟨x², y², 0⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: div(F + G) untuk F = ⟨x, y, 0⟩ dan G = ⟨x², y², 0⟩ adalah 2 + 2x + 2y. Latihan: hitung div(3F − 2G) untuk medan yang sama. Kunci: div(3F − 2G) = 3(2) − 2(2x + 2y) = 6 − 4x − 4y.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas divergensi hasil kali dua medan vektor; bentuk itu berada di luar cakupan bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai divergensi Bab 2 dan kelinearan turunan Buku 16 Bab 2. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengeluarkan konstanta dari dalam turunan tanpa mengalikannya, sehingga hasilnya tidak linear.</p>

  </details>

  <details>
  <summary><h3>B. Divergensi hasil kali fungsi skalar dengan medan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai aturan hasil kali, lalu memeriksa hasilnya pada satu titik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>div(fF) = f div F + ∇f · F</li>
    <li>Pemeriksaan pada satu titik</li>
    <li>Contoh f = x dan F = ⟨x, 0, 0⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Divergensi hasil kali fungsi skalar dengan medan memuat dua suku: fungsi dikali divergensi medan dan gradien fungsi dikalikan medan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung divergensi medannya, lalu hitung gradien fungsinya, kemudian jumlahkan kedua suku itu, misalnya f = x dan F = ⟨x, 0, 0⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk f = x dan F = ⟨x, 0, 0⟩ diperoleh div(fF) = x·1 + 1·x = 2x. Latihan: hitung aturan itu untuk f = y dan F = ⟨0, y, 0⟩. Kunci: div(fF) = y·1 + ⟨0, 1, 0⟩·⟨0, y, 0⟩ = y + y = 2y.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas aturan untuk hasil kali dua medan vektor; aturan itu hanya disebut pada catatan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan gradien Buku 17 Bab 2. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan suku kedua, sehingga hasilnya hanya fungsi dikali divergensi medan.</p>

  </details>

  <details>
  <summary><h3>C. Divergensi medan yang berasal dari geseran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung divergensi medan tergeser, lalu menjelaskan mengapa nilainya tidak berubah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pergeseran peubah pada komponen</li>
    <li>Nilai divergensi yang tetap</li>
    <li>Contoh F = ⟨x − 1, y − 2⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menggeser peubah pada komponen medan tidak mengubah divergensinya karena turunannya tetap satu. Sifat itu dipakai untuk menyederhanakan perhitungan pada medan bergeser.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan medan tergesernya, lalu turunkan komponennya, kemudian bandingkan dengan medan asalnya, misalnya F = ⟨x − 1, y − 2⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨x − 1, y − 2⟩ berdivergensi 2, sama dengan medan ⟨x, y⟩. Latihan: hitung divergensi F = ⟨x − 3, y + 4, z⟩. Kunci: div F = 1 + 1 + 1 = 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penskalaan peubah; bentuk itu diuji pada latihan Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan pergeseran grafik Buku 02 Bab 3. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira pergeseran menambah konstanta pada divergensi, padahal turunannya hilang.</p>

  </details>

  <details>
  <summary><h3>D. Aturan divergensi untuk medan radial terskala</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai aturan perkalian pada medan radial terskala, lalu memeriksa hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk g(r) r⃗ dengan r = |r⃗| &gt; 0 di ℝ³</li>
    <li>Hasil yang memuat g dan turunannya</li>
    <li>Contoh g(r) = r²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan radial terskala berbentuk g(r) r⃗ dengan g fungsi jarak. Divergensinya memuat suku g dikali tiga ditambah suku turunan g dikali jarak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan komponennya, lalu turunkan dengan aturan hasil kali, kemudian sederhanakan hasilnya, misalnya g(r) = r².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan r² r⃗ pada ℝ³ (r &gt; 0) berdivergensi 3r² + 2r² = 5r². Latihan: hitung divergensi medan r r⃗ untuk r &gt; 0 di ℝ³ dengan cara yang sama. Kunci: div(r r⃗) = r·3 + (r⃗/r)·r⃗ = 3r + r = 4r untuk r &gt; 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pembuktian umum aturan itu; aturan dipakai langsung pada contoh pangkat bulat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan Subbab B Bab 4. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan suku turunan g, sehingga hasilnya hanya tiga kali g.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: divergensi yang hanya bergantung satu peubah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali divergensi satu peubah, lalu menjelaskan pola sumbernya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus divergensi yang memuat satu peubah</li>
    <li>Pola sumber berupa lapisan sejajar</li>
    <li>Contoh F = ⟨x², 0, 0⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian medan memiliki divergensi yang hanya bergantung satu peubah sehingga pola sumbernya berupa lapisan sejajar. Bentuk itu memudahkan penggambaran sumber dan serapan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung divergensinya, lalu periksa peubah yang muncul, kemudian gambar lapisan sumbernya, misalnya F = ⟨x², 0, 0⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨x², 0, 0⟩ berdivergensi 2x sehingga lapisan sumbernya sejajar bidang yz. Latihan: tentukan lapisan sumber F = ⟨0, y², 0⟩. Kunci: div F = 2y, sehingga lapisan sumbernya sejajar bidang xz.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan dengan divergensi dua peubah sekaligus; bentuk itu ada pada latihan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian aturan divergensi. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap divergensi satu peubah berarti medannya juga hanya satu komponen.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Curl: Definisi dan Perhitungan</h2></summary>

<p><strong>Batas bab:</strong> Tanpa bentuk curl pada koordinat lengkung; bentuk silinder dan bola diserahkan ke cabang lanjutan.</p>

<p><strong>Catatan:</strong> Bab ini mendefinisikan curl sebagai operasi ∇× pada koordinat Kartesius, bukan perkalian gradien dengan medan, lalu melatih perhitungannya pada komponen medan.</p>

  <details>
  <summary><h3>A. Definisi curl melalui determinan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan definisi curl, lalu membedakannya dari hasil kali vektor biasa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>curl F = ∇ × F</li>
    <li>Determinan tiga baris dengan baris turunan</li>
    <li>Contoh F = ⟨y², x z, x y⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Curl medan F = ⟨P, Q, R⟩ adalah hasil kali vektor operator nabla dengan medan itu, yakni curl F = ∇ × F = ⟨∂R/∂y − ∂Q/∂z, ∂P/∂z − ∂R/∂x, ∂Q/∂x − ∂P/∂y⟩. Baris kedua determinan berisi operator turunan, bukan bilangan biasa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun determinan 3×3 dengan baris pertama i, j, k, baris kedua operator turunan (∂/∂x, ∂/∂y, ∂/∂z), dan baris ketiga komponen ⟨P, Q, R⟩; lalu ekspansikan kofaktor baris pertama menjadi i(∂R/∂y − ∂Q/∂z) − j(∂R/∂x − ∂P/∂z) + k(∂Q/∂x − ∂P/∂y), misalnya untuk F = ⟨y², x z, x y⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: curl ⟨y², x z, x y⟩ = ⟨x − x, 0 − y, z − 2y⟩ = ⟨0, −y, z − 2y⟩. Latihan: hitung curl ⟨0, 0, x y⟩. Kunci: curl ⟨0, 0, x y⟩ = ⟨x − 0, 0 − y, 0 − 0⟩ = ⟨x, −y, 0⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas definisi curl melalui sirkulasi kecil; definisi operator dipakai sebagai titik tolak.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai hasil kali vektor Buku 22 Bab 3 dan turunan komponen Bab 1. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan komponen medan dengan operator turunan secara acak, sehingga urutan suku tertukar.</p>

  </details>

  <details>
  <summary><h3>B. Perhitungan curl pada medan bidang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung curl medan bidang, lalu menafsirkan arah hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Curl medan bidang berarah sumbu z</li>
    <li>Selisih Q_x − P_y</li>
    <li>Contoh F = ⟨x y, 0⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Curl medan bidang selalu berarah sepanjang sumbu z dengan besar Q_x − P_y. Arah sumbu z positif menandakan putaran berlawanan arah jarum jam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama turunkan Q terhadap x, lalu turunkan P terhadap y, kemudian kurangkan, misalnya F = ⟨x y, 0⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨x y, 0⟩ memiliki Q_x − P_y = 0 − x = −x sehingga curl-nya ⟨0, 0, −x⟩. Latihan: hitung curl ⟨0, x²⟩. Kunci: Q_x − P_y = 2x − 0 = 2x, sehingga curl F = ⟨0, 0, 2x⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan bidang yang diletakkan pada bidang miring; bidang yang dipakai selalu bidang xy.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan medan bidang Buku 22 Bab 11. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik urutan pengurangan, sehingga tanda putarannya terbalik.</p>

  </details>

  <details>
  <summary><h3>C. Perhitungan curl pada medan ruang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung curl medan ruang, lalu memeriksa hasilnya pada satu titik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga komponen hasil curl</li>
    <li>Pemeriksaan pada satu titik</li>
    <li>Contoh F = ⟨x y z, y², z³⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Curl medan ruang memiliki tiga komponen yang masing-masing berupa selisih turunan silang. Pemeriksaan pada satu titik memastikan tidak ada komponen yang tertukar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung komponen pertama, lalu komponen kedua dan ketiga, kemudian periksa pada satu titik, misalnya F = ⟨x y z, y², z³⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨x y z, y², z³⟩ memiliki curl ⟨0 − 0, x y − 0, 0 − x z⟩ = ⟨0, x y, −x z⟩. Latihan: hitung curl medan itu pada titik (1, 2, 3). Kunci: pada (1, 2, 3), curl F = ⟨0, 1(2), −1(3)⟩ = ⟨0, 2, −3⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan dengan komponen trigonometri; contoh memakai komponen polinomial.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan hasil kali vektor Buku 22 Bab 3. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar urutan pengurangan pada satu komponen, sehingga tandanya berbeda dari komponen lain.</p>

  </details>

  <details>
  <summary><h3>D. Curl sebagai medan vektor dan uji nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan curl sebagai medan vektor, lalu memakai uji nol untuk medan irrotasional.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil berupa medan vektor</li>
    <li>Medan irrotasional bercurl nol</li>
    <li>Contoh F = ⟨x, y, z⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Curl menghasilkan medan vektor yang dapat berbeda di setiap titik. Medan yang curl-nya nol di seluruh daerah disebut irrotasional.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung curl-nya, lalu periksa apakah hasilnya nol di seluruh daerah, kemudian namai sifat medannya, misalnya F = ⟨x, y, z⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨x, y, z⟩ memiliki curl ⟨0, 0, 0⟩ sehingga irrotasional. Latihan: periksa apakah F = ⟨y, 0, 0⟩ irrotasional. Kunci: curl ⟨y, 0, 0⟩ = ⟨0, 0, −1⟩ ≠ ⟨0, 0, 0⟩, sehingga tidak irrotasional.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas hubungan irrotasional dengan konservatif secara rinci; hubungan itu ada pada Buku 25.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai C dan medan vektor Buku 22 Bab 5. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan medan irrotasional dari satu titik saja, padahal pemeriksaannya menyeluruh.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: curl yang hanya bernilai pada satu komponen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali curl satu komponen, lalu menjelaskan arah sumbu putarnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Curl dengan dua komponen nol</li>
    <li>Sumbu putar yang sejajar sumbu koordinat</li>
    <li>Contoh F = ⟨z², 0, 0⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian medan memiliki curl dengan hanya satu komponen bukan nol. Keadaan itu menandakan sumbu putarnya sejajar sumbu koordinat yang sesuai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung curl-nya, lalu periksa komponen yang bukan nol, kemudian tentukan sumbu putarnya, misalnya F = ⟨z², 0, 0⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨z², 0, 0⟩ memiliki curl ⟨0, 2z, 0⟩ sehingga sumbu putarnya sejajar sumbu y (untuk z ≠ 0). Latihan: tentukan sumbu putar F = ⟨0, z², 0⟩ untuk z ≠ 0. Kunci: curl ⟨0, z², 0⟩ = ⟨−2z, 0, 0⟩, sehingga sumbu putarnya sejajar sumbu x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sumbu putar miring; contoh memakai medan dengan curl sejajar sumbu koordinat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian definisi curl. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap komponen curl yang nol berarti putarannya tidak ada sama sekali.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Interpretasi Geometris Curl: Putaran Lokal</h2></summary>

<p><strong>Batas bab:</strong> Tanpa teorema Stokes; hubungan curl dengan sirkulasi batas ada pada Buku 27.</p>

<p><strong>Catatan:</strong> Bab ini menafsirkan besar curl sebagai kecenderungan medan memutar benda kecil di sekitarnya.</p>

  <details>
  <summary><h3>A. Percobaan kincir air sebagai gambaran lokal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan percobaan kincir, lalu menghubungkannya dengan besar curl.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kincir kecil yang berputar mengikuti medan</li>
    <li>Besar putaran sebanding besar curl</li>
    <li>Contoh medan geser</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kincir kecil yang diletakkan pada satu titik akan berputar bila medan di sekitarnya tidak seimbang. Besar putarannya sebanding dengan besar curl di titik itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama bayangkan kincir pada satu titik, lalu perhatikan beda kecepatan pada kedua lengannya, kemudian hubungkan dengan curl, misalnya medan geser.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada medan ⟨y, 0⟩ kincir berputar searah jarum jam karena curl-nya ⟨0, 0, −1⟩. Latihan: tentukan arah putar kincir pada medan ⟨0, x⟩. Kunci: curl ⟨0, x⟩ = ⟨0, 0, 1⟩, sehingga kincir berputar berlawanan arah jarum jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas momen inersia kincir; gambarannya hanya dipakai sebagai alat bantu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai curl Bab 6 dan medan nonseragam Buku 22 Bab 10. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kincir selalu berputar pada medan yang panahnya panjang, padahal beda kecepatan yang menentukan.</p>

  </details>

  <details>
  <summary><h3>B. Arah sumbu putar dari vektor curl</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan sumbu putar, lalu menjelaskan peran arah curl di dalamnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumbu putar sejajar curl</li>
    <li>Aturan tangan kanan</li>
    <li>Contoh curl ⟨0, 0, 2⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sumbu putar kincir sejajar vektor curl, dan arah putarnya mengikuti aturan tangan kanan terhadap vektor itu. Medan dengan curl sejajar sumbu z memutar kincir pada bidang xy.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung curl-nya, lalu tentukan arahnya, kemudian tentukan arah putar dengan aturan tangan kanan, misalnya curl ⟨0, 0, 2⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: curl ⟨0, 0, 2⟩ memberi putaran berlawanan arah jarum jam pada bidang xy. Latihan: tentukan arah putar untuk curl ⟨0, 0, −3⟩. Kunci: curl ⟨0, 0, −3⟩ memberi putaran searah jarum jam pada bidang xy.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas putaran pada bidang miring; contoh memakai sumbu koordinat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan hasil kali vektor Buku 22 Bab 3. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik arah putar karena mengabaikan aturan tangan kanan.</p>

  </details>

  <details>
  <summary><h3>C. Curl nol dan medan irrotasional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali medan irrotasional, lalu menjelaskan mengapa kincirnya tidak berputar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Curl nol di seluruh medan</li>
    <li>Kincir yang tidak berputar</li>
    <li>Contoh medan radial</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada medan irrotasional, kincir kecil tidak berputar meskipun medannya tidak seragam. Keadaan itu terjadi karena beda kecepatan pada kedua lengan kincir saling menghapus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung curl-nya, lalu periksa hasilnya nol, kemudian jelaskan putaran kincirnya, misalnya medan radial.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan radial ⟨x, y⟩ memiliki curl nol sehingga kincir tidak berputar meskipun panahnya memancar. Latihan: periksa putaran kincir pada medan ⟨2x, 2y⟩. Kunci: curl ⟨2x, 2y⟩ = ⟨0, 0, 0⟩, sehingga kincir tidak berputar.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan dengan curl nol hanya di satu titik; contoh memakai curl nol menyeluruh.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan medan radial Buku 22 Bab 13. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap medan yang panahnya memancar pasti memutar kincir.</p>

  </details>

  <details>
  <summary><h3>D. Pengaruh skala pada tafsir curl</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan pengaruh ukuran kincir, lalu memakai skala kecil sebagai pendekatan lokal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Curl sebagai besaran lokal</li>
    <li>Ukuran kincir yang mengecil</li>
    <li>Contoh F = ⟨0, x², 0⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Curl adalah besaran lokal sehingga tafsirnya paling tepat pada kincir yang sangat kecil. Pada kincir besar, medan di sepanjang lengannya sudah berubah sehingga putarannya tidak lagi mewakili satu titik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama perhatikan perubahan medan pada ukuran kincir, lalu perkecil ukurannya, kemudian bandingkan hasilnya, misalnya medan dengan curl berubah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada medan ⟨0, x², 0⟩, curl-nya ⟨0, 0, 2x⟩ berubah terhadap x sehingga kincir besar merata-ratakan putaran di beberapa posisi dan tidak mewakili satu titik. Latihan: jelaskan pengaruh ukuran kincir pada medan ⟨y², 0, 0⟩. Kunci: pada ⟨y², 0⟩ curl-nya ⟨0, 0, −2y⟩ berubah menurut y, sehingga kincir harus cukup kecil agar mewakili putaran di satu titik.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas limit ukuran kincir secara formal; gambarannya dipakai secara kualitatif.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan batas lokal Buku 16 Bab 1. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap hasil pada kincir besar berlaku untuk titik pusatnya.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: medan dengan putaran tetapi curl nol di satu titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan titik curl nol di dalam medan berputar, lalu menjelaskan artinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik tempat curl lenyap</li>
    <li>Putaran yang hilang hanya di titik itu</li>
    <li>Contoh F = ⟨−y², x², 0⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian medan berputar di hampir semua titik tetapi curl-nya lenyap pada suatu garis atau titik. Pada titik itu kincir tidak berputar meskipun medan di sekitarnya berputar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung curl-nya, lalu cari tempat nilainya nol, kemudian jelaskan putaran di titik itu, misalnya F = ⟨−y², x², 0⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨−y², x², 0⟩ memiliki curl ⟨0, 0, 2x + 2y⟩ yang lenyap pada garis y = −x. Latihan: cari garis curl nol pada F = ⟨−y², x², 0⟩ setelah komponennya diubah menjadi ⟨−y³, x³, 0⟩. Kunci: curl ⟨−y³, x³, 0⟩ = ⟨0, 0, 3x² + 3y²⟩, yang hanya nol di titik asal (0, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas klasifikasi titik netral; contoh memakai garis lurus.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian tafsir curl. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan medan irrotasional dari satu titik tempat curl lenyap.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Curl pada Medan Sirkular dan Medan Kekuatan Sentral</h2></summary>

<p><strong>Batas bab:</strong> Tanpa medan gaya sentral dengan fungsi jarak sembarang; contoh dibatasi pangkat bulat.</p>

<p><strong>Catatan:</strong> Bab ini menghitung curl pada pola putar dan medan berpusat untuk membandingkan keduanya.</p>

  <details>
  <summary><h3>A. Curl medan sirkular berpangkat satu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung curl medan sirkular, lalu menghubungkannya dengan besar putaran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>curl ⟨−y, x⟩ = ⟨0, 0, 2⟩</li>
    <li>Besar putaran tetap</li>
    <li>Contoh F = ⟨−y, x, 0⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan sirkular ⟨−y, x, 0⟩ memiliki curl tetap ⟨0, 0, 2⟩ sehingga setiap titik berputar sama cepat. Nilai itu berasal dari selisih turunan silangnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama turunkan kedua komponennya, lalu hitung selisihnya, kemudian tafsirkan hasilnya, misalnya F = ⟨−y, x, 0⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨−y, x, 0⟩ memiliki curl ⟨0, 0, 2⟩ sehingga kincir berputar dengan laju tetap. Latihan: hitung curl F = ⟨−3y, 3x, 0⟩. Kunci: curl F = ⟨0, 0, 3 − (−3)⟩ = ⟨0, 0, 6⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan sirkular yang pusatnya bergeser; contoh memakai pusat di titik asal.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai curl Bab 6 dan medan sirkular Buku 22 Bab 13. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap curl medan sirkular bergantung jarak, padahal pada bentuk ini nilainya tetap.</p>

  </details>

  <details>
  <summary><h3>B. Curl medan sirkular berpangkat lebih tinggi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung curl medan berpangkat, lalu menentukan tempat curl terbesar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Curl yang bergantung jarak</li>
    <li>Titik dengan curl terbesar</li>
    <li>Contoh F = ⟨−y(x² + y²), x(x² + y²), 0⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan sirkular berpangkat lebih tinggi memiliki curl yang bergantung posisi. Nilainya dapat membesar atau mengecil menjauhi pusat, sehingga putaran kincir tidak seragam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung curl-nya, lalu periksa ketergantungannya pada posisi, kemudian tentukan tempat nilainya terbesar, misalnya F = ⟨−y(x² + y²), x(x² + y²), 0⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨−y(x² + y²), x(x² + y²), 0⟩ memiliki curl ⟨0, 0, 4(x² + y²)⟩ yang membesar kuadratik terhadap jarak dari pusat. Latihan: hitung curl F = ⟨−y(x² + y²)², x(x² + y²)², 0⟩ dan tentukan arah pembesarannya. Kunci: curl F = ⟨0, 0, 6(x² + y²)²⟩, nilainya membesar seiring bertambahnya jarak r = √(x² + y²) dari pusat.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas optimasi curl pada daerah terbatas; contoh dibatasi pada arah dengan nilai terbesar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab C Bab 6. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap curl terbesar selalu di pusat putaran.</p>

  </details>

  <details>
  <summary><h3>C. Curl medan berpusat selalu nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan curl medan berpusat nol, lalu menjelaskan sebabnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Medan radial dengan fungsi jarak</li>
    <li>Curl nol karena simetri</li>
    <li>Contoh F = (x² + y²)⟨x, y, 0⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan berpusat yang komponennya sebanding jarak memiliki curl nol karena tidak ada beda kecepatan yang memutar kincir. Simetri radial menghapus seluruh suku putaran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan komponennya, lalu hitung curl-nya, kemudian periksa hasilnya nol, misalnya F = (x² + y²)⟨x, y, 0⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨x(x² + y²), y(x² + y²), 0⟩ memiliki Q_x − P_y = 2xy − 2xy = 0 sehingga curl-nya ⟨0, 0, 0⟩. Latihan: hitung curl F = (x² + y² + z²)⟨x, y, z⟩. Kunci: turunan silang Q_x − P_y = 2xy − 2xy = 0, P_z − R_x = 2xz − 2xz = 0, dan R_y − Q_z = 2yz − 2yz = 0, sehingga curl F = ⟨0, 0, 0⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan dibatasi pada medan berpusat halus dengan faktor jarak polinomial; medan berpusat yang memiliki singularitas di titik asal dibahas pada Bab 10 Subbab E.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan medan radial Buku 22 Bab 13. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap medan berpusat bercurl besar karena panahnya memancar kuat.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan curl kedua pola pada satu titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan kedua pola, lalu memilih pola yang menghasilkan putaran lebih besar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai curl kedua pola di titik sama</li>
    <li>Pemilihan pola berdasarkan putaran</li>
    <li>Contoh titik (1, 1)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada titik yang sama, medan sirkular dan medan berpusat memberi nilai curl yang sangat berbeda. Perbandingan itu dipakai memilih pola yang sesuai dengan putaran yang diinginkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung curl kedua pola, lalu bandingkan nilainya di titik yang sama, kemudian pilih yang lebih besar, misalnya titik (1, 1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada (1, 1), medan ⟨−y, x, 0⟩ bercurl ⟨0, 0, 2⟩ (dengan besar 2) sedangkan medan ⟨x, y, 0⟩ bercurl ⟨0, 0, 0⟩ (besar 0). Latihan: bandingkan keduanya pada titik (2, 0). Kunci: pada (2, 0), medan ⟨−y, x, 0⟩ tetap bercurl ⟨0, 0, 2⟩ sedangkan ⟨x, y, 0⟩ bercurl ⟨0, 0, 0⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kombinasi kedua pola; bentuk gabungan diperiksa pada latihan Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan C serta Subbab A Bab 7. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan besar panah kedua pola, padahal yang menentukan putaran adalah curl-nya.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: medan gabungan putar dan pancar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan bagian putar dan bagian pancar, lalu menghitung curl serta divergensinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gabungan pola sirkular dan radial</li>
    <li>Curl yang hanya melihat bagian putar</li>
    <li>Contoh F = ⟨x − y, x + y, 0⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan gabungan dapat memuat bagian yang memancar dan bagian yang berputar sekaligus. Curl hanya menangkap bagian putarnya, sedangkan divergensi menangkap bagian pancarnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pisahkan bagian radial dan sirkularnya, lalu hitung curl dan divergensinya, kemudian tafsirkan masing-masing, misalnya F = ⟨x − y, x + y, 0⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨x − y, x + y, 0⟩ memiliki divergensi 2 dan curl ⟨0, 0, 2⟩ sehingga memancar sekaligus berputar. Latihan: hitung keduanya untuk F = ⟨2x + y, −x + 2y, 0⟩. Kunci: div F = 2 + 2 = 4 dan curl F = ⟨0, 0, −1 − 1⟩ = ⟨0, 0, −2⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas dekomposisi Helmholtz secara umum; pemisahan di sini dilakukan dengan pengamatan pola.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian curl pola medan. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan medan tidak berputar karena divergensinya bukan nol.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Sifat dan Aturan Diferensiasi Curl</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pembuktian formal aturan hasil kali; aturan dipakai langsung pada contoh.</p>

<p><strong>Catatan:</strong> Bab ini membahas sifat linear curl dan interaksinya dengan operasi medan lain.</p>

  <details>
  <summary><h3>A. Kelinearan curl</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai kelinearan curl, lalu memecah perhitungan medan gabungan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>curl(F + G) = curl F + curl G</li>
    <li>curl(cF) = c curl F</li>
    <li>Contoh dua medan bidang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Curl bersifat linear sehingga berlaku pada penjumlahan medan dan perkalian konstanta. Sifat itu memungkinkan perhitungan per suku tanpa menggabungkan medan lebih dahulu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pecah medannya, lalu hitung curl tiap suku, kemudian jumlahkan hasilnya, misalnya F = ⟨0, x², 0⟩ dan G = ⟨0, 0, y⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: curl F + curl G untuk F = ⟨0, x², 0⟩ (bercurl ⟨0, 0, 2x⟩) dan G = ⟨0, 0, y⟩ (bercurl ⟨1, 0, 0⟩) adalah ⟨1, 0, 2x⟩. Latihan: hitung curl(2F − 3G) untuk medan yang sama. Kunci: curl(2F − 3G) = 2⟨0, 0, 2x⟩ − 3⟨1, 0, 0⟩ = ⟨−3, 0, 4x⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas curl hasil kali dua medan vektor; bentuk itu hanya disebut sebagai aturan tambahan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai curl Bab 6 dan kelinearan turunan Buku 16 Bab 2. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar urutan penjumlahan pada satu komponen, sehingga tandanya terbalik.</p>

  </details>

  <details>
  <summary><h3>B. Aturan curl untuk medan bergantung satu peubah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan curl medan satu peubah, lalu menjelaskan arah putar yang muncul.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Medan yang hanya memuat satu peubah</li>
    <li>Curl yang komponennya bergantung pada satu peubah tersebut</li>
    <li>Contoh F = ⟨0, x², 0⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan dengan satu komponen tak nol yang hanya bergantung pada satu peubah menghasilkan curl yang komponennya hanya bergantung pada peubah tersebut; arah sumbu putarnya sejajar satu sumbu koordinat, sedangkan nilainya dapat berubah menurut peubah itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa peubah yang muncul, lalu turunkan komponennya, kemudian tentukan sumbu putarnya, misalnya F = ⟨0, x², 0⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨0, x², 0⟩ memiliki curl ⟨0, 0, 2x⟩ yang bergantung x saja. Latihan: hitung curl F = ⟨0, 0, y³⟩. Kunci: curl ⟨0, 0, y³⟩ = ⟨3y², 0, 0⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas aturan hasil kali pada fungsi peubah tunggal; kasus itu dibahas pada Subbab berikutnya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab C Bab 6. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap curl medan satu peubah selalu tetap, padahal nilainya dapat bergantung peubah itu.</p>

  </details>

  <details>
  <summary><h3>C. Curl medan tergeser dan terskala</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung curl medan tergeser, lalu menjelaskan pengaruh penskalaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pergeseran yang tidak mengubah curl</li>
    <li>Penskalaan yang melipatgandakan curl</li>
    <li>Contoh F = ⟨−(y − 1), x + 2, 0⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pergeseran peubah tidak mengubah curl, sedangkan penskalaan komponen melipatgandakan nilainya sesuai faktor skala. Kedua sifat itu dipakai untuk menyederhanakan perhitungan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan medan tergeser atau terskalanya, lalu hitung curl-nya, kemudian bandingkan dengan medan asalnya, misalnya F = ⟨−(y − 1), x + 2, 0⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨−(y − 1), x + 2, 0⟩ bercurl ⟨0, 0, 2⟩, sama dengan medan asal ⟨−y, x, 0⟩. Latihan: hitung curl medan G = ⟨0, 2x², 0⟩ yang komponennya diskalakan dua dari ⟨0, x², 0⟩. Kunci: curl ⟨0, 2x², 0⟩ = 2⟨0, 0, 2x⟩ = ⟨0, 0, 4x⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penskalaan peubah bebas; contoh memakai penskalaan nilai komponen.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan pergeseran Buku 22 Bab 13. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pergeseran menambah konstanta pada curl, padahal turunannya hilang.</p>

  </details>

  <details>
  <summary><h3>D. Urutan curl dan divergensi yang tidak dapat ditukar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan urutan kedua operator, lalu menjelaskan hasil yang berbeda jenis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>div curl F berupa skalar</li>
    <li>curl grad f berupa vektor</li>
    <li>Contoh f = x² y</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Divergensi curl menghasilkan skalar, sedangkan curl gradien menghasilkan vektor. Kedua urutan itu tidak dapat ditukar karena jenis hasilnya berbeda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan operator dalamnya, lalu hitung hasilnya, kemudian periksa jenis hasilnya, misalnya f = x² y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: curl grad f untuk f = x² y adalah ⟨0, 0, 0⟩ karena gradiennya ⟨2x y, x², 0⟩ bercurl nol. Latihan: hitung div curl untuk F = ⟨0, 0, x y⟩. Kunci: curl F = ⟨x, −y, 0⟩ dan div(curl F) = 1 + (−1) + 0 = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bukti identitas kedua urutan; buktinya ada pada Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan operator divergensi Bab 2. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kedua urutan memberi hasil yang sama karena notasinya mirip.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: aturan yang gagal pada medan tidak halus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali medan tidak halus, lalu menjelaskan mengapa aturan curl tidak berlaku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik dengan turunan yang tidak ada</li>
    <li>Medan dengan komponen bernilai mutlak</li>
    <li>Contoh F = ⟨0, |x|, 0⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan curl memerlukan komponen yang dapat diturunkan. Pada medan dengan komponen bernilai mutlak, turunannya tidak ada di titik sudut sehingga curl tidak terdefinisi di sana.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa kehalusan komponennya, lalu cari titik sudutnya, kemudian tentukan daerah berlakunya aturan, misalnya F = ⟨0, |x|, 0⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨0, |x|, 0⟩ memerlukan turunan Q_x = ∂|x|/∂x yang tidak ada di x = 0, sehingga curl-nya hanya terdefinisi untuk x ≠ 0 (bernilai ⟨0, 0, 1⟩ untuk x > 0 dan ⟨0, 0, −1⟩ untuk x < 0). Latihan: periksa F = ⟨0, 0, |y|⟩. Kunci: R = |y| tidak memiliki turunan R_y di y = 0, sehingga curl ⟨0, 0, |y|⟩ hanya terdefinisi untuk y ≠ 0 (bernilai ⟨1, 0, 0⟩ untuk y > 0 dan ⟨−1, 0, 0⟩ untuk y < 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas turunan lemah; medan yang dipakai selalu halus kecuali pada contoh batas ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian aturan curl. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan aturan curl pada titik sudut, sehingga hasilnya tidak bermakna.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Identitas Divergensi dari Curl dan Maknanya</h2></summary>

<p><strong>Batas bab:</strong> Tanpa bukti formal identitas pada koordinat lengkung; bukti dibatasi pada koordinat Kartesius.</p>

<p><strong>Catatan:</strong> Bab ini menunjukkan bahwa divergensi dari curl selalu nol di bawah syarat komponen berkelas C², lalu menafsirkannya sebagai konsistensi medan putar.</p>

  <details>
  <summary><h3>A. Pernyataan identitas div curl F = 0</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan identitas, lalu menyebutkan syarat kehalusan yang diperlukan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>div(curl F) = 0</li>
    <li>Syarat komponen berkelas C²</li>
    <li>Contoh F = ⟨x y, y z, z x⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Identitas menyatakan bahwa divergensi dari curl setiap medan halus selalu nol. Syaratnya komponen medan memiliki turunan parsial kedua yang kontinu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung curl-nya, lalu hitung divergensi hasil itu, kemudian periksa hasilnya nol, misalnya F = ⟨x y, y z, z x⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨x y, y z, z x⟩ memiliki curl ⟨−y, −z, −x⟩ yang berdivergensi nol. Latihan: periksa identitas itu pada F = ⟨z², x², y²⟩. Kunci: curl F = ⟨2y, 2z, 2x⟩ dan div(curl F) = 0 + 0 + 0 = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan dengan komponen yang hanya sekali terturunkan; syarat C² selalu diandaikan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai curl Bab 6 dan divergensi Bab 2. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap identitas berlaku untuk setiap medan tanpa memeriksa kehalusannya.</p>

  </details>

  <details>
  <summary><h3>B. Penurunan identitas melalui kesamaan turunan campuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan identitas, lalu menunjukkan pasangan suku yang saling menghapus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Enam suku turunan campuran</li>
    <li>Pasangan yang saling menghapus</li>
    <li>Contoh komponen umum P, Q, R</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Divergensi curl menghasilkan enam suku turunan campuran yang berpasangan dengan tanda berlawanan. Kesamaan turunan campuran membuat setiap pasangan saling menghapus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan curl-nya, lalu turunkan setiap komponennya, kemudian kelompokkan pasangan yang berlawanan, misalnya komponen umum P, Q, R.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: suku +R_yx (dari ∂(R_y)/∂x pada turunan komponen x curl) dan −R_xy (dari ∂(−R_x)/∂y pada turunan komponen y curl) saling menghapus karena turunan campurannya sama. Latihan: sebutkan pasangan yang menghapus suku P_yz. Kunci: suku −P_yz (dari ∂(−P_y)/∂z pada turunan komponen z curl) saling menghapus dengan +P_zy (dari ∂(P_z)/∂y pada turunan komponen y curl).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pembuktian dengan notasi indeks; penurunan memakai komponen eksplisit.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan turunan campuran Bab 1. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus pasangan suku tanpa memeriksa kesamaan turunan campurannya.</p>

  </details>

  <details>
  <summary><h3>C. Tafsir: medan putar tidak memiliki sumber</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan identitas, lalu menjelaskan mengapa medan hasil curl selalu tak termampatkan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Medan curl selalu tak termampatkan</li>
    <li>Tidak ada sumber pada medan hasil curl</li>
    <li>Contoh medan sirkular</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena divergensi curl nol, medan yang berasal dari curl tidak memiliki sumber maupun serapan. Medan semacam itu selalu bersifat tak termampatkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kenali medan sebagai hasil curl, lalu periksa divergensinya, kemudian simpulkan sifatnya, misalnya medan sirkular.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan sirkular ⟨−y, x, 0⟩ berdivergensi nol dan sekaligus merupakan curl medan lain. Latihan: periksa apakah medan ⟨x, y, 0⟩ dapat menjadi hasil curl. Kunci: tidak dapat, karena div ⟨x, y, 0⟩ = 2 ≠ 0 sedangkan setiap medan hasil curl wajib berdivergensi nol.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas keberadaan medan asal curl; keberadaannya hanya dipakai pada contoh.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan tafsir divergensi Bab 3. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap medan tak termampatkan pasti merupakan hasil curl.</p>

  </details>

  <details>
  <summary><h3>D. Pemeriksaan hasil hitung dengan identitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai identitas sebagai pemeriksa, lalu menemukan kekeliruan tanda pada hasil curl.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan hasil curl melalui divergensinya</li>
    <li>Kekeliruan tanda yang terdeteksi</li>
    <li>Contoh medan ruang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Identitas dipakai sebagai pemeriksa hasil: bila divergensi curl yang dihitung tidak nol, pasti ada kekeliruan tanda atau komponen. Pemeriksaan itu cepat dan tidak memerlukan perhitungan ulang penuh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung curl-nya, lalu hitung divergensinya, kemudian periksa hasilnya nol, misalnya medan ruang pada Subbab A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila hasil hitung curl suatu medan tertulis ⟨0, x y, x z⟩, divergensinya 0 + x + x = 2x ≠ 0 sehingga pasti ada kekeliruan tanda (seharusnya ⟨0, x y, −x z⟩ yang berdivergensi x − x = 0). Latihan: periksa hasil curl F = ⟨x z, y z, x y⟩. Kunci: curl F = ⟨x − y, x − y, 0⟩ dan div(curl F) = 1 + (−1) + 0 = 0 (lulus pemeriksaan).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan dengan perangkat lunak; pemeriksaan dilakukan manual.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab C Bab 6. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima hasil curl yang divergensinya tidak nol karena langkahnya tampak rapi.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: identitas pada medan dengan singularitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali medan bersingularitas, lalu menjelaskan mengapa identitas gagal di titik itu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik tempat komponen tidak halus</li>
    <li>Identitas yang berlaku di luar titik itu</li>
    <li>Contoh medan kebalikan kuadrat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada medan dengan titik singular, identitas hanya berlaku di luar titik itu. Di titik singular, komponennya tidak berkelas C² sehingga penurunan identitas tidak sah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama cari titik singularnya, lalu tentukan daerah berlakunya identitas, kemudian periksa di luar titik itu, misalnya medan kebalikan kuadrat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨x, y, z⟩/r³ memiliki singularitas di titik asal sehingga identitas hanya berlaku untuk r bukan nol. Latihan: periksa medan ⟨x, y, 0⟩/r² pada bidang. Kunci: pada bidang dengan r² = x² + y², medan ⟨x, y, 0⟩/r² bercurl ⟨0, 0, 0⟩ sehingga div(curl) = 0 untuk r ≠ 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas distribusi delta pada singularitas; kasus itu hanya dicatat sebagai batas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian identitas. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan identitas pada titik singular, sehingga kesimpulannya tidak sah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Laplasian dan Operasi Turunan Orde Dua pada Skalar</h2></summary>

<p><strong>Batas bab:</strong> Tanpa persamaan diferensial parsial dan tanpa penyelesaiannya; fungsi harmonik hanya dikenali dari nilai Laplasiannya.</p>

<p><strong>Catatan:</strong> Bab ini memperkenalkan Laplasian sebagai gabungan divergensi gradien beserta tampilannya.</p>

  <details>
  <summary><h3>A. Definisi Laplasian fungsi skalar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan Laplasian, lalu menghitungnya pada fungsi dua dan tiga peubah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>∇²f = f_xx + f_yy + f_zz</li>
    <li>Bentuk dua dimensi tanpa suku z</li>
    <li>Contoh f = x² + y²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laplasian fungsi skalar adalah jumlah turunan parsial kedua terhadap setiap peubah. Operator ini ditulis ∇² atau Δ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama turunkan dua kali terhadap x, lalu terhadap y, kemudian terhadap z bila ada, lalu jumlahkan, misalnya f = x² + y².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f = x² + y² memiliki Laplasian 2 + 2 = 4. Latihan: hitung Laplasian f = x³ + y³. Kunci: ∇²f = 6x + 6y.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas Laplasian pada koordinat lengkung; bentuknya dihitung pada koordinat Kartesius.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai turunan parsial Bab 1 dan divergensi Bab 2. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.3 (*Partial Derivatives*) & §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §4.3 (*Partial Derivatives*) & §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan turunan campuran ke dalam jumlah, padahal Laplasian hanya memuat turunan murni.</p>

  </details>

  <details>
  <summary><h3>B. Laplasian sebagai divergensi gradien</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan hubungan ∇²f = div(grad f), lalu memeriksanya pada satu fungsi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan operator div setelah grad</li>
    <li>Hasil berupa skalar</li>
    <li>Contoh f = x y</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laplasian dapat dipandang sebagai divergensi dari medan gradien fungsi itu. Karena itu hasilnya selalu skalar meskipun gradiennya vektor.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung gradiennya, lalu hitung divergensi medan itu, kemudian bandingkan dengan Laplasian langsung, misalnya f = x y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f = x y memiliki gradien ⟨y, x⟩ yang berdivergensi 0, sama dengan Laplasian langsungnya. Latihan: periksa hubungan itu pada f = x² y². Kunci: ∇f = ⟨2x y², 2x² y⟩ dan div(∇f) = 2y² + 2x², sama dengan f_xx + f_yy = 2y² + 2x².</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bukti umum hubungan itu; pemeriksaan dilakukan pada contoh.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan gradien Buku 17 Bab 2. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.3 (*Partial Derivatives*) & §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §4.3 (*Partial Derivatives*) & §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung curl gradien sebagai pengganti divergensi gradien, sehingga hasilnya nol.</p>

  </details>

  <details>
  <summary><h3>C. Fungsi harmonik dan pengenalannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali fungsi harmonik, lalu menyebutkan contohnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Laplasian nol di seluruh daerah</li>
    <li>Contoh f = x² − y²</li>
    <li>Pemeriksaan pada satu titik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi harmonik memiliki Laplasian nol di seluruh daerah asalnya. Fungsi seperti itu muncul pada persamaan panas dan aliran potensial.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung Laplasiannya, lalu periksa hasilnya nol, kemudian namai fungsinya, misalnya f = x² − y².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f = x² − y² memiliki Laplasian 2 − 2 = 0 sehingga harmonik. Latihan: periksa apakah f = x³ − 3x y² harmonik. Kunci: f_xx = 6x dan f_yy = −6x sehingga ∇²f = 6x − 6x = 0 (harmonik).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sifat nilai rata-rata fungsi harmonik; sifat itu hanya disebut sebagai catatan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan fungsi dua peubah Buku 15 Bab 1. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.3 (*Partial Derivatives*) & §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §4.3 (*Partial Derivatives*) & §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap fungsi harmonik selalu fungsi konstan, padahal banyak fungsi tak tetap yang harmonik.</p>

  </details>

  <details>
  <summary><h3>D. Turunan orde dua lain: curl gradien dan div curl</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan tiga hasil turunan orde dua, lalu menempatkan masing-masing pada jenisnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>curl grad f = 0</li>
    <li>div curl F = 0</li>
    <li>Contoh f = x y z</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tiga gabungan operator orde dua menghasilkan jenis berbeda: curl gradien memberi vektor nol, divergensi curl memberi skalar nol, sedangkan Laplasian memberi skalar umum.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan gabungan operatornya, lalu hitung hasilnya, kemudian periksa jenis dan nilainya, misalnya f = x y z.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: curl grad f untuk f = x y z adalah vektor nol, sedangkan Laplasian fungsi itu bernilai 0 juga karena turunan kedua murninya f_xx = f_yy = f_zz = 0. Latihan: hitung Laplasian f = x² + y² + z². Kunci: ∇²f = 2 + 2 + 2 = 6.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas operator orde tiga; pembahasan dibatasi pada orde dua.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan identitas Bab 10. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.3 (*Partial Derivatives*) & §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §4.3 (*Partial Derivatives*) & §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar hasil ketiga gabungan operator, sehingga kesimpulannya salah.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: Laplasian yang lenyap pada satu garis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan tempat Laplasian lenyap, lalu membedakannya dari fungsi harmonik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Laplasian nol hanya di sebagian daerah</li>
    <li>Perbedaan dengan harmonik menyeluruh</li>
    <li>Contoh f = x³</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian fungsi memiliki Laplasian yang lenyap hanya pada satu garis atau titik. Keadaan itu berbeda dari fungsi harmonik yang Laplasiannya lenyap di seluruh daerah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung Laplasiannya, lalu cari tempat nilainya nol, kemudian bandingkan dengan daerah asalnya, misalnya f = x³.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f = x³ memiliki Laplasian 6x yang lenyap pada garis x = 0 saja sehingga tidak harmonik. Latihan: periksa f = x² y. Kunci: ∇²f = 2y + 0 = 2y, yang hanya nol pada garis y = 0 sehingga tidak harmonik.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas klasifikasi titik nol Laplasian; contoh memakai garis lurus.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian Laplasian. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.3 (*Partial Derivatives*) & §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §4.3 (*Partial Derivatives*) & §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan fungsi harmonik dari satu titik tempat Laplasiannya nol.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Divergensi dan Curl pada Koordinat Kutub (Pendahuluan)</h2></summary>

<p><strong>Batas bab:</strong> Tanpa penurunan penuh bentuk kutub dan tanpa bentuk silinder serta bola; keduanya diserahkan ke cabang lanjutan.</p>

<p><strong>Catatan:</strong> Bab ini menyajikan bentuk ringkas divergensi dan curl pada koordinat kutub sebagai pengantar.</p>

  <details>
  <summary><h3>A. Komponen medan pada arah radial dan sudut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan medan dalam komponen radial dan sudut, lalu menghubungkannya dengan komponen kartesius.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen F_r dan F_θ</li>
    <li>Hubungan dengan komponen kartesius</li>
    <li>Contoh medan radial</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada koordinat kutub, medan ditulis dengan komponen radial F_r dan komponen sudut F_θ. Vektor satuannya berubah arah menurut sudut, berbeda dari vektor basis kartesius.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan arah radialnya, lalu proyeksikan medan pada arah itu, kemudian proyeksikan pada arah sudut, misalnya medan radial.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan radial ⟨x, y⟩ memiliki F_r = r dan F_θ = 0. Latihan: tentukan komponen kutub medan ⟨−y, x⟩. Kunci: medan sirkular ⟨−y, x⟩ memiliki F_r = 0 dan F_θ = r.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan dengan komponen kutub yang bergantung sudut secara rumit; contoh dibatasi bentuk sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai medan radial Buku 22 Bab 13 dan koordinat kutub Buku 20 Bab 1. Sumber: David J. Griffiths, *Introduction to Electrodynamics* 4e, Pearson (2013), §1.4.2 (*Cylindrical Coordinates*). Pembanding: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §10.3 (*Polar Coordinates*) & §16.5 (*Curl and Divergence*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap vektor satuan kutub tetap arahnya, sehingga komponennya tidak berubah terhadap sudut.</p>

  </details>

  <details>
  <summary><h3>B. Bentuk divergensi pada koordinat kutub</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai bentuk divergensi kutub, lalu memeriksanya pada medan radial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>div F = (1/r) ∂(r F_r)/∂r + (1/r) ∂F_θ/∂θ</li>
    <li>Pemeriksaan pada medan radial</li>
    <li>Contoh F_r = r</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk kutub divergensi memuat faktor 1/r dan turunan hasil kali r F_r. Bentuk itu memberi hasil sama dengan bentuk kartesius bila diterapkan pada medan yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan komponen kutubnya, lalu terapkan rumusnya, kemudian bandingkan dengan hasil kartesius, misalnya F_r = r.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan F_r = r, F_θ = 0 berdivergensi (1/r)(r²)_r = 2, sama dengan bentuk kartesiusnya. Latihan: hitung divergensi medan F_r = r². Kunci: div F = (1/r) ∂(r · r²)/∂r = (1/r)(3r²) = 3r.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menurunkan rumus itu dari aturan rantai; rumus dipakai langsung sebagai bentuk jadi.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan divergensi Bab 2. Sumber: David J. Griffiths, *Introduction to Electrodynamics* 4e, Pearson (2013), §1.4.2 (*Cylindrical Coordinates*). Pembanding: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §10.3 (*Polar Coordinates*) & §16.5 (*Curl and Divergence*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan faktor 1/r, sehingga hasilnya bersatuan salah.</p>

  </details>

  <details>
  <summary><h3>C. Bentuk curl pada koordinat kutub</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung komponen vertikal curl pada koordinat kutub, lalu mengujinya pada medan putar maupun medan yang bergantung sudut.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen sumbu z curl: (1/r) ∂(r F_θ)/∂r − (1/r) ∂F_r/∂θ</li>
    <li>Pengaruh laju sudut F_θ terhadap jari-jari r</li>
    <li>Contoh F_θ = r serta F_r = sin θ</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam sistem kutub dua dimensi, putaran lokal diukur oleh komponen tegak lurus bidang dari curl, yaitu selisih antara laju radial hasil kali r F_θ dan laju sudut komponen radial F_r, masing-masing dibagi r.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pertama kalikan komponen sudut F_θ dengan r lalu turunkan terhadap r; langkah kedua turunkan komponen radial F_r terhadap θ; langkah ketiga kurangkan hasil kedua dari hasil pertama dan bagi seluruhnya dengan r.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan rotasi tegar F_r = 0, F_θ = r memberi (1/r) ∂(r²)/∂r − 0 = 2 searah sumbu z, cocok dengan curl ⟨−y, x, 0⟩. Latihan: hitung komponen z curl untuk F_r = sin θ, F_θ = 0. Kunci: ∂(r·0)/∂r = 0 dan ∂(sin θ)/∂θ = cos θ, sehingga curl_z = −(cos θ)/r untuk r &gt; 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menurunkan rumus melalui basis satuan e_r dan e_θ maupun membahas koordinat bola tiga dimensi; rumus bidang dipakai langsung.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai penguraian kutub Subbab A dan definisi curl Bab 6 sebagai pasangan dari divergensi kutub Subbab B. Sumber: David J. Griffiths, *Introduction to Electrodynamics* 4e, Pearson (2013), §1.4.2 (*Cylindrical Coordinates*). Pembanding: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §10.3 (*Polar Coordinates*) & §16.5 (*Curl and Divergence*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar urutan pengurangan antara suku F_θ dan F_r atau lupa mengalikan F_θ dengan r sebelum menurunkan terhadap r.</p>

  </details>

  <details>
  <summary><h3>D. Pemeriksaan silang bentuk kutub dan kartesius</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa kedua bentuk, lalu memilih bentuk yang lebih ringkas untuk satu medan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil yang sama pada kedua bentuk</li>
    <li>Pemilihan bentuk berdasarkan simetri</li>
    <li>Contoh medan simetri radial</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kedua bentuk harus memberi hasil sama pada medan yang sama. Pemilihan bentuk ditentukan simetri medannya: medan radial lebih ringkas dihitung dalam bentuk kutub.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung dengan bentuk kutub, lalu hitung dengan bentuk kartesius, kemudian bandingkan hasilnya, misalnya medan simetri radial.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan F_r = r² memberi divergensi 3r dalam bentuk kutub dan 3√(x² + y²) dalam bentuk kartesius. Latihan: bandingkan curl kutub dan kartesius untuk medan F_r = 0, F_θ = r² (dalam kartesius ⟨−y r, x r⟩). Kunci: dalam kutub curl_z = (1/r) ∂(r · r²)/∂r = 3r, sama dengan hasil kartesius Q_x − P_y = (r + x²/r) − (−r − y²/r) = 3r = 3√(x² + y²).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan yang tidak bersimetri radial; bentuk kutubnya menjadi lebih rumit.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan C serta Subbab A. Sumber: David J. Griffiths, *Introduction to Electrodynamics* 4e, Pearson (2013), §1.4.2 (*Cylindrical Coordinates*). Pembanding: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §10.3 (*Polar Coordinates*) & §16.5 (*Curl and Divergence*).</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan kedua hasil tanpa mengubah satuan peubahnya, sehingga terlihat berbeda.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: perilaku bentuk kutub di titik asal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan perilaku bentuk kutub di titik asal, lalu mengecualikan titik itu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktor 1/r yang meledak di titik asal</li>
    <li>Daerah berlaku rumus</li>
    <li>Contoh medan F_r = r</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk kutub memuat faktor 1/r sehingga tidak berlaku tepat di titik asal. Titik itu harus dikecualikan meskipun hasil kartesiusnya terdefinisi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa faktor 1/r, lalu tentukan daerah berlakunya, kemudian bandingkan dengan bentuk kartesiusnya, misalnya medan F_r = r.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rumus kutub medan F_r = r hanya berlaku untuk r > 0, sedangkan bentuk kartesiusnya berlaku di mana-mana. Latihan: periksa medan F_r = 1/r di dekat titik asal. Kunci: F_r = 1/r memiliki singularitas di r = 0 dan divergensinya (1/r) ∂(r · 1/r)/∂r = 0 hanya berlaku untuk r > 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas nilai limit di titik asal; titik itu dikecualikan tanpa dihitung.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B sampai D dan menutup rangkaian bentuk kutub. Sumber: David J. Griffiths, *Introduction to Electrodynamics* 4e, Pearson (2013), §1.4.2 (*Cylindrical Coordinates*). Pembanding: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §10.3 (*Polar Coordinates*) & §16.5 (*Curl and Divergence*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus kutub di titik asal, sehingga hasilnya berupa pembagian dengan nol.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Aplikasi Divergensi: Pembacaan Kebocoran dan Penyebaran</h2></summary>

<p><strong>Batas bab:</strong> Tanpa perhitungan laju aliran total; laju total memerlukan integral permukaan pada Buku 27.</p>

<p><strong>Catatan:</strong> Bab ini memakai divergensi untuk membaca kebocoran, sumber, dan penyebaran pada medan nyata.</p>

  <details>
  <summary><h3>A. Membaca kebocoran pada medan aliran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjuk titik kebocoran, lalu menjelaskan tandanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik dengan divergensi besar</li>
    <li>Tanda positif sebagai kebocoran keluar</li>
    <li>Contoh aliran pada pipa bocor</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik kebocoran pada medan aliran ditandai divergensi positif yang besar. Sebaliknya, titik penyerapan ditandai divergensi negatif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung divergensi medannya, lalu cari titik dengan nilai terbesar, kemudian tafsirkan tandanya, misalnya aliran pada pipa bocor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan F = ⟨2x, 0⟩ berdivergensi 2 sehingga setiap titik dianggap bocor merata. Latihan: hitung divergensi F = ⟨3x, y⟩. Kunci: div F = 3 + 1 = 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas laju kebocoran per satuan waktu; yang dibaca hanya kerapatan sumbernya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai divergensi Bab 2 dan tafsir sumber Bab 3. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menafsirkan divergensi negatif sebagai kebocoran keluar, padahal arahnya masuk.</p>

  </details>

  <details>
  <summary><h3>B. Penyebaran pada medan radial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengukur penyebaran radial, lalu membandingkan dua medan berbeda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Divergensi radial tetap 2 atau 3</li>
    <li>Penambahan pangkat mengubah penyebaran</li>
    <li>Contoh F = ⟨2x, 2y⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan radial berpangkat satu menyebar merata dengan divergensi tetap. Menambah pangkat membuat penyebarannya bergantung jarak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung divergensinya, lalu periksa ketergantungannya pada jarak, kemudian bandingkan dua medan, misalnya F = ⟨2x, 2y⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨2x, 2y⟩ berdivergensi 4 sehingga menyebar dua kali lebih kuat daripada medan ⟨x, y⟩. Latihan: hitung divergensi F = ⟨4x, 4y, 4z⟩. Kunci: div F = 4 + 4 + 4 = 12.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penyebaran pada medan yang tidak bersimetri radial; bentuk itu diuji pada latihan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab B Bab 4. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap penyebaran bergantung jarak pada medan radial berpangkat satu, padahal nilainya tetap.</p>

  </details>

  <details>
  <summary><h3>C. Kebocoran pada medan dengan divergensi bergantung posisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan wilayah kebocoran, lalu menggambarkannya sebagai peta sumber.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Wilayah dengan divergensi positif</li>
    <li>Peta sumber dan serapan</li>
    <li>Contoh F = ⟨x², −y, 0⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan dengan divergensi bergantung posisi memiliki wilayah sumber dan wilayah serapan yang terpisah. Peta sumbernya digambar dengan menandai tanda divergensi pada setiap wilayah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung rumus divergensinya, lalu tentukan tanda pada tiap wilayah, kemudian gambar peta sumbernya, misalnya F = ⟨x², −y, 0⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨x², −y, 0⟩ berdivergensi 2x − 1 sehingga wilayah sumber berada pada x > 1/2 dan serapan pada x < 1/2. Latihan: gambar peta sumber F = ⟨x², 0, 0⟩. Kunci: div F = 2x, sehingga sumber pada x > 0, serapan pada x < 0, dan netral pada bidang x = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas peta sumber berskala; peta hanya menunjukkan tanda, bukan besar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab E Bab 3. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menandai seluruh medan sebagai sumber karena diuji pada satu kuadran saja.</p>

  </details>

  <details>
  <summary><h3>D. Pemeriksaan model aliran dengan divergensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa model aliran, lalu menolak model yang bertentangan dengan data kebocoran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model tak termampatkan pada aliran tertutup</li>
    <li>Ketidaksesuaian dengan data</li>
    <li>Contoh model F = ⟨−y, x, 0⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model aliran tertutup seharusnya berdivergensi nol. Bila model memberi divergensi bukan nol, model itu bertentangan dengan data dan perlu diganti.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung divergensi modelnya, lalu bandingkan dengan sifat aliran yang diamati, kemudian putuskan kesesuaiannya, misalnya F = ⟨−y, x, 0⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨−y, x, 0⟩ berdivergensi nol sehingga sesuai untuk aliran tertutup. Latihan: periksa model F = ⟨−y + 2, x − 1, 0⟩. Kunci: div F = 0 + 0 + 0 = 0, sehingga cocok untuk model aliran tak termampatkan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pencocokan model dengan data lapangan; contoh memakai data yang sudah disederhanakan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab E Bab 2. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima model berdivergensi bukan nol untuk aliran yang seharusnya tertutup.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: divergensi nol yang menyembunyikan kebocoran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan kebocoran yang tidak terlihat, lalu memakai pengamatan pada skala lebih kecil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumber dan serapan yang seimbang</li>
    <li>Divergensi nol secara menyeluruh</li>
    <li>Contoh F = ⟨x, −y, 0⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian medan memiliki sumber dan serapan yang seimbang sehingga divergensinya nol meskipun ada kebocoran lokal. Kebocoran itu hanya terlihat pada skala kecil atau melalui pengamatan langsung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung divergensinya, lalu periksa kesetimbangan lokalnya, kemudian gunakan pengamatan skala kecil, misalnya F = ⟨x, −y, 0⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨x, −y, 0⟩ berdivergensi nol karena sumber pada arah x diimbangi serapan pada arah y. Latihan: periksa F = ⟨2x, −2y, 0⟩. Kunci: div F = 2 + (−2) + 0 = 0 (sumber arah x meniadakan serapan arah y).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan dengan kebocoran berskala sangat kecil; contoh memakai skala medan itu sendiri.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian aplikasi divergensi. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan tidak ada kebocoran hanya karena divergensi totalnya nol.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Aplikasi Curl: Pembacaan Vortisitas dan Putaran</h2></summary>

<p><strong>Batas bab:</strong> Tanpa perhitungan sirkulasi total; sirkulasi memerlukan integral garis pada Buku 24.</p>

<p><strong>Catatan:</strong> Bab ini memakai curl untuk membaca pusaran dan vortisitas pada medan fluida sederhana.</p>

  <details>
  <summary><h3>A. Vortisitas sebagai besar curl</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung vortisitas, lalu membandingkannya pada dua titik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Vortisitas sebagai curl medan kecepatan</li>
    <li>Perbandingan pada dua titik</li>
    <li>Contoh F = ⟨−y, x, 0⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Vortisitas adalah vektor curl medan kecepatan ω⃗ = ∇ × F, sedangkan besar (magnitudo) vortisitas adalah |∇ × F| yang menyatakan laju putaran lokal partikel fluida di sekitar titiknya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung curl medan kecepatannya, lalu hitung panjangnya, kemudian bandingkan pada dua titik, misalnya F = ⟨−y, x, 0⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨−y, x, 0⟩ memiliki vektor vortisitas ⟨0, 0, 2⟩ dengan besar (magnitudo) vortisitas tetap 2 di setiap titik. Latihan: hitung besar vortisitas F = ⟨−2y, 2x, 0⟩. Kunci: curl F = ⟨0, 0, 4⟩ sehingga besar vortisitasnya tetap 4 di setiap titik.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan kecepatan tiga dimensi yang rumit; contoh memakai medan bidang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai curl Bab 6 dan tafsir putaran Bab 7. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap vortisitas sama dengan besar kecepatan, padahal satuannya berbeda.</p>

  </details>

  <details>
  <summary><h3>B. Pusaran dengan vortisitas menurun</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung vortisitas yang menurun, lalu menjelaskan pola pusarannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Vortisitas yang bergantung jarak</li>
    <li>Pusaran kuat di pusat</li>
    <li>Contoh F = ⟨−y, x, 0⟩/r</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian pusaran memiliki vortisitas yang menurun menjauhi pusat sehingga putarannya paling kuat di dekat pusat. Pola itu berbeda dari pusaran berputar tegar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung curl-nya, lalu periksa ketergantungannya pada jarak, kemudian jelaskan pola pusarannya, misalnya F = ⟨−y, x, 0⟩/r.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan r = √(x² + y²) &gt; 0, medan F = ⟨−y, x, 0⟩/r memiliki komponen sudut F_θ = 1 sehingga curl_z = (1/r) ∂(r·1)/∂r = 1/r yang menurun menjauhi sumbu z. Latihan: bandingkan dengan vortisitas medan F = ⟨−y, x, 0⟩/r² untuk r &gt; 0. Kunci: untuk F = ⟨−y, x, 0⟩/r², F_θ = 1/r sehingga curl_z = (1/r) ∂(r · 1/r)/∂r = 0 di seluruh titik di luar sumbu z.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perilaku vortisitas tepat di pusat; titik itu dikecualikan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab C Bab 8. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan pusaran kuat dari vortisitas nol karena panahnya tampak berputar.</p>

  </details>

  <details>
  <summary><h3>C. Aliran irrotasional dan penerapannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali aliran irrotasional, lalu menjelaskan ciri gerak partikelnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Vortisitas nol di seluruh aliran</li>
    <li>Partikel yang tidak berputar pada dirinya</li>
    <li>Contoh aliran radial</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada aliran irrotasional, partikel fluida bergerak tanpa berputar pada dirinya sendiri meskipun lintasannya melengkung. Ciri itu dipakai membedakan aliran potensial dari aliran berpusar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung curl medannya, lalu periksa hasilnya nol, kemudian jelaskan gerak partikelnya, misalnya aliran radial.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: aliran F = ⟨3x², 3y², 0⟩ memiliki curl ⟨0, 0, 0⟩ sehingga partikelnya tidak berputar pada dirinya. Latihan: periksa aliran hiperbolik F = ⟨y, x, 0⟩. Kunci: curl ⟨y, x, 0⟩ = ⟨0, 0, 1 − 1⟩ = ⟨0, 0, 0⟩, sehingga aliran irrotasional.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas potensial kecepatan; pembahasannya ada pada cabang Mekanika Fluida.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan medan irrotasional Bab 7. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap lintasan melengkung selalu berarti aliran berotasi.</p>

  </details>

  <details>
  <summary><h3>D. Pemeriksaan model pusaran dengan curl</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa model pusaran, lalu menolak model yang tidak sesuai data vortisitas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Data vortisitas sebagai pembanding</li>
    <li>Model yang cocok pada dua titik</li>
    <li>Contoh dua model pusaran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model pusaran diperiksa dengan membandingkan vortisitas hitung dan vortisitas terukur pada dua titik. Model yang tidak cocok pada kedua titik ditolak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung vortisitas modelnya, lalu bandingkan dengan data, kemudian putuskan kesesuaiannya, misalnya dua model pusaran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: model berputar tegar cocok bila besar vortisitas terukur tetap, sedangkan model kebalikan jarak cocok bila besar vortisitasnya menurun. Latihan: pilih model untuk data besar vortisitas 2 pada r = 1 dan 0,5 pada r = 2. Kunci: model kebalikan kuadrat jarak (besar vortisitas 2/r², karena pada r = 1 bernilai 2/1² = 2 dan pada r = 2 bernilai 2/2² = 0,5), bukan model putaran tegar yang besar vortisitasnya tetap.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pencocokan dengan lebih dari dua titik data; contoh dibatasi dua titik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan B serta Subbab A Bab 8. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih model hanya dari satu titik data, sehingga model lain yang juga cocok terabaikan.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: putaran yang tidak terdeteksi curl titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan keterbatasan pembacaan curl, lalu memakai pengamatan pada wilayah lebih luas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Curl nol pada pusaran yang berputar</li>
    <li>Pengamatan pada lintasan tertutup</li>
    <li>Contoh pusaran kebalikan jarak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian pusaran berputar mengelilingi pusatnya tetapi curl-nya nol di setiap titik di luar pusat. Keadaan itu hanya terdeteksi melalui pengamatan pada lintasan tertutup, bukan pada satu titik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung curl-nya, lalu periksa nilainya di luar pusat, kemudian gunakan pengamatan lintasan tertutup, misalnya pusaran kebalikan jarak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan r² = x² + y², medan ⟨−y, x, 0⟩/r² bercurl nol di luar sumbu z namun mengelilingi pusat dengan sirkulasi 2π. Latihan: jelaskan mengapa pengamatan titik tidak menangkapnya. Kunci: karena curl bersifat lokal (turunan titik demi titik) yang bernilai nol di setiap titik r > 0, sedangkan sirkulasi mengukur putaran global mengelilingi lubang singularitas di titik asal.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menghitung sirkulasi; perhitungannya ada pada Buku 24 Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian aplikasi curl. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan tidak ada pusaran hanya karena curl di satu titik nol.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Kesalahan Umum Menghitung Divergensi dan Curl</h2></summary>

<p><strong>Batas bab:</strong> Tanpa daftar kesalahan pada teorema vektor; daftar itu muncul pada Buku 26 sampai Buku 28.</p>

<p><strong>Catatan:</strong> Bab ini menghimpun kesalahan seperti urutan turunan yang salah dan komponen hasil kali yang tertukar.</p>

  <details>
  <summary><h3>A. Menurunkan komponen terhadap peubah yang salah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali peubah turunan yang tertukar, lalu memperbaikinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>P diturunkan terhadap x, bukan y</li>
    <li>Gejala hasil yang tidak sesuai pola</li>
    <li>Contoh F = ⟨x y, y², z⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Divergensi menuntut komponen pertama diturunkan terhadap x, komponen kedua terhadap y, dan seterusnya. Kekeliruan pada pasangan ini membuat hasilnya tidak sesuai pola medan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tandai pasangan komponen dan peubahnya, lalu turunkan, kemudian periksa kesesuaiannya dengan pola medan, misalnya F = ⟨x y, y², z⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨x y, y², z⟩ berdivergensi y + 2y + 1 = 3y + 1, bukan x + 2y + 1. Latihan: perbaiki hasil yang memakai x sebagai turunan komponen pertama. Kunci: turunan P = x y terhadap x adalah y (bukan x), sehingga div F = y + 2y + 1 = 3y + 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kesalahan pada bentuk kutub; bentuk itu diperiksa pada Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai divergensi Bab 2 dan tabel turunan Bab 1. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan semua komponen terhadap x, sehingga divergensinya menjadi turunan total.</p>

  </details>

  <details>
  <summary><h3>B. Menukar urutan pengurangan pada curl</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali pengurangan yang terbalik, lalu memperbaiki tanda hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan R_y − Q_z pada komponen pertama</li>
    <li>Tanda yang terbalik seluruhnya</li>
    <li>Contoh F = ⟨x, y, 0⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Curl memakai urutan pengurangan yang tetap pada setiap komponen. Menukarnya membalik tanda seluruh hasil sehingga arah putarnya menjadi kebalikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan urutan pengurangannya, lalu hitung komponennya, kemudian periksa tanda hasilnya terhadap pola medan, misalnya F = ⟨x, y, 0⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨x, y, 0⟩ bercurl nol sehingga kekeliruan tanda tidak terlihat, tetapi F = ⟨0, x, 0⟩ bercurl ⟨0, 0, 1⟩ bukan ⟨0, 0, −1⟩. Latihan: perbaiki curl ⟨y, 0, 0⟩ yang dihitung sebagai ⟨0, 0, 1⟩. Kunci: Q_x − P_y = 0 − 1 = −1, sehingga curl yang benar adalah ⟨0, 0, −1⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kesalahan pada determinan yang disusun terbalik; bentuk itu hanya disebut sebagai penyebab.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai curl Bab 6 dan Subbab A Bab 8. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar urutan pengurangan pada satu komponen, sehingga tandanya tidak seragam.</p>

  </details>

  <details>
  <summary><h3>C. Menganggap divergensi dan curl sebagai hasil kali biasa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan operator dari hasil kali, lalu memperbaiki penulisan yang salah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nabla sebagai operator turunan</li>
    <li>Hasil kali titik dan silang setelah penurunan</li>
    <li>Contoh penulisan yang salah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Divergensi dan curl bukan hasil kali biasa antara vektor nabla dan medan. Operator nabla menurunkan komponen sebelum hasil kali dijalankan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama turunkan komponennya, lalu jalankan hasil kali titik atau silangnya, kemudian periksa jenis hasilnya, misalnya penulisan yang salah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menulis div F = ⟨1, 1, 1⟩·⟨x, y, z⟩ memberi x + y + z, padahal hasil benarnya 3. Latihan: perbaiki penulisan curl F = ∇ × ⟨x, y, z⟩ yang dihitung tanpa turunan. Kunci: dengan menurunkan komponen, curl ⟨x, y, z⟩ = ⟨0 − 0, 0 − 0, 0 − 0⟩ = ⟨0, 0, 0⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas aljabar operator secara formal; penekanannya pada urutan kerja.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan operator nabla Buku 22 Bab 12. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan komponen medan dengan nabla sebelum menurunkan, sehingga hasilnya berupa fungsi posisi.</p>

  </details>

  <details>
  <summary><h3>D. Lupa bahwa hasil curl berupa vektor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjaga jenis hasil, lalu memperbaiki penulisan hasil curl yang menjadi skalar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Curl menghasilkan tiga komponen</li>
    <li>Divergensi menghasilkan satu nilai</li>
    <li>Contoh F = ⟨2z, 0, 0⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Curl selalu menghasilkan vektor dengan tiga komponen, sedangkan divergensi menghasilkan satu nilai skalar. Kekeliruan jenis hasil membuat operasi berikutnya tidak dapat dijalankan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa operatornya, lalu tentukan jenis hasilnya, kemudian lengkapi komponen yang hilang, misalnya F = ⟨2z, 0, 0⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk F = ⟨2z, 0, 0⟩, hasil curl F adalah ⟨0, 2, 0⟩, bukan 2. Latihan: lengkapi penulisan curl medan ⟨0, 3z, 0⟩. Kunci: curl ⟨0, 3z, 0⟩ = ⟨−3, 0, 0⟩ (ditulis lengkap sebagai vektor tiga komponen).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas notasi curl pada ruang dua dimensi; bentuk bidang selalu ditulis dengan komponen z.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan B serta Subbab D Bab 6. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan hasil curl sebagai bilangan, sehingga operasi lanjutannya kehilangan arah.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: dua kesalahan yang saling menutupi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kesalahan berganda, lalu memeriksa dengan identitas sebagai pemeriksa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan tanda yang berpasangan</li>
    <li>Pemeriksaan dengan div curl = 0</li>
    <li>Contoh medan ruang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua kesalahan tanda pada komponen berbeda dapat menghasilkan divergensi yang tampak benar. Identitas div curl = 0 dipakai sebagai pemeriksa bebas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa tiap komponennya, lalu uji identitasnya, kemudian ulangi bagian yang meragukan, misalnya medan ruang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kesalahan tanda pada dua komponen curl dapat menutupi diri pada divergensinya, tetapi gagal pada pemeriksaan pola. Latihan: periksa dua kandidat hasil curl berikut dengan identitas div curl = 0: A = ⟨x − y, −y, y⟩ dan B = ⟨x − y, y, y⟩. Kunci: div A = 1 + (−1) + 0 = 0 (lolos uji perlu), sedangkan div B = 1 + 1 + 0 = 2 ≠ 0 sehingga B pasti keliru tanda.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan formal; pemeriksaan memakai identitas dan pola medan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian kesalahan umum. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan hasil benar karena satu pemeriksaan lolos, padahal komponen lain masih salah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Latihan Terpadu Divergensi</h2></summary>

<p><strong>Batas bab:</strong> Tanpa divergensi pada koordinat lengkung selain bentuk kutub pengantar.</p>

<p><strong>Catatan:</strong> Bab ini menggabungkan beragam bentuk medan dalam satu rangkaian latihan divergensi.</p>

  <details>
  <summary><h3>A. Latihan pada medan polinomial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung divergensi medan polinomial, lalu memeriksanya pada satu titik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen berpangkat bulat</li>
    <li>Pemeriksaan pada satu titik</li>
    <li>Contoh F = ⟨x² y, y² z, z² x⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan polinomial memberi divergensi yang juga polinomial sehingga mudah diperiksa pada satu titik. Pemeriksaan itu menangkap kekeliruan turunan dengan cepat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama turunkan tiap komponen terhadap peubahnya, lalu jumlahkan, kemudian evaluasi pada satu titik, misalnya F = ⟨x² y, y² z, z² x⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨x² y, y² z, z² x⟩ berdivergensi 2x y + 2y z + 2z x yang bernilai 6 di (1, 1, 1). Latihan: hitung nilainya di (2, 0, 1). Kunci: div F(2, 0, 1) = 2(2)(0) + 2(0)(1) + 2(1)(2) = 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan dengan komponen trigonometri; latihan memakai polinomial.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai divergensi Bab 2 dan turunan komponen Bab 1. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan turunan tanpa mengevaluasi titiknya, sehingga pemeriksaannya tidak berjalan.</p>

  </details>

  <details>
  <summary><h3>B. Latihan pada medan dengan pangkat negatif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung divergensi medan berpangkat negatif, lalu menentukan daerah asalnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen berbentuk 1/x</li>
    <li>Daerah asal yang berlubang</li>
    <li>Contoh F = ⟨1/x, 1/y, 0⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan berpangkat negatif memiliki divergensi yang juga berpangkat negatif. Daerah asalnya harus dikecualikan dari titik tempat penyebutnya nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan daerah asalnya, lalu turunkan komponennya, kemudian sederhanakan hasilnya, misalnya F = ⟨1/x, 1/y, 0⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨1/x, 1/y, 0⟩ berdivergensi −1/x² − 1/y² pada daerah x, y bukan nol. Latihan: hitung divergensi F = ⟨1/x², 0, 0⟩. Kunci: div F = −2/x³ untuk x ≠ 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas titik singular secara mendalam; titik itu hanya dikecualikan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan aturan pangkat Buku 04 Bab 4. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung divergensi pada titik singular, sehingga hasilnya tidak bermakna.</p>

  </details>

  <details>
  <summary><h3>C. Latihan pada medan khas dan pembandingan pola</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan pola medan, lalu menebak divergensinya sebelum menghitung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola campuran berdimensi berbeda</li>
    <li>Penebakan koefisien tak bulat</li>
    <li>Contoh medan campuran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan ini meminta penebakan divergensi berdasarkan pola sebelum menghitung. Tebakan yang tepat mempercepat pemeriksaan hasil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kenali polanya, lalu tebak divergensinya, kemudian hitung untuk memastikan, misalnya tiga medan berbeda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan campuran ⟨0,5x, −0,5y, z⟩ berdivergensi 0,5 − 0,5 + 1 = 1 dan medan ⟨−2y, 2x, 3z⟩ berdivergensi 0 + 0 + 3 = 3. Latihan: tebak divergensi medan ⟨−y, x + 2z, 4z⟩ sebelum menghitung. Kunci: suku silang −y dan x menyumbang 0 sedangkan komponen z menyumbang 4, sehingga tebakan div F = 0 + 0 + 4 = 4 (tepat).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pola gabungan; bentuk itu diperiksa pada Subbab E.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan D Bab 4. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai hasil pola radial pada medan yang komponennya tidak sebanding jarak.</p>

  </details>

  <details>
  <summary><h3>D. Latihan dengan aturan hasil kali</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai aturan hasil kali, lalu memeriksa hasilnya dengan perhitungan langsung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>div(fF) = f div F + ∇f · F</li>
    <li>Pemeriksaan dengan perhitungan langsung</li>
    <li>Contoh f = x², F = ⟨x, y, 0⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan hasil kali mempercepat perhitungan divergensi medan berskala. Pemeriksaan dengan perhitungan langsung memastikan aturan itu dipakai dengan benar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama terapkan aturannya, lalu hitung langsung sebagai pembanding, kemudian bandingkan hasilnya, misalnya f = x² dan F = ⟨x, y, 0⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk f = x² dan F = ⟨x, y, 0⟩ aturan memberi x²·2 + 2x·x = 4x², sama dengan hitungan langsung. Latihan: kerjakan aturan hasil kali untuk f = x y dan F = ⟨y, x, 0⟩. Kunci: div(fF) = (x y)(0) + ⟨y, x, 0⟩·⟨y, x, 0⟩ = x² + y², sama dengan hitungan langsung ∂(x y²)/∂x + ∂(x² y)/∂y = y² + x².</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas aturan untuk hasil kali dua medan; bentuk itu di luar latihan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B Bab 5 dan Subbab A. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan suku gradien, sehingga hasilnya hanya setengah dari nilai sebenarnya.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menentukan medan dari divergensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun medan dengan divergensi tertentu, lalu memeriksanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyusunan medan sederhana</li>
    <li>Pemeriksaan dengan divergensi</li>
    <li>Contoh divergensi tetap 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan ini meminta penyusunan medan yang divergensinya diketahui. Medan hasil susunan diperiksa dengan menghitung divergensinya kembali.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih bentuk komponennya, lalu sesuaikan agar divergensinya sesuai, kemudian periksa hasilnya, misalnya divergensi tetap 3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨x, y, z⟩ memiliki divergensi 3 sehingga cocok untuk permintaan itu. Latihan: susun medan berdivergensi tetap 5. Kunci: contoh paling sederhana adalah F = ⟨5x, 0, 0⟩ (atau ⟨2x, 2y, z⟩) yang berdivergensi tetap 5.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas ketunggalan medan; banyak medan dapat memiliki divergensi yang sama.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian latihan divergensi. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap medan dengan divergensi tertentu hanya ada satu, sehingga jawaban lain ditolak.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Latihan Terpadu Curl</h2></summary>

<p><strong>Batas bab:</strong> Tanpa penerapan teorema Stokes pada latihan ini; teoremanya ada pada Buku 27.</p>

<p><strong>Catatan:</strong> Bab ini melatih perhitungan curl pada medan dua dan tiga dimensi dengan berbagai notasi.</p>

  <details>
  <summary><h3>A. Latihan pada medan bidang dengan notasi kurung siku</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung curl medan bidang, lalu menafsirkan arah putarnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk ⟨P, Q, 0⟩</li>
    <li>Hasil berarah sumbu z</li>
    <li>Contoh F = ⟨x² y, x y², 0⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan bidang dengan notasi kurung siku dihitung curl-nya melalui selisih Q_x − P_y. Arah hasilnya selalu sepanjang sumbu z.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama turunkan Q terhadap x, lalu P terhadap y, kemudian kurangkan dan tafsirkan tandanya, misalnya F = ⟨x² y, x y², 0⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨x² y, x y², 0⟩ memiliki curl ⟨0, 0, y² − x²⟩. Latihan: hitung curl ⟨x y, x², 0⟩. Kunci: curl F = ⟨0, 0, 2x − x⟩ = ⟨0, 0, x⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan bidang pada bidang miring; bidang yang dipakai selalu bidang xy.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B Bab 6 dan Subbab A Bab 8. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan komponen z pada hasil, padahal curl medan bidang tetap bervektor tiga komponen.</p>

  </details>

  <details>
  <summary><h3>B. Latihan pada medan dengan notasi basis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung curl dari notasi basis, lalu menuliskan hasilnya dalam bentuk yang sama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk P i + Q j + R k</li>
    <li>Konversi bolak-balik notasi</li>
    <li>Contoh F = y i + z j + x k</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi basis memuat koefisien i, j, k yang setara dengan komponen pertama, kedua, dan ketiga. Hasil curl dituliskan kembali dalam bentuk basis agar sesuai soal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama baca koefisien tiap basis, lalu hitung curl-nya, kemudian tuliskan hasilnya dalam basis, misalnya F = y i + z j + x k.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = y i + z j + x k memiliki curl −i − j − k. Latihan: hitung curl x i + x y j + z k. Kunci: curl(x i + x y j + z k) = (0 − 0) i + (0 − 0) j + (y − 0) k = y k.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas notasi lain seperti vektor kolom; notasi yang dipakai kurung siku dan basis.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan penulisan basis Buku 22 Bab 1. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar koefisien j dan k saat menuliskan hasil, sehingga komponennya bergeser.</p>

  </details>

  <details>
  <summary><h3>C. Latihan pada medan ruang dengan tiga komponen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung curl medan ruang, lalu memeriksanya dengan identitas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga komponen hasil</li>
    <li>Pemeriksaan dengan div curl = 0</li>
    <li>Contoh F = ⟨y z², x z², x y²⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Curl medan ruang diperiksa dengan identitas div curl = 0. Pemeriksaan itu memastikan tidak ada kekeliruan tanda pada komponen hasil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung curl-nya, lalu hitung divergensi hasil itu, kemudian periksa hasilnya nol, misalnya F = ⟨y z², x z², x y²⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨y z², x z², x y²⟩ memiliki curl ⟨2x(y − z), y(2z − y), 0⟩ yang berdivergensi 2(y − z) + (2z − 2y) + 0 = 0. Latihan: periksa curl F = ⟨x², y², z²⟩. Kunci: curl ⟨x², y², z²⟩ = ⟨0, 0, 0⟩ dan div(curl F) = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan dengan singularitas; medan pada latihan selalu halus.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C Bab 6 dan identitas Bab 10. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima hasil yang gagal identitas karena komponennya tampak sesuai pola.</p>

  </details>

  <details>
  <summary><h3>D. Latihan menentukan medan irrotasional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji kandidat medan, lalu memilih yang irrotasional.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji curl nol pada beberapa kandidat</li>
    <li>Pemilihan berdasarkan hasil uji</li>
    <li>Contoh tiga kandidat medan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan ini meminta pemilihan medan irrotasional di antara beberapa kandidat. Uji curl dijalankan pada setiap kandidat lalu hasilnya dibandingkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung curl tiap kandidat, lalu bandingkan hasilnya dengan nol, kemudian pilih yang irrotasional, misalnya tiga kandidat medan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di antara ⟨x, y, 0⟩, ⟨−y, x, 0⟩, dan ⟨x, −y, 0⟩ hanya kandidat kedua yang bercurl bukan nol sedangkan dua kandidat lain bercurl nol. Latihan: uji kandidat ⟨2x y, x², 0⟩. Kunci: Q_x − P_y = 2x − 2x = 0 sehingga curl ⟨2x y, x², 0⟩ = ⟨0, 0, 0⟩ (irrotasional).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas uji konservatif pada daerah berlubang; uji di sini hanya curl.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab D Bab 6. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih medan irrotasional dari bentuk komponennya tanpa menghitung curl.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menyusun medan dengan curl tertentu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun medan dengan curl yang diminta, lalu memeriksanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyusunan komponen sederhana</li>
    <li>Pemeriksaan dengan perhitungan curl</li>
    <li>Contoh curl tetap ⟨0, 2, 0⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan ini meminta penyusunan medan yang curl-nya diketahui. Medan hasil susunan diperiksa dengan menghitung curl-nya kembali.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih bentuk komponennya, lalu sesuaikan selisih turunannya, kemudian periksa hasilnya, misalnya curl tetap ⟨0, 2, 0⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨z, 0, −x⟩ memiliki curl ⟨0, 1 − (−1), 0⟩ = ⟨0, 2, 0⟩ sehingga cocok untuk permintaan itu. Latihan: susun medan bercurl tetap ⟨0, 0, −4⟩. Kunci: contoh sederhana adalah F = ⟨2y, −2x, 0⟩ (atau ⟨0, −4x, 0⟩) yang bercurl ⟨0, 0, −4⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas ketunggalan medan; banyak medan memiliki curl yang sama.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian latihan curl. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap jawaban hanya satu, sehingga medan lain yang juga sah ditolak.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Tinjauan dan Persiapan Teorema Vektor</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pernyataan dan pembuktian teorema; ketiganya dibahas pada Buku 26 sampai Buku 28.</p>

<p><strong>Catatan:</strong> Bab ini merangkum divergensi dan curl sebagai bekal teorema Green, Stokes, dan Gauss berikutnya.</p>

  <details>
  <summary><h3>A. Rangkuman dua operator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan divergensi dan curl, lalu menyebutkan jenis hasil serta tafsirnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Divergensi skalar dan curl vektor</li>
    <li>Tafsir sumber dan putaran</li>
    <li>Contoh satu medan dengan keduanya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Divergensi dan curl bekerja pada medan vektor tetapi menghasilkan jenis berbeda. Divergensi membaca sumber, sedangkan curl membaca putaran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung divergensinya, lalu curl-nya, kemudian bandingkan tafsir keduanya, misalnya satu medan dengan keduanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨3x − y, x + 3y, 0⟩ berdivergensi 6 dan bercurl ⟨0, 0, 2⟩. Latihan: hitung keduanya untuk F = ⟨2x, −2y, 0⟩. Kunci: div F = 2 + (−2) + 0 = 0 dan curl F = ⟨0, 0, 0⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan dengan komponen tiga dimensi rumit; contoh memakai medan bidang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 2 dan Bab 6 serta menjadi dasar Subbab B. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.4–§16.5 & §16.8–§16.9 (*Green's Theorem*, *Curl and Divergence*, *Stokes' Theorem*, *The Divergence Theorem*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.4–§6.5 & §6.7–§6.8 (*Green's Theorem*, *Divergence and Curl*, *Stokes' Theorem*, *The Divergence Theorem*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar tafsir kedua operator, sehingga sumber dan putaran tertukar.</p>

  </details>

  <details>
  <summary><h3>B. Medan yang memenuhi kedua syarat nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan medan dengan divergensi dan curl nol, lalu menjelaskan artinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Medan seragam sebagai contoh paling sederhana</li>
    <li>Medan tak nol dengan kedua operator nol</li>
    <li>Contoh F = ⟨x² − y², −2x y, 0⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan dengan divergensi dan curl nol sekaligus bersifat tak termampatkan dan irrotasional. Medan seragam memenuhi kedua syarat itu, tetapi ada pula medan tak seragam yang memenuhinya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung divergensinya, lalu curl-nya, kemudian periksa keduanya nol, misalnya F = ⟨x² − y², −2x y, 0⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨x² − y², −2x y, 0⟩ berdivergensi 2x − 2x = 0 dan bercurl ⟨0, 0, −2y − (−2y)⟩ = ⟨0, 0, 0⟩. Latihan: periksa F = ⟨3, −1, 2⟩. Kunci: F = ⟨3, −1, 2⟩ seragam sehingga div F = 0 dan curl F = ⟨0, 0, 0⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan harmonik vektor secara umum; contoh dibatasi medan sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab E Bab 2. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.4–§16.5 & §16.8–§16.9 (*Green's Theorem*, *Curl and Divergence*, *Stokes' Theorem*, *The Divergence Theorem*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.4–§6.5 & §6.7–§6.8 (*Green's Theorem*, *Divergence and Curl*, *Stokes' Theorem*, *The Divergence Theorem*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan medan seragam satu-satunya yang memenuhi kedua syarat, padahal ada medan lain.</p>

  </details>

  <details>
  <summary><h3>C. Peta teorema yang akan datang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai peta teorema, lalu menempatkan setiap teorema pada besaran yang dihubungkannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Green menghubungkan garis dan luas</li>
    <li>Stokes menghubungkan garis dan permukaan</li>
    <li>Gauss menghubungkan permukaan dan volume</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta teorema menunjukkan pasangan besaran yang dihubungkan setiap teorema. Peta itu disusun dari jenis integral yang muncul di kedua sisinya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kenali jenis integral pada kedua sisinya, lalu cocokkan dengan teoremanya, kemudian tempatkan pada buku yang sesuai, misalnya tiga teorema tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: teorema Green menghubungkan integral garis tertutup dengan integral lipat dua, sedangkan teorema Gauss menghubungkan integral permukaan dengan integral lipat tiga. Latihan: tempatkan teorema Stokes pada pasangan yang tepat. Kunci: Teorema Stokes menghubungkan integral garis pada kurva batas tertutup dengan integral permukaan dari curl medan vektor.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas syarat sah setiap teorema; syaratnya dijelaskan pada buku masing-masing.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan peta jembatan Buku 22 Bab 19. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.4–§16.5 & §16.8–§16.9 (*Green's Theorem*, *Curl and Divergence*, *Stokes' Theorem*, *The Divergence Theorem*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.4–§6.5 & §6.7–§6.8 (*Green's Theorem*, *Divergence and Curl*, *Stokes' Theorem*, *The Divergence Theorem*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan teorema Gauss pada pasangan garis dan permukaan, sehingga pasangannya tertukar.</p>

  </details>

  <details>
  <summary><h3>D. Peran divergensi dan curl pada teorema</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan peran tiap operator, lalu memilih operator yang muncul pada satu sisi teorema.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Divergensi muncul pada teorema Gauss</li>
    <li>Curl muncul pada teorema Stokes dan Green</li>
    <li>Contoh pemilihan operator</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Divergensi muncul sebagai integran volume pada teorema Gauss, sedangkan curl muncul sebagai integran permukaan pada teorema Stokes dan Green. Pemilihan operator mengikuti sisi teorema yang dihitung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan teoremanya, lalu tentukan sisi yang memuat operator, kemudian pilih operatornya, misalnya tiga teorema tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada teorema Gauss sisi volume memuat divergensi, sedangkan pada teorema Stokes sisi permukaan memuat curl. Latihan: tentukan operator pada teorema Green bentuk sirkulasi. Kunci: pada Teorema Green bentuk sirkulasi, operator yang muncul di dalam integral lipat dua adalah komponen z curl (Q_x − P_y).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bentuk vektor teorema Green secara rinci; bentuknya ada pada Buku 26.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai C dan Subbab C Bab 10. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.4–§16.5 & §16.8–§16.9 (*Green's Theorem*, *Curl and Divergence*, *Stokes' Theorem*, *The Divergence Theorem*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.4–§6.5 & §6.7–§6.8 (*Green's Theorem*, *Divergence and Curl*, *Stokes' Theorem*, *The Divergence Theorem*).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai divergensi pada sisi permukaan teorema Stokes, sehingga integrannya salah.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: medan yang tidak memenuhi syarat teorema</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali medan yang tidak memenuhi syarat, lalu menyebutkan akibatnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen yang tidak halus</li>
    <li>Daerah asal berlubang</li>
    <li>Contoh medan kebalikan jarak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema vektor menuntut komponen yang halus dan daerah yang sesuai. Medan dengan singularitas atau daerah berlubang tidak selalu memenuhi syarat sehingga hasilnya dapat menyimpang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa kehalusan komponennya, lalu periksa daerah asalnya, kemudian tentukan berlakunya teorema, misalnya medan kebalikan jarak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨−y, x, 0⟩/r² halus di luar titik asal tetapi daerahnya berlubang sehingga perlu penanganan khusus. Latihan: periksa syarat medan ⟨1/x, 0, 0⟩. Kunci: komponen 1/x tidak terdefinisi di bidang x = 0, sehingga tidak memenuhi syarat kontinuitas/kehalusan pada daerah yang memotong bidang yz.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penanganan lubang dengan lintasan bantu; bentuk itu ada pada Buku 26 Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian persiapan teorema. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.4–§16.5 & §16.8–§16.9 (*Green's Theorem*, *Curl and Divergence*, *Stokes' Theorem*, *The Divergence Theorem*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.4–§6.5 & §6.7–§6.8 (*Green's Theorem*, *Divergence and Curl*, *Stokes' Theorem*, *The Divergence Theorem*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan teorema pada medan bersingularitas tanpa memeriksa syaratnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Studi Kasus: Menganalisis Medan dari Konteks Fisika</h2></summary>

<p><strong>Batas bab:</strong> Kasus dibatasi pada medan bidang berkomponen polinomial dengan acuan analitik berupa nilai divergensi dan curl yang diketahui dari pola bakunya.</p>

<p><strong>Catatan:</strong> Bab ini menuntun analisis divergensi dan curl pada medan hasil model fisika yang diberikan. Spesifikasi kasus: satu acuan analitik untuk verifikasi hasil analisis medan.</p>

  <details>
  <summary><h3>A. Membaca model medan kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca model kasus, lalu memisahkan bagian yang memancar dan yang berputar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan bagian radial dan sirkular</li>
    <li>Penulisan model gabungan</li>
    <li>Contoh F = ⟨2x − y, x + 2y⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model kasus ditulis sebagai gabungan bagian yang memancar dan bagian yang berputar. Pemisahan itu memudahkan analisis kedua operator.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kelompokkan suku searah posisi, lalu kelompokkan suku silang, kemudian tuliskan model gabungannya, misalnya F = ⟨2x − y, x + 2y⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨2x − y, x + 2y⟩ memuat bagian pancar ⟨2x, 2y⟩ dan bagian putar ⟨−y, x⟩. Latihan: pisahkan model F = ⟨x − 2y, 2x + y⟩. Kunci: bagian pancar ⟨x, y⟩ dan bagian putar ⟨−2y, 2x⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas model dengan komponen tak linear; kasus memakai polinomial derajat satu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai penjumlahan medan Buku 22 Bab 9 dan pola medan Buku 22 Bab 13. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap suku silang pasti bagian putar, padahal pasangannya harus diperiksa.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung divergensi dan curl model</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kedua operator, lalu memeriksanya dengan acuan pola baku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Divergensi bagian pancar</li>
    <li>Curl bagian putar</li>
    <li>Contoh model gabungan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Divergensi model hanya bergantung pada bagian pancarnya, sedangkan curl hanya bergantung pada bagian putarnya. Acuan pola baku dipakai memastikan hasil hitung sesuai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung divergensinya, lalu curl-nya, kemudian bandingkan dengan acuan pola baku, misalnya model gabungan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨2x − y, x + 2y⟩ berdivergensi 4 dan bercurl ⟨0, 0, 2⟩, sesuai acuan pola radial 2r⃗ = 2⟨x, y⟩ dan putaran tegar. Latihan: hitung keduanya untuk F = ⟨3x − 2y, 2x + 3y⟩. Kunci: div F = 3 + 3 = 6 dan curl F = ⟨0, 0, 2 − (−2)⟩ = ⟨0, 0, 4⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas model dengan bagian yang saling memengaruhi; kasus memakai bagian yang terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 2 dan Bab 6 serta Subbab A. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung divergensi pada bagian putar, sehingga hasilnya selalu nol tanpa alasan.</p>

  </details>

  <details>
  <summary><h3>C. Verifikasi dengan acuan analitik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi hasil, lalu memakai acuan yang disediakan kasus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Acuan nilai divergensi dan curl</li>
    <li>Perbandingan hasil dengan acuan</li>
    <li>Contoh acuan div 4 dan curl ⟨0, 0, 2⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Acuan analitik kasus berupa nilai divergensi dan curl yang sudah diketahui dari pola bakunya. Perbandingan hasil dengan acuan itu menjadi verifikasi utama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama catat nilai acuannya, lalu bandingkan hasil hitung, kemudian tandai selisihnya, misalnya acuan div 4 dan curl ⟨0, 0, 2⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hasil divergensi 4 dan curl ⟨0, 0, 2⟩ pada model kasus sesuai acuan pola radial 2r⃗ = 2⟨x, y⟩ dan putaran tegar. Latihan: verifikasi hasil untuk model F = ⟨−y, x⟩. Kunci: untuk F = ⟨−y, x⟩, div F = 0 dan curl F = ⟨0, 0, 2⟩, cocok dengan acuan putaran tegar tanpa pancaran.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas acuan untuk model tak linear; kasus memakai acuan pola baku.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan verifikasi Bab 10. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan hasil dengan acuan yang satuannya berbeda, sehingga selisihnya tidak bermakna.</p>

  </details>

  <details>
  <summary><h3>D. Menafsirkan hasil analisis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan hasil, lalu menyebutkan sifat aliran kasusnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat memancar dan berputar</li>
    <li>Kesesuaian dengan data pengamatan</li>
    <li>Contoh aliran berpilin</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil analisis ditafsirkan sebagai sifat aliran: memancar, berputar, atau keduanya. Tafsiran itu dibandingkan dengan data pengamatan kasus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama baca tanda divergensinya, lalu arah curl-nya, kemudian simpulkan sifat alirannya, misalnya aliran berpilin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: divergensi positif 4 dan curl ⟨0, 0, 2⟩ menandakan aliran yang memancar sekaligus berpilin. Latihan: tafsirkan model dengan divergensi 0 dan curl ⟨0, 0, −3⟩. Kunci: divergensi 0 menandakan aliran tak termampatkan (tanpa sumber/serapan bersih) dan komponen z curl −3 menandakan putaran lokal searah jarum jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas dinamika fluida lanjutan; tafsiran dibatasi pada kedua operator itu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan C serta tafsir Bab 13. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menafsirkan aliran hanya dari divergensi, sehingga sifat putarnya terlewat.</p>

  </details>

  <details>
  <summary><h3>E. Laporan analisis kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun laporan kasus, lalu melengkapi kelima bagiannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model, operator, hasil, verifikasi, tafsiran</li>
    <li>Pemeriksaan pada setiap bagian</li>
    <li>Contoh laporan model gabungan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laporan kasus memuat model medan, kedua operator, hasil hitung, verifikasi acuan, dan tafsiran. Kelima bagian itu diperiksa sebelum laporan ditutup.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan modelnya, lalu hasil kedua operator, kemudian verifikasinya, dan terakhir tafsirannya, misalnya laporan model gabungan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: laporan memuat F = ⟨2x − y, x + 2y⟩, divergensi 4, curl ⟨0, 0, 2⟩, verifikasi acuan, dan tafsiran aliran berpilin. Latihan: susun laporan untuk model F = ⟨3x, 3y⟩. Kunci: model F = ⟨3x, 3y⟩; div F = 6, curl F = ⟨0, 0, 0⟩; verifikasi: cocok dengan acuan pola radial 3⟨x, y⟩ (3 × 2 = 6); tafsiran: aliran memancar murni keluar merata tanpa putaran lokal.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas format laporan teknis; susunannya dibatasi pada lima bagian itu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup studi kasus. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 (*Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 (*Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan hasil tanpa verifikasi acuan, sehingga kekeliruan tanda tidak terdeteksi.</p>

  </details>

</details>
