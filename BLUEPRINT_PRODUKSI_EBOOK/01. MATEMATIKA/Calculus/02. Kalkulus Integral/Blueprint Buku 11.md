<h1>Teknik Integrasi: Substitusi, Parsial, Trigonometri, dan Pecahan Parsial beserta Strategi Memilihnya</h1>

<p><strong>Catatan:</strong> Batas: buku ini membangun seluruh teknik integrasi pada satu peubah beserta strategi memilih dan memeriksanya. Integral tentu beserta teorema dasarnya menjadi milik Buku 10, integral tak wajar menjadi milik Buku 12, aplikasi geometri menjadi milik Buku 13, aplikasi fisika menjadi milik Buku 14, dan integral lipat menjadi milik Buku 19. Bukti formal atas setiap rumus tidak dituntut di sini.</p>

<h2>Daftar Bab Buku 11</h2>

<p><strong>Batas Cakupan:</strong> Buku “Teknik Integrasi” menguraikan 20 bab berikut: Bab 1 Substitusi sebagai Balikan Aturan Rantai; Bab 2 Substitusi untuk Bentuk Berakar dan Berpangkat Pecahan; Bab 3 Integrasi Parsial: Dasar dan Pemilihan u serta dv; Bab 4 Integrasi Parsial Berulang dan Bentuk Siklik; Bab 5 Integral Pangkat Sinus dan Kosinus; Bab 6 Hasil Kali ke Jumlah dan Identitas Trigonometri; Bab 7 Substitusi Tangen Separuh; Bab 8 Penguraian Pecahan Parsial dengan Faktor Linier; Bab 9 Pecahan Parsial: Faktor Berulang dan Kuadrat Tak Tereduksi; Bab 10 Pecahan Parsial: Pembagian Polinomial dan Derajat Pembilang; Bab 11 Substitusi Trigonometri untuk Bentuk a² − x²; Bab 12 Substitusi Trigonometri untuk Bentuk x² ± a²; Bab 13 Rasionalisasi dan Bentuk Akar Kubik; Bab 14 Menggabungkan Teknik dalam Satu Integral; Bab 15 Peta Keputusan Memilih Teknik; Bab 16 Teknik pada Integral Tentu dan Evaluasi Batas; Bab 17 Tabel Integrasi dan Sistem Aljabar Komputer; Bab 18 Perbandingan Efisiensi Teknik pada Contoh yang Sama; Bab 19 Kesalahan Umum Penerapan Teknik Integrasi; Bab 20 Studi Kasus: Menyelesaikan Integral Rumit Bertahap. Kedua puluh bab itu seluruhnya menjadi cakupan buku ini. Buku lain dalam rumpun 02. Kalkulus Integral — Buku 09 Integral Tak Tentu dan Antiturunan, Buku 10 Integral Tentu dan Teorema Dasar Kalkulus, Buku 12 Integral Tak Wajar, Buku 13 Aplikasi Integral pada Luas, Volume, dan Panjang Kurva, Buku 14 Aplikasi Integral pada Kerja, Massa, dan Nilai Rata-Rata — membahas pokoknya masing-masing dan tidak diulang di sini. Buku 04 dan Buku 07 pada rumpun 01 memuat prasyarat yang dipakai, yaitu aturan diferensiasi dan invers fungsi trigonometri.</p>

