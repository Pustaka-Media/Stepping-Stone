<h1>Teknik Integrasi: Substitusi, Parsial, Trigonometri, dan Pecahan Parsial beserta Strategi Memilihnya</h1>

<p><strong>Catatan:</strong> Batas: buku ini membangun seluruh teknik integrasi pada satu peubah beserta strategi memilih dan memeriksanya. Integral tentu beserta teorema dasarnya menjadi milik Buku 10, integral tak wajar menjadi milik Buku 12, aplikasi geometri menjadi milik Buku 13, aplikasi fisika menjadi milik Buku 14, dan integral lipat menjadi milik Buku 19. Bukti formal atas setiap rumus tidak dituntut di sini.</p>

<h2>Daftar Bab Buku 11</h2>

<p><strong>Batas Cakupan:</strong> Buku “Teknik Integrasi” menguraikan 20 bab berikut: Bab 1 Substitusi sebagai Balikan Aturan Rantai; Bab 2 Substitusi untuk Bentuk Berakar dan Berpangkat Pecahan; Bab 3 Integrasi Parsial: Dasar dan Pemilihan u serta dv; Bab 4 Integrasi Parsial Berulang dan Bentuk Siklik; Bab 5 Integral Pangkat Sinus dan Kosinus; Bab 6 Hasil Kali ke Jumlah dan Identitas Trigonometri; Bab 7 Substitusi Tangen Separuh; Bab 8 Penguraian Pecahan Parsial dengan Faktor Linier; Bab 9 Pecahan Parsial: Faktor Berulang dan Kuadrat Tak Tereduksi; Bab 10 Pecahan Parsial: Pembagian Polinomial dan Derajat Pembilang; Bab 11 Substitusi Trigonometri untuk Bentuk a² − x²; Bab 12 Substitusi Trigonometri untuk Bentuk x² ± a²; Bab 13 Rasionalisasi dan Bentuk Akar Kubik; Bab 14 Strategi Memilih Teknik Integrasi; Bab 15 Integral Tabel dan Pencocokan Bentuk Baku; Bab 16 Melengkapi Kuadrat Sebelum Substitusi; Bab 17 Rumus Reduksi dan Integrasi Bertahap; Bab 18 Perbandingan Efisiensi Teknik pada Contoh yang Sama; Bab 19 Kesalahan Umum Penerapan Teknik Integrasi; Bab 20 Studi Kasus: Menyelesaikan Integral Rumit Bertahap. Kedua puluh bab itu seluruhnya menjadi cakupan buku ini. Buku lain dalam rumpun 02. Kalkulus Integral — Buku 09 Integral Tak Tentu dan Antiturunan, Buku 10 Integral Tentu dan Teorema Dasar Kalkulus, Buku 12 Integral Tak Wajar, Buku 13 Aplikasi Integral pada Luas, Volume, dan Panjang Kurva, Buku 14 Aplikasi Integral pada Kerja, Massa, dan Nilai Rata-Rata — membahas pokoknya masing-masing dan tidak diulang di sini. Buku 04 dan Buku 07 pada rumpun 01 memuat prasyarat yang dipakai, yaitu aturan diferensiasi dan invers fungsi trigonometri.</p>

<details>
<summary><h2>Bab 1: Substitusi sebagai Balikan Aturan Rantai</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka ini menempatkan substitusi sebagai pembalikan aturan rantai, bukan sebagai trik. Dari situ diturunkan cara memilih peubah bantu dan cara memeriksa hasilnya.</p>

  <details>
  <summary><h3>A. Mengapa substitusi membalik aturan rantai</h3></summary>


  <p><strong>Catatan:</strong> Substitusi u = g(x) hanya sah bila faktor g′(x) dx tersedia atau dapat dibentuk tanpa meninggalkan peubah x.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan asal usul substitusi dari aturan rantai, lalu memakainya untuk mengenali integran yang dapat disubstitusi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan rantai menghasilkan faktor turunan fungsi dalam</li>
    <li>Substitusi mengambil fungsi dalam sebagai peubah bantu</li>
    <li>Contoh 2x(x² + 1)⁵ sebagai hasil aturan rantai</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Substitusi bekerja karena aturan rantai meninggalkan faktor turunan fungsi dalam pada hasil turunan. Faktor itu menjadi penanda bahwa integran berasal dari fungsi majemuk.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama cari fungsi dalam yang turunannya muncul sebagai faktor, lalu tetapkan peubah bantunya, kemudian ganti seluruh integran, misalnya u = x² + 1 pada 2x(x² + 1)⁵.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫2x(x² + 1)⁵ dx = (x² + 1)⁶/6 + C. Latihan: kerjakan ∫3x²(x³ − 4)⁷ dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas substitusi yang memerlukan penyesuaian faktor peubah; bentuk itu dibahas pada Subbab C.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai aturan rantai Buku 04 Bab 3 dan menjadi dasar seluruh bab. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.5 aturan substitusi. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §1.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih peubah bantu yang bukan fungsi dalam, sehingga faktor turunannya tidak muncul dan integran tidak tersederhanakan.</p>

  </details>

  <details>
  <summary><h3>B. Langkah baku substitusi dan pengembalian peubah</h3></summary>


  <p><strong>Catatan:</strong> Pengembalian peubah ke x pada integral tak tentu wajib dilakukan setelah integrasi terhadap u selesai.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan lima langkah substitusi secara tetap, lalu memeriksa hasilnya dengan penurunan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah: pilih u, hitung du, ganti, integrasikan, kembalikan</li>
    <li>Pemeriksaan bahwa tidak ada peubah asal yang tertinggal</li>
    <li>Contoh ∫cos(3x) dx secara formal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Substitusi dijalankan dengan urutan tetap agar tidak ada bagian integran yang terlewat. Pemeriksaan terpenting adalah memastikan tidak ada x yang tersisa di dalam integral.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tetapkan u, lalu hitung du, kemudian ganti integran dan diferensialnya, lalu integrasikan, dan terakhir kembalikan ke x, misalnya u = 3x pada cos(3x).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫cos(3x) dx = sin(3x)/3 + C. Latihan: kerjakan ∫e^{5x} dx dengan langkah yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas gabungan dua teknik dalam satu soal; bentuk itu dibahas pada Bab 14 Subbab C.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi pola kerja bab ini. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §7.1 langkah substitusi. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §1.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti integran tanpa mengganti diferensialnya, sehingga dx tertinggal dan hasilnya salah.</p>

  </details>

  <details>
  <summary><h3>C. Menyesuaikan faktor konstanta pada substitusi</h3></summary>


  <p><strong>Catatan:</strong> Hanya pengali konstanta bukan nol yang boleh dipindahkan keluar tanda integral saat menyesuaikan du.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyesuaikan faktor konstanta agar du tersedia, lalu menjelaskan mengapa faktor peubah tidak dapat diperlakukan sama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstanta boleh disesuaikan dengan mengalikan atau membagi</li>
    <li>Faktor peubah tidak boleh dikeluarkan</li>
    <li>Contoh ∫x e^{x²} dx dan ∫x² e^{x³} dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor konstanta yang kurang dapat dilengkapi karena konstanta tidak bergantung pada peubah integrasi. Faktor yang memuat peubah harus dinyatakan melalui u, bukan dikeluarkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung du, lalu bandingkan dengan faktor yang tersedia, kemudian sesuaikan konstantanya, misalnya du = 2x dx pada e^{x²}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫x e^{x²} dx = e^{x²}/2 + C. Latihan: kerjakan ∫x² e^{x³} dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penyesuaian yang menuntut penyelesaian x dalam u; bentuk itu dibahas pada Subbab D.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan menjadi keterampilan kunci. Sumber: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §5.3 penyesuaian konstanta. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengeluarkan faktor peubah dari integral seolah konstanta, sehingga hasilnya tidak sah.</p>

  </details>

  <details>
  <summary><h3>D. Ketika peubah masih tersisa: menyelesaikan x dalam u</h3></summary>


  <p><strong>Catatan:</strong> Sisa faktor x di luar du harus dinyatakan seluruhnya dalam u melalui pembalikan u = g(x) sebelum diintegrasikan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan sisa peubah melalui peubah bantu, lalu melanjutkan integrasi sampai selesai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyelesaian u = g(x) untuk x</li>
    <li>Penggantian sisa peubah dengan bentuk dalam u</li>
    <li>Contoh ∫x(x + 2)⁵ dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila setelah substitusi masih ada peubah asal, peubah itu harus dinyatakan melalui u. Penyelesaian u = g(x) memberi bentuk penggantinya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tetapkan u, lalu selesaikan x dalam u bila perlu, kemudian ganti seluruh sisa peubah, misalnya u = x + 2 sehingga x = u − 2 pada ∫x(x + 2)⁵ dx.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan u = x + 2 sehingga x = u − 2 dan dx = du, diperoleh ∫x(x + 2)⁵ dx = ∫(u − 2)u⁵ du = u⁷/7 − 2u⁶/6 + C = (x + 2)⁷/7 − (x + 2)⁶/3 + C. Latihan: kerjakan ∫x(x − 2)⁴ dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penyelesaian yang memerlukan akar bertanda ganda; bentuk itu memerlukan pemecahan selang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan menjadi perluasan langkah baku. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.5 substitusi dengan penyelesaian x. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §1.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan sisa peubah di dalam integral, sehingga integralnya tidak dapat diselesaikan.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: substitusi yang tidak memperbaiki bentuk</h3></summary>


  <p><strong>Catatan:</strong> Bila penggantian u menyisakan faktor x yang tidak dapat ditulis secara aljabar dalam u, substitusi tersebut tidak menyederhanakan integral.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali substitusi yang gagal menyederhanakan integran, lalu memilih teknik lain atau berhenti.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanda kegagalan: bentuk tetap rumit setelah substitusi</li>
    <li>Pilihan: teknik lain, penulisan ulang, atau bentuk tak tertutup</li>
    <li>Contoh ∫x² cos(x²) dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Substitusi tidak selalu berhasil. Bila bentuknya tidak menjadi lebih sederhana, teknik lain atau penghentian yang jujur lebih baik daripada melanjutkan dengan paksa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama lakukan substitusi, lalu periksa bentuk hasilnya, kemudian pilih jalan lain bila tidak sederhana, misalnya x² cos(x²).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada ∫x² cos(x²) dx, substitusi u = x² memberi x = √u dan dx = du/(2√u), sehingga integral berubah menjadi ½∫√u cos u du yang tetap tidak elementer. Latihan: selesaikan ∫x³ e^{x²} dx dengan u = x² lalu integrasi parsial untuk memperoleh ½(x² − 1)e^{x²} + C.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memberi teknik lain pada subbab ini; teknik parsial dibahas pada Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 1 dan menandai batas substitusi. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.5 batas substitusi. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §1.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Melanjutkan substitusi yang gagal karena sudah terlanjur menulis u, sehingga pekerjaan tidak pernah selesai.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Substitusi untuk Bentuk Berakar dan Berpangkat Pecahan</h2></summary>

