<h1>Turunan dan Aturan Diferensiasi: Definisi, Aturan, Notasi, dan Pemeriksaan Hasil</h1>

<p><strong>Catatan:</strong> Batas: buku ini membangun turunan dari definisi limit, seluruh aturan diferensiasi fungsi satu peubah beserta notasinya, dan cara memeriksa kewajaran hasil turunan. Optimasi menjadi milik Buku 05, analisis kualitatif kurva menjadi milik Buku 06, diferensiasi implisit beserta fungsi invers menjadi milik Buku 07, dan hampiran linear serta teorema nilai rata-rata menjadi milik Buku 08. Keempat buku itu hanya dipratinjau di sini pada Bab 19.</p>

<h2>Daftar Bab Buku 04</h2>

<p><strong>Batas Cakupan:</strong> Buku “Turunan dan Aturan Diferensiasi” menguraikan 20 bab berikut: Bab 1 Definisi Turunan: Kemiringan Garis Singgung dan Laju Sesaat; Bab 2 Menghitung Turunan dari Definisi: Fungsi Pangkat dan Fungsi Akar; Bab 3 Aturan Penjumlahan, Aturan Hasil Kali, dan Aturan Rantai; Bab 4 Persamaan Garis Singgung dan Garis Normal Kurva; Bab 5 Aturan Hasil Bagi dan Turunan Fungsi Rasional; Bab 6 Turunan Fungsi Trigonometri, Eksponensial, dan Logaritma; Bab 7 Turunan Tingkat Tinggi dan Pola Turunan Berulang; Bab 8 Notasi Turunan, Satuan, dan Tafsiran Laju; Bab 9 Diferensiasi Logaritmik untuk Fungsi Berpangkat Peubah; Bab 10 Keterdiferensialan dan Kekontinuan: Turunan Sepihak; Bab 11 Titik Tak Terturunkan: Sudut Tajam dan Garis Singgung Tegak; Bab 12 Turunan Fungsi Sepotong dan Fungsi Nilai Mutlak; Bab 13 Turunan Kurva Parametrik; Bab 14 Laju Berkaitan pada Soal Geometri; Bab 15 Aturan Rantai Berlapis dan Strategi Memilih Aturan; Bab 16 Menyederhanakan Bentuk Sebelum Menurunkan; Bab 17 Pemeriksaan Kewajaran Hasil Turunan; Bab 18 Kesalahan Umum Aturan Diferensiasi dan Cara Menemukannya; Bab 19 Pratinjau Pemakaian Turunan: Optimasi, Kurva, Implisit, dan Hampiran; Bab 20 Studi Kasus Terpadu: Menurunkan Fungsi Majemuk dan Melaporkan Hasilnya. Kedua puluh bab itu seluruhnya menjadi cakupan buku ini. Buku lain dalam rumpun 01. Fondasi dan Kalkulus Diferensial — Buku 05 Aplikasi Turunan dalam Optimasi, Buku 06 Analisis Kualitatif Fungsi, Buku 07 Diferensiasi Implisit dan Fungsi Invers, Buku 08 Aproksimasi Linear dan Teorema Nilai Rata-Rata — membahas pokoknya masing-masing dan tidak diulang di sini. Buku 01 sampai Buku 03 pada rumpun yang sama memuat prasyarat yang dipakai, yaitu bentuk aljabar, grafik fungsi, limit, dan kekontinuan.</p>

<details>
<summary><h2>Bab 1: Definisi Turunan: Kemiringan Garis Singgung dan Laju Sesaat</h2></summary>

