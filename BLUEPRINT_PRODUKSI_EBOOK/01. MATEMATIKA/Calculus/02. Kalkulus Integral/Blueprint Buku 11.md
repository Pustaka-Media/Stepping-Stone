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

<details>
<summary><h2>Bab 3: Integrasi Parsial: Dasar dan Pemilihan u serta dv</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan rumus integrasi parsial dari aturan hasil kali, lalu melatih pemilihan bagian yang diturunkan dan bagian yang diintegrasikan. Pemilihan itulah yang menentukan berhasil atau tidaknya cara ini.</p>

  <details>
  <summary><h3>A. Rumus integrasi parsial dari aturan hasil kali</h3></summary>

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
  <p>Subbab ini memakai aturan hasil kali Buku 04 Bab 3 dan menjadi dasar seluruh bab. Sumber: Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.1 rumus integrasi parsial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar peran u dan dv, sehingga integral baru menjadi lebih rumit daripada aslinya.</p>

  </details>

  <details>
  <summary><h3>B. Memilih u dengan patokan LIATE</h3></summary>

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
  <p>Subbab ini memakai Subbab A dan menjadi patokan kerja. Sumber: Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §7.1 pemilihan u.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih u dari jenis eksponensial, sehingga turunannya tidak menyederhanakan bentuk integral baru.</p>

  </details>

  <details>
  <summary><h3>C. Bentuk yang memerlukan parsial sekali dan berhenti</h3></summary>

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
  <p>Contoh: ∫ln x dx = x ln x − x + C. Latihan: kerjakan ∫x e^{2x} dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bentuk yang memerlukan parsial berulang; bentuk itu dibahas pada Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan menjadi penerapan pertama. Sumber: Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §5.4 parsial sekali.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengulang parsial pada integral yang sudah termasuk bentuk dasar, sehingga pekerjaan berputar tanpa hasil.</p>

  </details>

  <details>
  <summary><h3>D. Parsial pada integral dengan batas</h3></summary>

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
  <p>Contoh: ∫₀¹ x e^x dx = 1. Latihan: hitung ∫₁^e ln x dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan mana yang lebih murah antara parsial dan substitusi pada integral tentu; perbandingan itu dibahas pada Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 10 Bab 7 dan Subbab A. Sumber: Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §3.1 parsial pada integral tentu.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai batas hanya pada suku uv tanpa menilai integral sisanya, sehingga hasilnya tidak lengkap.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: pemilihan yang membuat integral berputar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali pemilihan u dan dv yang menghasilkan bentuk berputar, lalu memperbaikinya dengan menukar peran keduanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gejala: integral baru menyerupai integral awal dengan peran tertukar</li>
    <li>Perbaikan: tukar pilihan u dan dv</li>
    <li>Contoh ∫e^x cos x dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian pemilihan menghasilkan integral baru yang menyerupai aslinya. Menukar peran u dan dv biasanya memperbaiki keadaan itu, dan bentuk sikliknya diselesaikan pada Bab 4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa bentuk integral baru, lalu tukar pilihan bila perlu, kemudian periksa apakah integralnya menjadi lebih sederhana, misalnya e^x cos x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada ∫e^x cos x dx pemilihan u = e^x membuat bentuk berputar, sehingga urutan LIATE perlu diikuti. Latihan: tentukan pilihan u untuk ∫e^x sin x dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menyelesaikan bentuk siklik di sini; penyelesaiannya ada pada Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 3 dan menjadi jembatan ke Bab 4. Sumber: Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.1 kesalahan pemilihan u.</p>
  <h4>Kesalahan umum</h4>
  <p>Mempertahankan pilihan yang membuat bentuk berputar, sehingga integralnya tidak pernah selesai.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Integrasi Parsial Berulang dan Bentuk Siklik</h2></summary>

<p><strong>Catatan:</strong> Bab ini menggarap dua keadaan lanjut: bentuk yang memerlukan beberapa kali parsial, dan bentuk yang kembali ke dirinya sendiri sehingga harus diselesaikan sebagai persamaan.</p>

  <details>
  <summary><h3>A. Parsial berulang pada pangkat polinomial</h3></summary>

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
  <p>Subbab ini memakai Bab 3 Subbab B dan menjadi penerapan berulang. Sumber: Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.1 parsial berulang.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti setelah satu kali parsial pada polinomial berpangkat dua, sehingga integral sisanya masih memuat x.</p>

  </details>

  <details>
  <summary><h3>B. Bentuk siklik dan penyelesaian sebagai persamaan</h3></summary>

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
  <p>Subbab ini memakai Bab 3 Subbab E dan menjadi inti bab ini. Sumber: Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §7.1 bentuk siklik.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang integral awal dari persamaan karena dianggap sudah selesai, sehingga hasilnya kehilangan separuh nilainya.</p>

  </details>

  <details>
  <summary><h3>C. Bentuk siklik dengan koefisien dan pemeriksaan hasil</h3></summary>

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
  <p>Subbab ini memakai Subbab B dan menjadi latihan ketelitian. Sumber: Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §5.4 bentuk siklik berkoefisien.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membagi dengan koefisien hasil, sehingga turunannya menjadi kelipatan dari integran.</p>

  </details>

  <details>
  <summary><h3>D. Parsial pada bentuk logaritma dan invers trigonometri</h3></summary>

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
  <p>Subbab ini memakai Subbab A dan menjadi perluasan pemakaian parsial. Sumber: Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §3.1 parsial dengan dv = dx.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap integran satu fungsi tidak dapat diparsialkan, sehingga bentuk itu ditinggalkan tanpa alasan.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: parsial berulang yang tidak pernah berhenti</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali bentuk yang tidak berhenti setelah beberapa kali parsial, lalu memilih penyelesaian berupa persamaan atau penghentian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ciri: pangkat atau jenis fungsi tidak berkurang</li>
    <li>Pilihan: persamaan siklik atau deret</li>
    <li>Contoh ∫x³ sin x dx dan ∫e^{x²} dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian bentuk tidak berhenti setelah beberapa kali parsial karena jenis fungsinya tidak berubah. Pada bentuk semacam itu, penyelesaian berupa persamaan atau penghentian lebih tepat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa apakah pangkat berkurang, lalu periksa apakah bentuknya kembali ke awal, kemudian pilih penyelesaiannya, misalnya x³ sin x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫x³ sin x dx berhenti setelah tiga kali parsial, sedangkan ∫e^{x²} dx tidak tertutup. Latihan: tentukan apakah ∫x² ln x dx berhenti.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penyelesaian melalui deret; bentuk itu menjadi bahan Buku 32.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 4 dan menjadi peringatan bagi Bab 15. Sumber: Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.1 batas parsial berulang.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengulang parsial tanpa batas pada bentuk yang tidak tertutup, sehingga pekerjaan tidak pernah selesai.</p>

  </details>

</details>
