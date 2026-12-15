<h1>Pola Bilangan dan Barisan</h1>

<h2>Daftar Bab Buku 38</h2>

<p><strong>Batas Cakupan:</strong> Buku "Pola Bilangan dan Barisan" menguraikan 18 bab berikut: Bab 1 Mengenali pola; Bab 2 Barisan aritmatika; Bab 3 Jumlah suku barisan aritmatika; Bab 4 Barisan geometri; Bab 5 Barisan bertingkat; Bab 6 Pola dua aturan bergantian; Bab 7 Pola pada susunan benda; Bab 8 Pola pada tabel; Bab 9 Pola berulang bercabang; Bab 10 Menebak suku ke-n tanpa rumus; Bab 11 Pola pada sisa pembagian; Bab 12 Pola pada bilangan kuadrat; Bab 13 Pola pada segitiga bilangan; Bab 14 Taksiran suku besar; Bab 15 Kesalahan lazim pada pola; Bab 16 Soal cerita pola; Bab 17 Proyek galeri pola; Bab 18 Menguji pola dan barisan — seluruhnya dibatasi pada judul bab tersebut. Buku-buku lain dalam kelompok 09. Penalaran &amp; Olimpiade Aritmatika yang sama — Buku 39 ("Teka-teki Aritmatika"); Buku 40 ("Strategi Menghitung Cepat"); Buku 41 ("Soal Olimpiade Tingkat Dasar"); Buku 42 ("Pembuktian dan Penalaran") — membahas pokoknya masing-masing dan tidak diulang di sini. Ke-18 bab tersebut seluruhnya merupakan cakupan buku ini.</p>