<p><strong>Catatan:</strong> Turunan diperkenalkan sebagai nilai limit hasil bagi beda hingga, yang sekaligus dibaca sebagai kemiringan garis singgung kurva pada satu titik dan sebagai laju perubahan sesaat sebuah besaran. Pembaca dilatih menyusun hasil bagi itu, mengambil limitnya pada satu titik, lalu memperluasnya menjadi fungsi turunan yang berlaku untuk banyak titik.</p>

  <details>
  <summary><h3>A. Kemiringan garis sekan dan hasil bagi beda hingga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun hasil bagi beda hingga sebuah fungsi pada dua titik, lalu membacanya sebagai kemiringan garis sekan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk hasil bagi (f(x + h) − f(x))/h</li>
    <li>Pembacaan hasil bagi sebagai kemiringan garis yang menghubungkan dua titik</li>
    <li>Contoh f(x) = x² yang memberi hasil bagi 2x + h</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Garis sekan adalah garis yang menghubungkan dua titik pada kurva. Kemiringannya disebut hasil bagi beda hingga, yaitu selisih nilai fungsi dibagi selisih masukannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih titik x dan tambahan h, lalu susun selisih nilai fungsinya, kemudian bagi dengan h, misalnya f(x) = x² memberi ((x + h)² − x²)/h = 2x + h.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada f(x) = x² dengan x = 1 dan h = 0,1 hasil baginya 2,1, yaitu kemiringan garis yang menghubungkan (1, 1) dan (1,1; 1,21). Latihan: susun hasil bagi beda hingga f(x) = x³ pada x = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan memakai hasil bagi ini sebagai titik tolak; penyederhanaan bentuk aljabarnya sudah dibahas pada Buku 01 Bab 23 dan tidak diulang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai bentuk aljabar Buku 01 Bab 7 dan menjadi dasar Subbab B sampai E. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.1 kemiringan garis sekan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung selisih nilai fungsi tetapi lupa membaginya dengan h, sehingga hasilnya bukan kemiringan.</p>

  </details>

  <details>
  <summary><h3>B. Definisi turunan pada satu titik sebagai limit hasil bagi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengambil limit hasil bagi beda hingga, lalu menyatakan hasilnya sebagai turunan pada satu titik beserta notasinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi f′(a) = lim h→0 (f(a + h) − f(a))/h</li>
    <li>Notasi f′(a), dy/dx di x = a, dan arti keduanya</li>
    <li>Contoh f(x) = x² di a = 1 yang memberi f′(1) = 2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan pada satu titik adalah nilai limit hasil bagi beda hingga ketika h menuju nol. Nilai itu menyatakan kemiringan garis singgung di titik tersebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun hasil bagi di titik a, lalu sederhanakan agar h tidak lagi menjadi pembagi, kemudian ambil limitnya, misalnya x² di a = 1 memberi limit 2 + h yang menuju 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = x² mempunyai f′(1) = 2 dan f′(3) = 6, sehingga rumus 2a berlaku untuk setiap titik a. Latihan: tentukan f′(2) untuk f(x) = x² + 1 dari definisi.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas definisi epsilon-delta; pengertian limit dipakai sebagaimana dibangun pada Buku 03, dan pembuktian formalnya menjadi bahan Buku 39.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai limit Buku 03 Bab 3 dan menjadi dasar Subbab C sampai E. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.1 definisi turunan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil limit dengan memasukkan h = 0 terlalu awal, sehingga muncul bentuk 0/0 yang tidak dapat diselesaikan.</p>

  </details>

  <details>
  <summary><h3>C. Turunan sebagai fungsi dan aturan turunannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperluas turunan di satu titik menjadi fungsi turunan yang berlaku untuk banyak titik, lalu menuliskan aturannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peralihan dari f′(a) ke f′(x) sebagai fungsi</li>
    <li>Penulisan hasil sebagai aturan yang berlaku untuk seluruh domain</li>
    <li>Contoh f(x) = x² yang memberi f′(x) = 2x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi turunan adalah fungsi yang memetakan setiap titik x ke nilai turunan di titik itu. Aturannya diperoleh dengan mengerjakan limit hasil bagi pada x yang dibiarkan sebagai lambang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kerjakan limit hasil bagi dengan x sebagai lambang, lalu sederhanakan, kemudian tuliskan aturannya, misalnya x² memberi 2x + h yang menuju 2x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = x² mempunyai f′(x) = 2x sehingga f′(−1) = −2 dan f′(0) = 0. Latihan: tentukan f′(x) untuk f(x) = 3x + 5 dari definisi.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya membangun turunan untuk fungsi sederhana; aturan umum yang mempercepat pekerjaan dibangun pada Bab 2 dan Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan menjadi bahan Subbab D. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §1.3 turunan sebagai fungsi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan f′(x) sebagai bilangan tunggal, sehingga turunan dianggap sama di semua titik.</p>

  </details>

  <details>
  <summary><h3>D. Garis singgung dan laju sesaat sebagai dua makna turunan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca turunan sebagai kemiringan garis singgung dan sebagai laju sesaat, lalu memindahkan satu tafsiran ke tafsiran lain pada satu soal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Makna geometri: kemiringan garis singgung di satu titik</li>
    <li>Makna kinematika: laju perubahan sesaat sebuah besaran</li>
    <li>Contoh benda jatuh dengan s(t) = 5t²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua makna turunan adalah dua cara membaca satu bilangan. Secara geometri nilainya adalah kemiringan garis singgung, dan secara kinematika nilainya adalah laju perubahan sesaat besaran yang diukur.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung turunannya, lalu pilih tafsiran yang sesuai dengan pertanyaan, kemudian nyatakan hasilnya beserta satuannya, misalnya s(t) = 5t² memberi s′(2) = 20 meter per detik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada s(t) = 5t² laju di t = 2 adalah 20 m/s, dan bilangan yang sama menyatakan kemiringan garis singgung kurva s di t = 2. Latihan: tafsirkan turunan A(r) = πr² di r = 3 dalam dua cara.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas percepatan sebagai turunan kedua secara rinci; turunan tingkat tinggi dibahas pada Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan menjadi bahan Bab 8. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.1 dua tafsiran turunan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut satuan kemiringan sebagai meter, padahal kemiringan tidak bersatuan atau bersatuan perbandingan.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: titik sudut tajam tempat kemiringan kiri dan kanan berbeda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan titik tempat turunan tidak ada karena kemiringan dari kiri dan kanan berbeda, lalu menjelaskan mengapa definisi limit tidak memberi nilai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh f(x) = |x| di titik asal</li>
    <li>Pemeriksaan hasil bagi dari kiri dan dari kanan yang berbeda</li>
    <li>Kesimpulan bahwa turunan tidak ada walaupun fungsinya kontinu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik sudut tajam adalah titik tempat kurva berbelok mendadak sehingga kemiringan dari kiri dan dari kanan berbeda. Pada titik itu limit hasil bagi tidak ada, sehingga turunannya tidak ada.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung hasil bagi dari kiri, lalu dari kanan, kemudian bandingkan keduanya, misalnya |x| memberi −1 dari kiri dan 1 dari kanan di titik asal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = |x| tidak terturunkan di 0 karena limit dua sisinya berbeda, sedangkan f(x) = x² terturunkan di 0 dengan limit 0 dari kedua sisi. Latihan: periksa keterturunan f(x) = |x − 2| di x = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya menunjukkan keadaan itu; penggolongan tuntas titik tak terturunkan dibahas pada Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 1 dan menjadi pintu masuk Bab 11. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.2 titik tempat turunan tidak ada.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan fungsi tidak kontinu karena turunannya tidak ada, padahal fungsi sudut tajam tetap kontinu.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Menghitung Turunan dari Definisi: Fungsi Pangkat dan Fungsi Akar</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengerjakan definisi limit pada keluarga fungsi yang hasil baginya dapat disederhanakan dengan aljabar. Pekerjaannya sekaligus menjadi latihan aljabar, karena setiap keluarga menuntut cara penyederhanaan yang berbeda sebelum limitnya dapat diambil.</p>

  <details>
  <summary><h3>A. Turunan fungsi pangkat bulat dari definisi limit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan fungsi pangkat bulat dari definisi dengan menguraikan selisih pangkat, lalu membaca pola hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penguraian (x + h)^n − x^n yang memuat suku h pada setiap bagiannya</li>
    <li>Pola hasil n x^{n−1} yang muncul dari definisi</li>
    <li>Contoh f(x) = x³ yang memberi f′(x) = 3x²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan pangkat menyatakan bahwa turunan x^n adalah n x^{n−1}. Dari definisi, hasil ini muncul karena penguraian selisih pangkat menyisakan satu suku yang memuat h pangkat satu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama uraikan (x + h)^n, lalu kurangkan x^n sehingga suku tanpa h hilang, kemudian bagi dengan h dan ambil limitnya, misalnya x³ memberi 3x² + 3xh + h² yang menuju 3x².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = x³ mempunyai f′(x) = 3x² sehingga f′(2) = 12, diperoleh langsung dari definisi tanpa memakai aturan pangkat. Latihan: turunkan f(x) = x⁴ dari definisi.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan memakai penguraian binomial secara langsung tanpa menurunkan teorema binomial; teorema itu dibahas pada Buku 01 dan tidak diulang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai penguraian aljabar Buku 01 Bab 6 dan menjadi dasar Subbab B sampai E. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.1 turunan fungsi pangkat dari definisi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus suku-suku yang masih memuat h sebelum membagi dengan h, sehingga hasilnya kehilangan suku yang seharusnya tersisa.</p>

  </details>

  <details>
  <summary><h3>B. Turunan fungsi akar kuadrat lewat perkalian sekawan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan fungsi akar kuadrat dari definisi dengan mengalikan pembilang dan penyebut dengan bentuk sekawannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perkalian sekawan √(x + h) + √x sebagai cara menghilangkan bentuk 0/0</li>
    <li>Hasil 1/(2√x) beserta batas domainnya</li>
    <li>Contoh f(x) = √x di x = 4 yang memberi turunan 1/4</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perkalian sekawan adalah cara mengalikan pembilang dan penyebut hasil bagi dengan bentuk yang sama tetapi berlawanan tanda, sehingga bentuk akar pada pembilang hilang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun hasil bagi, lalu kalikan dengan sekawannya, kemudian sederhanakan dan ambil limitnya, misalnya √x memberi 1/(√(x + h) + √x) yang menuju 1/(2√x).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = √x mempunyai f′(x) = 1/(2√x) sehingga f′(4) = 0,25, dan turunannya tidak terdefinisi di x = 0. Latihan: turunkan f(x) = √(x + 1) dari definisi.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas turunan fungsi akar berderajat lain dari definisi; pangkat pecahan ditangani pada Subbab C dengan cara yang lebih umum.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai perkalian sekawan Buku 01 Bab 8 dan menjadi dasar Subbab C. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §1.3 turunan akar kuadrat dari definisi.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan dengan sekawan pembilang tetapi lupa mengalikan penyebutnya, sehingga nilai hasil baginya berubah.</p>

  </details>

  <details>
  <summary><h3>C. Turunan pangkat pecahan dan pangkat negatif dari definisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan fungsi berpangkat pecahan dan berpangkat negatif dari definisi, lalu menjelaskan mengapa hasilnya berlaku pada domain yang lebih sempit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penulisan ulang pangkat pecahan sebagai akar dan pangkat negatif sebagai kebalikan</li>
    <li>Hasil umum n x^{n−1} yang tetap berlaku untuk pangkat pecahan dan negatif</li>
    <li>Contoh x^{1/2} dan x^{−1} beserta domain turunannya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pangkat pecahan dan pangkat negatif adalah bentuk lain dari fungsi pangkat, sehingga aturan n x^{n−1} tetap berlaku. Domain turunannya dapat lebih sempit, misalnya pada x = 0 untuk pangkat setengah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tulis ulang fungsinya dalam bentuk pangkat, lalu terapkan aturan pangkat dengan hati-hati pada batas domain, kemudian periksa titik yang hilang, misalnya x^{1/2} memberi (1/2)x^{−1/2}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = x^{1/3} mempunyai f′(x) = (1/3)x^{−2/3} yang tidak terdefinisi di x = 0, dan f(x) = 1/x mempunyai f′(x) = −1/x². Latihan: turunkan f(x) = x^{3/2} dan sebutkan domain turunannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membuktikan aturan pangkat untuk pangkat tak rasional; bukti umumnya memakai logaritma dan dibahas pada Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai aturan pangkat Subbab A dan menjadi bahan Bab 9. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.2 aturan pangkat untuk pangkat pecahan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai aturan pangkat tanpa memeriksa domain, sehingga turunan dihitung di titik yang sebenarnya tidak termasuk domain.</p>

  </details>

  <details>
  <summary><h3>D. Turunan fungsi kebalikan satu per x dari definisi limit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan f(x) = 1/x dari definisi dengan menyatukan penyebut, lalu menjelaskan bentuk hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyatuan penyebut sebagai cara menyederhanakan hasil bagi</li>
    <li>Hasil −1/x² yang selalu negatif</li>
    <li>Contoh f(x) = 1/x di x = 2 yang memberi turunan −0,25</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi kebalikan adalah fungsi berbentuk 1/x. Turunannya diperoleh dengan menyatukan penyebut hasil bagi lebih dahulu, sehingga bentuk 0/0 dapat dihilangkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun hasil bagi 1/(x + h) − 1/x, lalu satukan penyebutnya, kemudian sederhanakan dan ambil limitnya, misalnya hasilnya −1/(x(x + h)) yang menuju −1/x².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = 1/x mempunyai f′(x) = −1/x² sehingga f′(2) = −0,25, dan nilainya selalu negatif pada kedua penggal domainnya. Latihan: turunkan f(x) = 1/(x + 1) dari definisi.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengulang penggolongan titik terlarang yang sudah dibahas pada Buku 06; di sini yang dibahas hanya bentuk turunannya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan menjadi bahan pemeriksaan Bab 17. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.1 turunan 1/x dari definisi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatukan penyebut tanpa mengubah pembilangnya, sehingga hasil baginya tidak lagi bernilai sama.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: pangkat pecahan yang domainnya menyempit di titik nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan fungsi berpangkat pecahan yang turunannya tidak terdefinisi di titik asal walaupun fungsinya terdefinisi, lalu menjelaskan sebabnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh x^{1/3} yang turunannya memuat x^{−2/3}</li>
    <li>Sebabnya: garis singgung tegak di titik asal</li>
    <li>Perbandingan dengan x^{2/3} yang turunannya juga bermasalah di nol</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penyempitan domain turunan terjadi ketika pangkat pada turunan menjadi negatif. Pada keadaan itu turunannya tidak terdefinisi di nol, walaupun fungsi aslinya terdefinisi di sana.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama turunkan dengan aturan pangkat, lalu periksa pangkat pada hasilnya, kemudian tentukan titik yang hilang, misalnya x^{1/3} memberi pangkat −2/3 yang tidak terdefinisi di 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = x^{1/3} mempunyai turunan yang tidak terdefinisi di 0 dan grafiknya bergaris singgung tegak di sana, sedangkan f(x) = x² terturunkan di semua titik. Latihan: periksa domain turunan f(x) = x^{1/4}.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berhenti pada penetapan penyempitan; penggolongan bentuk titik tak terturunkan dibahas pada Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 2 dan menyambung Bab 1 Subbab E dengan Bab 11. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.2 domain turunan pangkat pecahan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan fungsi tidak terdefinisi di nol karena turunannya tidak ada, padahal fungsinya tetap terdefinisi di sana.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Aturan Penjumlahan, Aturan Hasil Kali, dan Aturan Rantai</h2></summary>