<p><strong>Catatan:</strong> Bab ini memakai substitusi untuk menghapus akar dari integran. Polanya sederhana tetapi sangat sering muncul, terutama pada bentuk akar yang membungkus fungsi linear.</p>

  <details>
  <summary><h3>A. Substitusi untuk menghapus akar linear</h3></summary>


  <p><strong>Catatan:</strong> Menetapkan u = √(ax + b) mengubah bentuk akar linear menjadi suku polinomial dalam u dengan diferensial dx = (2u/a) du.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan substitusi u sama dengan bentuk berakar, lalu menyelesaikan sisa peubah dan mengintegrasikan hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penetapan u sebagai bentuk akar</li>
    <li>Penyelesaian x dalam u untuk menghapus sisa peubah</li>
    <li>Contoh ∫x/√(2x + 1) dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mengganti bentuk akar dengan peubah bantu menghapus akar dari integran. Sisa peubah dinyatakan melalui u, sehingga integralnya menjadi bentuk pangkat biasa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tetapkan u sama dengan akar, lalu selesaikan x dalam u, kemudian ganti seluruh integran, misalnya u = √(2x + 1) pada ∫x/√(2x + 1) dx.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada ∫x/√(2x + 1) dx, tetapkan u = √(2x + 1) sehingga x = (u² − 1)/2 dan dx = u du, menghasilkan ½∫(u² − 1) du = u³/6 − u/2 + C = (2x + 1)^{3/2}/6 − (2x + 1)^{1/2}/2 + C. Latihan: kerjakan ∫√(x + 4) dx dengan u = √(x + 4).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas akar yang membungkus bentuk kuadrat; bentuk itu memerlukan substitusi trigonometri pada Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 1 Subbab D dan menjadi pola dasar bab ini. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.4 substitusi bentuk berakar. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §1.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan u sama dengan isi akar, sehingga akarnya tetap tertinggal dan bentuknya tidak menjadi sederhana.</p>

  </details>

  <details>
  <summary><h3>B. Bentuk akar berpangkat dan pangkat pecahan</h3></summary>


  <p><strong>Catatan:</strong> Untuk akar berpangkat pecahan x^{p/q}, pilih u = g(x)^{1/k} dengan k kelipatan persekutuan terkecil penyebut pangkat agar semua pangkat menjadi bulat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan akar berpangkat sebagai pangkat pecahan, lalu memakai substitusi untuk menyederhanakan pangkatnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penulisan ∛(x²) sebagai x^{2/3}</li>
    <li>Substitusi untuk menyatukan pangkat</li>
    <li>Contoh ∫x^{−1/3}(1 + x^{2/3})⁴ dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk yang memuat beberapa pangkat pecahan sering disederhanakan dengan substitusi yang menyatukan pangkatnya. Setelah itu integran menjadi polinomial dalam peubah bantu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama ubah akar menjadi pangkat pecahan, lalu tetapkan u pada pangkat pecahan tunggalnya, kemudian integrasikan, misalnya u = 1 + x^{2/3}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada ∫x^{−1/3}(1 + x^{2/3})⁴ dx, tetapkan u = 1 + x^{2/3} sehingga du = (2/3)x^{−1/3} dx, menghasilkan (3/2)∫u⁴ du = (3/10)(1 + x^{2/3})⁵ + C. Latihan: kerjakan ∫x^{1/2}(1 + x^{3/2})³ dx dengan substitusi yang sesuai.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pangkat irasional; bentuk itu di luar jangkauan teknik substitusi sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 1 Subbab C dan Buku 09 Bab 4 Subbab D. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.4 pangkat pecahan. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §1.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai substitusi yang menyatukan sebagian pangkat saja, sehingga sebagian akar masih tertinggal.</p>

  </details>

  <details>
  <summary><h3>C. Akar di penyebut dan bentuk rasionalisasi</h3></summary>


  <p><strong>Catatan:</strong> Perkalian dengan sekawan akar pada penyebut bertujuan membentuk selisih kuadrat sehingga akar di penyebut lenyap.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani akar yang berada di penyebut melalui perkalian bentuk sekawan, lalu mengintegrasikan hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perkalian dengan bentuk sekawan</li>
    <li>Penghilangan akar dari penyebut</li>
    <li>Contoh ∫dx/(√(x + 1) + √x)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Akar di penyebut dapat dihilangkan dengan mengalikan pembilang dan penyebut dengan bentuk sekawannya. Setelah itu integran menjadi bentuk yang dapat disubstitusi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kalikan dengan sekawan penyebutnya, lalu sederhanakan, kemudian integrasikan, misalnya 1/(√(x + 1) + √x) dengan sekawan √(x + 1) − √x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan mengalikan sekawan √(x + 1) − √x pada ∫dx/(√(x + 1) + √x), diperoleh ∫(√(x + 1) − √x) dx = (2/3)(x + 1)^{3/2} − (2/3)x^{3/2} + C. Latihan: kerjakan ∫dx/(√(3x + 4) − √(3x + 1)).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sekawan yang memuat akar pangkat tiga; bentuk itu dibahas pada Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi teknik pendahuluan. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.4 bentuk sekawan. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §1.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan dengan sekawan pembilang, sehingga bentuknya tidak berubah menjadi lebih sederhana.</p>

  </details>

  <details>
  <summary><h3>D. Substitusi dengan bentuk akar yang memuat kuadrat</h3></summary>


  <p><strong>Catatan:</strong> Bentuk √(a² − x²) tidak dapat dirasionalkan dengan substitusi aljabar linear sehingga menuntut substitusi trigonometri.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih antara substitusi biasa dan substitusi trigonometri untuk akar yang memuat kuadrat, lalu menjelaskan alasan pilihannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Akar linear memakai substitusi biasa</li>
    <li>Akar kuadrat memerlukan substitusi trigonometri</li>
    <li>Contoh √(1 − x²) dan √(x² + 4)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Akar yang memuat bentuk kuadrat tidak dapat dihapus dengan substitusi linear. Bentuk itu menuntut identitas trigonometri, sehingga diserahkan ke Bab 11 dan Bab 12.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa bentuk di dalam akar, lalu pilih tekniknya, kemudian integrasikan, misalnya √(1 − x²) memakai substitusi sinus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫√(1 − x²) dx memakai x = sin θ menjadi ∫cos² θ dθ = ½ arcsin x + ½x√(1 − x²) + C, sedangkan ∫√(x + 1) dx cukup memakai u = √(x + 1) menjadi (2/3)(x + 1)^{3/2} + C. Latihan: hitung ∫√(9 − x²) dx dengan x = 3 sin θ.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengerjakan substitusi trigonometri di sini; tekniknya dibahas pada Bab 11 dan Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi peta menuju Bab 11. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.4 pengantar substitusi trigonometri. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §1.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai substitusi linear pada akar kuadrat, sehingga akarnya tidak pernah hilang.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: substitusi yang menambah syarat domain</h3></summary>


  <p><strong>Catatan:</strong> Substitusi akar kuadrat membatasi domain antiturunan pada selang tempat ekspresi di dalam akar bernilai tak negatif.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan syarat domain yang muncul akibat substitusi akar, lalu mencatatnya pada hasil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Akar menuntut nilai tak negatif</li>
    <li>Syarat tambahan setelah pengembalian ke x</li>
    <li>Contoh substitusi u = √x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Substitusi yang memuat akar menuntut isi akar tak negatif. Syarat itu harus dicatat karena mempersempit domain hasil antiturunannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan syarat isi akar, lalu integrasikan, kemudian catat syaratnya pada hasil, misalnya u = √x menuntut x ≥ 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada ∫dx/(2√x), substitusi u = √x memberi ∫du = √x + C yang hanya sah untuk x &gt; 0 (tak terdefinisi di x = 0 dan bukan real untuk x &lt; 0). Latihan: tentukan domain sah dan hasil ∫dx/√(x − 1) dengan u = √(x − 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perluasan hasil ke x negatif; perluasan itu menuntut pemeriksaan terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 2 dan menjadi peringatan bagi Bab 19. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.4 syarat domain substitusi akar. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §1.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan syarat akar, sehingga hasilnya dipakai di luar domain yang sah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Integrasi Parsial: Dasar dan Pemilihan u serta dv</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan rumus integrasi parsial dari aturan hasil kali, lalu melatih pemilihan bagian yang diturunkan dan bagian yang diintegrasikan. Pemilihan itulah yang menentukan berhasil atau tidaknya cara ini.</p>

  <details>
  <summary><h3>A. Rumus integrasi parsial dari aturan hasil kali</h3></summary>


  <p><strong>Catatan:</strong> Rumus ∫u dv = uv − ∫v du menukar masalah integrasi menjadi integral baru ∫v du yang harus lebih sederhana.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan rumus integrasi parsial dari aturan hasil kali, lalu menuliskannya dalam bentuk yang siap dipakai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan hasil kali sebagai asal rumus</li>
    <li>Bentuk ∫u dv = uv − ∫v du</li>
    <li>Contoh ∫x e^x dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integrasi parsial berasal dari aturan hasil kali yang diintegrasikan pada kedua ruas. Rumusnya memindahkan kesulitan dari satu integral ke integral lain yang diharapkan lebih sederhana.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih u dan dv, lalu hitung du dan v, kemudian susun hasilnya, misalnya u = x dan dv = e^x dx.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫x e^x dx = x e^x − e^x + C. Latihan: kerjakan ∫x cos x dx dengan rumus yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membuktikan rumus secara formal; penurunannya menjadi bahan Buku 39.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai aturan hasil kali Buku 04 Bab 3 dan menjadi dasar seluruh bab. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.1 rumus integrasi parsial. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §3.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar peran u dan dv, sehingga integral baru menjadi lebih rumit daripada aslinya.</p>

  </details>

  <details>
  <summary><h3>B. Memilih u dengan patokan LIATE</h3></summary>


  <p><strong>Catatan:</strong> Urutan LIATE memprioritaskan fungsi yang turunannya menyederhanakan integran sebagai u dan menyisakan faktor yang mudah diintegrasikan sebagai dv.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih u menurut urutan logaritma, invers trigonometri, aljabar, trigonometri, dan eksponensial, lalu menjelaskan alasan urutan itu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan LIATE dan alasan pemilihannya</li>
    <li>Fungsi yang turunannya menjadi lebih sederhana diletakkan sebagai u</li>
    <li>Contoh ∫x ln x dx dan ∫x² e^x dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Patokan LIATE memilih u dari jenis fungsi yang turunannya paling menyederhana. Urutan itu bukan aturan mutlak, tetapi mempersingkat percobaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan jenis kedua fungsi, lalu pilih u menurut urutan LIATE, kemudian periksa apakah integral baru lebih sederhana, misalnya x ln x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada ∫x ln x dx dipilih u = ln x sehingga hasilnya x² ln x/2 − x²/4 + C. Latihan: pilih u untuk ∫x sin x dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bentuk yang tidak mengikuti LIATE; pada bentuk itu pemilihan dilakukan dengan mencoba.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi patokan kerja. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §7.2 pemilihan u. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §3.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih u dari jenis eksponensial, sehingga turunannya tidak menyederhanakan bentuk integral baru.</p>

  </details>

  <details>
  <summary><h3>C. Bentuk yang memerlukan parsial sekali dan berhenti</h3></summary>


  <p><strong>Catatan:</strong> Integran hasil kali polinomial derajat satu dan fungsi transenden dasar umumnya tuntas dalam tepat satu kali integrasi parsial.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali bentuk yang selesai setelah satu kali parsial, lalu memeriksa hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ciri: integral baru termasuk bentuk dasar</li>
    <li>Pemeriksaan hasil dengan penurunan</li>
    <li>Contoh ∫ln x dx dan ∫x e^{2x} dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian bentuk selesai setelah satu kali integrasi parsial karena integral baru yang muncul sudah termasuk bentuk dasar. Pengenalan ciri ini menghemat langkah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama lakukan satu kali parsial, lalu periksa bentuk integral barunya, kemudian selesaikan bila sudah sederhana, misalnya ln x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada ∫x e^{2x} dx, pilih u = x (du = dx) dan dv = e^{2x} dx (v = ½e^{2x}) sehingga diperoleh (x/2)e^{2x} − ∫½e^{2x} dx = (x/2)e^{2x} − (1/4)e^{2x} + C. Latihan: kerjakan ∫x sin(3x) dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bentuk yang memerlukan parsial berulang; bentuk itu dibahas pada Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan menjadi penerapan pertama. Sumber: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §5.4 parsial sekali. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengulang parsial pada integral yang sudah termasuk bentuk dasar, sehingga pekerjaan berputar tanpa hasil.</p>

  </details>

  <details>
  <summary><h3>D. Parsial pada integral dengan batas</h3></summary>


  <p><strong>Catatan:</strong> Pada integral tentu, batas integrasi [a, b] langsung dievaluasi pada suku uv|ₐᵇ sekaligus pada integral sisa ∫ₐᵇ v du.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan integrasi parsial pada integral tentu, lalu menilai batasnya dengan benar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus parsial dengan batas pada kedua suku</li>
    <li>Penilaian uv di batas dan integral sisanya</li>
    <li>Contoh ∫₀¹ x e^x dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada integral tentu, suku uv ikut dinilai di batas, sedangkan integral sisanya masih memuat batas yang sama. Keduanya harus diselesaikan sebelum hasilnya ditulis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan u dan dv, lalu nilai uv di batas, kemudian hitung integral sisanya pada batas yang sama, misalnya x e^x pada [0, 1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan u = x dan dv = e^x dx, ∫₀¹ x e^x dx = [x e^x]₀¹ − ∫₀¹ e^x dx = e − (e − 1) = 1. Latihan: hitung ∫₁^e ln x dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan mana yang lebih murah antara parsial dan substitusi pada integral tentu; perbandingan itu dibahas pada Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan Subbab A. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.1 parsial pada integral tentu. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §3.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai batas hanya pada suku uv tanpa menilai integral sisanya, sehingga hasilnya tidak lengkap.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: pemilihan yang membuat integral berputar</h3></summary>


  <p><strong>Catatan:</strong> Membalik pilihan u dan dv di tengah langkah parsial mengembalikan integral ke bentuk awal dan menghasilkan identitas 0 = 0 tanpa solusi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali pemilihan u dan dv yang menghasilkan bentuk berputar, lalu memperbaikinya dengan menukar peran keduanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gejala: pemilihan terbalik menaikkan derajat polinomial atau membatalkan langkah menjadi 0 = 0</li>
    <li>Perbaikan: pertahankan urutan LIATE secara konsisten dari langkah pertama</li>
    <li>Contoh ∫x cos x dx dengan pemilihan u dan dv yang terbalik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian pemilihan menghasilkan integral baru yang menyerupai aslinya. Menukar peran u dan dv biasanya memperbaiki keadaan itu, dan bentuk sikliknya diselesaikan pada Bab 4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa apakah derajat polinomial atau kerumitan integran baru menurun; bila malah naik atau kembali ke bentuk asal dengan tanda berlawanan, ulangi dengan pilihan u sesuai LIATE, misalnya pada ∫x cos x dx.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada ∫x cos x dx, memilih u = cos x dan dv = x dx justru menaikkan pangkat menjadi ½x² cos x + ½∫x² sin x dx; sebaliknya pilihan LIATE u = x dan dv = cos x dx langsung menghasilkan x sin x + cos x + C (dan membalik u = sin x di langkah kedua akan menghasilkan identitas 0 = 0). Latihan: selesaikan ∫x sin x dx dengan urutan LIATE yang benar.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menyelesaikan bentuk siklik di sini; penyelesaiannya ada pada Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 3 dan menjadi jembatan ke Bab 4. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.1 kesalahan pemilihan u. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §3.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih dv yang menaikkan derajat polinomial atau menukar kembali peran u dan dv pada langkah kedua sehingga langkah saling meniadakan menjadi 0 = 0.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Integrasi Parsial Berulang dan Bentuk Siklik</h2></summary>

<p><strong>Catatan:</strong> Bab ini menggarap dua keadaan lanjut: bentuk yang memerlukan beberapa kali parsial, dan bentuk yang kembali ke dirinya sendiri sehingga harus diselesaikan sebagai persamaan.</p>

  <details>
  <summary><h3>A. Parsial berulang pada pangkat polinomial</h3></summary>


  <p><strong>Catatan:</strong> Setiap penerapan parsial pada xⁿ f(x) dengan u = xⁿ menurunkan derajat polinomial satu tingkat hingga habis setelah n langkah.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan integrasi parsial beberapa kali sampai pangkat polinomialnya habis, lalu menuliskan hasil lengkapnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap kali parsial menurunkan pangkat polinomial sebanyak satu</li>
    <li>Pemeriksaan jumlah langkah</li>
    <li>Contoh ∫x² e^x dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Polinomial berpangkat n memerlukan n kali parsial agar pangkatnya habis. Setiap langkah menurunkan pangkat satu dan menambah satu suku pada hasil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tetapkan u sebagai polinomialnya, lalu ulangi parsial sampai pangkatnya nol, kemudian kumpulkan suku, misalnya x² e^x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫x² e^x dx = (x² − 2x + 2)e^x + C. Latihan: kerjakan ∫x³ e^x dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas rumus tabel parsial berulang; pola langkah sudah cukup untuk kasus buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 3 Subbab B dan menjadi penerapan berulang. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.1 parsial berulang. Pembanding: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §5.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti setelah satu kali parsial pada polinomial berpangkat dua, sehingga integral sisanya masih memuat x.</p>

  </details>

  <details>
  <summary><h3>B. Bentuk siklik dan penyelesaian sebagai persamaan</h3></summary>


  <p><strong>Catatan:</strong> Pada bentuk siklik seperti ∫eᵃˣ cos(bx) dx, dua kali parsial dengan peran konsisten memunculkan kelipatan integral asal I untuk diselesaikan secara aljabar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan bentuk siklik dengan memindahkan integral ke ruas kiri, lalu membagi dengan koefisiennya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ciri bentuk siklik: integral baru sama dengan integral awal</li>
    <li>Penyelesaian sebagai persamaan</li>
    <li>Contoh ∫e^x cos x dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada bentuk siklik, integrasi parsial mengembalikan integral awal. Integral itu diperlakukan sebagai peubah dalam sebuah persamaan, lalu diselesaikan dengan membagi koefisiennya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama lakukan parsial dua kali, lalu tuliskan persamaan yang memuat integral awal, kemudian selesaikan, misalnya e^x cos x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫e^x cos x dx = e^x(sin x + cos x)/2 + C. Latihan: kerjakan ∫e^x sin x dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bentuk siklik yang memerlukan tiga kali parsial; bentuk itu diselesaikan dengan pola yang sama.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 3 Subbab E dan menjadi inti bab ini. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.1 bentuk siklik. Pembanding: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §5.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang integral awal dari persamaan karena dianggap sudah selesai, sehingga hasilnya kehilangan separuh nilainya.</p>

  </details>

  <details>
  <summary><h3>C. Bentuk siklik dengan koefisien dan pemeriksaan hasil</h3></summary>


  <p><strong>Catatan:</strong> Koefisien hasil dua kali parsial pada bentuk siklik wajib diperiksa tandanya agar pembagian dengan (1 + k²) tidak keliru.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan bentuk siklik berkoefisien, lalu memeriksa hasilnya melalui penurunan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perpindahan suku dengan koefisien</li>
    <li>Pembagian dengan koefisien hasil</li>
    <li>Contoh ∫e^{2x} sin x dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien pada bentuk siklik muncul dari turunan argumen dan harus dipindahkan dengan benar. Pemeriksaan penurunan memastikan pembagiannya tepat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama lakukan dua kali parsial, lalu pindahkan suku ke ruas kiri, kemudian bagi dengan koefisiennya, misalnya e^{2x} sin x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫e^{2x} sin x dx = e^{2x}(2 sin x − cos x)/5 + C. Latihan: kerjakan ∫e^{3x} cos x dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bentuk siklik dengan argumen berbeda pada kedua fungsi; bentuk itu jarang dan diselesaikan dengan pola yang sama.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan menjadi latihan ketelitian. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.1 bentuk siklik berkoefisien. Pembanding: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §5.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membagi dengan koefisien hasil, sehingga turunannya menjadi kelipatan dari integran.</p>

  </details>

  <details>
  <summary><h3>D. Parsial pada bentuk logaritma dan invers trigonometri</h3></summary>


  <p><strong>Catatan:</strong> Fungsi ln x dan invers trigonometri dijadikan u dengan dv = dx karena turunannya berubah menjadi fungsi rasional atau aljabar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan parsial pada integran yang hanya memuat logaritma atau invers trigonometri, lalu menyelesaikan hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>dv = dx ketika integran berupa satu fungsi</li>
    <li>Hasil yang memuat bentuk rasional</li>
    <li>Contoh ∫ln x dx dan ∫arctan x dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integran yang hanya memuat satu fungsi masih dapat diparsialkan dengan mengambil dv = dx. Cara itu mengubah integran menjadi bentuk rasional yang lebih mudah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama ambil u sebagai fungsinya dan dv = dx, lalu lakukan parsial, kemudian sederhanakan hasilnya, misalnya arctan x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫arctan x dx = x arctan x − ½ ln(1 + x²) + C. Latihan: kerjakan ∫ln(2x) dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bentuk yang memerlukan substitusi lebih dahulu; bentuk itu dibahas pada Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi perluasan pemakaian parsial. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.1 parsial dengan dv = dx. Pembanding: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §5.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap integran satu fungsi tidak dapat diparsialkan, sehingga bentuk itu ditinggalkan tanpa alasan.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: parsial berulang yang tidak pernah berhenti</h3></summary>


  <p><strong>Catatan:</strong> Parsial berulang tidak pernah berhenti bila turunan u tidak menurunkan derajat maupun membentuk siklus berkoefisien bukan satu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali bentuk yang tidak berhenti setelah beberapa kali parsial, lalu memilih penyelesaian berupa persamaan atau penghentian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ciri: pangkat atau jenis fungsi tidak berkurang</li>
    <li>Pilihan: persamaan siklik atau deret</li>
    <li>Contoh ∫x³ sin x dx dan ∫eˣ/x dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian bentuk tidak berhenti setelah beberapa kali parsial karena jenis fungsinya tidak berubah. Pada bentuk semacam itu, penyelesaian berupa persamaan atau penghentian lebih tepat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa apakah pangkat berkurang, lalu periksa apakah bentuknya kembali ke awal, kemudian pilih penyelesaiannya, misalnya x³ sin x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫x³ sin x dx berhenti setelah tiga kali parsial menghasilkan −x³ cos x + 3x² sin x + 6x cos x − 6 sin x + C, sedangkan ∫eˣ/x dx tidak pernah berhenti karena turunan berulang 1/x terus menaikkan pangkat negatif di penyebut (nilai numeriknya ∫₁² eˣ/x dx ≈ 3,0591). Latihan: selesaikan ∫x² ln x dx dalam satu langkah parsial.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penyelesaian melalui deret; bentuk itu menjadi bahan Buku 32.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 4 dan menjadi peringatan bagi Bab 14 dan Bab 19. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.1 batas parsial berulang. Pembanding: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §5.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengulang parsial tanpa batas pada bentuk yang tidak tertutup, sehingga pekerjaan tidak pernah selesai.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Integral Pangkat Sinus dan Kosinus</h2></summary>

<p><strong>Catatan:</strong> Bab ini menggarap pangkat sinus dan kosinus. Pemilihan caranya bergantung pada paritas pangkat, dan aturan itu diturunkan dari struktur integran, bukan dihafal.</p>

  <details>
  <summary><h3>A. Pangkat ganjil: memisahkan satu faktor</h3></summary>


  <p><strong>Catatan:</strong> Untuk ∫sinᵐ x cosⁿ x dx dengan salah satu pangkat ganjil, sisihkan satu faktor berpangkat ganjil untuk du dan ubah sisanya memakai sin² x + cos² x = 1.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengintegrasikan pangkat ganjil sinus atau kosinus dengan memisahkan satu faktor, lalu memakai identitas Pythagoras.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan satu faktor untuk keperluan substitusi</li>
    <li>Identitas sin²x + cos²x = 1</li>
    <li>Contoh ∫sin³x dx dan ∫cos³x dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada pangkat ganjil, satu faktor dapat dipisahkan untuk menjadi diferensial substitusi. Sisa faktornya diubah dengan identitas Pythagoras sehingga menjadi bentuk pangkat genap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pisahkan satu faktor, lalu ubah sisanya dengan identitas, kemudian substitusikan, misalnya sin³x = sin x(1 − cos²x).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫sin³x dx = −cos x + cos³x/3 + C. Latihan: kerjakan ∫cos³x dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pangkat ganjil yang sangat besar; polanya sama dan diulang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 1 Subbab A dan Buku 09 Bab 7. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.2 pangkat ganjil. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §3.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah pangkat ganjil dengan identitas tanpa memisahkan faktor, sehingga tidak ada diferensial untuk substitusi.</p>

  </details>

  <details>
  <summary><h3>B. Pangkat genap: memakai identitas sudut ganda</h3></summary>


  <p><strong>Catatan:</strong> Ketika seluruh pangkat sinus dan kosinus bernilai genap tak negatif, turunkan derajat memakai identitas setengah sudut ½(1 ± cos 2x).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan pangkat genap menjadi bentuk linear melalui identitas sudut ganda, lalu mengintegrasikannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>sin²x = (1 − cos 2x)/2 dan cos²x = (1 + cos 2x)/2</li>
    <li>Pengulangan untuk pangkat empat</li>
    <li>Contoh ∫sin²x dx dan ∫cos⁴x dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pangkat genap tidak menyisakan faktor untuk substitusi, sehingga identitas sudut ganda dipakai untuk menurunkan pangkatnya. Pada pangkat empat, identitas dipakai dua kali.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama ubah pangkat dengan identitas, lalu integrasikan, kemudian periksa hasilnya, misalnya sin⁴x menjadi bentuk linear dengan sudut 4x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan cos⁴x = [½(1 + cos 2x)]² = ¼ + ½cos 2x + ⅛(1 + cos 4x), diperoleh ∫cos⁴x dx = (3/8)x + (1/4)sin(2x) + (1/32)sin(4x) + C. Latihan: kerjakan ∫sin⁴x dx dengan identitas sudut ganda.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pangkat genap yang sangat besar; rumus reduksi untuk bentuk itu menjadi bahan Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi pola pangkat genap. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.2 pangkat genap. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §3.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai identitas Pythagoras pada pangkat genap, sehingga pangkatnya tidak turun dan integran tidak berubah.</p>

  </details>

  <details>
  <summary><h3>C. Hasil kali dengan kedua pangkat ganjil</h3></summary>


  <p><strong>Catatan:</strong> Jika kedua pangkat ganjil, memilih faktor dengan pangkat ganjil terkecil sebagai du meminimalkan penjabaran suku polinomial.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih faktor mana yang dipisahkan pada hasil kali dengan dua pangkat ganjil, lalu memilih pilihan yang paling singkat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua pilihan pemisahan yang sama-sama sah</li>
    <li>Pemilihan berdasarkan kesederhanaan hasil</li>
    <li>Contoh ∫sin³x cos⁵x dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila kedua pangkat ganjil, salah satu faktornya dipisahkan dan sisanya diubah dengan identitas. Kedua pilihan sah, tetapi panjang pekerjaannya dapat berbeda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa paritas kedua pangkat, lalu pilih faktor yang menyisakan pangkat lebih kecil, kemudian substitusikan, misalnya sin³x cos⁵x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada ∫sin³x cos⁵x dx, pecah sin²x = 1 − cos²x dan pilih u = cos x (du = −sin x dx), menghasilkan −∫(1 − u²)u⁵ du = −(cos⁶x)/6 + (cos⁸x)/8 + C. Latihan: kerjakan ∫sin⁵x cos³x dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas hasil kali dengan argumen berbeda; bentuk itu dibahas pada Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi latihan pemilihan. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.2 hasil kali pangkat ganjil. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §3.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memisahkan faktor dari fungsi yang salah, sehingga sisa faktornya tidak dapat diubah dengan identitas.</p>

  </details>

  <details>
  <summary><h3>D. Hasil kali dengan kedua pangkat genap</h3></summary>


  <p><strong>Catatan:</strong> Hasil kali sin²x cos²x paling ringkas ditangani dengan menggabungkannya menjadi (¼) sin²(2x) sebelum memakai identitas sudut ganda.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani hasil kali dengan kedua pangkat genap, lalu menjelaskan mengapa identitas sudut ganda dipakai berulang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan identitas sudut ganda pada kedua faktor</li>
    <li>Kemunculan suku silang yang tetap perlu disederhanakan</li>
    <li>Contoh ∫sin²x cos²x dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada hasil kali dua pangkat genap, tidak ada faktor yang dapat dipisahkan. Identitas sudut ganda dipakai pada kedua faktor, lalu suku silangnya disederhanakan lagi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama ubah kedua faktor, lalu kalikan, kemudian sederhanakan suku silangnya, misalnya sin²x cos²x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫sin²x cos²x dx = x/8 − sin(4x)/32 + C. Latihan: kerjakan ∫sin²x cos⁴x dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pangkat campuran yang sangat besar; bentuk itu memerlukan rumus reduksi.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan menjadi latihan aljabar. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.2 kedua pangkat genap. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §3.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan suku silang setelah perkalian, sehingga hasilnya kehilangan sebagian suku.</p>

  </details>

  <details>
  <summary><h3>E. Pangkat ganjil dengan argumen berskala</h3></summary>


  <p><strong>Catatan:</strong> Pada argumen berskala kx, diferensial du = k cos(kx) dx atau −k sin(kx) dx selalu memunculkan faktor pembagi 1/k.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani pangkat ganjil yang argumennya berskala, lalu menyesuaikan diferensialnya sebelum substitusi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk sin³(2x) dan cos⁵(3x)</li>
    <li>Faktor skala pada diferensial</li>
    <li>Contoh ∫sin³(2x) dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Argumen berskala menambahkan faktor pada diferensial. Faktor itu harus disertakan agar substitusinya sah, dan kekeliruan pada tahap ini mengubah hasil secara keseluruhan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pisahkan satu faktor seperti biasa, lalu sesuaikan diferensial argumennya, kemudian substitusikan, misalnya sin³(2x).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫sin³(2x) dx = −cos(2x)/2 + cos³(2x)/6 + C. Latihan: kerjakan ∫cos³(3x) dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas argumen yang memuat geseran; geseran tidak mengubah faktor skalanya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan aturan rantai Buku 04 Bab 8. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.2 argumen berskala. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §3.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan faktor skala argumen, sehingga hasilnya berbeda sebesar konstanta tetap.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: pangkat yang memuat argumen berbeda</h3></summary>


  <p><strong>Catatan:</strong> Identitas sin² x + cos² x = 1 tidak dapat menggabungkan faktor dengan argumen berbeda seperti sin(2x) dan cos(3x) secara langsung.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali hasil kali dengan argumen berbeda, lalu memilih rumus hasil kali ke jumlah sebagai jalan penyelesaian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Argumen berbeda membatalkan pemisahan faktor</li>
    <li>Rumus hasil kali ke jumlah sebagai jalan lain</li>
    <li>Contoh ∫sin 2x cos 3x dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila argumen kedua fungsi berbeda, pemisahan faktor tidak menghasilkan substitusi yang berlaku. Rumus hasil kali ke jumlah mengubah bentuknya menjadi suku-suku berargumen tunggal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa argumennya, lalu pilih rumus hasil kali ke jumlah, kemudian integrasikan suku-sukunya, misalnya sin 2x cos 3x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memakai sin 2x cos 3x = ½[sin 5x − sin x], diperoleh ∫sin 2x cos 3x dx = −(1/10)cos(5x) + (1/2)cos x + C. Latihan: kerjakan ∫cos 2x cos 4x dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya menandai jalan keluarnya; rincian rumus dibahas pada Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 5 dan menjadi jembatan ke Bab 6. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.2 argumen berbeda. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §3.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan pemisahan faktor pada argumen berbeda, sehingga substitusinya tidak berlaku.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Hasil Kali ke Jumlah dan Identitas Trigonometri</h2></summary>

<p><strong>Catatan:</strong> Bab ini melengkapi perangkat trigonometri dengan rumus hasil kali ke jumlah. Rumus itu mengubah hasil kali berargumen berbeda menjadi penjumlahan yang mudah diintegrasikan.</p>

  <details>
  <summary><h3>A. Tiga rumus hasil kali ke jumlah</h3></summary>


  <p><strong>Catatan:</strong> Rumus hasil kali ke jumlah mengubah sin(mx)cos(nx), sin(mx)sin(nx), dan cos(mx)cos(nx) menjadi kombinasi linear fungsi trigonometri tunggal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih rumus yang sesuai untuk pasangan fungsi, lalu menuliskan hasilnya dengan benar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus untuk sin·cos, sin·sin, dan cos·cos</li>
    <li>Tanda pada rumus sin·sin</li>
    <li>Contoh pengubahan sin 3x sin x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketiga rumus hasil kali ke jumlah mengubah hasil kali dua fungsi trigonometri menjadi jumlah atau selisih dua fungsi berargumen tunggal. Tanda pada rumus sin·sin mudah tertukar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan pasangan fungsinya, lalu pilih rumusnya, kemudian tuliskan hasilnya sebagai dua suku, misalnya sin 3x sin x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sin 3x sin x = ½[cos 2x − cos 4x]. Latihan: ubah cos 5x cos x dengan rumus yang sesuai.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penurunan rumus; penurunannya memakai rumus jumlah sudut.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 5 Subbab F dan menjadi alat utama bab ini. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §3.2 hasil kali ke jumlah. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar tanda pada selisih argumen, sehingga suku hasilnya menjadi keliru.</p>

  </details>

  <details>
  <summary><h3>B. Mengintegrasikan hasil pengubahan</h3></summary>


  <p><strong>Catatan:</strong> Setiap suku berargumen (m ± n)x setelah pengubahan wajib diperiksa apakah m − n = 0 agar tidak terjadi pembagian dengan nol.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengintegrasikan suku-suku hasil pengubahan, lalu menyusun hasil akhirnya dengan rapi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integrasi suku berargumen kelipatan</li>
    <li>Penggabungan konstanta hasil</li>
    <li>Contoh ∫sin 3x cos x dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setelah diubah menjadi jumlah, setiap suku dapat diintegrasikan dengan aturan argumen linear. Penggabungan konstanta menghasilkan bentuk akhir yang ringkas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama ubah hasil kalinya, lalu integrasikan setiap suku, kemudian gabungkan hasilnya, misalnya sin 3x cos x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫sin 3x cos x dx = −cos(4x)/8 − cos(2x)/4 + C. Latihan: kerjakan ∫sin 2x sin 4x dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas hasil kali tiga fungsi; bentuk semacam itu diubah bertahap dengan rumus yang sama.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan aturan argumen linear Buku 09 Bab 6. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §3.2 integrasi hasil pengubahan. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengintegrasikan hasil kali tanpa mengubahnya lebih dahulu, sehingga tidak ada bentuk dasar yang berlaku.</p>

  </details>

  <details>
  <summary><h3>C. Hasil kali yang memuat pangkat pada faktor</h3></summary>


  <p><strong>Catatan:</strong> Bila faktor trigonometri berpangkat lebih dari satu memiliki argumen berbeda, turunkan pangkatnya lebih dahulu sebelum memakai rumus hasil kali ke jumlah.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggabungkan pengubahan hasil kali ke jumlah dengan penurunan pangkat, lalu menyusun urutan langkah yang paling singkat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan: turunkan pangkat, lalu ubah hasil kalinya</li>
    <li>Pilihan urutan sebaliknya dan akibatnya</li>
    <li>Contoh sin²x cos 3x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil kali yang memuat pangkat dapat diselesaikan dalam dua urutan. Menurunkan pangkat lebih dahulu biasanya lebih singkat karena jumlah sukunya lebih sedikit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama turunkan pangkat faktornya, lalu ubah hasil kalinya dengan rumus, kemudian integrasikan, misalnya sin²x cos 3x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan sin²x = ½(1 − cos 2x), diperoleh ∫sin²x cos 3x dx = ½∫cos 3x dx − ¼∫[cos 5x + cos x] dx = (1/6)sin(3x) − (1/20)sin(5x) − (1/4)sin x + C. Latihan: kerjakan ∫cos²x sin 4x dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas hasil kali tiga faktor berpangkat; bentuk itu diurai bertahap dengan pola yang sama.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Bab 5 Subbab C. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §3.2 urutan pengubahan. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah hasil kali lebih dahulu tanpa menurunkan pangkatnya, sehingga jumlah suku menjadi berlipat.</p>

  </details>

  <details>
  <summary><h3>D. Identitas sudut ganda dan sudut rangkap</h3></summary>


  <p><strong>Catatan:</strong> Identitas sudut ganda dan rangkap dipakai berurutan dari pangkat tertinggi hingga seluruh pangkat menjadi satu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih di antara identitas sudut ganda dan rumus hasil kali ke jumlah sesuai bentuk integran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan kegunaan kedua keluarga identitas</li>
    <li>Bentuk yang memerlukan keduanya sekaligus</li>
    <li>Contoh cos²(2x) sin²(2x) dan cos(3x) cos(5x)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Identitas sudut ganda menurunkan pangkat, sedangkan rumus hasil kali ke jumlah memisahkan argumen berbeda. Sebagian bentuk memerlukan keduanya secara berurutan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa apakah masalahnya pangkat atau argumen, lalu pilih identitasnya, kemudian terapkan berurutan, misalnya cos²(2x) sin²(2x).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫cos²(2x) sin²(2x) dx = ¼∫sin²(4x) dx = (1/8)∫(1 − cos 8x) dx = x/8 − sin(8x)/64 + C, sedangkan ∫cos(3x) cos(5x) dx = ½∫(cos 8x + cos 2x) dx = sin(8x)/16 + sin(2x)/4 + C. Latihan: hitung ∫sin²(2x) cos x dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas identitas jumlah ke hasil kali; arah itu jarang dipakai pada integrasi.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai Subbab C dan Bab 5 Subbab C. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §3.2 pemilihan identitas. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai identitas yang salah jenis, sehingga bentuk integran tidak berubah ke arah yang diinginkan.</p>

  </details>

  <details>
  <summary><h3>E. Pemeriksaan hasil melalui penurunan</h3></summary>


  <p><strong>Catatan:</strong> Turunan hasil integrasi trigonometri sering memerlukan penyederhanaan identitas balik agar cocok dengan integran awal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa hasil integrasi trigonometri yang telah diubah, lalu menunjukkan kesesuaiannya dengan integran awal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan hasil dengan aturan rantai</li>
    <li>Kembalinya hasil kali semula</li>
    <li>Contoh pemeriksaan pada sin 3x cos x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil integrasi trigonometri yang diubah dapat diperiksa dengan menurunkannya kembali. Kembalinya bentuk hasil kali semula menandakan hasilnya benar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama turunkan hasilnya, lalu ubah kembali dengan rumus jumlah ke hasil kali, kemudian bandingkan dengan integran, misalnya sin 3x cos x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hasil −cos(4x)/8 − cos(2x)/4 diturunkan menjadi sin(4x)/2 + sin(2x)/2 yang sama dengan sin 3x cos x. Latihan: periksa hasil ∫cos 2x cos x dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan melalui nilai numerik; cara itu sudah dipakai pada Buku 09 Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan menjadi pemeriksaan wajib. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §3.2 pemeriksaan hasil trigonometri. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa hasil tanpa mengubah kembali ke bentuk hasil kali, sehingga kesesuaiannya tidak terlihat.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: bentuk yang tidak tertutup walau sudah diubah</h3></summary>


  <p><strong>Catatan:</strong> Fungsi komposisi seperti sin(x²) tidak memiliki identitas aljabar-trigonometri yang menguraikannya menjadi fungsi dasar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali bentuk trigonometri yang tetap tidak tertutup setelah pengubahan, lalu memilih jalan lain.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh sin(x²) dan cos(e^x)</li>
    <li>Pengubahan tidak menolong karena argumennya bukan linear</li>
    <li>Pilihan: deret atau numerik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus hasil kali ke jumlah hanya menolong bila argumennya linear. Pada argumen tak linear, bentuknya tetap tidak tertutup walaupun sudah diubah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa kelinieran argumen, lalu periksa apakah pengubahan menolong, kemudian pilih jalan lain, misalnya sin(x²).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫sin(x²) dx dan ∫cos(e^x) dx tidak memiliki identitas trigonometri yang menguraikannya ke bentuk elementer (secara numerik ∫₀¹ sin(x²) dx ≈ 0,3103), sedangkan ∫sin²(3x) dx = ½x − sin(6x)/12 + C tertutup. Latihan: hitung ∫cos²(3x) dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas deret pangkat; bentuk itu menjadi bahan Buku 32 Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 6 dan menjadi peringatan bagi Bab 14 dan Bab 19. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §3.2 batas pengubahan identitas. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah bentuk tanpa memeriksa apakah hasilnya tertutup, sehingga pekerjaan berlangsung tanpa akhir.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Substitusi Tangen Separuh</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan substitusi yang mengubah fungsi trigonometri menjadi fungsi rasional. Cara ini mahal tetapi menjamin, sehingga dipakai ketika cara lain gagal.</p>

  <details>
  <summary><h3>A. Gagasan substitusi tangen separuh</h3></summary>


  <p><strong>Catatan:</strong> Substitusi Weierstrass t = tan(x/2) mengubah sin x = 2t/(1 + t²), cos x = (1 − t²)/(1 + t²), dan dx = 2 dt/(1 + t²) menjadi fungsi rasional murni.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan gagasan mengubah sinus dan kosinus menjadi bentuk rasional melalui tangen separuh sudut, lalu menuliskan bentuk penggantinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penetapan t = tan(x/2)</li>
    <li>Penggantian sin x, cos x, dan dx dalam t</li>
    <li>Contoh pengubahan sin x menjadi 2t/(1 + t²)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Substitusi tangen separuh menyatakan sinus, kosinus, dan diferensial melalui satu peubah rasional. Hasilnya adalah integran rasional yang selalu dapat diselesaikan dengan pecahan parsial.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tetapkan t, lalu ganti sinus, kosinus, dan dx, kemudian integrasikan sebagai fungsi rasional, misalnya 1/(1 + sin x).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan t = tan(x/2), ∫dx/(1 + sin x) = ∫[2/(1 + t²)]/[1 + 2t/(1 + t²)] dt = ∫2/(t + 1)² dt = −2/(t + 1) + C = −2/(tan(x/2) + 1) + C. Latihan: ubah cos x menjadi bentuk dalam t.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menurunkan rumus penggantian; penurunannya memakai identitas sudut ganda.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 1 Subbab A dan Bab 8 sebagai tujuan. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), latihan §7.4 substitusi tangen separuh. Pembanding: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §7.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti hanya sinus tanpa mengganti diferensialnya, sehingga bentuknya bercampur dua peubah.</p>

  </details>

  <details>
  <summary><h3>B. Menerapkan substitusi pada integran rasional trigonometri</h3></summary>


  <p><strong>Catatan:</strong> Setelah mengintegrasikan fungsi rasional dalam t, kembalikan setiap t menjadi tan(x/2) pada selang keterdefinisiiannya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan substitusi tangen separuh dari awal sampai akhir, lalu mengembalikan hasilnya ke peubah asal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan: tetapkan t, ganti, sederhanakan, integrasikan, kembalikan</li>
    <li>Pengembalian t = tan(x/2)</li>
    <li>Contoh ∫dx/(1 + cos x)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penerapan substitusi ini menuntut penggantian ketiga bagian integran sekaligus. Pengembalian ke peubah asal dilakukan melalui t = tan(x/2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama ganti seluruh bagian, lalu sederhanakan menjadi rasional, kemudian integrasikan dan kembalikan, misalnya 1/(1 + cos x).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫dx/(1 + cos x) = tan(x/2) + C. Latihan: kerjakan ∫dx/(1 + sin x).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas integran rasional yang menuntut pecahan parsial rumit; pola penyelesaiannya ada pada Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi penerapan utama. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), latihan §7.4 tangen separuh. Pembanding: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §7.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengembalikan hasil ke x, sehingga jawaban tidak dalam peubah yang diminta.</p>

  </details>

  <details>
  <summary><h3>C. Kapan substitusi ini tidak perlu dipakai</h3></summary>


  <p><strong>Catatan:</strong> Sebelum memakai t = tan(x/2), periksa apakah substitusi langsung u = sin x, u = cos x, atau identitas sekawan sudah menyelesaikan integral lebih cepat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai kapan cara yang lebih sederhana sudah cukup, lalu memilih substitusi tangen separuh hanya sebagai pilihan terakhir.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk yang sudah tertangani substitusi biasa</li>
    <li>Bentuk yang tertangani identitas</li>
    <li>Contoh sin x cos x dan 1/(1 + cos x)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Substitusi tangen separuh selalu berhasil pada integran rasional trigonometri, tetapi pekerjaannya panjang. Bentuk yang sudah tertangani cara lain sebaiknya diselesaikan dengan cara itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa apakah substitusi biasa berlaku, lalu periksa identitas, kemudian pilih tangen separuh bila keduanya gagal, misalnya 1/(1 + cos x).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫sin x cos x dx = ½ sin²x + C cukup memakai substitusi u = sin x, dan ∫dx/(1 − sin x) = ∫(1 + sin x)/cos²x dx = tan x + sec x + C lebih singkat dengan sekawan daripada t = tan(x/2). Latihan: tentukan hasil ∫dx/(1 + sin²x) dengan t = tan x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak melarang pemakaian substitusi ini; yang dianjurkan adalah memilih cara paling murah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan menjadi patokan pemilihan. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), latihan §7.4 pemilihan cara trigonometri. Pembanding: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §7.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai tangen separuh pada bentuk sederhana, sehingga pekerjaan menjadi jauh lebih panjang tanpa manfaat.</p>

  </details>

  <details>
  <summary><h3>D. Bentuk yang memuat selisih kosinus di penyebut</h3></summary>


  <p><strong>Catatan:</strong> Pada penyebut berbentuk a − b cos x, substitusi t = tan(x/2) selalu menghasilkan bentuk kuadrat murni atau selisih kuadrat dalam t.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani integran dengan selisih di penyebut, lalu memakai substitusi tangen separuh tanpa terjebak bentuk tak terdefinisi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh 1/(1 − cos x)</li>
    <li>Penyederhanaan sebelum substitusi</li>
    <li>Pemeriksaan titik nol penyebut</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selisih kosinus di penyebut menuntut pemeriksaan titik nol sebelum substitusi. Setelah aman, substitusi tangen separuh berjalan seperti biasa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa titik nol penyebutnya, lalu sederhanakan bila mungkin, kemudian substitusikan, misalnya 1/(1 − cos x).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫dx/(1 − cos x) = −cot(x/2) + C. Latihan: kerjakan ∫dx/(1 − sin x).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bentuk berpenyebut jumlah dan selisih sekaligus; bentuk itu dipecah lebih dahulu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab B serta titik nol penyebut dari Buku 10 Bab 2. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), latihan §7.4 selisih kosinus. Pembanding: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §7.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mensubstitusikan tanpa memeriksa titik nol penyebut, sehingga hasilnya melampaui titik tak terdefinisi.</p>

  </details>

  <details>
  <summary><h3>E. Penyederhanaan integran rasional hasil substitusi</h3></summary>


  <p><strong>Catatan:</strong> Fungsi rasional dalam t hasil substitusi Weierstrass sering masih memerlukan pembagian panjang atau pecahan parsial sebelum diintegrasikan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyederhanakan integran rasional yang muncul, lalu memilih cara integrasi yang tepat untuknya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyederhanaan bentuk rasional dalam t</li>
    <li>Pemilihan antara pembagian dan pecahan parsial</li>
    <li>Contoh integran rasional berderajat sama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil substitusi sering berupa integran rasional dengan derajat pembilang dan penyebut sama. Pembagian polinomial atau pecahan parsial menyelesaikannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama sederhanakan bentuk rasionalnya, lalu pilih cara, kemudian integrasikan, misalnya bentuk berderajat sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada ∫dx/(2 + cos x), substitusi t = tan(x/2) memberi ∫2/(t² + 3) dt = (2/√3) arctan(tan(x/2)/√3) + C (berlaku pada (−π, π) dan perlu pemecahan bila melintasi x = ±π). Latihan: sederhanakan dan integrasikan bentuk (1 + t²)/(1 − t²) terhadap t.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pecahan parsial secara rinci; rinciannya ada pada Bab 8 sampai Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan menjadi jembatan ke Bab 8. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), latihan §7.4 penyederhanaan hasil tangen separuh. Pembanding: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §7.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengintegrasikan bentuk rasional tanpa menyederhanakan, sehingga bentuknya tidak termasuk bentuk dasar.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: titik tempat tangen separuh tidak terdefinisi</h3></summary>


  <p><strong>Catatan:</strong> Karena tan(x/2) tak terdefinisi di x = ±π (dan kelipatan ganjil π), selang integrasi yang memuat titik tersebut harus dipecah.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan titik yang harus dikecualikan pada substitusi tangen separuh, lalu menyatakan batasnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik x = π membuat t tidak terdefinisi</li>
    <li>Pemecahan selang pada titik itu</li>
    <li>Contoh integran yang memuat titik tersebut</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tangen separuh tidak terdefinisi di x = π dan kelipatannya. Bila selang integrasi memuat titik itu, selangnya harus dipecah atau hasilnya dinyatakan dengan catatan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa letak titik itu terhadap selang, lalu pecah selang bila perlu, kemudian catat batasnya, misalnya integran pada [0, 2π].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada ∫₀^{2π} dx/(2 + cos x), titik x = π membuat t = tan(x/2) tak terdefinisi sehingga selang dipecah menjadi [0, π) dan (π, 2π]; memakai simetri genap diperoleh 2∫₀^π dx/(2 + cos x) = 2π/√3. Latihan: tentukan seluruh titik pengecualian tan(x/2) pada [0, 3π].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penanganan melalui limit; bentuk itu menjadi bahan Buku 12.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 7 dan menjadi peringatan bagi Bab 19. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), latihan §7.4 titik pengecualian tangen separuh. Pembanding: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §7.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan titik pengecualian, sehingga hasilnya dilaporkan berlaku pada selang yang memuat titik itu.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Penguraian Pecahan Parsial dengan Faktor Linier</h2></summary>