<details>
<summary><h2>Bab 1: Mengenali pola</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan pengamatan pola secara sistematis mulai dari blok simbol berulang, barisan naik/turun, selisih konstan, perumusan aturan, hingga penerapannya pada siklus jadwal harian. Pembahasan difokuskan pada keterampilan identifikasi awal sebelum masuk ke rumus formal barisan aritmatika di Bab 2.</p>

  <details>
  <summary><h3>A. Pola gambar dan simbol berulang</h3></summary>
  <p><strong>Catatan:</strong> Memetakan blok berulang berhingga pada deretan simbol non-numerik dan menentukan simbol pada posisi jauh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi blok inti berulang berpanjang p dan menentukan elemen pada posisi ke-n tanpa mendaftar seluruh suku secara manual.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi blok periode terkecil (unit pengulangan dasar)</li>
    <li>Pemetaan posisi ke-1 hingga ke-p pada satu blok penuh</li>
    <li>Penentuan elemen ke-n menggunakan sisa pembagian n oleh p</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Blok berulang adalah susunan terurut berhingga B = (b<sub>1</sub>, b<sub>2</sub>, ..., b<sub>p</sub>) dengan panjang periode p &ge; 2 yang diulang terus-menerus. Posisi ke-n memenuhi u<sub>n</sub> = b<sub>r</sub> dengan r = n mod p jika bersisa 1..p-1, dan r = p jika n habis dibagi p.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Baca deretan dari kiri dan cari pengulangan pertama yang utuh. 2. Hitung panjang blok p. 3. Bagi n dengan p untuk memperoleh sisa r. 4. Jika r = 0, pilih elemen terakhir blok (b<sub>p</sub>); jika r &gt; 0, pilih b<sub>r</sub>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Deretan ▲, ●, ■, ▲, ●, ■, ... memiliki p = 3 dengan blok (▲, ●, ■). Untuk posisi ke-20: 20 = 3 &times; 6 + 2, sisa r = 2, maka elemen ke-20 adalah ●. Latihan: Tentukan simbol ke-36 pada deretan ★, ◇, ○, △, ★, ◇, ○, △, .... Kunci: 36 dibagi 4 bersisa 0, sehingga simbol ke-36 adalah △.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada pola periodik murni tanpa awalan tak berulang dan tanpa pencabangan kondisi; pola dengan pra-periode dan cabang dibahas di Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pijakan awal pengamatan keteraturan sebelum beralih ke pola bilangan naik pada Subbab 1.B. Sumber: Susanto, D., dkk. (2021), <i>Matematika untuk SMA/SMK/MAK Kelas XI</i>, Pusat Kurikulum dan Perbukuan Kemendikbudristek.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sisa pembagian 0 berarti elemen pertama blok (indeks 0), padahal penomoran posisi dimulai dari 1 sehingga sisa 0 merujuk ke elemen ke-p.</p>
  </details>

  <details>
  <summary><h3>B. Pola bilangan naik dan turun</h3></summary>
  <p><strong>Catatan:</strong> Membedakan barisan yang sekadar naik atau turun secara monoton dari barisan yang memiliki perubahan seragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji kemonotonan suatu barisan bilangan dan membedakan barisan naik berselisih tetap dari barisan naik berselisih berubah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengujian syarat naik ketat u<sub>n+1</sub> &gt; u<sub>n</sub> dan turun ketat u<sub>n+1</sub> &lt; u<sub>n</sub></li>
    <li>Pengamatan besar loncatan antarsuku bersebelahan</li>
    <li>Klasifikasi awal: naik beraturan tetap, naik makin cepat, atau turun bertahap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Barisan (u<sub>n</sub>) dikatakan naik ketat jika u<sub>n+1</sub> &minus; u<sub>n</sub> &gt; 0 untuk setiap n &ge; 1, dan turun ketat jika u<sub>n+1</sub> &minus; u<sub>n</sub> &lt; 0 untuk setiap n &ge; 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung selisih d<sub>k</sub> = u<sub>k+1</sub> &minus; u<sub>k</sub> untuk setiap pasangan suku berurutan. 2. Periksa tanda seluruh d<sub>k</sub> (semua positif berarti naik; semua negatif berarti turun). 3. Bandingkan nilai d<sub>k</sub> apakah sama atau berubah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 4, 7, 12, 19, selisihnya adalah +3, +5, +7; semua positif sehingga naik ketat dengan loncatan membesar, maka suku ke-5 adalah 19 + 9 = 28. Latihan: Periksa apakah 50, 44, 39, 35, ... turun ketat dan tentukan suku ke-5. Kunci: Selisih &minus;6, &minus;5, &minus;4 (semua negatif), suku ke-5 = 35 &minus; 3 = 32.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum membahas rumus suku ke-n barisan kuadratik atau eksponensial; fokus pada klasifikasi arah dan laju perubahan.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pengamatan keteraturan dari Subbab 1.A dan mempersiapkan konsep selisih konstan di Subbab 1.C. Sumber: Kirk, D. (2023), <i>Contemporary Mathematics</i>, Bag. 3.10 Arithmetic Sequences, OpenStax (https://openstax.org/books/contemporary-mathematics/pages/3-10-arithmetic-sequences).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan setiap barisan naik sebagai barisan aritmatika tanpa memeriksa apakah selisihnya benar-benar konstan.</p>
  </details>

  <details>
  <summary><h3>C. Pola berselisih tetap</h3></summary>
  <p><strong>Catatan:</strong> Mengenali ciri khas pola penjumlahan atau pengurangan konstan sebelum diformalkan sebagai barisan aritmatika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan suatu barisan memiliki selisih tetap dan memperpanjangnya beberapa langkah ke depan maupun ke belakang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi kesamaan selisih pada minimal tiga pasangan suku berurutan</li>
    <li>Penentuan suku berikutnya dengan penjumlahan beda konstan</li>
    <li>Penelusuran mundur ke suku sebelumnya dengan pengurangan beda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selisih tetap (konstan) terjadi apabila d = u<sub>2</sub> &minus; u<sub>1</sub> = u<sub>3</sub> &minus; u<sub>2</sub> = ... = u<sub>k+1</sub> &minus; u<sub>k</sub> bernilai sama untuk seluruh suku yang diketahui.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung u<sub>2</sub> &minus; u<sub>1</sub> dan u<sub>3</sub> &minus; u<sub>2</sub>. 2. Jika sama, uji pasangan berikutnya u<sub>4</sub> &minus; u<sub>3</sub>. 3. Tambah d berulang kali untuk suku maju, atau kurangi d untuk melacak suku sebelumnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Barisan 13, 21, 29, 37 memiliki selisih tetap +8, sehingga dua suku berikutnya adalah 45 dan 53. Latihan: Diketahui ..., 17, 23, 29, 35 memiliki selisih tetap; tentukan suku tepat sebelum 17 dan suku sesudah 35. Kunci: d = 6; suku sebelum 17 adalah 11 dan sesudah 35 adalah 41.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup ekstensi langkah dekat secara langsung tanpa menurunkan rumus umum suku ke-n.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung dari Subbab 1.B menuju penyusunan aturan pembentuk pola pada Subbab 1.D serta Bab 2. Sumber: Istiqomah (2020), <i>Modul Pembelajaran SMA Matematika Umum Kelas XI: Barisan dan Deret</i>, Kemendikbudristek (https://repositori.kemendikdasmen.go.id/21963/).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa selisih dua suku pertama saja sehingga gagal mendeteksi perubahan beda pada suku ketiga.</p>
  </details>

  <details>
  <summary><h3>D. Menemukan aturan pembentuk pola</h3></summary>
  <p><strong>Catatan:</strong> Membedakan cara menyatakan pola melalui hubungan antarsuku yang berdekatan dan melalui nomor urut posisi suku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan aturan pembentuk pola baik dalam bentuk langkah berantai dari suku sebelumnya maupun aturan langsung dari nomor urut n.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan aturan rekursif dari u<sub>n</sub> ke u<sub>n+1</sub></li>
    <li>Perumusan aturan eksplisit langsung dari posisi n ke nilai u<sub>n</sub></li>
    <li>Uji kecocokan aturan pada seluruh suku awal yang diberikan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan rekursif menyatakan suku baru sebagai fungsi suku sebelumnya, misalnya u<sub>n+1</sub> = 2u<sub>n</sub> + 1 dengan nilai awal u<sub>1</sub>. Aturan posisi langsung menyatakan u<sub>n</sub> secara eksplisit dalam n, misalnya u<sub>n</sub> = 3n + 2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat pasangan (n, u<sub>n</sub>) dalam dua baris sejajar. 2. Coba nyatakan hubungan u<sub>n</sub> ke u<sub>n+1</sub> (aturan rekursif). 3. Uji hubungan langsung antara indeks n dan nilai u<sub>n</sub> untuk n = 1, 2, 3, 4.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Barisan 5, 8, 11, 14 mempunyai aturan rekursif u<sub>n+1</sub> = u<sub>n</sub> + 3 (u<sub>1</sub> = 5) dan aturan posisi u<sub>n</sub> = 3n + 2 (cek n=4: 3(4)+2 = 14). Latihan: Tuliskan aturan posisi untuk barisan 4, 9, 14, 19, ... dan hitung suku ke-10. Kunci: u<sub>n</sub> = 5n &minus; 1, sehingga u<sub>10</sub> = 49.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada aturan satu operasi atau kombinasi linier sederhana; aturan kuadratik dan bercabang dibahas pada Bab 5 dan Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan temuan Subbab 1.C menjadi kalimat matematika ringkas sebagai bekal Subbab 1.E dan Bab 2. Sumber: Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <i>Concrete Mathematics</i> (ed. ke-2), Addison-Wesley.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan aturan yang hanya cocok untuk n = 1 dan n = 2 tanpa memverifikasinya pada n = 3 dan n = 4.</p>
  </details>

  <details>
  <summary><h3>E. Penerapan pola pengulangan pada jadwal dan siklus</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan konsep siklus berulang pada konteks kalender mingguan, pergantian jaga, dan lampu penanda waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung hari, tanggal siklik, atau status giliran setelah sejumlah hari atau putaran tertentu menggunakan pola periode.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemetaan siklus 7 hari dalam seminggu (Senin=1 hingga Minggu=7/0)</li>
    <li>Penentuan status lampu atau jadwal rotasi berperiode tetap</li>
    <li>Verifikasi mundur pada rentang hari pendek</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk siklus berperiode 7 hari, hari ke-k setelah hari acuan ke-0 memiliki indeks (k mod 7) langkah maju dari hari acuan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan titik acuan sebagai langkah ke-0 atau ke-1 secara konsisten. 2. Hitung selisih langkah k dari acuan. 3. Hitung r = k mod p. 4. Geser tepat r langkah pada daftar siklus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika hari ini Selasa, maka 100 hari lagi: 100 = 7 &times; 14 + 2, bersisa 2 hari setelah Selasa, yaitu Kamis. Latihan: Lampu taman menyala bergantian Merah, Kuning, Hijau, Biru setiap 15 menit mulai pukul 06.00 (Merah). Warna apa yang menyala pada pukul 08.30? Kunci: Selang 150 menit = 10 siklus langkah ke-11 (atau indeks 0-based ke-10); 10 mod 4 = 2, yakni Hijau.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum membahas pertemuan dua siklus berbeda periode secara bersamaan (KPK periode dibahas pada Bab 9 Subbab E).</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan konsep periode Subbab 1.A ke konteks waktu nyata sebelum memasuki pembahasan formal Bab 2. Sumber: Crawford, M. (2011), <i>Introduction to Number Theory</i>, Art of Problem Solving.</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar antara penomoran indeks 0-based (hari ke-0 = hari ini) dan 1-based (suku ke-1 = hari pertama) sehingga hasil bergeser satu hari.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Barisan aritmatika</h2></summary>
<p><strong>Catatan:</strong> Bab ini memformalkan pola berselisih tetap menjadi barisan aritmatika lengkap dengan notasi suku pertama, beda, bentuk rekursif, rumus eksplisit suku ke-n, pencarian indeks suku, dan penyisipan suku baru.</p>

  <details>
  <summary><h3>A. Menentukan suku pertama dan beda barisan</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi parameter dasar a dan b pada barisan aritmatika positif, negatif, maupun pecahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan suku pertama a dan beda b secara akurat dari barisan bilangan naik, turun, maupun konstan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi barisan aritmatika dengan beda konstan b</li>
    <li>Identifikasi kasus b &gt; 0 (naik), b &lt; 0 (turun), dan b = 0 (konstan)</li>
    <li>Penghitungan beda dari barisan pecahan dan bilangan negatif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Barisan aritmatika adalah barisan (u<sub>n</sub>) dengan u<sub>1</sub> = a dan beda b = u<sub>n+1</sub> &minus; u<sub>n</sub> konstan untuk semua n &ge; 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil u<sub>1</sub> sebagai nilai a. 2. Hitung b = u<sub>2</sub> &minus; u<sub>1</sub> (perhatikan tanda negatif bila suku menurun). 3. Verifikasi b = u<sub>3</sub> &minus; u<sub>2</sub>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada barisan 24, 19, 14, 9, ..., diperoleh a = 24 dan b = 19 &minus; 24 = &minus;5 (turun). Latihan: Tentukan a dan b dari barisan &minus;7, &minus;3, 1, 5, .... Kunci: a = &minus;7 dan b = &minus;3 &minus; (&minus;7) = 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menentukan parameter a dan b dari suku berurutan yang sudah tertulis; penentuan b dari dua suku berjauhan dibahas di Subbab 2.C.</p>
  <h4>Keterkaitan</h4>
  <p>Memformalkan pola berselisih tetap dari Bab 1 menjadi notasi baku barisan aritmatika. Sumber: Istiqomah (2020), <i>Modul Pembelajaran SMA Matematika Umum Kelas XI: Barisan dan Deret</i>, Kemendikbudristek (https://repositori.kemendikdasmen.go.id/21963/).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung b sebagai u<sub>1</sub> &minus; u<sub>2</sub> sehingga tanda beda terbalik pada barisan naik maupun turun.</p>
  </details>

  <details>
  <summary><h3>B. Suku berikutnya secara rekursif</h3></summary>
  <p><strong>Catatan:</strong> Menyusun suku-suku lanjutan barisan aritmatika langkah demi langkah menggunakan relasi rekursif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan hubungan rekursif untuk menghasilkan suku berurutan ke depan maupun melacak suku sebelumnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penulisan relasi rekursif u<sub>n+1</sub> = u<sub>n</sub> + b</li>
    <li>Pelacakan mundur u<sub>n&minus;1</sub> = u<sub>n</sub> &minus; b</li>
    <li>Pemanfaatan rekursi saat indeks suku yang dicari masih dekat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk rekursif barisan aritmatika didefinisikan oleh nilai awal u<sub>1</sub> = a dan aturan transisi u<sub>n+1</sub> = u<sub>n</sub> + b untuk setiap bilangan asli n &ge; 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan beda b telah terverifikasi. 2. Tambahkan b pada suku terakhir untuk mendapat suku tepat sesudahnya. 3. Ulangi hingga mencapai posisi yang diminta.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Diketahui u<sub>1</sub> = 12 dan u<sub>n+1</sub> = u<sub>n</sub> &minus; 3, maka u<sub>2</sub> = 9, u<sub>3</sub> = 6, u<sub>4</sub> = 3, dan u<sub>5</sub> = 0. Latihan: Jika u<sub>4</sub> = 27 dan beda barisan b = 7, tentukan u<sub>1</sub> dan u<sub>6</sub>. Kunci: u<sub>1</sub> = 27 &minus; 3(7) = 6 dan u<sub>6</sub> = 27 + 2(7) = 41.</p>
  <h4>Batas Cakupan</h4>
  <p>Efektif untuk jarak indeks kecil (&le; 6 langkah); untuk indeks besar seperti u<sub>100</sub> wajib memakai rumus eksplisit pada Subbab 2.C.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani pemahaman langkah demi langkah dari Subbab 2.A menuju rumus tertutup di Subbab 2.C. Sumber: Kirk, D. (2023), <i>Contemporary Mathematics</i>, Bag. 3.10 Arithmetic Sequences, OpenStax (https://openstax.org/books/contemporary-mathematics/pages/3-10-arithmetic-sequences).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memperhatikan apakah indeks bergerak maju atau mundur saat diketahui suku tengah seperti u<sub>4</sub>.</p>
  </details>

  <details>
  <summary><h3>C. Rumus eksplisit suku ke-n</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan dan menerapkan rumus u<sub>n</sub> = a + (n &minus; 1)b serta mencari a dan b dari dua suku yang berjauhan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai suku ke-n secara langsung untuk indeks besar dan menentukan parameter a serta b dari dua suku tak berurutan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan u<sub>n</sub> = a + (n &minus; 1)b dari penjumlahan beda sebanyak (n &minus; 1) kali</li>
    <li>Penghitungan suku berindeks besar tanpa mendaftar suku antara</li>
    <li>Penentuan beda b = (u<sub>q</sub> &minus; u<sub>p</sub>)/(q &minus; p) dari dua suku sembarang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk barisan aritmatika dengan suku pertama a dan beda b, suku ke-n memenuhi u<sub>n</sub> = a + (n &minus; 1)b dengan domain n &isin; &#8469;, n &ge; 1. Selisih dua suku ke-p dan ke-q memenuhi u<sub>q</sub> &minus; u<sub>p</sub> = (q &minus; p)b.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi a, b, dan n yang diminta. 2. Substitusi ke u<sub>n</sub> = a + (n &minus; 1)b. 3. Jika hanya diketahui u<sub>p</sub> dan u<sub>q</sub>, hitung b = (u<sub>q</sub> &minus; u<sub>p</sub>)/(q &minus; p), lalu cari a = u<sub>p</sub> &minus; (p &minus; 1)b.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Diketahui u<sub>3</sub> = 11 dan u<sub>8</sub> = 31. Maka b = (31 &minus; 11)/(8 &minus; 3) = 20/5 = 4, sehingga a = 11 &minus; 2(4) = 3 dan u<sub>25</sub> = 3 + 24(4) = 99. Latihan: Tentukan u<sub>40</sub> dari barisan 7, 13, 19, 25, .... Kunci: a = 7, b = 6, u<sub>40</sub> = 7 + 39(6) = 241.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum menghitung jumlah total suku-suku barisan (deret aritmatika dibahas pada Bab 3).</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas kemampuan rekursif Subbab 2.B ke perhitungan langsung dan menjadi dasar Subbab 2.D serta Bab 3. Sumber: Weisstein, E. W., <i>Arithmetic Progression</i>, Wolfram MathWorld (https://mathworld.wolfram.com/ArithmeticProgression.html).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan b dengan n bukan (n &minus; 1), sehingga menghasilkan u<sub>n</sub> = a + nb yang meleset satu beda.</p>
  </details>

  <details>
  <summary><h3>D. Menentukan banyak suku dan indeks suku tertentu</h3></summary>
  <p><strong>Catatan:</strong> Membalik rumus suku ke-n untuk mengetahui nomor urut suatu nilai atau menghitung banyaknya suku dalam barisan berhingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan indeks n dari nilai suku yang diketahui dan menguji apakah suatu bilangan benar-benar menjadi anggota barisan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan rumus indeks n = (u<sub>n</sub> &minus; a)/b + 1</li>
    <li>Uji keanggotaan suku: syarat (x &minus; a) habis dibagi b dan n &ge; 1</li>
    <li>Penghitungan banyak suku pada barisan berhingga dari suku awal hingga suku akhir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suatu bilangan x adalah suku barisan aritmatika (a, b &ne; 0) jika dan hanya jika (x &minus; a) habis dibagi b dan n = (x &minus; a)/b + 1 merupakan bilangan bulat positif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung selisih target terhadap suku pertama: x &minus; a. 2. Bagi dengan b. 3. Jika hasilnya bilangan bulat tak negatif k, maka x adalah suku ke-(k + 1); jika bukan bilangan bulat atau negatif, x bukan suku barisan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Barisan 5, 9, 13, ..., 101 memiliki a = 5, b = 4, u<sub>n</sub> = 101. Banyak sukunya n = (101 &minus; 5)/4 + 1 = 96/4 + 1 = 25 suku. Apakah 80 ada di barisan ini? (80 &minus; 5)/4 = 75/4 bukan bulat, jadi 80 bukan anggota barisan. Latihan: Berapa banyak suku pada barisan 100, 93, 86, ..., 16? Kunci: n = (16 &minus; 100)/(&minus;7) + 1 = 12 + 1 = 13 suku.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk barisan aritmatika berhingga dengan b &ne; 0.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan rumus eksplisit Subbab 2.C secara terbalik dan menjadi prasyarat penentuan n sebelum menghitung deret pada Bab 3. Sumber: Susanto, D., dkk. (2021), <i>Matematika untuk SMA/SMK/MAK Kelas XI</i>, Pusat Kurikulum dan Perbukuan Kemendikbudristek.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan +1 setelah membagi (u<sub>n</sub> &minus; a)/b sehingga jumlah suku selalu kurang satu.</p>
  </details>

  <details>
  <summary><h3>E. Menyisipkan suku baru pada barisan aritmatika</h3></summary>
  <p><strong>Catatan:</strong> Mempelajari bagaimana beda barisan berubah saat k bilangan disisipkan di antara setiap dua suku yang berurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan beda baru b' dan banyaknya suku baru setelah penyisipan k suku di antara setiap dua suku berurutan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Relasi penyisipan k bilangan di antara dua suku berjarak b</li>
    <li>Penurunan beda baru b' = b/(k + 1)</li>
    <li>Penghitungan total suku baru n' = n + (n &minus; 1)k</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika di antara setiap dua suku berurutan barisan aritmatika dengan beda b dan banyak suku n disisipkan k bilangan sehingga tetap membentuk barisan aritmatika, maka beda baru b' = b / (k + 1) dan banyak suku baru n' = n + (n &minus; 1)k.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi beda lama b dan banyak sisipan k. 2. Hitung b' = b / (k + 1). 3. Susun suku sisipan atau hitung suku ke-m barisan baru memakai a dan b'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Antara setiap dua suku berurutan pada 4, 16, 28 disisipkan 3 bilangan. Maka b = 12, k = 3, sehingga b' = 12/(3 + 1) = 3, menghasilkan 4, 7, 10, 13, 16, 19, 22, 25, 28 (9 suku). Latihan: Antara 5 dan 41 disisipkan 5 bilangan hingga membentuk barisan aritmatika; tentukan beda barunya. Kunci: b' = (41 &minus; 5)/(5 + 1) = 36/6 = 6.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada penyisipan seragam pada barisan aritmatika; sisipan pada barisan geometri tidak dibahas di bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi penguasaan struktur internal barisan aritmatika sebelum melangkah ke penjumlahan deret pada Bab 3. Sumber: Istiqomah (2020), <i>Modul Pembelajaran SMA Matematika Umum Kelas XI: Barisan dan Deret</i>, Kemendikbudristek (https://repositori.kemendikdasmen.go.id/21963/).</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi beda lama b dengan k alih-alih (k + 1), padahal k sisipan membagi jarak menjadi k + 1 ruas.</p>
  </details>

  <details>
  <summary><h3>F. Suku tengah dan sifat simetri barisan aritmatika</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan sifat rata-rata suku tengah dan kesamaan jumlah pasangan berindeks simetris pada barisan aritmatika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung suku tengah u<sub>t</sub> pada barisan aritmatika berjumlah suku ganjil serta menyelesaikan persamaan penjumlahan suku simetris.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus suku tengah u<sub>t</sub> = (u<sub>1</sub> + u<sub>n</sub>)/2 untuk n ganjil dengan t = (n + 1)/2</li>
    <li>Sifat simetri indeks: jika p + q = r + s maka u<sub>p</sub> + u<sub>q</sub> = u<sub>r</sub> + u<sub>s</sub></li>
    <li>Penerapan cepat untuk menentukan satu suku yang hilang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada barisan aritmatika berhingga dengan banyak suku ganjil n = 2k &minus; 1, suku tengah u<sub>k</sub> memenuhi u<sub>k</sub> = (u<sub>1</sub> + u<sub>n</sub>)/2. Secara umum, p + q = r + s mengimplikasikan u<sub>p</sub> + u<sub>q</sub> = u<sub>r</sub> + u<sub>s</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan banyak suku ganjil sebelum memakai rumus suku tengah. 2. Hitung rata-rata suku pertama dan terakhir untuk mendapat u<sub>t</sub>. 3. Untuk persamaan dua pasang suku, cek jumlah indeks p + q = r + s.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada barisan aritmatika 5, ..., 65 dengan banyak suku ganjil, suku tengahnya u<sub>t</sub> = (5 + 65)/2 = 35. Jika diketahui u<sub>3</sub> + u<sub>17</sub> = 80, maka u<sub>10</sub> = 80/2 = 40 karena 10 + 10 = 3 + 17. Latihan: Diketahui barisan aritmatika 7, ..., 79 berjumlah 13 suku. Tentukan suku ke-7. Kunci: t = (13+1)/2 = 7, sehingga u<sub>7</sub> = (7 + 79)/2 = 43.</p>
  <h4>Batas Cakupan</h4>
  <p>Suku tengah tunggal hanya terdefinisi bila banyak suku n ganjil.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi struktur Bab 2 dan menjadi dasar sifat penjumlahan berpasangan di Bab 3. Sumber: Istiqomah (2020), <i>Modul Pembelajaran SMA Matematika Umum Kelas XI: Barisan dan Deret</i>, Kemendikbudristek (https://repositori.kemendikdasmen.go.id/21963/).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari suku tengah pada barisan dengan banyak suku genap lalu memaksakan satu nilai bulat tunggal.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Jumlah suku barisan aritmatika</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penghitungan deret aritmatika berhingga mulai dari ide penjumlahan berpasangan Gauss, rumus baku S_n, ekstraksi suku dari S_n, jumlah pada rentang indeks terbatas, hingga aplikasi akumulasi berkala.</p>

  <details>
  <summary><h3>A. Menjumlahkan berpasangan secara simetris</h3></summary>
  <p><strong>Catatan:</strong> Memahami dasar intuitif penjumlahan deret aritmatika melalui pemasangan suku ujung ke ujung tanpa menghafal rumus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jumlah barisan aritmatika berhingga dengan memasangkan suku pertama dengan terakhir, kedua dengan kedua terakhir, dan seterusnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat kekonstanan jumlah pasangan simetris u<sub>1</sub> + u<sub>n</sub> = u<sub>2</sub> + u<sub>n&minus;1</sub></li>
    <li>Penanganan banyak suku genap vs banyak suku ganjil (suku tengah tersisa)</li>
    <li>Pemahaman metode penulisan terbalik S<sub>n</sub> + S<sub>n</sub></li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap k dengan 1 &le; k &le; n, berlaku u<sub>k</sub> + u<sub>n+1&minus;k</sub> = u<sub>1</sub> + u<sub>n</sub>. Dengan menjumlahkan barisan maju dan terbalik diperoleh 2S<sub>n</sub> = n(u<sub>1</sub> + u<sub>n</sub>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis deret maju dan deret terbalik sejajar, atau pasangkan suku ke-1 dengan ke-n. 2. Hitung jumlah tiap pasangan. 3. Kalikan dengan n/2 (atau untuk n ganjil, kalikan banyak pasangan dengan jumlah pasangan lalu tambah suku tengah).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jumlahkan 2 + 5 + 8 + 11 + 14 + 17. Terdapat 3 pasangan berjumlah 2 + 17 = 19, sehingga totalnya 3 &times; 19 = 57. Latihan: Gunakan metode berpasangan untuk menghitung 1 + 2 + 3 + ... + 50. Kunci: 25 pasangan &times; 51 = 1.275.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada pemahaman konsep berpasangan sebagai fondasi penurunan rumus; kasus jumlah parsial rentang tengah dibahas di Subbab 3.D.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan rumus suku ke-n dari Bab 2 dengan penurunan rumus jumlah pada Subbab 3.B. Sumber: Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <i>Concrete Mathematics</i> (ed. ke-2), Addison-Wesley.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membagi dua setelah menjumlahkan deret maju dan terbalik, atau salah menghitung suku tengah saat n ganjil.</p>
  </details>

  <details>
  <summary><h3>B. Rumus jumlah n suku pertama</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan dua bentuk rumus S_n secara efisien sesuai informasi yang tersedia pada soal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih dan menerapkan rumus S<sub>n</sub> = (n/2)(a + u<sub>n</sub>) atau S<sub>n</sub> = (n/2)(2a + (n &minus; 1)b) dengan tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk pertama S<sub>n</sub> jika suku awal a dan suku akhir u<sub>n</sub> diketahui</li>
    <li>Bentuk kedua S<sub>n</sub> jika a, b, dan banyak suku n diketahui</li>
    <li>Hubungan suku tengah u<sub>t</sub> = S<sub>n</sub>/n saat n ganjil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah n suku pertama deret aritmatika adalah S<sub>n</sub> = (n/2)(a + u<sub>n</sub>) = (n/2)(2a + (n &minus; 1)b), dengan n &isin; &#8469;, n &ge; 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek data yang tersedia: jika u<sub>n</sub> diketahui, pakai (n/2)(a + u<sub>n</sub>); jika hanya a, b, n diketahui, pakai (n/2)(2a + (n &minus; 1)b). 2. Jika u<sub>n</sub> diketahui tanpa n, cari n dahulu lewat Subbab 2.D.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tentukan jumlah 20 suku pertama deret 4 + 9 + 14 + .... Diketahui a = 4, b = 5, n = 20, maka S<sub>20</sub> = (20/2)(2(4) + 19(5)) = 10(8 + 95) = 1.030. Latihan: Hitung jumlah deret 10 + 13 + 16 + ... + 70. Kunci: n = (70 &minus; 10)/3 + 1 = 21, sehingga S<sub>21</sub> = (21/2)(10 + 70) = 21 &times; 40 = 840.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk deret aritmatika berhingga; deret geometri dibahas di Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Memformalkan metode Subbab 3.A dan menjadi alat utama untuk Subbab 3.C hingga 3.E. Sumber: Kirk, D. (2023), <i>Contemporary Mathematics</i>, Bag. 3.10 Arithmetic Sequences, OpenStax (https://openstax.org/books/contemporary-mathematics/pages/3-10-arithmetic-sequences).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai suku terakhir sebagai nilai n pada rumus S<sub>n</sub>, misalnya memasukkan 70 sebagai n pada latihan di atas.</p>
  </details>

  <details>
  <summary><h3>C. Menentukan suku ke-n dari rumus jumlah</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan kembali rumus suku ke-n dan beda barisan apabila yang diketahui adalah fungsi kuadratik S_n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan u<sub>1</sub>, u<sub>n</sub>, dan beda b dari rumus eksplisit S<sub>n</sub> yang diketahui.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas fundamental u<sub>1</sub> = S<sub>1</sub></li>
    <li>Identitas selisih jumlah u<sub>n</sub> = S<sub>n</sub> &minus; S<sub>n&minus;1</sub> untuk n &ge; 2</li>
    <li>Ekstraksi beda b = u<sub>2</sub> &minus; u<sub>1</sub> dan uji konsistensi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap barisan bilangan, suku pertama u<sub>1</sub> = S<sub>1</sub> dan untuk setiap n &ge; 2 berlaku u<sub>n</sub> = S<sub>n</sub> &minus; S<sub>n&minus;1</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung u<sub>1</sub> = S<sub>1</sub>. 2. Untuk mencari suku tertentu u<sub>k</sub> (k &ge; 2), hitung S<sub>k</sub> &minus; S<sub>k&minus;1</sub>. 3. Untuk mencari rumus umum u<sub>n</sub>, sederhanakan S<sub>n</sub> &minus; S<sub>n&minus;1</sub> lalu uji kecocokan untuk n = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Diketahui S<sub>n</sub> = 2n<sup>2</sup> + 3n. Maka u<sub>1</sub> = 2(1) + 3(1) = 5, dan u<sub>10</sub> = S<sub>10</sub> &minus; S<sub>9</sub> = (200 + 30) &minus; (162 + 27) = 230 &minus; 189 = 41. Secara umum u<sub>n</sub> = (2n<sup>2</sup> + 3n) &minus; (2(n&minus;1)<sup>2</sup> + 3(n&minus;1)) = 4n + 1. Latihan: Jika S<sub>n</sub> = n<sup>2</sup> + 5n, tentukan u<sub>7</sub> dan beda barisannya. Kunci: u<sub>7</sub> = (49+35) &minus; (36+30) = 84 &minus; 66 = 18; b = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada rumus S<sub>n</sub> yang berbentuk polinomial kuadratik tanpa konstanta (atau dengan penyesuaian khusus pada u<sub>1</sub>).</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam pemahaman hubungan dua arah antara barisan (Bab 2) dan deret (Subbab 3.B). Sumber: Istiqomah (2020), <i>Modul Pembelajaran SMA Matematika Umum Kelas XI: Barisan dan Deret</i>, Kemendikbudristek (https://repositori.kemendikdasmen.go.id/21963/).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap rumus u<sub>n</sub> = S<sub>n</sub> &minus; S<sub>n&minus;1</sub> langsung berlaku untuk n = 1 tanpa memeriksa S<sub>0</sub> = 0.</p>
  </details>

  <details>
  <summary><h3>D. Jumlah suku dengan indeks terbatas</h3></summary>
  <p><strong>Catatan:</strong> Menghitung jumlah sebagian suku di tengah barisan, termasuk jumlah bilangan kelipatan tertentu dalam suatu rentang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jumlah suku dari indeks ke-m sampai ke-n (m &gt; 1) serta jumlah semua bilangan kelipatan k antara dua batas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip selisih dua jumlah: S<sub>m..n</sub> = S<sub>n</sub> &minus; S<sub>m&minus;1</sub></li>
    <li>Menentukan suku pertama dan terakhir kelipatan k di dalam interval [A, B]</li>
    <li>Penanganan syarat batas inklusif vs eksklusif ('antara A dan B' vs 'dari A sampai B')</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah suku dari indeks m hingga n (1 &le; m &le; n) memenuhi &Sigma;<sub>i=m</sub><sup>n</sup> u<sub>i</sub> = S<sub>n</sub> &minus; S<sub>m&minus;1</sub> = ((n &minus; m + 1)/2)(u<sub>m</sub> + u<sub>n</sub>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan suku awal rentang u<sub>m</sub> dan suku akhir rentang u<sub>n</sub>. 2. Hitung banyak suku k = n &minus; m + 1 (atau (u<sub>n</sub> &minus; u<sub>m</sub>)/b + 1). 3. Kalikan (k/2)(u<sub>m</sub> + u<sub>n</sub>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hitung jumlah semua bilangan kelipatan 4 antara 15 dan 95. Kelipatan 4 pertama &gt; 15 adalah 16, dan terakhir &lt; 95 adalah 92. Banyak suku k = (92 &minus; 16)/4 + 1 = 20, sehingga jumlahnya = (20/2)(16 + 92) = 10 &times; 108 = 1.080. Latihan: Pada barisan u<sub>n</sub> = 3n + 2, hitung u<sub>5</sub> + u<sub>6</sub> + ... + u<sub>14</sub>. Kunci: 10 suku, u<sub>5</sub> = 17, u<sub>14</sub> = 44, jumlah = 5 &times; 61 = 305.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada sub-deret aritmatika yang indeksnya berurutan rapat; penjumlahan kelipatan gabungan (misal kelipatan 3 atau 5 dengan prinsip inklusi-eksklusi) dibahas di Buku 41.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan penentuan banyak suku (Subbab 2.D) dan rumus S<sub>n</sub> (Subbab 3.B). Sumber: Susanto, D., dkk. (2021), <i>Matematika untuk SMA/SMK/MAK Kelas XI</i>, Pusat Kurikulum dan Perbukuan Kemendikbudristek.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurangkan S<sub>n</sub> &minus; S<sub>m</sub> sehingga suku u<sub>m</sub> ikut terhapus, atau memasukkan batas ujung saat soal menyebut 'antara' (eksklusif).</p>
  </details>

  <details>
  <summary><h3>E. Aplikasi deret aritmatika pada akumulasi berkala</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan masalah tabungan berjenjang, susunan kursi gedung pertunjukan, dan target produksi bertahap menggunakan deret aritmatika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan kapan soal cerita menanyakan nilai pada periode ke-n (u<sub>n</sub>) dan kapan menanyakan akumulasi total hingga periode ke-n (S<sub>n</sub>).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemetaan besaran awal ke a dan kenaikan periodik ke b</li>
    <li>Pembedaan pertanyaan nilai sesaat (u<sub>n</sub>) vs akumulasi total (S<sub>n</sub>)</li>
    <li>Penentuan banyak periode n dari target jumlah akumulasi yang diketahui</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika suatu besaran bertambah tetap sebesar b setiap periode dimulai dari a pada periode ke-1, maka nilai periode ke-n adalah u<sub>n</sub> dan total akumulasi selama n periode adalah S<sub>n</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ubah narasi menjadi daftar (periode 1, periode 2, ...). 2. Tetapkan a dan b. 3. Tentukan apakah yang dicari u<sub>n</sub> atau S<sub>n</sub>. 4. Hitung lalu periksa kelogisan satuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Seorang pelajar menabung Rp20.000 pada minggu ke-1 dan menambah Rp5.000 setiap minggu berikutnya. Total tabungan setelah 12 minggu adalah S<sub>12</sub> = (12/2)(2(20.000) + 11(5.000)) = 6 &times; 95.000 = Rp570.000. Latihan: Sebuah aula memiliki 15 baris kursi; baris pertama 18 kursi dan tiap baris belakangnya bertambah 4 kursi. Hitung kapasitas seluruh aula. Kunci: S<sub>15</sub> = (15/2)(36 + 14(4)) = (15/2)(92) = 690 kursi.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memodelkan akumulasi dengan kenaikan konstan (linier); pertumbuhan persentase berbunga majemuk dibahas pada Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian barisan dan deret aritmatika serta menjadi pembanding bagi deret geometri di Bab 4. Sumber: Kirk, D. (2023), <i>Contemporary Mathematics</i>, Bag. 3.10 Arithmetic Sequences, OpenStax (https://openstax.org/books/contemporary-mathematics/pages/3-10-arithmetic-sequences).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung u<sub>12</sub> padahal soal menanyakan total tabungan selama 12 minggu (S<sub>12</sub>).</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Barisan geometri</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas barisan dengan pengali tetap (rasio), membedakannya dari pertumbuhan aritmatika, menurunkan rumus suku ke-n dan jumlah berhingga S_n, serta menerapkannya pada pelipatan dan peluruhan diskrit.</p>

  <details>
  <summary><h3>A. Menentukan rasio tetap</h3></summary>
  <p><strong>Catatan:</strong> Mengenali pola perkalian atau pembagian berulang melalui pengujian rasio antarsuku bersebelahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan rasio tetap r dari barisan geometri naik, turun pecahan, maupun berganti tanda (rasio negatif).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi rasio r = u<sub>n+1</sub> / u<sub>n</sub> dengan syarat u<sub>n</sub> &ne; 0</li>
    <li>Klasifikasi rasio: r &gt; 1 (membesar), 0 &lt; r &lt; 1 (mengecil), dan r &lt; 0 (berganti tanda)</li>
    <li>Pengujian konsistensi rasio pada seluruh pasangan suku</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Barisan (u<sub>n</sub>) dengan u<sub>1</sub> = a &ne; 0 disebut barisan geometri jika perbandingan r = u<sub>n+1</sub> / u<sub>n</sub> konstan tak nol untuk setiap n &ge; 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan tidak ada suku bernilai nol. 2. Hitung r = u<sub>2</sub> / u<sub>1</sub>. 3. Verifikasi r = u<sub>3</sub> / u<sub>2</sub> dan seterusnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 81, &minus;27, 9, &minus;3, ..., rasio r = &minus;27/81 = &minus;1/3 (berganti tanda dan mengecil). Latihan: Tentukan rasio dan dua suku berikutnya dari 5, 15, 45, 135, .... Kunci: r = 3; dua suku berikutnya 405 dan 1.215.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada barisan berasio tak nol; barisan konstan r = 1 diperlakukan sebagai kasus batas.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi padanan perkalian bagi Subbab 2.A dan dasar untuk rumus suku ke-n di Subbab 4.C. Sumber: Kirk, D. (2023), <i>Contemporary Mathematics</i>, Bag. 3.11 Geometric Sequences, OpenStax (https://openstax.org/books/contemporary-mathematics/pages/3-11-geometric-sequences).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung rasio secara terbalik u<sub>1</sub> / u<sub>2</sub> sehingga r = 1/3 dikira 3.</p>
  </details>

  <details>
  <summary><h3>B. Perbandingan pertumbuhan linier dan eksponensial</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan laju pertambahan konstan pada barisan aritmatika melawan pelipatan konstan pada barisan geometri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan pola aritmatika dan geometri melalui tabel selisih serta rasio, dan memahami mengapa pola geometri melampaui aritmatika.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan tabel beda konstan vs rasio konstan</li>
    <li>Titik potong saat barisan geometri melampaui barisan aritmatika berawal lebih besar</li>
    <li>Identifikasi jenis barisan dari tiga atau empat suku awal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada barisan aritmatika pertambahan mutlak u<sub>n+1</sub> &minus; u<sub>n</sub> = b konstan, sedangkan pada barisan geometri pertambahan relatif u<sub>n+1</sub> / u<sub>n</sub> = r konstan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung selisih berurutan; jika konstan, barisan aritmatika. 2. Jika tidak konstan, hitung rasio berurutan; jika konstan, barisan geometri. 3. Bandingkan nilai keduanya pada beberapa nilai n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Barisan A (aritmatika: 100, 150, 200, 250, 300, 350) dan Barisan G (geometri: 2, 4, 8, 16, 32, 64, 128, 256, 512). Pada n = 9, A<sub>9</sub> = 500 sedangkan G<sub>9</sub> = 512 sudah melampaui A. Latihan: Tentukan apakah 12, 18, 27, 40,5 termasuk aritmatika atau geometri. Kunci: Selisih 6, 9, 13,5 (tak tetap), rasio 18/12 = 27/18 = 40,5/27 = 1,5 (geometri).</p>
  <h4>Batas Cakupan</h4>
  <p>Belum membahas konsep limit atau asimtotik kalkulus; perbandingan dilakukan pada indeks diskrit berhingga.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 2 dengan Bab 4 agar pembaca tidak tertukar antara penambahan dan perkalian berulang. Sumber: Kirk, D. (2023), <i>Contemporary Mathematics</i>, Bag. 3.11 Geometric Sequences, OpenStax (https://openstax.org/books/contemporary-mathematics/pages/3-11-geometric-sequences).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira barisan 2, 4, 8 adalah aritmatika karena hanya melihat selisih 4 &minus; 2 = 2 tanpa mengecek suku ketiga.</p>
  </details>

  <details>
  <summary><h3>C. Rumus eksplisit suku ke-n barisan geometri</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan dan menerapkan rumus u<sub>n</sub> = a r<sup>n&minus;1</sup> termasuk saat menentukan rasio dari dua suku tak berurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung suku ke-n barisan geometri dan menentukan nilai a serta r apabila diketahui dua suku pada indeks berbeda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan u<sub>n</sub> = a r<sup>n&minus;1</sup> dari perkalian r sebanyak (n &minus; 1) kali</li>
    <li>Penanganan pangkat genap dan ganjil ketika r &lt; 0</li>
    <li>Penentuan r dari perbandingan u<sub>q</sub> / u<sub>p</sub> = r<sup>q&minus;p</sup> (waspada dua tanda &plusmn; jika q &minus; p genap)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suku ke-n barisan geometri dengan suku pertama a dan rasio r memenuhi u<sub>n</sub> = a r<sup>n&minus;1</sup> untuk n &ge; 1. Untuk dua suku ke-p dan ke-q berlaku u<sub>q</sub> / u<sub>p</sub> = r<sup>q&minus;p</sup>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jika a dan r diketahui, hitung r<sup>n&minus;1</sup> lebih dahulu lalu kalikan dengan a. 2. Jika u<sub>p</sub> dan u<sub>q</sub> diketahui, hitung r<sup>q&minus;p</sup> = u<sub>q</sub>/u<sub>p</sub>, tarik akar pangkat (q &minus; p), lalu tentukan a.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Diketahui u<sub>2</sub> = 6 dan u<sub>5</sub> = 48. Maka r<sup>3</sup> = 48/6 = 8, sehingga r = 2, a = 6/2 = 3, dan u<sub>7</sub> = 3 &times; 2<sup>6</sup> = 192. Latihan: Pada barisan geometri 64, 32, 16, ..., tentukan u<sub>9</sub>. Kunci: a = 64, r = 1/2, u<sub>9</sub> = 64 &times; (1/2)<sup>8</sup> = 64/256 = 1/4.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada pangkat bulat positif dan rasio bilangan rasional/riil sederhana; logaritma untuk mencari n dibahas pada jenjang aljabar lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi padanan Subbab 2.C untuk perkalian berulang dan prasyarat jumlah deret pada Subbab 4.D. Sumber: Susanto, D., dkk. (2021), <i>Matematika untuk SMA/SMK/MAK Kelas XI</i>, Pusat Kurikulum dan Perbukuan Kemendikbudristek.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan a dengan r terlebih dahulu sebelum memangkatkan (ar)<sup>n&minus;1</sup>, atau lupa bahwa pangkat genap menghasilkan dua kemungkinan tanda &plusmn;r.</p>
  </details>

  <details>
  <summary><h3>D. Jumlah n suku pertama deret geometri berhingga</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus jumlah deret geometri berhingga dengan metode penggeseran rS_n dan menghitung jumlah suku tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan dan menerapkan rumus S<sub>n</sub> untuk r &gt; 1, 0 &lt; r &lt; 1, maupun r &lt; 0 dengan syarat r &ne; 1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan S<sub>n</sub> &minus; rS<sub>n</sub> = a &minus; ar<sup>n</sup></li>
    <li>Pemilihan bentuk a(r<sup>n</sup> &minus; 1)/(r &minus; 1) untuk r &gt; 1 dan a(1 &minus; r<sup>n</sup>)/(1 &minus; r) untuk r &lt; 1</li>
    <li>Penanganan kasus khusus r = 1 yakni S<sub>n</sub> = n &times; a</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah n suku pertama deret geometri berhingga dengan r &ne; 1 adalah S<sub>n</sub> = a(r<sup>n</sup> &minus; 1)/(r &minus; 1) = a(1 &minus; r<sup>n</sup>)/(1 &minus; r). Jika r = 1, maka S<sub>n</sub> = na.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi a, r, dan n. 2. Pastikan r &ne; 1. 3. Hitung r<sup>n</sup> (perhatikan eksponennya adalah n, bukan n &minus; 1). 4. Substitusi ke bentuk rumus yang menghindari penyebut negatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hitung 3 + 6 + 12 + 24 + 48 + 96 (n = 6, a = 3, r = 2). S<sub>6</sub> = 3(2<sup>6</sup> &minus; 1)/(2 &minus; 1) = 3(64 &minus; 1) = 189. Latihan: Tentukan jumlah 5 suku pertama deret 81 + 27 + 9 + .... Kunci: a = 81, r = 1/3, S<sub>5</sub> = 81(1 &minus; 1/243)/(1 &minus; 1/3) = (81 &times; 242/243) / (2/3) = 121.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas deret geometri berhingga; deret geometri tak hingga konvergen (|r| &lt; 1) tidak masuk cakupan buku aritmatika ini.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 4.C sebagaimana Bab 3 melengkapi Bab 2, serta menjadi alat hitung di Subbab 4.E. Sumber: Kirk, D. (2023), <i>Contemporary Mathematics</i>, Bag. 3.11 Geometric Sequences, OpenStax (https://openstax.org/books/contemporary-mathematics/pages/3-11-geometric-sequences).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai pangkat (n &minus; 1) alih-alih n pada rumus S<sub>n</sub> karena tertukar dengan rumus u<sub>n</sub>.</p>
  </details>

  <details>
  <summary><h3>E. Aplikasi pelipatan dan peluruhan diskrit</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan pembelahan bakteri, penyusutan nilai, dan pantulan bola berhingga memakai barisan dan deret geometri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan laju pertumbuhan atau penyusutan persentase per langkah menjadi faktor pengali r = 1 &plusmn; p dan menentukan indeks waktu yang tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi persentase naik/turun menjadi rasio r = 1 + p atau r = 1 &minus; p</li>
    <li>Pemetaan waktu t = 0 sebagai kondisi awal sebelum langkah ke-1</li>
    <li>Penghitungan total lintasan pantulan bola hingga pantulan ke-k</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pertumbuhan sebesar p per periode memiliki rasio r = 1 + p, sedangkan penyusutan sebesar p per periode memiliki rasio r = 1 &minus; p. Jika nilai awal P<sub>0</sub> diukur pada t = 0, nilai setelah t periode adalah P<sub>t</sub> = P<sub>0</sub> r<sup>t</sup>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan apakah kondisi awal dihitung pada t = 0 atau suku ke-1. 2. Hitung r dari persentase atau faktor lipat. 3. Pilih rumus suku atau jumlah sesuai pertanyaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Suatu kultur berisi 500 bakteri dan membelah menjadi dua setiap 20 menit. Setelah 2 jam (120 menit = 6 kali pembelahan), jumlahnya 500 &times; 2<sup>6</sup> = 500 &times; 64 = 32.000 bakteri. Latihan: Harga mesin Rp16.000.000 menyusut 25% tiap tahun (r = 0,75). Berapa nilainya setelah 3 tahun? Kunci: 16.000.000 &times; (3/4)<sup>3</sup> = 16.000.000 &times; 27/64 = Rp6.750.000.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada waktu diskrit berhingga; pertumbuhan kontinu (e<sup>kt</sup>) berada di luar cakupan aritmatika dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan rumus Subbab 4.C dan 4.D pada masalah nyata serta menjadi jembatan ke soal cerita di Bab 16. Sumber: Istiqomah (2020), <i>Modul Pembelajaran SMA Matematika Umum Kelas XI: Barisan dan Deret</i>, Kemendikbudristek (https://repositori.kemendikdasmen.go.id/21963/).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggeser indeks waktu satu langkah karena mencampur P<sub>0</sub> (saat t = 0) dengan u<sub>1</sub> tanpa menyesuaikan pangkat.</p>
  </details>

  <details>
  <summary><h3>F. Suku tengah dan sifat perkalian simetris barisan geometri</h3></summary>
  <p><strong>Catatan:</strong> Mempelajari suku tengah geometris (rata-rata ukur) serta kesamaan hasil kali pasangan suku simetris pada barisan geometri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan suku tengah u<sub>t</sub> pada barisan geometri berjumlah suku ganjil dan memakai sifat u<sub>p</sub> &middot; u<sub>q</sub> = u<sub>r</sub> &middot; u<sub>s</sub>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus suku tengah u<sub>t</sub> = &plusmn;&radic;(u<sub>1</sub> &middot; u<sub>n</sub>) dengan tanda mengikuti arah rasio</li>
    <li>Sifat simetri perkalian: jika p + q = r + s maka u<sub>p</sub> &middot; u<sub>q</sub> = u<sub>r</sub> &middot; u<sub>s</sub></li>
    <li>Pengecekan kemungkinan dua tanda apabila n bernilai tertentu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada barisan geometri bernilai positif dengan banyak suku ganjil n = 2k &minus; 1, suku tengah u<sub>k</sub> = &radic;(u<sub>1</sub> &middot; u<sub>n</sub>). Jika suku boleh negatif, u<sub>k</sub><sup>2</sup> = u<sub>1</sub> &middot; u<sub>n</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan semua suku bernilai positif (atau lacak tanda dari r). 2. Kalikan suku awal dan suku akhir lalu tarik akar kuadratnya. 3. Gunakan kesamaan jumlah indeks p + q = r + s untuk hasil kali.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada barisan geometri positif 3, ..., 243 berjumlah 5 suku, suku tengahnya u<sub>3</sub> = &radic;(3 &times; 243) = &radic;729 = 27. Jika u<sub>2</sub> &middot; u<sub>8</sub> = 144 (semua suku positif), maka u<sub>5</sub> = &radic;144 = 12. Latihan: Pada barisan geometri positif, u<sub>4</sub> = 6 dan u<sub>10</sub> = 54. Tentukan nilai u<sub>7</sub>. Kunci: 7 = (4 + 10)/2, sehingga u<sub>7</sub> = &radic;(6 &times; 54) = &radic;324 = 18.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada barisan geometri berasio real tak nol.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi padanan perkalian bagi Subbab 2.F dan melengkapi Bab 4 sebelum masuk ke barisan bertingkat di Bab 5. Sumber: Kirk, D. (2023), <i>Contemporary Mathematics</i>, Bag. 3.11 Geometric Sequences, OpenStax (https://openstax.org/books/contemporary-mathematics/pages/3-11-geometric-sequences).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil rata-rata aritmatika (u<sub>1</sub> + u<sub>n</sub>)/2 alih-alih rata-rata geometrik &radic;(u<sub>1</sub> &middot; u<sub>n</sub>).</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Barisan bertingkat</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengupas barisan polinomial yang selisih pertamanya belum konstan, menggunakan tabel selisih bertingkat, rumus kuadratik tingkat dua, rumus beda maju Newton untuk tingkat tiga, dan penerapannya pada hitungan geometris.</p>

  <details>
  <summary><h3>A. Tabel selisih tingkat pertama dan tingkat kedua</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel beda bertingkat secara rapi untuk mendeteksi keteraturan tersembunyi di balik selisih yang berubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun tabel selisih tingkat 1 dan tingkat 2 dari barisan bilangan serta memeriksa apakah selisih tingkat kedua sudah konstan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi beda maju pertama &Delta;u<sub>n</sub> = u<sub>n+1</sub> &minus; u<sub>n</sub></li>
    <li>Definisi beda maju kedua &Delta;<sup>2</sup>u<sub>n</sub> = &Delta;u<sub>n+1</sub> &minus; &Delta;u<sub>n</sub></li>
    <li>Syarat barisan bertingkat dua: &Delta;<sup>2</sup>u<sub>n</sub> konstan tak nol</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Beda tingkat pertama &Delta;u<sub>n</sub> = u<sub>n+1</sub> &minus; u<sub>n</sub>, dan beda tingkat kedua &Delta;<sup>2</sup>u<sub>n</sub> = &Delta;u<sub>n+1</sub> &minus; &Delta;u<sub>n</sub>. Barisan disebut bertingkat dua jika &Delta;<sup>2</sup>u<sub>n</sub> = c &ne; 0 konstan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis suku barisan berjajar. 2. Tulis baris selisih pertama di bawah celah antar-suku. 3. Tulis baris selisih kedua di bawah celah baris selisih pertama. 4. Cek minimal 3 nilai pada baris kedua.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Barisan 2, 5, 10, 17, 26 memiliki &Delta;u: 3, 5, 7, 9 dan &Delta;<sup>2</sup>u: 2, 2, 2 (konstan). Latihan: Susun tabel selisih untuk 1, 4, 10, 19, 31 dan tentukan apakah selisih tingkat keduanya konstan. Kunci: &Delta;u = 3, 6, 9, 12; &Delta;<sup>2</sup>u = 3, 3, 3 (konstan).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menyusun tabel dan mengenali tingkat selisih konstan; penurunan rumus eksplisit dibahas pada Subbab 5.B dan 5.C.</p>
  <h4>Keterkaitan</h4>
  <p>Mengembangkan gagasan selisih dari Bab 1 dan Bab 2 ke selisih bertingkat. Sumber: Weisstein, E. W., <i>Finite Difference</i>, Wolfram MathWorld (https://mathworld.wolfram.com/FiniteDifference.html).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurangkan terbalik pada salah satu pasangan sehingga tanda negatif merusak seluruh baris selisih berikutnya.</p>
  </details>

  <details>
  <summary><h3>B. Barisan bertingkat dua dengan rumus kuadratik</h3></summary>
  <p><strong>Catatan:</strong> Menentukan rumus eksplisit u<sub>n</sub> = an<sup>2</sup> + bn + c untuk barisan bertingkat dua menggunakan koefisien dari tabel selisih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan nilai a, b, dan c pada rumus kuadratik barisan bertingkat dua dan menghitung suku berindeks besar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas koefisien kuadratik 2a = &Delta;<sup>2</sup>u<sub>1</sub></li>
    <li>Identitas selisih pertama 3a + b = &Delta;u<sub>1</sub></li>
    <li>Identitas suku awal a + b + c = u<sub>1</sub></li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap barisan bertingkat dua memiliki bentuk umum u<sub>n</sub> = an<sup>2</sup> + bn + c dengan 2a = &Delta;<sup>2</sup>u<sub>1</sub>, 3a + b = u<sub>2</sub> &minus; u<sub>1</sub>, dan a + b + c = u<sub>1</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Buat tabel selisih hingga tingkat 2. 2. Hitung a = &Delta;<sup>2</sup>u<sub>1</sub> / 2. 3. Hitung b = &Delta;u<sub>1</sub> &minus; 3a. 4. Hitung c = u<sub>1</sub> &minus; a &minus; b. 5. Uji rumus pada u<sub>4</sub> dan u<sub>5</sub>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Barisan 3, 8, 15, 24, 35 memiliki &Delta;u<sub>1</sub> = 5 dan &Delta;<sup>2</sup>u<sub>1</sub> = 2. Diperoleh 2a = 2 &rarr; a = 1; 3(1) + b = 5 &rarr; b = 2; 1 + 2 + c = 3 &rarr; c = 0. Jadi u<sub>n</sub> = n<sup>2</sup> + 2n (cek n=5: 25+10 = 35). Latihan: Tentukan rumus u<sub>n</sub> dan u<sub>12</sub> untuk 2, 7, 15, 26, 40, .... Kunci: &Delta;<sup>2</sup>u = 3, a = 3/2, b = 5 &minus; 9/2 = 1/2, c = 0, u<sub>n</sub> = (3n<sup>2</sup> + n)/2, u<sub>12</sub> = 222.</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus untuk barisan dengan beda tingkat kedua konstan; tingkat tiga atau lebih dibahas pada Subbab 5.C.</p>
  <h4>Keterkaitan</h4>
  <p>Mengubah tabel selisih Subbab 5.A menjadi rumus tertutup untuk n sembarang. Sumber: Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <i>Concrete Mathematics</i> (ed. ke-2), Addison-Wesley.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membagi &Delta;<sup>2</sup>u<sub>1</sub> dengan 2 saat mencari a, atau memakai b = &Delta;u<sub>1</sub> &minus; a alih-alih &Delta;u<sub>1</sub> &minus; 3a.</p>
  </details>

  <details>
  <summary><h3>C. Barisan bertingkat tiga dan rumus beda maju Newton</h3></summary>
  <p><strong>Catatan:</strong> Menangani barisan kubik dengan beda konstan pada tingkat ketiga menggunakan rumus beda maju Newton.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan suku berikutnya dan rumus eksplisit barisan bertingkat tiga memakai kombinasi koefisien beda awal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel selisih hingga tingkat ketiga &Delta;<sup>3</sup>u<sub>n</sub></li>
    <li>Rumus beda maju Newton untuk derajat 3 memakai &Delta;u<sub>1</sub>, &Delta;<sup>2</sup>u<sub>1</sub>, &Delta;<sup>3</sup>u<sub>1</sub></li>
    <li>Hubungan koefisien kubik dengan 6a = &Delta;<sup>3</sup>u<sub>1</sub></li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Berdasarkan rumus beda maju Newton, barisan bertingkat tiga memenuhi u<sub>n</sub> = u<sub>1</sub> + (n &minus; 1)&Delta;u<sub>1</sub> + ((n &minus; 1)(n &minus; 2)/2!)&Delta;<sup>2</sup>u<sub>1</sub> + ((n &minus; 1)(n &minus; 2)(n &minus; 3)/3!)&Delta;<sup>3</sup>u<sub>1</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Susun tabel beda hingga tingkat 3 dan pastikan &Delta;<sup>3</sup>u konstan. 2. Ambil kolom terdepan: u<sub>1</sub>, &Delta;u<sub>1</sub>, &Delta;<sup>2</sup>u<sub>1</sub>, &Delta;<sup>3</sup>u<sub>1</sub>. 3. Substitusi ke rumus Newton untuk menghitung u<sub>n</sub>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Barisan 1, 8, 27, 64, 125 memiliki u<sub>1</sub> = 1, &Delta;u<sub>1</sub> = 7, &Delta;<sup>2</sup>u<sub>1</sub> = 12, &Delta;<sup>3</sup>u<sub>1</sub> = 6. Untuk n = 6: u<sub>6</sub> = 1 + 5(7) + (5&times;4/2)(12) + (5&times;4&times;3/6)(6) = 1 + 35 + 120 + 60 = 216. Latihan: Tentukan u<sub>7</sub> dari barisan 0, 2, 10, 30, 68, 130 (polinomial derajat 3). Kunci: u<sub>1</sub>=0, &Delta;u<sub>1</sub>=2, &Delta;<sup>2</sup>u<sub>1</sub>=6, &Delta;<sup>3</sup>u<sub>1</sub>=6; u<sub>7</sub> = 0 + 6(2) + 15(6) + 20(6) = 222.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada derajat polinomial maksimal 3 untuk keperluan aritmatika dan olimpiade dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Menggeneralisasi rumus kuadratik Subbab 5.B menjadi metode Newton yang seragam. Sumber: Weisstein, E. W., <i>Finite Difference</i>, Wolfram MathWorld (https://mathworld.wolfram.com/FiniteDifference.html).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan angka pada baris pertama tapi salah mengambil suku kedua atau ketiga pada kolom beda maju.</p>
  </details>

  <details>
  <summary><h3>D. Menentukan banyak tingkat selisih hingga konstan</h3></summary>
  <p><strong>Catatan:</strong> Mengetahui kapan tabel selisih berhenti menjadi konstan dan kapan tidak pernah menjadi konstan (misalnya barisan geometri).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memprediksi derajat polinomial pembentuk barisan dari banyaknya tingkat selisih hingga mencapai konstanta tak nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Teorema keterkaitan derajat polinomial k dengan &Delta;<sup>k</sup>u<sub>n</sub> = k! &middot; a<sub>k</sub></li>
    <li>Perilaku barisan geometri saat dibuat tabel selisih (selisihnya tetap geometri)</li>
    <li>Syarat minimal jumlah suku awal untuk menyimpulkan tingkat ke-k</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suatu barisan merupakan polinomial berderajat k jika dan hanya jika beda tingkat ke-k bernilai konstan tak nol. Sebaliknya, pada barisan geometri u<sub>n</sub> = ar<sup>n&minus;1</sup> (r &ne; 1), selisih tingkat ke-m selalu bernilai a(r &minus; 1)<sup>m</sup> r<sup>n&minus;1</sup> dan tidak pernah konstan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung selisih bertingkat sampai muncul dua atau lebih angka identik berurutan pada satu tingkat. 2. Pastikan tingkat tersebut tidak mengecil menjadi pola eksponensial. 3. Minimal butuh k + 2 suku awal untuk memverifikasi tingkat ke-k.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Barisan 2, 4, 8, 16, 32 menghasilkan &Delta;u: 2, 4, 8, 16 dan &Delta;<sup>2</sup>u: 2, 4, 8; barisannya berulang terus sehingga bukan barisan bertingkat polinomial melainkan geometri. Latihan: Berapa minimal suku yang diperlukan untuk memastikan barisan bertingkat dua? Kunci: Minimal 4 suku agar pada tingkat kedua terdapat paling sedikit 2 nilai yang dapat dibandingkan kesamaannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada uji klasifikasi antara polinomial berderajat rendah dan non-polinomial; tidak membahas interpolasi fungsi transenden.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan pengujian tabel selisih (Subbab 5.A–5.C) dengan pencegahan kesalahan generalisasi dini di Bab 15. Sumber: Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <i>Concrete Mathematics</i> (ed. ke-2), Addison-Wesley.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan tingkat ke-2 konstan hanya dari 3 suku awal padahal pada tingkat ke-2 baru muncul 1 angka.</p>
  </details>

  <details>
  <summary><h3>E. Aplikasi barisan bertingkat pada masalah hitungan geometri</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan rumus barisan bertingkat dua untuk menghitung banyak jabat tangan, diagonal segi-n, dan maksimum daerah potongan garis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah masalah kombinatorika dan geometri bidang menjadi barisan bertingkat serta menemukan rumus tertutupnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Masalah jabat tangan n orang: 0, 1, 3, 6, 10, ...</li>
    <li>Banyak diagonal segi-n cembung: 0, 2, 5, 9, 14, ...</li>
    <li>Maksimum daerah bidang oleh n garis berpotongan: 2, 4, 7, 11, 16, ...</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Banyaknya daerah maksimum yang dibentuk oleh n garis di bidang adalah L<sub>n</sub> = L<sub>n&minus;1</sub> + n dengan L<sub>0</sub> = 1, menghasilkan rumus eksplisit L<sub>n</sub> = n(n + 1)/2 + 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung nilai untuk n = 1, 2, 3, 4 secara manual dengan sketsa. 2. Susun tabel selisih hingga tingkat konstan. 3. Turunkan rumus kuadratiknya lalu uji untuk n = 5.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada segi-n cembung, n = 3 memiliki 0 diagonal, n = 4 memiliki 2, n = 5 memiliki 5, n = 6 memiliki 9. Selisihnya +2, +3, +4 (&Delta;<sup>2</sup> = 1), menghasilkan rumus n(n &minus; 3)/2; untuk segi-10 diperoleh 10(7)/2 = 35 diagonal. Latihan: Jika 8 orang saling berjabat tangan tepat satu kali, berapa banyak jabat tangan yang terjadi? Kunci: T<sub>7</sub> = 7 &times; 8 / 2 = 28 jabat tangan.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada konfigurasi posisi umum (tidak ada tiga garis berpotongan di satu titik) untuk kasus potongan bidang.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan barisan bertingkat dua (Subbab 5.B) sekaligus menjadi pengantar bilangan segitiga di Bab 13. Sumber: OEIS Foundation, <i>Sequence A000217: Triangular numbers</i>, The On-Line Encyclopedia of Integer Sequences (https://oeis.org/A000217).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap jabat tangan n orang sama dengan n(n+1)/2 (padahal seseorang tidak menjabat tangan dirinya sendiri, sehingga n(n&minus;1)/2).</p>
  </details>

  <details>
  <summary><h3>F. Jumlah n suku pertama barisan bertingkat dua</h3></summary>
  <p><strong>Catatan:</strong> Menghitung jumlah deret berhingga dari barisan bertingkat dua menggunakan kombinasi beda maju Newton atau penjumlahan rumus kuadratik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung S<sub>n</sub> barisan bertingkat dua tanpa harus menjumlahkan satu per satu untuk n besar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus jumlah beda maju Newton: S<sub>n</sub> = C(n,1)u<sub>1</sub> + C(n,2)&Delta;u<sub>1</sub> + C(n,3)&Delta;<sup>2</sup>u<sub>1</sub></li>
    <li>Penjumlahan berbasis identitas &Sigma;k = n(n+1)/2 dan &Sigma;k<sup>2</sup> = n(n+1)(2n+1)/6</li>
    <li>Verifikasi hasil S<sub>n</sub> pada n = 1, 2, 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk barisan bertingkat dua dengan suku awal u<sub>1</sub>, beda pertama &Delta;u<sub>1</sub>, dan beda kedua konstan &Delta;<sup>2</sup>u<sub>1</sub>, jumlah n suku pertamanya adalah S<sub>n</sub> = n u<sub>1</sub> + (n(n &minus; 1)/2)&Delta;u<sub>1</sub> + (n(n &minus; 1)(n &minus; 2)/6)&Delta;<sup>2</sup>u<sub>1</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung u<sub>1</sub>, &Delta;u<sub>1</sub>, dan &Delta;<sup>2</sup>u<sub>1</sub> dari tabel selisih. 2. Substitusi ke rumus jumlah kombinasi Newton. 3. Uji hasil pada n = 3 dengan penjumlahan manual.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hitung jumlah 10 suku pertama barisan 2, 5, 10, 17, 26, ... (u<sub>1</sub>=2, &Delta;u<sub>1</sub>=3, &Delta;<sup>2</sup>u<sub>1</sub>=2). S<sub>10</sub> = 10(2) + (10&times;9/2)(3) + (10&times;9&times;8/6)(2) = 20 + 135 + 240 = 395. Cek n=3: 3(2) + 3(3) + 1(2) = 17 = 2+5+10 (cocok!). Latihan: Hitung jumlah 8 suku pertama dari 1, 4, 9, 16, ... memakai rumus Newton. Kunci: u<sub>1</sub>=1, &Delta;u<sub>1</sub>=3, &Delta;<sup>2</sup>u<sub>1</sub>=2 &rarr; S<sub>8</sub> = 8(1) + 28(3) + 56(2) = 8 + 84 + 112 = 204.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada barisan bertingkat dua (&Delta;<sup>3</sup>u = 0).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 5.B dan 5.C serta menjadi persiapan jumlah piramida di Subbab 7.D. Sumber: Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <i>Concrete Mathematics</i> (ed. ke-2), Addison-Wesley.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai indeks (n &minus; 1) pada koefisien C(n, k) seperti rumus suku ke-n sehingga jumlahnya meleset satu suku.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Pola dua aturan bergantian</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas barisan yang terbentuk dari dua aturan yang bekerja bergiliran, baik melalui dua sub-barisan ganjil-genap yang terpisah maupun satu jalur operasi bergantian, termasuk cara mencari suku ke-n dan jumlahnya.</p>

  <details>
  <summary><h3>A. Mengidentifikasi sub-barisan ganjil dan sub-barisan genap</h3></summary>
  <p><strong>Catatan:</strong> Memecah satu barisan tampak rumit menjadi dua barisan terpisah berdasarkan posisi indeks ganjil dan genap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan suku berindeks ganjil dan berindeks genap untuk menemukan masing-masing aturan polanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan indeks ganjil u<sub>1</sub>, u<sub>3</sub>, u<sub>5</sub>, ... (u<sub>2k&minus;1</sub>)</li>
    <li>Pemisahan indeks genap u<sub>2</sub>, u<sub>4</sub>, u<sub>6</sub>, ... (u<sub>2k</sub>)</li>
    <li>Uji kemandirian aturan pada masing-masing sub-barisan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suatu barisan berjalin (interleaved) dibentuk oleh dua sub-barisan terpisah: a<sub>k</sub> = u<sub>2k&minus;1</sub> untuk indeks ganjil dan b<sub>k</sub> = u<sub>2k</sub> untuk indeks genap dengan k &ge; 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tandai suku ke-1, 3, 5, 7 sebagai kelompok A dan suku ke-2, 4, 6, 8 sebagai kelompok B. 2. Periksa aturan kelompok A dan B secara terpisah. 3. Lanjutkan masing-masing sesuai indeks berikutnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Barisan 3, 20, 6, 17, 9, 14, 12, 11. Indeks ganjil (3, 6, 9, 12) bertambah +3; indeks genap (20, 17, 14, 11) berkurang &minus;3. Maka u<sub>9</sub> = 15 dan u<sub>10</sub> = 8. Latihan: Tentukan dua suku berikutnya dari 2, 5, 4, 10, 8, 15, 16, 20, .... Kunci: Ganjil (dikali 2) &rarr; 32; Genap (ditambah 5) &rarr; 25.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada pengaitan dua sub-barisan; pola tiga sub-barisan terpisah dibahas sebagai perluasan di Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas teknik deteksi pola Bab 1–4 pada barisan gabungan sebelum membahas operasi bergantian satu jalur di Subbab 6.B. Sumber: Crawford, M. (2011), <i>Introduction to Number Theory</i>, Art of Problem Solving.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari selisih antarsuku bersebelahan secara langsung (+17, &minus;14, +11, ...) sehingga gagal melihat dua sub-barisan sederhana.</p>
  </details>

  <details>
  <summary><h3>B. Pola operasi bergantian satu jalur</h3></summary>
  <p><strong>Catatan:</strong> Menangani barisan yang tiap transisinya berganti operasi secara berurutan pada satu jalur nilai tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali dua operasi yang bergantian (seperti +a lalu &times;b) dari transisi berurutan dan menghitung suku berikutnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Transisi indeks ganjil-ke-genap: u<sub>2k</sub> = f<sub>1</sub>(u<sub>2k&minus;1</sub>)</li>
    <li>Transisi indeks genap-ke-ganjil: u<sub>2k+1</sub> = f<sub>2</sub>(u<sub>2k</sub>)</li>
    <li>Pelacakan dua langkah sekaligus menjadi satu aturan komposit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada pola operasi bergantian satu jalur, aturan transisi bergantung pada paritas indeks asal: u<sub>2k</sub> = f<sub>1</sub>(u<sub>2k&minus;1</sub>) dan u<sub>2k+1</sub> = f<sub>2</sub>(u<sub>2k</sub>) untuk k &ge; 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung perubahan dari u<sub>1</sub> ke u<sub>2</sub>, u<sub>2</sub> ke u<sub>3</sub>, u<sub>3</sub> ke u<sub>4</sub>, u<sub>4</sub> ke u<sub>5</sub>. 2. Uji apakah transisi langkah ganjil konsisten dan langkah genap konsisten. 3. Terapkan operasi sesuai urutan langkah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Barisan 2, 5, 10, 13, 26, 29, ... memiliki aturan bergantian +3 lalu &times;2: 2+3=5, 5&times;2=10, 10+3=13, 13&times;2=26, 26+3=29, sehingga suku ke-7 adalah 29&times;2 = 58. Latihan: Lanjutkan dua suku berikutnya dari 1, 4, 2, 8, 4, 16, 8, .... Kunci: Aturan &times;4 lalu &divide;2; suku ke-8 = 8&times;4 = 32, suku ke-9 = 32&divide;2 = 16.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada dua operasi berulang periodik; aturan bersyarat berdasar nilai suku (bukan indeks) dibahas pada Bab 9 Subbab D.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 6.A dengan membedakan sub-barisan independen dari satu jalur berantai dua operasi. Sumber: NRICH Millennium Mathematics Project, <i>Graphing Number Patterns</i>, University of Cambridge (https://nrich.maths.org/problems/graphing-number-patterns).</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menerapkan operasi karena tidak mengecek apakah transisi yang terakhir terjadi adalah langkah ganjil atau genap.</p>
  </details>

  <details>
  <summary><h3>C. Menentukan suku ke-n berdasarkan paritas indeks</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus tertutup u<sub>n</sub> yang terpecah menjadi dua kasus untuk indeks n ganjil dan n genap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung u<sub>n</sub> berindeks besar pada barisan dua aturan dengan memetakan n ke indeks sub-barisan k.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemetaan indeks ganjil n = 2k &minus; 1 &rarr; k = (n + 1)/2</li>
    <li>Pemetaan indeks genap n = 2k &rarr; k = n/2</li>
    <li>Penyusunan fungsi sepotong-sepotong (piecewise) untuk u<sub>n</sub></li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika a<sub>k</sub> = u<sub>2k&minus;1</sub> dan b<sub>k</sub> = u<sub>2k</sub>, maka untuk mencari u<sub>n</sub>: bila n ganjil gunakan k = (n + 1)/2 pada rumus a<sub>k</sub>; bila n genap gunakan k = n/2 pada rumus b<sub>k</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa paritas n (ganjil atau genap). 2. Konversi n menjadi urutan k di sub-barisannya. 3. Masukkan k ke rumus sub-barisan yang bersesuaian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 5, 100, 9, 95, 13, 90, ..., sub-barisan ganjil a<sub>k</sub> = 4k + 1 dan genap b<sub>k</sub> = 105 &minus; 5k. Untuk n = 21 (ganjil): k = (21 + 1)/2 = 11, maka u<sub>21</sub> = 4(11) + 1 = 45. Untuk n = 20 (genap): k = 10, maka u<sub>20</sub> = 105 &minus; 5(10) = 55. Latihan: Pada barisan 1, 2, 4, 6, 7, 18, 10, 54, ..., hitung u<sub>15</sub> dan u<sub>12</sub>. Kunci: Ganjil a<sub>k</sub> = 3k &minus; 2 (k=8 &rarr; u<sub>15</sub> = 22); Genap b<sub>k</sub> = 2&middot;3<sup>k&minus;1</sup> (k=6 &rarr; u<sub>12</sub> = 486).</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada barisan dua aturan yang masing-masing sub-barisannya berbentuk aritmatika atau geometri sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Mengubah temuan deskriptif Subbab 6.A menjadi alat hitung indeks besar seperti Bab 2 dan Bab 4. Sumber: Kirk, D. (2023), <i>Contemporary Mathematics</i>, Bag. 3.10 Arithmetic Sequences, OpenStax (https://openstax.org/books/contemporary-mathematics/pages/3-10-arithmetic-sequences).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan nilai n langsung ke rumus sub-barisan a<sub>k</sub> atau b<sub>k</sub> tanpa mengonversi n menjadi k terlebih dahulu.</p>
  </details>

  <details>
  <summary><h3>D. Menghitung jumlah n suku pada barisan dua aturan</h3></summary>
  <p><strong>Catatan:</strong> Menjumlahkan deret berhingga dari barisan dua aturan dengan memisahkan suku ganjil dan genap atau memasangkan blok berurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jumlah n suku pertama pada barisan dua aturan baik saat n genap maupun saat n ganjil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemecahan S<sub>2m</sub> = &Sigma;<sub>k=1..m</sub> a<sub>k</sub> + &Sigma;<sub>k=1..m</sub> b<sub>k</sub></li>
    <li>Penanganan n = 2m + 1: menjumlahkan m+1 suku ganjil dan m suku genap</li>
    <li>Metode penjumlahan per blok pasangan (u<sub>1</sub>+u<sub>2</sub>), (u<sub>3</sub>+u<sub>4</sub>), ...</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk n = 2m, jumlah n suku pertama adalah jumlah m suku pertama sub-barisan ganjil ditambah m suku pertama sub-barisan genap. Untuk n = 2m + 1, sub-barisan ganjil berjumlah m + 1 suku sedangkan sub-barisan genap tetap m suku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan banyak suku ganjil m<sub>1</sub> = &lceil;n/2&rceil; dan banyak suku genap m<sub>2</sub> = &lfloor;n/2&rfloor;. 2. Hitung masing-masing jumlah deretnya memakai rumus Bab 3 atau Bab 4. 3. Jumlahkan kedua hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hitung jumlah 11 suku pertama dari 3, 10, 6, 12, 9, 14, .... Terdapat 6 suku ganjil (3, 6, 9, ..., 18) berjumlah (6/2)(3+18) = 63, dan 5 suku genap (10, 12, ..., 18) berjumlah (5/2)(10+18) = 70. Total S<sub>11</sub> = 63 + 70 = 133. Latihan: Hitung S<sub>10</sub> dari barisan 1, 2, 3, 4, 5, 8, 7, 16, 9, 32. Kunci: 5 suku ganjil (1+3+5+7+9 = 25) + 5 suku genap (2+4+8+16+32 = 62) = 87.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada n berhingga dengan sub-barisan aritmatika atau geometri.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan metode deret Bab 3 dan 4 ke struktur sub-barisan Subbab 6.C. Sumber: Istiqomah (2020), <i>Modul Pembelajaran SMA Matematika Umum Kelas XI: Barisan dan Deret</i>, Kemendikbudristek (https://repositori.kemendikdasmen.go.id/21963/).</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi n sama rata m<sub>1</sub> = m<sub>2</sub> = n/2 tanpa menyadari bahwa saat n ganjil terdapat satu suku ganjil ekstra.</p>
  </details>

  <details>
  <summary><h3>E. Membedakan pola dua aturan dari barisan bertingkat</h3></summary>
  <p><strong>Catatan:</strong> Melakukan uji silang agar tidak salah mengira barisan dua aturan sebagai barisan bertingkat atau sebaliknya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih model yang tepat antara pola dua aturan dan barisan bertingkat berdasarkan syarat minimal jumlah suku yang diketahui.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan tanda selisih pada barisan dua aturan (sering naik-turun atau berosilasi)</li>
    <li>Kebutuhan minimal 6 suku awal untuk mengonfirmasi dua aturan yang masing-masing punya 3 suku</li>
    <li>Pengujian konsistensi kedua hipotesis pada suku uji terakhir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pola dua aturan memerlukan minimal 6 suku awal agar masing-masing sub-barisan (ganjil dan genap) memiliki setidaknya 3 suku untuk memverifikasi kesamaan beda atau rasio.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung selisih pertama dan kedua; jika osilatif, curigai dua aturan. 2. Pisahkan ganjil-genap bila tersedia minimal 6 suku. 3. Bandingkan kecocokan kedua model.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 4, 5, 7, 10, 14, 19, selisihnya +1, +2, +3, +4, +5 (monoton naik, bertingkat dua). Bandingkan dengan 4, 10, 7, 15, 10, 20 yang selisihnya +6, &minus;3, +8, &minus;5, +10 (berosilasi, dua aturan: ganjil +3, genap +5). Latihan: Klasifikasikan 1, 3, 2, 6, 4, 12, 8, 24 apakah bertingkat atau dua aturan, lalu tentukan suku ke-9. Kunci: Dua aturan (ganjil &times;2, genap &times;2); suku ke-9 = 16.</p>
  <h4>Batas Cakupan</h4>
  <p>Menghindari ambiguitas pada deret yang hanya memiliki 4 suku; menekankan pentingnya kecukupan data sebelum menyimpulkan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penutup Bab 6 sekaligus pengantar kewaspadaan terhadap generalisasi dini di Bab 15. Sumber: Crawford, M. (2011), <i>Introduction to Number Theory</i>, Art of Problem Solving.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil kesimpulan dua aturan hanya dari 4 suku (masing-masing 2 suku per sub-barisan), yang masih bisa ditafsirkan secara aritmatika maupun geometri.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Pola pada susunan benda</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penerjemahan susunan visual—mulai dari batang korek api, ubin bingkai persegi, keliling gabungan bertingkat, hingga tumpukan kubus—menjadi barisan bilangan dan rumus aljabar tanpa menghitung ganda elemen berimpit.</p>

  <details>
  <summary><h3>A. Pola batang korek api berderet</h3></summary>
  <p><strong>Catatan:</strong> Menghitung banyak batang korek api pada deretan segitiga atau persegi berimpit menggunakan pemisahan bagian pangkal dan penambahan tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan banyak batang korek api pada susunan ke-n dengan mengidentifikasi sisi berimpit yang tidak diulang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemecahan susunan menjadi batang awal + (n &minus; 1) kali batang tambahan</li>
    <li>Perbandingan deretan persegi berimpit (3n + 1) dan segitiga berimpit (2n + 1)</li>
    <li>Verifikasi rumus terhadap gambar n = 1, 2, 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada deretan n bangun identik yang berbagi tepat satu sisi per sambungan, jika bangun pertama membutuhkan k batang dan setiap bangun tambahan menambah m batang, maka total batang adalah u<sub>n</sub> = k + (n &minus; 1)m.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung batang pada gambar ke-1 (k). 2. Gambar susunan ke-2 dan hitung batang baru yang ditambahkan (m). 3. Periksa pada gambar ke-3 apakah penambahannya tetap m. 4. Susun u<sub>n</sub> = k + (n &minus; 1)m.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Deretan persegi dari batang korek api: 1 persegi butuh 4 batang, 2 persegi berimpit butuh 7 batang (+3), 3 persegi butuh 10 batang (+3), sehingga u<sub>n</sub> = 4 + 3(n &minus; 1) = 3n + 1; untuk 20 persegi butuh 3(20) + 1 = 61 batang. Latihan: Jika deretan segienam beraturan berimpit memakai 6 batang untuk n = 1 dan bertambah 5 batang setiap tambahan segienam, berapa batang untuk 15 segienam? Kunci: 6 + 14(5) = 76 batang.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada deretan satu baris memanjang; susunan kisi dua dimensi dibahas pada Subbab 7.B.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan barisan aritmatika Bab 2 ke objek konkret sebagai pembuka Bab 7. Sumber: NRICH Millennium Mathematics Project, <i>Graphing Number Patterns</i>, University of Cambridge (https://nrich.maths.org/problems/graphing-number-patterns).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan jumlah batang satu bangun dengan n (misal 4n untuk persegi) tanpa mengurangi sisi-sisi yang saling berimpit.</p>
  </details>

  <details>
  <summary><h3>B. Pola ubin lantai dan bingkai persegi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung banyak ubin pada bingkai tepi kolam atau taman persegi panjang tanpa menghitung dua kali ubin di keempat sudut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung banyak ubin bingkai untuk ukuran dalam n &times; n maupun p &times; l memakai prinsip pengurangan sudut atau selisih luas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Metode keliling dikurangi 4 sudut yang terhitung ganda</li>
    <li>Metode selisih dua persegi: (n + 2)<sup>2</sup> &minus; n<sup>2</sup> = 4n + 4</li>
    <li>Perluasan ke bingkai persegi panjang (p + 2)(l + 2) &minus; pl = 2p + 2l + 4</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Banyak ubin bingkai selebar 1 satuan mengelilingi bagian dalam berukuran n &times; n adalah B<sub>n</sub> = (n + 2)<sup>2</sup> &minus; n<sup>2</sup> = 4n + 4 = 4(n + 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan ukuran dalam (n &times; n). 2. Hitung sisi luar (n + 2) &times; (n + 2). 3. Kurangkan luas luar dengan luas dalam, atau hitung 4 &times; n sisi ditambah 4 sudut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kolam persegi 5 &times; 5 ubin dikelilingi 1 lapis ubin putih di tepinya. Banyak ubin putih adalah 4(5) + 4 = 24 ubin (cek: 7<sup>2</sup> &minus; 5<sup>2</sup> = 49 &minus; 25 = 24). Latihan: Taman berukuran 8 &times; 6 ubin dikelilingi jalan setapak selebar 1 ubin. Berapa banyak ubin jalan setapak? Kunci: (10 &times; 8) &minus; (8 &times; 6) = 80 &minus; 48 = 32 ubin.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada bingkai seragam selebar 1 satuan; bingkai berlapis ganda dihitung dengan mengulangi selisih ukuran luar-dalam.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan ketelitian penghitungan geometris dari Subbab 7.A dan mencegah jebakan sudut pada Bab 15. Sumber: Susanto, D., dkk. (2021), <i>Matematika untuk SMA/SMK/MAK Kelas XI</i>, Pusat Kurikulum dan Perbukuan Kemendikbudristek.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung 4 &times; (n + 2) sehingga keempat ubin sudut terhitung dua kali dan hasilnya berlebih 4 ubin.</p>
  </details>

  <details>
  <summary><h3>C. Keliling gambar gabungan bertingkat</h3></summary>
  <p><strong>Catatan:</strong> Menentukan keliling susunan tangga persegi atau piramida kotak di mana bagian dalam yang berimpit tidak ikut dihitung sebagai keliling luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung keliling bangun gabungan bertingkat dengan menghitung sisi luar saja atau menggeser proyeksi tepi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi sisi luar vs sisi dalam berimpit</li>
    <li>Metode proyeksi horizontal-vertikal untuk tangga persegi (keliling = 4n satuan untuk tangga n tingkat)</li>
    <li>Perbandingan pertumbuhan keliling (linier) vs luas (kuadratik)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk susunan tangga n tingkat dari persegi satuan berukuran sisi s (baris ke-k berisi k persegi), panjang proyeksi horizontal atas+bawah = 2ns dan vertikal kiri+kanan = 2ns, sehingga kelilingnya K<sub>n</sub> = 4ns.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Sketsa bangun untuk n = 1, 2, 3. 2. Telusuri hanya segmen batas luar. 3. Gunakan proyeksi arah mendatar dan tegak jika bangun berbentuk tangga monoton.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tangga dari persegi satuan bersisi 1 cm: n = 1 keliling 4 cm; n = 2 (3 persegi) keliling 8 cm; n = 3 (6 persegi) keliling 12 cm. Jadi untuk n = 10 tingkat (55 persegi), kelilingnya tetap 4 &times; 10 = 40 cm. Latihan: Sebuah menara dibuat dari n persegi bersisi 2 cm ditumpuk vertikal tunggal (n=1 keliling 8 cm, n=2 keliling 12 cm). Tentukan keliling untuk n = 9 persegi. Kunci: Tiap tambahan persegi menambah 2 sisi &times; 2 cm = 4 cm, sehingga K<sub>9</sub> = 8 + 8(4) = 40 cm.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada susunan poligon ortogonal bersisi seragam tanpa lubang tertutup di bagian dalam.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas konsep sisi berimpit dari Subbab 7.A ke ukuran keliling 2D. Sumber: NRICH Millennium Mathematics Project, <i>Graphing Number Patterns</i>, University of Cambridge (https://nrich.maths.org/problems/graphing-number-patterns).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan seluruh keliling persegi penyusun (4n) lalu lupa mengurangi dua kali panjang sisi yang berimpit.</p>
  </details>

  <details>
  <summary><h3>D. Pola tumpukan kubus dan piramida sederhana</h3></summary>
  <p><strong>Catatan:</strong> Menghitung banyak kubus satuan pada susunan bertingkat tiga dimensi dengan memecah struktur menjadi lapisan horizontal per ketinggian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung total kubus satuan pada tumpukan tangga 3D atau piramida persegi menggunakan penjumlahan lapisan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemecahan volume tumpukan menjadi lapisan atas ke bawah</li>
    <li>Piramida persegi n lapis: &Sigma;<sub>k=1..n</sub> k<sup>2</sup> = n(n + 1)(2n + 1)/6</li>
    <li>Tumpukan segitiga bertingkat (bilangan tetrahedral): &Sigma;<sub>k=1..n</sub> T<sub>k</sub> = n(n + 1)(n + 2)/6</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Total kubus pada piramida persegi n tingkat dengan lapisan puncak 1&times;1 hingga dasar n&times;n adalah P<sub>n</sub> = 1<sup>2</sup> + 2<sup>2</sup> + ... + n<sup>2</sup> = n(n + 1)(2n + 1)/6.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung jumlah kubus di tiap lapisan datar dari puncak (k = 1) sampai dasar (k = n). 2. Kenali pola lapisan (persegi k<sup>2</sup> atau segitiga T<sub>k</sub>). 3. Jumlahkan seluruh lapisan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Piramida kubus dengan 4 tingkat memiliki lapisan 1 + 4 + 9 + 16 = 30 kubus; cek rumus: 4(5)(9)/6 = 180/6 = 30. Latihan: Tumpukan kaleng disusun bertingkat dengan lapisan teratas 1 kaleng, bawahnya 3, lalu 6, lalu 10, lalu 15 (5 tingkat segitiga). Hitung total kaleng. Kunci: 1 + 3 + 6 + 10 + 15 = 35 kaleng (cek: 5&times;6&times;7/6 = 35).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada piramida dan tumpukan bertingkat beraturan hingga n lapisan berhingga; penghitungan luas permukaan tersembunyi tidak dibahas di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan susunan 3D dengan barisan kuadrat (Bab 12) dan bilangan segitiga (Bab 13). Sumber: Weisstein, E. W., <i>Polygonal Number</i>, Wolfram MathWorld (https://mathworld.wolfram.com/PolygonalNumber.html).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung hanya kubus yang terlihat dari tampak depan saja dan melupakan kubus penyangga di bagian belakang yang tertutup.</p>
  </details>

  <details>
  <summary><h3>E. Menyusun model aljabar dari gambar geometri berurutan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum strategi umum mengubah rangkaian gambar pola ke-1, ke-2, ke-3 menjadi rumus suku ke-n yang teruji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengekstrak struktur geometris dari gambar berurutan menjadi beberapa bentuk aljabar ekuivalen dan membuktikan kesamaannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekstraksi komponen konstan dan komponen bertumbuh langsung dari sketsa</li>
    <li>Pembuktian ekuivalensi dua cara pandang (misal 4 + 3(n &minus; 1) = 3n + 1)</li>
    <li>Uji balik rumus terhadap gambar ke-4 yang digambar manual</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua cara menguraikan pola gambar yang sama harus menghasilkan ekspresi aljabar yang identik setelah disederhanakan untuk setiap n &ge; 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung banyaknya elemen pada gambar 1, 2, 3. 2. Identifikasi bagian gambar yang bertambah saat n naik 1. 3. Tulis rumus berdasarkan geometri gambar. 4. Sederhanakan dan uji pada gambar 4.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pola huruf H dari titik: n = 1 punya 5 titik (2 kiri, 1 tengah, 2 kanan); n = 2 punya 8 titik (3 kiri, 2 tengah, 3 kanan); n = 3 punya 11 titik. Secara geometris: 2(n+1) + n = 3n + 2 titik (cek n=3: 3(3)+2 = 11). Latihan: Pola salib '+' memiliki 1 titik pusat dan 4 lengan masing-masing berisi n titik. Tulis rumus total titik dan hitung untuk n = 12. Kunci: u<sub>n</sub> = 4n + 1; untuk n = 12 adalah 49 titik.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk pola gambar beraturan berparameter tunggal n.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 dengan menyatukan pendekatan visual dan aljabar sebelum beralih ke susunan tabel pada Bab 8. Sumber: Kirk, D. (2023), <i>Contemporary Mathematics</i>, Bag. 3.10 Arithmetic Sequences, OpenStax (https://openstax.org/books/contemporary-mathematics/pages/3-10-arithmetic-sequences).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengandalkan tebakan angka dari dua gambar pertama tanpa menghubungkan suku aljabarnya dengan bentuk fisik gambar.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Pola pada tabel</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas cara menyusun, membaca, dan memprediksi isi sel pada tabel bilangan 2 dimensi, termasuk pola kalender, blok 2×2, simetri tabel perkalian, dan lintasan ular pada kisi koordinat.</p>

  <details>
  <summary><h3>A. Membaca pola baris dan kolom pada tabel bilangan</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis perubahan nilai secara horizontal (sepanjang baris) dan vertikal (sepanjang kolom) pada tabel terstruktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan beda baris dan beda kolom pada tabel bilangan serta mengisi sel kosong di baris atau kolom manapun.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Indeks sel (r, c) untuk baris r dan kolom c</li>
    <li>Beda horizontal &Delta;<sub>c</sub> antar-kolom bersebelahan</li>
    <li>Beda vertikal &Delta;<sub>r</sub> antar-baris bersebelahan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada tabel aritmatika seragam dengan nilai pojok kiri atas a<sub>1,1</sub>, beda ke kanan d<sub>c</sub>, dan beda ke bawah d<sub>r</sub>, nilai sel pada baris r kolom c adalah a<sub>r,c</sub> = a<sub>1,1</sub> + (r &minus; 1)d<sub>r</sub> + (c &minus; 1)d<sub>c</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung selisih dua sel bersebelahan dalam satu baris untuk mendapat d<sub>c</sub>. 2. Hitung selisih dua sel bersebelahan dalam satu kolom untuk mendapat d<sub>r</sub>. 3. Hitung nilai sel (r, c) dengan melangkah dari sel acuan terdekat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Suatu tabel memiliki baris 1: 2, 5, 8, 11 (d<sub>c</sub> = +3) dan kolom 1: 2, 9, 16, ... (d<sub>r</sub> = +7). Maka sel pada baris 4 kolom 5 bernilai 2 + 3(7) + 4(3) = 2 + 21 + 12 = 35. Latihan: Pada tabel dengan a<sub>1,1</sub> = 10, d<sub>c</sub> = 4, d<sub>r</sub> = 5, tentukan nilai pada baris 6 kolom 4. Kunci: 10 + 5(5) + 3(4) = 10 + 25 + 12 = 47.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada tabel berkisi persegi panjang dengan beda baris dan kolom konstan.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas konsep barisan 1D dari Bab 2 ke struktur kisi 2D. Sumber: NRICH Millennium Mathematics Project, <i>Month Mania</i>, University of Cambridge (https://nrich.maths.org/problems/month-mania).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur jumlah langkah baris (r &minus; 1) dengan nomor baris r sehingga hasil bergeser satu baris atau satu kolom.</p>
  </details>

  <details>
  <summary><h3>B. Pola pada tabel kalender dan kisi persegi 2x2</h3></summary>
  <p><strong>Catatan:</strong> Menemukan invarian penjumlahan pada blok 2&times;2 dan blok 3&times;3 dalam kalender bulanan maupun kisi bilangan berurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan dan memakai sifat kesamaan jumlah diagonal pada blok 2&times;2 serta nilai rata-rata titik tengah pada blok 3&times;3.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur kalender: kanan +1, bawah +7</li>
    <li>Invarian blok 2&times;2: a + (a + 8) = (a + 1) + (a + 7)</li>
    <li>Sifat blok 3&times;3 dengan pusat m: jumlah 9 sel = 9m</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada kisi kalender dengan sel pojok kiri atas x, blok 2&times;2 berisi [x, x+1; x+7, x+8] sehingga jumlah dua diagonalnya sama: x + (x + 8) = (x + 1) + (x + 7) = 2x + 8. Pada blok 3&times;3 berpusat di m, jumlah kesembilan selnya adalah 9m.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan sel acuan x (pojok kiri atas untuk 2&times;2, atau pusat m untuk 3&times;3). 2. Nyatakan seluruh sel lain sebagai x + selisih. 3. Selesaikan persamaan linear sederhana dari jumlah yang diketahui.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kalender, jumlah 4 tanggal dalam persegi 2&times;2 adalah 64. Maka 4x + 16 = 64 &rarr; 4x = 48 &rarr; x = 12, sehingga keempat tanggal tersebut adalah 12, 13, 19, dan 20. Latihan: Jika jumlah 9 tanggal dalam blok 3&times;3 pada kalender adalah 135, tentukan tanggal di pusat blok dan tanggal terbesar di blok itu. Kunci: Pusat m = 135/9 = 15; tanggal terbesar = 15 + 8 = 23.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk tanggal-tanggal yang utuh berada dalam satu bulan kalender (tanpa terpotong akhir bulan).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan aljabar tabel dari Subbab 8.A pada konteks nyata kalender bulanan. Sumber: NRICH Millennium Mathematics Project, <i>Month Mania</i>, University of Cambridge (https://nrich.maths.org/problems/month-mania).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan perbedaan ke bawah adalah +10 (seperti tabel ratusan) padahal pada kalender mingguan pergeseran ke bawah adalah +7.</p>
  </details>

  <details>
  <summary><h3>C. Pola pada tabel perkalian dan kisi koordinat</h3></summary>
  <p><strong>Catatan:</strong> Mengungkap simetri, pola kelipatan pada diagonal utama, dan selisih sel pada tabel perkalian <em>n</em> &times; <em>n</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jumlah sel pada baris, kolom, diagonal, atau persegi dalam tabel perkalian serta memanfaatkan simetrinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi sel tabel perkalian P(r, c) = r &times; c</li>
    <li>Sifat simetri P(r, c) = P(c, r) terhadap diagonal utama r = c</li>
    <li>Diagonal utama membentuk barisan bilangan kuadrat k<sup>2</sup></li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada tabel perkalian berukuran N &times; N, nilai sel (r, c) adalah rc. Jumlah seluruh sel pada baris ke-r adalah r &middot; N(N + 1)/2, dan jumlah seluruh sel pada tabel N &times; N adalah [N(N + 1)/2]<sup>2</sup>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Nyatakan setiap sel sebagai hasil kali indeks baris dan kolom. 2. Gunakan sifat distributif untuk memfaktorkan indeks yang tetap. 3. Gunakan rumus jumlah bilangan asli T<sub>N</sub> = N(N+1)/2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada tabel perkalian 5 &times; 5, jumlah seluruh bilangan pada baris ke-3 adalah 3(1 + 2 + 3 + 4 + 5) = 3 &times; 15 = 45, dan jumlah total seluruh 25 sel adalah 15<sup>2</sup> = 225. Latihan: Tentukan jumlah semua bilangan pada diagonal utama tabel perkalian 6 &times; 6. Kunci: 1<sup>2</sup> + 2<sup>2</sup> + 3<sup>2</sup> + 4<sup>2</sup> + 5<sup>2</sup> + 6<sup>2</sup> = 1 + 4 + 9 + 16 + 25 + 36 = 91.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada tabel perkalian bilangan asli standar mulai dari indeks 1.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan deret aritmatika (Bab 3) dan bilangan kuadrat (Bab 12) di dalam kerangka tabel. Sumber: Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <i>Concrete Mathematics</i> (ed. ke-2), Addison-Wesley.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung jumlah semua sel dengan menjumlahkan baris per baris secara manual tanpa memfaktorkan jumlah baris pertama.</p>
  </details>

  <details>
  <summary><h3>D. Pola ular dan pengisian tabel berarah</h3></summary>
  <p><strong>Catatan:</strong> Menentukan posisi baris dan kolom suatu bilangan pada tabel yang diisi secara zig-zag (ular) atau spiral persegi sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan koordinat (baris, kolom) dari bilangan k pada tabel berlebar W yang diisi bolak-balik (boustrophedon).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengisian zig-zag: baris ganjil kiri-ke-kanan, baris genap kanan-ke-kiri</li>
    <li>Menentukan nomor baris r = &lceil;k / W&rceil;</li>
    <li>Menentukan nomor kolom c berdasarkan paritas r dan sisa pembagian</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada tabel ular berlebar W kolom (dimulai dari 1 di baris 1 kolom 1), bilangan k berada pada baris r = &lceil;k / W&rceil; dengan posisi sisa s = ((k &minus; 1) mod W) + 1. Jika r ganjil maka kolom c = s; jika r genap maka kolom c = W + 1 &minus; s.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung r = &lceil;k / W&rceil;. 2. Hitung posisi dalam baris s = k &minus; (r &minus; 1)W. 3. Jika r ganjil, ambil c = s dari kiri; jika r genap, balik arah menjadi c = W + 1 &minus; s.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada tabel ular lebar W = 5 kolom (baris 1: 1..5 kiri-ke-kanan; baris 2: 10..6 kanan-ke-kiri), di mana letak bilangan 18? r = &lceil;18/5&rceil; = 4 (genap), s = 18 &minus; 15 = 3, sehingga c = 5 + 1 &minus; 3 = 3 (baris 4, kolom 3). Latihan: Pada tabel ular lebar W = 6 kolom, tentukan baris dan kolom bilangan 29. Kunci: r = &lceil;29/6&rceil; = 5 (ganjil), s = 29 &minus; 24 = 5 &rarr; baris 5, kolom 5.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada tabel berlebar tetap W dengan arah bolak-balik horizontal; spiral koordinat tak terbatas hanya dibahas sebagai pengayaan.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan indeks pembagian (Bab 1 &amp; 9) dengan pemetaan kisi tabel Subbab 8.A. Sumber: Crawford, M. (2011), <i>Introduction to Number Theory</i>, Art of Problem Solving.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membalik urutan kolom pada baris berindeks genap sehingga semua baris dianggap berjalan dari kiri ke kanan.</p>
  </details>

  <details>
  <summary><h3>E. Memprediksi sel kosong dan verifikasi konsistensi tabel</h3></summary>
  <p><strong>Catatan:</strong> Mengisi teka-teki tabel bilangan yang hanya diketahui beberapa selnya dan menguji konsistensi lintas baris serta kolom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melengkapi sel-sel kosong pada tabel berpola gabungan dan memverifikasi bahwa aturan baris dan kolom tidak saling bertentangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menemukan baris atau kolom dengan informasi terbanyak sebagai titik mulai</li>
    <li>Menghitung sel perantara untuk membuka baris/kolom lain</li>
    <li>Uji silang hasil pengisian pada seluruh baris dan kolom</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suatu tabel dikatakan konsisten apabila setiap sel (r, c) memenuhi aturan baris ke-r dan aturan kolom ke-c secara simultan tanpa kontradiksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cari baris atau kolom yang memiliki minimal dua sel terisi untuk menentukan aturannya. 2. Isi sel kosong pada baris/kolom itu terlebih dahulu. 3. Gunakan sel baru tersebut untuk menyelesaikan arah tegak lurusnya. 4. Cek seluruh tabel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Diketahui tabel 3&times;3 beraturan aritmatika di setiap baris dan kolom dengan sel (1,1)=4, (1,3)=12, dan (3,1)=14. Dari baris 1 diperoleh d<sub>c</sub> = (12&minus;4)/2 = 4, sehingga (1,2)=8. Dari kolom 1 diperoleh d<sub>r</sub> = (14&minus;4)/2 = 5, sehingga (2,1)=9. Maka (3,3) = 4 + 2(5) + 2(4) = 22. Latihan: Pada tabel 3&times;3 aritmatika seragam, diketahui (1,2)=10, (2,2)=15, dan (2,3)=18. Tentukan nilai (1,1) dan (3,3). Kunci: d<sub>r</sub>=5, d<sub>c</sub>=3; (1,1) = 10 &minus; 3 = 7, (3,3) = 15 + 5 + 3 = 23.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada tabel berukuran kecil hingga menengah dengan aturan aritmatika atau perkalian konsisten.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 dengan validasi silang sebelum melangkah ke pola berulang bercabang di Bab 9. Sumber: NRICH Millennium Mathematics Project, <i>Month Mania</i>, University of Cambridge (https://nrich.maths.org/problems/month-mania).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengisi sel secara tebak-tebakan tanpa memeriksa apakah nilai tersebut masih memenuhi aturan di arah yang tegak lurus.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Pola berulang bercabang</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pola siklik yang lebih kompleks: penentuan periode siklus, aritmatika sisa untuk posisi jauh, pola dengan awalan tak berulang (pra-periode), barisan bercabang bersyarat, dan pertemuan dua siklus berbeda periode.</p>

  <details>
  <summary><h3>A. Mengidentifikasi panjang periode pada siklus tunggal dan bertingkat</h3></summary>
  <p><strong>Catatan:</strong> Menentukan panjang siklus berulang T yang tepat, termasuk membedakan periode semu dari periode sejati.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan panjang periode terkecil T dari suatu barisan berulang serta memverifikasi minimal dua siklus penuh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi periode T: u<sub>n+T</sub> = u<sub>n</sub> untuk semua n &ge; 1</li>
    <li>Perbedaan sub-blok berulang di dalam siklus (misal A, B, A, C bukan periode 2)</li>
    <li>Syarat minimal dua putaran penuh untuk memastikan periode</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan bulat positif T terkecil yang memenuhi u<sub>n+T</sub> = u<sub>n</sub> untuk setiap n dalam bagian periodik disebut panjang periode fundamental.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat kandidat panjang periode T saat elemen pertama muncul lagi. 2. Uji apakah seluruh T elemen berikutnya cocok satu per satu. 3. Jika gagal, cari kemunculan berikutnya dari elemen awal dan ulangi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada barisan 1, 2, 1, 3, 1, 2, 1, 3, ..., angka 1 muncul di posisi 1 dan 3, tetapi posisi 2 (2) berbeda dengan posisi 4 (3), sehingga T bukan 2 melainkan T = 4 dengan blok (1, 2, 1, 3). Latihan: Tentukan panjang periode fundamental dari 4, 7, 4, 7, 9, 4, 7, 4, 7, 9, .... Kunci: T = 5 dengan blok (4, 7, 4, 7, 9).</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada barisan yang periodik murni; awalan tak berulang dibahas di Subbab 9.C.</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam konsep periode Subbab 1.A dari pola sederhana ke pola bercabang internal. Sumber: Crawford, M. (2011), <i>Introduction to Number Theory</i>, Art of Problem Solving.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghentikan pemeriksaan hanya pada elemen pertama yang berulang sehingga menyimpulkan periode lebih pendek dari periode sebenarnya.</p>
  </details>

  <details>
  <summary><h3>B. Menentukan suku ke-n dengan aritmatika sisa</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan pembagian bersisa n mod T secara akurat untuk suku berindeks ratusan hingga ribuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan indeks n sembarang ke posisi dalam blok periode 1..T tanpa kesalahan indeks nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemetaan posisi P = ((n &minus; 1) mod T) + 1</li>
    <li>Penanganan sisa 0 pada n mod T sebagai posisi ke-T</li>
    <li>Verifikasi pada indeks kecil di siklus kedua</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk barisan periodik murni dengan blok (b<sub>1</sub>, b<sub>2</sub>, ..., b<sub>T</sub>), suku ke-n adalah b<sub>P</sub> dengan P = ((n &minus; 1) mod T) + 1 (ekuivalen: sisa n &divide; T jika tak nol, dan T jika sisa 0).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan panjang periode T sudah valid. 2. Hitung r = n mod T. 3. Jika r = 0 ambil b<sub>T</sub>; jika r &gt; 0 ambil b<sub>r</sub>. 4. Cek rumus dengan n = T + 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Blok berperiode 6 adalah (2, 5, 8, 5, 2, 0). Untuk mencari u<sub>2026</sub>: 2026 = 6 &times; 337 + 4, sisa r = 4, sehingga u<sub>2026</sub> = b<sub>4</sub> = 5. Latihan: Jika blok periode 7 adalah (M, S, R, K, J, Sb, Mg), tentukan elemen ke-700 dan ke-703. Kunci: 700 mod 7 = 0 &rarr; b<sub>7</sub> = Mg; 703 mod 7 = 3 &rarr; b<sub>3</sub> = R.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk barisan periodik murni mulai dari suku pertama.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan panjang periode dari Subbab 9.A untuk perhitungan langsung indeks besar. Sumber: Kirk, D. (2023), <i>Contemporary Mathematics</i>, Bag. 3.10 Arithmetic Sequences, OpenStax (https://openstax.org/books/contemporary-mathematics/pages/3-10-arithmetic-sequences).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil elemen pertama b<sub>1</sub> ketika sisa pembagian bernilai 0.</p>
  </details>

  <details>
  <summary><h3>C. Pola dengan awalan tak berulang</h3></summary>
  <p><strong>Catatan:</strong> Menangani barisan yang memiliki m suku pembuka unik (ekor/pra-periode) sebelum akhirnya memasuki siklus berulang berperiode T.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan bagian pra-periode sepanjang m dari bagian periodik berpanjang T untuk menentukan suku ke-n.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan pra-periode (u<sub>1</sub>..u<sub>m</sub>) dan siklus berulang (mulai u<sub>m+1</sub>)</li>
    <li>Penyesuaian indeks: n' = n &minus; m untuk n &gt; m</li>
    <li>Contoh nyata pada pecahan desimal berulang campuran (seperti 1/6 = 0,1666...)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika barisan memiliki m suku awal tak berulang diikuti blok berperiode T mulai indeks m + 1, maka untuk n &le; m nilai u<sub>n</sub> dibaca langsung; sedangkan untuk n &gt; m posisinya dalam siklus adalah ((n &minus; m &minus; 1) mod T) + 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tandai batas akhir bagian yang tidak berulang (m suku). 2. Jika n &le; m, baca langsung. 3. Jika n &gt; m, kurangkan n dengan m terlebih dahulu, lalu cari sisa pembagian oleh T.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Barisan 9, 4, 2, 7, 5, 2, 7, 5, 2, 7, 5, ... memiliki pra-periode m = 2 (yaitu 9, 4) dan siklus T = 3 yaitu (2, 7, 5) mulai suku ke-3. Untuk u<sub>50</sub>: n' = 50 &minus; 2 = 48; 48 mod 3 = 0, sehingga mengambil elemen ke-3 siklus yakni 5. Latihan: Pada desimal 0,31848484..., tentukan angka ke-25 di belakang koma. Kunci: m = 2 (angka 3, 1), siklus T = 2 (8, 4). n' = 25 &minus; 2 = 23; 23 mod 2 = 1 &rarr; angka ke-25 adalah 8.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada barisan yang pasti masuk ke siklus berulang berhingga setelah m langkah.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas Subbab 9.B untuk kasus campuran pra-periodik dan periodik. Sumber: Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <i>Concrete Mathematics</i> (ed. ke-2), Addison-Wesley.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi n langsung dengan T tanpa mengurangkan panjang pra-periode m terlebih dahulu.</p>
  </details>

  <details>
  <summary><h3>D. Pola bercabang berdasarkan kondisi nilai sebelumnya</h3></summary>
  <p><strong>Catatan:</strong> Mempelajari barisan yang aturan langkah berikutnya ditentukan oleh sifat nilai suku saat ini (misalnya ganjil vs genap, atau lebih kecil vs lebih besar dari ambang).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melacak lintasan barisan bercabang bersyarat hingga menemukan titik tetap atau siklus berulang yang terbentuk.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan bersyarat berbasis paritas atau rentang nilai</li>
    <li>Pelacakan lintasan nilai hingga memasuki siklus (seperti pola 3n + 1 atau penjumlahan kuadrat digit)</li>
    <li>Identifikasi titik tetap (fixed point) di mana u<sub>n+1</sub> = u<sub>n</sub></li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Barisan bercabang didefinisikan oleh fungsi bertingkat: u<sub>n+1</sub> = f(u<sub>n</sub>) jika kondisi P(u<sub>n</sub>) terpenuhi, dan u<sub>n+1</sub> = g(u<sub>n</sub>) jika tidak terpenuhi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi kondisi P pada suku saat ini u<sub>n</sub>. 2. Pilih cabang rumus yang sesuai. 3. Hitung u<sub>n+1</sub> dan catat jejaknya hingga terlihat pengulangan atau konvergensi ke siklus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Aturan: jika u<sub>n</sub> genap maka u<sub>n+1</sub> = u<sub>n</sub>/2; jika u<sub>n</sub> ganjil maka u<sub>n+1</sub> = u<sub>n</sub> + 5. Mulai dari u<sub>1</sub> = 6: 6 &rarr; 3 &rarr; 8 &rarr; 4 &rarr; 2 &rarr; 1 &rarr; 6 (siklus panjang 6: 6, 3, 8, 4, 2, 1), sehingga u<sub>100</sub> adalah elemen ke-(100 mod 6 = 4) = 4. Latihan: Dengan aturan jika genap dibagi 2, jika ganjil dikali 3 tambah 1, mulai dari u<sub>1</sub> = 5, tentukan u<sub>7</sub>. Kunci: 5 &rarr; 16 &rarr; 8 &rarr; 4 &rarr; 2 &rarr; 1 &rarr; 4, jadi u<sub>7</sub> = 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya melacak contoh-contoh konkret dengan langkah berhingga hingga siklus ditemukan; tidak membahas pembuktian konjektur Collatz umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan aturan bersyarat dengan deteksi pra-periode Subbab 9.C. Sumber: Crawford, M. (2011), <i>Introduction to Number Theory</i>, Art of Problem Solving.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan cabang rumus tanpa memeriksa ulang kondisi nilai baru di setiap langkah.</p>
  </details>

  <details>
  <summary><h3>E. Menentukan titik pertemuan dua siklus dengan periode berbeda</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kapan dua peristiwa atau dua barisan berulang dengan periode T<sub>1</sub> dan T<sub>2</sub> kembali sinkron pada fase yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan indeks pertemuan berikutnya dari dua siklus berbeda periode menggunakan Kelipatan Persekutuan Terkecil (KPK).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sinkronisasi dua siklus berawal sama: terjadi setiap kelipatan KPK(T<sub>1</sub>, T<sub>2</sub>)</li>
    <li>Penghitungan pertemuan ketika posisi awal kedua siklus berbeda fase</li>
    <li>Verifikasi dengan mendaftar pasangan fase</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika dua proses periodik dengan panjang periode T<sub>1</sub> dan T<sub>2</sub> berada pada kondisi awal yang sama di langkah ke-0 (atau ke-1), keduanya kembali bertemu pada fase yang sama setiap kelipatan K = KPK(T<sub>1</sub>, T<sub>2</sub>) langkah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan periode masing-masing siklus T<sub>1</sub> dan T<sub>2</sub>. 2. Hitung K = KPK(T<sub>1</sub>, T<sub>2</sub>). 3. Jika awal tidak sinkron, daftar langkah pertemuan pertama pada siklus yang lebih besar lalu tambahkan kelipatan K.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Barisan A berperiode 4: (X, Y, Z, W) dan Barisan B berperiode 6: (X, P, Q, R, S, T). Keduanya sama-sama bernilai X pada posisi 1. KPK(4, 6) = 12, sehingga keduanya kembali bertemu di fase awal pada posisi 1 + 12 = 13, 25, 37, .... Latihan: Lampu A berkedip tiap 8 detik dan lampu B berkedip tiap 12 detik. Jika keduanya berkedip bersamaan pada detik ke-0, berapa kali keduanya berkedip bersamaan dalam 120 detik (termasuk detik ke-0 dan ke-120)? Kunci: KPK(8, 12) = 24 detik; detik 0, 24, 48, 72, 96, 120 &rarr; 6 kali.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada dua atau tiga siklus berperiode bilangan bulat positif.</p>
  <h4>Keterkaitan</h4>
  <p>Mengakhiri Bab 9 dengan menggabungkan periode (Subbab 9.A) dan keterbagian KPK menuju strategi tebak pola di Bab 10. Sumber: Istiqomah (2020), <i>Modul Pembelajaran SMA Matematika Umum Kelas XI: Barisan dan Deret</i>, Kemendikbudristek (https://repositori.kemendikdasmen.go.id/21963/).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan T<sub>1</sub> &times; T<sub>2</sub> langsung tanpa membagi dengan FPB(T<sub>1</sub>, T<sub>2</sub>), sehingga melewatkan pertemuan yang lebih awal.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Menebak suku ke-n tanpa rumus</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih intuisi dan teknik heuristik untuk menemukan suku tertentu tanpa harus menurunkan rumus tertutup penuh, melalui eksplorasi kasus kecil, daftar selisih dekat, metode teleskopik, lompatan indeks, dan uji verifikasi.</p>

  <details>
  <summary><h3>A. Eksplorasi kasus kecil n = 1, 2, 3, 4 untuk menemukan struktur</h3></summary>
  <p><strong>Catatan:</strong> Mengubah soal berindeks besar menjadi versi kecil yang mudah dihitung manual demi menangkap pola yang tersembunyi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyederhanakan soal kompleks menjadi kasus n = 1, 2, 3, 4, menyusun datanya, dan merumuskan dugaan pola.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip Polya / AoPS: uji kasus terkecil n = 1, 2, 3, 4</li>
    <li>Pencatatan proses pembentukan nilai, bukan hanya angka akhirnya</li>
    <li>Pengamatan perubahan struktur saat n bertambah 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan menghitung kasus n = 1, 2, 3, 4 secara eksplisit dan mempertahankan bentuk perhitungannya (tidak langsung dilebur), struktur pembentuk suku ke-n sering terlihat langsung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ganti parameter besar (misal 100) dengan n = 1, 2, 3, 4. 2. Hitung tiap kasus sambil menjaga bentuk penjumlahan atau perkaliannya. 3. Amati bagian mana yang berubah mengikuti n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Berapa jumlah 1/(1&times;2) + 1/(2&times;3) + ... + 1/(99&times;100)? Uji kasus kecil: n=1: 1/2; n=2: 1/2 + 1/6 = 2/3; n=3: 2/3 + 1/12 = 3/4. Polanya n/(n+1), maka untuk n = 99 hasilnya 99/100. Latihan: Tentukan nilai 1&middot;1! + 2&middot;2! + 3&middot;3! + ... + 10&middot;10! dengan menguji n = 1, 2, 3, 4. Kunci: n=1: 1 (2!&minus;1); n=2: 5 (3!&minus;1); n=3: 23 (4!&minus;1); untuk n=10 hasilnya 11! &minus; 1 = 39.916.799.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfungsi sebagai teknik penemuan dugaan; kebenaran umum tetap perlu diuji pada kasus tambahan atau pembuktian.</p>
  <h4>Keterkaitan</h4>
  <p>Membuka Bab 10 dengan pendekatan heuristik olimpiade sebelum membahas daftar selisih di Subbab 10.B. Sumber: Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <i>Concrete Mathematics</i> (ed. ke-2), Addison-Wesley.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menyederhanakan hasil akhir kasus kecil menjadi satu angka desimal atau pecahan tak terhubung sehingga struktur aslinya hilang.</p>
  </details>

  <details>
  <summary><h3>B. Metode daftar selisih berurutan untuk ekstrapolasi dekat</h3></summary>
  <p><strong>Catatan:</strong> Menentukan suku yang berjarak 2 sampai 5 langkah di depan tanpa menurunkan rumus kuadratik atau polinomial penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memperpanjang tabel selisih ke kanan secara bertahap untuk memperoleh suku dekat dengan cepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekstrapolasi mundur-maju dari tingkat selisih paling bawah yang konstan</li>
    <li>Keunggulan kecepatan untuk target berjarak &le; 5 langkah dari suku terakhir</li>
    <li>Batas efisiensi: kapan beralih ke rumus tertutup Bab 5</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika &Delta;<sup>k</sup>u konstan sebesar c, maka nilai tingkat di atasnya bertambah sebesar c per langkah, dan seterusnya naik hingga tingkat suku asli u<sub>n</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Susun tabel selisih dari suku yang ada sampai baris konstan. 2. Tambahkan konstanta tersebut ke kanan pada baris terakhir. 3. Jumlahkan ke atas secara diagonal dari bawah ke atas hingga mendapat u<sub>n+1</sub>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Diketahui 3, 6, 11, 18, 27. Selisih pertama: 3, 5, 7, 9; selisih kedua: 2, 2, 2. Untuk mencari 2 suku berikutnya: tambah 2 pada selisih pertama &rarr; 11 dan 13, lalu 27 + 11 = 38 dan 38 + 13 = 51. Latihan: Tentukan dua suku berikutnya dari 1, 5, 14, 30, 55, ... menggunakan daftar selisih. Kunci: &Delta;u = 4, 9, 16, 25; &Delta;<sup>2</sup>u = 5, 7, 9; &Delta;<sup>3</sup>u = 2, 2 &rarr; berikutnya &Delta;<sup>2</sup>u = 11, 13; &Delta;u = 36, 49; suku = 91 dan 140.</p>
  <h4>Batas Cakupan</h4>
  <p>Efektif untuk ekstrapolasi jarak dekat (&le; 5 suku); untuk suku ke-50 gunakan rumus Newton Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan tabel selisih Bab 5 secara praktis tanpa perlu menyelesaikan sistem persamaan koefisien. Sumber: Weisstein, E. W., <i>Finite Difference</i>, Wolfram MathWorld (https://mathworld.wolfram.com/FiniteDifference.html).</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menjumlahkan diagonal arah terbalik atau lupa menambah baris selisih kedua sebelum baris pertama.</p>
  </details>

  <details>
  <summary><h3>C. Teknik pengelompokan dan teleskopik sederhana</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan penjumlahan atau perkalian panjang dengan memasangkan suku berlawanan atau saling meniadakan (teleskopik).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali suku-suku yang saling meniadakan pada deret berantai dan menyisakan hanya suku ujung awal serta akhir.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas teleskopik penjumlahan: &Sigma;<sub>k=1..n</sub> (f(k+1) &minus; f(k)) = f(n+1) &minus; f(1)</li>
    <li>Identitas teleskopik perkalian pecahan berantai</li>
    <li>Pengelompokan tanda selang-seling (+, &minus;, +, &minus;)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam deret teleskopik &Sigma;<sub>k=1</sub><sup>n</sup> (a<sub>k</sub> &minus; a<sub>k+1</sub>), seluruh suku tengah saling menghapus sehingga tersisa a<sub>1</sub> &minus; a<sub>n+1</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ubah tiap suku menjadi selisih atau hasil bagi dua bentuk berurutan. 2. Tulis 3 suku pertama dan 2 suku terakhir untuk melihat pola coretan. 3. Pastikan pasangan yang tersisa simetris di ujung awal dan akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hitung (1 &minus; 1/2)(1 &minus; 1/3)(1 &minus; 1/4)...(1 &minus; 1/50) = (1/2)(2/3)(3/4)...(49/50) = 1/50 karena seluruh pembilang dan penyebut tengah saling mencoret. Latihan: Hitung 100 &minus; 98 + 96 &minus; 94 + ... + 4 &minus; 2. Kunci: Ada 25 pasang selisih (100&minus;98)=2, (96&minus;94)=2, ..., (4&minus;2)=2; total = 25 &times; 2 = 50.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada bentuk teleskopik dan pengelompokan berpasangan yang polanya konsisten.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan metode berpasangan Bab 3 dengan penyederhanaan pola suku jauh tanpa rumus. Sumber: Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <i>Concrete Mathematics</i> (ed. ke-2), Addison-Wesley.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menentukan jumlah pasangan atau salah mencoret suku ujung saat deret ganjil tidak berpasangan penuh.</p>
  </details>

  <details>
  <summary><h3>D. Menggunakan nilai acuan terdekat dan lompatan indeks</h3></summary>
  <p><strong>Catatan:</strong> Menghitung suku yang jauh dengan melompat dari suku acuan terdekat yang sudah diketahui, tanpa perlu kembali mencari u<sub>1</sub>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung u<sub>n</sub> secara langsung dari suku acuan u<sub>m</sub> menggunakan selisih indeks (n &minus; m).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus lompatan aritmatika: u<sub>n</sub> = u<sub>m</sub> + (n &minus; m)b</li>
    <li>Rumus lompatan geometri: u<sub>n</sub> = u<sub>m</sub> &middot; r<sup>n&minus;m</sup></li>
    <li>Lompatan blok berperiode: u<sub>n</sub> = u<sub>n&minus;kT</sub></li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk barisan aritmatika berlaku u<sub>n</sub> = u<sub>m</sub> + (n &minus; m)b, dan untuk barisan geometri berlaku u<sub>n</sub> = u<sub>m</sub> &middot; r<sup>n&minus;m</sup> bagi sembarang indeks m, n &ge; 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih suku acuan u<sub>m</sub> yang paling dekat dengan target n. 2. Hitung selisih indeks &Delta;n = n &minus; m (bisa positif atau negatif). 3. Kalikan dengan beda (atau pangkatkan rasio).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada barisan aritmatika dengan beda b = 6, diketahui u<sub>45</sub> = 280. Maka u<sub>52</sub> = 280 + (52 &minus; 45) &times; 6 = 280 + 42 = 322, dan u<sub>40</sub> = 280 + (40 &minus; 45) &times; 6 = 250. Latihan: Pada barisan geometri dengan rasio r = 2, diketahui u<sub>12</sub> = 6.144. Tentukan u<sub>15</sub> dan u<sub>10</sub>. Kunci: u<sub>15</sub> = 6.144 &times; 2<sup>3</sup> = 49.152; u<sub>10</sub> = 6.144 / 2<sup>2</sup> = 1.536.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada barisan yang beda atau rasionya sudah pasti konstan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghemat langkah aljabar dibanding selalu mencari suku pertama a seperti pada Bab 2 dan 4. Sumber: Kirk, D. (2023), <i>Contemporary Mathematics</i>, Bag. 3.10 Arithmetic Sequences, OpenStax (https://openstax.org/books/contemporary-mathematics/pages/3-10-arithmetic-sequences).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan (n &minus; m &minus; 1) alih-alih (n &minus; m) karena terbiasa dengan rumus dari suku pertama (n &minus; 1).</p>
  </details>

  <details>
  <summary><h3>E. Verifikasi dugaan pola dengan uji kasus tambahan</h3></summary>
  <p><strong>Catatan:</strong> Mencegah jebakan pola kebetulan dengan mewajibkan uji silang terhadap minimal satu suku yang belum dipakai saat menyusun dugaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memvalidasi dugaan aturan pola dengan menghitung suku uji terpisah sebelum menerapkannya pada target.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan data latih (suku 1..3) dan data uji (suku 4..5)</li>
    <li>Penolakan dugaan jika gagal pada satu suku saja</li>
    <li>Pemeriksaan contoh penyangkal sederhana</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah aturan dugaan dinyatakan layak dipakai apabila ia mereproduksi seluruh suku yang diketahui tanpa pengecualian, bukan hanya 2 atau 3 suku pertama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Susun dugaan aturan dari 3 suku pertama. 2. Hitung prediksi untuk suku ke-4 dan ke-5 menggunakan dugaan tersebut. 3. Bandingkan dengan data soal; jika berbeda, revisi dugaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Diberikan barisan 1, 4, 9, 22, 49, .... Tiga suku pertamanya (1, 4, 9) memunculkan dugaan aturan kuadrat u<sub>n</sub> = n<sup>2</sup>, tetapi uji pada suku ke-4 memberi 4<sup>2</sup> = 16 &ne; 22 dan suku ke-5 memberi 5<sup>2</sup> = 25 &ne; 49 (rumus sebenarnya adalah u<sub>n</sub> = n<sup>2</sup> + (n&minus;1)(n&minus;2)(n&minus;3)). Dugaan u<sub>n</sub> = n<sup>2</sup> wajib ditolak. Latihan: Barisan 2, 4, 6, 10, 16, ... memiliki tiga suku awal 2, 4, 6. Mengapa aturan u<sub>n</sub> = 2n salah? Kunci: Untuk n = 4 rumus memberi 8, padahal suku ke-4 adalah 10 (aturan sebenarnya adalah penjumlahan dua suku sebelumnya: 2+4=6, 4+6=10, 6+10=16).</p>
  <h4>Batas Cakupan</h4>
  <p>Menekankan disiplin verifikasi heuristik; pembuktian deduktif formal dengan induksi dibahas di Buku 42.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 sekaligus menyiapkan pola pikir kritis terhadap sisa pembagian di Bab 11 dan jebakan di Bab 15. Sumber: Crawford, M. (2011), <i>Introduction to Number Theory</i>, Art of Problem Solving.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menerima rumus dugaan hanya karena cocok untuk dua atau tiga suku pertama.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Pola pada sisa pembagian</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas keteraturan periodik pada sisa pembagian (aritmatika modulo), termasuk siklus digit satuan perpangkatan, pola sisa barisan rekursif seperti Fibonacci, sisa jumlah/kali berantai, serta penerapannya pada kalender dan kode.</p>

  <details>
  <summary><h3>A. Sisa pembagian bilangan berurutan modulo m</h3></summary>
  <p><strong>Catatan:</strong> Mengenali bahwa sisa pembagian bilangan bulat oleh m selalu berulang dalam siklus panjang m.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan sisa pembagian suatu bilangan atau barisan aritmatika terhadap pembagi m menggunakan siklus modulo.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi sisa pembagian a mod m &isin; {0, 1, ..., m &minus; 1}</li>
    <li>Sifat penjumlahan sisa: (a + b) mod m = ((a mod m) + (b mod m)) mod m</li>
    <li>Siklus sisa pada kelipatan k modulo m</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk bilangan bulat a dan pembagi positif m, terdapat tepat satu pasangan bilangan bulat q dan r dengan a = qm + r dan 0 &le; r &lt; m.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bagi suku awal dengan m untuk mencatat sisa awal r<sub>1</sub>. 2. Tambahkan beda b ke sisa lalu ambil mod m untuk mendapat sisa berikutnya. 3. Hentikan daftar saat siklus sisa mulai berulang penuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Barisan 3, 7, 11, 15, 19, ... dibagi 5 bersisa berturut-turut 3, 2, 1, 0, 4, 3, 2, 1, 0, 4, ... (periode 5). Suku ke-23 bersisa sama dengan suku ke-(23 mod 5 = 3), yaitu 1. Latihan: Tentukan sisa pembagian suku ke-40 barisan 2, 5, 8, 11, ... jika dibagi 4. Kunci: Sisa dibagi 4 adalah 2, 1, 0, 3, 2, 1, 0, 3, ... (periode 4); 40 mod 4 = 0 &rarr; elemen ke-4 siklus, yaitu sisa 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada pembagi bilangan bulat positif m kecil–menengah; teorema Fermat/Euler penuh dibahas pada cabang Teori Bilangan.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan konsep periode Bab 9 dengan sifat pembagian bilangan bulat. Sumber: Crawford, M. (2011), <i>Introduction to Number Theory</i>, Art of Problem Solving.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan sisa negatif pada pengurangan modulo tanpa menyesuaikannya ke rentang 0 sampai m &minus; 1.</p>
  </details>

  <details>
  <summary><h3>B. Pola digit satuan pada perpangkatan bilangan bulat</h3></summary>
  <p><strong>Catatan:</strong> Menentukan angka terakhir (digit satuan) dari bilangan berpangkat besar melalui siklus modulo 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan panjang siklus digit satuan dari sembarang bilangan pokok dan menghitung digit satuan a<sup>k</sup> untuk k besar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Reduksi basis: hanya digit satuan basis (a mod 10) yang memengaruhi digit satuan pangkat</li>
    <li>Panjang siklus digit satuan maksimal 4 untuk semua digit 0..9</li>
    <li>Daftar panjang siklus: 1 untuk {0,1,5,6}, 2 untuk {4,9}, dan 4 untuk {2,3,7,8}</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Digit satuan dari a<sup>k</sup> (k &ge; 1) sama dengan (a mod 10)<sup>k</sup> mod 10, yang selalu periodik dengan panjang periode T &isin; {1, 2, 4}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil digit satuan basis d = a mod 10. 2. Hitung digit satuan d<sup>1</sup>, d<sup>2</sup>, d<sup>3</sup>, ... sampai berulang untuk menemukan T. 3. Hitung r = k mod T (jika 0 ambil posisi ke-T). 4. Ambil elemen ke-r siklus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tentukan digit satuan dari 2027<sup>2026</sup>. Basis berdigit satuan 7; siklus 7<sup>1</sup>=7, 7<sup>2</sup>=49(9), 7<sup>3</sup>=343(3), 7<sup>4</sup>=2401(1), 7<sup>5</sup>=...7 (T = 4). Pangkat 2026 mod 4 = 2, maka digit satuannya adalah elemen ke-2 yaitu 9. Latihan: Tentukan digit satuan dari 4<sup>99</sup> + 6<sup>50</sup>. Kunci: Siklus 4 adalah (4, 6) berperiode 2 &rarr; 4<sup>99</sup> berujung 4; 6<sup>50</sup> selalu berujung 6; 4 + 6 = 10 &rarr; digit satuan 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk pangkat bilangan bulat positif k &ge; 1; kasus k = 0 (a<sup>0</sup> = 1) diperlakukan terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan siklus sisa Subbab 11.A ke kasus khusus modulo 10 yang sangat sering muncul di olimpiade. Sumber: Crawford, M. (2011), <i>Introduction to Number Theory</i>, Art of Problem Solving.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua digit satuan memiliki siklus panjang 4 tanpa mengecek kasus periode 1 atau 2, atau salah menangani k = 0.</p>
  </details>

  <details>
  <summary><h3>C. Pola sisa pada barisan rekursif</h3></summary>
  <p><strong>Catatan:</strong> Menemukan periodisitas sisa pembagian (seperti periode Pisano) pada barisan Fibonacci dan barisan rekursif linear sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melacak barisan sisa u<sub>n</sub> mod m pada barisan penjumlahan dua suku sebelumnya hingga siklus berulang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Reduksi modulo di setiap langkah rekursif: u<sub>n+1</sub> mod m = (u<sub>n</sub> + u<sub>n&minus;1</sub>) mod m</li>
    <li>Syarat siklus berulang: kemunculan pasangan sisa (r<sub>k</sub>, r<sub>k+1</sub>) yang sama dengan pasangan awal</li>
    <li>Pola paritas (modulo 2) pada barisan Fibonacci: Ganjil, Ganjil, Genap (periode 3)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada barisan rekursif orde-2 berkoefisien bulat modulo m, karena pasangan sisa (r<sub>k</sub>, r<sub>k+1</sub>) maksimal berjumlah m<sup>2</sup> kemungkinan, barisan sisa pasti berulang secara periodik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung sisa dua suku awal modulo m. 2. Hitung sisa suku berikutnya dengan menjumlahkan dua sisa sebelumnya lalu ambil mod m. 3. Hentikan tepat saat pasangan sisa awal muncul kembali berturutan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Barisan Fibonacci 1, 1, 2, 3, 5, 8, 13, 21, ... dibagi 3 bersisa: 1, 1, 2, 0, 2, 2, 1, 0, 1, 1, ... Pasangan (1, 1) muncul lagi di suku ke-9 &amp; ke-10, sehingga panjang siklusnya T = 8. Maka F<sub>25</sub> mod 3 sama dengan suku ke-(25 mod 8 = 1), yaitu 1. Latihan: Tentukan apakah suku ke-100 barisan Fibonacci (F<sub>1</sub>=1, F<sub>2</sub>=1) ganjil atau genap. Kunci: Siklus mod 2 adalah (1, 1, 0) berperiode 3; 100 mod 3 = 1 &rarr; sisa 1 (ganjil).</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada barisan rekursif linear orde-2 dengan modulo m kecil (m &le; 10).</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan barisan rekursif dengan aritmatika sisa Subbab 11.A dan periode Bab 9. Sumber: Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <i>Concrete Mathematics</i> (ed. ke-2), Addison-Wesley.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghentikan daftar sisa segera setelah satu angka tunggal (bukan pasangan dua suku berurutan) muncul kembali.</p>
  </details>

  <details>
  <summary><h3>D. Sisa pembagian jumlah berantai dan hasil kali berantai</h3></summary>
  <p><strong>Catatan:</strong> Menghitung sisa pembagian deret panjang atau hasil kali faktorial/perpangkatan tanpa menghitung bilangan raksasanya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai sifat kongruensi penjumlahan dan perkalian untuk mereduksi tiap suku sebelum dijumlahkan atau dikalikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat aditif: (&Sigma; u<sub>i</sub>) mod m = (&Sigma; (u<sub>i</sub> mod m)) mod m</li>
    <li>Sifat multiplikatif: (&Pi; u<sub>i</sub>) mod m = (&Pi; (u<sub>i</sub> mod m)) mod m</li>
    <li>Pemanfaatan pola jumlah sisa per satu siklus penuh</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika barisan sisa modulo m berulang dengan panjang periode T dan jumlah sisa satu siklus penuh adalah J, maka jumlah N suku pertamanya ekuivalen modulo m dengan &lfloor;N/T&rfloor;&middot;J ditambah sisa (N mod T) suku awal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Reduksi setiap suku terhadap m atau cari siklus sisanya. 2. Hitung jumlah sisa dalam 1 siklus penuh (sering habis dibagi m). 3. Kalikan banyak siklus penuh lalu tambah sisa suku ekornya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hitung sisa pembagian jumlah 100 bilangan asli pertama (1 + 2 + ... + 100) jika dibagi 7. satu siklus 7 suku berjumlah 1+2+3+4+5+6+0 = 21 &equiv; 0 (mod 7). Karena 100 = 7&times;14 + 2, tersisa 1 + 2 = 3 (mod 7). Latihan: Tentukan digit satuan dari 1! + 2! + 3! + ... + 50!. Kunci: Mulai 5! = 120, semua n! (n &ge; 5) berdigit satuan 0; jadi cukup hitung 1! + 2! + 3! + 4! = 1 + 2 + 6 + 24 = 33 &rarr; digit satuan 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada penjumlahan dan perkalian berhingga dengan modulus bilangan bulat positif.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan pola sisa Subbab 11.A dan 11.B pada operasi deret. Sumber: Crawford, M. (2011), <i>Introduction to Number Theory</i>, Art of Problem Solving.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan ratusan angka terlebih dahulu hingga meluap sebelum mengambil sisa pembagiannya.</p>
  </details>

  <details>
  <summary><h3>E. Aplikasi siklus modulo pada kalender, jam, dan kode berulang</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan masalah penentuan hari setelah perpangkatan hari, putaran jarum jam, dan sistem digit cek sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan masalah waktu dan kode siklik sebagai operasi sisa pembagian dan siklus pangkat modulo m.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kalender mingguan sebagai aritmatika modulo 7</li>
    <li>Putaran jam 12-an dan 24-an sebagai modulo 12 dan modulo 24</li>
    <li>Aplikasi pangkat modulo 7 untuk menentukan hari 2<sup>k</sup> hari lagi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam sistem siklus m keadaan, perpindahan sejauh K langkah (termasuk K berbentuk pangkat a<sup>b</sup>) ditentukan oleh nilai K mod m.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan modulus sistem m (7 untuk hari, 12 atau 24 untuk jam). 2. Hitung K mod m memakai pola pangkat atau deret. 3. Geser posisi awal sebanyak sisa tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika hari ini Rabu, hari apakah 2<sup>100</sup> hari lagi? Siklus 2<sup>k</sup> mod 7 adalah 2, 4, 1, 2, 4, 1, ... (periode 3). Karena 100 = 3&times;33 + 1, maka 2<sup>100</sup> &equiv; 2<sup>1</sup> = 2 (mod 7). Dua hari setelah Rabu adalah Jumat. Latihan: Sekarang pukul 09.00. Pukul berapakah 1.000 jam lagi pada jam dinding 12-jam? Kunci: 1000 = 12&times;83 + 4; 9 + 4 = 13 &equiv; 1, yakni pukul 01.00.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada kalender Gregorian tetap tanpa melibatkan pergantian aturan tahun kabisat lintas abad kecuali disebutkan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 dengan mengembalikan teori sisa pembagian ke konteks praktis setelah memperdalam Subbab 1.E. Sumber: Kirk, D. (2023), <i>Contemporary Mathematics</i>, Bag. 3.10 Arithmetic Sequences, OpenStax (https://openstax.org/books/contemporary-mathematics/pages/3-10-arithmetic-sequences).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap periode 2<sup>k</sup> mod 7 sama panjangnya dengan periode mod 10 (4), padahal periode 2<sup>k</sup> mod 7 adalah 3.</p>
  </details>

  <details>
  <summary><h3>F. Pola sisa pembagian pada perpangkatan dengan basis besar</h3></summary>
  <p><strong>Catatan:</strong> Mereduksi bilangan pokok ribuan atau jutaan ke sisa terkecilnya modulo m sebelum melacak siklus perpangkatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung a<sup>k</sup> mod m untuk basis a besar dan pembagi m sembarang dengan reduksi dua tahap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Teorema reduksi basis: a<sup>k</sup> &equiv; (a mod m)<sup>k</sup> (mod m)</li>
    <li>Pelacakan siklus sisa dari basis tereduksi r<sub>0</sub> = a mod m</li>
    <li>Penanganan kasus r<sub>0</sub> = 0 atau r<sub>0</sub> = 1 yang langsung selesai</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap bilangan bulat a, pembagi positif m, dan pangkat k &ge; 1, berlaku a<sup>k</sup> mod m = (a mod m)<sup>k</sup> mod m.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bagi basis a dengan m dan ambil sisanya r<sub>0</sub> = a mod m. 2. Jika r<sub>0</sub> = 0 atau 1, hasilnya langsung 0 atau 1. 3. Jika r<sub>0</sub> &ge; 2, daftar siklus r<sub>0</sub><sup>1</sup>, r<sub>0</sub><sup>2</sup>, ... mod m hingga berulang, lalu pakai k mod T.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tentukan sisa 2027<sup>50</sup> jika dibagi 6. Langkah 1: 2027 = 6 &times; 337 + 5, jadi r<sub>0</sub> = 5 (atau &minus;1 mod 6). Langkah 2: Siklus 5<sup>k</sup> mod 6 adalah 5, 1, 5, 1, ... (periode T = 2). Langkah 3: 50 mod 2 = 0, sehingga sisa pembagiannya adalah elemen ke-2 siklus, yaitu 1. Latihan: Tentukan sisa 123<sup>45</sup> jika dibagi 7. Kunci: 123 = 7 &times; 17 + 4 &rarr; r<sub>0</sub> = 4. Siklus 4<sup>k</sup> mod 7 adalah 4, 2, 1 (T = 3). Karena 45 mod 3 = 0, sisanya adalah 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada modulus m kecil di mana siklus dapat ditemukan langsung dalam &le; m langkah.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas Subbab 11.B dari khusus modulo 10 ke sembarang modulus m. Sumber: Crawford, M. (2011), <i>Introduction to Number Theory</i>, Art of Problem Solving.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mengurutkan digit satuan basis untuk modulus selain 10 (misal memakai digit satuan 3 pada mod 7, padahal 13 mod 7 = 6 bukan 3).</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Pola pada bilangan kuadrat</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengupas barisan bilangan kuadrat sempurna dari sisi geometris maupun aljabar: penjumlahan bilangan ganjil, selisih kuadrat berurutan, sifat sisa pembagian dan digit satuan, bilangan persegi panjang (pronic), serta identifikasi bilangan kuadrat.</p>

  <details>
  <summary><h3>A. Barisan bilangan kuadrat dan jumlah bilangan ganjil berurutan</h3></summary>
  <p><strong>Catatan:</strong> Memahami keterkaitan geometris antara persegi n&times;n dan penjumlahan n bilangan ganjil pertama melalui pola L (gnomon).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan secara visual dan aljabar bahwa jumlah n bilangan ganjil positif pertama sama dengan n<sup>2</sup>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi bilangan kuadrat sempurna K<sub>n</sub> = n<sup>2</sup></li>
    <li>Penambahan lapisan gnomon berbentuk L berukuran (2n &minus; 1) satuan</li>
    <li>Identitas 1 + 3 + 5 + ... + (2n &minus; 1) = n<sup>2</sup></li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap bilangan asli n &ge; 1, jumlah n bilangan ganjil positif pertama memenuhi &Sigma;<sub>k=1</sub><sup>n</sup> (2k &minus; 1) = n<sup>2</sup>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung jumlah bilangan ganjil yang dijumlahkan (atau cari indeks n dari suku terakhir 2n &minus; 1). 2. Kuadratkan n. 3. Untuk jumlah ganjil rentang tengah, gunakan selisih dua kuadrat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hitung 1 + 3 + 5 + ... + 39. Suku terakhir 2n &minus; 1 = 39 &rarr; 2n = 40 &rarr; n = 20, sehingga jumlahnya = 20<sup>2</sup> = 400. Latihan: Hitung jumlah bilangan ganjil dari 21 hingga 49 (21 + 23 + ... + 49). Kunci: Jumlah 1..49 (n=25) dikurangi jumlah 1..19 (n=10) = 25<sup>2</sup> &minus; 10<sup>2</sup> = 625 &minus; 100 = 525.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada barisan bilangan bulat positif; kuadrat bilangan negatif atau pecahan tidak menjadi fokus.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan deret aritmatika Bab 3 dengan pola figuratif persegi. Sumber: NRICH Millennium Mathematics Project, <i>Graphing Number Patterns</i>, University of Cambridge (https://nrich.maths.org/problems/graphing-number-patterns).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan angka terakhir (misal 39) sebagai nilai n lalu mengkuadratkannya (39<sup>2</sup>) alih-alih mencari banyak sukunya (20).</p>
  </details>

  <details>
  <summary><h3>B. Selisih dua bilangan kuadrat berurutan</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan identitas (n + 1)<sup>2</sup> &minus; n<sup>2</sup> = 2n + 1 untuk menghitung loncatan antarkuadrat secara cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung selisih dua bilangan kuadrat berurutan dan memperluasnya ke selisih kuadrat tak berurutan a<sup>2</sup> &minus; b<sup>2</sup> = (a &minus; b)(a + b).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas selisih kuadrat berurutan: (n + 1)<sup>2</sup> &minus; n<sup>2</sup> = 2n + 1 = n + (n + 1)</li>
    <li>Selisih tingkat kedua barisan kuadrat bernilai konstan 2</li>
    <li>Faktorisasi umum a<sup>2</sup> &minus; b<sup>2</sup> = (a &minus; b)(a + b)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selisih dua bilangan kuadrat berurutan n<sup>2</sup> dan (n + 1)<sup>2</sup> selalu merupakan bilangan ganjil 2n + 1, yaitu jumlah kedua basisnya n + (n + 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk menghitung (n + 1)<sup>2</sup> dari n<sup>2</sup> yang sudah dikenal, tambahkan n + (n + 1). 2. Untuk selisih a<sup>2</sup> &minus; b<sup>2</sup>, kalikan selisih (a &minus; b) dengan jumlah (a + b).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Karena 30<sup>2</sup> = 900, maka 31<sup>2</sup> = 900 + 30 + 31 = 961, dan 29<sup>2</sup> = 900 &minus; (29 + 30) = 841. Juga 53<sup>2</sup> &minus; 47<sup>2</sup> = (53 &minus; 47)(53 + 47) = 6 &times; 100 = 600. Latihan: Jika 45<sup>2</sup> = 2.025, hitung 46<sup>2</sup> dan 46<sup>2</sup> &minus; 44<sup>2</sup>. Kunci: 46<sup>2</sup> = 2.025 + 45 + 46 = 2.116; 46<sup>2</sup> &minus; 44<sup>2</sup> = 2 &times; 90 = 180.</p>
  <h4>Batas Cakupan</h4>
  <p>Menghindari pengubahan bentuk menjadi persamaan kuadrat kompleks; fokus pada sifat aritmatika selisihnya.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Subbab 12.A dan memberi contoh nyata barisan bertingkat dua dari Bab 5. Sumber: Weisstein, E. W., <i>Polygonal Number</i>, Wolfram MathWorld (https://mathworld.wolfram.com/PolygonalNumber.html).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung (n + 1)<sup>2</sup> sebagai n<sup>2</sup> + 1 dan melupakan suku tengah 2n.</p>
  </details>

  <details>
  <summary><h3>C. Digit satuan dan sisa pembagian bilangan kuadrat</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi angka-angka yang mustahil menjadi digit satuan atau sisa pembagian bilangan kuadrat sempurna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyaring bilangan yang bukan kuadrat sempurna seketika melalui uji digit satuan dan uji sisa modulo 4.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Himpunan digit satuan kuadrat sempurna: {0, 1, 4, 5, 6, 9}</li>
    <li>Digit terlarang di posisi satuan kuadrat sempurna: {2, 3, 7, 8}</li>
    <li>Sisa pembagian kuadrat oleh 4 hanya mungkin 0 atau 1 (n<sup>2</sup> &equiv; 0 atau 1 mod 4)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap bilangan bulat n, n<sup>2</sup> mod 10 &isin; {0, 1, 4, 5, 6, 9} dan n<sup>2</sup> mod 4 &isin; {0, 1}. Bilangan yang berakhir dengan 2, 3, 7, 8 atau bersisa 2, 3 jika dibagi 4 dipastikan bukan kuadrat sempurna.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek digit terakhir: jika 2, 3, 7, atau 8, langsung simpulkan bukan kuadrat. 2. Cek sisa dibagi 4 (cukup cek 2 digit terakhir): jika bersisa 2 atau 3, langsung gugur. 3. Jika lolos kedua uji, lakukan estimasi akar pada Subbab 12.E.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Apakah 7.438 dan 12.346 kuadrat sempurna? 7.438 berakhiran 8 &rarr; bukan kuadrat. 12.346 berakhiran 6, namun 46 = 4&times;11 + 2 (bersisa 2 mod 4) &rarr; bukan kuadrat! Latihan: Dari bilangan 1.225, 2.022, 3.134, 4.900, mana yang langsung gugur oleh uji digit satuan atau mod 4? Kunci: 2.022 (berakhiran 2) dan 3.134 (34 mod 4 = 2) pasti bukan kuadrat; 1.225 = 35<sup>2</sup> dan 4.900 = 70<sup>2</sup>.</p>
  <h4>Batas Cakupan</h4>
  <p>Uji digit satuan dan mod 4 adalah syarat perlu, bukan syarat cukup (bilangan lolos uji tetap harus dicek akarnya).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan aritmatika sisa Bab 11 dengan sifat khas bilangan kuadrat. Sumber: Crawford, M. (2011), <i>Introduction to Number Theory</i>, Art of Problem Solving.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bilangan yang berakhiran {0, 1, 4, 5, 6, 9} otomatis merupakan kuadrat sempurna (misal 26 bukan kuadrat meski berakhiran 6).</p>
  </details>

  <details>
  <summary><h3>D. Pola bilangan persegi panjang (pronic) dan hubungannya dengan kuadrat</h3></summary>
  <p><strong>Catatan:</strong> Mempelajari barisan bilangan pronic n(n + 1) dan bagaimana bentuknya mengapit serta terhubung dengan bilangan kuadrat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali barisan bilangan pronic 2, 6, 12, 20, 30, ... dan memanfaatkannya untuk menghitung jumlah bilangan genap serta menguji kuadrat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi bilangan pronic P<sub>n</sub> = n(n + 1) = n<sup>2</sup> + n</li>
    <li>Jumlah n bilangan genap positif pertama: 2 + 4 + ... + 2n = n(n + 1)</li>
    <li>Sifat perkalian 4 bilangan asli berurutan ditambah 1 selalu kuadrat: n(n+1)(n+2)(n+3) + 1 = (n<sup>2</sup> + 3n + 1)<sup>2</sup></li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan pronic ke-n didefinisikan sebagai P<sub>n</sub> = n(n + 1), yang memenuhi n<sup>2</sup> &lt; n(n + 1) &lt; (n + 1)<sup>2</sup> dan P<sub>n</sub> = 2 &middot; T<sub>n</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Faktorkan bilangan menjadi dua bilangan berurutan n dan n + 1. 2. Untuk jumlah genap 2 + 4 + ... + 2k, hitung k(k + 1). 3. Hubungkan dengan n<sup>2</sup> melalui P<sub>n</sub> = n<sup>2</sup> + n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hitung 2 + 4 + 6 + ... + 60. Ada k = 30 suku, sehingga jumlahnya = 30 &times; 31 = 930. Juga amati 1&times;2&times;3&times;4 + 1 = 25 = 5<sup>2</sup>. Latihan: Tentukan hasil 2 + 4 + 6 + ... + 100 dan nyatakan 2.550 sebagai perkalian dua bilangan asli berurutan. Kunci: k = 50 &rarr; 50 &times; 51 = 2.550.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada bilangan bulat non-negatif n.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani bilangan kuadrat (Bab 12) dengan bilangan segitiga T<sub>n</sub> = P<sub>n</sub>/2 (Bab 13). Sumber: OEIS Foundation, <i>Sequence A000217: Triangular numbers</i>, The On-Line Encyclopedia of Integer Sequences (https://oeis.org/A000217).</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar antara rumus jumlah ganjil n<sup>2</sup> dan jumlah genap n(n + 1).</p>
  </details>

  <details>
  <summary><h3>E. Identifikasi bilangan kuadrat dan estimasi akar dari pola selisih</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan pengurangan beruntun oleh bilangan ganjil serta pengapit kuadrat terdekat untuk menguji dan mencari akar kuadrat bulat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan apakah suatu bilangan merupakan kuadrat sempurna dan menemukan akarnya tanpa kalkulator.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengurangan berulang oleh 1, 3, 5, 7, ... hingga nol (menghitung banyak langkah)</li>
    <li>Pengapit puluhan kuadrat (10<sup>2</sup>, 20<sup>2</sup>, ..., 90<sup>2</sup>) dan uji digit satuan</li>
    <li>Identitas kuadrat bilangan berakhiran 5: (10a + 5)<sup>2</sup> = 100a(a + 1) + 25</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan bulat M adalah kuadrat sempurna jika dan hanya jika pengurangan M berturut-turut dengan 1, 3, 5, ..., (2n &minus; 1) tepat mencapai 0 pada langkah ke-n, atau jika dapat diapit tepat pada satu kandidat dari puluhan dan digit satuannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Loloskan dulu uji digit satuan &amp; mod 4 (Subbab 12.C). 2. Apit M di antara dua kelipatan sepuluh kuadrat (misal 40<sup>2</sup> &lt; M &lt; 50<sup>2</sup>). 3. Uji satu atau dua kandidat sesuai digit satuan M (misal ujung 6 hanya mungkin akhir 4 atau 6).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tentukan &radic;2.916. Karena 50<sup>2</sup> = 2.500 &lt; 2.916 &lt; 3.600 = 60<sup>2</sup>, dan ujungnya 6, kandidatnya hanya 54 atau 56. Karena 55<sup>2</sup> = 3025 (30=5&times;6, ujung 25) dan 2.916 &lt; 3.025, maka kandidatnya 54; cek 54<sup>2</sup> = 2.916 (cocok!). Latihan: Tentukan &radic;4.225 dan &radic;5.329. Kunci: 4.225 = 65<sup>2</sup> (6&times;7=42); 5.329 berada di antara 70<sup>2</sup>=4.900 dan 80<sup>2</sup>=6.400, ujung 9 lebih dekat ke 70 &rarr; 73<sup>2</sup> = 5.329.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada bilangan kuadrat sempurna hingga 5 digit dalam konteks aritmatika manual.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 dengan mengintegrasikan seluruh sifat kuadrat sebelum berlanjut ke segitiga bilangan di Bab 13. Sumber: Susanto, D., dkk. (2021), <i>Matematika untuk SMA/SMK/MAK Kelas XI</i>, Pusat Kurikulum dan Perbukuan Kemendikbudristek.</p>
  <h4>Kesalahan umum</h4>
  <p>Tidak memverifikasi hasil kandidat dengan perkalian balik sehingga bilangan non-kuadrat yang kebetulan lolos uji akhir disangka kuadrat.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Pola pada segitiga bilangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas barisan bilangan segitiga T_n, kaitannya dengan bilangan kuadrat, susunan segitiga berisi bilangan asli berurutan, Segitiga Pascal beserta jumlah barisnya, hingga pola diagonal kombinasi.</p>

  <details>
  <summary><h3>A. Bilangan segitiga dan representasi titik berjenjang</h3></summary>
  <p><strong>Catatan:</strong> Memahami pembentukan barisan bilangan segitiga 1, 3, 6, 10, 15, ... sebagai jumlah n bilangan asli pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung bilangan segitiga ke-n memakai rumus T<sub>n</sub> = n(n + 1)/2 dan membalik rumus untuk mencari indeks n.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi T<sub>n</sub> = 1 + 2 + ... + n = n(n + 1)/2</li>
    <li>Representasi geometris segitiga sama kaki bertingkat</li>
    <li>Uji keanggotaan bilangan segitiga lewat 8T + 1 merupakan kuadrat ganjil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan segitiga ke-n adalah T<sub>n</sub> = n(n + 1)/2 untuk n &ge; 1. Suatu bilangan bulat positif M adalah bilangan segitiga jika dan hanya jika 8M + 1 merupakan kuadrat bilangan bulat ganjil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk mencari T<sub>n</sub>, kalikan n dengan (n + 1) lalu bagi 2. 2. Untuk menguji apakah M bilangan segitiga, hitung 8M + 1 dan periksa apakah akarnya bilangan ganjil 2n + 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hitung T<sub>16</sub> = 16 &times; 17 / 2 = 8 &times; 17 = 136. Uji apakah 55 bilangan segitiga: 8(55) + 1 = 441 = 21<sup>2</sup>, sehingga 2n + 1 = 21 &rarr; n = 10 (ya, T<sub>10</sub> = 55). Latihan: Hitung T<sub>25</sub> dan uji apakah 91 merupakan bilangan segitiga. Kunci: T<sub>25</sub> = 25 &times; 26 / 2 = 325; 8(91) + 1 = 729 = 27<sup>2</sup> &rarr; n = 13 (ya, T<sub>13</sub> = 91).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada bilangan segitiga berindeks n &ge; 1 (OEIS A000217 juga mendefinisikan T<sub>0</sub> = 0).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan deret aritmatika Bab 3 dan bilangan pronic Subbab 12.D. Sumber: OEIS Foundation, <i>Sequence A000217: Triangular numbers</i>, The On-Line Encyclopedia of Integer Sequences (https://oeis.org/A000217).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membagi 2 pada rumus T<sub>n</sub> = n(n + 1)/2 sehingga menghasilkan bilangan pronic.</p>
  </details>

  <details>
  <summary><h3>B. Hubungan bilangan segitiga dengan bilangan kuadrat</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan dan menggunakan identitas penjumlahan dua bilangan segitiga berurutan yang selalu membentuk bilangan kuadrat sempurna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan secara visual dan aljabar bahwa T<sub>n</sub> + T<sub>n&minus;1</sub> = n<sup>2</sup> serta T<sub>n+1</sub> &minus; T<sub>n</sub> = n + 1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas penjumlahan dua segitiga berurutan: T<sub>n&minus;1</sub> + T<sub>n</sub> = n<sup>2</sup></li>
    <li>Identitas selisih kuadrat dua segitiga: T<sub>n</sub><sup>2</sup> &minus; T<sub>n&minus;1</sub><sup>2</sup> = n<sup>3</sup></li>
    <li>Identitas 8T<sub>n</sub> + 1 = (2n + 1)<sup>2</sup></li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap n &ge; 2 berlaku T<sub>n&minus;1</sub> + T<sub>n</sub> = (n &minus; 1)n/2 + n(n + 1)/2 = n<sup>2</sup>, dan kuadratnya memenuhi T<sub>n</sub><sup>2</sup> &minus; T<sub>n&minus;1</sub><sup>2</sup> = n<sup>3</sup>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pecah persegi n&times;n secara diagonal menjadi dua segitiga berukuran n dan n &minus; 1. 2. Gunakan identitas T<sub>n&minus;1</sub> + T<sub>n</sub> = n<sup>2</sup> untuk menyederhanakan penjumlahan pasangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: T<sub>6</sub> + T<sub>7</sub> = 21 + 28 = 49 = 7<sup>2</sup>. Selain itu, T<sub>4</sub><sup>2</sup> &minus; T<sub>3</sub><sup>2</sup> = 10<sup>2</sup> &minus; 6<sup>2</sup> = 100 &minus; 36 = 64 = 4<sup>3</sup>. Latihan: Jika T<sub>19</sub> = 190 dan T<sub>20</sub> = 210, buktikan jumlah dan selisih kuadrat keduanya. Kunci: 190 + 210 = 400 = 20<sup>2</sup>; 210<sup>2</sup> &minus; 190<sup>2</sup> = 20 &times; 400 = 8.000 = 20<sup>3</sup>.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas relasi bilangan segitiga dan kuadrat; bilangan poligonal bersegi lima ke atas cukup dirujuk secara ringkas.</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam hubungan antara Bab 12 (Kuadrat) dan Subbab 13.A. Sumber: Weisstein, E. W., <i>Polygonal Number</i>, Wolfram MathWorld (https://mathworld.wolfram.com/PolygonalNumber.html).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan T<sub>n</sub> + T<sub>n+1</sub> lalu menyamakannya dengan n<sup>2</sup>, padahal hasilnya adalah (n + 1)<sup>2</sup>.</p>
  </details>

  <details>
  <summary><h3>C. Segitiga bilangan berisi bilangan asli berurutan</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis susunan piramida angka di mana baris ke-1 berisi (1), baris ke-2 berisi (2, 3), baris ke-3 berisi (4, 5, 6), dan seterusnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan elemen pertama, elemen terakhir, letak bilangan k, dan jumlah seluruh bilangan pada baris ke-r.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bilangan terakhir baris ke-r adalah T<sub>r</sub> = r(r + 1)/2</li>
    <li>Bilangan pertama baris ke-r adalah T<sub>r&minus;1</sub> + 1 = r(r &minus; 1)/2 + 1</li>
    <li>Jumlah seluruh bilangan di baris ke-r adalah r(r<sup>2</sup> + 1)/2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada segitiga bilangan asli berurutan dengan r bilangan di baris ke-r, suku terakhir baris ke-r adalah T<sub>r</sub>, suku pertamanya T<sub>r&minus;1</sub> + 1, dan jumlah semua bilangan pada baris ke-r adalah r &middot; (T<sub>r&minus;1</sub> + 1 + T<sub>r</sub>)/2 = r(r<sup>2</sup> + 1)/2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung ujung kanan baris sebelumnya T<sub>r&minus;1</sub>. 2. Tambah 1 untuk mendapat ujung kiri baris ke-r. 3. Hitung jumlah baris memakai rata-rata ujung kiri-kanan dikali r.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada baris ke-6, baris ke-5 berakhir di T<sub>5</sub> = 15, jadi baris ke-6 berisi 16, 17, 18, 19, 20, 21 (berakhir di T<sub>6</sub> = 21). Jumlahnya = 6(16 + 21)/2 = 3 &times; 37 = 111 (cek rumus: 6(36+1)/2 = 111). Latihan: Tentukan bilangan pertama, bilangan terakhir, dan jumlah seluruh bilangan pada baris ke-10. Kunci: Ujung kiri = T<sub>9</sub> + 1 = 46; ujung kanan = T<sub>10</sub> = 55; jumlah = 10(46 + 55)/2 = 505.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada segitiga bilangan asli berurutan standar; segitiga berisi bilangan ganjil saja (yang berjumlah r<sup>3</sup>) dapat diberikan sebagai variasi latihan.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Subbab 13.A dan jumlah deret aritmatika Bab 3 ke struktur baris segitiga. Sumber: NRICH Millennium Mathematics Project, <i>Graphing Number Patterns</i>, University of Cambridge (https://nrich.maths.org/problems/graphing-number-patterns).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap baris ke-r dimulai dari T<sub>r</sub> alih-alih T<sub>r&minus;1</sub> + 1.</p>
  </details>

  <details>
  <summary><h3>D. Segitiga Pascal: baris, simetri, dan jumlah setiap baris</h3></summary>
  <p><strong>Catatan:</strong> Mempelajari pembentukan Segitiga Pascal dari penjumlahan dua bilangan di atasnya serta sifat simetri dan jumlah barisnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun baris Segitiga Pascal hingga baris ke-8, memanfaatkan sifat simetri, dan menghitung jumlah tiap baris sebagai 2<sup>n</sup>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan penjumlahan Pascal: C(n, k) = C(n&minus;1, k&minus;1) + C(n&minus;1, k)</li>
    <li>Konvensi indeks baris ke-0 = [1], baris ke-1 = [1, 1], ..., baris ke-n memiliki (n + 1) elemen</li>
    <li>Jumlah elemen baris ke-n adalah 2<sup>n</sup></li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada Segitiga Pascal dengan baris ke-0 bernilai [1], setiap elemen dalam baris ke-n adalah jumlah dua elemen tepat di atasnya, simetris C(n, k) = C(n, n &minus; k), dan jumlah seluruh elemen baris ke-n adalah 2<sup>n</sup>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan konvensi apakah baris puncak disebut baris ke-0 atau ke-1 (konsisten pada 0-based untuk C(n, k)). 2. Letakkan 1 di kedua tepi. 3. Jumlahkan pasangan bersebelahan di atasnya. 4. Cek jumlah baris = 2<sup>n</sup>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Baris ke-4 adalah [1, 4, 6, 4, 1], jumlahnya 1 + 4 + 6 + 4 + 1 = 16 = 2<sup>4</sup>. Baris ke-5 adalah [1, 5, 10, 10, 5, 1], jumlahnya 32 = 2<sup>5</sup>. Latihan: Tuliskan baris ke-6 Segitiga Pascal dan hitung jumlah seluruh elemen dari baris ke-0 sampai baris ke-6. Kunci: Baris ke-6 = [1, 6, 15, 20, 15, 6, 1] (jumlah 64); jumlah total baris 0..6 = 1 + 2 + 4 + 8 + 16 + 32 + 64 = 127 = 2<sup>7</sup> &minus; 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada pola aritmatika dan barisan; aplikasi teorema binomial dan kombinatorika lanjut dibahas di cabang Matematika Diskrit.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Segitiga Pascal dengan barisan geometri 2<sup>n</sup> (Bab 4) dan persiapan diagonal di Subbab 13.E. Sumber: Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <i>Concrete Mathematics</i> (ed. ke-2), Addison-Wesley.</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar antara penomoran baris ke-0 (puncak [1]) dan baris ke-1 sehingga jumlah baris meleset satu pangkat 2.</p>
  </details>

  <details>
  <summary><h3>E. Pola diagonal pada Segitiga Pascal</h3></summary>
  <p><strong>Catatan:</strong> Menemukan barisan bilangan asli, bilangan segitiga, dan bilangan tetrahedral di dalam diagonal-diagonal Segitiga Pascal beserta identitas tongkat hoki.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca barisan figuratif pada diagonal Segitiga Pascal dan menggunakan identitas tongkat hoki untuk menjumlahkan diagonal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Diagonal ke-0: 1, 1, 1, ...; Diagonal ke-1: 1, 2, 3, 4, ...; Diagonal ke-2: 1, 3, 6, 10, ... (T<sub>n</sub>)</li>
    <li>Diagonal ke-3: 1, 4, 10, 20, ... (bilangan tetrahedral)</li>
    <li>Identitas tongkat hoki (hockey-stick): &Sigma;<sub>i=r..n</sub> C(i, r) = C(n+1, r+1)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Elemen sepanjang diagonal ke-r Segitiga Pascal memuat koefisien C(i, r), dan jumlah elemen diagonal dari puncak hingga baris ke-n sama dengan elemen tepat di bawah kanan ujungnya: &Sigma;<sub>i=r</sub><sup>n</sup> C(i, r) = C(n + 1, r + 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi diagonal ke-2 sebagai barisan segitiga T<sub>k</sub>. 2. Untuk menjumlahkan sejumlah elemen diagonal berturut-turut mulai dari tepi 1, belokkan satu langkah ke bawah-kanan untuk membaca hasilnya langsung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jumlah 5 bilangan segitiga pertama 1 + 3 + 6 + 10 + 15 pada diagonal ke-2 (dari baris 2 sampai baris 6) dapat dibaca tepat di bawah kanan angka 15 pada baris ke-7 kolom ke-3, yaitu 35! Latihan: Gunakan pola diagonal Segitiga Pascal untuk menentukan 1 + 4 + 10 + 20. Kunci: Keempat angka ada di diagonal ke-3 dari baris 3 sampai baris 6; hasilnya ada di baris 7 kolom 4, yaitu C(7, 4) = 35.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada diagonal berawal dari angka 1 di tepi segitiga.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 dengan menyatukan bilangan segitiga (13.A), piramida (7.D), dan Segitiga Pascal (13.D). Sumber: Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <i>Concrete Mathematics</i> (ed. ke-2), Addison-Wesley.</p>
  <h4>Kesalahan umum</h4>
  <p>Memulai penjumlahan tongkat hoki dari tengah diagonal (bukan dari tepi 1) sehingga hasil bacaan bergeser.</p>
  </details>

  <details>
  <summary><h3>F. Hubungan bilangan segitiga dengan bilangan poligonal lain</h3></summary>
  <p><strong>Catatan:</strong> Menjelajahi keterkaitan aljabar antara bilangan segitiga T<sub>n</sub> dengan bilangan segilima (pentagonal) dan segienam (heksagonal).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan bilangan segilima dan segienam ke-n sebagai kombinasi bilangan segitiga T<sub>n</sub>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bilangan segilima P<sub>n</sub> = n(3n &minus; 1)/2 = T<sub>n</sub> + 2T<sub>n&minus;1</sub></li>
    <li>Bilangan segienam H<sub>n</sub> = n(2n &minus; 1) = T<sub>2n&minus;1</sub></li>
    <li>Fakta bahwa setiap bilangan segienam sekaligus merupakan bilangan segitiga berindeks ganjil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan poligonal bersisi s ke-n memenuhi rumus P(s, n) = n + (s &minus; 2)T<sub>n&minus;1</sub>. Khususnya, bilangan segilima P<sub>n</sub> = T<sub>n</sub> + 2T<sub>n&minus;1</sub> dan bilangan segienam H<sub>n</sub> = T<sub>2n&minus;1</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan rumus dekomposisi P(s, n) = n + (s &minus; 2)T<sub>n&minus;1</sub> dengan T<sub>n&minus;1</sub> = (n&minus;1)n/2. 2. Untuk H<sub>n</sub>, langsung ambil T<sub>2n&minus;1</sub>. 3. Uji pada n = 1, 2, 3, 4.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bilangan segilima ke-4: P<sub>4</sub> = 4 + 3&middot;T<sub>3</sub> = 4 + 3(6) = 22 (barisannya: 1, 5, 12, 22). Bilangan segienam ke-4: H<sub>4</sub> = T<sub>7</sub> = 7 &times; 8 / 2 = 28 (barisannya: 1, 6, 15, 28). Latihan: Tentukan bilangan segilima ke-6 dan bilangan segienam ke-6. Kunci: P<sub>6</sub> = 6(17)/2 = 51; H<sub>6</sub> = T<sub>11</sub> = 11 &times; 12 / 2 = 66.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada bilangan poligonal klasik berindeks n &ge; 1; teori Fermat tentang penjumlahan bilangan poligonal hanya disebut sebagai wawasan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup perluasan bilangan figuratif Bab 13 dengan menghubungkan segitiga (13.A) dan persegi (Bab 12). Sumber: Weisstein, E. W., <i>Polygonal Number</i>, Wolfram MathWorld (https://mathworld.wolfram.com/PolygonalNumber.html).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan bilangan segienam H<sub>n</sub> = n(2n &minus; 1) dengan bilangan segienam berpusat (1, 7, 19, 37) yang dibahas pada Bab 17.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Taksiran suku besar</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih keterampilan estimasi matematis sebelum menghitung penuh: menaksir suku besar barisan aritmatika, memahami skala raksasa barisan geometri lewat aproksimasi 2^10 ≈ 10^3, menaksir jumlah deret dengan nilai tengah, menentukan batas atas-bawah, dan membandingkan laju pertumbuhan.</p>

  <details>
  <summary><h3>A. Menaksir suku ke-n barisan aritmatika besar dengan pembulatan terkontrol</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kisaran nilai suku berindeks ratusan atau ribuan secara cepat menggunakan pembulatan ke kelipatan puluhan/ratusan terdekat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung taksiran u<sub>n</sub> dengan batas galat yang diketahui sebelum melakukan perhitungan eksak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembulatan indeks n atau beda b ke bilangan ramah hitung</li>
    <li>Pelacakan arah pembulatan (taksiran bawah vs taksiran atas)</li>
    <li>Penghitungan galat maksimum akibat pembulatan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika a' &approx; a, b' &approx; b, dan n' &approx; n, maka taksiran u<sub>n</sub> adalah a' + (n' &minus; 1)b' dengan selisih terhadap nilai eksak terukur dari besar pembulatan tiap parameter.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bulatkan (n &minus; 1) dan b ke angka bulat terdekat yang mudah dikalikan. 2. Kalikan lalu tambahkan a. 3. Perkirakan apakah taksiran sedikit lebih besar atau lebih kecil dari nilai asli.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Taksir u<sub>251</sub> dari barisan dengan a = 14 dan b = 39. Gunakan (n &minus; 1) = 250 dan b &approx; 40: taksiran = 14 + 250 &times; 40 = 10.014. Karena b dibulatkan naik +1 sebanyak 250 kali, nilai eksak adalah 10.014 &minus; 250 = 9.764. Latihan: Taksir u<sub>198</sub> dari barisan 25, 48, 71, 94, ... (b = 23) dengan membulatkan ke puluhan terdekat, lalu bandingkan dengan nilai eksaknya. Kunci: Taksiran (n=200, b=23 atau b=25): misal 25 + 200&times;23 = 4.625; nilai eksak u<sub>198</sub> = 25 + 197&times;23 = 4.556.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada taksiran cepat aritmatika linier; taksiran eksponensial dibahas di Subbab 14.B.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat kepekaan bilangan (number sense) terhadap rumus Bab 2. Sumber: Kirk, D. (2023), <i>Contemporary Mathematics</i>, Bag. 3.10 Arithmetic Sequences, OpenStax (https://openstax.org/books/contemporary-mathematics/pages/3-10-arithmetic-sequences).</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan kedua faktor ke atas secara bersamaan tanpa menyadari bahwa hasil taksiran menjadi terlalu tinggi.</p>
  </details>

  <details>
  <summary><h3>B. Pertumbuhan cepat barisan geometri dan aproksimasi 2^10</h3></summary>
  <p><strong>Catatan:</strong> Menaksir orde besaran suku barisan geometri besar menggunakan pendekatan 2<sup>10</sup> = 1.024 &approx; 10<sup>3</sup>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan jumlah digit atau orde pangkat sepuluh dari suku barisan geometri besar seperti 2<sup>30</sup> atau 2<sup>64</sup>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aproksimasi kunci 2<sup>10</sup> = 1.024 &approx; 10<sup>3</sup></li>
    <li>Penentuan orde 2<sup>10k+r</sup> &approx; 2<sup>r</sup> &times; 10<sup>3k</sup></li>
    <li>Estimasi banyak digit bilangan N &approx; &lfloor;log<sub>10</sub> N&rfloor; + 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena 2<sup>10</sup> = 1.024 &approx; 10<sup>3</sup> (galat sekitar 2,4% per 10 pangkat), maka 2<sup>10k+r</sup> &approx; 2<sup>r</sup> &times; 10<sup>3k</sup>, dan untuk pangkat kecil k &le; 4 taksiran berada sangat dekat dengan orde puluhan-ribuannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pecah eksponen menjadi kelipatan 10 ditambah sisa: n = 10k + r. 2. Ganti 2<sup>10k</sup> dengan 10<sup>3k</sup>. 3. Hitung 2<sup>r</sup> sebagai pengali depan untuk mendapat orde besaran dan perkiraan jumlah digit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada cerita papan catur (suku ke-64 adalah 2<sup>63</sup>): 63 = 10(6) + 3, maka 2<sup>63</sup> &approx; 2<sup>3</sup> &times; 10<sup>18</sup> = 8 &times; 10<sup>18</sup> (sekitar 8 kuintiliun, tepatnya 19 digit; nilai eksak 9,22 &times; 10<sup>18</sup> karena faktor koreksi 1,024<sup>6</sup> &approx; 1,15). Latihan: Taksir orde besaran dan banyak digit dari 2<sup>34</sup>. Kunci: 34 = 30 + 4 &rarr; 2<sup>4</sup> &times; 10<sup>9</sup> = 16 &times; 10<sup>9</sup> = 1,6 &times; 10<sup>10</sup> (11 digit; eksak 17.179.869.184).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada barisan geometri berbasis 2 atau berbasis kecil yang dapat dikonversi ke pangkat 10; logaritma penuh dibahas pada aljabar lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Mengembangkan pemahaman laju eksponensial dari Subbab 4.B dan 4.C. Sumber: Kirk, D. (2023), <i>Contemporary Mathematics</i>, Bag. 3.11 Geometric Sequences, OpenStax (https://openstax.org/books/contemporary-mathematics/pages/3-11-geometric-sequences).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap 2<sup>30</sup> hanya 3 kali lebih besar dari 2<sup>10</sup>, padahal 2<sup>30</sup> adalah (2<sup>10</sup>)<sup>3</sup> &approx; 10<sup>9</sup>.</p>
  </details>

  <details>
  <summary><h3>C. Menaksir jumlah deret besar dengan nilai rata-rata suku tengah</h3></summary>
  <p><strong>Catatan:</strong> Memperkirakan total deret berhingga menggunakan rata-rata suku awal dan akhir atau suku tengah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir jumlah deret aritmatika dan barisan monoton halus melalui pendekatan banyak suku dikali rata-rata suku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip S<sub>n</sub> = n &times; (rata-rata barisan) untuk barisan aritmatika (tepat)</li>
    <li>Pendekatan jumlah deret menanjak lambat menggunakan suku tengah</li>
    <li>Batas bawah n &middot; u<sub>1</sub> dan batas atas n &middot; u<sub>n</sub></li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk barisan aritmatika, S<sub>n</sub> tepat sama dengan n &times; (u<sub>1</sub> + u<sub>n</sub>)/2. Untuk sembarang barisan naik u<sub>1</sub> &le; u<sub>2</sub> &le; ... &le; u<sub>n</sub>, berlaku n &middot; u<sub>1</sub> &le; S<sub>n</sub> &le; n &middot; u<sub>n</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan banyak suku n, suku terkecil u<sub>1</sub>, dan suku terbesar u<sub>n</sub>. 2. Hitung rata-rata ujung (u<sub>1</sub> + u<sub>n</sub>)/2 sebagai taksiran awal. 3. Untuk deret geometri berasio r &ge; 2, ingat bahwa S<sub>n</sub> didominasi oleh 2 &times; u<sub>n</sub> (tepatnya S<sub>n</sub> &lt; 2u<sub>n</sub> untuk r = 2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Taksir cepat jumlah 1 + 2 + 4 + ... + 1.024. Karena r = 2, jumlah seluruh suku sebelumnya (1 + ... + 512) hanya 1.023, hampir sama dengan suku terakhir 1.024; jadi S<sub>11</sub> sedikit di bawah 2 &times; 1.024 = 2.048 (eksak: 2.047). Latihan: Taksir apakah jumlah 50 suku pertama dari barisan aritmatika 12, 15, 18, ..., 159 lebih besar atau lebih kecil dari 4.500. Kunci: Rata-rata = (12 + 159)/2 = 85,5; 50 &times; 85,5 = 4.275 (&lt; 4.500).</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk deret non-aritmatika yang melengkung tajam, rata-rata ujung hanya memberikan batas kasar, bukan nilai eksak.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan rumus jumlah Bab 3 dan 4 dengan intuisi estimasi. Sumber: Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <i>Concrete Mathematics</i> (ed. ke-2), Addison-Wesley.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rata-rata (u<sub>1</sub> + u<sub>n</sub>)/2 sebagai taksiran akurat untuk barisan geometri berasio besar, padahal nilainya jauh meleset ke atas.</p>
  </details>

  <details>
  <summary><h3>D. Menentukan batas bawah dan batas atas suku pada barisan monoton</h3></summary>
  <p><strong>Catatan:</strong> Mengapit nilai suku atau jumlah deret yang sulit dihitung eksak di antara dua barisan pembanding yang lebih sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun batas bawah dan batas atas (bounding) untuk memvalidasi kelayakan hasil hitungan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip pengapitan (sandwich) suku demi suku: a<sub>k</sub> &le; u<sub>k</sub> &le; b<sub>k</sub></li>
    <li>Penjumlahan batas untuk menghasilkan &Sigma;a<sub>k</sub> &le; &Sigma;u<sub>k</sub> &le; &Sigma;b<sub>k</sub></li>
    <li>Penggunaan batas sebagai uji kewajaran jawaban</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika setiap suku memenuhi a<sub>k</sub> &le; u<sub>k</sub> &le; b<sub>k</sub> untuk k = 1, ..., n, maka jumlahnya pasti memenuhi &Sigma;<sub>k=1</sub><sup>n</sup> a<sub>k</sub> &le; &Sigma;<sub>k=1</sub><sup>n</sup> u<sub>k</sub> &le; &Sigma;<sub>k=1</sub><sup>n</sup> b<sub>k</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih barisan pembanding bawah a<sub>k</sub> dan atas b<sub>k</sub> yang mudah dijumlahkan. 2. Pastikan ketaksamaan berlaku di setiap suku. 3. Hitung kedua batas untuk mengurung hasil sejati.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Apit nilai jumlah kebalikan 1/1 + 1/2 + 1/3 + 1/4 + 1/5 + 1/6 + 1/7 + 1/8 dengan mengelompokkan pangkat 2: 1 + (1/2) + (1/4 + 1/4) + (1/8 + 1/8 + 1/8 + 1/8) = 1 + 1/2 + 1/2 + 1/2 = 2,5 sebagai batas bawah, dan mengganti 1/3&rarr;1/2, 1/5..1/7&rarr;1/4 memberi batas atas 1 + 1 + 1 = 3 (nilai eksak &approx; 2,718). Latihan: Apit nilai 1<sup>2</sup> + 2<sup>2</sup> + ... + 10<sup>2</sup> antara 10 &times; 1<sup>2</sup> dan 10 &times; 10<sup>2</sup>, lalu persempit dengan 5 suku kecil + 5 suku besar. Kunci: Batas kasar [10, 1.000]; batas sempit: minimal 5(1)+5(36)=185, maksimal 5(25)+5(100)=625 (eksak 385).</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada penjumlahan berhingga; uji konvergensi deret tak hingga tidak dibahas di buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan gagasan batas taksiran Subbab 14.C ke tingkat ketelitian olimpiade dasar. Sumber: Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <i>Concrete Mathematics</i> (ed. ke-2), Addison-Wesley.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah membalik arah ketaksamaan pada pecahan (mengira 1/3 &lt; 1/4).</p>
  </details>

  <details>
  <summary><h3>E. Membandingkan laju pertumbuhan aritmatika, kuadratik, dan eksponensial</h3></summary>
  <p><strong>Catatan:</strong> Melihat bagaimana barisan kuadratik (n<sup>2</sup>) dan eksponensial (2<sup>n</sup>) akhirnya selalu mengalahkan barisan aritmatika (bn) pada n besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan indeks perpotongan (cross-over) di mana barisan berderajat lebih tinggi melampaui barisan berderajat lebih rendah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hirarki laju pertumbuhan untuk n besar: linier (an+b) &ll; kuadratik (an<sup>2</sup>) &ll; eksponensial (r<sup>n</sup>, r &gt; 1)</li>
    <li>Mencari titik silang melalui tabel nilai dan perbandingan selisih</li>
    <li>Makna praktis pada pilihan strategi atau skema pertumbuhan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap konstanta positif C dan rasio r &gt; 1, selalu terdapat indeks N sehingga untuk semua n &ge; N berlaku C &middot; n &lt; n<sup>2</sup> &lt; r<sup>n</sup>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Susun tabel nilai untuk n = 1, 2, 4, 8, 16, .... 2. Amati perubahan selisih kedua fungsi di titik-titik uji. 3. Cari nilai n tepat saat fungsi yang lebih cepat mulai melampaui.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bandingkan u<sub>n</sub> = 10n dengan v<sub>n</sub> = n<sup>2</sup>. Untuk n &lt; 10, 10n lebih besar (misal n = 5: 50 vs 25); di n = 10 keduanya sama (100 = 100); mulai n = 11, v<sub>11</sub> = 121 &gt; 110. Selanjutnya bandingkan v<sub>n</sub> = n<sup>2</sup> dengan w<sub>n</sub> = 2<sup>n</sup>: di n = 4 sama (16 = 16), dan mulai n = 5 eksponensial 2<sup>n</sup> (32 &gt; 25) selamanya unggul. Latihan: Tentukan mulai n berapa 2<sup>n</sup> melebihi 10n (n &ge; 1). Kunci: n=5 (32 &lt; 50), n=6 (64 &gt; 60) &rarr; mulai n = 6.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengamatan dilakukan pada domain bilangan bulat positif tanpa menggunakan turunan atau aturan L'H&ocirc;pital.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 dengan menyatukan seluruh jenis pertumbuhan (Bab 2, 4, 5, 12) sekaligus menjadi bahan kewaspadaan di Bab 15. Sumber: NRICH Millennium Mathematics Project, <i>Graphing Number Patterns</i>, University of Cambridge (https://nrich.maths.org/problems/graphing-number-patterns).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan suatu barisan akan selalu lebih besar hanya karena nilainya unggul pada n = 1 sampai n = 4.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Kesalahan lazim pada pola</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara khusus lima jenis kesalahan konseptual yang paling sering menjebak pelajar saat mengerjakan soal pola dan barisan, lengkap dengan mekanisme pencegahan dan contoh penyangkalnya.</p>

  <details>
  <summary><h3>A. Kesalahan batas off-by-one pada indeks suku dan banyak suku</h3></summary>
  <p><strong>Catatan:</strong> Mengoreksi kekeliruan paling umum dalam menghitung banyak suku antara dua indeks, memakai n vs (n &minus; 1), dan batas inklusif vs eksklusif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi dan memperbaiki kesalahan selisih satu (off-by-one) pada penentuan indeks suku maupun banyak suku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Banyak bilangan bulat dari A sampai B inklusif adalah B &minus; A + 1</li>
    <li>Banyak bilangan bulat antara A dan B eksklusif adalah B &minus; A &minus; 1</li>
    <li>Indeks suku ke-n dimulai dari 1 sehingga loncatan dari u<sub>1</sub> ke u<sub>n</sub> berjarak (n &minus; 1) langkah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah elemen himpunan bilangan bulat {A, A+1, ..., B} adalah B &minus; A + 1, bukan B &minus; A. Pada barisan aritmatika dari u<sub>1</sub> ke u<sub>n</sub> terdapat (n &minus; 1) interval beda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji rumus jumlah elemen pada kasus mini (misal dari 3 sampai 5: 3, 4, 5 ada 3 bilangan = 5 &minus; 3 + 1). 2. Periksa kata penghubung soal ('sampai' vs 'di antara'). 3. Pastikan jumlah interval = jumlah titik &minus; 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Berapa banyak tiang lampu yang dipasang di jalan lurus sepanjang 120 m jika jarak antartiang 15 m dan kedua ujung jalan dipasang tiang? Banyak jarak = 120/15 = 8 interval, maka banyak tiang = 8 + 1 = 9 tiang (bukan 8). Latihan: Berapa banyak bilangan bulat dari 25 sampai 80 (keduanya termasuk)? Kunci: 80 &minus; 25 + 1 = 56 bilangan.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada pencacahan diskrit garis lurus; pada lintasan melingkar tertutup jumlah titik sama dengan jumlah interval.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan peringatan yang tersebar di Bab 2, 3, dan 7 dalam satu pemeriksaan terstruktur. Sumber: Istiqomah (2020), <i>Modul Pembelajaran SMA Matematika Umum Kelas XI: Barisan dan Deret</i>, Kemendikbudristek (https://repositori.kemendikdasmen.go.id/21963/).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurangkan 80 &minus; 25 = 55 tanpa menambahkan 1, atau mengira jumlah tiang di garis lurus sama dengan jumlah jaraknya.</p>
  </details>

  <details>
  <summary><h3>B. Kesalahan menyimpulkan terlalu dini dari tiga suku pertama</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan contoh-contoh barisan berbeda yang kebetulan memiliki tiga suku awal yang persis sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa tiga suku awal belum cukup mengunci aturan tunggal dan selalu melakukan verifikasi ke suku ke-4 atau konteks soal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fenomena beberapa rumus berbeda cocok pada n = 1, 2, 3</li>
    <li>Contoh klasik: jumlah daerah maksimum oleh n titik pada keliling lingkaran (1, 2, 4, 8, 16, 31)</li>
    <li>Pentingnya informasi tambahan: jenis barisan atau aturan geometrisnya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Secara aljabar, selalu ada tak hingga banyaknya polinomial berderajat lebih tinggi yang melewati 3 atau 4 titik awal yang sama; oleh karena itu, konteks pembentuk barisan atau syarat jenis barisan wajib diperhatikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa apakah soal sudah menyebut jenis barisan (misal 'barisan aritmatika'). 2. Jika belum, cari mekanisme pembentuknya (gambar, tabel, narasi). 3. Uji dugaan pada minimal suku ke-4 dan ke-5.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tiga barisan dimulai dengan 1, 2, 4: Barisan A adalah geometri 1, 2, 4, 8, 16 (u<sub>n</sub> = 2<sup>n&minus;1</sup>); Barisan B adalah bertingkat dua 1, 2, 4, 7, 11 (&Delta;u = 1, 2, 3, 4); Barisan C adalah jumlah pembagi atau pola lingkaran 1, 2, 4, 8, 16, 31. Latihan: Temukan dua barisan berbeda yang sama-sama dimulai dengan 2, 4, 6, ..., lalu sebutkan suku ke-4 masing-masing. Kunci: Aritmatika 2, 4, 6, 8 (u<sub>n</sub> = 2n) vs u<sub>n</sub> = 2n + (n&minus;1)(n&minus;2)(n&minus;3) yang memberi suku ke-4 = 8 + 6 = 14 (atau pola Fibonacci 2+4=6, 4+6=10).</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada kewaspadaan induksi naif dalam soal pola bilangan.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat Subbab 5.D dan 10.E sebagai benteng utama terhadap generalisasi tergesa-gesa. Sumber: Crawford, M. (2011), <i>Introduction to Number Theory</i>, Art of Problem Solving.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap soal '1, 2, 4, ...' hanya punya satu jawaban mutlak tanpa memeriksa konteks atau suku lanjutannya.</p>
  </details>

  <details>
  <summary><h3>C. Kesalahan mencampur aturan aritmatika dan geometri</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi kekeliruan pemakaian rumus penjumlahan pada perkalian berulang atau sebaliknya saat soal disajikan dalam bentuk campuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji jenis perubahan suku secara menyeluruh sebelum memilih rumus aritmatika, geometri, atau bertingkat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan struktur rumus u<sub>n</sub>: perkalian (n&minus;1)b vs perpangkatan r<sup>n&minus;1</sup></li>
    <li>Bahaya mengecek beda hanya pada dua suku awal pada barisan campuran</li>
    <li>Pengecekan rasio pada barisan bernilai nol atau negatif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan kategori terjadi bila selisih konstan diterapkan pada pola perkalian (atau rasio tetap diterapkan pada pola penjumlahan), yang menghasilkan penyimpangan membesar secara cepat pada n &ge; 4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung u<sub>2</sub> &minus; u<sub>1</sub> dan u<sub>3</sub> &minus; u<sub>2</sub>; jika berbeda, coret opsi aritmatika. 2. Hitung u<sub>2</sub>/u<sub>1</sub> dan u<sub>3</sub>/u<sub>2</sub>; jika berbeda, coret opsi geometri. 3. Jika keduanya gagal, periksa barisan bertingkat atau dua aturan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada barisan 3, 6, 12, 24, pelajar keliru menghitung u<sub>5</sub> = 3 + 4(3) = 15 (memakai rumus aritmatika dengan b = 6&minus;3 = 3), padahal r = 2 sehingga u<sub>5</sub> = 3 &times; 2<sup>4</sup> = 48. Latihan: Perbaiki kesalahan perhitungan suku ke-6 dari barisan 10, 20, 40, 80, ... yang dijawab 60. Kunci: Penjawab keliru memakai b = 10 sehingga 10 + 5(10) = 60; karena rasio r = 2, suku ke-6 yang benar adalah 10 &times; 2<sup>5</sup> = 320.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada diagnosis kesalahan pemilihan model antara Bab 2, Bab 4, dan Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan perbandingan Bab 4 Subbab B ke kasus nyata perbaikan kesalahan siswa. Sumber: Kirk, D. (2023), <i>Contemporary Mathematics</i>, Bag. 3.11 Geometric Sequences, OpenStax (https://openstax.org/books/contemporary-mathematics/pages/3-11-geometric-sequences).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya melihat u<sub>1</sub> dan u<sub>2</sub> (misal 2, 4) lalu langsung memilih rumus aritmatika tanpa mengecek u<sub>3</sub>.</p>
  </details>

  <details>
  <summary><h3>D. Kesalahan penomoran sisa nol pada pola periodik</h3></summary>
  <p><strong>Catatan:</strong> Memperbaiki kekeliruan pemetaan indeks saat n habis dibagi panjang periode T (n mod T = 0).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghindari pergeseran satu posisi akibat sisa pembagian nol pada soal siklus berulang dan digit satuan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konflik indeks 0-based (komputasi/hari ke-0) vs indeks 1-based (suku ke-1)</li>
    <li>Aturan baku: untuk suku ke-n (1-based), sisa 0 berarti elemen terakhir blok (posisi ke-T)</li>
    <li>Uji cepat pada n = T dan n = 2T</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika blok periode adalah (b<sub>1</sub>, b<sub>2</sub>, ..., b<sub>T</sub>) dengan indeks mulai 1, maka suku ke-T adalah b<sub>T</sub>, sehingga setiap n kelipatan T (n mod T = 0) harus memetakan ke b<sub>T</sub>, bukan b<sub>1</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa apakah soal menanyakan 'suku ke-n' (1-based) atau 'n langkah setelah awal' (0-based). 2. Untuk 1-based, pakai rumus P = ((n &minus; 1) mod T) + 1. 3. Verifikasi dengan n = T.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada blok (A, B, C, D) berperiode T = 4, huruf ke-12 adalah D (bukan A), karena 12 = 4 &times; 3 + 0 &rarr; posisi ke-4. Cek pakai rumus: ((12 &minus; 1) mod 4) + 1 = (11 mod 4) + 1 = 3 + 1 = 4 (D). Latihan: Digit satuan 3<sup>100</sup> sering keliru dijawab 3 karena 100 habis dibagi 4 dan siswa mengambil elemen pertama siklus (3, 9, 7, 1). Berapa jawaban yang benar? Kunci: Sisa 0 berarti elemen ke-4 siklus yaitu 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus membahas pemetaan indeks sisa nol pada sistem periodik.</p>
  <h4>Keterkaitan</h4>
  <p>Mengoreksi sumber kesalahan paling sering pada Subbab 1.A, 9.B, dan 11.B. Sumber: Crawford, M. (2011), <i>Introduction to Number Theory</i>, Art of Problem Solving.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengambil elemen indeks pertama b<sub>1</sub> setiap kali pembagian menghasilkan sisa 0.</p>
  </details>

  <details>
  <summary><h3>E. Kesalahan hitung ganda titik sudut atau sisi berimpit pada pola geometris</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa penambahan elemen bangun gabungan harus selalu memeriksa bagian perbatasan yang saling berbagi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi bagian yang terhitung ganda (titik sudut, ubin pojok, sisi berimpit) pada soal pola benda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip inklusi-eksklusi sederhana: Total = Bagian 1 + Bagian 2 &minus; Irisan</li>
    <li>Pengecekan irisan sudut pada bingkai persegi</li>
    <li>Pengecekan sisi berimpit pada keliling gabungan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Saat menggabungkan k komponen identik yang saling bersentuhan pada m titik atau sisi bersama, ukuran total adalah jumlah komponen dikurangi elemen persekutuan yang terhitung lebih dari sekali.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gambar batas sambungan antarbagian dengan warna atau garis putus-putus. 2. Hitung elemen yang berada tepat di sambungan/sudut. 3. Pastikan tiap elemen dihitung tepat satu kali.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bingkai foto persegi berukuran luar 10&times;10 ubin. Kesalahan lazim adalah menghitung 4 &times; 10 = 40 ubin tepi, padahal 4 ubin sudut dihitung dua kali, sehingga banyak ubin tepi sebenarnya adalah 40 &minus; 4 = 36 ubin. Latihan: Dua segitiga sama sisi bersisi 5 cm ditempelkan sepanjang satu sisinya membentuk belah ketupat. Mengapa kelilingnya bukan 15 + 15 = 30 cm? Kunci: Dua sisi sepanjang 5 cm saling berimpit di dalam bangun, sehingga kelilingnya 30 &minus; 2(5) = 20 cm.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada bangun datar dan bingkai sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15 dengan merangkum ketelitian geometris dari Bab 7 sebelum masuk ke soal cerita Bab 16. Sumber: NRICH Millennium Mathematics Project, <i>Graphing Number Patterns</i>, University of Cambridge (https://nrich.maths.org/problems/graphing-number-patterns).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung keliling gabungan dengan langsung menjumlahkan keliling masing-masing bangun penyusunnya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Soal cerita pola</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih alih bahasa dari narasi cerita sehari-hari maupun soal kompetitif menjadi model pola dan barisan—meliputi penyusunan tabel nilai, pertumbuhan linier, pelipatan eksponensial, pertemuan jadwal periodik, dan uji kewajaran konteks.</p>

  <details>
  <summary><h3>A. Menerjemahkan narasi kontekstual ke tabel indeks dan nilai</h3></summary>
  <p><strong>Catatan:</strong> Mengubah paragraf soal cerita menjadi pasangan terurut (periode/langkah ke-n, nilai u<sub>n</sub>) secara sistematis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan kata kunci narasi ('mula-mula', 'setiap bulan berikutnya', 'hingga tahun ke-n') ke variabel barisan yang tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi variabel bebas n (waktu, urutan baris, langkah) dan variabel terikat u<sub>n</sub></li>
    <li>Pembedaan kondisi awal t = 0 vs suku pertama n = 1</li>
    <li>Pembedaan pertanyaan suku tunggal (u<sub>n</sub>) vs akumulasi total (S<sub>n</sub>)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penerjemahan narasi yang akurat menuntut penetapan konsisten apakah kondisi awal disebut u<sub>0</sub> atau u<sub>1</sub> sebelum menyusun rumus suku ke-n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Garis bawahi angka dan kata kunci laju perubahan ('bertambah tetap', 'menjadi dua kali', 'berulang setiap'). 2. Buat tabel 3–4 baris awal (n = 1, 2, 3, 4). 3. Tentukan jenis polanya dan apa yang ditanyakan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah perpustakaan memiliki 1.200 buku di awal tahun (t=0) dan menambah 45 buku baru setiap bulan. Berapa koleksi setelah 10 bulan? Buat tabel: bulan 0 = 1.200; bulan 1 = 1.245; bulan 2 = 1.290; ... bulan 10 = 1.200 + 10(45) = 1.650 buku. Latihan: Pada hari ke-1 Andi menghafal 8 kosakata, hari ke-2 menghafal 11, hari ke-3 menghafal 14. Berapa total kosakata yang dihafal selama 7 hari pertama? Kunci: Aritmatika a=8, b=3, n=7 &rarr; S<sub>7</sub> = (7/2)(16 + 6(3)) = 7 &times; 17 = 119 kosakata.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada tahap pemodelan awal dari teks ke tabel sebelum perhitungan rumus.</p>
  <h4>Keterkaitan</h4>
  <p>Membuka Bab 16 dengan teknik pemetaan yang mendasari Subbab 16.B–16.E. Sumber: Susanto, D., dkk. (2021), <i>Matematika untuk SMA/SMK/MAK Kelas XI</i>, Pusat Kurikulum dan Perbukuan Kemendikbudristek.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur angka awal saat t = 0 sebagai u<sub>1</sub> lalu tetap memakai (n &minus; 1) sehingga hasil kurang satu periode.</p>
  </details>

  <details>
  <summary><h3>B. Soal cerita pertumbuhan linier dan produksi bertahap</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan soal cerita berbasis barisan dan deret aritmatika seperti kenaikan gaji berkala, susunan pipa/kursi, dan target produksi bulanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih dan menyelesaikan model aritmatika untuk menentukan produksi bulan tertentu, total produksi setahun, maupun waktu tercapainya target.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model produksi bertahap: u<sub>n</sub> = a + (n &minus; 1)b</li>
    <li>Model total produksi selama N periode: S<sub>N</sub> = (N/2)(2a + (N &minus; 1)b)</li>
    <li>Pembalikan rumus untuk mencari periode n saat target S<sub>n</sub> diketahui</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam pertumbuhan linier dengan keluaran awal a pada periode ke-1 dan kenaikan tetap b per periode, keluaran periode ke-n adalah u<sub>n</sub> dan kumulatif hingga periode ke-n adalah S<sub>n</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Susun tabel 3 periode pertama dari narasi. 2. Pastikan kenaikan mutlak b konstan. 3. Hitung u<sub>n</sub> atau S<sub>n</sub> sesuai permintaan soal. 4. Cek kembali apakah satuan akhir sesuai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah pabrik memproduksi 500 unit pada bulan pertama dan menaikkan produksi 40 unit tiap bulan. Hitung total unit yang diproduksi selama 1 tahun (12 bulan). S<sub>12</sub> = (12/2)(2(500) + 11(40)) = 6(1.000 + 440) = 6 &times; 1.440 = 8.640 unit. Latihan: Tumpukan pipa memiliki 20 pipa di baris paling bawah, 19 di atasnya, 18 di atasnya lagi, dan seterusnya hingga baris teratas berisi 5 pipa. Berapa total seluruh pipa? Kunci: Banyak baris n = (20 &minus; 5)/1 + 1 = 16 baris; S<sub>16</sub> = (16/2)(20 + 5) = 8 &times; 25 = 200 pipa.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada perubahan linier konstan dengan periode diskrit.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 2 dan Bab 3 ke skenario cerita terapan. Sumber: Kirk, D. (2023), <i>Contemporary Mathematics</i>, Bag. 3.10 Arithmetic Sequences, OpenStax (https://openstax.org/books/contemporary-mathematics/pages/3-10-arithmetic-sequences).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung banyak baris tumpukan pipa sebagai 20 &minus; 5 = 15 baris (lupa +1).</p>
  </details>

  <details>
  <summary><h3>C. Soal cerita pertumbuhan eksponensial dan peluruhan</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan masalah penyebaran pesan berantai, peluruhan zat, potongan harga bertingkat, dan pantulan bola berhingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan rasio pelipatan penuh (r = 2, r = 3) dari rasio sisa persentase (r = 1 &minus; p) pada soal cerita geometri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penerjemahan 'berkurang 20% tiap tahap' menjadi rasio r = 0,8 (bukan 0,2)</li>
    <li>Penerjemahan 'membelah menjadi 3' menjadi r = 3</li>
    <li>Model total lintasan pantulan bola turun-naik: h<sub>0</sub> + 2(h<sub>1</sub> + ... + h<sub>k</sub>)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika tinggi jatuh awal bola adalah h<sub>0</sub> dan memantul kembali setinggi r &middot; h sebelumnya, maka tinggi pantulan ke-k adalah h<sub>0</sub> r<sup>k</sup>, dan total lintasan dari jatuh awal hingga tepat menyentuh lantai pada pantulan ke-k melibatkan lintasan turun h<sub>0</sub> ditambah dua kali jumlah pantulan naik-turun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan rasio r dengan cermat (apakah angka soal menyatakan bagian yang hilang atau bagian yang tersisa). 2. Gambar diagram langkah demi langkah untuk 3 tahap awal. 3. Terapkan rumus u<sub>n</sub> atau S<sub>n</sub> geometri.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah bola dijatuhkan dari ketinggian 16 m dan memantul 3/4 dari tinggi sebelumnya setiap kali menyentuh lantai. Berapa tinggi pantulan ke-4? h<sub>4</sub> = 16 &times; (3/4)<sup>4</sup> = 16 &times; 81/256 = 81/16 = 5,0625 m. Latihan: Setiap jam suatu bakteri membelah menjadi 2. Jika mula-mula ada 150 bakteri, berapa banyak bakteri setelah 5 jam? Kunci: t = 5 kali pembelahan &rarr; 150 &times; 2<sup>5</sup> = 150 &times; 32 = 4.800 bakteri.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada langkah berhingga; jumlah lintasan bola hingga berhenti total (tak hingga) tidak masuk cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 4 ke soal cerita multi-langkah. Sumber: Kirk, D. (2023), <i>Contemporary Mathematics</i>, Bag. 3.11 Geometric Sequences, OpenStax (https://openstax.org/books/contemporary-mathematics/pages/3-11-geometric-sequences).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai persentase pengurangan (misal 20% = 0,2) sebagai rasio pengali r, alih-alih sisa 1 &minus; 0,2 = 0,8.</p>
  </details>

  <details>
  <summary><h3>D. Soal cerita siklus berulang dan pertemuan jadwal berkala</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan masalah jadwal piket, rotasi lampu lalu lintas, pembagian giliran melingkar, dan pertemuan rute berkala.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memadukan sisa pembagian (Bab 9 &amp; 11) dan KPK periode ke dalam penyelesaian soal cerita jadwal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemetaan giliran melingkar N orang dengan sisa modulo N</li>
    <li>Penentuan pertemuan jadwal berikutnya memakai KPK(T<sub>1</sub>, T<sub>2</sub>, T<sub>3</sub>)</li>
    <li>Penyesuaian tanggal kalender melewati batas bulan (28/29/30/31 hari)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk masalah pertemuan tiga jadwal berkala dengan periode T<sub>1</sub>, T<sub>2</sub>, T<sub>3</sub> dari titik awal yang sama, pertemuan bersama berikutnya terjadi setelah KPK(T<sub>1</sub>, T<sub>2</sub>, T<sub>3</sub>) satuan waktu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat periode masing-masing pelaku. 2. Hitung KPK seluruh periode. 3. Jika target berupa tanggal kalender, hitung jumlah hari tiap bulan yang dilalui secara teliti.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Budi berenang tiap 4 hari, Sinta tiap 6 hari, dan Riko tiap 8 hari. Jika mereka berenang bersama pada 1 Maret, kapan mereka bersama lagi? KPK(4, 6, 8) = 24 hari; 1 + 24 = 25 Maret. Latihan: Dalam permainan melingkar beranggotakan 7 anak (bernomor 1..7), bola dioper ke anak berikutnya tiap hitungan. Jika anak ke-1 memegang bola pada hitungan ke-1, siapa yang memegang bola pada hitungan ke-100? Kunci: 100 mod 7 = 2 &rarr; anak ke-2.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada jadwal periodik konstan tanpa hari libur pengecualian.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 9 dan Bab 11 ke konteks narasi nyata. Sumber: Crawford, M. (2011), <i>Introduction to Number Theory</i>, Art of Problem Solving.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua bulan kalender berjumlah 30 hari saat menggeser tanggal melewati pergantian bulan.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa kewajaran jawaban soal cerita terhadap konteks realistis</h3></summary>
  <p><strong>Catatan:</strong> Melakukan pemeriksaan akhir atas satuan, keutuhan bilangan (diskrit), tanda positif/negatif, dan batas fisik jawaban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi jawaban yang secara aljabar terhitung tetapi mustahil secara kontekstual (misalnya banyak kursi pecahan atau hari negatif).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan syarat bilangan bulat non-negatif untuk cacah benda/orang</li>
    <li>Pemeriksaan konsistensi satuan (hari vs minggu, cm vs m)</li>
    <li>Uji balik hasil jawaban ke dalam kalimat narasi soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Solusi soal cerita hanya sah apabila memenuhi syarat domain konteks: n &isin; &#8469;, nilai besaran cacah harus bulat tak negatif, dan hasil substitusi balik memenuhi seluruh syarat narasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Baca ulang pertanyaan inti soal cerita. 2. Cek apakah angka hasil masuk akal secara ukuran dan satuan. 3. Lakukan uji substitusi balik ke situasi awal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Seorang penabung ingin mencapai Rp500.000 dengan menabung Rp30.000 minggu ke-1 lalu naik Rp10.000 tiap minggu. Dari S<sub>n</sub> &ge; 500.000 diperoleh n = 8 memberi S<sub>8</sub> = 4(60.000 + 70.000) = Rp520.000, sedangkan n = 7 memberi S<sub>7</sub> = 3,5(60.000 + 60.000) = Rp420.000. Jadi target tercapai pada minggu ke-8 (bukan 'minggu ke-7,8'). Latihan: Jika perhitungan tinggi pantulan bola ke-n menghasilkan angka lebih besar dari tinggi jatuh awal saat r = 0,6, kesalahan apa yang terjadi? Kunci: Kemungkinan membagi alih-alih mengalikan dengan 0,6, atau salah menentukan rasio &gt; 1 pada proses peluruhan.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada validasi kewajaran hasil dalam soal cerita aritmatika.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 dengan penekanan verifikasi konteks sebelum memasuki proyek di Bab 17. Sumber: Istiqomah (2020), <i>Modul Pembelajaran SMA Matematika Umum Kelas XI: Barisan dan Deret</i>, Kemendikbudristek (https://repositori.kemendikdasmen.go.id/21963/).</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan jawaban pecahan seperti 7,8 minggu atau 12,4 orang tanpa membulatkan ke atas sesuai kebutuhan konteks diskrit.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Proyek galeri pola</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu pembaca merancang proyek eksplorasi mandiri berupa Galeri Pola: mengumpulkan pola dari alam, arsitektur, atau kalender; memodelkannya menjadi tabel dan rumus; menyusun kartu tantangan teruji; melakukan tinjauan silang; serta menyajikannya secara komunikatif.</p>

  <details>
  <summary><h3>A. Mengumpulkan dan mengklasifikasikan pola bilangan dari konteks nyata</h3></summary>
  <p><strong>Catatan:</strong> Mengamati keteraturan numerik pada objek nyata (kelopak bunga, susunan ubin, nada, kalender, jadwal transportasi) dan mengelompokkannya menurut jenis barisan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengumpulkan minimal tiga contoh pola nyata yang berasal dari kategori berbeda (aritmatika, geometri/Fibonacci, atau periodik/figuratif).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kriteria pola valid: memiliki aturan pembentuk yang terukur dan dapat direproduksi</li>
    <li>Klasifikasi awal: linier (aritmatika), eksponensial (geometri), bertingkat, atau siklik</li>
    <li>Pencatatan sumber pengamatan dan batas berlakunya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Klasifikasi pola nyata memetakan setiap fenomena terukur ke barisan (u<sub>n</sub>) dengan mendefinisikan arti indeks n dan satuannya secara eksplisit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih objek nyata yang memiliki tahapan berurutan (n = 1, 2, 3, ...). 2. Ukur atau cacah nilainya pada minimal 5 tahap. 3. Tentukan termasuk kategori barisan mana.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengamati susunan ubin heksagonal berpusat satu (pola sarang lebah): cincin ke-1 = 1 ubin, cincin ke-2 = 6 ubin, cincin ke-3 = 12 ubin, cincin ke-4 = 18 ubin; total ubin hingga n lapis membentuk barisan 1, 7, 19, 37, ... (selisih +6, +12, +18, bertingkat dua: 3n<sup>2</sup> &minus; 3n + 1). Latihan: Klasifikasikan pola jumlah cabang pohon biner (1, 2, 4, 8, 16) dan pola tanggal hari Senin dalam satu bulan (2, 9, 16, 23, 30). Kunci: Cabang biner = geometri (r = 2); tanggal Senin = aritmatika (b = 7).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada fenomena yang dapat dicacah dengan bilangan rasional atau bulat sederhana pada 5–10 tahap awal.</p>
  <h4>Keterkaitan</h4>
  <p>Membuka Bab 17 dengan menghubungkan seluruh tipe pola Bab 1–13 ke observasi dunia nyata. Sumber: NRICH Millennium Mathematics Project, <i>Graphing Number Patterns</i>, University of Cambridge (https://nrich.maths.org/problems/graphing-number-patterns).</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih kumpulan angka acak (misal nomor rumah tidak beraturan) dan memaksakannya menjadi pola tanpa aturan konsisten.</p>
  </details>

  <details>
  <summary><h3>B. Mendokumentasikan pola visual menjadi tabel dan rumus suku ke-n</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan data pengamatan proyek ke dalam tabel terstruktur lengkap dengan kolom indeks, gambar/sketsa tahap, nilai suku, selisih, dan rumus u<sub>n</sub>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun lembar dokumentasi pola yang memuat minimal lima suku terukur beserta penurunan rumus suku ke-n yang terverifikasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Format tabel dokumentasi: n | Sketsa/Deskripsi | u<sub>n</sub> | &Delta;u<sub>n</sub></li>
    <li>Penulisan rumus eksplisit u<sub>n</sub> beserta domain berlakunya (misal 1 &le; n &le; 10)</li>
    <li>Bukti uji kecocokan rumus untuk seluruh baris tabel</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap entri galeri wajib menyertakan definisi indeks n, nilai u<sub>n</sub> untuk minimal n = 1..5, serta bentuk tertutup u<sub>n</sub> yang teruji kembali pada setiap n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gambar atau deskripsikan tahap ke-1 sampai ke-5 secara rapi. 2. Susun tabel nilai dan selisihnya. 3. Turunkan rumus u<sub>n</sub> sesuai jenis barisannya. 4. Hitung ulang u<sub>1</sub>..u<sub>5</sub> dari rumus untuk memastikan kecocokan 100%.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dokumentasi pola bingkai ubin (Subbab 7.B): tabel n = 1..5 menghasilkan u<sub>n</sub> = 8, 12, 16, 20, 24; rumus u<sub>n</sub> = 4n + 4; cek n = 5 &rarr; 4(5) + 4 = 24 (cocok), prediksi n = 12 &rarr; 52 ubin. Latihan: Susun tabel n = 1..5 untuk pola jumlah noktah berbentuk huruf L dengan tinggi n dan lebar n (misal n=1: 1 titik; n=2: 3 titik; n=3: 5 titik) dan tuliskan rumusnya. Kunci: u<sub>n</sub> = 2n &minus; 1; untuk n = 1..5: 1, 3, 5, 7, 9.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada dokumentasi satu pola per lembar galeri agar analisis tetap mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Mengembangkan hasil observasi Subbab 17.A dengan standar penulisan teknis dari Bab 2, 5, dan 7. Sumber: Susanto, D., dkk. (2021), <i>Matematika untuk SMA/SMK/MAK Kelas XI</i>, Pusat Kurikulum dan Perbukuan Kemendikbudristek.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan rumus tanpa mencantumkan apakah n dimulai dari 0 atau 1 sehingga pembaca lain mendapat hasil berbeda.</p>
  </details>

  <details>
  <summary><h3>C. Menyusun kartu tantangan pola dengan soal terverifikasi dan kunci jawaban</h3></summary>
  <p><strong>Catatan:</strong> Merancang soal tantangan berjenjang (mudah, sedang, menantang) berdasarkan pola yang didokumentasikan, lengkap dengan solusi langkah demi langkah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuat satu kartu tantangan berisi minimal 3 pertanyaan bertingkat beserta kunci jawaban terhitung yang bebas ambiguitas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur kartu tantangan: pemantik visual/bilangan, pertanyaan suku dekat, suku jauh, dan soal balik</li>
    <li>Syarat keterpecahan unik: memberikan cukup suku atau menjelaskan aturan konteks</li>
    <li>Penyusunan kunci jawaban lengkap dengan langkah pengerjaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kartu tantangan dikatakan sah secara matematis apabila data awal yang diberikan cukup untuk menentukan aturan secara unik (minimal 4 suku beserta konteks, atau 6 suku untuk pola dua aturan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis premis soal dengan jelas (sertakan gambar atau narasi konteks). 2. Buat pertanyaan tingkat 1 (suku ke-6), tingkat 2 (suku ke-25), dan tingkat 3 (mencari n jika u<sub>n</sub> diketahui). 3. Kerjakan sendiri seluruh soal untuk memverifikasi kunci.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kartu Tantangan Menara Gelas: baris puncak 1 gelas, baris kedua 2 gelas, dst. (a) Berapa gelas di baris ke-6? (6); (b) Berapa total gelas untuk menara 10 tingkat? (T<sub>10</sub> = 55); (c) Jika tersedia 78 gelas, berapa tingkat penuh yang bisa dibuat? (T<sub>12</sub> = 78 &rarr; 12 tingkat). Latihan: Buat satu pertanyaan balik untuk barisan aritmatika 5, 9, 13, 17, ... dengan kunci n = 20. Kunci: Pertanyaan 'Suku ke berapakah bilangan 81 pada barisan 5, 9, 13, 17, ...?'; kunci: (81 &minus; 5)/4 + 1 = 20.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada tingkat kesulitan aritmatika dan olimpiade dasar tanpa memerlukan kalkulus atau aljabar tingkat lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Mengubah dokumentasi Subbab 17.B menjadi media uji interaktif menjelang tinjauan rekan di Subbab 17.D. Sumber: NRICH Millennium Mathematics Project, <i>Month Mania</i>, University of Cambridge (https://nrich.maths.org/problems/month-mania).</p>
  <h4>Kesalahan umum</h4>
  <p>Memberikan hanya 3 angka tanpa konteks (misal '2, 4, 8, ...') yang memungkinkan lebih dari satu jawaban sah.</p>
  </details>

  <details>
  <summary><h3>D. Meninjau silang kejelasan aturan dan batas domain pada karya rekan</h3></summary>
  <p><strong>Catatan:</strong> Melakukan audit sebaya (peer review) terhadap dokumentasi dan kartu tantangan rekan untuk menemukan celah logika, kesalahan hitung, atau kalimat rancu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi kartu tantangan orang lain menggunakan daftar periksa objektif dan memberi masukan perbaikan yang spesifik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar periksa audit: kecukupan suku awal, kejelasan indeks n=1, ketepatan kunci, dan batas berlaku</li>
    <li>Uji coba mengerjakan soal rekan tanpa melihat kunci lebih dahulu</li>
    <li>Pencatatan ketidaksesuaian antara narasi dan rumus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tinjauan silang memeriksa empat komponen wajib: (1) kejelasan definisi n, (2) keunikan aturan dari data awal, (3) kebenaran hitungan kunci jawaban, dan (4) kesesuaian satuan/domain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kerjakan kartu tantangan rekan secara mandiri. 2. Bandingkan hasil Anda dengan kunci pembuat. 3. Jika berbeda, telusuri apakah ada ambiguitas di soal atau salah hitung di kunci. 4. Tulis catatan perbaikan konkret.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rekan menulis soal 'Tentukan angka ke-20 dari pola 1, 3, 6, 10, ...' namun di kunci menulis 20<sup>2</sup> = 400 (tertukar antara bilangan segitiga T<sub>20</sub> = 210 dan kuadrat). Masukan tinjauan: perbaiki kunci menjadi 20&times;21/2 = 210 atau ubah barisan menjadi 1, 4, 9, 16. Latihan: Seorang rekan menulis barisan 4, 7, 10, ... lalu bertanya 'Berapa u<sub>10</sub>?' dengan kunci 34. Kesalahan apa yang ditemukan saat tinjauan silang? Kunci: Kunci memakai 4 + 10(3) = 34 (salah indeks n vs n&minus;1); jawaban benar adalah 4 + 9(3) = 31.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada evaluasi matematis dan editorial tingkat dasar, bukan penilaian estetika desain grafis.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kemampuan analisis kesalahan Bab 15 ke praktik evaluasi nyata pada Subbab 17.C. Sumber: Istiqomah (2020), <i>Modul Pembelajaran SMA Matematika Umum Kelas XI: Barisan dan Deret</i>, Kemendikbudristek (https://repositori.kemendikdasmen.go.id/21963/).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menyetujui kunci jawaban rekan hanya dengan membaca sekilas tanpa menghitung ulang setiap langkah.</p>
  </details>

  <details>
  <summary><h3>E. Menyajikan galeri pola secara terstruktur dan komunikatif</h3></summary>
  <p><strong>Catatan:</strong> Menyusun keseluruhan komponen proyek—judul, konteks nyata, tabel data, rumus, dan kartu tantangan teruji—menjadi sajian pameran yang runtut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyajikan hasil proyek galeri pola secara ringkas, visual, dan akurat secara matematis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur sajian: Konteks &rarr; Data Tabel &rarr; Aturan/Rumus &rarr; Tantangan &amp; Solusi</li>
    <li>Penggunaan notasi konsisten dan bebas jargon membingungkan</li>
    <li>Penyertaan catatan batas cakupan pola yang diamati</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sajian galeri yang baik memisahkan dengan jelas antara bagian pengamatan empiris (tabel n = 1..5), bagian perumusan model (u<sub>n</sub> beserta domain), dan bagian latihan terverifikasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Susun alur baca dari kiri ke kanan atau atas ke bawah secara logis. 2. Tonjolkan visual pola tahap 1–3 agar pembaca langsung menangkap ide. 3. Pastikan semua revisi dari Subbab 17.D sudah diterapkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Poster Galeri 'Pola Jabat Tangan Turnamen': menampilkan skema 2, 3, 4, 5 pemain (1, 3, 6, 10 laga), tabel beda bertingkat dua, rumus n(n &minus; 1)/2, serta soal tantangan 12 tim (66 laga) yang sudah lolos uji rekan. Latihan: Susun urutan bagian yang paling logis untuk satu papan Galeri Pola dari daftar acak: [Kunci jawaban, Tabel nilai n=1..5, Judul &amp; gambar nyata, Rumus u<sub>n</sub>, Soal tantangan]. Kunci: Judul &amp; gambar nyata &rarr; Tabel nilai n=1..5 &rarr; Rumus u<sub>n</sub> &rarr; Soal tantangan &rarr; Kunci jawaban.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas struktur informasi matematis; aspek tata letak cetak atau perangkat lunak desain tidak menjadi syarat.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17 sebagai puncak proyek aplikatif sebelum evaluasi akhir di Bab 18. Sumber: NRICH Millennium Mathematics Project, <i>Graphing Number Patterns</i>, University of Cambridge (https://nrich.maths.org/problems/graphing-number-patterns).</p>
  <h4>Kesalahan umum</h4>
  <p>Menampilkan rumus akhir terlebih dahulu tanpa menyajikan gambar atau tabel tahap awal yang membangun pemahaman.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Menguji pola dan barisan</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menyajikan rangkaian evaluasi komprehensif untuk menguji penguasaan seluruh materi Buku 38: latihan cepat identifikasi pola, soal campuran lintas tipe barisan, soal penalaran modulo dan figuratif, soal cerita multi-langkah, serta rubrik verifikasi mandiri.</p>

  <details>
  <summary><h3>A. Soal latihan cepat identifikasi jenis pola dan suku berikutnya</h3></summary>
  <p><strong>Catatan:</strong> Menguji ketepatan dan kecepatan mengenali jenis pola (aritmatika, geometri, bertingkat, dua aturan, periodik) dari barisan pendek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasikan jenis pola dan menentukan dua suku berikutnya secara tepat dalam waktu singkat tanpa tertukar metode.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji cepat 3 langkah: cek selisih, cek rasio, cek selisih tingkat 2 atau paritas ganjil-genap</li>
    <li>Latihan campuran pola naik, turun, dan berosilasi</li>
    <li>Pengecekan satu langkah balik setelah menulis jawaban</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Klasifikasi cepat didasarkan pada invarian utama: &Delta;u konstan (aritmatika), r konstan (geometri), &Delta;<sup>2</sup>u konstan (bertingkat dua), atau dua sub-barisan terpisah (dua aturan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung selisih berurutan dalam hati atau coretan singkat. 2. Jika berubah beraturan, cek tingkat kedua atau rasio. 3. Jika naik-turun bergantian, cek suku ganjil dan genap terpisah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Klasifikasikan dan lanjutkan 2 suku berikutnya: (a) 17, 13, 9, 5, ... (aritmatika b = &minus;4 &rarr; 1, &minus;3); (b) 3, 6, 12, 24, ... (geometri r = 2 &rarr; 48, 96); (c) 2, 5, 10, 17, ... (bertingkat dua &Delta;u = 3,5,7 &rarr; 26, 37). Latihan: Tentukan jenis pola dan dua suku berikutnya dari 100, 50, 90, 45, 80, 40, .... Kunci: Dua aturan bergantian (ganjil &minus;10, genap &minus;5); dua suku berikutnya 70 dan 35.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada soal berdurasi pendek untuk melatih kelancaran pengenalan pola; soal berindeks besar dibahas di Subbab 18.B.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji kembali penguasaan Bab 1, 2, 4, 5, dan 6 dalam format latihan cepat. Sumber: Kirk, D. (2023), <i>Contemporary Mathematics</i>, Bag. 3.10 Arithmetic Sequences, OpenStax (https://openstax.org/books/contemporary-mathematics/pages/3-10-arithmetic-sequences).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menghitung tanpa mengklasifikasikan jenis polanya sehingga salah memakai beda pada barisan geometri.</p>
  </details>

  <details>
  <summary><h3>B. Soal campuran barisan aritmatika, geometri, dan bertingkat</h3></summary>
  <p><strong>Catatan:</strong> Menguji kemampuan memilih dan menerapkan rumus suku ke-n serta jumlah S<sub>n</sub> pada soal-soal campuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan soal gabungan yang menuntut pencarian parameter awal, suku ke-n berindeks besar, dan jumlah deretnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemecahan dua suku diketahui pada aritmatika maupun geometri</li>
    <li>Penentuan rumus kuadratik dan jumlah pada barisan bertingkat</li>
    <li>Kombinasi pencarian banyak suku n sebelum menghitung S<sub>n</sub></li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan rumus wajib mengikuti tipe barisan: u<sub>n</sub> = a + (n&minus;1)b dan S<sub>n</sub> = (n/2)(a+u<sub>n</sub>) untuk aritmatika; u<sub>n</sub> = ar<sup>n&minus;1</sup> dan S<sub>n</sub> = a(r<sup>n</sup>&minus;1)/(r&minus;1) untuk geometri (r &ne; 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi tipe tiap barisan pada soal secara terpisah. 2. Ekstrak parameter (a, b, r, atau &Delta;<sup>2</sup>u). 3. Hitung target lalu uji silang pada suku yang sudah diketahui di soal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Diketahui barisan aritmatika dengan u<sub>4</sub> = 19 dan u<sub>9</sub> = 39. Maka b = (39&minus;19)/5 = 4, a = 19 &minus; 3(4) = 7, sehingga u<sub>20</sub> = 7 + 19(4) = 83 dan S<sub>20</sub> = 10(7 + 83) = 900. Latihan: Diketahui barisan geometri bernilai positif dengan u<sub>2</sub> = 12 dan u<sub>5</sub> = 324. Tentukan u<sub>1</sub> dan S<sub>5</sub>. Kunci: r<sup>3</sup> = 324/12 = 27 &rarr; r = 3, u<sub>1</sub> = 4, S<sub>5</sub> = 4(3<sup>5</sup> &minus; 1)/(3 &minus; 1) = 2(242) = 484.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada barisan berhingga tanpa melibatkan deret tak hingga maupun persamaan logaritma.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji integrasi rumus Bab 2, 3, 4, dan 5 secara simultan. Sumber: Istiqomah (2020), <i>Modul Pembelajaran SMA Matematika Umum Kelas XI: Barisan dan Deret</i>, Kemendikbudristek (https://repositori.kemendikdasmen.go.id/21963/).</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar antara rumus (q &minus; p)b pada aritmatika dan r<sup>q&minus;p</sup> pada geometri saat mencari parameter dari dua suku.</p>
  </details>

  <details>
  <summary><h3>C. Soal penalaran pola periodik, sisa pembagian, dan bilangan figuratif</h3></summary>
  <p><strong>Catatan:</strong> Menguji keterampilan pemecahan masalah tingkat olimpiade dasar yang memadukan modulo, digit satuan, bilangan kuadrat, dan segitiga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan soal non-rutin yang menggabungkan periodisitas sisa pembagian dengan sifat bilangan kuadrat atau segitiga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penentuan digit satuan penjumlahan atau selisih bilangan berpangkat</li>
    <li>Uji sisa modulo pada barisan figuratif (kuadrat mod 4, segitiga mod m)</li>
    <li>Pemecahan soal posisi pada Segitiga Pascal dan tabel siklik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Masalah penalaran non-rutin diselesaikan dengan mereduksi bilangan besar ke sisa modulo terkecilnya atau mengubah bentuk figuratif menjadi persamaan aljabar sederhana.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Reduksi pangkat besar memakai panjang periode T masing-masing basis. 2. Manfaatkan sifat T<sub>n&minus;1</sub> + T<sub>n</sub> = n<sup>2</sup> atau faktorisasi selisih kuadrat bila muncul bentuk figuratif. 3. Periksa kasus sisa 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tentukan digit satuan dari 2<sup>2025</sup> + 3<sup>2026</sup> + 7<sup>2027</sup>. Siklus 2 adalah (2,4,8,6): 2025 mod 4 = 1 &rarr; 2; siklus 3 adalah (3,9,7,1): 2026 mod 4 = 2 &rarr; 9; siklus 7 adalah (7,9,3,1): 2027 mod 4 = 3 &rarr; 3. Jumlah digit satuan: 2 + 9 + 3 = 14 &rarr; berakhiran 4. Latihan: Tentukan nilai T<sub>14</sub> + T<sub>15</sub> dan sisa pembagiannya oleh 4. Kunci: T<sub>14</sub> + T<sub>15</sub> = 15<sup>2</sup> = 225; 225 = 4&times;56 + 1, bersisa 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada soal penalaran aritmatika dan teori bilangan dasar tanpa kongruensi Euler-Fermat umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 9, 11, 12, dan 13 sekaligus. Sumber: Crawford, M. (2011), <i>Introduction to Number Theory</i>, Art of Problem Solving.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung eksponen modulo 10 langsung (misal 2025 mod 10) alih-alih modulo panjang periode siklus (mod 4).</p>
  </details>

  <details>
  <summary><h3>D. Soal cerita multi-langkah berbasis pola dan barisan</h3></summary>
  <p><strong>Catatan:</strong> Menguji kemampuan memodelkan dan memecahkan masalah kontekstual yang menggabungkan dua tahap perhitungan pola atau perbandingan dua skema.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan soal cerita dua tahap (misal membandingkan dua skema tabungan atau menggabungkan susunan geometris dengan biaya).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemodelan dua barisan berbeda dalam satu narasi (aritmatika vs geometri)</li>
    <li>Penghitungan selisih akumulasi dua skema pada periode ke-n</li>
    <li>Konversi hasil hitungan pola ke satuan biaya, waktu, atau panjang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada soal cerita komparatif antara skema A dan skema B, masing-masing skema dimodelkan dengan indeks waktu yang sama sebelum membandingkan u<sub>n</sub> atau S<sub>n</sub> keduanya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Buat dua kolom tabel terpisah untuk skema A dan skema B pada n = 1, 2, 3. 2. Hitung besaran target masing-masing skema. 3. Bandingkan atau konversikan ke satuan akhir yang diminta.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Skema A membayar Rp100.000 di hari ke-1 dan naik Rp50.000 tiap hari; Skema B membayar Rp2.000 di hari ke-1 dan berlipat dua tiap hari. Bandingkan total 10 hari: S<sub>A,10</sub> = 5(200.000 + 450.000) = Rp3.250.000; S<sub>B,10</sub> = 2.000(2<sup>10</sup> &minus; 1) = 2.000 &times; 1.023 = Rp2.046.000 (Skema A masih lebih besar pada hari ke-10, namun pada hari ke-12 Skema B = Rp8.190.000 sudah melampaui Skema A = Rp4.500.000). Latihan: Bingkai taman persegi berukuran dalam 6&times;6 ubin dipasang ubin tepi seharga Rp15.000 per ubin. Berapa total biaya ubin tepi? Kunci: Banyak ubin = 4(6) + 4 = 28 ubin; biaya = 28 &times; 15.000 = Rp420.000.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada soal cerita dua atau tiga tahap berbasis aritmatika diskrit.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji aplikasi terpadu dari Bab 7, 14, dan 16. Sumber: Kirk, D. (2023), <i>Contemporary Mathematics</i>, Bag. 3.11 Geometric Sequences, OpenStax (https://openstax.org/books/contemporary-mathematics/pages/3-11-geometric-sequences).</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan dua skema pada indeks hari yang berbeda (satu memakai 0-based, satunya 1-based).</p>
  </details>

  <details>
  <summary><h3>E. Rubrik pemeriksaan mandiri: verifikasi rumus, uji kasus awal, dan pengecekan domain</h3></summary>
  <p><strong>Catatan:</strong> Membekali pembaca dengan protokol evaluasi akhir untuk memeriksa sendiri seluruh hasil pekerjaan pola dan barisan secara mandiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan empat langkah pemeriksaan mandiri pada setiap jawaban pola dan barisan sehingga bebas dari kesalahan indeks, domain, maupun hitung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: Uji substitusi n = 1, 2, 3 ke rumus akhir</li>
    <li>Langkah 2: Cek syarat domain (n &ge; 1, r &ne; 1, b &ne; 0, pembagi &ne; 0)</li>
    <li>Langkah 3: Cek estimasi kewajaran skala (apakah hasil terlalu kecil/besar)</li>
    <li>Langkah 4: Cek kesesuaian satuan dan permintaan soal (u<sub>n</sub> vs S<sub>n</sub>)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suatu jawaban dinyatakan terverifikasi apabila lulus empat pemeriksaan: kecocokan suku awal (n = 1, 2, 3), keabsahan domain rumus, kewajaran orde besaran hasil, dan kesesuaian dengan pertanyaan inti soal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Setelah memperoleh jawaban, masukkan n = 1 dan n = 2 ke rumus Anda dan cocokkan dengan soal. 2. Pastikan tidak ada pembagian nol atau n pecahan pada variabel cacah. 3. Bandingkan hasil dengan taksiran kasar (Bab 14). 4. Baca ulang kalimat pertanyaan terakhir soal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Seorang pelajar menurunkan rumus jumlah n bilangan ganjil sebagai n<sup>2</sup> + n &minus; 1. Uji n = 1 memberi 1 (cocok), namun uji n = 2 memberi 4 + 2 &minus; 1 = 5 (salah, seharusnya 1 + 3 = 4!). Rubrik langsung menangkap kesalahan rumus sebelum dipakai menghitung n = 50. Latihan: Gunakan rubrik 4 langkah untuk memeriksa klaim bahwa u<sub>10</sub> barisan geometri 4, 12, 36, ... adalah 4 &times; 3<sup>10</sup> = 236.196. Kunci: Uji n = 1 pada rumus 4 &times; 3<sup>n</sup> memberi 12 &ne; 4 (gagal Langkah 1!); eksponen seharusnya (n &minus; 1) sehingga u<sub>10</sub> = 4 &times; 3<sup>9</sup> = 78.732.</p>
  <h4>Batas Cakupan</h4>
  <p>Merupakan penutup seluruh Buku 38; tidak ada bab lanjutan setelah Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan kesadaran verifikasi dari Bab 10, 14, 15, dan 16 sebagai standar penutup Buku 38 sekaligus bekal memasuki Buku 39 (<i>Teka-teki Aritmatika</i>). Sumber: Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <i>Concrete Mathematics</i> (ed. ke-2), Addison-Wesley.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menguji rumus pada n = 1 (yang kebetulan sering cocok meskipun rumus salah) tanpa menguji n = 2 dan n = 3.</p>
  </details>

  <details>
  <summary><h3>F. Peta keputusan pemilihan strategi pola dan barisan</h3></summary>
  <p><strong>Catatan:</strong> Menyusun panduan keputusan cepat untuk memilih metode penyelesaian terbaik ketika menghadapi soal pola yang belum dikenali jenisnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menavigasi diagram keputusan berurutan dari ciri data soal menuju rumus atau strategi yang paling efisien.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap 1: Cek pengulangan/siklus &rarr; modul periode &amp; modulo (Bab 9, 11)</li>
    <li>Tahap 2: Cek selisih &Delta;u &amp; rasio r &rarr; aritmatika/geometri/bertingkat (Bab 2–5)</li>
    <li>Tahap 3: Cek paritas ganjil-genap &amp; struktur gambar/tabel (Bab 6–8, 12–13)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan strategi optimal mengikuti urutan eliminasi invarian: (1) periodisitas blok, (2) konstanta &Delta;u atau r, (3) konstanta &Delta;<sup>k</sup>u, (4) pemisahan indeks ganjil-genap, dan (5) eksplorasi kasus kecil n = 1..4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Amati apakah elemennya berupa simbol berulang atau angka. 2. Uji selisih berurutan dan rasio. 3. Jika belum konstan, buat selisih tingkat dua atau pisahkan suku ganjil-genap. 4. Jalankan rubrik Subbab 18.E.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menghadapi barisan 1, 5, 12, 22, 35, ...: bukan siklus, bukan aritmatika (&Delta;u = 4, 7, 10, 13), bukan geometri, namun &Delta;<sup>2</sup>u = 3, 3, 3 konstan! Maka langsung pilih strategi Bab 5 (bertingkat dua) &rarr; suku ke-6 = 35 + 16 = 51. Latihan: Tentukan strategi tercepat untuk mencari digit satuan 7<sup>2026</sup> dan jumlah 20 bilangan ganjil pertama. Kunci: Untuk 7<sup>2026</sup> gunakan siklus modulo 10 (Subbab 11.B, hasil 9); untuk jumlah 20 bilangan ganjil pertama gunakan sifat kuadrat (Subbab 12.A, hasil 20<sup>2</sup> = 400).</p>
  <h4>Batas Cakupan</h4>
  <p>Merupakan rangkuman navigasi metode untuk seluruh Buku 38; soal teka-teki logika non-barisan dilanjutkan di Buku 39.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penutup akhir Buku 38 sebelum pembaca melanjutkan ke Buku 39 (<i>Teka-teki Aritmatika</i>). Sumber: Kirk, D. (2023), <i>Contemporary Mathematics</i>, Bag. 3.10 Arithmetic Sequences, OpenStax (https://openstax.org/books/contemporary-mathematics/pages/3-10-arithmetic-sequences).</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan satu metode favorit (misal selalu memakai rumus aritmatika) pada semua soal tanpa melalui tahap identifikasi ciri data.</p>
  </details>

</details>