<p><strong>Catatan:</strong> Bab ini memasang tiga aturan yang mengubah pekerjaan menurunkan dari pengerjaan limit menjadi pengerjaan aljabar. Ketiganya dipakai berulang pada seluruh buku lain, sehingga kesalahan kecil di sini akan menjalar ke banyak tempat.</p>

  <details>
  <summary><h3>A. Aturan jumlah, selisih, dan kelipatan konstan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan penjumlahan, selisih, dan kelipatan konstan fungsi dengan memakai aturan linearitas, lalu menjelaskan mengapa aturan itu berlaku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan (f + g)′ = f′ + g′ dan (c f)′ = c f′</li>
    <li>Alasan: limit jumlah sama dengan jumlah limit</li>
    <li>Contoh y = 3x² − 5x + 7 yang memberi 6x − 5</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan linearitas menyatakan bahwa turunan penjumlahan adalah penjumlahan turunan, dan turunan kelipatan konstan adalah kelipatan turunannya. Suku tetapan turunannya nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama turunkan setiap suku secara terpisah, lalu jumlahkan hasilnya, kemudian periksa suku tetapan, misalnya 3x² − 5x + 7 memberi 6x − 5 + 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y = 3x² − 5x + 7 mempunyai y′ = 6x − 5 sehingga di x = 2 nilainya 7. Latihan: turunkan y = 4x³ + 2x − 9.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan memakai aturan ini sebagai alat; pembuktiannya melalui hukum limit sudah dibahas pada Buku 03 Bab 11 dan tidak diulang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai aturan pangkat Bab 2 Subbab A dan menjadi dasar Subbab B sampai E. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.1 aturan jumlah dan kelipatan konstan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan suku tetapan sebagai bilangan yang tetap ada, sehingga hasilnya memuat tetapan yang seharusnya hilang.</p>

  </details>

  <details>
  <summary><h3>B. Aturan hasil kali dua fungsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan hasil kali dua fungsi dengan aturan hasil kali, lalu memeriksa hasilnya pada satu titik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk (f g)′ = f′ g + f g′</li>
    <li>Pemeriksaan hasil melalui nilai di satu titik</li>
    <li>Contoh y = x² sin x yang memberi 2x sin x + x² cos x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan hasil kali menyatakan bahwa turunan hasil kali dua fungsi memuat dua suku, yaitu turunan fungsi pertama dikali fungsi kedua ditambah fungsi pertama dikali turunan fungsi kedua.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tandai kedua faktornya, lalu turunkan masing-masing secara bergantian, kemudian jumlahkan kedua hasilnya, misalnya x² sin x memberi 2x sin x + x² cos x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y = x² sin x mempunyai y′(π/2) = 2(π/2)(1) + (π²/4)(0) = π ≈ 3,1416. Latihan: turunkan y = (x + 1)(x² + 3).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan memakai aturan hasil kali sebagai aturan yang harus dihafal; pembuktiannya melalui definisi limit tidak dituntut di sini, dan asal-usulnya menjadi bahan Buku 39.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi bahan Subbab C. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.3 aturan hasil kali.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan hasil kali sebagai hasil kali turunan, sehingga dua suku silang hilang seluruhnya.</p>

  </details>

  <details>
  <summary><h3>C. Mengapa aturan hasil kali memuat dua suku</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan asal dua suku pada aturan hasil kali melalui pembacaan perubahan, lalu memakai penjelasan itu untuk mengingat aturannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembacaan perubahan luas persegi panjang sebagai penjelas dua suku</li>
    <li>Suku silang yang menjadi sangat kecil sehingga terbuang</li>
    <li>Contoh luas A(x) = x · x yang memberi 2x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua suku pada aturan hasil kali berasal dari dua cara sebuah perkalian dapat berubah: faktor pertama berubah, atau faktor kedua berubah. Kedua perubahan itu terjadi bersama dan masing-masing menyumbang satu suku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama bayangkan hasil kali sebagai luas, lalu periksa perubahan akibat tiap faktor, kemudian jumlahkan kedua sumbangan itu, misalnya x · x memberi x + x = 2x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada A = x · x perubahan akibat faktor pertama adalah dx · x dan akibat faktor kedua x · dx, sehingga jumlahnya 2x dx. Latihan: jelaskan dua suku pada turunan x³ sin x dengan cara yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya memberi penjelasan pengingat; pembuktian formal melalui limit tidak dituntut di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan menjadi penguat hafalan aturan. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §1.4 penjelasan aturan hasil kali.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghafal aturan tanpa memahami asalnya, sehingga salah satu suku sering tertukar urutannya.</p>

  </details>

  <details>
  <summary><h3>D. Aturan rantai untuk fungsi komposisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan fungsi komposisi dengan aturan rantai, lalu menunjukkan lapisan yang diturunkan secara berurutan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk (f ∘ g)′ = f′(g(x)) · g′(x)</li>
    <li>Penurunan lapisan luar yang masih memuat fungsi dalam</li>
    <li>Contoh y = (3x² + 1)^5 yang memberi 30x(3x² + 1)^4</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan rantai menyatakan bahwa turunan komposisi adalah turunan lapisan luar yang dihitung pada lapisan dalam, dikalikan turunan lapisan dalamnya. Banyaknya faktor sama dengan banyaknya lapisan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tandai lapisan luar dan dalamnya, lalu turunkan lapisan luar sambil menahan isinya, kemudian kalikan dengan turunan lapisan dalam, misalnya (3x² + 1)^5 memberi 5(3x² + 1)^4 · 6x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y = (3x² + 1)^5 mempunyai y′(1) = 30 · 4⁴ = 7680. Latihan: turunkan y = (x³ − 2x)^4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menurunkan bukti aturan rantai; bukti itu memerlukan kehati-hatian pada pembagian oleh nol dan menjadi bahan Buku 39, sedangkan di sini aturan dipakai sebagai alat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi bahan Bab 15. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.4 aturan rantai.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan lapisan luar tanpa mengalikannya dengan turunan lapisan dalam, sehingga hasilnya kehilangan faktor terpenting.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: komposisi yang fungsi luarnya tidak terturunkan pada titik bayangannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan komposisi yang aturan rantainya gagal karena lapisan luarnya tidak terturunkan di titik yang dipakai, lalu menjelaskan sebabnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh komposisi dengan lapisan luar berupa nilai mutlak</li>
    <li>Titik bayangan tempat lapisan luar tidak terturunkan</li>
    <li>Perbandingan dengan komposisi yang lapisan luarnya terturunkan di semua titik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik bayangan adalah nilai yang masuk ke lapisan luar setelah lapisan dalam dihitung. Bila lapisan luar tidak terturunkan di titik itu, aturan rantai tidak dapat dipakai di sana walaupun lapisan dalamnya terturunkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan lapisan luarnya, lalu periksa titik tempat lapisan itu tidak terturunkan, kemudian periksa apakah lapisan dalam menghasilkan titik itu, misalnya |x² − 1| gagal di x = ±1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y = |x² − 1| tidak terturunkan di x = ±1 karena lapisan luar |u| tidak terturunkan di u = 0. Latihan: periksa titik tempat y = √(x² − 4) tidak terturunkan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berhenti pada penunjukan titik; penggolongan tuntas titik tak terturunkan dibahas pada Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 3 dan menyiapkan Bab 15. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.4 keterbatasan aturan rantai.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai aturan rantai tanpa memeriksa lapisan luar, sehingga turunan dihitung di titik yang sebenarnya tidak ada.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Persamaan Garis Singgung dan Garis Normal Kurva</h2></summary>