<details>
<summary><h2>Bab 1: Substitusi sebagai Balikan Aturan Rantai</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka ini menempatkan substitusi sebagai pembalikan aturan rantai, bukan sebagai trik. Dari situ diturunkan cara memilih peubah bantu dan cara memeriksa hasilnya.</p>

  <details>
  <summary><h3>A. Mengapa substitusi membalik aturan rantai</h3></summary>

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
  <p>Subbab ini memakai aturan rantai Buku 04 Bab 3 dan menjadi dasar seluruh bab. Sumber: Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.5 aturan substitusi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih peubah bantu yang bukan fungsi dalam, sehingga faktor turunannya tidak muncul dan integran tidak tersederhanakan.</p>

  </details>

  <details>
  <summary><h3>B. Langkah baku substitusi dan pengembalian peubah</h3></summary>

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
  <p>Pembahasan tidak membahas substitusi ganda; bentuk itu dibahas pada Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi pola kerja bab ini. Sumber: Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §7.1 langkah substitusi.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti integran tanpa mengganti diferensialnya, sehingga dx tertinggal dan hasilnya salah.</p>

  </details>

  <details>
  <summary><h3>C. Menyesuaikan faktor konstanta pada substitusi</h3></summary>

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
  <p>Subbab ini memakai Subbab B dan menjadi keterampilan kunci. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §5.3 penyesuaian konstanta.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengeluarkan faktor peubah dari integral seolah konstanta, sehingga hasilnya tidak sah.</p>

  </details>

  <details>
  <summary><h3>D. Ketika peubah masih tersisa: menyelesaikan x dalam u</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan sisa peubah melalui peubah bantu, lalu melanjutkan integrasi sampai selesai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyelesaian u = g(x) untuk x</li>
    <li>Penggantian sisa peubah dengan bentuk dalam u</li>
    <li>Contoh ∫x√(x + 1) dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila setelah substitusi masih ada peubah asal, peubah itu harus dinyatakan melalui u. Penyelesaian u = g(x) memberi bentuk penggantinya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tetapkan u, lalu selesaikan x dalam u bila perlu, kemudian ganti seluruh sisa peubah, misalnya u = x + 1 pada x√(x + 1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫x√(x + 1) dx = 2(x + 1)^{5/2}/5 − 2(x + 1)^{3/2}/3 + C. Latihan: kerjakan ∫x(x − 2)⁴ dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penyelesaian yang memerlukan akar bertanda ganda; bentuk itu memerlukan pemecahan selang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan menjadi perluasan langkah baku. Sumber: Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.5 substitusi dengan penyelesaian x.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan sisa peubah di dalam integral, sehingga integralnya tidak dapat diselesaikan.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: substitusi yang tidak memperbaiki bentuk</h3></summary>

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
  <p>Contoh: ∫x² cos(x²) dx tidak tersederhanakan dengan u = x² karena sisa x tidak dapat dinyatakan dengan mudah. Latihan: tentukan apakah ∫x³ e^{x²} dx dapat disubstitusi.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memberi teknik lain pada subbab ini; teknik parsiil dibahas pada Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 1 dan menandai batas substitusi. Sumber: Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §5.3 batas substitusi.</p>
  <h4>Kesalahan umum</h4>
  <p>Melanjutkan substitusi yang gagal karena sudah terlanjur menulis u, sehingga pekerjaan tidak pernah selesai.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Substitusi untuk Bentuk Berakar dan Berpangkat Pecahan</h2></summary>

<p><strong>Catatan:</strong> Bab ini memakai substitusi untuk menghapus akar dari integran. Polanya sederhana tetapi sangat sering muncul, terutama pada bentuk akar yang membungkus fungsi linear.</p>

  <details>
  <summary><h3>A. Substitusi untuk menghapus akar linear</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan substitusi u sama dengan bentuk berakar, lalu menyelesaikan sisa peubah dan mengintegrasikan hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penetapan u sebagai bentuk akar</li>
    <li>Penyelesaian x dalam u untuk menghapus sisa peubah</li>
    <li>Contoh ∫√(x + 4) dx dan ∫x√(x + 1) dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mengganti bentuk akar dengan peubah bantu menghapus akar dari integran. Sisa peubah dinyatakan melalui u, sehingga integralnya menjadi bentuk pangkat biasa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tetapkan u sama dengan akar, lalu selesaikan x dalam u, kemudian ganti seluruh integran, misalnya u = √(x + 1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫√(x + 4) dx = (2/3)(x + 4)^{3/2} + C. Latihan: kerjakan ∫x√(x + 1) dx dengan u = √(x + 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas akar yang membungkus bentuk kuadrat; bentuk itu memerlukan substitusi trigonometri pada Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 1 Subbab D dan menjadi pola dasar bab ini. Sumber: Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.5 substitusi bentuk berakar.</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan u sama dengan isi akar, sehingga akarnya tetap tertinggal dan bentuknya tidak menjadi sederhana.</p>

  </details>

  <details>
  <summary><h3>B. Bentuk akar berpangkat dan pangkat pecahan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan akar berpangkat sebagai pangkat pecahan, lalu memakai substitusi untuk menyederhanakan pangkatnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penulisan ∛(x²) sebagai x^{2/3}</li>
    <li>Substitusi untuk menyatukan pangkat</li>
    <li>Contoh ∫x^{1/2}(1 + x^{1/3}) dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk yang memuat beberapa pangkat pecahan sering disederhanakan dengan substitusi yang menyatukan pangkatnya. Setelah itu integran menjadi polinomial dalam peubah bantu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan kelipatan pangkat bersama, lalu tetapkan substitusinya, kemudian integrasikan sebagai polinomial, misalnya u = x^{1/6}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: substitusi u = x^{1/6} mengubah x^{1/2} dan x^{1/3} menjadi pangkat bulat dalam u. Latihan: tentukan substitusi untuk x^{1/2} dan x^{1/4}.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pangkat irasional; bentuk itu di luar jangkauan teknik substitusi sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 1 Subbab C dan Buku 09 Bab 4 Subbab D. Sumber: Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §7.2 pangkat pecahan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai substitusi yang menyatukan sebagian pangkat saja, sehingga sebagian akar masih tertinggal.</p>

  </details>

  <details>
  <summary><h3>C. Akar di penyebut dan bentuk rasionalisasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani akar yang berada di penyebut melalui perkalian bentuk sekawan, lalu mengintegrasikan hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perkalian dengan bentuk sekawan</li>
    <li>Penghilangan akar dari penyebut</li>
    <li>Contoh ∫dx/(√x + 1)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Akar di penyebut dapat dihilangkan dengan mengalikan pembilang dan penyebut dengan bentuk sekawannya. Setelah itu integran menjadi bentuk yang dapat disubstitusi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kalikan dengan sekawan penyebutnya, lalu sederhanakan, kemudian integrasikan, misalnya 1/(√x + 1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫dx/(√x + 1) = 2√x − 2 ln(√x + 1) + C. Latihan: kerjakan ∫dx/(√x + 4).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sekawan yang memuat akar pangkat tiga; bentuk itu dibahas pada Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi teknik pendahuluan. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §5.5 bentuk sekawan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan dengan sekawan pembilang, sehingga bentuknya tidak berubah menjadi lebih sederhana.</p>

  </details>

  <details>
  <summary><h3>D. Substitusi dengan bentuk akar yang memuat kuadrat</h3></summary>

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
  <p>Contoh: √(1 − x²) memerlukan x = sin θ, sedangkan √(x + 1) cukup memakai u = √(x + 1). Latihan: tentukan teknik untuk √(9 − x²).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengerjakan substitusi trigonometri di sini; tekniknya dibahas pada Bab 11 dan Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi peta menuju Bab 11. Sumber: Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.3 pengantar substitusi trigonometri.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai substitusi linear pada akar kuadrat, sehingga akarnya tidak pernah hilang.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: substitusi yang menambah syarat domain</h3></summary>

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
  <p>Contoh: hasil antiturunan yang diperoleh melalui u = √x hanya sah untuk x ≥ 0. Latihan: tentukan syarat pada substitusi u = √(x − 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perluasan hasil ke x negatif; perluasan itu menuntut pemeriksaan terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 2 dan menjadi peringatan bagi Bab 19. Sumber: Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §5.5 syarat domain substitusi akar.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan syarat akar, sehingga hasilnya dipakai di luar domain yang sah.</p>

  </details>

</details>