<p><strong>Catatan:</strong> Bab ini menggarap integran rasional dengan penyebut berfaktor linear berbeda. Penguraian mengubah satu hasil bagi rumit menjadi beberapa hasil bagi sederhana.</p>

  <details>
  <summary><h3>A. Syarat derajat dan pemeriksaan awal</h3></summary>


  <p><strong>Catatan:</strong> Penguraian pecahan parsial mensyaratkan derajat pembilang strictly lebih kecil daripada derajat penyebut; jika tidak, lakukan pembagian panjang dahulu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa derajat pembilang dan penyebut sebelum menguraikan, lalu menentukan langkah pertama yang tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penguraian menuntut derajat pembilang lebih kecil</li>
    <li>Pembagian polinomial bila syarat tidak terpenuhi</li>
    <li>Contoh (x³ + x)/(x² − 1)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penguraian pecahan parsial hanya berlaku bila derajat pembilang lebih kecil daripada derajat penyebut. Bila tidak, pembagian polinomial dilakukan lebih dahulu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama bandingkan derajatnya, lalu bagi bila perlu, kemudian uraikan sisanya, misalnya (x³ + x)/(x² − 1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (x² + 1)/(x − 1) dibagi lebih dahulu menjadi x + 1 + 2/(x − 1). Latihan: periksa derajat (x³ + 1)/(x² + 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pembagian panjang secara rinci; langkahnya sama dengan pembagian polinomial biasa.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 1 Subbab A dan menjadi pemeriksaan wajib. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.4 syarat pecahan parsial. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §3.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menguraikan tanpa memeriksa derajat, sehingga bentuk penguraiannya tidak berlaku dan hasilnya salah.</p>

  </details>

  <details>
  <summary><h3>B. Bentuk penguraian untuk faktor linear berbeda</h3></summary>


  <p><strong>Catatan:</strong> Setiap faktor linear tak berulang (ax + b) pada penyebut menyumbang tepat satu suku pecahan A/(ax + b).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan bentuk penguraian dengan satu konstanta per faktor linear, lalu menentukan konstantanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk A/(x − a) + B/(x − b)</li>
    <li>Penentuan konstanta melalui substitusi titik nol faktor</li>
    <li>Contoh (3x + 5)/((x − 2)(x + 2))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap faktor linear berbeda menyumbang satu suku dengan satu konstanta. Konstanta ditentukan dengan menyamakan pembilang atau menyubstitusi titik nol faktor.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan bentuk penguraiannya, lalu samakan pembilang, kemudian tentukan konstantanya, misalnya (3x + 5)/((x − 2)(x + 2)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (3x + 5)/((x − 2)(x + 2)) = (11/4)/(x − 2) + (1/4)/(x + 2). Latihan: uraikan (x + 3)/((x − 1)(x + 1)).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas faktor linear yang jumlahnya banyak; polanya sama dengan satu konstanta per faktor.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi inti bab ini. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.4 faktor linear berbeda. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §3.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan konstanta yang sama untuk dua faktor berbeda, sehingga sistemnya tidak dapat diselesaikan.</p>

  </details>

  <details>
  <summary><h3>C. Mengintegrasikan hasil penguraian</h3></summary>


  <p><strong>Catatan:</strong> Integral setiap suku A/(ax + b) menghasilkan (A/a) ln|ax + b| + C dengan tanda nilai mutlak wajib dijaga.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengintegrasikan setiap suku hasil penguraian sebagai logaritma, lalu menyusun hasil akhirnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap suku linear menghasilkan logaritma</li>
    <li>Penggabungan hasil dengan konstanta</li>
    <li>Contoh integrasi hasil penguraian Subbab B</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap suku berbentuk A/(x − a) menghasilkan A ln|x − a|. Hasil akhirnya adalah jumlah logaritma dari semua faktor, dengan koefisien masing-masing.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama integrasikan setiap suku, lalu gabungkan hasilnya, kemudian periksa dengan penurunan, misalnya penguraian Subbab B.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫(3x + 5)/((x − 2)(x + 2)) dx = (11/4) ln|x − 2| + (1/4) ln|x + 2| + C. Latihan: integrasikan penguraian (x + 3)/((x − 1)(x + 1)).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penggabungan logaritma menjadi satu suku; bentuk terpisah biasanya lebih terbaca.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan Buku 09 Bab 9. Sumber: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §5.5 integrasi pecahan parsial. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §3.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan nilai mutlak pada argumen logaritma, sehingga hasilnya tidak sah untuk argumen negatif.</p>

  </details>

  <details>
  <summary><h3>D. Pemeriksaan hasil penguraian melalui nilai titik</h3></summary>


  <p><strong>Catatan:</strong> Substitusi akar-akar penyebut (metode tutup/Heaviside) menentukan konstanta faktor linear berbeda secara langsung tanpa sistem persamaan besar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa penguraian dengan menyubstitusi beberapa nilai x, lalu menunjukkan kesesuaian kedua ruas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi nilai uji pada kedua ruas</li>
    <li>Pemilihan nilai uji yang menghindari penyebut nol</li>
    <li>Contoh pemeriksaan pada penguraian Subbab B</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penguraian dapat diperiksa dengan menyubstitusi nilai x pada kedua ruas. Kesamaan hasilnya menandakan konstanta yang diperoleh benar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih nilai uji yang aman, lalu hitung kedua ruas, kemudian bandingkan hasilnya, misalnya x = 0 pada penguraian Subbab B.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada x = 0, ruas kiri (3x + 5)/((x − 2)(x + 2)) bernilai −5/4 dan ruas kanan juga −5/4. Latihan: periksa penguraian itu pada x = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan melalui turunan; cara itu tidak menolong karena yang diperiksa bentuk aljabarnya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan menjadi pemeriksaan murah. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.4 pemeriksaan penguraian. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §3.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih nilai uji yang membuat penyebut nol, sehingga pemeriksaan tidak dapat dijalankan.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: penyebut dengan faktor linear yang tidak tampak</h3></summary>


  <p><strong>Catatan:</strong> Penyebut kuadrat atau kubik wajib diperiksa diskriminan dan akar rasionalnya agar faktor linear tersembunyi tidak salah digolongkan sebagai tak tereduksi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memfaktorkan penyebut yang bentuknya belum tampak berfaktor, lalu melanjutkan penguraian dengan benar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemfaktoran penyebut kuadrat yang dapat difaktorkan</li>
    <li>Kesalahan menganggap penyebut tak terfaktorkan</li>
    <li>Contoh x² + x − 2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian penyebut kuadrat masih dapat difaktorkan atas bilangan real. Penguraian menuntut pemfaktoran itu dilakukan lebih dahulu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa diskriminan penyebutnya, lalu faktorkan bila mungkin, kemudian uraikan seperti biasa, misalnya x² + x − 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: karena x² + x − 2 = (x + 2)(x − 1), maka ∫dx/(x² + x − 2) = ∫[(1/3)/(x − 1) − (1/3)/(x + 2)] dx = (1/3) ln|(x − 1)/(x + 2)| + C. Latihan: integrasikan 1/(x² − 5x + 6).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penyebut dengan faktor tak rasional; bentuk itu di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 8 dan menjadi jembatan ke Bab 9. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.4 pemfaktoran penyebut. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §3.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap penyebut kuadrat selalu tak terfaktorkan, sehingga bentuk penguraiannya salah dari awal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Pecahan Parsial: Faktor Berulang dan Kuadrat Tak Tereduksi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menangani dua penyebut yang lebih rumit: faktor linear berulang dan faktor kuadrat yang tidak dapat difaktorkan. Bentuk penguraiannya berbeda, dan perbedaannya diturunkan dari aljabar.</p>

  <details>
  <summary><h3>A. Faktor linear berulang dan bentuk bertingkat</h3></summary>


  <p><strong>Catatan:</strong> Faktor linear berulang (ax + b)ᵏ memerlukan tepat k suku bertingkat dari pangkat 1 hingga pangkat k pada penguraiannya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan penguraian untuk faktor linear berulang, lalu menentukan konstanta setiap tingkat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk A/(x − a) + B/(x − a)²</li>
    <li>Jumlah suku sama dengan pangkat faktor</li>
    <li>Contoh 1/(x(x − 1)²)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor linear berulang menyumbang satu suku untuk setiap pangkatnya. Tanpa suku bertingkat itu, penguraian tidak dapat memenuhi semua kemungkinan pembilang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan suku untuk setiap tingkat, lalu samakan pembilang, kemudian tentukan konstantanya, misalnya 1/(x(x − 1)²).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1/(x(x − 1)²) = 1/x − 1/(x − 1) + 1/(x − 1)². Latihan: uraikan 1/(x²(x + 1)).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas faktor berulang berpangkat lebih dari tiga; polanya sama dan diulang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 8 Subbab B dan menjadi perluasan. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §3.4 faktor linear berulang. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan hanya satu suku untuk faktor berulang, sehingga sistemnya tidak memiliki cukup konstanta.</p>

  </details>

  <details>
  <summary><h3>B. Kuadrat tak tereduksi dan pembilang linear</h3></summary>


  <p><strong>Catatan:</strong> Faktor kuadrat tak tereduksi (ax² + bx + c) dengan diskriminan negatif menuntut pembilang linear (Ax + B) pada penguraian pecahan parsial.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan penguraian dengan pembilang linear untuk faktor kuadrat tak tereduksi, lalu menentukan konstantanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk (Bx + C)/(x² + bx + c)</li>
    <li>Syarat diskriminan negatif</li>
    <li>Contoh (2x + 1)/((x + 1)(x² + 4))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor kuadrat yang tidak dapat difaktorkan menyumbang satu suku dengan pembilang linear. Pembilang linear itu diperlukan karena pembilang konstanta tidak cukup umum.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa diskriminan penyebutnya, lalu tuliskan bentuk dengan pembilang linear, kemudian tentukan konstantanya, misalnya (x + 1)(x² + 4).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (2x + 1)/((x + 1)(x² + 4)) = A/(x + 1) + (Bx + C)/(x² + 4) memberi A = −1/5, B = 1/5, dan C = 9/5, sehingga hasilnya −(1/5)ln|x + 1| + (1/10)ln(x² + 4) + (9/10)arctan(x/2) + C. Latihan: tentukan konstanta penguraian 1/((x − 1)(x² + 1)).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas faktor kuadrat berulang; bentuk itu memerlukan suku bertingkat seperti Subbab A.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 8 Subbab A dan menjadi inti bab ini. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §3.4 kuadrat tak tereduksi. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai pembilang konstanta pada faktor kuadrat, sehingga penguraiannya tidak dapat memenuhi pembilang asli.</p>

  </details>

  <details>
  <summary><h3>C. Mengintegrasikan suku kuadrat melalui kuadrat sempurna</h3></summary>


  <p><strong>Catatan:</strong> Suku (Ax + B)/(x² + px + q) dipecah menjadi kelipatan turunan penyebut (menghasilkan ln) dan suku konstanta (menghasilkan arctan setelah pelengkapan kuadrat).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengintegrasikan suku kuadrat hasil penguraian dengan melengkapi kuadrat, lalu memakai bentuk arctangen dan logaritma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan menjadi bagian logaritma dan arctangen</li>
    <li>Kuadrat sempurna sebagai langkah wajib</li>
    <li>Contoh ∫(2x + 1)/(x² + 2x + 5) dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suku kuadrat menghasilkan dua bagian: logaritma dari turunan penyebut dan arctangen dari sisa konstanta. Kuadrat sempurna mempersiapkan bentuk arctangennya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pisahkan pembilangnya, lalu integrasikan bagian logaritma, kemudian lengkapi kuadrat untuk bagian arctangen, misalnya (2x + 1)/(x² + 2x + 5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada ∫(2x + 1)/(x² + 2x + 5) dx, tulis x² + 2x + 5 = (x + 1)² + 4 dan pecah pembilang 2x + 1 = (2x + 2) − 1, sehingga diperoleh ln(x² + 2x + 5) − ½ arctan((x + 1)/2) + C. Latihan: integrasikan (x + 3)/(x² + 4x + 8).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas faktor kuadrat berulang; bentuk itu memerlukan pengulangan cara yang sama.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan Buku 09 Bab 9 Subbab E. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §3.4 integrasi suku kuadrat. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengintegrasikan suku kuadrat sebagai logaritma seluruhnya, sehingga bagian arctangennya hilang.</p>

  </details>

  <details>
  <summary><h3>D. Penguraian dengan campuran faktor linear dan kuadrat</h3></summary>


  <p><strong>Catatan:</strong> Jumlah total konstanta tak tentu dalam penguraian campuran harus selalu sama dengan derajat total polinomial penyebut.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun penguraian yang memuat ketiga jenis faktor sekaligus, lalu menyelesaikan sistem konstantanya secara bertahap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan penentuan konstanta dari faktor termudah</li>
    <li>Pemeriksaan jumlah konstanta</li>
    <li>Contoh penyebut berfaktor linear dan kuadrat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penyebut campuran menuntut bentuk penguraian yang memuat semua jenis faktornya. Penentuan konstanta dimulai dari faktor termudah agar sistemnya menyusut bertahap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan bentuk lengkapnya, lalu tentukan konstanta dari faktor termudah, kemudian selesaikan sisanya, misalnya penyebut linear kali kuadrat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: penyebut (x − 1)(x² + 1) memerlukan satu konstanta A untuk faktor linear (x − 1) dan dua konstanta (Bx + C) untuk faktor kuadrat tak tereduksi (x² + 1) (total tiga konstanta sesuai derajat tiga); pada ∫(x² + 3)/((x − 1)(x² + 1)) dx diperoleh A = 2, B = −1, C = −1 sehingga hasilnya 2 ln|x − 1| − ½ ln(x² + 1) − arctan x + C. Latihan: uraikan dan integrasikan (x² + 2)/((x + 1)(x² + 9)).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penyelesaian sistem dengan matriks; cara substitusi sudah cukup untuk ukuran buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai C dan menjadi latihan terpadu. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §3.4 penyebut campuran. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan satu jenis faktor pada bentuk penguraian, sehingga jumlah konstanta tidak mencukupi.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: faktor kuadrat yang ternyata dapat difaktorkan</h3></summary>


  <p><strong>Catatan:</strong> Jika diskriminan b² − 4ac ≥ 0, faktor kuadrat dapat difaktorkan menjadi dua faktor linear real sehingga tidak boleh memakai pembilang Ax + B.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa diskriminan sebelum memakai bentuk kuadrat, lalu mengubah penguraian bila ternyata dapat difaktorkan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan diskriminan sebagai langkah wajib</li>
    <li>Akibat salah golongan faktor</li>
    <li>Contoh x² + x − 6</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor kuadrat yang diskriminannya tidak negatif sebenarnya terdiri atas dua faktor linear. Memakai bentuk kuadrat pada penyebut semacam itu menghasilkan penguraian yang sah tetapi jauh lebih panjang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung diskriminannya, lalu pilih bentuk yang sesuai, kemudian uraikan, misalnya x² + x − 6.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: karena x² + x − 6 = (x + 3)(x − 2) berdiskriminan Δ = 25 &gt; 0, maka ∫dx/(x² + x − 6) = (1/5) ln|(x − 2)/(x + 3)| + C (bukan bentuk arctan). Latihan: periksa diskriminan x² + 2x + 5 dan hitung ∫dx/(x² + 2x + 5).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penyebut berderajat lebih dari tiga; bentuk itu diurai bertahap dengan pola yang sama.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 9 dan menjadi peringatan bagi Bab 19. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §3.4 pemeriksaan diskriminan. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai bentuk kuadrat pada penyebut yang dapat difaktorkan, sehingga pekerjaan menjadi jauh lebih panjang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Pecahan Parsial: Pembagian Polinomial dan Derajat Pembilang</h2></summary>

<p><strong>Catatan:</strong> Bab ini menuntaskan keluarga integran rasional. Pembagian polinomial lebih dahulu, baru penguraian, dan setiap langkahnya diperiksa melalui derajat.</p>

  <details>
  <summary><h3>A. Pembagian panjang polinomial sebagai langkah pertama</h3></summary>


  <p><strong>Catatan:</strong> Bila deg(P) ≥ deg(Q), pembagian panjang P(x)/Q(x) = H(x) + R(x)/Q(x) menjamin sisa R(x) berderajat lebih kecil daripada Q(x).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membagi pembilang oleh penyebut sampai derajat sisanya lebih kecil, lalu menuliskan hasilnya sebagai jumlah polinomial dan sisa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil bagi dan sisa pada pembagian polinomial</li>
    <li>Penulisan sebagai polinomial ditambah pecahan sisa</li>
    <li>Contoh (x³ + 1)/(x² + 1)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembagian polinomial memisahkan bagian yang dapat diintegrasikan langsung dari bagian yang memerlukan penguraian. Syarat akhirnya adalah derajat sisa lebih kecil daripada derajat penyebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama bagi pembilang oleh penyebut, lalu tuliskan hasil sebagai polinomial ditambah sisa, kemudian uraikan sisanya, misalnya (x³ + 1)/(x² + 1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (x³ + 1)/(x² + 1) = x + (1 − x)/(x² + 1). Latihan: bagi (x³ + x² + 1)/(x + 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pembagian sintetik; cara itu hanya berlaku untuk pembagi linear.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 8 Subbab A dan menjadi langkah wajib. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.4 pembagian panjang. Pembanding: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §5.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menguraikan tanpa membagi lebih dahulu, sehingga derajat pembilang masih terlalu besar dan sistemnya tidak konsisten.</p>

  </details>

  <details>
  <summary><h3>B. Mengintegrasikan bagian polinomial dan sisa</h3></summary>


  <p><strong>Catatan:</strong> Bagian hasil bagi H(x) diintegrasikan langsung sebagai polinomial, sedangkan R(x)/Q(x) diuraikan dengan pecahan parsial.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengintegrasikan kedua bagian hasil pembagian, lalu menyusun hasil akhirnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bagian polinomial diintegrasikan dengan aturan pangkat</li>
    <li>Sisa diintegrasikan setelah penguraian</li>
    <li>Contoh integrasi hasil Subbab A</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bagian polinomial hasil pembagian diintegrasikan langsung, sedangkan bagian sisa memerlukan penguraian. Hasilnya adalah gabungan kedua cara itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama integrasikan polinomialnya, lalu uraikan sisanya, kemudian gabungkan hasilnya, misalnya x + (1 − x)/(x² + 1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫(x³ + 1)/(x² + 1) dx = x²/2 + arctan x − ½ ln(x² + 1) + C. Latihan: kerjakan ∫(x³ + x² + 1)/(x + 1) dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas istilah yang muncul dari sisa berderajat nol; bentuk itu sudah termasuk bentuk dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Bab 9 Subbab C. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.4 integrasi hasil pembagian. Pembanding: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §5.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan bagian polinomial setelah menguraikan sisanya, sehingga hasilnya kehilangan sebagian suku.</p>

  </details>

  <details>
  <summary><h3>C. Pemeriksaan derajat pada setiap tahap</h3></summary>


  <p><strong>Catatan:</strong> Pemeriksaan derajat memastikan deg(R) < deg(Q) sebelum menulis konstanta pecahan parsial agar sistem persamaan tidak inkonsisten.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa derajat pada setiap tahap penguraian, lalu menunjukkan kesalahan yang tertangkap oleh pemeriksaan itu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Derajat sisa harus lebih kecil daripada penyebut</li>
    <li>Jumlah konstanta harus sama dengan derajat penyebut</li>
    <li>Contoh pemeriksaan pada penyebut berderajat tiga</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan derajat menangkap banyak kekeliruan pada pecahan parsial. Jumlah konstanta yang diperoleh harus sama dengan derajat penyebutnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung derajat penyebut, lalu hitung jumlah konstanta, kemudian bandingkan keduanya, misalnya penyebut berderajat tiga memerlukan tiga konstanta.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada ∫(x³ + 1)/(x² − 1) dx, pembagian panjang memberi x + (x + 1)/(x² − 1) dengan deg(R) = 1 &lt; deg(Q) = 2, lalu penyederhanaan menghasilkan ∫(x + 1/(x − 1)) dx = ½x² + ln|x − 1| + C (x ≠ ±1); penyebut berderajat tiga selalu memerlukan tepat tiga konstanta sebelum penyederhanaan. Latihan: periksa derajat sisa pada (x⁴ + 2)/(x² − 4).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan melalui nilai uji; cara itu sudah dipakai pada Bab 8 Subbab D.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi pemeriksaan cepat. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.4 pemeriksaan derajat. Pembanding: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §5.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan satu konstanta sehingga sistemnya memiliki lebih sedikit persamaan daripada peubah.</p>

  </details>

  <details>
  <summary><h3>D. Bentuk yang memerlukan dua kali pembagian</h3></summary>


  <p><strong>Catatan:</strong> Penulisan polinomial dengan suku hilang (koefisien nol) wajib disisipkan 0xᵏ saat pembagian panjang agar posisi derajat tidak bergeser.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani integran yang memerlukan pembagian lebih dari sekali karena penyebutnya berderajat jauh lebih rendah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagian berulang sampai derajat sisa memadai</li>
    <li>Pemeriksaan hasil bagi setiap tahap</li>
    <li>Contoh (x⁴ + 1)/(x² + 1)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penyebut berderajat jauh lebih rendah menuntut pembagian berulang. Setiap tahap menurunkan derajat sebesar derajat penyebutnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama bagi sekali, lalu periksa derajat sisanya, kemudian ulangi bila perlu, misalnya (x⁴ + 1)/(x² + 1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (x⁴ + 1)/(x² + 1) = x² − 1 + 2/(x² + 1). Latihan: bagi (x⁴ + x)/(x² + 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penyebut berderajat satu dengan pembilang berderajat sangat tinggi; polanya sama.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi perluasan. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.4 pembagian berulang. Pembanding: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §5.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti setelah satu kali pembagian, padahal derajat sisanya masih terlalu besar.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: penyebut berderajat tinggi dengan faktor kuadrat berkoefisien irasional</h3></summary>

  <p><strong>Catatan:</strong> Setiap polinomial berderajat ≥ 3 dapat difaktorkan atas bilangan real, namun faktor kuadratnya dapat memuat koefisien irasional.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan polinomial tak tereduksi atas bilangan rasional dari ketidakmampuan pemfaktoran real, lalu memfaktorkan bentuk kuartik sederhana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Teorema Dasar Aljabar atas bilangan real: faktor linear dan kuadrat tak tereduksi</li>
    <li>Pemfaktoran kuartik dengan menambah dan mengurangkan suku kuadrat</li>
    <li>Contoh x⁴ + 1 dan x⁴ + 4</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Atas ℝ, setiap polinomial berderajat n ≥ 3 terurai menjadi faktor linear (x − r) dan/atau faktor kuadrat tak tereduksi ax² + bx + c (b² − 4ac &lt; 0), walaupun koefisiennya dapat berupa bilangan irasional.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama lengkapi kuadrat pada x⁴ + a⁴ dengan menambah dan mengurangi 2a²x², lalu faktorkan sebagai selisih kuadrat, kemudian uraikan pecahan parsialnya bila diperlukan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: x⁴ + 1 = (x² + 1)² − (√2 x)² = (x² + √2 x + 1)(x² − √2 x + 1), sehingga tetap terfaktorkan atas ℝ meskipun tidak terfaktorkan atas ℚ. Latihan: faktorkan x⁴ + 4 = (x² + 2)² − (2x)² menjadi dua faktor kuadrat tak tereduksi.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menghitung integral lengkap pecahan parsial berkoefisien irasional; pengerjaan panjangnya diserahkan ke perangkat lunak sistem aljabar komputer (CAS) di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 10 dan meluruskan batas pemfaktoran pecahan parsial. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.4 faktor kuadrat tak tereduksi. Pembanding: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §5.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan polinomial berderajat ≥ 3 seperti x⁴ + 1 tidak dapat difaktorkan atas bilangan real hanya karena tidak memiliki akar real.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Substitusi Trigonometri untuk Bentuk a² − x²</h2></summary>

<p><strong>Catatan:</strong> Bab ini membuka keluarga substitusi trigonometri dengan bentuk yang paling sering muncul. Identitas Pythagoras menghapus akar, dan segitiga bantu mengembalikan hasil ke peubah asal.</p>

  <details>
  <summary><h3>A. Gagasan substitusi sinus dan penghapusan akar</h3></summary>


  <p><strong>Catatan:</strong> Substitusi x = a sin θ mengubah √(a² − x²) menjadi a cos θ dengan syarat −π/2 ≤ θ ≤ π/2 agar cos θ ≥ 0.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa x = a sin θ menghapus akar a² − x², lalu menjalankan penggantiannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas 1 − sin²θ = cos²θ</li>
    <li>Batas θ yang membuat kosinus tak negatif</li>
    <li>Contoh √(4 − x²) dengan x = 2 sin θ</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Substitusi sinus mengubah a² − x² menjadi a² cos²θ sehingga akarnya hilang. Batas θ dipilih agar kosinusnya tak negatif sehingga akarnya dapat dibuka tanpa nilai mutlak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tetapkan x = a sin θ, lalu ganti seluruh integran, kemudian sederhanakan akarnya, misalnya √(4 − x²) menjadi 2 cos θ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan x = 2 sin θ, bentuk √(4 − x²) menjadi 2 cos θ. Latihan: ubah √(9 − x²) dengan substitusi yang sesuai.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas batas θ secara formal; batas itu dipilih agar substitusinya dapat dibalik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 6 Subbab C dan Buku 09 Bab 7 Subbab A. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.3 substitusi sinus. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §3.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai identitas dengan tanda yang salah, sehingga akarnya tidak hilang atau berubah tanda.</p>

  </details>

  <details>
  <summary><h3>B. Mengintegrasikan hasil substitusi</h3></summary>


  <p><strong>Catatan:</strong> Diferensial dx = a cos θ dθ wajib ikut disubstitusikan dan sering menghasilkan pangkat genap cos θ atau tan² θ.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengintegrasikan integran trigonometri hasil substitusi, lalu menyusun hasil antara dalam θ.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integran hasil substitusi berupa pangkat trigonometri</li>
    <li>Penggunaan identitas sudut ganda bila perlu</li>
    <li>Contoh ∫√(4 − x²) dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setelah akar hilang, integran menjadi bentuk trigonometri yang diselesaikan dengan cara Bab 5. Hasil antara dinyatakan dalam θ sebelum dikembalikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama integrasikan dalam θ, lalu sederhanakan hasilnya, kemudian siapkan pengembalian ke x, misalnya ∫√(4 − x²) dx.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫√(4 − x²) dx = 2θ + sin 2θ + C dalam bentuk antara. Latihan: kerjakan ∫√(9 − x²) dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bentuk pangkat ganjil hasil substitusi; polanya sama dengan Bab 5 Subbab A.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Bab 5 Subbab B. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §7.4 integrasi hasil substitusi sinus. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §3.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengintegrasikan dalam θ tetapi mencampur peubah x di tengah jalan, sehingga hasilnya tidak konsisten.</p>

  </details>

  <details>
  <summary><h3>C. Mengembalikan hasil melalui segitiga bantu</h3></summary>


  <p><strong>Catatan:</strong> Segitiga siku-siku bantu dari sin θ = x/a dan sisi samping √(a² − x²) mengembalikan seluruh fungsi trigonometri θ ke dalam x.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengembalikan hasil dari θ ke x dengan segitiga bantu, lalu menuliskan hasil akhirnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Segitiga bantu dengan sisi a, x, dan akar</li>
    <li>Pengembalian sin θ, cos θ, dan θ sendiri</li>
    <li>Contoh pengembalian pada √(4 − x²)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Segitiga bantu menampilkan hubungan antara θ dan x sehingga setiap fungsi trigonometri dapat ditulis ulang dalam x. Sudut θ sendiri dikembalikan melalui fungsi inversnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama gambar segitiga dengan sisi yang sesuai, lalu baca nilai setiap fungsi, kemudian ganti ke x, misalnya sin θ = x/2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada x = 2 sin θ, berlaku sin θ = x/2 dan cos θ = √(4 − x²)/2. Latihan: kembalikan hasil untuk substitusi x = 3 sin θ.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pengembalian tanpa segitiga melalui identitas; kedua cara sah dan hasilnya sama.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan menjadi langkah penutup. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.3 segitiga bantu. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §3.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengembalikan θ sebagai x tanpa fungsi invers, sehingga hasilnya tidak berdimensi sama.</p>

  </details>

  <details>
  <summary><h3>D. Bentuk dengan batas pada integral tentu</h3></summary>


  <p><strong>Catatan:</strong> Pada integral tentu, mengubah batas x ke θ menghindarkan langkah menggambar segitiga balik, asalkan selang θ tetap monoton.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengganti batas ke θ pada integral tentu, lalu menilai hasilnya tanpa kembali ke x.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggantian batas ke nilai θ</li>
    <li>Penilaian langsung dalam θ</li>
    <li>Contoh ∫₀² √(4 − x²) dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada integral tentu, batas dapat diganti ke θ sehingga penilaian dilakukan tanpa pengembalian. Cara ini menghemat langkah dan mengurangi peluang keliru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan batas θ dari batas x, lalu integrasikan dalam θ, kemudian nilai di batas θ itu, misalnya ∫₀² √(4 − x²) dx.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫₀² √(4 − x²) dx = π, yaitu luas seperempat lingkaran berjari-jari 2. Latihan: hitung ∫₀¹ √(1 − x²) dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penafsiran geometri hasilnya; penafsiran itu menjadi bahan Buku 13 Bab 1.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan Buku 10 Bab 10. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.3 batas pada substitusi trigonometri. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §3.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar batas θ tanpa menghitungnya dari batas x, sehingga hasilnya tidak sesuai selang asli.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: batas θ yang membuat substitusi tidak dapat dibalik</h3></summary>


  <p><strong>Catatan:</strong> Pemilihan θ di luar selang [−π/2, π/2] membuat cos θ dapat bernilai negatif sehingga √(a² − x²) = a|cos θ| bukan a cos θ.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan batas θ yang sah, lalu menjelaskan akibat pemilihan batas yang salah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat sinus dapat dibalik pada selang terbatas</li>
    <li>Akibat tanda akar yang salah</li>
    <li>Contoh x = 2 sin θ pada selang luas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Substitusi sinus hanya dapat dibalik pada selang tempat sinus monoton. Di luar selang itu, tanda akar dapat tertukar dan hasilnya menjadi keliru walaupun langkah aljabarnya benar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tetapkan batas θ yang membuat sinus monoton, lalu periksa tanda kosinusnya, kemudian integrasikan, misalnya θ pada selang tertutup yang sempit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada x = 2 sin θ, jika dipilih θ = 3π/4 (di luar [−π/2, π/2]), maka x = √2 tetapi 2 cos(3π/4) = −√2 padahal √(4 − x²) = +√2; membatasi −π/2 ≤ θ ≤ π/2 menjamin √(4 − x²) = 2 cos θ ≥ 0. Latihan: tentukan batas θ yang sah untuk x = 3 sin θ.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pembalikan melalui fungsi invers pada selang lain; bentuk itu memerlukan pemecahan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 11 dan menjadi peringatan bagi Bab 19. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.3 batas sah substitusi sinus. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §3.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan batas θ, sehingga tanda akar menjadi salah pada sebagian hasil.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Substitusi Trigonometri untuk Bentuk x² ± a²</h2></summary>

<p><strong>Catatan:</strong> Bab ini melengkapi keluarga substitusi trigonometri dengan bentuk yang memuat tanda tambah dan tanda kurang di dalam akar. Pemilihan substitusinya bergantung pada tanda itu.</p>

  <details>
  <summary><h3>A. Bentuk x² + a² dan substitusi tangen</h3></summary>


  <p><strong>Catatan:</strong> Untuk bentuk x² + a², substitusi x = a tan θ dengan −π/2 < θ < π/2 mengubah x² + a² menjadi a² sec² θ dan dx = a sec² θ dθ.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai substitusi tangen untuk menghapus akar x² + a², lalu melanjutkan integrasinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas 1 + tan²θ = sec²θ</li>
    <li>Penghapusan akar melalui sekan</li>
    <li>Contoh √(x² + 4) dengan x = 2 tan θ</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Substitusi tangen mengubah x² + a² menjadi a² sec²θ sehingga akarnya hilang. Hasil integrasinya berupa keluarga pangkat sekan yang diselesaikan dengan integrasi parsial pada Bab 4 atau rumus reduksi pada Bab 17.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tetapkan x = a tan θ, lalu ganti integran, kemudian sederhanakan akarnya, misalnya √(x² + 4) menjadi 2 sec θ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan x = 2 tan θ, bentuk √(x² + 4) menjadi 2 sec θ. Latihan: ubah √(x² + 9) dengan substitusi yang sesuai.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penurunan rumus pangkat sekan yang lebih tinggi; bentuk itu menggunakan integrasi parsial pada Bab 4 dan rumus reduksi pada Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 11 Subbab A dan terhubung ke Bab 4 serta Bab 17. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §3.3 substitusi tangen. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai substitusi sinus pada bentuk bertanda tambah, sehingga akarnya tidak terhapus.</p>

  </details>

  <details>
  <summary><h3>B. Bentuk x² − a² dan substitusi sekan</h3></summary>


  <p><strong>Catatan:</strong> Untuk bentuk x² − a², substitusi x = a sec θ mengubah √(x² − a²) menjadi a tan θ dengan pembatasan kuadran I untuk x ≥ a dan kuadran III untuk x ≤ −a.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai substitusi sekan untuk menghapus akar x² − a², lalu menyebutkan batas θ yang diperlukan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas sec²θ − 1 = tan²θ</li>
    <li>Batas θ yang membuat tangen tak negatif</li>
    <li>Contoh √(x² − 9) dengan x = 3 sec θ</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Substitusi sekan mengubah x² − a² menjadi a² tan²θ. Batas θ harus dipilih agar tangennya tak negatif sehingga akarnya dapat dibuka.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tetapkan x = a sec θ, lalu ganti integran, kemudian periksa tanda akarnya, misalnya √(x² − 9) menjadi 3 tan θ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan x = 3 sec θ, bentuk √(x² − 9) menjadi 3 tan θ. Latihan: ubah √(x² − 1) dengan substitusi yang sesuai.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas daerah x negatif; pada daerah itu batas θ berubah dan tandanya menyesuaikan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Bab 11 Subbab A. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §3.3 substitusi sekan. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai substitusi tangen pada bentuk selisih kuadrat, sehingga akarnya tidak terhapus.</p>

  </details>

  <details>
  <summary><h3>C. Mengembalikan hasil melalui segitiga bantu</h3></summary>


  <p><strong>Catatan:</strong> Segitiga bantu untuk x = a tan θ dan x = a sec θ memastikan rasio sin θ, cos θ, dan tan θ kembali ke x dengan tanda konsisten.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengembalikan hasil substitusi tangen dan sekan ke peubah asal melalui segitiga bantu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Segitiga untuk tangen dan untuk sekan</li>
    <li>Pengembalian θ melalui fungsi invers</li>
    <li>Contoh pengembalian pada √(x² + 4)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Segitiga bantu menampilkan hubungan antara θ dan x untuk kedua substitusi. Setiap fungsi trigonometri ditulis ulang dalam x, dan θ dikembalikan melalui fungsi inversnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama gambar segitiga yang sesuai, lalu baca nilai fungsinya, kemudian ganti ke x, misalnya tan θ = x/2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada x = 2 tan θ, berlaku tan θ = x/2 dan sec θ = √(x² + 4)/2. Latihan: kembalikan hasil untuk x = 3 sec θ.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pengembalian melalui identitas tanpa gambar; kedua cara sah dan setara.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan B dan menjadi langkah penutup. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §3.3 segitiga bantu bentuk tambah kurang. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar sisi segitiga bantu, sehingga nilai fungsi trigonometrinya menjadi kebalikan dari yang benar.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan tiga substitusi trigonometri</h3></summary>


  <p><strong>Catatan:</strong> Tanda di dalam bentuk kuadrat menentukan substitusi: a² − x² memakai sinus, x² + a² memakai tangen, dan x² − a² memakai sekan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih substitusi yang tepat untuk ketiga bentuk akar, lalu menjelaskan dasar pemilihannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sinus untuk a² − x², tangen untuk x² + a², sekan untuk x² − a²</li>
    <li>Pemeriksaan tanda di dalam akar sebagai penentu</li>
    <li>Contoh tiga bentuk yang mirip</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketiga substitusi trigonometri dipilih berdasarkan tanda dan susunan suku di dalam akar. Salah memilih substitusi membuat akarnya tidak terhapus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa bentuk di dalam akar, lalu pilih substitusi yang sesuai, kemudian lanjutkan seperti biasa, misalnya √(a² − x²) memakai sinus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫dx/√(4 − x²) = arcsin(x/2) + C (pakai x = 2 sin θ), ∫dx/(x² + 4) = ½ arctan(x/2) + C (pakai x = 2 tan θ), dan ∫dx/(x√(x² − 4)) = ½ arcsec(|x|/2) + C (pakai x = 2 sec θ). Latihan: hitung ∫dx/√(25 − x²).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bentuk akar dengan koefisien pada x²; bentuk itu disesuaikan lebih dahulu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan B serta Bab 11 Subbab A. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §3.3 pemilihan substitusi. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih substitusi hanya dari kemiripan bentuk akar tanpa memeriksa tandanya.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: koefisien pada suku kuadrat</h3></summary>


  <p><strong>Catatan:</strong> Jika koefisien x² adalah k² ≠ 1, faktorkan k atau tetapkan kx = a sin/tan/sec θ agar bentuk baku a² ± u² tercapai.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyesuaikan substitusi ketika suku kuadratnya berkoefisien, lalu melanjutkan integrasinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penulisan 4x² + 9 sebagai (2x)² + 3²</li>
    <li>Penyesuaian peubah bantu</li>
    <li>Contoh ∫dx/√(4x² + 9)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien pada suku kuadrat mengubah panjang sisi dalam substitusi. Penulisan sebagai kuadrat lengkap memperlihatkan bentuk bakunya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan suku kuadrat sebagai bentuk baku, lalu tetapkan substitusi dengan koefisien yang benar, kemudian integrasikan, misalnya 4x² + 9.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫dx/√(4x² + 9) = ½ ln(2x + √(4x² + 9)) + C. Latihan: kerjakan ∫dx/√(9x² + 16).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas koefisien yang tidak berbentuk kuadrat sempurna; bentuk itu ditulis ulang lebih dahulu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 12 dan menjadi peringatan bagi Bab 19. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §3.3 koefisien suku kuadrat. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan koefisien pada suku kuadrat, sehingga substitusi yang dipakai tidak menghapus akar.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Rasionalisasi dan Bentuk Akar Kubik</h2></summary>

<p><strong>Catatan:</strong> Bab ini menggarap integran yang memuat akar tetapi tidak termasuk keluarga kuadrat. Rasionalisasi dan substitusi pangkat menjadi dua alat utamanya.</p>

  <details>
  <summary><h3>A. Rasionalisasi bentuk sekawan sederhana</h3></summary>


  <p><strong>Catatan:</strong> Mengalikan pembilang dan penyebut dengan bentuk sekawan akar kuadrat memindahkan atau menghilangkan akar dari penyebut.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merasionalkan integran dengan bentuk sekawan, lalu mengintegrasikan hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perkalian dengan sekawan pembilang atau penyebut</li>
    <li>Penghapusan selisih dua bentuk akar di penyebut</li>
    <li>Contoh ∫dx/(√(2x + 3) − √(2x − 1))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasionalisasi menghilangkan akar dari pembilang atau penyebut dengan memakai bentuk sekawannya. Setelah itu integran menjadi bentuk rasional atau pangkat yang mudah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan bagian yang memuat akar, lalu kalikan pembilang dan penyebut dengan sekawannya, kemudian sederhanakan penyebutnya, misalnya 1/(√(2x + 3) − √(2x − 1)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan mengalikan pembilang dan penyebut oleh sekawan (√(2x + 3) + √(2x − 1)), diperoleh ∫dx/(√(2x + 3) − √(2x − 1)) = ¼∫(√(2x + 3) + √(2x − 1)) dx = (1/12)[(2x + 3)^(3/2) + (2x − 1)^(3/2)] + C (berlaku untuk x ≥ ½). Latihan: kerjakan ∫dx/(√(x + 2) + √x).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sekawan yang melibatkan akar pangkat tiga; bentuk itu dibahas pada Subbab C.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 2 Subbab C dan menjadi alat pertama bab ini. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.4 rasionalisasi. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §1.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan hanya pembilang dengan sekawan, sehingga nilai integran berubah.</p>

  </details>

  <details>
  <summary><h3>B. Substitusi untuk akar pangkat tiga sederhana</h3></summary>


  <p><strong>Catatan:</strong> Untuk akar pangkat tiga ³√(ax + b), substitusi u = ³√(ax + b) mengubah akar menjadi u dan dx = (3u²/a) du.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghapus akar pangkat tiga melalui substitusi pangkat, lalu mengintegrasikan bentuk hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penetapan u sebagai akar pangkat tiga</li>
    <li>Penyelesaian x dalam u</li>
    <li>Contoh ∫∛x dx dan ∫dx/(1 + ∛x)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Akar pangkat tiga dihapus dengan menetapkan peubah bantu sama dengan akar itu. Sisa peubah dinyatakan melalui pangkat tiga peubah bantu tersebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tetapkan u sebagai akarnya, lalu selesaikan x = u³, kemudian ganti seluruh integran, misalnya u = ∛x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan u = ∛x (x = u³, dx = 3u² du), ∫dx/(1 + ∛x) = ∫3u²/(1 + u) du = (3/2)x^{2/3} − 3∛x + 3 ln|1 + ∛x| + C. Latihan: kerjakan ∫∛(x + 1) dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas akar berpangkat lebih tinggi dari tiga; polanya sama dengan substitusi pangkat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 2 Subbab A dan menjadi perluasan. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.4 akar pangkat tiga. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §1.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti akar tanpa menyelesaikan x dalam u, sehingga sisa peubah tidak dapat dihilangkan.</p>

  </details>

  <details>
  <summary><h3>C. Bentuk yang memuat dua akar berbeda</h3></summary>


  <p><strong>Catatan:</strong> Bila muncul dua akar berbeda x^{1/p} dan x^{1/q}, gunakan u = x^{1/k} dengan k = KPK(p, q) agar seluruh pangkat menjadi bilangan bulat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatukan dua akar berbeda dengan substitusi pangkat bersama, lalu mengintegrasikan bentuk hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelipatan pangkat bersama sebagai peubah bantu</li>
    <li>Contoh √x dan ∛x pada satu integran</li>
    <li>Pemeriksaan bahwa semua akar hilang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua akar dengan pangkat berbeda disatukan melalui peubah bantu berpangkat kelipatan bersama. Setelah itu semua akar berubah menjadi pangkat bulat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama cari kelipatan pangkat bersama, lalu tetapkan substitusinya, kemudian ganti seluruh akar, misalnya u = x^{1/6}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada ∫dx/(√x + ∛x), substitusi u = x^{1/6} (dx = 6u⁵ du) memberi 6∫u³/(u + 1) du = 2√x − 3∛x + 6x^{1/6} − 6 ln|x^{1/6} + 1| + C. Latihan: tentukan substitusi dan ubah bentuk ∫dx/(x^{1/2} − x^{1/4}) ke peubah u.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas lebih dari dua akar berbeda; kelipatan bersama tetap dapat dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan Bab 2 Subbab B. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.4 dua akar berbeda. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §1.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai kelipatan pangkat yang tidak mencakup kedua akar, sehingga salah satu akar masih tertinggal.</p>

  </details>

  <details>
  <summary><h3>D. Pemeriksaan hasil melalui penurunan</h3></summary>


  <p><strong>Catatan:</strong> Penurunan hasil rasionalisasi sering memerlukan penyamaan penyebut dan penyederhanaan bentuk akar untuk membuktikan kesamaan dengan integran awal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa hasil integrasi bentuk berakar melalui penurunan, lalu menunjukkan kesesuaiannya dengan integran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan dengan aturan rantai pada bentuk berakar</li>
    <li>Kesalahan yang tertangkap oleh pemeriksaan</li>
    <li>Contoh pemeriksaan pada hasil Subbab A</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil integrasi bentuk berakar dapat diperiksa dengan menurunkannya. Aturan rantai akan memunculkan kembali akar dan penyebut yang sesuai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama turunkan hasilnya, lalu sederhanakan, kemudian bandingkan dengan integran, misalnya hasil Subbab A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hasil (1/12)[(2x + 3)^(3/2) + (2x − 1)^(3/2)] diturunkan dengan aturan rantai menghasilkan ¼[√(2x + 3) + √(2x − 1)], yang setelah dikalikan (√(2x + 3) − √(2x − 1))/(√(2x + 3) − √(2x − 1)) menjadi 1/(√(2x + 3) − √(2x − 1)) untuk x ≥ ½. Latihan: periksa hasil ∫∛(x + 1) dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan numerik; cara itu sudah dipakai pada Buku 09 Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai C dan menjadi penutup rangkaian. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.4 pemeriksaan hasil bentuk berakar. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §1.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa hasil tanpa aturan rantai, sehingga faktor turunan akar tidak ikut diperiksa.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: bentuk berakar yang tidak tertutup</h3></summary>


  <p><strong>Catatan:</strong> Rasionalisasi tidak menutup integran berakar polinomial berderajat ≥ 3 seperti √(1 + x³), yang umumnya mengarah ke integral eliptik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali bentuk berakar yang tetap tidak tertutup setelah rasionalisasi, lalu memilih jalan lain.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh √(1 + x³) dan √(sin x)</li>
    <li>Rasionalisasi tidak menolong pada akar tak linear</li>
    <li>Pilihan: numerik atau deret</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasionalisasi dan substitusi pangkat hanya menolong pada akar yang berbentuk pangkat atau linear. Akar dari fungsi yang lebih rumit tetap tidak tertutup.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa bentuk di dalam akar, lalu periksa apakah substitusi pangkat berlaku, kemudian pilih jalan lain, misalnya √(1 + x³).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada ∫√(1 + x³) dx, substitusi u = √(1 + x³) menyisakan dx = 2u du/(3(u² − 1)^{2/3}) yang tetap tak rasional (dan ∫√(sin x) dx juga non-elementer), sedangkan ∫dx/√(1 + x²) = ln|x + √(1 + x²)| + C tertutup lewat x = tan θ. Latihan: hitung ∫x²√(1 + x³) dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas integral eliptik; bentuk itu di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 13 dan menjadi peringatan bagi Bab 14 dan Bab 19. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.4 batas rasionalisasi. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §1.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan rasionalisasi pada akar tak linear, sehingga pekerjaan berlangsung tanpa hasil.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Strategi Memilih Teknik Integrasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyusun hierarki pemilihan teknik. Teknik yang sudah dibahas tidak dipakai sembarang, melainkan dipilih berdasarkan bentuk integran dan biaya pekerjaannya.</p>

  <details>
  <summary><h3>A. Hierarki: sederhanakan, substitusi, parsial, baru khusus</h3></summary>


  <p><strong>Catatan:</strong> Urutan strategi dimulai dari penyederhanaan aljabar, lalu substitusi u, baru beralih ke integrasi parsial atau teknik khusus bila langkah awal gagal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan hierarki pemilihan teknik pada integran yang belum dikenal, lalu menjelaskan alasan setiap langkah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan empat tingkat pemilihan</li>
    <li>Alasan menunda teknik khusus</li>
    <li>Contoh 2x/(x² + 1) dan x sec²x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hierarki pemilihan menyusun teknik dari yang paling murah ke yang paling mahal. Teknik khusus baru dipakai setelah tingkat sebelumnya gagal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama sederhanakan integrannya, lalu coba substitusi, kemudian parsial, baru teknik khusus, misalnya 2x/(x² + 1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫2x/(x² + 1) dx = ln(x² + 1) + C selesai di tingkat substitusi u = x² + 1, sedangkan ∫x sec²x dx = x tan x + ln|cos x| + C memerlukan tingkat parsial (u = x, dv = sec²x dx). Latihan: hitung ∫x²/(x³ + 1) dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan melalui perangkat lunak; hierarki ini dipakai untuk perhitungan tangan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 1 sampai Bab 13. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.5 hierarki pemilihan. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §3.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Melompat ke teknik khusus, sehingga pekerjaan menjadi panjang padahal substitusi biasa sudah cukup.</p>

  </details>

  <details>
  <summary><h3>B. Mengenali bentuk dasar yang sudah selesai</h3></summary>


  <p><strong>Catatan:</strong> Memeriksa bentuk baku antiturunan sejak awal mencegah pengerjaan substitusi atau parsial yang tidak diperlukan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilah integran yang langsung termasuk bentuk dasar, lalu menyelesaikannya tanpa teknik tambahan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk pangkat, eksponen, dan trigonometri dasar</li>
    <li>Bahaya mencari teknik pada bentuk yang sudah selesai</li>
    <li>Contoh ∫x³ dx dan ∫cos x dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian integran sudah termasuk bentuk dasar dan tidak memerlukan teknik khusus. Menambahkan teknik pada bentuk semacam itu hanya memperpanjang pekerjaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa bentuk dasarnya, lalu integrasikan langsung, kemudian periksa hasilnya, misalnya x³ dan cos x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫x³ dx = x⁴/4 + C selesai langsung lewat aturan pangkat, dan ∫cos x dx = sin x + C selesai lewat bentuk dasar trigonometri. Latihan: tuliskan hasil baku ∫(1/x) dx beserta tanda nilai mutlaknya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas integran yang tampak rumit tetapi sebenarnya bentuk dasar setelah disederhanakan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi pemeriksaan pertama. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.5 pemeriksaan bentuk dasar. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §3.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai parsial pada bentuk dasar, sehingga hasilnya benar tetapi jalannya tidak efisien.</p>

  </details>

  <details>
  <summary><h3>C. Membedakan integran yang menuntut beberapa teknik</h3></summary>


  <p><strong>Catatan:</strong> Banyak integran memerlukan dua teknik berurutan, seperti substitusi untuk merapikan argumen lalu parsial atau pembagian aljabar pada hasilnya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali integran yang menuntut lebih dari satu teknik, lalu menyusun urutan pemakaiannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh x arctan x dan ln x/x²</li>
    <li>Urutan teknik pada satu integran</li>
    <li>Pemeriksaan di antara langkah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian integran menuntut dua teknik berurutan. Urutan pemakaiannya menentukan panjang pekerjaan, dan pemeriksaan di antara langkah mencegah kesalahan menumpuk.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan teknik pertama, lalu periksa hasil antara, kemudian terapkan teknik kedua, misalnya x arctan x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada ∫x arctan x dx, parsial (u = arctan x, dv = x dx) memberi ½x² arctan x − ½∫x²/(x² + 1) dx, lalu pembagian aljabar x²/(x² + 1) = 1 − 1/(x² + 1) (bukan pecahan parsial karena x² + 1 tak tereduksi) menghasilkan ½(x² + 1) arctan x − ½x + C; contoh dua teknik lain ialah ∫e^{√x} dx = 2(√x − 1)e^{√x} + C (substitusi t = √x lalu parsial). Latihan: hitung ∫(ln x)/x² dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas urutan yang lebih dari tiga teknik; prinsipnya sama, yaitu periksa di setiap langkah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi latihan urutan. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.5 beberapa teknik berurutan. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §3.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menunda pemeriksaan hasil antara, sehingga kesalahan pada langkah pertama terbawa ke hasil akhir.</p>

  </details>

  <details>
  <summary><h3>D. Tabel keputusan berdasarkan bentuk integran</h3></summary>


  <p><strong>Catatan:</strong> Struktur integran—hasil kali, hasil bagi polinomial, atau radikal kuadrat—langsung mengerucutkan teknik kandidat yang paling mungkin berhasil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai tabel keputusan untuk memilih teknik, lalu mencatat alasan pemilihannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk integran sebagai pintu masuk tabel</li>
    <li>Alasan pencatatan pilihan teknik</li>
    <li>Contoh empat integran yang berbeda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel keputusan memetakan bentuk integran ke teknik yang paling mungkin berhasil. Pencatatan alasan pilihan membantu pembaca meninjau kembali keputusannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama golongkan bentuk integrannya, lalu pilih teknik dari tabel, kemudian catat alasannya, misalnya empat integran berbeda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hasil kali polinomial dan eksponen seperti ∫x e^{2x} dx = (½x − ¼)e^{2x} + C masuk parsial, sedangkan hasil bagi polinomial seperti ∫dx/(x² − 1) = ½ ln|(x − 1)/(x + 1)| + C masuk pecahan parsial. Latihan: golongkan ∫(sin x)/x dx dan ∫x sin x dx lalu selesaikan yang elementer.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memuat tabel sebagai hafalan; tabel dipakai sebagai alat bantu berpikir.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai C dan menjadi ringkasan. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.5 tabel keputusan. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §3.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai tabel tanpa memeriksa bentuk integrannya, sehingga pilihan tekniknya tidak sesuai.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: integran yang tidak tertutup sama sekali</h3></summary>


  <p><strong>Catatan:</strong> Jika seluruh teknik dasar gagal dan bentuknya dikenal tak elementer (seperti e^{−x²} atau sin x/x), nyatakan batas ketertutupan dan alihkan ke pendekatan numerik atau deret.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali integran yang tidak memiliki antiturunan dasar, lalu memilih jalan pendekatan atau menyatakan batasnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh e^{−x²} dan sin x/x</li>
    <li>Perbedaan tidak tertutup dan tidak terintegralkan</li>
    <li>Pilihan: deret, numerik, atau fungsi khusus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian integran tidak memiliki antiturunan dalam fungsi dasar. Pengenalan dini terhadap keadaan itu mencegah pekerjaan tanpa akhir, dan jalan pendekatan menjadi pilihan yang jujur.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa apakah bentuknya termasuk yang dikenal tidak tertutup, lalu pilih jalan pendekatan, kemudian nyatakan batasnya, misalnya e^{−x²}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫e^{−x²} dx dan ∫(sin x)/x dx tidak memiliki antiturunan elementer, namun nilai tentu tetap dapat dihitung secara numerik atau deret (misalnya ∫₀¹ e^{−x²} dx ≈ 0,7468). Latihan: hampiri ∫₀¹ (sin x)/x dx dengan aturan titik tengah.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas deret pangkat secara rinci; bentuk itu menjadi bahan Buku 32 Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 14 dan menjadi jembatan ke Bab 18 untuk pemilihan teknik efisien serta ke Buku 32 untuk hampiran deret. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.5 integran tak tertutup. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §3.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap integran yang tidak tertutup sebagai salah hitung, sehingga pekerjaan diulang tanpa hasil.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Integral Tabel dan Pencocokan Bentuk Baku</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan penggunaan tabel integral secara bertanggung jawab. Pencocokan bentuk baku menuntut penyesuaian peubah, bukan sekadar menyalin rumus.</p>

  <details>
  <summary><h3>A. Membaca tabel integral dengan benar</h3></summary>


  <p><strong>Catatan:</strong> Setiap entri tabel integral hanya sah bila seluruh parameter konstanta dan tanda operasi pada integran cocok persis dengan pola tabel.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca entri tabel beserta syarat berlakunya, lalu memeriksa kesesuaiannya dengan integran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat yang menyertai setiap entri</li>
    <li>Pemeriksaan kesesuaian bentuk</li>
    <li>Contoh entri untuk bentuk kuadrat di penyebut</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap entri tabel integral berlaku dengan syarat tertentu. Membaca syarat itu sama pentingnya dengan membaca rumusnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama baca rumus dan syaratnya, lalu periksa kesesuaian dengan integran, kemudian terapkan, misalnya bentuk kuadrat di penyebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: entri ∫dx/(x² + a²) = (1/a) arctan(x/a) + C mensyaratkan a tidak nol. Latihan: sebutkan syarat entri ∫dx/√(a² − x²).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memuat tabel lengkap; tabel dipakai sebagai rujukan di luar buku.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 9 Subbab C dan menjadi dasar bab ini. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.6 tabel integral. Pembanding: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §7.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai entri tanpa memeriksa syaratnya, sehingga hasilnya tidak berlaku pada nilai parameter tertentu.</p>

  </details>

  <details>
  <summary><h3>B. Penyesuaian peubah sebelum mencocokkan</h3></summary>


  <p><strong>Catatan:</strong> Substitusi geser atau skala linear u = ax + b sering diperlukan agar integran sesuai dengan peubah baku u pada tabel.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyesuaikan integran agar cocok dengan entri tabel, lalu menyelesaikan integrasinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penskalaan dan penggeseran peubah</li>
    <li>Penyusunan bentuk baku</li>
    <li>Contoh ∫dx/(4x² + 9)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian besar integran tidak langsung cocok dengan tabel. Penskalaan atau penggeseran peubah menyusunnya menjadi bentuk baku entri yang tersedia.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan integrannya dalam bentuk baku, lalu cocokkan dengan entri, kemudian terapkan, misalnya 4x² + 9.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫dx/(4x² + 9) = (1/6) arctan(2x/3) + C setelah penyusunan bentuk baku. Latihan: kerjakan ∫dx/(9x² + 4).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pencocokan dengan bantuan perangkat lunak; pencocokan tangan menjadi tujuan bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi keterampilan utama. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §7.3 penyesuaian peubah. Pembanding: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §5.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencocokkan tanpa penyesuaian peubah, sehingga faktor skala pada hasilnya hilang.</p>

  </details>

  <details>
  <summary><h3>C. Menggabungkan tabel dengan substitusi</h3></summary>


  <p><strong>Catatan:</strong> Menggabungkan substitusi awal u = g(x) dengan tabel integral memperluas jangkauan entri tabel ke fungsi komposisi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai substitusi lebih dahulu, lalu mencocokkan hasilnya dengan entri tabel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi untuk menghasilkan bentuk baku</li>
    <li>Pencocokan setelah substitusi</li>
    <li>Contoh ∫x dx/√(1 − x⁴)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian integran mencapai bentuk baku hanya setelah substitusi. Tabel dipakai pada tahap akhir, bukan pada bentuk aslinya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama substitusikan bagian yang sesuai, lalu cocokkan hasilnya dengan tabel, kemudian kembalikan, misalnya x dx/√(1 − x⁴).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫x dx/√(1 − x⁴) = ½ arcsin(x²) + C setelah substitusi u = x². Latihan: kerjakan ∫x dx/(1 + x⁴).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas substitusi ganda; bentuk itu diselesaikan bertahap dengan pola yang sama.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan Bab 1 Subbab A. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.6 tabel dengan substitusi. Pembanding: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §7.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencocokkan bentuk asli dengan tabel, padahal bentuk bakunya baru muncul setelah substitusi.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa hasil pencocokan</h3></summary>


  <p><strong>Catatan:</strong> Hasil pencocokan tabel wajib diuji dengan mendiferensialkannya kembali untuk mendeteksi kesalahan salin tanda atau faktor pembagi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa hasil pencocokan tabel melalui penurunan, lalu menunjukkan kesesuaiannya dengan integran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan hasil dengan aturan rantai</li>
    <li>Pemeriksaan faktor skala</li>
    <li>Contoh pemeriksaan pada Subbab B</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil pencocokan tabel mudah kehilangan faktor skala. Penurunan hasilnya memperlihatkan apakah faktor itu sudah benar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama turunkan hasilnya, lalu sederhanakan, kemudian bandingkan dengan integran, misalnya hasil Subbab B.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hasil (1/6) arctan(2x/3) diturunkan menghasilkan 1/(4x² + 9). Latihan: periksa hasil ∫dx/(9x² + 4).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan melalui nilai numerik; cara itu sudah dipakai pada Buku 09 Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan C dan menjadi pemeriksaan wajib. Sumber: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §5.5 pemeriksaan hasil tabel. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa hasil tanpa memperhatikan faktor skala, sehingga hasil yang keliru tetap lolos.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: entri tabel yang tidak berlaku pada selang tertentu</h3></summary>


  <p><strong>Catatan:</strong> Entri tabel yang memuat ln|...| atau bentuk rasional memiliki syarat domain yang dapat terlanggar pada selang integrasi tertentu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan selang berlaku suatu entri, lalu menyesuaikan hasilnya bila diperlukan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat selang pada entri berakar</li>
    <li>Akibat pemakaian di luar selang</li>
    <li>Contoh ∫dx/√(x² − 4)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian entri tabel hanya berlaku pada selang tertentu, misalnya bentuk berakar dengan argumen positif. Di luar selang itu, hasilnya harus ditulis dengan tanda atau bentuk lain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa selang berlakunya, lalu sesuaikan hasilnya, kemudian catat batasnya, misalnya x² − 4.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫dx/√(x² − 4) = ln|x + √(x² − 4)| + C berlaku pada masing-masing dari dua selang terpisah (−∞, −2) dan (2, ∞) dengan konstanta C independen per selang (integral tentu tidak boleh melintasi [−2, 2]). Latihan: tentukan selang berlakunya ∫dx/√(9 − x²).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penyesuaian melalui bilangan kompleks; bentuk itu di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 15 dan menjadi peringatan bagi Bab 19. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.6 selang berlaku entri. Pembanding: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §7.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai entri di luar selang berlakunya, sehingga hasilnya tidak sah untuk sebagian nilai x.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Melengkapi Kuadrat Sebelum Substitusi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menempatkan manipulasi aljabar di depan. Sebelum substitusi dipilih, bentuk kuadrat disusun ulang agar termasuk salah satu bentuk baku yang sudah dikenal.</p>

  <details>
  <summary><h3>A. Melengkapi kuadrat pada penyebut kuadrat</h3></summary>


  <p><strong>Catatan:</strong> Untuk melengkapi kuadrat ax² + bx + c, keluarkan a dahulu lalu ubah menjadi a[(x + b/(2a))² + (c/a − b²/(4a²))].</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melengkapi kuadrat pada penyebut, lalu menuliskan hasilnya sebagai bentuk baku yang siap disubstitusi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah: keluarkan koefisien, tambah dan kurangi, susun jadi kuadrat</li>
    <li>Contoh x² + 4x + 13 menjadi (x + 2)² + 9</li>
    <li>Pemeriksaan hasil pelengkapan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Melengkapi kuadrat mengubah penyebut umum menjadi bentuk (x + p)² + q². Bentuk itu langsung cocok dengan entri arctangen tanpa penguraian pecahan parsial.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama keluarkan koefisien suku kuadrat, lalu tambah dan kurangi bilangan yang sesuai, kemudian tuliskan sebagai kuadrat, misalnya x² + 4x + 13.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: x² + 4x + 13 = (x + 2)² + 9. Latihan: lengkapi kuadrat x² − 6x + 10.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pelengkapan kuadrat pada pangkat lebih tinggi; bentuk itu di luar cakupan bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 9 Subbab C dan menjadi keterampilan utama. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.4 melengkapi kuadrat. Pembanding: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §7.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan bilangan tanpa menguranginya, sehingga nilai penyebutnya berubah.</p>

  </details>

  <details>
  <summary><h3>B. Integrasi setelah pelengkapan kuadrat</h3></summary>


  <p><strong>Catatan:</strong> Setelah pelengkapan kuadrat, substitusi u = x + p mengubah penyebut menjadi u² + k² (arctan) atau u² − k² (pecahan parsial/ln).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengintegrasikan hasil pelengkapan kuadrat dengan substitusi geser, lalu menuliskan hasil akhirnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi u = x + p</li>
    <li>Bentuk arctangen dan logaritma</li>
    <li>Contoh ∫dx/(x² + 4x + 13)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setelah kuadrat lengkap, substitusi geser mengubah penyebut menjadi bentuk baku. Hasilnya berupa arctangen atau logaritma bergantung pada pembilangnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama lengkapi kuadratnya, lalu substitusikan peubah geser, kemudian integrasikan, misalnya x² + 4x + 13.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫dx/(x² + 4x + 13) = (1/3) arctan((x + 2)/3) + C. Latihan: kerjakan ∫dx/(x² − 6x + 10).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pembilang linear; bentuk itu diselesaikan dengan memisahkan bagian logaritma.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Bab 15 Subbab B. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.4 integrasi setelah pelengkapan. Pembanding: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §7.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengintegrasikan tanpa substitusi geser, sehingga bentuk bakunya tidak terlihat.</p>

  </details>

  <details>
  <summary><h3>C. Pembilang linear setelah pelengkapan kuadrat</h3></summary>


  <p><strong>Catatan:</strong> Pembilang linear (mx + n) di atas kuadrat lengkap dipecah mengikuti turunan u agar terbagi menjadi suku ln dan suku arctan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan pembilang linear menjadi bagian logaritma dan bagian arctangen, lalu mengintegrasikan keduanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan pembilang mengikuti turunan penyebut</li>
    <li>Sisa konstanta masuk ke bagian arctangen</li>
    <li>Contoh ∫(2x + 1)/(x² + 4x + 5) dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembilang linear dipecah menjadi kelipatan turunan penyebut ditambah konstanta sisa. Bagian pertama menghasilkan logaritma, bagian kedua menghasilkan arctangen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun pembilang mengikuti turunan penyebut, lalu integrasikan masing-masing bagian, kemudian gabungkan, misalnya 2x + 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫(2x + 1)/(x² + 4x + 5) dx = ln(x² + 4x + 5) − 3 arctan(x + 2) + C. Latihan: kerjakan ∫(2x − 3)/(x² − 2x + 5) dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pembilang berderajat lebih tinggi; bentuk itu dibagi lebih dahulu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan Bab 8 Subbab A. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.4 pembilang linear. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §3.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan seluruh pembilang ke bagian logaritma, sehingga bagian arctangennya hilang.</p>

  </details>

  <details>
  <summary><h3>D. Bentuk berakar setelah pelengkapan kuadrat</h3></summary>


  <p><strong>Catatan:</strong> Pelengkapan kuadrat di dalam tanda akar menyingkap bentuk √(k² − u²), √(u² + k²), atau √(u² − k²) untuk substitusi trigonometri.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah bentuk berakar menjadi bentuk baku setelah pelengkapan kuadrat, lalu memilih substitusi yang tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh √(x² + 2x) dan √(4 − 4x − x²)</li>
    <li>Pemilihan substitusi setelah bentuk baku terlihat</li>
    <li>Pemeriksaan tanda di dalam akar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk berakar yang memuat suku linear dapat disusun menjadi bentuk baku √(u² ± a²) atau √(a² − u²). Setelah itu substitusi trigonometri yang sesuai langsung terlihat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama lengkapi kuadrat di dalam akar, lalu tentukan bentuk bakunya, kemudian pilih substitusi, misalnya x² + 2x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: √(x² + 2x) = √((x + 1)² − 1) sehingga dengan x + 1 = sec θ diperoleh ∫dx/√(x² + 2x) = ln|x + 1 + √(x² + 2x)| + C. Latihan: ubah √(4 − 4x − x²) menjadi √(8 − (x + 2)²) dan tentukan substitusinya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bentuk berakar berderajat empat; bentuk itu di luar cakupan bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Bab 12 Subbab A. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.3 bentuk berakar setelah pelengkapan. Pembanding: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §7.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih substitusi sebelum bentuk bakunya terlihat, sehingga substitusinya tidak menghapus akar.</p>

  </details>

  <details>
  <summary><h3>E. Pelengkapan kuadrat pada integral tentu</h3></summary>


  <p><strong>Catatan:</strong> Substitusi geser u = x + p pada integral tentu langsung menggeser batas [a, b] menjadi [a + p, b + p] tanpa mengubah panjang selang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengerjakan integral tentu dengan pelengkapan kuadrat, lalu menilai hasilnya pada batas yang diberikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas yang ikut bergeser setelah substitusi</li>
    <li>Penilaian langsung dalam peubah geser</li>
    <li>Contoh ∫₀¹ dx/(x² + 2x + 2)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada integral tentu, batas ikut bergeser bersama substitusi geser. Penilaian dapat dilakukan langsung dalam peubah baru tanpa kembali ke x.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama lengkapi kuadratnya, lalu geser batasnya, kemudian nilai hasilnya, misalnya x² + 2x + 2 pada [0, 1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫₀¹ dx/(x² + 2x + 2) = arctan 2 − π/4, yaitu sekitar 0,3218. Latihan: hitung ∫₀² dx/(x² + 4x + 8).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penilaian melalui antiturunan dalam x; kedua cara sah dan hasilnya sama.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan Buku 10 Bab 10. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.4 batas setelah pelengkapan. Pembanding: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §7.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggeser batas tanpa menggeser peubahnya, sehingga hasilnya tidak sesuai selang asli.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: pelengkapan yang menghasilkan bentuk tak terdefinisi</h3></summary>


  <p><strong>Catatan:</strong> Jika hasil pelengkapan kuadrat menyisakan konstanta nol, penyebut berbentuk (x − r)² memiliki titik singular di x = r.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali pelengkapan kuadrat yang menghasilkan bentuk tak terdefinisi, lalu menyatakan batas berlakunya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kuadrat sempurna yang bernilai nol</li>
    <li>Penyebut yang menjadi nol di satu titik</li>
    <li>Contoh x² − 2x + 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian pelengkapan kuadrat menghasilkan bentuk (x + p)² tanpa sisa. Pada keadaan itu, penyebutnya menjadi nol di titik tertentu dan integralnya harus dinyatakan sebagai tak wajar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa sisa pelengkapannya, lalu tentukan titik nolnya, kemudian nyatakan batasnya, misalnya x² − 2x + 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: x² − 2x + 1 = (x − 1)² sehingga integrannya tidak terdefinisi di x = 1. Latihan: periksa x² + 6x + 9.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penanganan tak wajar; bentuk itu menjadi bahan Buku 12 Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 16 dan menjadi jembatan ke Buku 12. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.4 pelengkapan tanpa sisa. Pembanding: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §7.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengintegrasikan melewati titik nol penyebut, sehingga hasilnya tidak sah pada selang yang memuat titik itu.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Rumus Reduksi dan Integrasi Bertahap</h2></summary>

<p><strong>Catatan:</strong> Bab ini menangani pangkat tinggi melalui pengulangan, bukan dengan menghafal rumus. Rumus reduksi diturunkan melalui integrasi parsial dan dipakai berulang sampai pangkatnya sederhana.</p>

  <details>
  <summary><h3>A. Gagasan rumus reduksi</h3></summary>


  <p><strong>Catatan:</strong> Rumus reduksi menurunkan pangkat n dalam integral Iₙ menjadi kombinasi suku terintegrasi dan Iₙ₋₁ atau Iₙ₋₂.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan gagasan rumus reduksi, lalu menuliskan bentuk umumnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pangkat turun secara berulang</li>
    <li>Hubungan Iₙ dengan Iₙ₋₂</li>
    <li>Contoh rumus reduksi untuk sinus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus reduksi menyatakan integral berpangkat n melalui integral berpangkat lebih kecil. Pemakaian berulang menuntun pangkatnya sampai bentuk dasar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan hubungan antara dua pangkat, lalu pakai berulang, kemudian selesaikan bentuk dasarnya, misalnya ∫sinⁿx dx.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫sinⁿx dx = −sin^{n−1}x cos x/n + (n − 1)/n ∫sin^{n−2}x dx. Latihan: tuliskan rumus untuk pangkat empat.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menurunkan rumus secara rinci; penurunannya memakai integrasi parsial Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 4 Subbab B dan menjadi dasar bab ini. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §3.1 rumus reduksi. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus reduksi dengan arah yang salah, sehingga pangkatnya bertambah dan tidak pernah selesai.</p>

  </details>

  <details>
  <summary><h3>B. Menerapkan rumus reduksi sampai selesai</h3></summary>


  <p><strong>Catatan:</strong> Penerapan rumus reduksi diulang hingga indeks turun ke kasus dasar I₀ atau I₁ yang langsung dapat diintegrasikan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan rumus reduksi berulang sampai pangkatnya menjadi bentuk dasar, lalu menyusun hasil akhirnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengulangan sampai pangkat nol atau satu</li>
    <li>Penyusunan konstanta pada setiap tahap</li>
    <li>Contoh ∫sin⁴x dx melalui reduksi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penerapan rumus reduksi menuntut pencatatan konstanta pada setiap tahap. Kesalahan paling sering adalah kehilangan faktor dari tahap sebelumnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama terapkan rumus pada pangkat tertinggi, lalu ulangi, kemudian jumlahkan hasilnya, misalnya sin⁴x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menerapkan reduksi dua tahap pada ∫sin⁴x dx memberi −(1/4)sin³x cos x + (3/4)[−(1/2)sin x cos x + x/2] + C = −(1/4)sin³x cos x − (3/8)sin x cos x + (3/8)x + C. Latihan: kerjakan ∫cos⁵x dx dengan reduksi.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pangkat yang sangat tinggi; pengulangannya sama dan hasilnya menjadi panjang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi penerapan utama. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.2 penerapan rumus reduksi. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §3.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan hasil tahap tanpa mengalikan dengan faktor dari tahap sebelumnya.</p>

  </details>

  <details>
  <summary><h3>C. Rumus reduksi untuk bentuk rasional</h3></summary>


  <p><strong>Catatan:</strong> Untuk bentuk rasional seperti ∫dx/(x² + a²)ⁿ, rumus reduksi dibangun dari integrasi parsial pada Iₙ₋₁.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai rumus reduksi pada bentuk rasional berpangkat, lalu menghitung integralnya secara bertahap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus reduksi untuk 1/(x² + a²)ⁿ</li>
    <li>Penurunan pangkat penyebut</li>
    <li>Contoh ∫dx/(x² + 1)²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk rasional berpangkat juga memiliki rumus reduksi. Setiap penerapan menurunkan pangkat penyebut dan menyisakan suku yang lebih sederhana.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama terapkan rumus pada pangkat tertinggi, lalu hitung suku sisanya, kemudian jumlahkan, misalnya 1/(x² + 1)².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫dx/(x² + 1)² = x/(2(x² + 1)) + ½ arctan x + C. Latihan: kerjakan ∫dx/(x² + 4)².</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penurunan rumusnya; penurunan itu memakai integrasi parsial dan identitas aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Bab 9 Subbab C. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.6 rumus reduksi rasional. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §3.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan pangkat tanpa menyesuaikan koefisien rumusnya, sehingga hasilnya tidak sesuai.</p>

  </details>

  <details>
  <summary><h3>D. Pengulangan tanpa rumus: integrasi parsial bertingkat</h3></summary>


  <p><strong>Catatan:</strong> Integrasi parsial bertingkat menyelesaikan ∫xⁿ f(x) dx langsung dalam n langkah tanpa perlu menghafal rumus reduksi khusus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan pangkat tinggi melalui integrasi parsial berulang, lalu membandingkan efisiensinya dengan rumus reduksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Parsial berulang sebagai jalan alternatif</li>
    <li>Perbandingan panjang pekerjaan</li>
    <li>Contoh ∫x² cos x dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus reduksi bukan satu-satunya jalan. Integrasi parsial berulang mencapai hasil yang sama dengan pekerjaan yang lebih panjang tetapi tanpa hafalan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih bagian yang diturunkan, lalu ulangi sampai bagian itu hilang, kemudian jumlahkan, misalnya x² cos x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫x² cos x dx diselesaikan lewat dua tahap parsial bertingkat menghasilkan x² sin x + 2x cos x − 2 sin x + C tanpa rumus reduksi khusus. Latihan: kerjakan ∫x² sin x dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemendekan melalui tabel parsial; cara itu hanya alat bantu menghitung.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Bab 4 Subbab A. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §3.1 parsial berulang. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih bagian yang diintegrasikan sebagai bagian yang diturunkan, sehingga pangkatnya tidak pernah habis.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: pengulangan yang tidak berhenti</h3></summary>


  <p><strong>Catatan:</strong> Rumus reduksi gagal berhenti di hasil elementer jika pembaginya nol pada indeks batas (n = 1) atau langkah terakhir menyisakan integral tak elementer.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali batas berlakunya rumus reduksi, lalu memilih jalan penyelesaian yang berhingga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagian nol pada indeks batas rumus reduksi</li>
    <li>Penghentian reduksi di integral tak elementer</li>
    <li>Contoh ∫secⁿ x dx pada n = 1 dan ∫x² e^(x²) dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus reduksi menurunkan indeks n langkah demi langkah menuju kasus dasar. Proses berhenti atau gagal bila penyebut (n − 1) bernilai nol atau bila kasus dasarnya tidak memiliki antiturunan elementer.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa syarat penyebut rumus reduksi (seperti n ≠ 1), lalu cek apakah kasus dasar hasil reduksi dapat diintegralkan secara elementer, kemudian tangani kasus batasnya secara terpisah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rumus reduksi ∫secⁿ x dx = (sec^(n−2) x tan x)/(n − 1) + ((n − 2)/(n − 1))∫sec^(n−2) x dx tidak berlaku pada n = 1 karena pembagian nol, sehingga ∫sec x dx = ln|sec x + tan x| + C harus diselesaikan terpisah; sementara reduksi ∫x² e^(x²) dx = ½x e^(x²) − ½∫e^(x²) dx berhenti di integral tak elementer ∫e^(x²) dx. Latihan: periksa perilaku rumus reduksi ∫tanⁿ x dx saat n = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas deret tak berhingga; bentuk itu menjadi bahan Buku 32.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 17 dan menjadi peringatan bagi Bab 19. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §3.1 rumus reduksi. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan rumus reduksi pada indeks batas n = 1 atau memperlakukan sisa tak elementer seolah-olah bisa direduksi lagi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Perbandingan Efisiensi Teknik pada Contoh yang Sama</h2></summary>

<p><strong>Catatan:</strong> Bab ini membandingkan beberapa teknik pada satu integran yang sama. Perbandingan memperlihatkan bahwa hasil yang benar tidak selalu datang dari jalan terpendek, dan sebaliknya.</p>

  <details>
  <summary><h3>A. Ukuran efisiensi: panjang langkah dan risiko keliru</h3></summary>


  <p><strong>Catatan:</strong> Teknik paling efisien adalah teknik dengan jumlah transformasi peubah paling sedikit dan peluang salah tanda paling kecil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai efisiensi suatu teknik melalui jumlah langkah dan risiko kekeliruannya, lalu memilih teknik dengan pertimbangan itu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah langkah sebagai ukuran kasar</li>
    <li>Risiko keliru aljabar pada ekspansi versus substitusi</li>
    <li>Contoh ∫x(2x + 1)⁴ dx dengan dua cara</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi teknik ditentukan oleh panjang langkah dan besar risiko keliru pada setiap langkah. Teknik dengan langkah lebih sedikit biasanya juga memiliki peluang keliru yang lebih kecil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung langkah setiap cara, lalu periksa titik rawan keliru, kemudian pilih yang paling ringkas, misalnya x(2x + 1)⁴.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada ∫x(2x + 1)⁴ dx, penjabaran binomial menghasilkan lima suku berkoefisien besar yang rawan salah hitung, sedangkan substitusi u = 2x + 1, x = (u − 1)/2, dx = ½ du langsung memberi ¼∫(u⁵ − u⁴) du = (2x + 1)⁶/24 − (2x + 1)⁵/20 + C. Latihan: bandingkan efisiensi substitusi u = x + 1 dan pecahan parsial untuk ∫x/(x + 1)² dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengukur efisiensi melalui waktu komputasi; ukuran yang dipakai adalah langkah dan risiko.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 14 Subbab A dan menjadi kerangka bab ini. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.5 perbandingan teknik. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §3.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih cara dengan langkah paling banyak hanya karena lebih dikenal, sehingga pekerjaan menjadi panjang.</p>

  </details>

  <details>
  <summary><h3>B. Satu integran, dua teknik yang sama-sama sah</h3></summary>


  <p><strong>Catatan:</strong> Dua teknik yang sah untuk integran yang sama harus menghasilkan antiturunan yang hanya berbeda konstanta sembarang C.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan satu integran dengan dua teknik berbeda, lalu menunjukkan kesamaan hasil keduanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh ∫x√(x + 1) dx</li>
    <li>Substitusi dan parsial pada integran yang sama</li>
    <li>Perbandingan hasil akhir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian integran dapat diselesaikan dengan substitusi maupun parsial. Kedua jalan menghasilkan antiturunan yang sama, mungkin berbeda hanya pada bentuk aljabarnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih satu teknik, lalu kerjakan, kemudian ulangi dengan teknik lain dan bandingkan, misalnya x√(x + 1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: baik substitusi u = x + 1 maupun integrasi parsial pada ∫x√(x + 1) dx menghasilkan (2/5)(x + 1)^{5/2} − (2/3)(x + 1)^{3/2} + C. Latihan: kerjakan ∫x√(x − 1) dx dengan dua cara.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membandingkan bentuk hasil yang tampak berbeda; kesamaannya dapat diperiksa melalui penurunan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Bab 1 Subbab A. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.5 dua teknik setara. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §3.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan salah satu cara salah karena bentuk hasilnya berbeda, padahal keduanya setara.</p>

  </details>

  <details>
  <summary><h3>C. Teknik yang tampak berlaku tetapi berbelit</h3></summary>


  <p><strong>Catatan:</strong> Teknik umum seperti tangen separuh tetap berlaku pada banyak soal trigonometri, namun sering jauh lebih panjang daripada substitusi langsung.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali teknik yang secara teori berlaku tetapi terlalu berbelit, lalu beralih ke cara yang lebih sesuai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh cos x/(1 + sin x) dengan tangen separuh</li>
    <li>Perbandingan dengan substitusi langsung u = 1 + sin x</li>
    <li>Perkiraan panjang pekerjaan sebelum mulai</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian teknik berlaku secara teori tetapi menuntut pekerjaan jauh lebih panjang. Perkiraan panjang pekerjaan sebelum mulai menolong memilih cara yang lebih sesuai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama perkirakan panjang setiap cara, lalu pilih yang paling ringkas, kemudian kerjakan, misalnya cos x/(1 + sin x).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada ∫cos x/(1 + sin x) dx, substitusi langsung u = 1 + sin x memberi ln|1 + sin x| + C dalam dua baris, sedangkan t = tan(x/2) mengubahnya menjadi ∫2(1 − t²)/((1 + t²)(t + 1)²) dt yang memerlukan pecahan parsial derajat empat. Latihan: bandingkan teknik untuk ∫sin x/(1 + cos²x) dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak melarang teknik yang berbelit; yang dianjurkan adalah memilih dengan sadar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Bab 7 Subbab C. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.5 teknik yang berbelit. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §3.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memulai dengan teknik yang paling umum dikenal tanpa memperkirakan panjangnya.</p>

  </details>

  <details>
  <summary><h3>D. Kesalahan hitung yang khas pada setiap teknik</h3></summary>


  <p><strong>Catatan:</strong> Setiap teknik memiliki titik rawan khas: faktor konstanta pada substitusi, tanda minus pada parsial, dan segitiga balik pada substitusi trigonometri.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaitkan kekeliruan khas dengan teknik yang dipakai, lalu memeriksa titik rawan itu lebih dahulu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kekeliruan khas substitusi, parsial, dan pecahan parsial</li>
    <li>Pemeriksaan terarah pada titik rawan</li>
    <li>Contoh pemeriksaan hasil parsial</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap teknik memiliki kekeliruan khasnya sendiri. Pemeriksaan yang diarahkan pada titik rawan itu lebih efisien daripada memeriksa seluruh pekerjaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama ingat kekeliruan khas tekniknya, lalu periksa titik itu, kemudian lanjutkan ke bagian lain, misalnya hasil parsial.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada ∫x sin x dx = −x cos x + sin x + C, kesalahan tanda minus pada −∫v du kerap menghasilkan −x cos x − sin x + C; pada substitusi trigonometri, kesalahan khas berupa melupakan faktor dx = a cos θ dθ. Latihan: periksa hasil ∫dx/√(4 − x²) = arcsin(x/2) + C.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memuat daftar lengkap kekeliruan; daftar itu menjadi bahan Bab 19.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai C dan menjadi jembatan ke Bab 19. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.5 kekeliruan khas per teknik. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §3.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa ulang seluruh pekerjaan tanpa arah, sehingga waktu habis pada bagian yang sudah benar.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan melalui penurunan hasil</h3></summary>


  <p><strong>Catatan:</strong> Menurunkan kedua hasil dari dua teknik berbeda lalu menyamakannya secara identitas membuktikan kesetaraan kedua antiturunan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan hasil dua teknik melalui penurunan, lalu memutuskan hasil mana yang lebih mudah diperiksa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan sebagai pembanding netral</li>
    <li>Bentuk hasil yang lebih mudah diturunkan</li>
    <li>Contoh perbandingan pada Subbab B</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penurunan hasil memberi pembanding netral antara dua bentuk antiturunan. Bentuk yang lebih mudah diturunkan biasanya lebih mudah diperiksa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama turunkan kedua hasil, lalu sederhanakan, kemudian bandingkan dengan integrannya, misalnya hasil Subbab B.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kedua bentuk hasil ∫x√(x + 1) dx menurun kembali menjadi x√(x + 1). Latihan: bandingkan bentuk hasil ∫x√(x − 1) dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kesetaraan bentuk melalui identitas aljabar secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan Bab 15 Subbab D. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.5 pembanding penurunan. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §3.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan bentuk hasil secara kasatmata, sehingga bentuk yang setara dianggap berbeda.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: integran yang hanya dapat diselesaikan satu cara</h3></summary>


  <p><strong>Catatan:</strong> Fungsi transenden tunggal seperti ln x atau arctan x tidak memiliki substitusi aljabar penyederhana sehingga praktis hanya selesai lewat integrasi parsial.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali integran yang hanya memiliki satu jalan penyelesaian, lalu menyatakan alasan ketunggalannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh ln x dan arcsin x</li>
    <li>Parsial sebagai satu-satunya jalan dasar</li>
    <li>Pengakuan batas teknik yang tersedia</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian integran hanya dapat diselesaikan dengan satu teknik dasar. Mengenali keadaan itu mencegah pencarian cara lain yang tidak ada.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa apakah bentuk dasar berlaku, lalu periksa substitusi, kemudian pilih satu-satunya jalan, misalnya ln x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan u = f(x) dan dv = dx, diperoleh ∫ln x dx = x ln x − x + C dan ∫arcsin x dx = x arcsin x + √(1 − x²) + C. Latihan: hitung ∫arctan x dx dengan pola yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penyelesaian melalui deret; bentuk itu menjadi bahan Buku 32.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 18 dan menjadi pengakuan batas. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.5 integran satu jalan. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §3.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari teknik alternatif pada integran yang hanya punya satu jalan, sehingga pekerjaan berputar tanpa hasil.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Kesalahan Umum Penerapan Teknik Integrasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengumpulkan kekeliruan yang paling sering muncul pada penerapan teknik. Setiap kekeliruan dikaitkan dengan pemeriksaan yang dapat menangkapnya.</p>

  <details>
  <summary><h3>A. Batas substitusi yang tidak diubah</h3></summary>


  <p><strong>Catatan:</strong> Pada integral tentu dengan substitusi u = g(x), batas [a, b] wajib diubah menjadi [g(a), g(b)] atau hasil akhir dikembalikan ke x sebelum substitusi batas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi batas substitusi yang tidak diubah, lalu memperbaiki cara penulisannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas lama dipakai pada peubah baru</li>
    <li>Dua rute sah dan larangan mencampurnya</li>
    <li>Contoh ∫₀¹ 2x(x² + 1)³ dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas substitusi harus diubah bersama peubahnya atau dikembalikan lebih dahulu ke peubah asal. Mencampur keduanya adalah kekeliruan yang paling sering terjadi pada integral tentu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan rutenya, lalu ubah batas atau kembalikan ke x, kemudian nilai hasilnya, misalnya 2x(x² + 1)³.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫₀¹ 2x(x² + 1)³ dx dengan u = x² + 1 memakai batas 1 sampai 2 dan bernilai 15/4. Latihan: hitung ∫₀¹ 3x²(x³ + 1)² dx dengan rute yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan melalui nilai numerik; cara itu sudah dipakai pada Buku 09 Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 1 Subbab B dan Buku 10 Bab 10. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.5 batas substitusi. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §1.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai batas lama pada peubah baru, sehingga hasilnya jauh menyimpang dari nilai sebenarnya.</p>

  </details>

  <details>
  <summary><h3>B. Tanda yang tertukar pada integrasi parsial</h3></summary>


  <p><strong>Catatan:</strong> Tanda minus di depan ∫v du pada integrasi parsial berlaku untuk seluruh suku hasil integrasi v du, bukan hanya suku pertamanya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa tanda pada integrasi parsial, lalu menunjukkan akibat tanda yang tertukar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus ∫u dv = uv − ∫v du</li>
    <li>Tanda pada suku kedua</li>
    <li>Contoh ∫x cos(2x) dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integrasi parsial memuat tanda kurang pada suku kedua. Tanda yang tertukar menghasilkan antiturunan yang salah walaupun bentuknya tampak masuk akal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan rumusnya lengkap dengan tanda, lalu kerjakan suku keduanya, kemudian periksa melalui penurunan, misalnya x cos(2x).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫x cos(2x) dx = ½x sin(2x) + ¼ cos(2x) + C; kekeliruan tanda pada suku −∫v du sering menghasilkan −¼ cos(2x) yang salah saat diturunkan. Latihan: kerjakan ∫x sin(3x) dx dan periksa tandanya dengan turunan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan u dan dv; pemilihan itu sudah dibahas pada Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 3 Subbab A dan menjadi pemeriksaan tanda. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.1 tanda pada parsial. Pembanding: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §7.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan kedua suku, sehingga hasilnya tidak kembali menjadi integran semula saat diturunkan.</p>

  </details>

  <details>
  <summary><h3>C. Faktor yang hilang pada substitusi terbalik</h3></summary>


  <p><strong>Catatan:</strong> Mengganti x dengan g(θ) tanpa mengalikan dx = g′(θ) dθ menghilangkan faktor Jacobian satu dimensi dan merusak hasil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa kelengkapan faktor diferensial dx = g′(θ) dθ pada substitusi terbalik agar integran tidak kehilangan faktor pengali.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Diferensial dx = g′(θ) dθ yang terlupa pada substitusi terbalik</li>
    <li>Dampak hilangnya faktor skala pada substitusi trigonometri dan aljabar</li>
    <li>Contoh ∫dx/√(9 − x²) dan ∫x/√(x + 1) dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Substitusi terbalik x = g(θ) menuntut seluruh dx ikut diganti oleh g′(θ) dθ. Mengganti dx langsung menjadi dθ tanpa faktor turunan g′(θ) mengubah nilai integral sepenuhnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan x = g(θ) sekaligus turunannya dx = g′(θ) dθ, lalu substitusikan keduanya ke integran sebelum menyederhanakan bentuk akar, misalnya pada ∫dx/√(9 − x²).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada ∫dx/√(9 − x²) dengan x = 3 sin θ, jika dx = 3 cos θ dθ tertinggal maka muncul bentuk keliru ∫dθ/(3 cos θ), sedangkan dengan dx lengkap diperoleh ∫(3 cos θ dθ)/(3 cos θ) = ∫dθ = arcsin(x/3) + C; pada ∫x/√(x + 1) dx dengan x = u² − 1, faktor dx = 2u du memberi 2∫(u² − 1) du = (2/3)(x + 1)^(3/2) − 2(x + 1)^(1/2) + C. Latihan: periksa faktor dx pada ∫dx/√(4 − x²) dengan x = 2 sin θ.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas substitusi langsung u = g(x) tanpa pembalikan peubah; bentuk itu sudah dibahas pada Bab 1 Subbab C.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 7 Subbab B serta Bab 2 Subbab A dan menjadi pemeriksaan faktor diferensial. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.3 faktor pada substitusi terbalik. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §3.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis dx = dθ atau dx = du tanpa mengalikan g′(θ) atau 2u, sehingga faktor skala hilang dan antiturunannya salah.</p>

  </details>

  <details>
  <summary><h3>D. Derajat pembilang yang diabaikan</h3></summary>


  <p><strong>Catatan:</strong> Menerapkan rumus pecahan parsial sebelum membagi polinomial saat deg(P) ≥ deg(Q) menyebabkan sisa pembagian polinomial hilang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa derajat pembilang pada pecahan parsial, lalu memperbaiki penguraian yang tidak sah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penguraian tanpa pembagian lebih dahulu</li>
    <li>Jumlah konstanta yang tidak mencukupi</li>
    <li>Contoh (x² + 1)/(x − 1)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penguraian pecahan parsial menuntut derajat pembilang lebih kecil. Tanpa pemeriksaan itu, penguraian yang ditulis tidak dapat memenuhi pembilang aslinya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama bandingkan derajatnya, lalu bagi bila perlu, kemudian uraikan sisanya, misalnya (x² + 1)/(x − 1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (x³ + x)/(x² − 1) harus dibagi lebih dahulu menjadi x + 2x/(x² − 1) sehingga integralnya ½x² + ln|x² − 1| + C. Latihan: periksa apakah (x³ + 2)/(x² + 1) perlu dibagi lebih dahulu.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penguraian dengan peubah bantu; cara itu tidak menolong pada derajat yang tidak sesuai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 8 Subbab A dan Bab 10 Subbab A. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §3.4 derajat pembilang. Pembanding: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §5.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan penguraian langsung pada pembilang berderajat sama atau lebih tinggi.</p>

  </details>

  <details>
  <summary><h3>E. Akar yang dibuka tanpa memperhatikan tanda</h3></summary>


  <p><strong>Catatan:</strong> Membuka √(f(θ)²) menjadi f(θ) tanpa memeriksa selang nilai θ menghasilkan kesalahan tanda saat f(θ) bernilai negatif.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa tanda saat membuka akar pada substitusi trigonometri, lalu menyatakan batas yang diperlukan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas θ pada substitusi sinus dan sekan</li>
    <li>Akibat tanda yang salah pada hasil</li>
    <li>Contoh √(4 − x²) dengan x = 2 sin θ</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Akar yang dibuka dari bentuk kuadrat bergantung pada tanda fungsinya. Tanpa batas θ yang tepat, tanda akarnya dapat tertukar pada sebagian selang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tetapkan batas θ yang membuat fungsi pembuka akar tak negatif, lalu buka akarnya, kemudian lanjutkan, misalnya 2 sin θ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada ∫dx/(x²√(4 − x²)) dengan x = 2 sin θ di (−π/2, π/2), √(4 − x²) = 2 cos θ ≥ 0 sehingga hasilnya −¼ cot θ + C = −√(4 − x²)/(4x) + C (memakai −2 cos θ membalik tanda menjadi keliru). Latihan: tentukan tanda √(x² − 9) untuk x = 3 sec θ pada x ≤ −3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pembukaan akar melalui nilai mutlak secara formal.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 11 Subbab E dan Bab 12 Subbab B. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.3 tanda akar. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §3.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuka akar sebagai fungsi positif tanpa memeriksa batasnya, sehingga tanda hasilnya salah di sebagian selang.</p>

  </details>

  <details>
  <summary><h3>F. Pencampuran peubah pada satu baris pekerjaan</h3></summary>


  <p><strong>Catatan:</strong> Mencampurkan peubah x dan u dalam satu integral antara membuat operator diferensial dx atau du kehilangan makna yang sah.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali pencampuran peubah pada satu baris, lalu memperbaiki penulisannya agar konsisten.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peubah lama dan baru pada satu ekspresi</li>
    <li>Penulisan yang konsisten sampai akhir</li>
    <li>Contoh kesalahan pada hasil antara</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pencampuran peubah membuat hasil tidak dapat dinilai dan sering menutupi kekeliruan sebelumnya. Setiap tahap harus ditulis dalam satu peubah saja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan peubah yang dipakai, lalu tulis seluruh tahap dalam peubah itu, kemudian kembalikan di akhir, misalnya hasil antara substitusi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada ∫x² cos(x³) dx, menulis ∫x² cos u du mencampurkan x dan u; bentuk sah setelah u = x³, du = 3x² dx ialah (1/3)∫cos u du = (1/3) sin u + C = (1/3) sin(x³) + C. Latihan: rapikan langkah campuran pada ∫(2x + 1)√(x² + x) dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pencampuran peubah melalui notasi turunan; prinsipnya sama, yaitu satu peubah per tahap.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 7 Subbab B dan Bab 11 Subbab B. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.5 pencampuran peubah. Pembanding: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §7.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan hasil antara dalam dua peubah, sehingga hasil akhirnya tidak dapat ditafsirkan.</p>

  </details>

  <details>
  <summary><h3>G. Kasus batas: kekeliruan yang tidak tertangkap penurunan</h3></summary>


  <p><strong>Catatan:</strong> Penurunan hasil tidak mendeteksi hilangnya konstanta nilai mutlak |...| atau pelanggaran domain di titik diskontinuitas pada batas tentu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kekeliruan yang tidak tertangkap oleh penurunan, lalu memilih pemeriksaan tambahan yang sesuai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kekeliruan pada batas integral tentu</li>
    <li>Kekeliruan pada daerah asal fungsi</li>
    <li>Pemeriksaan nilai dan domain sebagai tambahan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian kekeliruan tidak terlihat pada penurunan antiturunan, misalnya kekeliruan batas atau daerah asal. Pemeriksaan nilai dan domain menangkap kekeliruan semacam itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa nilai pada satu titik, lalu periksa domain hasilnya, kemudian bandingkan dengan soal, misalnya integral tentu pada selang tertentu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫₁² dx/x = ln 2 − ln 1 = ln 2 sah, tetapi memakai antiturunan ln|x| pada ∫₋₁² dx/x menghasilkan nilai keliru ln 2 − ln 1 = ln 2 karena integral melewati singularitas x = 0 (dan menghilangkan nilai mutlak pada ln x gagal di x &lt; 0). Latihan: periksa batas domain ∫₋₂⁻¹ dx/x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan melalui grafik; cara itu menjadi bahan Buku 13 Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 19 dan menjadi jembatan ke Bab 20. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.5 batas pemeriksaan. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §3.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan penurunan sebagai satu-satunya pemeriksaan, sehingga kekeliruan batas dan domain lolos.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Studi Kasus: Menyelesaikan Integral Rumit Bertahap</h2></summary>

<p><strong>Catatan:</strong> Bab ini menutup buku dengan empat kasus utuh. Setiap kasus dikerjakan dari pembacaan bentuk sampai pemeriksaan hasil, dan setiap keputusan teknik dicatat alasannya.</p>

  <details>
  <summary><h3>A. Kasus 1: hasil kali polinomial dan logaritma</h3></summary>


  <p><strong>Catatan:</strong> Kasus campuran polinomial dan logaritma ditangani dengan memilih u = ln(g(x)) dan dv = P(x) dx sebelum menyederhanakan hasil bagi polinomial.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan ∫x² ln x dx secara utuh, lalu mencatat alasan pemilihan setiap langkah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan parsial dengan ln x sebagai u</li>
    <li>Penurunan pangkat polinomial setelahnya</li>
    <li>Contoh lengkap dari awal sampai pemeriksaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integran hasil kali polinomial dan logaritma dibaca sebagai tanda parsial, karena logaritma tidak memiliki bentuk dasar yang langsung. Setelah satu tahap, sisanya menjadi pangkat yang mudah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tetapkan u = ln x dan dv = x² dx, lalu kerjakan parsialnya, kemudian periksa hasilnya dengan penurunan, misalnya x² ln x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫x² ln x dx = (x³/3) ln x − x³/9 + C. Latihan: kerjakan ∫x ln x dx dengan cara yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan u yang lain; pilihan itu memperpanjang pekerjaan tanpa mengubah hasil.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 3 Subbab A dan Bab 14 Subbab A. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.5 studi kasus logaritma. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §3.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih polinomial sebagai u, sehingga logaritma harus diintegrasikan dan tidak memiliki bentuk dasar.</p>

  </details>

  <details>
  <summary><h3>B. Kasus 2: hasil bagi dengan penyebut berfaktor campuran</h3></summary>


  <p><strong>Catatan:</strong> Penyebut campuran faktor linear dan kuadrat tak tereduksi menuntut verifikasi koefisien lewat substitusi akar real dan penyamaan koefisien.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan ∫(x + 1)/((x − 1)(x² + 1)) dx secara utuh melalui penguraian, lalu memeriksa konstantanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk penguraian dengan suku linear dan suku kuadrat</li>
    <li>Penentuan konstanta melalui substitusi titik nol</li>
    <li>Contoh lengkap sampai bentuk arctangen</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penyebut campuran menuntut penguraian dengan dua jenis suku. Penentuan konstanta dimulai dari faktor linear yang titik nolnya mudah dipakai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan bentuk penguraiannya, lalu tentukan konstantanya, kemudian integrasikan setiap sukunya, misalnya (x + 1)/((x − 1)(x² + 1)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan x = 1 diperoleh A = 1, dan penyamaan koefisien memberi B = −1 serta C = 0 sehingga (x + 1)/((x − 1)(x² + 1)) = 1/(x − 1) − x/(x² + 1); integralnya adalah ln|x − 1| − ½ ln(x² + 1) + C. Latihan: kerjakan ∫(x − 1)/((x + 1)(x² + 4)) dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penyelesaian sistem melalui matriks; substitusi titik nol sudah cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 9 Subbab D dan Bab 14 Subbab C. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.5 studi kasus penyebut campuran. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §3.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan suku kuadrat pada penguraian, sehingga sistemnya tidak memiliki cukup konstanta.</p>

  </details>

  <details>
  <summary><h3>C. Kasus 3: bentuk berakar dengan pelengkapan kuadrat</h3></summary>


  <p><strong>Catatan:</strong> Bentuk berakar dengan suku linear x memerlukan pelengkapan kuadrat di dalam akar sebelum memilih substitusi trigonometri yang tepat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan ∫√(x² + 4x + 5) dx secara bertahap, lalu menyusun hasil akhirnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pelengkapan kuadrat di dalam akar</li>
    <li>Substitusi tangen setelah bentuk baku terlihat</li>
    <li>Pengembalian hasil melalui segitiga bantu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk berakar dengan suku linear disusun menjadi bentuk baku lebih dahulu. Substitusi trigonometri baru dipilih setelah bentuk bakunya terlihat jelas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama lengkapi kuadratnya, lalu pilih substitusi tangen, kemudian kembalikan hasilnya ke x, misalnya x² + 4x + 5.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: x² + 4x + 5 = (x + 2)² + 1; substitusi x + 2 = tan θ memberi ∫sec³θ dθ = ½((x + 2)√(x² + 4x + 5) + ln|x + 2 + √(x² + 4x + 5)|) + C. Latihan: susun √(x² − 2x + 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas hasil akhir secara rinci; bentuk itu panjang dan pola langkahnya sudah lengkap.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 16 Subbab A dan Bab 12 Subbab A. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.5 studi kasus bentuk berakar. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §3.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih substitusi sebelum pelengkapan kuadrat, sehingga akarnya tidak terhapus.</p>

  </details>

  <details>
  <summary><h3>D. Kasus 4: integral tentu dengan dua teknik</h3></summary>


  <p><strong>Catatan:</strong> Integral tentu dengan dua teknik menuntut pencatatan batas pada setiap substitusi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan integral tentu yang menuntut dua teknik, lalu menilai hasilnya pada batas yang diberikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan teknik pada integral tentu</li>
    <li>Penggantian batas pada setiap substitusi dan pelengkapan kuadrat</li>
    <li>Contoh ∫₀² (x + 3)/(x² + 2x + 2) dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada integral tentu ∫_a^b f(x) dx yang memadukan dua teknik, setiap substitusi u = g(x) mengubah batas [a, b] menjadi [g(a), g(b)] secara konsisten.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pecah pembilang menjadi turunan penyebut dan sisa konstanta, lalu selesaikan suku pertama dengan substitusi dan suku kedua dengan pelengkapan kuadrat, kemudian nilai pada batasnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫₀² (x + 3)/(x² + 2x + 2) dx dipecah menjadi ½∫₀² (2x + 2)/(x² + 2x + 2) dx + 2∫₀² dx/((x + 1)² + 1) = [½ ln(x² + 2x + 2)]₀² + [2 arctan(x + 1)]₀² = ½ ln 5 + 2 arctan 3 − π/2. Latihan: hitung ∫₀¹ (x + 2)/(x² + 2x + 5) dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penilaian melalui antiturunan tanpa penggantian batas; kedua cara sah dan hasilnya sama.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 1 Subbab A dan Bab 16 Subbab C. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.5 studi kasus integral tentu dua teknik. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §3.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai hasil pada batas lama setelah peubahnya berganti, sehingga nilainya tidak sesuai selang asli.</p>

  </details>

  <details>
  <summary><h3>E. Pola pemeriksaan pada setiap kasus</h3></summary>


  <p><strong>Catatan:</strong> Setiap studi kasus ditutup dengan verifikasi silang: penurunan kembali untuk integral tak tentu atau pembandingan batas numerik pada integral tentu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan pola pemeriksaan yang sama pada keempat kasus, lalu menyusun catatan pemeriksaan sendiri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan melalui penurunan, nilai, dan domain</li>
    <li>Urutan pemeriksaan yang hemat waktu</li>
    <li>Contoh penerapan pada Kasus 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keempat kasus diperiksa dengan pola yang sama: turunkan hasilnya, periksa nilai pada satu titik, lalu periksa domainnya. Pola itu menangkap hampir seluruh kekeliruan yang mungkin.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama turunkan hasilnya, lalu uji satu nilai, kemudian periksa domain, misalnya hasil Kasus 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hasil (x³/3) ln x − x³/9 diturunkan kembali menjadi x² ln x. Latihan: periksa hasil Kasus 2 pada x = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan melalui perangkat lunak; pola ini dirancang untuk perhitungan tangan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 19 Subbab A sampai G dan menjadi penutup. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.5 pola pemeriksaan. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §3.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewati pemeriksaan domain, sehingga hasil yang tidak berlaku pada sebagian selang tetap dilaporkan.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: kasus yang berakhir tanpa antiturunan dasar</h3></summary>


  <p><strong>Catatan:</strong> Integran yang tidak tertutup dalam fungsi dasar setelah seluruh hierarki dicoba harus dinyatakan jelas batasnya dan dialihkan ke pendekatan numerik atau deret.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kasus yang berakhir tanpa antiturunan dasar, lalu menyatakan hasil akhir yang jujur beserta jalan pendekatannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh ∫(eˣ − 1)/x dx dan ∫dx/ln x</li>
    <li>Pernyataan batas dan jalan pendekatan</li>
    <li>Penutupan rangkaian teknik integrasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tidak setiap integran mencapai antiturunan dalam fungsi dasar, walaupun seluruh teknik sudah dicoba. Menyatakan batas itu secara jujur adalah bagian dari penguasaan teknik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pastikan seluruh tingkat hierarki sudah dicoba, lalu pilih jalan pendekatan, kemudian nyatakan batasnya, misalnya (eˣ − 1)/x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫(eˣ − 1)/x dx dan ∫dx/ln x tidak tertutup dalam fungsi dasar, tetapi integral tentunya dapat dihampiri secara numerik (misalnya ∫₀¹ (eˣ − 1)/x dx ≈ 1,3179 dan ∫₂³ dx/ln x ≈ 1,1184). Latihan: tentukan status ∫cos(eˣ) dx dan hampiri nilainya pada [0, 1].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi khusus secara rinci; bentuk itu di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 20 dan seluruh Buku 11 serta mengarahkan ke Buku 12. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.5 penutup batas teknik. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §3.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan antiturunan yang tidak ada, sehingga hasilnya tidak dapat diperiksa dengan penurunan.</p>

  </details>

</details>