<p><strong>Catatan:</strong> Bab ini memakai turunan untuk menyusun persamaan garis yang menyentuh kurva di satu titik, beserta garis yang tegak lurus terhadapnya. Kemampuan ini menjadi alat pemeriksaan pada banyak bab lain, karena garis singgung memperlihatkan arah kurva secara tepat di satu titik.</p>

  <details>
  <summary><h3>A. Menyusun persamaan garis singgung pada satu titik kurva</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun persamaan garis singgung kurva di satu titik dengan memakai turunan sebagai kemiringannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk y − b = m(x − a) dengan m = f′(a)</li>
    <li>Urutan kerja: titik singgung, kemiringan, persamaan garis</li>
    <li>Contoh y = x² di titik (2, 4) yang memberi y = 4x − 4</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Garis singgung adalah garis yang menyentuh kurva di satu titik dengan arah yang sama seperti kurva di titik itu. Persamaannya disusun dari titik singgung dan kemiringan yang diberikan turunan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pastikan titik singgung terletak pada kurva, lalu hitung kemiringannya dengan turunan, kemudian susun persamaannya, misalnya x² di (2, 4) memberi m = 4 dan y = 4x − 4.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada y = x² garis singgung di (2, 4) adalah y = 4x − 4, yang memotong sumbu x di x = 1. Latihan: tentukan garis singgung y = x³ di titik (1, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya memakai bentuk persamaan garis lurus yang sudah dibahas pada Buku 01 Bab 19 dan tidak mengulang penurunannya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai turunan Bab 2 dan menjadi dasar Subbab B sampai E. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.1 persamaan garis singgung.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai titik singgung yang tidak terletak pada kurva, sehingga garis yang diperoleh bukan garis singgung.</p>

  </details>

  <details>
  <summary><h3>B. Garis normal sebagai garis yang tegak lurus garis singgung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun persamaan garis normal dari kemiringan garis singgung, lalu memeriksa ketegaklurusannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan kemiringan: m_normal = −1/m_singgung</li>
    <li>Pemeriksaan ketegaklurusan melalui hasil kali kemiringan −1</li>
    <li>Contoh garis normal y = x² di (2, 4)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Garis normal adalah garis yang tegak lurus terhadap garis singgung di titik singgung. Kemiringannya adalah kebalikan berlawanan tanda dari kemiringan garis singgung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung kemiringan garis singgung, lalu ambil kebalikan berlawanan tandanya, kemudian susun persamaannya, misalnya m = 4 memberi m_normal = −0,25.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada y = x² di (2, 4) garis normalnya y = −0,25x + 4,5, dan hasil kali kedua kemiringan 4 · (−0,25) = −1. Latihan: tentukan garis normal y = x³ di (1, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas garis normal di titik dengan garis singgung tegak; keadaan itu dibahas pada Subbab E.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi bahan Subbab C. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §1.5 garis normal.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil kebalikan tanpa mengubah tandanya, sehingga garisnya tidak tegak lurus melainkan hanya berbeda kemiringan.</p>

  </details>

  <details>
  <summary><h3>C. Garis singgung mendatar dan titik tempat turunan bernilai nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan titik dengan garis singgung mendatar dengan menyelesaikan f′(x) = 0, lalu menuliskan persamaannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat f′(x) = 0 sebagai penanda garis singgung mendatar</li>
    <li>Penulisan persamaan y = f(a) untuk garis mendatar</li>
    <li>Contoh y = x² − 4x + 1 yang bergaris singgung mendatar di x = 2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Garis singgung mendatar adalah garis singgung yang sejajar sumbu x, sehingga kemiringannya nol. Titiknya diperoleh dari penyelesaian f′(x) = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama turunkan fungsinya, lalu selesaikan f′(x) = 0, kemudian hitung nilai fungsinya di titik itu, misalnya x² − 4x + 1 memberi x = 2 dan y = −3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y = x² − 4x + 1 mempunyai garis singgung mendatar y = −3 di titik (2, −3). Latihan: tentukan garis singgung mendatar y = x³ − 3x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya menetapkan titik dengan garis singgung mendatar; penggolongan titik itu sebagai puncak atau lembah menjadi isi Buku 06 Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi bahan pemeriksaan Bab 17. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.2 garis singgung mendatar.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan titik dengan f′ = 0 selalu puncak atau lembah, padahal titik itu dapat berupa titik landai.</p>

  </details>

  <details>
  <summary><h3>D. Garis singgung yang ditarik dari satu titik di luar kurva</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan titik singgung pada kurva bila garis singgungnya harus melalui sebuah titik di luar kurva, lalu menyusun persamaannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penetapan titik singgung sebagai bilangan yang dicari</li>
    <li>Penyusunan persamaan dari syarat bahwa titik luar terletak pada garis</li>
    <li>Contoh garis singgung y = x² yang melalui titik (0, −1)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik singgung dari luar kurva adalah titik pada kurva yang garis singgungnya melewati titik di luar kurva. Titik itu dicari dengan menyusun persamaan garis singgung umum, lalu memasukkan titik luarnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tulis garis singgung umum di titik a, lalu masukkan koordinat titik luar, kemudian selesaikan persamaan untuk a, misalnya y = x² dengan titik luar (0, −1) memberi a = ±1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: garis singgung y = x² yang melalui (0, −1) menyentuh kurva di (1, 1) dan (−1, 1), dengan persamaan y = 2x − 1 dan y = −2x − 1. Latihan: tentukan garis singgung y = x² yang melalui (3, 5).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berbatas pada kurva yang dapat diturunkan langsung; kurva implisit ditangani dengan cara serupa dan dibahas pada Buku 07.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi bahan latihan Bab 20. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.1 garis singgung dari titik luar.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai titik luar sebagai titik singgung, sehingga garisnya tidak menyinggung kurva di mana pun.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: titik singgung yang garis singgungnya tidak tunggal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan titik pada kurva yang mempunyai lebih dari satu garis singgung, lalu menjelaskan sebabnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh titik pada kurva yang dilewati dua kali</li>
    <li>Perbedaan garis singgung di satu titik dan garis singgung dari satu titik luar</li>
    <li>Contoh kurva dengan titik potong diri</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Garis singgung tidak tunggal terjadi pada titik yang dilewati kurva lebih dari sekali, sehingga di titik itu terdapat beberapa arah. Keadaan itu berbeda dari satu titik luar yang hanya menjadi tempat asal beberapa garis singgung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa apakah kurva melewati titik itu lebih dari sekali, lalu hitung kemiringan pada setiap lintasan, kemudian tuliskan semua garis singgungnya, misalnya kurva dengan titik potong diri di titik asal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kurva yang dibentuk dari dua cabang yang berpotongan di satu titik mempunyai dua garis singgung di titik itu, sedangkan parabola hanya mempunyai satu garis singgung di setiap titiknya. Latihan: jelaskan perbedaan kedua keadaan itu dengan satu contoh masing-masing.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berhenti pada satu contoh; penggolongan bentuk titik potong diri dibahas pada Buku 07 Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 4 dan menjadi peringatan bagi Bab 20. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §1.5 garis singgung pada titik potong diri.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan kurva bukan fungsi karena satu titik mempunyai dua garis singgung, padahal itu hanya menandakan titik potong diri.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Aturan Hasil Bagi dan Turunan Fungsi Rasional</h2></summary>

<p><strong>Catatan:</strong> Bab ini menambahkan aturan terakhir yang diperlukan sebelum seluruh aturan dasar lengkap, yaitu aturan hasil bagi. Kesulitan utamanya bukan pada bentuk aturannya, melainkan pada penandaan pembilang dan penyebut serta tanda kurang yang mudah tertukar.</p>

  <details>
  <summary><h3>A. Aturan hasil bagi dua fungsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan hasil bagi dua fungsi dengan aturan hasil bagi, lalu memeriksa urutan sukunya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk (f/g)′ = (f′ g − f g′)/g²</li>
    <li>Urutan suku yang tidak boleh dibalik karena memengaruhi tanda</li>
    <li>Contoh y = (3x² + 1)/(x − 2) di x = 3 yang memberi −3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan hasil bagi menyatakan bahwa turunan hasil bagi memuat pembilang f′g − fg′ dan penyebut g². Urutan suku pada pembilang menentukan tanda hasilnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tandai pembilang dan penyebut, lalu hitung turunan masing-masing, kemudian susun pembilang barunya, misalnya (3x² + 1)/(x − 2) memberi ((6x)(x − 2) − (3x² + 1)(1))/(x − 2)².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y = (3x² + 1)/(x − 2) mempunyai y′(3) = (18 · 1 − 28)/1 = −3. Latihan: turunkan y = (x + 1)/(x − 1) dan hitung nilainya di x = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan memakai aturan hasil bagi sebagai aturan hafalan; pembuktiannya melalui definisi limit tidak dituntut dan menjadi bahan Buku 39.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai aturan hasil kali Bab 3 Subbab B sebagai pembanding dan menjadi dasar Subbab B sampai E. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.2 aturan hasil bagi.</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik urutan suku pembilang, sehingga tanda hasil turunannya selalu berlawanan dengan yang seharusnya.</p>

  </details>

  <details>
  <summary><h3>B. Menurunkan fungsi rasional langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan fungsi rasional secara bertahap, mulai dari penandaan bagian sampai penyederhanaan hasil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan empat langkah: tandai, turunkan, susun, sederhanakan</li>
    <li>Pemeriksaan tanda dan derajat pembilang hasil</li>
    <li>Contoh y = (x² + 1)/(x + 1)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi rasional adalah hasil bagi dua polinomial. Penurunannya memakai aturan hasil bagi, lalu hasilnya disederhanakan tanpa mengubah nilainya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tandai pembilang dan penyebut, lalu turunkan keduanya, kemudian susun pembilang baru dan sederhanakan, misalnya (x² + 1)/(x + 1) memberi (x² + 2x − 1)/(x + 1)².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y = (x² + 1)/(x + 1) mempunyai y′(1) = (1 + 2 − 1)/4 = 0,5. Latihan: turunkan y = (x² − 4)/(x + 2) dan jelaskan hasilnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penyederhanaan yang mengubah domain fungsi; keadaan itu sudah dibahas pada Buku 06 Bab 14 dan tidak diulang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi bahan Subbab C. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.3 turunan fungsi rasional.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyederhanakan hasil dengan membagi pembilang dan penyebut tanpa memfaktorkan lebih dahulu, sehingga bentuknya tidak lagi setara.</p>

  </details>

  <details>
  <summary><h3>C. Menyederhanakan fungsi rasional sebelum dan sesudah diturunkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan hasil penurunan sebelum dan sesudah penyederhanaan, lalu menjelaskan kapan urutan itu menguntungkan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyederhanaan lebih dahulu ketika ada faktor sekutu</li>
    <li>Penyederhanaan sesudah penurunan ketika pembilang atau penyebut berupa hasil kali</li>
    <li>Contoh y = (x² − 1)/(x − 1) yang menyederhana menjadi x + 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penyederhanaan sebelum penurunan menghilangkan faktor sekutu sehingga aturan yang dipakai menjadi lebih sederhana. Penyederhanaan sesudah penurunan dipakai ketika faktor sekutu baru muncul pada hasil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa apakah ada faktor sekutu, lalu pilih urutan penyederhanaan, kemudian periksa hasilnya pada satu titik, misalnya (x² − 1)/(x − 1) menjadi x + 1 dengan turunan 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y = (x² − 1)/(x − 1) sama dengan x + 1 untuk x ≠ 1, sehingga turunannya 1 di mana pun kecuali di x = 1. Latihan: bandingkan kedua urutan untuk y = (x² − 9)/(x − 3).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas hilangnya titik terlarang setelah penyederhanaan; keadaan itu sudah dibahas pada Buku 06 Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan menjadi bahan pemeriksaan Bab 17. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §1.6 penyederhanaan sebelum penurunan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyederhanakan dengan menghapus faktor sekutu lalu melupakan titik yang hilang dari domain.</p>

  </details>

  <details>
  <summary><h3>D. Hasil bagi yang pembilang atau penyebutnya berupa komposisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan hasil bagi yang salah satu bagiannya berupa komposisi, lalu menyusun urutan aturan yang dipakai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggabungan aturan hasil bagi dengan aturan rantai</li>
    <li>Urutan kerja: bagian dalam, bagian luar, lalu aturan hasil bagi</li>
    <li>Contoh y = √(x² + 1)/(x + 2)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil bagi berkemposisi adalah hasil bagi yang pembilang atau penyebutnya memuat fungsi komposisi. Penurunannya menuntut aturan rantai di dalam aturan hasil bagi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama turunkan pembilangnya dengan aturan rantai, lalu turunkan penyebutnya, kemudian susun aturan hasil bagi, misalnya √(x² + 1) memberi x/√(x² + 1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y = √(x² + 1)/(x + 2) mempunyai pembilang baru x(x + 2)/√(x² + 1) − √(x² + 1). Latihan: turunkan y = (x + 1)/√(x − 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berbatas pada dua lapisan; hasil bagi dengan komposisi tiga lapis dikerjakan dengan pola yang sama pada Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 3 Subbab D dan menjadi bahan Bab 15. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.4 hasil bagi dengan komposisi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan pembilang komposisi tanpa aturan rantai, sehingga hasilnya kehilangan faktor turunan bagian dalamnya.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: titik lubang terhapuskan pada grafik fungsi rasional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa penyederhanaan fungsi rasional menghapus satu titik dari domain, lalu menjelaskan akibatnya pada turunan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh y = (x² − 1)/(x − 1) yang tidak terdefinisi di x = 1</li>
    <li>Turunan bentuk sederhana yang tetap berlaku di semua titik kecuali titik itu</li>
    <li>Perbedaan nilai fungsi dan nilai batas di titik lubang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik lubang adalah titik yang hilang dari domain setelah penyederhanaan, walaupun batas fungsinya di titik itu berhingga. Turunan bentuk sederhana berlaku di semua titik lain, tetapi tidak di titik lubang itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama catat titik yang membuat penyebut nol sebelum penyederhanaan, lalu sederhanakan, kemudian periksa turunan di titik itu, misalnya (x² − 1)/(x − 1) mempunyai lubang di x = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y = (x² − 1)/(x − 1) berbentuk garis y = x + 1 dengan lubang di (1, 2), sehingga turunannya 1 di semua x ≠ 1. Latihan: periksa titik lubang pada y = (x² − 4)/(x − 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berhenti pada pengenalan keadaan itu; penggambarannya dibahas pada Buku 06 Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 5 dan menegaskan bahwa penyederhanaan tidak mengubah domain asal. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §1.6 titik lubang pada fungsi rasional.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan turunan berlaku di titik lubang karena bentuk sederhananya terdefinisi di sana.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Turunan Fungsi Trigonometri, Eksponensial, dan Logaritma</h2></summary>

<p><strong>Catatan:</strong> Bab ini melengkapi aturan turunan untuk keluarga fungsi transenden. Dua hal perlu diperhatikan lebih dari biasa: kewajiban memakai radian pada fungsi trigonometri, dan munculnya faktor tambahan pada turunan logaritma berbasis selain e.</p>

  <details>
  <summary><h3>A. Turunan sinus dan cosinus serta kewajiban memakai radian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan sinus dan cosinus, lalu menjelaskan mengapa sudut wajib dinyatakan dalam radian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil (sin x)′ = cos x dan (cos x)′ = −sin x</li>
    <li>Alasan radian: limit sin h/h bernilai 1 hanya dalam radian</li>
    <li>Contoh y = sin x di x = 0 yang memberi turunan 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan sinus adalah cosinus dan turunan cosinus adalah sinus negatif, asalkan sudutnya dinyatakan dalam radian. Bila sudut dinyatakan dalam derajat, hasilnya memperoleh faktor tambahan π/180.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pastikan sudut dalam radian, lalu turunkan dengan aturan yang sesuai, kemudian kalikan dengan turunan sudutnya bila sudutnya bukan x, misalnya sin(3x) memberi 3 cos(3x).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y = sin x mempunyai y′(0) = 1, sedangkan y = sin(2x) mempunyai y′(0) = 2. Latihan: turunkan y = cos(5x) dan hitung nilainya di x = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengulang limit trigonometri khusus yang sudah dibahas pada Buku 03 Bab 7; di sini hasil itu dipakai sebagai alasan kewajiban radian.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai limit trigonometri Buku 03 Bab 7 dan menjadi dasar Subbab B sampai E. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.5 turunan sinus dan cosinus.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan sin x sebagai cos x pada sudut derajat tanpa faktor π/180, sehingga hasilnya terlalu besar.</p>

  </details>

  <details>
  <summary><h3>B. Turunan tangen dan fungsi trigonometri lainnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan tangen, sekan, dan kotangen dengan memakai aturan hasil bagi, lalu menyebutkan bentuk bakunya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil (tan x)′ = sec² x</li>
    <li>Hasil (sec x)′ = sec x tan x</li>
    <li>Contoh y = tan x di x = π/4 yang memberi turunan 2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan tangen dan fungsi trigonometri lainnya diperoleh dari aturan hasil bagi atau aturan rantai. Bentuk bakunya dinyatakan dengan sekan dan tangen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tulis fungsinya sebagai hasil bagi sinus dan cosinus, lalu turunkan dengan aturan hasil bagi, kemudian sederhanakan ke bentuk baku, misalnya tan x = sin x/cos x memberi sec² x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y = tan x mempunyai y′(π/4) = sec²(π/4) = 2, dan y = sec x mempunyai y′ = sec x tan x. Latihan: turunkan y = cot x dan nyatakan dalam cosecan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menurunkan setiap fungsi trigonometri dari definisi; bentuk baku dipakai sebagai hasil akhir dan penurunannya lewat aturan hasil bagi cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai aturan hasil bagi Bab 5 dan menjadi bahan Subbab C. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.5 turunan tangen dan sekan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan turunan tan x sebagai sec x, sehingga pangkat duanya hilang.</p>

  </details>

  <details>
  <summary><h3>C. Turunan fungsi eksponensial basis e dan basis a</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan fungsi eksponensial berbasis e dan berbasis lain, lalu menjelaskan asal faktor tambahan pada basis selain e.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil (e^x)′ = e^x yang tidak berubah bentuk</li>
    <li>Hasil (a^x)′ = a^x ln a dengan faktor tambahan</li>
    <li>Contoh y = 2^x di x = 1 yang memberi 2 ln 2 ≈ 1,3863</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan e^x sama dengan fungsinya sendiri. Untuk basis lain, turunannya memperoleh faktor ln a karena basis itu dapat ditulis sebagai e^{x ln a}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tulis basisnya sebagai pangkat e bila perlu, lalu turunkan dengan aturan rantai, kemudian periksa faktornya, misalnya 2^x = e^{x ln 2} memberi 2^x ln 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y = 2^x mempunyai y′(1) = 2 ln 2 ≈ 1,3863, sedangkan y = e^x mempunyai y′(1) = e ≈ 2,7183. Latihan: turunkan y = 3^x dan hitung nilainya di x = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bilangan e sebagai limit; pengertiannya sudah dibahas pada Buku 01 dan hanya dipakai di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai aturan rantai Bab 3 dan menjadi bahan Subbab D. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.5 turunan fungsi eksponensial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan a^x sebagai a^x tanpa faktor ln a, sehingga hasilnya hanya benar untuk basis e.</p>

  </details>

  <details>
  <summary><h3>D. Turunan logaritma alami dan logaritma berbasis a</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan logaritma natural dan logaritma berbasis lain, lalu menjelaskan peran nilai mutlak pada hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil (ln x)′ = 1/x untuk x > 0</li>
    <li>Hasil (log_a x)′ = 1/(x ln a)</li>
    <li>Contoh y = ln(3x) yang memberi turunan 1/x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan logaritma natural adalah 1/x pada domain positifnya. Untuk logaritma berbasis lain, hasilnya memperoleh pembagi ln a.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pastikan domainnya positif, lalu turunkan dengan aturan yang sesuai, kemudian kalikan dengan turunan isinya bila argumennya bukan x, misalnya ln(3x) memberi 3/(3x) = 1/x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y = ln(3x) mempunyai y′ = 1/x, sedangkan y = log₁₀ x mempunyai y′ = 1/(x ln 10). Latihan: turunkan y = ln(x² + 1) dan hitung nilainya di x = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas logaritma dari bilangan negatif; seluruh pemakaian dibatasi pada domain positif sebagaimana dibangun pada Buku 01.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai aturan rantai Bab 3 dan menjadi bahan Bab 9. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §2.4 turunan logaritma.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan log_a x sebagai 1/x tanpa pembagi ln a, sehingga hasilnya hanya benar untuk logaritma natural.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: turunan fungsi trigonometri yang memuat nilai mutlak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan fungsi trigonometri yang dibungkus nilai mutlak, lalu menunjukkan titik tempat turunannya tidak ada.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh y = |sin x| di titik x = 0 dan x = π</li>
    <li>Titik tempat lapisan luar tidak terturunkan</li>
    <li>Perbandingan dengan y = sin|x| yang berbeda titik bermasalahnya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi trigonometri bermuatan nilai mutlak adalah komposisi dengan lapisan luar berupa nilai mutlak. Turunannya ada di hampir semua titik, kecuali di titik tempat isinya nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan titik tempat isi nilai mutlak nol, lalu turunkan per penggal, kemudian periksa titik sambungnya, misalnya |sin x| tidak terturunkan di x = kπ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y = |sin x| tidak terturunkan di x = 0 dan x = π, sedangkan y = sin|x| tidak terturunkan hanya di x = 0 karena lapisan dalamnya yang bermasalah. Latihan: periksa titik tak terturunkan y = |cos x| pada [0, 2π].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berhenti pada penunjukan titik; penggolongan tuntasnya dibahas pada Bab 11 dan Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 6 dan menyiapkan Bab 12. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.5 komposisi dengan nilai mutlak.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan |sin x| sebagai cos x di semua titik, padahal di titik nol isinya turunannya tidak ada.</p>

  </details>

</details>
