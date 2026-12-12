<h1>Turunan dan Aturan Diferensiasi: Definisi, Aturan, Notasi, dan Pemeriksaan Hasil</h1>

<p><strong>Catatan:</strong> Batas: buku ini membangun turunan dari definisi limit, seluruh aturan diferensiasi fungsi satu peubah beserta notasinya, dan cara memeriksa kewajaran hasil turunan. Optimasi menjadi milik Buku 05, analisis kualitatif kurva menjadi milik Buku 06, diferensiasi implisit beserta fungsi invers menjadi milik Buku 07, dan hampiran linear serta teorema nilai rata-rata menjadi milik Buku 08. Keempat buku itu hanya dipratinjau di sini pada Bab 19.</p>

<h2>Daftar Bab Buku 04</h2>

<p><strong>Batas Cakupan:</strong> Buku “Turunan dan Aturan Diferensiasi” menguraikan 20 bab berikut: Bab 1 Definisi Turunan: Kemiringan Garis Singgung dan Laju Sesaat; Bab 2 Menghitung Turunan dari Definisi: Fungsi Pangkat dan Fungsi Akar; Bab 3 Aturan Penjumlahan, Aturan Hasil Kali, dan Aturan Rantai; Bab 4 Persamaan Garis Singgung dan Garis Normal Kurva; Bab 5 Aturan Hasil Bagi dan Turunan Fungsi Rasional; Bab 6 Turunan Fungsi Trigonometri, Eksponensial, dan Logaritma; Bab 7 Turunan Tingkat Tinggi dan Pola Turunan Berulang; Bab 8 Notasi Turunan, Satuan, dan Tafsiran Laju; Bab 9 Diferensiasi Logaritmik untuk Fungsi Berpangkat Peubah; Bab 10 Keterdiferensialan dan Kekontinuan: Turunan Sepihak; Bab 11 Titik Tak Terturunkan: Sudut Tajam dan Garis Singgung Tegak; Bab 12 Turunan Fungsi Sepotong dan Fungsi Nilai Mutlak; Bab 13 Turunan Kurva Parametrik; Bab 14 Laju Berkaitan pada Soal Geometri; Bab 15 Aturan Rantai Berlapis dan Strategi Memilih Aturan; Bab 16 Menyederhanakan Bentuk Sebelum Menurunkan; Bab 17 Pemeriksaan Kewajaran Hasil Turunan; Bab 18 Kesalahan Umum pada Aturan Diferensiasi; Bab 19 Pratinjau Pemakaian Turunan; Bab 20 Studi Kasus Terpadu: Fungsi Majemuk dan Pelaporan. Kedua puluh bab itu seluruhnya menjadi cakupan buku ini. Buku lain dalam rumpun 01. Fondasi dan Kalkulus Diferensial — Buku 05 Aplikasi Turunan dalam Optimasi, Buku 06 Analisis Kualitatif Fungsi, Buku 07 Diferensiasi Implisit dan Fungsi Invers, Buku 08 Aproksimasi Linear dan Teorema Nilai Rata-Rata — membahas pokoknya masing-masing dan tidak diulang di sini. Buku 01 sampai Buku 03 pada rumpun yang sama memuat prasyarat yang dipakai, yaitu bentuk aljabar, grafik fungsi, limit, dan kekontinuan.</p>

<details>
<summary><h2>Bab 1: Definisi Turunan: Kemiringan Garis Singgung dan Laju Sesaat</h2></summary>

<p><strong>Catatan:</strong> Turunan diperkenalkan sebagai nilai limit hasil bagi beda hingga, yang sekaligus dibaca sebagai kemiringan garis singgung kurva pada satu titik dan sebagai laju perubahan sesaat sebuah besaran. Pembaca dilatih menyusun hasil bagi itu, mengambil limitnya pada satu titik, lalu memperluasnya menjadi fungsi turunan yang berlaku untuk banyak titik.</p>

  <details>
  <summary><h3>A. Kemiringan garis sekan dan hasil bagi beda hingga</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan memakai hasil bagi ini sebagai titik tolak.</p>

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
<p>Subbab ini memakai bentuk aljabar Buku 01 Bab 7 dan menjadi dasar Subbab B sampai E. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.1 &amp; §2.7 garis sekan, singgung, dan laju; Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §3.1 definisi turunan.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung selisih nilai fungsi tetapi lupa membaginya dengan h, sehingga hasilnya bukan kemiringan.</p>

  </details>

  <details>
  <summary><h3>B. Definisi turunan pada satu titik sebagai limit hasil bagi</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan tidak membahas definisi epsilon-delta.</p>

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
<p>Subbab ini memakai limit Buku 03 Bab 3 dan menjadi dasar Subbab C sampai E. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.1 &amp; §2.7 garis sekan, singgung, dan laju; Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §3.1 definisi turunan.</p>
<h4>Kesalahan umum</h4>
<p>Mengambil limit dengan memasukkan h = 0 terlalu awal, sehingga muncul bentuk 0/0 yang tidak dapat diselesaikan.</p>

  </details>

  <details>
  <summary><h3>C. Turunan sebagai fungsi dan aturan turunannya</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan hanya membangun turunan untuk fungsi sederhana; aturan umum yang mempercepat pekerjaan dibangun pada Bab 2 dan Bab 3.</p>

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
<p>Subbab ini memakai Subbab B dan menjadi bahan Subbab D. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.1 &amp; §2.7 garis sekan, singgung, dan laju; Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §3.1 definisi turunan.</p>
<h4>Kesalahan umum</h4>
<p>Menuliskan f′(x) sebagai bilangan tunggal, sehingga turunan dianggap sama di semua titik.</p>

  </details>

  <details>
  <summary><h3>D. Garis singgung dan laju sesaat sebagai dua makna turunan</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan tidak membahas percepatan sebagai turunan kedua secara rinci; turunan tingkat tinggi dibahas pada Bab 7.</p>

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
<p>Subbab ini memakai Subbab C dan menjadi bahan Bab 8. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.1 &amp; §2.7 garis sekan, singgung, dan laju; Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §3.1 definisi turunan.</p>
<h4>Kesalahan umum</h4>
<p>Menyebut satuan kemiringan sebagai meter, padahal kemiringan tidak bersatuan atau bersatuan perbandingan.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: titik sudut tajam tempat kemiringan kiri dan kanan berbeda</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan hanya menunjukkan keadaan itu; penggolongan tuntas titik tak terturunkan dibahas pada Bab 11.</p>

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
<p>Subbab ini menutup Bab 1 dan menjadi pintu masuk Bab 11. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.1 &amp; §2.7 garis sekan, singgung, dan laju; Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §3.1 definisi turunan.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan fungsi tidak kontinu karena turunannya tidak ada, padahal fungsi sudut tajam tetap kontinu.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Menghitung Turunan dari Definisi: Fungsi Pangkat dan Fungsi Akar</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengerjakan definisi limit pada keluarga fungsi yang hasil baginya dapat disederhanakan dengan aljabar. Pekerjaannya sekaligus menjadi latihan aljabar, karena setiap keluarga menuntut cara penyederhanaan yang berbeda sebelum limitnya dapat diambil.</p>

  <details>
  <summary><h3>A. Turunan fungsi pangkat bulat dari definisi limit</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan memakai penguraian binomial secara langsung tanpa menurunkan teorema binomial.</p>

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
<p>Subbab ini memakai penguraian aljabar Buku 01 Bab 6 dan menjadi dasar Subbab B sampai E. Sumber: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §3.1–3.2 turunan dari definisi; Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §1.3–1.4 turunan fungsi pangkat dan akar.</p>
<h4>Kesalahan umum</h4>
<p>Menghapus suku-suku yang masih memuat h sebelum membagi dengan h, sehingga hasilnya kehilangan suku yang seharusnya tersisa.</p>

  </details>

  <details>
  <summary><h3>B. Turunan fungsi akar kuadrat lewat perkalian sekawan</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan tidak membahas turunan fungsi akar berderajat lain dari definisi.</p>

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
<p>Subbab ini memakai perkalian sekawan Buku 01 Bab 8 dan menjadi dasar Subbab C. Sumber: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §3.1–3.2 turunan dari definisi; Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §1.3–1.4 turunan fungsi pangkat dan akar.</p>
<h4>Kesalahan umum</h4>
<p>Mengalikan dengan sekawan pembilang tetapi lupa mengalikan penyebutnya, sehingga nilai hasil baginya berubah.</p>

  </details>

  <details>
  <summary><h3>C. Turunan pangkat pecahan dan pangkat negatif dari definisi</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan tidak membuktikan aturan pangkat untuk pangkat tak rasional; bukti umumnya memakai logaritma dan dibahas pada Bab 9.</p>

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
<p>Subbab ini memakai aturan pangkat Subbab A dan menjadi bahan Bab 9. Sumber: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §3.1–3.2 turunan dari definisi; Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §1.3–1.4 turunan fungsi pangkat dan akar.</p>
<h4>Kesalahan umum</h4>
<p>Memakai aturan pangkat tanpa memeriksa domain, sehingga turunan dihitung di titik yang sebenarnya tidak termasuk domain.</p>

  </details>

  <details>
  <summary><h3>D. Turunan fungsi kebalikan satu per x dari definisi limit</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan tidak mengulang penggolongan titik terlarang yang sudah dibahas pada Buku 06; di sini yang dibahas hanya bentuk turunannya.</p>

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
<p>Subbab ini memakai Subbab C dan menjadi bahan pemeriksaan Bab 17. Sumber: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §3.1–3.2 turunan dari definisi; Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §1.3–1.4 turunan fungsi pangkat dan akar.</p>
<h4>Kesalahan umum</h4>
<p>Menyatukan penyebut tanpa mengubah pembilangnya, sehingga hasil baginya tidak lagi bernilai sama.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: pangkat pecahan yang domainnya menyempit di titik nol</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan berhenti pada penetapan penyempitan; penggolongan bentuk titik tak terturunkan dibahas pada Bab 11.</p>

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
<p>Subbab ini menutup Bab 2 dan menyambung Bab 1 Subbab E dengan Bab 11. Sumber: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §3.1–3.2 turunan dari definisi; Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §1.3–1.4 turunan fungsi pangkat dan akar.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan fungsi tidak terdefinisi di nol karena turunannya tidak ada, padahal fungsinya tetap terdefinisi di sana.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Aturan Penjumlahan, Aturan Hasil Kali, dan Aturan Rantai</h2></summary>

<p><strong>Catatan:</strong> Bab ini memasang tiga aturan yang mengubah pekerjaan menurunkan dari pengerjaan limit menjadi pengerjaan aljabar. Ketiganya dipakai berulang pada seluruh buku lain, sehingga kesalahan kecil di sini akan menjalar ke banyak tempat.</p>

  <details>
  <summary><h3>A. Aturan jumlah, selisih, dan kelipatan konstan</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan memakai aturan ini sebagai alat; pembuktiannya melalui hukum limit sudah dibahas pada Buku 03 Bab 11 dan tidak diulang.</p>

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
<p>Subbab ini memakai aturan pangkat Bab 2 Subbab A dan menjadi dasar Subbab B sampai E. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.1–3.2 &amp; §3.4 aturan jumlah, hasil kali, dan rantai; Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §3.3 &amp; §3.6 aturan diferensiasi dan rantai.</p>
<h4>Kesalahan umum</h4>
<p>Menurunkan suku tetapan sebagai bilangan yang tetap ada, sehingga hasilnya memuat tetapan yang seharusnya hilang.</p>

  </details>

  <details>
  <summary><h3>B. Aturan hasil kali dua fungsi</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan memakai aturan hasil kali sebagai aturan yang harus dihafal.</p>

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
<p>Subbab ini memakai Subbab A dan menjadi bahan Subbab C. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.1–3.2 &amp; §3.4 aturan jumlah, hasil kali, dan rantai; Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §3.3 &amp; §3.6 aturan diferensiasi dan rantai.</p>
<h4>Kesalahan umum</h4>
<p>Menurunkan hasil kali sebagai hasil kali turunan, sehingga dua suku silang hilang seluruhnya.</p>

  </details>

  <details>
  <summary><h3>C. Mengapa aturan hasil kali memuat dua suku</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan hanya memberi penjelasan pengingat; pembuktian formal melalui limit tidak dituntut di sini.</p>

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
<p>Subbab ini memakai Subbab B dan menjadi penguat hafalan aturan. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.1–3.2 &amp; §3.4 aturan jumlah, hasil kali, dan rantai; Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §3.3 &amp; §3.6 aturan diferensiasi dan rantai.</p>
<h4>Kesalahan umum</h4>
<p>Menghafal aturan tanpa memahami asalnya, sehingga salah satu suku sering tertukar urutannya.</p>

  </details>

  <details>
  <summary><h3>D. Aturan rantai untuk fungsi komposisi</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan tidak menurunkan bukti aturan rantai.</p>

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
<p>Subbab ini memakai Subbab A dan menjadi bahan Bab 15. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.1–3.2 &amp; §3.4 aturan jumlah, hasil kali, dan rantai; Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §3.3 &amp; §3.6 aturan diferensiasi dan rantai.</p>
<h4>Kesalahan umum</h4>
<p>Menurunkan lapisan luar tanpa mengalikannya dengan turunan lapisan dalam, sehingga hasilnya kehilangan faktor terpenting.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: komposisi yang fungsi luarnya tidak terturunkan pada titik bayangannya</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan berhenti pada penunjukan titik; penggolongan tuntas titik tak terturunkan dibahas pada Bab 11.</p>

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
<p>Subbab ini menutup Bab 3 dan menyiapkan Bab 15. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.1–3.2 &amp; §3.4 aturan jumlah, hasil kali, dan rantai; Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §3.3 &amp; §3.6 aturan diferensiasi dan rantai.</p>
<h4>Kesalahan umum</h4>
<p>Memakai aturan rantai tanpa memeriksa lapisan luar, sehingga turunan dihitung di titik yang sebenarnya tidak ada.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Persamaan Garis Singgung dan Garis Normal Kurva</h2></summary>

<p><strong>Catatan:</strong> Bab ini memakai turunan untuk menyusun persamaan garis yang menyentuh kurva di satu titik, beserta garis yang tegak lurus terhadapnya. Kemampuan ini menjadi alat pemeriksaan pada banyak bab lain, karena garis singgung memperlihatkan arah kurva secara tepat di satu titik.</p>

  <details>
  <summary><h3>A. Menyusun persamaan garis singgung pada satu titik kurva</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan hanya memakai bentuk persamaan garis lurus yang sudah dibahas pada Buku 01 Bab 19 dan tidak mengulang penurunannya.</p>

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
<p>Subbab ini memakai turunan Bab 2 dan menjadi dasar Subbab B sampai E. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.1 &amp; §2.7 garis singgung dan normal; Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §3.1 persamaan garis singgung.</p>
<h4>Kesalahan umum</h4>
<p>Memakai titik singgung yang tidak terletak pada kurva, sehingga garis yang diperoleh bukan garis singgung.</p>

  </details>

  <details>
  <summary><h3>B. Garis normal sebagai garis yang tegak lurus garis singgung</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan tidak membahas garis normal di titik dengan garis singgung tegak; keadaan itu dibahas pada Subbab E.</p>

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
<p>Subbab ini memakai Subbab A dan menjadi bahan Subbab C. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.1 &amp; §2.7 garis singgung dan normal; Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §3.1 persamaan garis singgung.</p>
<h4>Kesalahan umum</h4>
<p>Mengambil kebalikan tanpa mengubah tandanya, sehingga garisnya tidak tegak lurus melainkan hanya berbeda kemiringan.</p>

  </details>

  <details>
  <summary><h3>C. Garis singgung mendatar dan titik tempat turunan bernilai nol</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan hanya menetapkan titik dengan garis singgung mendatar.</p>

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
<p>Subbab ini memakai Subbab A dan menjadi bahan pemeriksaan Bab 17. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.1 &amp; §2.7 garis singgung dan normal; Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §3.1 persamaan garis singgung.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan titik dengan f′ = 0 selalu puncak atau lembah, padahal titik itu dapat berupa titik landai.</p>

  </details>

  <details>
  <summary><h3>D. Garis singgung yang ditarik dari satu titik di luar kurva</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan berbatas pada kurva yang dapat diturunkan langsung; kurva implisit ditangani dengan cara serupa dan dibahas pada Buku 07.</p>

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
<p>Subbab ini memakai Subbab A dan menjadi bahan latihan Bab 20. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.1 &amp; §2.7 garis singgung dan normal; Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §3.1 persamaan garis singgung.</p>
<h4>Kesalahan umum</h4>
<p>Memakai titik luar sebagai titik singgung, sehingga garisnya tidak menyinggung kurva di mana pun.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: titik singgung yang garis singgungnya tidak tunggal</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan berhenti pada satu contoh; penggolongan bentuk titik potong diri dibahas pada Buku 07 Bab 6.</p>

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
<p>Contoh: kurva parametrik tunggal x(t) = t² − 1, y(t) = t³ − t memotong dirinya sendiri di titik asal (0; 0) pada t = 1 dan t = −1. Kemiringannya dy/dx = (3t² − 1)/(2t) memberi dua garis singgung berbeda di (0; 0): pada t = 1 gradiennya 1 (y = x) dan pada t = −1 gradiennya −1 (y = −x). Latihan: tentukan kedua garis singgung di (0; 0) untuk kurva x(t) = t² − 4, y(t) = t³ − 4t.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan berhenti pada satu contoh; penggolongan bentuk titik potong diri dibahas pada Buku 07 Bab 6.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menutup Bab 4 dan menjadi peringatan bagi Bab 20. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.1 &amp; §2.7 garis singgung dan normal; Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §3.1 persamaan garis singgung.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan kurva bukan fungsi karena satu titik mempunyai dua garis singgung, padahal itu hanya menandakan titik potong diri.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Aturan Hasil Bagi dan Turunan Fungsi Rasional</h2></summary>

<p><strong>Catatan:</strong> Bab ini menambahkan aturan terakhir yang diperlukan sebelum seluruh aturan dasar lengkap, yaitu aturan hasil bagi. Kesulitan utamanya bukan pada bentuk aturannya, melainkan pada penandaan pembilang dan penyebut serta tanda kurang yang mudah tertukar.</p>

  <details>
  <summary><h3>A. Aturan hasil bagi dua fungsi</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan memakai aturan hasil bagi sebagai aturan hafalan.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menurunkan hasil bagi dua fungsi dengan aturan hasil bagi, lalu memeriksa urutan sukunya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Bentuk (f/g)′ = (f′ g − f g′)/g²</li>
<li>Urutan suku yang tidak boleh dibalik karena memengaruhi tanda</li>
<li>Contoh y = (3x² + 1)/(x − 2) di x = 3 yang memberi −10</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Aturan hasil bagi menyatakan bahwa turunan hasil bagi memuat pembilang f′g − fg′ dan penyebut g². Urutan suku pada pembilang menentukan tanda hasilnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama tandai pembilang dan penyebut, lalu hitung turunan masing-masing, kemudian susun pembilang barunya, misalnya (3x² + 1)/(x − 2) memberi ((6x)(x − 2) − (3x² + 1)(1))/(x − 2)².</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: y = (3x² + 1)/(x − 2) mempunyai y′(3) = (18 · 1 − 28)/1 = −10. Latihan: turunkan y = (x + 1)/(x − 1) dan hitung nilainya di x = 2.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan memakai aturan hasil bagi sebagai aturan hafalan; pembuktiannya melalui definisi limit tidak dituntut dan menjadi bahan Buku 39.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai aturan hasil kali Bab 3 Subbab B sebagai pembanding dan menjadi dasar Subbab B sampai E. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.2 &amp; §3.4 aturan hasil bagi dan rantai; Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §3.3 aturan hasil bagi.</p>
<h4>Kesalahan umum</h4>
<p>Membalik urutan suku pembilang, sehingga tanda hasil turunannya selalu berlawanan dengan yang seharusnya.</p>

  </details>

  <details>
  <summary><h3>B. Menurunkan fungsi rasional langkah demi langkah</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan tidak membahas penyederhanaan yang mengubah domain fungsi; keadaan itu sudah dibahas pada Buku 06 Bab 14 dan tidak diulang.</p>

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
<p>Subbab ini memakai Subbab A dan menjadi bahan Subbab C. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.2 &amp; §3.4 aturan hasil bagi dan rantai; Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §3.3 aturan hasil bagi.</p>
<h4>Kesalahan umum</h4>
<p>Menyederhanakan hasil dengan membagi pembilang dan penyebut tanpa memfaktorkan lebih dahulu, sehingga bentuknya tidak lagi setara.</p>

  </details>

  <details>
  <summary><h3>C. Menyederhanakan fungsi rasional sebelum dan sesudah diturunkan</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan tidak membahas hilangnya titik terlarang setelah penyederhanaan; keadaan itu sudah dibahas pada Buku 06 Bab 14.</p>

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
<p>Subbab ini memakai Subbab B dan menjadi bahan pemeriksaan Bab 17. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.2 &amp; §3.4 aturan hasil bagi dan rantai; Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §3.3 aturan hasil bagi.</p>
<h4>Kesalahan umum</h4>
<p>Menyederhanakan dengan menghapus faktor sekutu lalu melupakan titik yang hilang dari domain.</p>

  </details>

  <details>
  <summary><h3>D. Hasil bagi yang pembilang atau penyebutnya berupa komposisi</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan berbatas pada dua lapisan; hasil bagi dengan komposisi tiga lapis dikerjakan dengan pola yang sama pada Bab 15.</p>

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
<p>Contoh: y = √(x² + 1)/(x + 2) mempunyai y′ = [x(x + 2)/√(x² + 1) − √(x² + 1)]/(x + 2)²; evaluasi di x = 0 memberi y′(0) = (0 − 1)/4 = −1/4. Latihan: turunkan y = (x + 1)/√(x − 1).</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan berbatas pada dua lapisan; hasil bagi dengan komposisi tiga lapis dikerjakan dengan pola yang sama pada Bab 15.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Bab 3 Subbab D dan menjadi bahan Bab 15. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.2 &amp; §3.4 aturan hasil bagi dan rantai; Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §3.3 aturan hasil bagi.</p>
<h4>Kesalahan umum</h4>
<p>Menurunkan pembilang komposisi tanpa aturan rantai, sehingga hasilnya kehilangan faktor turunan bagian dalamnya.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: titik lubang terhapuskan pada grafik fungsi rasional</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan berhenti pada pengenalan keadaan itu; penggambarannya dibahas pada Buku 06 Bab 14.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menunjukkan bahwa penyederhanaan fungsi rasional menghapus satu titik dari domain, lalu menjelaskan akibatnya pada turunan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Contoh y = (x² + x − 6)/(x − 2) yang tidak terdefinisi di x = 2</li>
<li>Turunan bentuk sederhana yang tetap berlaku di semua titik kecuali titik itu</li>
<li>Perbedaan nilai fungsi dan nilai batas di titik lubang</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Titik lubang adalah titik yang hilang dari domain setelah penyederhanaan, walaupun batas fungsinya di titik itu berhingga. Turunan bentuk sederhana berlaku di semua titik lain, tetapi tidak di titik lubang itu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama catat titik yang membuat penyebut nol sebelum penyederhanaan, lalu sederhanakan, kemudian periksa turunan di titik itu, misalnya (x² + x − 6)/(x − 2) mempunyai lubang di x = 2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: y = (x² + x − 6)/(x − 2) berbentuk garis y = x + 3 dengan lubang di (2; 5), sehingga turunannya 1 di semua x ≠ 2. Latihan: periksa titik lubang pada y = (x² − 4)/(x − 2).</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan berhenti pada pengenalan keadaan itu; penggambarannya dibahas pada Buku 06 Bab 14.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menutup Bab 5 dan menegaskan bahwa penyederhanaan tidak mengubah domain asal. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.2 &amp; §3.4 aturan hasil bagi dan rantai; Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §3.3 aturan hasil bagi.</p>
<h4>Kesalahan umum</h4>
<p>Melaporkan turunan berlaku di titik lubang karena bentuk sederhananya terdefinisi di sana.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Turunan Fungsi Trigonometri, Eksponensial, dan Logaritma</h2></summary>

<p><strong>Catatan:</strong> Bab ini melengkapi aturan turunan untuk keluarga fungsi transenden. Dua hal perlu diperhatikan lebih dari biasa: kewajiban memakai radian pada fungsi trigonometri, dan munculnya faktor tambahan pada turunan logaritma berbasis selain e.</p>

  <details>
  <summary><h3>A. Turunan sinus dan cosinus serta kewajiban memakai radian</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan tidak mengulang limit trigonometri khusus yang sudah dibahas pada Buku 03 Bab 7.</p>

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
<p>Subbab ini memakai limit trigonometri Buku 03 Bab 7 dan menjadi dasar Subbab B sampai E. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.1, §3.3, &amp; §3.6 turunan eksponensial, trigonometri, dan logaritma; Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §3.5 &amp; §3.9 turunan trigonometri, eksponensial, dan logaritma.</p>
<h4>Kesalahan umum</h4>
<p>Menurunkan sin x sebagai cos x pada sudut derajat tanpa faktor π/180, sehingga hasilnya terlalu besar.</p>

  </details>

  <details>
  <summary><h3>B. Turunan tangen dan fungsi trigonometri lainnya</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan tidak menurunkan setiap fungsi trigonometri dari definisi.</p>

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
<p>Subbab ini memakai aturan hasil bagi Bab 5 dan menjadi bahan Subbab C. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.1, §3.3, &amp; §3.6 turunan eksponensial, trigonometri, dan logaritma; Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §3.5 &amp; §3.9 turunan trigonometri, eksponensial, dan logaritma.</p>
<h4>Kesalahan umum</h4>
<p>Menuliskan turunan tan x sebagai sec x, sehingga pangkat duanya hilang.</p>

  </details>

  <details>
  <summary><h3>C. Turunan fungsi eksponensial basis e dan basis a</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan tidak membahas bilangan e sebagai limit; pengertiannya sudah dibahas pada Buku 01 dan hanya dipakai di sini.</p>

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
<p>Subbab ini memakai aturan rantai Bab 3 dan menjadi bahan Subbab D. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.1, §3.3, &amp; §3.6 turunan eksponensial, trigonometri, dan logaritma; Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §3.5 &amp; §3.9 turunan trigonometri, eksponensial, dan logaritma.</p>
<h4>Kesalahan umum</h4>
<p>Menurunkan a^x sebagai a^x tanpa faktor ln a, sehingga hasilnya hanya benar untuk basis e.</p>

  </details>

  <details>
  <summary><h3>D. Turunan logaritma alami dan logaritma berbasis a</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan tidak membahas logaritma dari bilangan negatif.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menurunkan logaritma natural dan logaritma berbasis lain, pada domain bilangan real positif x &gt; 0.</p>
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
<p>Subbab ini memakai aturan rantai Bab 3 dan menjadi bahan Bab 9. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.1, §3.3, &amp; §3.6 turunan eksponensial, trigonometri, dan logaritma; Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §3.5 &amp; §3.9 turunan trigonometri, eksponensial, dan logaritma.</p>
<h4>Kesalahan umum</h4>
<p>Menurunkan log_a x sebagai 1/x tanpa pembagi ln a, sehingga hasilnya hanya benar untuk logaritma natural.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: turunan fungsi trigonometri yang memuat nilai mutlak</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan berhenti pada penunjukan titik; penggolongan tuntasnya dibahas pada Bab 11 dan Bab 12.</p>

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
<p>Subbab ini menutup Bab 6 dan menyiapkan Bab 12. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.1, §3.3, &amp; §3.6 turunan eksponensial, trigonometri, dan logaritma; Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §3.5 &amp; §3.9 turunan trigonometri, eksponensial, dan logaritma.</p>
<h4>Kesalahan umum</h4>
<p>Menurunkan |sin x| sebagai cos x di semua titik, padahal di titik nol isinya turunannya tidak ada.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Turunan Tingkat Tinggi dan Pola Turunan Berulang</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan turunan kedua, ketiga, dan seterusnya, lalu memeriksa pola yang muncul pada keluarga fungsi tertentu. Pengenalan pola itu penting karena banyak alat pada buku lain, mulai dari uji kecekungan sampai hampiran bertingkat, bergantung pada turunan orde tinggi.</p>

  <details>
  <summary><h3>A. Turunan kedua dan notasi turunan tingkat tinggi</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan hanya sampai orde ketiga secara rinci; turunan orde tinggi untuk keperluan deret dibahas pada Buku 08 dan Buku 32.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menuliskan turunan kedua dan ketiga sebuah fungsi dalam notasi yang konsisten, lalu menjelaskan arti setiap lambangnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Notasi f″, y″, dan d²y/dx² yang setara</li>
<li>Turunan ketiga dan seterusnya beserta batas pemakaiannya</li>
<li>Contoh f(x) = x⁴ yang memberi f″ = 12x² dan f‴ = 24x</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Turunan kedua adalah turunan dari turunan pertama, dan turunan ketiga adalah turunan dari turunan kedua. Notasinya dapat ditulis dengan aksen atau dengan lambang d.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama turunkan sekali, lalu turunkan hasilnya sekali lagi, kemudian tuliskan hasilnya dengan notasi yang dipilih, misalnya x⁴ memberi 4x³, 12x², dan 24x.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: f(x) = x⁴ mempunyai f″(1) = 12 dan f‴(1) = 24, sedangkan f⁗ = 24 konstan. Latihan: tentukan turunan kedua dan ketiga f(x) = x⁵.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan hanya sampai orde ketiga secara rinci; turunan orde tinggi untuk keperluan deret dibahas pada Buku 08 dan Buku 32.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai turunan Bab 2 dan menjadi dasar Subbab B sampai E. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.8 &amp; §3.1 turunan tingkat tinggi; Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §1.6 turunan kedua dan pola turunan.</p>
<h4>Kesalahan umum</h4>
<p>Menuliskan turunan kedua sebagai kuadrat turunan pertama, sehingga arti lambangnya berubah.</p>

  </details>

  <details>
  <summary><h3>B. Turunan berulang fungsi pangkat dan polinomial</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan tidak membahas polinomial yang diturunkan sebagian; yang dibahas hanya pola sampai turunannya habis.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menurunkan polinomial berulang sampai turunannya habis, lalu menentukan orde tempat turunan itu menjadi nol.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penurunan berulang yang menurunkan pangkat satu per satu</li>
<li>Orde tempat turunan polinomial berderajat n menjadi nol</li>
<li>Contoh x⁵ yang turunannya nol pada orde keenam</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Turunan berulang polinomial menurunkan pangkat pada setiap langkah, sehingga akhirnya turunannya menjadi nol. Orde tempat hal itu terjadi sama dengan derajat polinomial ditambah satu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama turunkan berulang sambil mencatat pangkatnya, lalu periksa orde ketika pangkatnya habis, kemudian simpulkan hasilnya, misalnya x⁵ menjadi nol pada turunan keenam.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: f(x) = x⁵ mempunyai turunan kelima 120 dan turunan keenam 0, sedangkan f(x) = x² menjadi nol pada turunan ketiga. Latihan: tentukan orde tempat turunan x⁷ menjadi nol.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas polinomial yang diturunkan sebagian; yang dibahas hanya pola sampai turunannya habis.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai subbab A dan menjadi bahan pola siklus pada subbab C. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.8 &amp; §3.1 turunan tingkat tinggi; Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §1.6 turunan kedua dan pola turunan.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan turunan polinomial tidak pernah nol karena pangkatnya besar, padahal setiap polinomial akhirnya habis.</p>

  </details>

  <details>
  <summary><h3>C. Pola siklus turunan sinus, cosinus, dan fungsi eksponensial</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan tidak membahas pola pada fungsi hasil kali.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan pola siklus empat langkah pada sinus dan cosinus, lalu memakainya untuk menuliskan turunan orde tinggi tanpa menurunkan berulang.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Siklus empat langkah sin → cos → −sin → −cos → sin</li>
<li>Turunan orde tinggi e^x yang selalu sama</li>
<li>Contoh turunan keempat sin x yang kembali menjadi sin x</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pola siklus adalah keteraturan yang berulang setiap beberapa langkah penurunan. Pada sinus dan cosinus siklusnya empat langkah, sedangkan pada e^x tidak ada perubahan sama sekali.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama turunkan beberapa kali untuk melihat siklusnya, lalu tentukan panjang siklusnya, kemudian pakai sisa pembagian orde untuk menentukan hasilnya, misalnya turunan keempat sin x kembali sin x.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: turunan ke-2025 sin x sama dengan turunannya pada orde 1, yaitu cos x, karena 2025 dibagi 4 bersisa 1. Latihan: tentukan turunan ke-100 cos x.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas pola pada fungsi hasil kali; pola semacam itu memerlukan aturan hasil kali berulang dan tidak dituntut pada tingkat ini.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai subbab A dan menjadi bahan Bab 17. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.8 &amp; §3.1 turunan tingkat tinggi; Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §1.6 turunan kedua dan pola turunan.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan turunan orde genap sinus selalu sinus, padahal siklusnya empat langkah sehingga orde dua memberi hasil negatif.</p>

  </details>

  <details>
  <summary><h3>D. Turunan tingkat tinggi dari hasil kali sederhana</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan tidak membahas rumus umum turunan ke-n hasil kali.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menurunkan hasil kali sederhana dua kali atau tiga kali dengan aturan hasil kali berulang, lalu memeriksa jumlah sukunya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Aturan hasil kali yang dipakai berulang pada setiap penurunan</li>
<li>Pertambahan jumlah suku pada setiap orde</li>
<li>Contoh y = x² e^x yang memberi y″ = (x² + 4x + 2)e^x</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Turunan tingkat tinggi hasil kali diperoleh dengan menerapkan aturan hasil kali berulang. Jumlah sukunya bertambah pada setiap orde, sehingga hasilnya cepat memanjang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama turunkan sekali dengan aturan hasil kali, lalu turunkan hasilnya dengan aturan yang sama, kemudian sederhanakan dengan mengeluarkan faktor bersama, misalnya x² e^x memberi (x² + 4x + 2)e^x pada orde dua.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: y = x e^x mempunyai y′ = (x + 1)e^x dan y″ = (x + 2)e^x, sehingga turunan ke-n berbentuk (x + n)e^x. Latihan: tentukan y″ untuk y = x² ln x.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas rumus umum turunan ke-n hasil kali; rumus itu memerlukan penjumlahan bersuku banyak dan tidak termasuk cakupan buku ini.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai aturan hasil kali Bab 3 dan menjadi bahan subbab E. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.8 &amp; §3.1 turunan tingkat tinggi; Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §1.6 turunan kedua dan pola turunan.</p>
<h4>Kesalahan umum</h4>
<p>Menurunkan hasil kali dua kali dengan aturan hasil kali hanya sekali, sehingga satu suku hilang pada orde kedua.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: fungsi yang turunan tingkat tertentu berhenti ada</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan berhenti pada penunjukan keadaan itu; penggolongan tuntas titik tak terturunkan dibahas pada Bab 11.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menunjukkan fungsi yang turunan keduanya tidak ada di satu titik, lalu menjelaskan akibatnya pada pemakaian turunan orde tinggi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Contoh f(x) = x^{4/3} yang turunan keduanya tidak terdefinisi di nol</li>
<li>Perbedaan turunan pertama yang ada tetapi tidak terturunkan lagi</li>
<li>Contoh fungsi yang turunan pertamanya tidak kontinu</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Turunan yang berhenti ada adalah keadaan ketika turunan pertama ada tetapi turunan berikutnya tidak. Akibatnya alat yang menuntut turunan kedua, seperti uji kecekungan, tidak dapat dipakai di titik itu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama turunkan sekali dan periksa hasilnya, lalu turunkan lagi dan periksa titik yang bermasalah, kemudian catat batas pemakaiannya, misalnya x^{4/3} memberi turunan kedua yang tidak terdefinisi di 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: f(x) = x^{4/3} mempunyai f′(0) = 0 tetapi f″ tidak terdefinisi di 0, sehingga uji turunan kedua gagal di titik itu. Latihan: periksa turunan kedua f(x) = x^{5/3} di titik asal.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan berhenti pada penunjukan keadaan itu; penggolongan tuntas titik tak terturunkan dibahas pada Bab 11.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menutup Bab 7 dan menyiapkan Bab 11. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.8 &amp; §3.1 turunan tingkat tinggi; Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §1.6 turunan kedua dan pola turunan.</p>
<h4>Kesalahan umum</h4>
<p>Memakai uji turunan kedua di titik yang turunannya tidak ada, sehingga kesimpulannya tidak sah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Notasi Turunan, Satuan, dan Tafsiran Laju</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas tiga notasi turunan yang lazim dipakai, satuan hasilnya, dan cara membaca hasil itu sebagai laju. Kerapian notasi bukan urusan hiasan: banyak kesalahan pada buku lain bermula dari mencampur notasi tanpa alasan.</p>

  <details>
  <summary><h3>A. Tiga notasi turunan dan pemakaiannya</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan tidak membahas notasi turunan parsial; notasi itu menjadi bahan Buku 16 dan tidak dipakai di sini.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu memilih di antara notasi aksen, notasi d, dan notasi titik, lalu menjelaskan kapan masing-masing dipakai.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Notasi aksen f′(x) untuk fungsi yang dinyatakan dengan rumus</li>
<li>Notasi d y/dx untuk menegaskan peubah penurunnya</li>
<li>Contoh penulisan yang tepat untuk y = x² dalam ketiga notasi</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Notasi aksen menandakan turunan terhadap peubah yang jelas dari konteksnya. Notasi d menyebutkan peubah penurun secara tegas, dan notasi titik dipakai untuk turunan terhadap waktu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama tentukan peubah penurunnya, lalu pilih notasi yang menyebutkannya dengan jelas, kemudian periksa konsistensi pemakaian dalam satu pekerjaan, misalnya dy/dx untuk y = x² menghasilkan 2x.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: y = x² dapat ditulis y′ = 2x atau dy/dx = 2x, sedangkan laju terhadap waktu ditulis ẏ. Latihan: tuliskan turunan V = (4/3)πr³ dalam dua notasi berbeda.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas notasi turunan parsial; notasi itu menjadi bahan Buku 16 dan tidak dipakai di sini.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai notasi fungsi Buku 01 Bab 15 dan menjadi dasar Subbab B sampai E. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.7 &amp; §3.7 notasi turunan, satuan, dan tafsiran laju; Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §1.5 notasi Leibniz, satuan, dan laju.</p>
<h4>Kesalahan umum</h4>
<p>Mencampur dua notasi dalam satu persamaan, sehingga peubah penurunnya menjadi tidak jelas.</p>

  </details>

  <details>
  <summary><h3>B. Satuan turunan dan pembacaannya</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan tidak membahas konversi satuan yang rumit; konversi sederhana memakai kaidah Buku 01 dan tidak diulang.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menuliskan satuan turunan dari satuan kedua besaran yang dihubungkan, lalu membacanya dalam kalimat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Satuan turunan sebagai perbandingan satuan keluaran dan masukan</li>
<li>Pembacaan kalimat: per satuan masukan</li>
<li>Contoh s(t) dalam meter yang memberi satuan meter per detik</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Satuan turunan adalah satuan besaran keluaran dibagi satuan besaran masukan. Karena itu turunan selalu dibaca sebagai perubahan keluaran per satu satuan masukan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama tentukan satuan keluaran dan masukannya, lalu susun perbandingannya, kemudian bacalah sebagai kalimat, misalnya s dalam meter dan t dalam detik memberi meter per detik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: A(r) = πr² dengan r dalam cm memberi A′(r) = 2πr; pada r = 5 cm, A′(5) = 10π ≈ 31,4159 cm² per cm (disederhanakan menjadi cm). Latihan: tentukan satuan turunan biaya total terhadap jumlah barang bila biaya dalam rupiah dan jumlah dalam unit.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas konversi satuan yang rumit; konversi sederhana memakai kaidah Buku 01 dan tidak diulang.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab A dan menjadi bahan Subbab C. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.7 &amp; §3.7 notasi turunan, satuan, dan tafsiran laju; Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §1.5 notasi Leibniz, satuan, dan laju.</p>
<h4>Kesalahan umum</h4>
<p>Menuliskan satuan turunan sama dengan satuan fungsi, sehingga hasilnya tidak dapat dibaca sebagai laju.</p>

  </details>

  <details>
  <summary><h3>C. Tafsiran turunan sebagai laju sesaat pada soal cerita</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan tidak membahas penafsiran ekonomi yang lebih rumit seperti elastisitas; hal itu sudah dibahas pada Buku 05 Bab 10.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menafsirkan turunan pada soal cerita, lalu menyatakan hasilnya dalam kalimat yang menyebut satuan dan titiknya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pembacaan hasil sebagai laju pada satu titik tertentu</li>
<li>Penyebutan arah perubahan melalui tanda hasil</li>
<li>Contoh biaya marginal pada C(q) = 0,05q² + 3q</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Tafsiran laju pada soal cerita menyatakan berapa besar perubahan keluaran untuk setiap tambahan satu satuan masukan pada titik tertentu. Tandanya menunjukkan arah perubahan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama hitung turunan di titik yang ditanyakan, lalu tentukan satuannya, kemudian susun kalimatnya, misalnya C′(20) = 5 berarti tambahan biaya sekitar 5 rupiah per unit pada unit ke-20.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: C(q) = 0,05q² + 3q memberi C′(20) = 5, sehingga biaya tambahan sekitar 5 satuan per unit ketika produksi mencapai 20 unit. Latihan: tafsirkan C′(50) untuk fungsi biaya yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas penafsiran ekonomi yang lebih rumit seperti elastisitas; hal itu sudah dibahas pada Buku 05 Bab 10.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab B dan menjadi bahan Bab 14. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.7 &amp; §3.7 notasi turunan, satuan, dan tafsiran laju; Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §1.5 notasi Leibniz, satuan, dan laju.</p>
<h4>Kesalahan umum</h4>
<p>Menyebut laju tanpa titiknya, sehingga angkanya tidak dapat dibaca karena laju berubah dari titik ke titik.</p>

  </details>

  <details>
  <summary><h3>D. Notasi turunan pada fungsi implisit dan berparameter</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan hanya menyebut notasi dan cara hitungnya.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menuliskan turunan pada fungsi yang dinyatakan secara implisit atau berparameter, lalu menjelaskan mengapa notasinya berbeda.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penulisan dy/dx pada relasi implisit</li>
<li>Penulisan dy/dx = (dy/dt)/(dx/dt) pada kurva berparameter</li>
<li>Contoh relasi x² + y² = 25 dan kurva x = 2 cos t, y = 2 sin t</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada relasi implisit, turunan ditulis dengan notasi d karena y bukan fungsi eksplisit dari x. Pada kurva berparameter, turunan diperoleh dari perbandingan dua laju terhadap parameter.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama tentukan bentuk penyajian kurvanya, lalu pilih notasi yang sesuai, kemudian hitung hasilnya, misalnya x² + y² = 25 memberi dy/dx = −x/y.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk x = 2 cos t dan y = 2 sin t diperoleh dy/dx = (2 cos t)/(−2 sin t) = −cot t, sehingga di t = π/4 kemiringannya −1. Latihan: tentukan dy/dx untuk x = t, y = t² + 1.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan hanya menyebut notasi dan cara hitungnya; penurunan implisit secara menyeluruh menjadi isi Buku 07 dan kurva berparameter dibahas pada Bab 13.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab A dan menjadi bahan Bab 13 serta Bab 19. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.7 &amp; §3.7 notasi turunan, satuan, dan tafsiran laju; Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §1.5 notasi Leibniz, satuan, dan laju.</p>
<h4>Kesalahan umum</h4>
<p>Menuliskan dy/dx pada kurva berparameter sebagai dy/dt, sehingga hasilnya masih memuat parameter.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: satuan turunan yang berubah karena satuan masukan diubah</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan berhenti pada konversi sederhana; konversi satuan majemuk tidak dibahas karena tidak menambah pemahaman turunan.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menunjukkan perubahan nilai turunan ketika satuan masukan diubah, lalu menjelaskan bahwa angkanya berubah walaupun keadaannya sama.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Contoh laju dalam meter per detik yang menjadi meter per menit</li>
<li>Perubahan angka tanpa perubahan keadaan yang diamati</li>
<li>Contoh konversi satuan pada fungsi biaya per lusin</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Perubahan satuan masukan mengubah angka turunan karena turunan dihitung per satu satuan masukan. Keadaan yang diamati tidak berubah, hanya satuannya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama catat satuan asal, lalu konversi satuannya, kemudian sesuaikan angkanya, misalnya 20 m/s sama dengan 1200 m/menit sehingga angkanya menjadi enam puluh kali.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: laju 0,5 meter per detik sama dengan 30 meter per menit, sehingga angkanya berubah tanpa perubahan gerak. Latihan: ubah C′(q) = 5 rupiah per unit menjadi rupiah per lusin.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan berhenti pada konversi sederhana; konversi satuan majemuk tidak dibahas karena tidak menambah pemahaman turunan.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menutup Bab 8 dan menjadi peringatan agar satuan selalu ditulis. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.7 &amp; §3.7 notasi turunan, satuan, dan tafsiran laju; Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §1.5 notasi Leibniz, satuan, dan laju.</p>
<h4>Kesalahan umum</h4>
<p>Melaporkan angka turunan tanpa satuannya, sehingga pembaca tidak tahu per satuan apa angka itu berlaku.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Diferensiasi Logaritmik untuk Fungsi Berpangkat Peubah</h2></summary>

<p><strong>Catatan:</strong> Bab ini menangani fungsi yang basis dan pangkatnya sama-sama memuat peubah, misalnya x^x. Aturan pangkat dan aturan eksponensial sama-sama tidak berlaku pada fungsi semacam itu, sehingga diperlukan jalan lain, yaitu mengambil logaritma lebih dahulu.</p>

  <details>
  <summary><h3>A. Fungsi dengan basis dan pangkat sama-sama peubah</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan tidak membahas fungsi yang basisnya negatif; domain dibatasi pada basis positif sebagaimana dibangun pada Buku 01.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu mengenali fungsi yang tidak dapat diturunkan dengan aturan pangkat maupun aturan eksponensial, lalu menjelaskan sebabnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Ciri fungsi: peubah muncul di basis dan di pangkat</li>
<li>Kegagalan aturan pangkat dan aturan eksponensial pada fungsi semacam itu</li>
<li>Contoh x^x, x^{2x}, dan (sin x)^x</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Fungsi berpangkat peubah adalah fungsi yang basis dan pangkatnya keduanya bergantung pada peubah. Aturan pangkat menuntut pangkat tetap, sedangkan aturan eksponensial menuntut basis tetap, sehingga keduanya tidak berlaku.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama periksa letak peubahnya, lalu bandingkan dengan bentuk baku aturan pangkat dan eksponensial, kemudian tetapkan bahwa fungsi itu memerlukan cara lain, misalnya x^x memuat peubah di kedua tempat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: x^x, x^{2x}, dan (sin x)^x berpangkat peubah (berbeda dari x³ dan 3^x). Untuk y = x^{2x} (x &gt; 0), ln y = 2x ln x memberi y′ = x^{2x}(2 ln x + 2); pada x = 1 nilainya y′(1) = 1²(2 ln 1 + 2) = 2. Latihan: tandai mana yang berpangkat peubah antara x^π dan π^x.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas fungsi yang basisnya negatif; domain dibatasi pada basis positif sebagaimana dibangun pada Buku 01.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai aturan pangkat Bab 2 dan aturan eksponensial Bab 6, lalu menjadi dasar Subbab B sampai E. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.6 diferensiasi logaritmik; Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §3.9 diferensiasi logaritmik dan domain.</p>
<h4>Kesalahan umum</h4>
<p>Memakai aturan pangkat pada x^x sehingga hasilnya x · x^{x−1}, yang mengabaikan peubah pada pangkat.</p>

  </details>

  <details>
  <summary><h3>B. Langkah diferensiasi logaritmik dari pengambilan logaritma sampai turunan</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan memakai aturan turunan implisit secara ringan; pembahasan tuntasnya menjadi isi Buku 07 dan tidak diulang di sini.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menurunkan fungsi berpangkat peubah melalui lima langkah diferensiasi logaritmik, lalu memeriksa hasilnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Langkah: ambil ln, gunakan sifat logaritma, turunkan, kalikan dengan y, tulis hasil</li>
<li>Sifat ln(y^n) = n ln y sebagai kunci penyederhanaan</li>
<li>Contoh y = x^x yang memberi y′ = x^x(ln x + 1)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Diferensiasi logaritmik adalah cara menurunkan fungsi dengan mengambil logaritma natural pada kedua ruas lebih dahulu. Cara ini mengubah pangkat menjadi perkalian sehingga aturan yang biasa dapat dipakai.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama ambil ln pada kedua ruas, lalu gunakan sifat logaritma untuk menurunkan pangkat, kemudian turunkan secara implisit dan kalikan dengan y, misalnya x^x memberi ln y = x ln x dan y′/y = ln x + 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: y = x^x mempunyai y′ = x^x(ln x + 1) sehingga y′(2) = 4(ln 2 + 1) ≈ 6,7726. Latihan: turunkan y = x^{3x} (x &gt; 0) dengan cara yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan memakai aturan turunan implisit secara ringan; pembahasan tuntasnya menjadi isi Buku 07 dan tidak diulang di sini.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai sifat logaritma Buku 01 Bab 21 dan menjadi pola Subbab C serta D. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.6 diferensiasi logaritmik; Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §3.9 diferensiasi logaritmik dan domain.</p>
<h4>Kesalahan umum</h4>
<p>Lupa mengalikan hasil dengan y setelah menurunkan ln y, sehingga jawabannya masih berbentuk y′/y.</p>

  </details>

  <details>
  <summary><h3>C. Hasil kali dan hasil bagi rumit yang diringankan logaritma</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan tidak menyimpulkan cara mana yang selalu lebih baik.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu memakai diferensiasi logaritmik pada hasil kali dan hasil bagi yang rumit, lalu membandingkan usahanya dengan aturan langsung.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penyederhanaan hasil kali panjang menjadi penjumlahan logaritma</li>
<li>Penyederhanaan hasil bagi menjadi selisih logaritma</li>
<li>Contoh y = x²√(x + 1)/(x − 1)³</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Hasil kali dan hasil bagi yang rumit dapat diringankan dengan mengambil logaritma, karena perkalian menjadi penjumlahan dan pembagian menjadi pengurangan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama ambil ln pada kedua ruas, lalu uraikan menjadi penjumlahan dan pengurangan, kemudian turunkan dan kalikan dengan y, misalnya x²√(x + 1)/(x − 1)³ menjadi 2 ln x + ½ln(x + 1) − 3 ln(x − 1).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: y = x²√(x + 1)/(x − 1)³ memberi y′/y = 2/x + 1/(2(x + 1)) − 3/(x − 1), sehingga y′ = y kali bentuk itu. Latihan: turunkan y = (x + 1)³(x − 2)² dengan cara ini.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak menyimpulkan cara mana yang selalu lebih baik; pilihan diserahkan pada bentuk fungsinya, dan aturan langsung tetap sah.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab B dan aturan hasil bagi Bab 5. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.6 diferensiasi logaritmik; Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §3.9 diferensiasi logaritmik dan domain.</p>
<h4>Kesalahan umum</h4>
<p>Mengambil logaritma pada penjumlahan, sehingga bentuknya tidak dapat diuraikan dan caranya menjadi tidak berguna.</p>

  </details>

  <details>
  <summary><h3>D. Memilih antara aturan langsung dan diferensiasi logaritmik</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan tidak membandingkan panjang pekerjaan secara rinci; kriterianya dinyatakan secara kualitatif.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu memilih antara aturan langsung dan diferensiasi logaritmik berdasarkan bentuk fungsi, lalu menuliskan alasan pilihannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kriteria: banyaknya faktor, letak peubah, dan kemudahan penyederhanaan</li>
<li>Kasus ketika kedua cara memberi hasil sama</li>
<li>Contoh perbandingan pada y = x³ dan y = x^x</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pemilihan cara adalah keputusan praktis berdasarkan bentuk fungsi. Aturan langsung lebih singkat untuk fungsi sederhana, sedangkan diferensiasi logaritmik lebih ringkas untuk pangkat peubah dan hasil kali panjang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama periksa letak peubah dan banyaknya faktor, lalu pilih caranya, kemudian periksa hasilnya pada satu titik, misalnya x³ cukup dengan aturan pangkat sedangkan x^x memerlukan logaritma.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: y = x³ diturunkan dengan aturan pangkat memberi y′ = 3x² (y′(2) = 12), sedangkan y = (x² + 1)^x hanya dapat diturunkan dengan diferensiasi logaritmik memberi y′ = (x² + 1)^x [ln(x² + 1) + 2x²/(x² + 1)], sehingga y′(1) = 2(ln 2 + 1) ≈ 3,3863. Latihan: pilih cara untuk y = (x² + 1)⁵ dan y = (sin x)^{x²} (sin x &gt; 0) lalu jelaskan alasannya.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membandingkan panjang pekerjaan secara rinci; kriterianya dinyatakan secara kualitatif.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab C dan menjadi bahan pemeriksaan Subbab E. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.6 diferensiasi logaritmik; Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §3.9 diferensiasi logaritmik dan domain.</p>
<h4>Kesalahan umum</h4>
<p>Memakai diferensiasi logaritmik pada fungsi yang tidak berpangkat peubah hanya karena tampak rumit, sehingga pekerjaannya menjadi lebih panjang.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: basis yang tidak positif pada fungsi berpangkat peubah</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan tidak membahas perluasan ke bilangan kompleks; seluruh pembahasan dibatasi pada bilangan nyata.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menunjukkan fungsi berpangkat peubah yang tidak dapat diturunkan dengan logaritma karena basisnya tidak selalu positif, lalu menentukan batas domain yang sah.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Contoh y = x^x yang hanya sah untuk x > 0 pada cara logaritma</li>
<li>Contoh y = (x²)^x yang basisnya positif tegas untuk x ≠ 0</li>
<li>Penetapan batas domain sebagai bagian hasil</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Basis tidak positif membuat logaritma tidak terdefinisi, sehingga diferensiasi logaritmik tidak dapat dipakai. Batas domain itu harus dinyatakan bersama hasil turunannya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama periksa tanda basisnya, lalu tentukan bagian domain yang membuatnya positif, kemudian nyatakan batasnya pada hasil, misalnya x^x hanya diturunkan dengan cara ini untuk x &gt; 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: y = x^x dengan cara logaritma hanya berlaku untuk x &gt; 0, sedangkan y = (x²)^x dapat diturunkan dengan cara logaritma untuk semua x ≠ 0 (basis positif tegas di luar nol) menghasilkan y′ = (x²)^x (2 ln|x| + 2); di x = −1 nilainya y′(−1) = 1^{−1}(2 ln 1 + 2) = 2. Latihan: tentukan batas domain untuk menurunkan y = (x + 1)^x.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas perluasan ke bilangan kompleks; seluruh pembahasan dibatasi pada bilangan nyata.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menutup Bab 9 dan menegaskan bahwa hasil turunan selalu disertai batas domainnya. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.6 diferensiasi logaritmik; Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §3.9 diferensiasi logaritmik dan domain.</p>
<h4>Kesalahan umum</h4>
<p>Memakai hasil turunan x^x untuk x negatif, padahal cara penurunannya hanya sah untuk x positif.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Keterdiferensialan dan Kekontinuan: Turunan Sepihak</h2></summary>

<p><strong>Catatan:</strong> Bab ini menetapkan hubungan yang tidak simetris antara dua sifat: fungsi yang terturunkan pasti kontinu, tetapi fungsi yang kontinu belum tentu terturunkan. Turunan sepihak dipakai sebagai alat untuk memeriksa batas antara kedua sifat itu.</p>

  <details>
  <summary><h3>A. Terturunkan pada satu titik mengharuskan kontinu di titik itu</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan memakai akibat praktisnya tanpa pembuktian epsilon-delta; pembuktian formalnya menjadi bahan Buku 39.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan bahwa fungsi yang terturunkan di satu titik pasti kontinu di titik itu, lalu memakai akibatnya untuk menolak keterturunan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Alasan: selisih nilai fungsi dapat ditulis sebagai hasil bagi dikali selisih masukan</li>
<li>Akibat praktis: titik ketakkontinuan pasti titik ketakterturunan</li>
<li>Contoh fungsi loncat yang tidak terturunkan di titik loncatnya</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Keterdiferensialan adalah sifat memiliki turunan di satu titik. Sifat itu lebih kuat daripada kekontinuan, sehingga fungsi yang tidak kontinu pasti tidak terturunkan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama periksa kekontinuannya, lalu bila gagal simpulkan tidak terturunkan tanpa menghitung limit hasil bagi, misalnya fungsi loncat di x = 1 sudah cukup ditolak dari kekontinuannya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: fungsi yang bernilai 0 untuk x &lt; 1 dan 1 untuk x ≥ 1 tidak terturunkan di x = 1 karena tidak kontinu di sana. Latihan: tolak keterturunan fungsi yang bernilai |x|/x di x = 0 lewat kekontinuannya.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan memakai akibat praktisnya tanpa pembuktian epsilon-delta; pembuktian formalnya menjadi bahan Buku 39.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai kekontinuan Buku 03 Bab 9 dan menjadi dasar Subbab B sampai E. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.8 keterdiferensialan dan kekontinuan; Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §1.7 kekontinuan dan keterdiferensialan.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan fungsi tidak kontinu karena turunannya tidak ada, padahal arah implikasinya hanya satu arah.</p>

  </details>

  <details>
  <summary><h3>B. Turunan sepihak dari kiri dan dari kanan</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan tidak mengulang pengertian limit satu sisi yang sudah dibahas pada Buku 03 Bab 3; di sini limit itu dipakai pada hasil bagi.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menghitung turunan sepihak dari kiri dan kanan, lalu memakai keduanya untuk memutuskan keterturunan di satu titik.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Definisi turunan kiri f′₋(a) dan turunan kanan f′₊(a)</li>
<li>Syarat keterturunan: kedua nilai itu ada dan sama</li>
<li>Contoh f(x) = |x| yang memberi −1 dan 1</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Turunan sepihak adalah limit hasil bagi yang hanya memakai h dari satu sisi. Fungsi terturunkan di satu titik bila kedua turunan sepihaknya ada dan nilainya sama.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama hitung limit dari kiri, lalu dari kanan, kemudian bandingkan hasilnya, misalnya |x| memberi −1 dan 1 di titik asal sehingga tidak terturunkan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: f(x) = |x| mempunyai turunan kiri −1 dan turunan kanan 1 di 0, sedangkan f(x) = x² mempunyai 0 dari kedua sisi. Latihan: tentukan turunan sepihak f(x) = |x − 3| di x = 3.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak mengulang pengertian limit satu sisi yang sudah dibahas pada Buku 03 Bab 3; di sini limit itu dipakai pada hasil bagi.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab A dan menjadi alat utama Bab 11 serta Bab 12. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.8 keterdiferensialan dan kekontinuan; Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §1.7 kekontinuan dan keterdiferensialan.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung kedua turunan sepihak lalu menyimpulkan terturunkan walaupun nilainya berbeda.</p>

  </details>

  <details>
  <summary><h3>C. Garis singgung tegak dan sudut tajam</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan hanya membedakan dua jenis itu; penggolongan lengkap beserta contoh tambahan dibahas pada Bab 11.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu membedakan garis singgung tegak dari sudut tajam melalui hasil limit sepihak, lalu menjelaskan akibatnya pada keterturunan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Garis singgung tegak: limit hasil bagi menuju tak hingga dari kedua sisi</li>
<li>Sudut tajam: kedua limit berhingga tetapi berbeda</li>
<li>Contoh f(x) = x^{1/3} dan f(x) = |x|</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Garis singgung tegak terjadi ketika limit hasil bagi menuju tak hingga, sedangkan sudut tajam terjadi ketika kedua limit berhingga tetapi berbeda. Keduanya membuat turunan tidak ada.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama hitung limit sepihak hasil baginya, lalu periksa apakah nilainya berhingga, kemudian tetapkan jenisnya, misalnya x^{1/3} memberi tak hingga dan |x| memberi dua nilai berhingga.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: f(x) = x^{1/3} bergaris singgung tegak di 0, sedangkan f(x) = |x| bersudut tajam di 0. Latihan: periksa perilaku hasil bagi beda hingga f(x) = |x − 1| di x = 1 dari kiri dan kanan untuk menunjukkan sudut tajam.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan hanya membedakan dua jenis itu; penggolongan lengkap beserta contoh tambahan dibahas pada Bab 11.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab B dan menjadi bahan Bab 11. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.8 keterdiferensialan dan kekontinuan; Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §1.7 kekontinuan dan keterdiferensialan.</p>
<h4>Kesalahan umum</h4>
<p>Menyebut garis singgung tegak sebagai sudut tajam, padahal yang pertama limitnya tak hingga.</p>

  </details>

  <details>
  <summary><h3>D. Pemeriksaan berurutan untuk ketakterturunan sebuah fungsi</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan tidak mengulang klasifikasi ketakkontinuan yang sudah dibahas pada Buku 03 Bab 9.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menjalankan pemeriksaan tiga langkah untuk memutuskan keterturunan sebuah fungsi di satu titik, lalu menuliskan kesimpulannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Langkah: kekontinuan, turunan sepihak, perbandingan nilainya</li>
<li>Penulisan kesimpulan beserta alasannya</li>
<li>Contoh pemeriksaan pada fungsi sepotong</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pemeriksaan berurutan adalah urutan tiga langkah yang menghemat pekerjaan: kekontinuan diperiksa lebih dahulu karena kegagalannya langsung menutup persoalan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama periksa kekontinuan, lalu hitung turunan sepihak bila perlu, kemudian bandingkan nilainya, misalnya fungsi sepotong yang kontinu tetapi bersudut tajam gagal di langkah kedua.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: f(x) = x² untuk x &lt; 1 dan 2x − 1 untuk x ≥ 1 kontinu di x = 1 dengan turunan sepihak 2 dan 2, sehingga terturunkan di sana. Latihan: periksa keterturunan fungsi bernilai x untuk x &lt; 2 dan x² untuk x ≥ 2 di x = 2.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak mengulang klasifikasi ketakkontinuan yang sudah dibahas pada Buku 03 Bab 9; di sini kekontinuan hanya dipakai sebagai saringan pertama.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab A dan B dan menjadi alat Bab 12. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.8 keterdiferensialan dan kekontinuan; Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §1.7 kekontinuan dan keterdiferensialan.</p>
<h4>Kesalahan umum</h4>
<p>Melewati pemeriksaan kekontinuan dan langsung menghitung turunan sepihak, sehingga pekerjaannya menjadi dua kali lebih panjang.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: fungsi kontinu yang turunannya berosilasi di dekat satu titik</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan berhenti pada satu contoh.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menunjukkan fungsi yang kontinu dan terturunkan di semua titik tetapi turunannya tidak kontinu, lalu menjelaskan mengapa sifat itu tidak bertentangan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Contoh fungsi dengan turunan yang berosilasi sangat cepat di dekat nol</li>
<li>Perbedaan turunan yang ada dengan turunan yang kontinu</li>
<li>Kesimpulan bahwa keterturunan tidak menjamin kekontinuan turunan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Turunan yang berosilasi adalah turunan yang nilainya berganti cepat tanpa menuju satu nilai. Fungsi semacam itu tetap terturunkan, tetapi turunannya tidak kontinu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama periksa keterturunan melalui definisi di titik itu, lalu periksa limit turunannya, kemudian bandingkan keduanya, misalnya fungsi yang memuat sin(1/x) dengan tambahan suku x² tetap terturunkan di 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: f(x) = x² sin(1/x) untuk x ≠ 0 dan f(0) = 0 terturunkan di 0 dengan f′(0) = 0, tetapi f′ berosilasi di dekat 0. Latihan: jelaskan mengapa f′ pada contoh itu tidak kontinu di 0.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan berhenti pada satu contoh; kajian tuntas sifat turunan yang tidak kontinu menjadi bahan analisis lanjut dan tidak termasuk cakupan.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menutup Bab 10 dan menjadi peringatan bahwa turunan bukan fungsi yang selalu rapi. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.8 keterdiferensialan dan kekontinuan; Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §1.7 kekontinuan dan keterdiferensialan.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan fungsi tidak terturunkan karena turunannya berosilasi, padahal nilainya di titik itu tetap ada.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Titik Tak Terturunkan: Sudut Tajam dan Garis Singgung Tegak</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengumpulkan tiga keadaan tempat turunan tidak ada, yaitu sudut tajam, garis singgung tegak, dan ketakkontinuan. Penggolongan itu berguna karena setiap keadaan menuntut penanganan berbeda pada buku-buku sesudahnya.</p>

  <details>
  <summary><h3>A. Sudut tajam sebagai titik dengan dua arah berbeda</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan tidak mengulang pemeriksaan berurutan yang sudah dibahas pada Bab 10 Subbab D.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu mengenali sudut tajam dari bentuk kurva maupun dari hasil hitungan, lalu menjelaskan akibatnya pada pemakaian turunan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Ciri sudut tajam: kedua turunan sepihak berhingga tetapi berbeda</li>
<li>Penyebab lazim: nilai mutlak atau fungsi sepotong</li>
<li>Contoh f(x) = |x| dan f(x) = |x − 2| + 1</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Sudut tajam adalah titik tempat kurva berbelok mendadak sehingga arah dari kiri dan kanan berbeda. Turunan tidak ada di titik itu, walaupun fungsinya kontinu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama cari titik tempat rumus berganti atau isi nilai mutlak nol, lalu hitung turunan sepihak, kemudian bandingkan hasilnya, misalnya |x| memberi −1 dan 1 di titik asal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: f(x) = |x − 2| + 1 bersudut tajam di (2, 1) dengan turunan sepihak −1 dan 1. Latihan: tentukan titik sudut tajam f(x) = |2x + 4|.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak mengulang pemeriksaan berurutan yang sudah dibahas pada Bab 10 Subbab D; di sini yang ditekankan penggolongan jenisnya.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Bab 10 Subbab B dan menjadi bahan Subbab B sampai E. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.8 titik tak terturunkan; Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §3.2 sudut tajam dan garis singgung tegak.</p>
<h4>Kesalahan umum</h4>
<p>Menyebut sudut tajam sebagai titik belok, padahal titik belok menuntut turunan yang ada.</p>

  </details>

  <details>
  <summary><h3>B. Garis singgung tegak sebagai titik dengan kemiringan tak berhingga</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan tidak membahas garis singgung tegak pada kurva implisit; keadaan itu sudah dibahas pada Buku 07 Bab 3.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu mengenali garis singgung tegak dari hasil limit, lalu menuliskan persamaan garisnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Ciri: limit hasil bagi menuju ∞ atau −∞ dari kedua sisi</li>
<li>Penulisan persamaan garis singgung x = a</li>
<li>Contoh f(x) = ∛x di titik asal</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Garis singgung tegak adalah garis singgung yang sejajar sumbu y, sehingga kemiringannya tidak berhingga. Pada titik itu turunan tidak ada, tetapi garis singgungnya masih dapat dituliskan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama hitung limit hasil bagi, lalu periksa apakah nilainya menuju tak hingga, kemudian tuliskan persamaan garisnya, misalnya ∛x memberi garis singgung x = 0 di titik asal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: f(x) = ∛x mempunyai garis singgung tegak x = 0, dan f(x) = √x mempunyai garis singgung tegak x = 0 pula pada ujung domainnya. Latihan: tentukan garis singgung tegak f(x) = x^{1/5}.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas garis singgung tegak pada kurva implisit; keadaan itu sudah dibahas pada Buku 07 Bab 3.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab A sebagai pembanding dan menjadi bahan Subbab C. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.8 titik tak terturunkan; Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §3.2 sudut tajam dan garis singgung tegak.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan kurva tidak mempunyai garis singgung karena turunannya tidak ada, padahal garis tegaknya tetap dapat dituliskan.</p>

  </details>

  <details>
  <summary><h3>C. Ketakkontinuan sebagai penyebab paling dasar ketakterturunan</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan tidak mengulang klasifikasi tuntas ketakkontinuan yang sudah dibahas pada Buku 03 Bab 9.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menyimpulkan ketakterturunan dari ketakkontinuan, lalu membedakan ketiga jenis ketakkontinuan yang mungkin.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Loncatan, lubang, dan asimtot sebagai tiga jenis ketakkontinuan</li>
<li>Alasan: keterturunan menuntut kekontinuan lebih dahulu</li>
<li>Contoh fungsi loncat, 1/x, dan (x² − 1)/(x − 1)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Ketakkontinuan adalah keadaan ketika nilai fungsi tidak menyatu di satu titik. Karena keterturunan menuntut kekontinuan, setiap titik ketakkontinuan pasti titik ketakterturunan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama periksa limit dua sisi dan nilai fungsinya, lalu tetapkan jenis ketakkontinuannya, kemudian simpulkan ketakterturunan tanpa menghitung hasil bagi, misalnya 1/x tidak terturunkan di 0 karena tidak terdefinisi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: fungsi loncat tidak terturunkan di titik loncatnya, 1/x tidak terturunkan di 0, dan (x² − 9)/(x − 3) tidak terturunkan di x = 3. Latihan: golongkan ketakkontinuan f(x) = 1/x² di x = 0.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak mengulang klasifikasi tuntas ketakkontinuan yang sudah dibahas pada Buku 03 Bab 9; di sini klasifikasi itu dipakai sebagai alasan.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Bab 10 Subbab A dan Buku 03 Bab 9. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.8 titik tak terturunkan; Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §3.2 sudut tajam dan garis singgung tegak.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan fungsi terturunkan di titik yang hanya mempunyai limit sepihak, padahal kekontinuan menuntut kedua sisinya.</p>

  </details>

  <details>
  <summary><h3>D. Peta keputusan menggolongkan jenis titik tak terturunkan</h3></summary>

  
<p><strong>Catatan:</strong> Peta ini menggolongkan bentuk aljabar dan geometri titik tak terturunkan (sudut tajam, garis singgung tegak, dan ketakkontinuan); uji sepihak berurutan dibahas di Bab 10D.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menggolongkan jenis titik tak terturunkan secara langsung dari ciri aljabar rumus dan bentuk geometris grafiknya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Langkah: kekontinuan, kemiringan sepihak, jenis titik</li>
<li>Penulisan kesimpulan yang menyebut golongannya</li>
<li>Contoh pemeriksaan menyeluruh pada satu fungsi sepotong</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Peta keputusan penggolongan mengelompokkan titik tak terturunkan berdasarkan ciri aljabar rumus dan bentuk geometris grafiknya: tanda nilai mutlak atau sambungan bergradien beda memberi sudut tajam, akar ganjil/pangkat pecahan dengan penyebut turunan nol memberi garis singgung tegak, dan penyebut fungsi nol atau loncatan memberi ketakkontinuan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama periksa kekontinuan, lalu hitung kemiringan sepihak bila kontinu, kemudian tetapkan golongannya, misalnya fungsi sepotong yang kontinu tetapi bersudut tajam digolongkan sudut tajam.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: f(x) = x + |x| tidak terturunkan di 0 karena kemiringan sepihaknya 0 dan 2, sehingga digolongkan sudut tajam. Latihan: periksa f(x) = x|x| di titik asal dan tentukan golongannya.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan berbatas pada tiga golongan yang dibahas pada bab ini; keadaan turunan yang berosilasi sudah disinggung pada Bab 10 Subbab E.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab A sampai C dan menjadi alat Bab 18. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.8 titik tak terturunkan; Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §3.2 sudut tajam dan garis singgung tegak.</p>
<h4>Kesalahan umum</h4>
<p>Melaporkan titik tak terturunkan tanpa golongannya, sehingga pembaca tidak tahu penanganan yang tepat.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: titik tak terturunkan pada fungsi yang tetap dipakai pada buku lain</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan berhenti pada pengaruhnya; penanganan tuntasnya menjadi isi Buku 05 dan Buku 06 dan tidak diulang di sini.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan akibat titik tak terturunkan pada alat buku lain, lalu menyebutkan pemeriksaan yang perlu dilakukan sebelum alat itu dipakai.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Akibat pada pencarian titik kritis dan uji turunan</li>
<li>Akibat pada hampiran linear dan garis singgung</li>
<li>Pemeriksaan awal yang mencegah pemakaian alat yang tidak sah</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Titik tak terturunkan membatasi pemakaian alat yang menuntut turunan. Karena itu alat semacam uji turunan pertama dan hampiran linear hanya boleh dipakai setelah titik itu diperiksa tersendiri.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama tandai semua titik tak terturunkan pada domain, lalu periksa apakah alat yang akan dipakai menuntut turunan di titik itu, kemudian tangani titik itu secara terpisah, misalnya |x| di 0 menuntut pemeriksaan manual sebagai titik minimum.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: titik kritis fungsi |x| di 0 tidak dapat ditemukan melalui f′ = 0, sehingga harus dicatat sebagai titik tak terturunkan yang tetap menjadi calon ekstrem. Latihan: sebutkan dua alat yang tidak dapat dipakai di titik sudut tajam.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan berhenti pada pengaruhnya; penanganan tuntasnya menjadi isi Buku 05 dan Buku 06 dan tidak diulang di sini.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menutup Bab 11 dan menjadi bekal Bab 19. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.8 titik tak terturunkan; Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §3.2 sudut tajam dan garis singgung tegak.</p>
<h4>Kesalahan umum</h4>
<p>Mencari titik kritis hanya melalui f′ = 0, sehingga titik tak terturunkan yang menjadi ekstrem sering terlewat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Turunan Fungsi Sepotong dan Fungsi Nilai Mutlak</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan aturan turunan pada fungsi yang rumusnya berganti di beberapa titik. Pekerjaannya terdiri atas dua bagian: menurunkan setiap cabang secara terpisah, lalu memeriksa titik sambungnya dengan turunan sepihak.</p>

  <details>
  <summary><h3>A. Turunan fungsi sepotong pada tiap cabang</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan tidak membahas fungsi sepotong dengan tak hingga cabang; pola umumnya sama dan tidak ditambah di sini.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menurunkan setiap cabang fungsi sepotong, lalu menyatakan hasilnya sebagai fungsi sepotong pula.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penurunan cabang dilakukan di dalam selangnya masing-masing</li>
<li>Penulisan hasil sebagai fungsi sepotong dengan titik sambung terbuka</li>
<li>Contoh fungsi bernilai x² untuk x < 1 dan 2x untuk x ≥ 1</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Fungsi sepotong adalah fungsi yang rumusnya berbeda pada selang berbeda. Turunannya diperoleh dengan menurunkan setiap cabang di dalam selangnya sendiri.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama turunkan cabang pertama pada selangnya, lalu cabang kedua, kemudian tuliskan hasilnya sebagai fungsi sepotong, misalnya x² menjadi 2x untuk x &lt; 1 dan 2x menjadi 2 untuk x ≥ 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: f(x) = x² untuk x &lt; 1 dan 2x untuk x ≥ 1 mempunyai f′(x) = 2x untuk x &lt; 1 dan 2 untuk x &gt; 1. Latihan: turunkan f(x) = x + 1 untuk x &lt; 0 dan x² untuk x ≥ 0.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas fungsi sepotong dengan tak hingga cabang; pola umumnya sama dan tidak ditambah di sini.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai turunan Bab 2 dan menjadi dasar Subbab B sampai E. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.8 turunan fungsi sepotong dan nilai mutlak; Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §1.7 keterdiferensialan di titik sambung.</p>
<h4>Kesalahan umum</h4>
<p>Menurunkan cabang di luar selangnya, sehingga hasilnya berlaku di tempat yang salah.</p>

  </details>

  <details>
  <summary><h3>B. Syarat turunan di titik sambung dua cabang</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan memakai turunan sepihak yang sudah dibangun pada Bab 10 Subbab B dan tidak mengulang definisinya.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu memeriksa keberadaan turunan di titik sambung dengan membandingkan turunan sepihak, lalu menetapkan nilai turunan di titik itu.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Dua syarat: kesamaan nilai fungsi dan kesamaan turunan sepihak</li>
<li>Penetapan nilai turunan di titik sambung bila kedua syarat terpenuhi</li>
<li>Contoh sambungan halus dan sambungan bersudut</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Titik sambung adalah titik tempat rumus fungsi berganti. Turunan di titik itu ada bila fungsinya kontinu dan kedua turunan sepihaknya bernilai sama.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama periksa kesamaan nilai fungsi, lalu hitung turunan sepihak dari kedua cabang, kemudian bandingkan hasilnya, misalnya x² dan 2x bertemu di x = 1 dengan turunan 2 dari kedua sisi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: f(x) = x³ untuk x &lt; 1 dan 3x − 2 untuk x ≥ 1 terturunkan di x = 1 karena f(1) = 1 dan kedua turunan sepihaknya bernilai 3. Latihan: periksa f(x) = x² untuk x &lt; 2 dan 4x − 3 untuk x ≥ 2.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan memakai turunan sepihak yang sudah dibangun pada Bab 10 Subbab B dan tidak mengulang definisinya.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Bab 10 dan menjadi bahan Subbab C. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.8 turunan fungsi sepotong dan nilai mutlak; Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §1.7 keterdiferensialan di titik sambung.</p>
<h4>Kesalahan umum</h4>
<p>Memeriksa kesamaan nilai fungsi tetapi tidak memeriksa turunan sepihak, sehingga sambungan bersudut dikira halus.</p>

  </details>

  <details>
  <summary><h3>C. Turunan fungsi nilai mutlak berdasarkan daerah tandanya</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan tidak membahas nilai mutlak berlapis; keadaan itu dikerjakan dengan pola yang sama dan tidak ditambah di sini.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menurunkan fungsi nilai mutlak dengan memecah daerah tandanya, lalu menuliskan hasilnya sebagai fungsi tanda.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penulisan |x| sebagai x dan −x pada dua daerah tanda</li>
<li>Turunan |x| yang sama dengan x/|x| untuk x ≠ 0</li>
<li>Contoh |x − 3| dan |x² − 4|</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Turunan nilai mutlak adalah fungsi tanda, yaitu 1 pada daerah positif dan −1 pada daerah negatif. Di titik tempat isinya nol, turunannya tidak ada.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama tentukan titik nol isi nilai mutlak, lalu pecah daerah tandanya, kemudian turunkan setiap daerah, misalnya |x| memberi 1 untuk x &gt; 0 dan −1 untuk x &lt; 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: f(x) = |x − 3| mempunyai turunan 1 untuk x &gt; 3 dan −1 untuk x &lt; 3, sedangkan f(x) = |x² − 4| berganti tanda di x = ±2. Latihan: turunkan f(x) = |2x − 6| pada kedua daerah tandanya.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas nilai mutlak berlapis; keadaan itu dikerjakan dengan pola yang sama dan tidak ditambah di sini.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab A dan menjadi bahan Bab 18. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.8 turunan fungsi sepotong dan nilai mutlak; Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §1.7 keterdiferensialan di titik sambung.</p>
<h4>Kesalahan umum</h4>
<p>Menurunkan |x| sebagai 1 di semua titik, sehingga titik nol yang bermasalah tidak pernah tercatat.</p>

  </details>

  <details>
  <summary><h3>D. Turunan fungsi tangga dan fungsi lantai</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan hanya menyebut sifat itu sebagai contoh; penerapannya pada soal terapan tidak dibahas karena di luar cakupan buku ini.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan mengapa turunan fungsi tangga dan fungsi lantai bernilai nol hampir di mana-mana, lalu menyebutkan titik tempat turunannya tidak ada.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Fungsi tangga yang bernilai tetap pada setiap selang</li>
<li>Fungsi lantai yang meloncat di setiap bilangan bulat</li>
<li>Kesimpulan: turunan nol di antara loncatan, tidak ada di titik loncatan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Fungsi tangga adalah fungsi yang bernilai tetap pada setiap selang dan berubah nilai di titik-titik tertentu. Fungsi lantai adalah contohnya, dengan loncatan di setiap bilangan bulat.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama tandai titik loncatannya, lalu periksa nilai fungsi di antara loncatan, kemudian simpulkan turunannya, misalnya fungsi lantai mempunyai turunan 0 di antara dua bilangan bulat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: fungsi lantai ⌊x⌋ mempunyai turunan 0 pada (0, 1) dan tidak terturunkan di setiap bilangan bulat. Latihan: tentukan turunan fungsi tangga yang bernilai 2 pada [0, 1) dan 5 pada [1, 3).</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan hanya menyebut sifat itu sebagai contoh; penerapannya pada soal terapan tidak dibahas karena di luar cakupan buku ini.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab A dan menjadi bahan pemeriksaan Bab 18. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.8 turunan fungsi sepotong dan nilai mutlak; Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §1.7 keterdiferensialan di titik sambung.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan fungsi tangga terturunkan di titik loncatan karena turunannya nol di antara loncatan.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: titik sambung yang kontinu tetapi turunannya meloncat</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan berhenti pada pemeriksaan kekontinuan turunan; akibatnya pada kecekungan dibahas pada Buku 06 Bab 4 dan tidak diulang.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menunjukkan titik sambung yang kontinu dengan turunan yang meloncat, lalu menjelaskan akibatnya pada alat yang menuntut turunan kedua.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Contoh sambungan yang halus pada orde nol tetapi tidak pada orde satu</li>
<li>Perbedaan sambungan halus dan sambungan bersudut</li>
<li>Akibat pada uji kecekungan di sekitar titik sambung</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Turunan yang meloncat adalah keadaan ketika fungsi kontinu dan terturunkan di titik sambung, tetapi turunannya sendiri tidak kontinu di sana. Keadaan itu sering muncul pada fungsi sepotong yang dirancang menyamakan kemiringan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama periksa kesamaan nilai fungsi, lalu kesamaan turunan sepihak, kemudian periksa kekontinuan turunannya, misalnya sambungan yang menyamakan kemiringan tetapi tidak menyamakan turunan keduanya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: fungsi bernilai x² + 1 untuk x &lt; 2 dan 4x − 3 untuk x ≥ 2 terturunkan di x = 2 dengan f′(2) = 4, tetapi f″ meloncat dari 2 menjadi 0 di sana. Latihan: periksa kekontinuan turunan pada sambungan x³ dan 3x − 2 di x = 1.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan berhenti pada pemeriksaan kekontinuan turunan; akibatnya pada kecekungan dibahas pada Buku 06 Bab 4 dan tidak diulang.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menutup Bab 12 dan menegaskan bahwa keterturunan tidak menjamin turunan yang kontinu. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.8 turunan fungsi sepotong dan nilai mutlak; Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §1.7 keterdiferensialan di titik sambung.</p>
<h4>Kesalahan umum</h4>
<p>Memakai uji turunan kedua di sekitar titik sambung tanpa memeriksa kekontinuan turunannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Turunan Kurva Parametrik</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan kurva yang kedua koordinatnya dinyatakan melalui satu parameter. Karena y tidak lagi dituliskan sebagai fungsi x, kemiringannya diperoleh dari perbandingan dua laju terhadap parameter, dan perbandingan itu dapat gagal di titik tertentu.</p>

  <details>
  <summary><h3>A. Kurva parametrik dan parameter sebagai peubah penentu</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan tidak membahas penghapusan parameter secara umum.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu membaca kurva parametrik sebagai pasangan fungsi satu parameter, lalu menjelaskan mengapa kemiringannya tidak dihitung terhadap x secara langsung.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Bentuk x = f(t) dan y = g(t) beserta domain parameternya</li>
<li>Pembacaan t sebagai peubah yang menentukan letak titik</li>
<li>Contoh x = t², y = t³ yang membentuk kurva setengah parabola</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kurva parametrik adalah kurva yang titik-titiknya dinyatakan melalui satu parameter t. Kedua koordinat bergantung pada t, sehingga y tidak lagi dituliskan sebagai fungsi x.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama tentukan domain parameternya, lalu hitung beberapa titik dengan memasukkan nilai t, kemudian gambar arah kurvanya, misalnya x = t² dan y = t³ hanya memberi x ≥ 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: x = t² dan y = t³ memberi titik (0, 0), (1, 1), (4, 8) untuk t = 0, 1, 2. Latihan: tentukan lima titik pada x = t + 1, y = t² untuk t = −2 sampai 2.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas penghapusan parameter secara umum; penghapusan itu dipakai hanya sebagai pemeriksaan dan tidak dituntut selalu.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai notasi fungsi Buku 01 Bab 15 dan menjadi dasar Subbab B sampai E. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §10.1–10.2 kurva parametrik dan turunannya; Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §7.1–7.2 kalkulus kurva parametrik.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap tanda parameter sama dengan arah sumbu x, sehingga arah kurvanya tergambar terbalik.</p>

  </details>

  <details>
  <summary><h3>B. Turunan pertama kurva parametrik sebagai hasil bagi dua laju</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan menurunkan rumus itu melalui aturan rantai secara singkat; penurunan tuntasnya tidak dituntut di sini.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menghitung kemiringan kurva parametrik dengan membagi laju y terhadap parameter dengan laju x terhadap parameter.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Bentuk dy/dx = (dy/dt)/(dx/dt)</li>
<li>Penghitungan kedua laju secara terpisah sebelum dibagi</li>
<li>Contoh x = t², y = t³ yang memberi dy/dx = 1,5t</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kemiringan kurva parametrik adalah hasil bagi dua laju terhadap parameter. Pembagian itu sah selama laju x tidak nol di titik yang dibahas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama hitung dy/dt, lalu hitung dx/dt, kemudian bagikan keduanya, misalnya x = t² dan y = t³ memberi 3t²/(2t) = 1,5t.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada x = cos t dan y = sin t, dy/dx = cos t/(−sin t) = −cot t; di t = π/4 kemiringannya −1, dan di t = π/3 kemiringannya −1/√3 ≈ −0,5774. Latihan: tentukan dy/dx untuk x = t + 1, y = t² pada t = 3.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan menurunkan rumus itu melalui aturan rantai secara singkat; penurunan tuntasnya tidak dituntut di sini.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai aturan rantai Bab 3 dan menjadi dasar Subbab C sampai E. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §10.1–10.2 kurva parametrik dan turunannya; Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §7.1–7.2 kalkulus kurva parametrik.</p>
<h4>Kesalahan umum</h4>
<p>Membagi kedua laju dengan urutan terbalik, sehingga kemiringannya menjadi kebalikannya.</p>

  </details>

  <details>
  <summary><h3>C. Garis singgung dan garis mendatar pada kurva parametrik</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan tidak membahas garis singgung tegak secara rinci; syaratnya bertukar peran dan dibahas pada Subbab E.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menyusun garis singgung kurva parametrik di satu nilai parameter, lalu menentukan titik dengan garis singgung mendatar.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penyusunan garis singgung dari titik dan kemiringan pada satu t</li>
<li>Syarat garis singgung mendatar: dy/dt = 0 dan dx/dt ≠ 0</li>
<li>Contoh x = t², y = t³ − 3t</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Garis singgung kurva parametrik disusun dari titik (x(t), y(t)) dan kemiringan dy/dx pada nilai t itu. Garisnya mendatar ketika laju y nol sementara laju x tidak nol.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama hitung titik dan kemiringan pada t yang diminta, lalu susun persamaannya, kemudian periksa syarat mendatar melalui dy/dt, misalnya y = t³ − 3t memberi dy/dt nol di t = ±1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada x = t² dan y = t³ − 3t, garis singgungnya mendatar di t = ±1, yaitu di titik (1, −2) dan (1, 2). Latihan: tentukan titik dengan garis singgung mendatar pada x = t, y = t² − 4t.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas garis singgung tegak secara rinci; syaratnya bertukar peran dan dibahas pada Subbab E.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab B dan menjadi bahan Subbab D. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §10.1–10.2 kurva parametrik dan turunannya; Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §7.1–7.2 kalkulus kurva parametrik.</p>
<h4>Kesalahan umum</h4>
<p>Menetapkan garis singgung mendatar hanya dari dy/dt tanpa memeriksa dx/dt, sehingga titik dengan kedua laju nol ikut dilaporkan.</p>

  </details>

  <details>
  <summary><h3>D. Turunan kedua kurva parametrik</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan berhenti pada orde dua; turunan orde lebih tinggi jarang dipakai dan memerlukan pola yang sama berulang.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menghitung turunan kedua kurva parametrik dengan membagi laju perubahan dy/dx terhadap parameter dengan laju x.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Bentuk d²y/dx² = (d/dt(dy/dx))/(dx/dt)</li>
<li>Keharusan menurunkan dy/dx terhadap parameter sebelum dibagi</li>
<li>Contoh x = t², y = t³ yang memberi turunan kedua 3/(4t)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Turunan kedua kurva parametrik diperoleh dengan menurunkan dy/dx terhadap parameter lebih dahulu, lalu membaginya dengan dx/dt. Urutan itu penting karena dy/dx masih bergantung pada t.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama hitung dy/dx, lalu turunkan hasilnya terhadap t, kemudian bagi dengan dx/dt, misalnya 1,5t menurunkan menjadi 1,5 dan dibagi 2t memberi 3/(4t).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada x = t² + 1 dan y = t³ − t, dy/dx = (3t² − 1)/(2t) dan d²y/dx² = (3t² + 1)/(4t³); di t = 1 nilainya d²y/dx² = 4/4 = 1. Latihan: tentukan d²y/dx² untuk x = t, y = t² di t = 1.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan berhenti pada orde dua; turunan orde lebih tinggi jarang dipakai dan memerlukan pola yang sama berulang.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab B dan Buku 06 Bab 4 sebagai pemakaiannya. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §10.1–10.2 kurva parametrik dan turunannya; Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §7.1–7.2 kalkulus kurva parametrik.</p>
<h4>Kesalahan umum</h4>
<p>Membagi dy/dx dengan dx/dt tanpa menurunkannya lebih dahulu, sehingga hasilnya bukan turunan kedua.</p>

  </details>

  <details>
  <summary><h3>E. Panjang busur sebagai penerapan laju parameter</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan hanya menyusun bentuknya; penghitungan nilai panjang busur memerlukan integral dan menjadi bahan buku lanjutan.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menyusun bentuk panjang busur kurva parametrik dari kedua lajunya, lalu menjelaskan arti setiap faktornya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Bentuk panjang busur dengan akar dari jumlah kuadrat kedua laju</li>
<li>Pembacaan bentuk itu sebagai penjumlahan dua sumbangan arah</li>
<li>Contoh busur x = t², y = t³ untuk t dari 0 sampai 1</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Panjang busur kurva parametrik adalah panjang lintasan yang ditempuh ketika parameter berjalan pada selangnya. Bentuknya memuat akar dari jumlah kuadrat kedua laju terhadap parameter.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama hitung kedua laju, lalu susun akar jumlah kuadratnya, kemudian tuliskan bentuk panjang busurnya, misalnya x = t² dan y = t³ memberi akar dari 4t² + 9t⁴.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk gerak melingkar x = 3 cos t dan y = 3 sin t, laju sesaat sepanjang lintasan ialah ds/dt = √((−3 sin t)² + (3 cos t)²) = 3 satuan per detik (integral panjang busur dibahas di Buku 09/10). Latihan: hitung laju sesaat ds/dt untuk x = 2t, y = t² pada t = 1,5.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan hanya menyusun bentuknya; penghitungan nilai panjang busur memerlukan integral dan menjadi bahan buku lanjutan.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab B dan menjadi jembatan ke buku integral. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §10.1–10.2 kurva parametrik dan turunannya; Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §7.1–7.2 kalkulus kurva parametrik.</p>
<h4>Kesalahan umum</h4>
<p>Menjumlahkan kedua laju tanpa mengkuadratkannya, sehingga hasilnya bukan panjang lintasan.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: titik parametrik tempat laju mendatarnya bernilai nol</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan berhenti pada penetapan garis tegak.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menunjukkan titik tempat dx/dt = 0 sehingga kemiringannya tidak berhingga, lalu menentukan persamaan garis singgung tegaknya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Syarat garis singgung tegak: dx/dt = 0 dan dy/dt ≠ 0</li>
<li>Keadaan ketika kedua laju nol yang memerlukan pemeriksaan lanjutan</li>
<li>Contoh x = t², y = t di t = 0</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Laju mendatar nol adalah keadaan ketika dx/dt = 0, sehingga hasil bagi kemiringan menjadi tak berhingga dan garis singgungnya tegak. Bila kedua laju nol, titik itu memerlukan pemeriksaan tersendiri.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama periksa dx/dt, lalu periksa dy/dt di titik yang sama, kemudian tetapkan garis singgungnya, misalnya x = t² memberi dx/dt = 0 di t = 0 sehingga garis singgungnya x = 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada x = t² dan y = t, titik t = 0 memberi garis singgung tegak x = 0, sedangkan pada x = t³ dan y = t³ kedua laju nol sehingga titiknya memerlukan pemeriksaan lanjutan. Latihan: tentukan garis singgung tegak x = t² − 1, y = t³.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan berhenti pada penetapan garis tegak; penanganan titik dengan kedua laju nol dibahas pada Buku 07 Bab 6 dengan pendekatan yang lebih umum.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menutup Bab 13 dan menyiapkan Bab 14. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §10.1–10.2 kurva parametrik dan turunannya; Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §7.1–7.2 kalkulus kurva parametrik.</p>
<h4>Kesalahan umum</h4>
<p>Menyebut titik dengan kedua laju nol sebagai titik teratur, padahal kemiringannya belum dapat ditetapkan di sana.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Laju Berkaitan pada Soal Geometri</h2></summary>

<p><strong>Catatan:</strong> Bab ini menghubungkan dua laju perubahan yang terikat oleh satu persamaan geometri. Langkah tersulitnya selalu sama, yaitu memilih persamaan pengikat yang hanya memuat besaran yang berubah, lalu menurunkannya terhadap waktu.</p>

  <details>
  <summary><h3>A. Laju berkaitan: menghubungkan laju dua besaran yang berubah bersama</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan tidak membahas laju berkaitan pada besaran yang tidak terikat satu persamaan.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan pengertian laju berkaitan, lalu menuliskan hubungan dua laju melalui penurunan persamaan pengikat terhadap waktu.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pengertian laju berkaitan sebagai dua laju yang terikat satu persamaan</li>
<li>Penurunan persamaan pengikat terhadap waktu, bukan terhadap peubah ruang</li>
<li>Contoh luas persegi yang bertambah karena sisinya bertambah</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Laju berkaitan adalah pasangan laju perubahan yang dihubungkan oleh satu persamaan. Bila satu besaran berubah, besaran lain yang terikat harus ikut berubah dengan laju yang dapat dihitung.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama tulis persamaan pengikatnya, lalu turunkan kedua ruas terhadap waktu, kemudian masukkan laju yang diketahui, misalnya A = s² memberi dA/dt = 2s ds/dt.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: bila sisi persegi bertambah 0,5 cm per detik pada s = 4 cm, luasnya bertambah 4 cm² per detik. Latihan: tentukan laju pertambahan luas persegi pada s = 10 cm bila sisinya bertambah 0,2 cm per detik.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas laju berkaitan pada besaran yang tidak terikat satu persamaan; keadaan itu memerlukan dua persamaan dan tidak termasuk cakupan bab ini.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai aturan rantai Bab 3 dan menjadi dasar Subbab B sampai E. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.9 laju berkaitan; Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §4.1 laju berkaitan.</p>
<h4>Kesalahan umum</h4>
<p>Menurunkan persamaan terhadap x bukan terhadap waktu, sehingga hasilnya bukan laju perubahan terhadap waktu.</p>

  </details>

  <details>
  <summary><h3>B. Menyusun model laju berkaitan pada soal geometri</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan berbatas pada soal yang persamaan pengikatnya sudah jelas dari gambar.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menyusun model laju berkaitan dari soal cerita melalui lima langkah, mulai dari gambar sampai penyelesaian.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Langkah: gambar, tetapkan besaran, tulis persamaan, turunkan, masukkan nilai</li>
<li>Penetapan besaran yang diketahui dan yang ditanyakan sebelum menurunkan</li>
<li>Contoh tangga yang bersandar pada dinding</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Model laju berkaitan adalah susunan persamaan yang menghubungkan besaran-besaran pada soal. Penyusunannya menuntut penetapan besaran lebih dahulu agar penurunan tidak memuat besaran yang tidak berubah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama gambar keadaannya, lalu tetapkan besaran yang berubah, kemudian tulis persamaan pengikatnya dan turunkan, misalnya tangga bersandar memberi x² + y² = 25.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: tangga panjang 5 m yang kakinya bergeser 0,5 m per detik pada jarak 3 m membuat ujung atasnya turun 0,375 m per detik. Latihan: tentukan laju turun ujung tangga ketika kakinya berjarak 4 m.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan berbatas pada soal yang persamaan pengikatnya sudah jelas dari gambar; soal yang menuntut persamaan tambahan tidak dibahas di sini.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab A dan menjadi bahan Subbab C. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.9 laju berkaitan; Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §4.1 laju berkaitan.</p>
<h4>Kesalahan umum</h4>
<p>Memasukkan nilai besaran yang berubah terlalu awal, sehingga persamaannya menjadi tetapan dan tidak dapat diturunkan.</p>

  </details>

  <details>
  <summary><h3>C. Laju berkaitan pada bangun ruang: tabung dan bola</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan tidak membahas soal dengan dua ukuran yang berubah sekaligus tanpa hubungan tambahan.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menyelesaikan soal laju berkaitan pada tabung dan bola, lalu menyatakan hasilnya dengan satuan yang tepat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Persamaan isi tabung V = πr²h dengan jari-jari atau tinggi tetap</li>
<li>Persamaan isi bola V = (4/3)πr³ untuk bola yang mengembang</li>
<li>Contoh bola yang jari-jarinya bertambah 0,5 cm per detik</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Laju berkaitan pada bangun ruang menghubungkan laju perubahan isi dengan laju perubahan ukurannya. Persamaan pengikatnya adalah rumus isi bangun tersebut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama tulis rumus isinya, lalu turunkan terhadap waktu dengan memperhatikan besaran mana yang berubah, kemudian masukkan nilainya, misalnya V = (4/3)πr³ memberi dV/dt = 4πr² dr/dt.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: bola berjari-jari 10 cm yang jari-jarinya bertambah 0,5 cm per detik menambah isinya 200π ≈ 628,3 cm³ per detik. Latihan: tentukan laju pertambahan isi tabung berjari-jari 3 cm yang tingginya bertambah 2 cm per detik.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas soal dengan dua ukuran yang berubah sekaligus tanpa hubungan tambahan; keadaan itu memerlukan persamaan kedua dan tidak dibahas di sini.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab B dan menjadi bahan Subbab D. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.9 laju berkaitan; Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §4.1 laju berkaitan.</p>
<h4>Kesalahan umum</h4>
<p>Menurunkan rumus isi dengan menganggap jari-jari tetap, sehingga hasilnya nol dan soal tidak terselesaikan.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa tanda dan kewajaran hasil laju berkaitan</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan berhenti pada pemeriksaan tanda dan besar.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu memeriksa tanda dan besar hasil laju berkaitan, lalu menjelaskan mengapa hasil yang tandanya salah pasti keliru.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tanda negatif untuk besaran yang mengecil</li>
<li>Pemeriksaan besar hasil melalui perbandingan dengan laju yang diketahui</li>
<li>Contoh laju turun ujung tangga yang harus negatif</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pemeriksaan kewajaran adalah kegiatan memastikan tanda dan besar hasil sesuai dengan keadaan soal. Tanda menunjukkan arah perubahan, sedangkan besar menunjukkan seberapa cepat.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama tentukan arah perubahan yang diharapkan, lalu bandingkan dengan tanda hasil, kemudian periksa besarnya, misalnya ujung tangga yang turun harus memberi tanda negatif.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada tangga 5 m bersandar saat x = 3 m, y = 4 m, dan dx/dt = 0,6 m/detik, persamaan x(dx/dt) + y(dy/dt) = 0 memberi dy/dt = −(3·0,6)/4 = −0,45 m/detik; hasil positif langsung menandakan kesalahan tanda karena ujung atas seharusnya turun. Latihan: periksa tanda hasil laju isi bola yang mengempis.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan berhenti pada pemeriksaan tanda dan besar; pemeriksaan ketelitian angka tidak dituntut karena soal laju berkaitan biasanya memakai angka sederhana.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab C dan menjadi kebiasaan pada Bab 17. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.9 laju berkaitan; Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §4.1 laju berkaitan.</p>
<h4>Kesalahan umum</h4>
<p>Melaporkan laju sebagai bilangan positif tanpa arah, sehingga pembaca tidak tahu besaran itu membesar atau mengecil.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: soal laju berkaitan yang menuntut jarak dan sudut</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan berhenti pada persamaan jarak dan sudut sederhana; soal yang menuntut geometri rumit tidak termasuk cakupan.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menyelesaikan soal laju berkaitan yang memuat jarak dua benda atau sudut pandang, lalu menjelaskan peran aturan rantai di dalamnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Persamaan jarak dua benda yang bergerak tegak lurus</li>
<li>Persamaan sudut pandang yang memuat tangen</li>
<li>Contoh dua kapal yang bergerak saling tegak lurus</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Soal jarak dan sudut menuntut persamaan pengikat yang memuat akar atau fungsi trigonometri. Penurunannya memakai aturan rantai pada akar atau pada fungsi trigonometri tersebut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama tulis persamaan jaraknya, lalu turunkan dengan aturan rantai, kemudian masukkan nilainya, misalnya D² = x² + y² memberi 2D dD/dt = 2x dx/dt + 2y dy/dt.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: dua kapal pada jarak 3 km dan 4 km yang bergerak saling menjauh dengan laju 2 dan 3 km/jam membuat jaraknya bertambah 3,6 km/jam. Latihan: tentukan laju pertambahan jarak bila kedua kapal berjarak 6 km dan 8 km.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan berhenti pada persamaan jarak dan sudut sederhana; soal yang menuntut geometri rumit tidak termasuk cakupan.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menutup Bab 14 dan menyiapkan Bab 15. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.9 laju berkaitan; Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §4.1 laju berkaitan.</p>
<h4>Kesalahan umum</h4>
<p>Menurunkan akar tanpa aturan rantai, sehingga penyebut 2D hilang dan hasilnya menjadi dua kali lipat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Aturan Rantai Berlapis dan Strategi Memilih Aturan</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengubah kumpulan aturan menjadi cara kerja: membaca struktur terluar fungsi, menentukan aturan mana yang dipakai lebih dahulu, lalu menyusun urutan lapisan. Tanpa strategi ini, fungsi majemuk sering diturunkan dengan aturan yang salah walaupun setiap aturan sudah dihafal.</p>

  <details>
  <summary><h3>A. Membaca struktur terluar sebuah fungsi majemuk</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan tidak membahas fungsi dengan struktur yang benar-benar tumpang tindih tanpa bentuk baku.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menandai operasi terluar sebuah fungsi majemuk, lalu menyebutkan aturan yang dipakai lebih dahulu.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Operasi terluar sebagai penentu aturan pertama</li>
<li>Urutan lazim: pangkat, hasil kali, hasil bagi, komposisi</li>
<li>Contoh y = sin(x²) dan y = sin²x yang struktur terluarnya berbeda</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Struktur terluar adalah operasi yang terakhir dikerjakan ketika fungsi dihitung. Operasi itulah yang menentukan aturan pertama, sedangkan bagian dalamnya ditangani kemudian.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama tulis fungsi dalam bentuk yang menunjukkan operasi terluarnya, lalu tentukan aturannya, kemudian tandai bagian dalamnya, misalnya sin(x²) berstruktur komposisi sedangkan sin²x berstruktur pangkat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: y = sin(x²) diturunkan dengan aturan rantai menjadi 2x cos(x²), sedangkan y = sin²x diturunkan menjadi 2 sin x cos x. Latihan: tentukan struktur terluar y = e^{x²} dan y = (e^x)².</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas fungsi dengan struktur yang benar-benar tumpang tindih tanpa bentuk baku; fungsi semacam itu ditulis ulang lebih dahulu.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai aturan dasar Bab 3 dan Bab 5 serta menjadi dasar Subbab B sampai E. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.4 aturan rantai berlapis; Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §2.5–2.6 aturan rantai dan fungsi logaritma.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap sin(x²) dan sin²x sama, sehingga aturan yang dipakai tertukar dan hasilnya salah.</p>

  </details>

  <details>
  <summary><h3>B. Komposisi bersarang tiga lapis dan urutan aturan rantainya</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan berbatas pada tiga lapisan; komposisi lebih dalam dikerjakan dengan pola yang sama dan tidak menambah aturan baru.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menurunkan komposisi tiga lapis dengan mengalikan turunan setiap lapisan menurut urutan dari luar ke dalam.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perkalian tiga faktor: turunan lapisan luar, tengah, dan dalam</li>
<li>Pemeriksaan jumlah faktor sebagai pemeriksaan kelengkapan</li>
<li>Contoh y = √(1 + sin(3x))</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Komposisi tiga lapis menuntut aturan rantai yang dipakai dua kali. Hasilnya memuat tiga faktor, satu untuk setiap lapisan, dan jumlah faktor itu menjadi pemeriksaan kelengkapan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama tandai ketiga lapisan, lalu turunkan dari luar ke dalam, kemudian kalikan semuanya, misalnya √(1 + sin 3x) memberi tiga faktor dengan hasil cos(3x) di salah satunya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: y = √(1 + sin 3x) mempunyai y′ = 3 cos(3x)/(2√(1 + sin 3x)). Latihan: turunkan y = (1 + cos(2x))³.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan berbatas pada tiga lapisan; komposisi lebih dalam dikerjakan dengan pola yang sama dan tidak menambah aturan baru.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai aturan rantai Bab 3 dan menjadi bahan Subbab C. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.4 aturan rantai berlapis; Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §2.5–2.6 aturan rantai dan fungsi logaritma.</p>
<h4>Kesalahan umum</h4>
<p>Menghasilkan dua faktor untuk komposisi tiga lapis, sehingga turunan lapisan terdalam hilang.</p>

  </details>

  <details>
  <summary><h3>C. Menggabungkan aturan hasil bagi dengan aturan rantai</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan tidak mengulang bentuk aturan hasil bagi yang sudah dibahas pada Bab 5; di sini yang dilatih urutannya.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menurunkan fungsi yang memuat hasil bagi sekaligus komposisi dengan menyusun urutan aturan yang tepat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Aturan hasil bagi di luar dan aturan rantai di dalam</li>
<li>Penurunan pembilang dan penyebut secara terpisah lebih dahulu</li>
<li>Contoh y = (x² + 1)³/(x − 1)²</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Penggabungan aturan terjadi ketika sebuah fungsi memuat hasil bagi yang pembilang atau penyebutnya berupa komposisi. Urutan kerjanya: turunkan bagian dalam lebih dahulu, lalu susun aturan hasil bagi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama turunkan pembilang dengan aturan rantai, lalu penyebutnya, kemudian susun aturan hasil bagi, misalnya (x² + 1)³ memberi 6x(x² + 1)².</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: y = (x² + 1)³/(x − 1)² memberi y′ = [6x(x² + 1)²(x − 1)² − 2(x − 1)(x² + 1)³]/(x − 1)⁴; pada x = 2 nilainya y′(2) = (6·2·25·1 − 2·1·125)/1 = 300 − 250 = 50. Latihan: turunkan y = √(x)/(x² + 1).</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak mengulang bentuk aturan hasil bagi yang sudah dibahas pada Bab 5; di sini yang dilatih urutannya.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Bab 5 Subbab D dan menjadi bahan Subbab D. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.4 aturan rantai berlapis; Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §2.5–2.6 aturan rantai dan fungsi logaritma.</p>
<h4>Kesalahan umum</h4>
<p>Menyusun aturan hasil bagi lebih dahulu lalu lupa menurunkan bagian dalam, sehingga hasilnya kehilangan faktor.</p>

  </details>

  <details>
  <summary><h3>D. Memilih antara aturan hasil bagi dan penyederhanaan awal</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan tidak membahas penyederhanaan yang mengubah domain; titik yang hilang tetap dicatat seperti pada Bab 5 Subbab E.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu memilih antara menyederhanakan lebih dahulu atau menurunkan langsung, lalu menjelaskan keuntungan masing-masing.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penyederhanaan yang menghilangkan kebutuhan aturan hasil bagi</li>
<li>Kasus ketika penurunan langsung lebih singkat</li>
<li>Contoh y = (x³ + x)/x dan y = x²/x³</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Penyederhanaan sebelum penurunan mengubah bentuk fungsi menjadi lebih sederhana tanpa mengubah nilainya di titik yang sah. Keuntungannya berupa lebih sedikit aturan yang harus dipakai.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama periksa apakah bentuknya dapat disederhanakan, lalu pilih jalur yang lebih singkat, kemudian periksa hasilnya di satu titik, misalnya x²/x³ disederhanakan menjadi 1/x dengan turunan −1/x².</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: y = x²/x³ disederhanakan menjadi 1/x sehingga turunannya −1/x² tanpa aturan hasil bagi. Latihan: sederhanakan lebih dahulu y = (x³ + x)/x lalu turunkan.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini berfokus pada keputusan strategis memilih jalur singkat sebelum menurunkan; rincian teknik penyederhanaan aljabar dibahas pada Bab 16.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab C dan menjadi bahan pemeriksaan Bab 17. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.4 aturan rantai berlapis; Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §2.5–2.6 aturan rantai dan fungsi logaritma.</p>
<h4>Kesalahan umum</h4>
<p>Menyederhanakan dengan membagi suku per suku pada penjumlahan di penyebut, padahal cara itu tidak sah.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: bentuk menyamar antara pangkat konstan dan pangkat peubah</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan berhenti pada pemilihan aturan; diferensiasi logaritmik secara rinci sudah dibahas pada Bab 9.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu membedakan fungsi berpangkat konstan dari fungsi berpangkat peubah yang bentuknya mirip, lalu memilih aturan yang tepat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Contoh x^π yang berpangkat konstan dan π^x yang berbasis konstan</li>
<li>Contoh x^x yang berpangkat peubah sehingga memerlukan logaritma</li>
<li>Pemeriksaan cepat melalui letak peubahnya</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Bentuk menyamar adalah fungsi yang tampak serupa tetapi berbeda letak peubahnya. Letak itu menentukan aturan yang dipakai, dan kekeliruannya menghasilkan turunan yang sama sekali salah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama periksa letak peubahnya, lalu pilih aturannya, kemudian periksa hasilnya pada satu titik, misalnya x^π memakai aturan pangkat sedangkan π^x memakai aturan eksponensial.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: x^π diturunkan menjadi πx^{π−1}, π^x menjadi π^x ln π, dan x^x memerlukan diferensiasi logaritmik. Latihan: tentukan aturan untuk x^{√2} dan (√2)^x.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan berhenti pada pemilihan aturan; diferensiasi logaritmik secara rinci sudah dibahas pada Bab 9.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menutup Bab 15 dan menjadi bahan pemeriksaan Bab 18. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.4 aturan rantai berlapis; Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §2.5–2.6 aturan rantai dan fungsi logaritma.</p>
<h4>Kesalahan umum</h4>
<p>Memakai aturan pangkat pada π^x, sehingga hasilnya kehilangan faktor ln π.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Menyederhanakan Bentuk Sebelum Menurunkan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas penyederhanaan sebagai keputusan strategis, bukan sebagai pekerjaan tambahan. Penyederhanaan yang tepat memangkas setengah pekerjaan, sedangkan penyederhanaan yang salah mengubah fungsi yang sedang diturunkan.</p>

  <details>
  <summary><h3>A. Menguraikan hasil kali dan membagi suku per suku</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan tidak membahas penguraian pangkat tinggi.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu memilih antara memakai aturan hasil kali dan menguraikan lebih dahulu, lalu menjelaskan keuntungan masing-masing pada contoh konkret.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penguraian hasil kali polinomial yang menghilangkan aturan hasil kali</li>
<li>Perbandingan panjang pekerjaan kedua cara</li>
<li>Contoh y = (x + 1)(x² + 2) dan y = (x + 1)³</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Penguraian hasil kali mengubah perkalian menjadi penjumlahan suku, sehingga aturan hasil kali tidak lagi diperlukan. Cara ini menguntungkan untuk hasil kali polinomial, tetapi tidak untuk pangkat tinggi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama periksa apakah hasil kalinya dapat diuraikan dengan mudah, lalu bandingkan dengan penggunaan aturan hasil kali, kemudian pilih yang lebih singkat, misalnya (x + 1)(x² + 2) menjadi x³ + x² + 2x + 2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: y = (x + 1)(x² + 2) lebih singkat diuraikan menjadi x³ + x² + 2x + 2 dengan turunan 3x² + 2x + 2. Untuk pembagian suku per suku, y = (x³ + 1)/√x = x^{5/2} + x^{−1/2} (x &gt; 0) memberi y′ = (5/2)x^{3/2} − ½ x^{−3/2}, sehingga di x = 1 nilainya y′(1) = 2. Latihan: pilih cara tercepat untuk y = (x + 2)(x − 3).</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas penguraian pangkat tinggi; untuk (x + 1)^20 aturan rantai jelas lebih singkat dan hal itu sudah dibahas pada Bab 15.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai aturan hasil kali Bab 3 dan menjadi dasar Subbab B sampai E. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.1–3.4 penyederhanaan aljabar sebelum diferensiasi; Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §2.1 &amp; §2.3 aturan pangkat, hasil kali, dan hasil bagi.</p>
<h4>Kesalahan umum</h4>
<p>Menguraikan pangkat tinggi hanya karena ingin menghindari aturan rantai, sehingga pekerjaannya menjadi jauh lebih panjang.</p>

  </details>

  <details>
  <summary><h3>B. Memfaktorkan dan membatalkan faktor sekutu</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan tidak mengulang penggolongan titik lubang yang sudah dibahas pada Bab 5 Subbab E dan Buku 06 Bab 14.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu memfaktorkan pembilang dan penyebut lebih dahulu, lalu membatalkan faktor sekutu sebelum menurunkan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemfaktoran sebagai cara menghindari aturan hasil bagi yang panjang</li>
<li>Pencatatan titik yang hilang setelah pembatalan</li>
<li>Contoh y = (x² − 16)/(x − 4)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pembatalan faktor sekutu mengubah hasil bagi menjadi bentuk yang lebih sederhana. Titik yang hilang akibat pembatalan tetap harus dicatat karena domain aslinya tidak berubah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama faktorkan kedua bagian, lalu batalkan faktor yang sama, kemudian catat titik yang hilang, misalnya (x² − 16)/(x − 4) menjadi x + 4 dengan catatan x ≠ 4.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: y = (x² − 16)/(x − 4) sama dengan x + 4 untuk x ≠ 4 sehingga turunannya 1 di semua titik itu. Latihan: sederhanakan lebih dahulu y = (x² − 9)/(x + 3).</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak mengulang penggolongan titik lubang yang sudah dibahas pada Bab 5 Subbab E dan Buku 06 Bab 14.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai pemfaktoran Buku 01 Bab 6 dan menjadi bahan Subbab C. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.1–3.4 penyederhanaan aljabar sebelum diferensiasi; Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §2.1 &amp; §2.3 aturan pangkat, hasil kali, dan hasil bagi.</p>
<h4>Kesalahan umum</h4>
<p>Membatalkan faktor sekutu tanpa mencatat titik yang hilang, sehingga turunan dilaporkan berlaku di titik yang tidak termasuk domain.</p>

  </details>

  <details>
  <summary><h3>C. Menulis ulang akar dan pangkat sebagai pangkat pecahan</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan tidak membahas pangkat tak rasional yang memerlukan logaritma; keadaan itu sudah dibahas pada Bab 9 dan Bab 15.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menulis ulang bentuk akar dan bentuk pecahan bersarang sebagai pangkat, lalu menurunkannya dengan aturan pangkat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penulisan √x sebagai x^{1/2} dan 1/√x sebagai x^{−1/2}</li>
<li>Keuntungan: aturan pangkat menggantikan aturan hasil bagi dan akar</li>
<li>Contoh y = x√x dan y = 1/∛x</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Penulisan ulang sebagai pangkat mengubah akar dan pecahan menjadi satu bentuk yang ditangani aturan pangkat. Cara ini mengurangi jumlah aturan yang harus dipakai pada satu soal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama ubah setiap akar dan pecahan menjadi pangkat, lalu gabungkan pangkatnya, kemudian turunkan, misalnya x√x menjadi x^{3/2} dengan turunan 1,5x^{1/2}.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: y = x√x diturunkan menjadi 1,5√x, dan y = 1/∛x menjadi −(1/3)x^{−4/3}. Latihan: turunkan y = √x/x² dengan cara ini.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas pangkat tak rasional yang memerlukan logaritma; keadaan itu sudah dibahas pada Bab 9 dan Bab 15.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai aturan pangkat Bab 2 Subbab C dan menjadi bahan Subbab D. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.1–3.4 penyederhanaan aljabar sebelum diferensiasi; Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §2.1 &amp; §2.3 aturan pangkat, hasil kali, dan hasil bagi.</p>
<h4>Kesalahan umum</h4>
<p>Mengubah akar menjadi pangkat tetapi lupa mengubah batas domainnya, sehingga hasilnya dipakai di titik yang tidak sah.</p>

  </details>

  <details>
  <summary><h3>D. Kapan penyederhanaan tidak dianjurkan</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan hanya memberi patokan praktis; tidak ada aturan mutlak karena pilihan bergantung pada bentuk fungsinya.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu mengenali keadaan ketika penyederhanaan justru memperpanjang pekerjaan, lalu memilih menurunkan langsung.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Contoh bentuk yang sudah paling sederhana untuk penurunan</li>
<li>Penyederhanaan yang menghilangkan struktur sehingga aturan menjadi tidak jelas</li>
<li>Contoh y = ln(x) + ln(x²) yang lebih singkat disederhanakan lebih dahulu</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Penyederhanaan tidak selalu menguntungkan. Pada sebagian bentuk, penurunan langsung lebih singkat dan lebih sedikit berisiko keliru.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama perkirakan panjang pekerjaan kedua jalur, lalu pilih yang lebih pendek, kemudian periksa hasilnya pada satu titik, misalnya ln x + ln x² disederhanakan menjadi 3 ln x sehingga turunannya 3/x.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: y = ln x + ln x² disederhanakan menjadi 3 ln x sehingga turunannya 3/x, jauh lebih singkat daripada menurunkan dua suku. Latihan: tentukan jalur tercepat untuk y = e^x e^{2x}.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan hanya memberi patokan praktis; tidak ada aturan mutlak karena pilihan bergantung pada bentuk fungsinya.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Subbab A sampai C dan menjadi bahan pemeriksaan Bab 17. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.1–3.4 penyederhanaan aljabar sebelum diferensiasi; Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §2.1 &amp; §2.3 aturan pangkat, hasil kali, dan hasil bagi.</p>
<h4>Kesalahan umum</h4>
<p>Menyederhanakan secara berlebihan sampai struktur fungsinya hilang, sehingga aturan yang dipakai tidak lagi sesuai.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: penyederhanaan yang mengubah domain fungsi</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan berhenti pada pencatatan domain; penggolongan fungsi yang rumit domainnya sudah dibahas pada Buku 01 dan Buku 06.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menemukan penyederhanaan yang mengubah domain, lalu menjelaskan cara mencatatnya pada hasil turunan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Contoh ln(x²) yang disederhanakan menjadi 2 ln x padahal domainnya berbeda</li>
<li>Contoh √(x²) yang disederhanakan menjadi x padahal nilainya |x|</li>
<li>Pencatatan domain sebagai bagian hasil</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Penyederhanaan yang mengubah domain adalah penyederhanaan yang sah secara aljabar pada sebagian domain, tetapi tidak pada seluruh domain aslinya. Penyederhanaan semacam itu harus disertai catatan batasnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama tentukan domain bentuk asli, lalu tentukan domain bentuk sederhana, kemudian bandingkan keduanya, misalnya ln(x²) berdomain x ≠ 0 sedangkan 2 ln x hanya x &gt; 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: √(x²) sama dengan |x|, bukan x, sehingga penyederhanaan menjadi x hanya sah untuk x ≥ 0. Latihan: periksa penyederhanaan ln(x³) menjadi 3 ln x.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan berhenti pada pencatatan domain; penggolongan fungsi yang rumit domainnya sudah dibahas pada Buku 01 dan Buku 06.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menutup Bab 16 dan menjadi peringatan bagi Bab 18. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.1–3.4 penyederhanaan aljabar sebelum diferensiasi; Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §2.1 &amp; §2.3 aturan pangkat, hasil kali, dan hasil bagi.</p>
<h4>Kesalahan umum</h4>
<p>Menyederhanakan ln(x²) menjadi 2 ln x tanpa catatan, sehingga hasil turunannya dipakai di luar domain yang sah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Pemeriksaan Kewajaran Hasil Turunan</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengumpulkan pemeriksaan murah yang dapat dijalankan setelah turunan dihitung, sebelum hasilnya dipakai. Pemeriksaan ini tidak menggantikan penurunan yang benar, tetapi menangkap sebagian besar kesalahan tanda, faktor, dan pangkat.</p>

  <details>
  <summary><h3>A. Memeriksa tanda turunan pada fungsi yang diketahui naik atau turun</h3></summary>

  
<p><strong>Catatan:</strong> Pemeriksaan ini hanya menangkap kesalahan tanda; kesalahan besar kecilnya nilai tidak tertangkap dan diperiksa pada Subbab B.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu memakai arah naik atau turun sebuah fungsi untuk menguji tanda turunannya, lalu menyimpulkan apakah hasil penurunan wajar.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Fungsi yang jelas naik di seluruh domainnya harus berturunan positif</li>
<li>Fungsi yang jelas turun harus berturunan negatif</li>
<li>Contoh e^x dan ln x sebagai pembanding tanda</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pemeriksaan tanda memanfaatkan pengetahuan tentang bentuk fungsi sebelum menurunkan. Bila arah fungsi sudah diketahui, tanda turunan yang berlawanan menunjukkan kesalahan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama tentukan arah fungsi dari bentuknya, lalu periksa tanda turunan hasil hitung, kemudian cari penyebabnya bila tandanya berlawanan, misalnya e^x selalu naik sehingga turunannya harus positif.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: turunan e^x yang dilaporkan sebagai −e^x jelas salah karena fungsinya naik. Latihan: periksa tanda turunan y = ln x yang dilaporkan sebagai −1/x.</p>
<h4>Batas Cakupan</h4>
<p>Pemeriksaan ini hanya menangkap kesalahan tanda; kesalahan besar kecilnya nilai tidak tertangkap dan diperiksa pada Subbab B.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai tafsiran laju Bab 8 dan menjadi pemeriksaan pertama pada Subbab B sampai F. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.8 &amp; §3.7 pemeriksaan tanda dan satuan turunan; Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §1.5–1.6 pemeriksaan kewajaran grafik dan satuan.</p>
<h4>Kesalahan umum</h4>
<p>Menerima hasil bertanda negatif untuk fungsi yang jelas naik karena bentuk aljabarnya tampak rapi.</p>

  </details>

  <details>
  <summary><h3>B. Menguji hasil pada satu titik dengan hasil bagi selisih</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan tidak membahas taksiran galat hampiran; hal itu dibahas pada Buku 08 Bab 2 dan Bab 3.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu membandingkan nilai turunan hasil hitung dengan hasil bagi selisih di sekitar sebuah titik, lalu menilai kewajarannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Hasil bagi selisih sebagai hampiran turunan di satu titik</li>
<li>Pemilihan titik yang mudah dihitung</li>
<li>Contoh pemeriksaan turunan x³ di x = 2</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Hasil bagi selisih menghampiri turunan dengan cukup baik pada selang kecil. Perbandingan keduanya menangkap kesalahan faktor dan kesalahan pangkat yang tidak terlihat dari pemeriksaan tanda.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama pilih titik yang nilainya mudah dihitung, lalu hitung hasil bagi selisih dengan selang kecil, kemudian bandingkan dengan turunan hasil hitung, misalnya x³ di sekitar x = 2 memberi sekitar 12.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: turunan x³ di x = 2 adalah 12, dan hasil bagi selisih dengan h = 0,01 memberi 12,06 sehingga hasil 12 wajar. Latihan: periksa turunan x² di x = 3 yang dilaporkan 9.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas taksiran galat hampiran; hal itu dibahas pada Buku 08 Bab 2 dan Bab 3.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai definisi turunan Bab 1 dan menjadi pemeriksaan kedua pada Subbab C. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.8 &amp; §3.7 pemeriksaan tanda dan satuan turunan; Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §1.5–1.6 pemeriksaan kewajaran grafik dan satuan.</p>
<h4>Kesalahan umum</h4>
<p>Memilih selang yang terlalu lebar, sehingga selisih hasil bagi besar walaupun turunannya benar.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa satuan dan pangkat hasil turunan</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan berhenti pada pemeriksaan satuan; penafsiran satuan secara lengkap sudah dibahas pada Bab 8 Subbab B dan C.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu memeriksa satuan dan pangkat setiap suku hasil turunan, lalu menunjukkan suku yang tidak konsisten.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Satuan turunan sebagai hasil bagi satuan keluaran dan masukan</li>
<li>Konsistensi pangkat pada suku-suku sejenis</li>
<li>Contoh pemeriksaan turunan V(r) = (4/3)πr³</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Setiap suku hasil turunan harus memiliki satuan yang sama. Suku yang satuannya berbeda menunjukkan kesalahan pada penurunan atau pada penulisan soal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama tulis satuan setiap suku, lalu bandingkan, kemudian periksa pangkat peubahnya, misalnya turunan V(r) = (4/3)πr³ bersatuan m² terhadap r bersatuan m.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: V′(r) = 4πr² bersatuan m², dan suku tambahan bersatuan m akan langsung tampak salah. Latihan: periksa satuan turunan A(r) = πr² terhadap r.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan berhenti pada pemeriksaan satuan; penafsiran satuan secara lengkap sudah dibahas pada Bab 8 Subbab B dan C.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Bab 8 Subbab B dan menjadi pemeriksaan ketiga pada Subbab D. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.8 &amp; §3.7 pemeriksaan tanda dan satuan turunan; Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §1.5–1.6 pemeriksaan kewajaran grafik dan satuan.</p>
<h4>Kesalahan umum</h4>
<p>Menjumlahkan dua suku yang satuannya berbeda karena keduanya berbentuk angka tanpa satuan tertulis.</p>

  </details>

  <details>
  <summary><h3>D. Membandingkan turunan hasil hitung dengan bentuk fungsi asalnya</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan tidak membahas perkiraan bentuk untuk fungsi implisit atau parametrik; keduanya sudah dibahas pada Buku 07 dan Bab 13.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu memperkirakan derajat dan bentuk turunan dari bentuk fungsi asalnya, lalu memeriksa apakah hasil hitung sesuai perkiraan itu.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penurunan menurunkan derajat polinomial sebanyak satu</li>
<li>Turunan hasil kali memuat dua suku dan turunan hasil bagi memuat pengurangan</li>
<li>Contoh pemeriksaan pada y = x⁴ + 3x dan y = x e^x</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Bentuk turunan dapat diperkirakan sebelum dihitung. Perkiraan itu menjadi pembanding yang cepat dan menangkap kesalahan struktural seperti hilangnya satu suku.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama perkirakan derajat dan jumlah suku, lalu bandingkan dengan hasil hitung, kemudian periksa suku yang hilang, misalnya x⁴ + 3x harus menghasilkan derajat tiga dengan dua suku.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: turunan x⁴ + 3x harus berbentuk ax³ + b, dan turunan x e^x harus memuat dua suku berbentuk e^x. Latihan: perkirakan bentuk turunan y = x² ln x.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas perkiraan bentuk untuk fungsi implisit atau parametrik; keduanya sudah dibahas pada Buku 07 dan Bab 13.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai aturan pangkat dan hasil kali Bab 2 dan Bab 3 dan menjadi pemeriksaan keempat. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.8 &amp; §3.7 pemeriksaan tanda dan satuan turunan; Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §1.5–1.6 pemeriksaan kewajaran grafik dan satuan.</p>
<h4>Kesalahan umum</h4>
<p>Menerima turunan polinomial berderajat sama dengan aslinya karena hasilnya tampak masuk akal.</p>

  </details>

  <details>
  <summary><h3>E. Menurunkan ulang dengan cara berbeda sebagai pemeriksaan silang</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan tidak menganjurkan pemeriksaan silang untuk setiap soal.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu memilih cara penurunan kedua yang setara, lalu membandingkan hasilnya dengan cara pertama.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penyederhanaan lebih dahulu sebagai cara kedua</li>
<li>Diferensiasi logaritmik sebagai pembanding pada hasil kali panjang</li>
<li>Contoh pemeriksaan y = x²(x + 1) dengan dua cara</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pemeriksaan silang memakai dua jalur yang berbeda untuk fungsi yang sama. Kesepakatan hasil keduanya memberi keyakinan jauh lebih besar daripada satu kali hitung.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama pilih jalur kedua yang setara, lalu kerjakan sampai bentuk akhirnya, kemudian samakan kedua hasil, misalnya x²(x + 1) diuraikan menjadi x³ + x² sehingga turunannya 3x² + 2x.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: y = x²(x + 1) memberi 3x² + 2x baik melalui aturan hasil kali maupun melalui penguraian. Latihan: periksa y = x/(x + 1) dengan dua cara.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak menganjurkan pemeriksaan silang untuk setiap soal; cara ini dipakai pada soal yang hasilnya diragukan atau dipakai untuk laporan.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Bab 15 Subbab C dan Bab 16 Subbab A dan menjadi pemeriksaan terakhir sebelum pelaporan. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.8 &amp; §3.7 pemeriksaan tanda dan satuan turunan; Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §1.5–1.6 pemeriksaan kewajaran grafik dan satuan.</p>
<h4>Kesalahan umum</h4>
<p>Memakai dua jalur yang sebenarnya sama, sehingga kesalahan yang sama terulang dan pemeriksaan kehilangan gunanya.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: pemeriksaan yang memberi kesan salah</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan berhenti pada pemilihan pemeriksaan; penggolongan titik tak terturunkan sudah dibahas pada Bab 10 sampai Bab 12.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu mengenali keadaan ketika pemeriksaan kewajaran menyesatkan, lalu memutuskan kapan pemeriksaan itu tidak dipakai.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Fungsi berosilasi yang tandanya berganti-ganti</li>
<li>Fungsi dengan turunan nol di hampir semua titik yang diperiksa</li>
<li>Contoh pemeriksaan pada sin x dan |x|</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pemeriksaan kewajaran mengandalkan dugaan tentang bentuk fungsi. Pada fungsi berosilasi atau fungsi dengan titik tak terturunkan, dugaan itu dapat menyesatkan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama periksa apakah fungsinya berosilasi atau memiliki titik tak terturunkan, lalu pilih pemeriksaan lain, kemudian catat alasan pemeriksaan tidak dipakai, misalnya sin x berturunan cos x yang tandanya berganti.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: tanda turunan sin x memang berganti-ganti, sehingga pemeriksaan tanda tidak dapat dipakai; demikian pula pada |x| di x = 0. Latihan: tentukan pemeriksaan yang cocok untuk y = x sin x.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan berhenti pada pemilihan pemeriksaan; penggolongan titik tak terturunkan sudah dibahas pada Bab 10 sampai Bab 12.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menutup Bab 17 dan menjadi bahan Bab 18 Subbab D. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.8 &amp; §3.7 pemeriksaan tanda dan satuan turunan; Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §1.5–1.6 pemeriksaan kewajaran grafik dan satuan.</p>
<h4>Kesalahan umum</h4>
<p>Memaksa pemeriksaan tanda pada fungsi berosilasi, lalu menyimpulkan turunannya salah padahal benar.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kesalahan Umum pada Aturan Diferensiasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyusun galeri kesalahan yang paling sering muncul pada penurunan fungsi, beserta gejala dan cara memperbaikinya. Setiap kesalahan dipilih karena lolos dari pemeriksaan sepintas dan baru ketahuan ketika hasilnya dipakai.</p>

  <details>
  <summary><h3>A. Menurunkan hasil kali dan hasil bagi sebagai penjumlahan atau pembagian turunan</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan tidak mengulang penurunan aturan hasil kali dan hasil bagi; keduanya sudah dibahas pada Bab 3 dan Bab 5.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu mengenali kesalahan distribusi aturan pada hasil kali dan hasil bagi, lalu menuliskan bentuk yang benar.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kekeliruan (uv)′ = u′v′ dan (u/v)′ = u′/v′</li>
<li>Gejala: derajat hasil turunan terlalu rendah</li>
<li>Contoh (x²)(x³) yang dihitung 2x · 3x²</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kesalahan distribusi terjadi ketika aturan hasil kali dan hasil bagi diperlakukan seperti aturan jumlah. Pada aturan jumlah, penurunan boleh dilakukan suku per suku, sedangkan pada hasil kali dan hasil bagi tidak.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama kenali bentuk hasil kali atau hasil bagi, lalu tuliskan aturan yang berlaku, kemudian periksa derajat hasilnya, misalnya (x²)(x³) = x⁵ berturunan 5x⁴ dan bukan 6x³.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: (x²)(x³) yang diturunkan sebagai 2x · 3x² = 6x³ salah, sedangkan hasil benarnya 5x⁴. Latihan: perbaiki penurunan (x + 1)/(x − 1) yang ditulis 1/1.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak mengulang penurunan aturan hasil kali dan hasil bagi; keduanya sudah dibahas pada Bab 3 dan Bab 5.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Bab 3 Subbab B dan Bab 5 Subbab A dan menjadi kesalahan pertama pada galeri ini. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.2–3.4 kewaspadaan aturan hasil bagi dan rantai; Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §3.3 &amp; §3.6 aturan diferensiasi dan rantai.</p>
<h4>Kesalahan umum</h4>
<p>Menghafal (uv)′ = u′v′ karena bentuknya tampak sejalan dengan aturan jumlah.</p>

  </details>

  <details>
  <summary><h3>B. Melupakan turunan fungsi dalam pada aturan rantai</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan tidak mengulang aturan rantai berlapis; urutan lapisannya sudah dibahas pada Bab 15 Subbab B.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menemukan faktor yang hilang pada aturan rantai, lalu melengkapinya dengan turunan fungsi dalam.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Gejala: hasil terlalu sederhana dan kehilangan faktor konstan</li>
<li>Perbandingan sin(2x) dengan sin x</li>
<li>Contoh e^{3x} dan (2x + 1)⁵</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kesalahan ini muncul ketika lapisan dalam dianggap turunannya satu. Fungsi dengan koefisien di dalam, seperti 2x atau 3x, selalu menyumbang faktor tambahan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama tandai lapisan dalam, lalu turunkan lapisan itu, kemudian kalikan hasilnya, misalnya sin(2x) memberi faktor 2 dari turunan 2x.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: turunan sin(2x) adalah 2 cos(2x), bukan cos(2x), dan turunan e^{3x} adalah 3e^{3x}. Latihan: lengkapi turunan (5x − 1)⁴ yang ditulis 4(5x − 1)³.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak mengulang aturan rantai berlapis; urutan lapisannya sudah dibahas pada Bab 15 Subbab B.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Bab 15 Subbab A dan menjadi kesalahan kedua pada galeri. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.2–3.4 kewaspadaan aturan hasil bagi dan rantai; Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §3.3 &amp; §3.6 aturan diferensiasi dan rantai.</p>
<h4>Kesalahan umum</h4>
<p>Menurunkan fungsi dalam sebagai satu karena bentuknya hanya satu huruf, misalnya 3x dikira berturunan 1.</p>

  </details>

  <details>
  <summary><h3>C. Mencampur aturan pangkat dengan aturan eksponensial</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan berhenti pada tiga bentuk itu; bentuk lain yang mirip sudah dibahas pada Bab 15 Subbab E.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu membedakan penurunan pangkat peubah dari pangkat konstan, lalu memperbaiki hasil yang tertukar.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kekeliruan menurunkan x^n sebagai n^x dan sebaliknya</li>
<li>Gejala: hasil memuat ln pada fungsi pangkat atau tidak memuatnya pada fungsi eksponen</li>
<li>Contoh x³, 3^x, dan x^x</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Aturan pangkat berlaku ketika peubah berada di basis, sedangkan aturan eksponensial berlaku ketika peubah berada di pangkat. Tertukarnya keduanya menghasilkan bentuk yang tidak mungkin benar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama tentukan letak peubahnya, lalu pilih aturannya, kemudian periksa hasilnya pada satu titik, misalnya x³ berturunan 3x² tanpa ln, sedangkan 3^x berturunan 3^x ln 3.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: x³ berturunan 3x², 3^x berturunan 3^x ln 3, dan x^x memerlukan diferensiasi logaritmik. Latihan: perbaiki turunan x^5 yang ditulis 5^x ln 5.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan berhenti pada tiga bentuk itu; bentuk lain yang mirip sudah dibahas pada Bab 15 Subbab E.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Bab 6 Subbab C dan Bab 15 Subbab E dan menjadi kesalahan ketiga pada galeri. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.2–3.4 kewaspadaan aturan hasil bagi dan rantai; Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §3.3 &amp; §3.6 aturan diferensiasi dan rantai.</p>
<h4>Kesalahan umum</h4>
<p>Memakai pola yang sama untuk semua bentuk berpangkat tanpa memeriksa letak peubahnya.</p>

  </details>

  <details>
  <summary><h3>D. Kesalahan tanda pada penurunan fungsi trigonometri dan hasil bagi</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan tidak mengulang penurunan aturan hasil bagi; bentuknya sudah dibahas pada Bab 5 Subbab A.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menemukan kesalahan tanda pada turunan kosinus, tangen, dan hasil bagi, lalu memperbaikinya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kekeliruan tanda pada turunan cos x dan pada pembilang aturan hasil bagi</li>
<li>Gejala: fungsi yang seharusnya turun justru dilaporkan naik</li>
<li>Contoh cos x dan tan x</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kesalahan tanda sering muncul karena turunan kosinus bertanda negatif dan aturan hasil bagi memuat pengurangan. Tanda yang hilang membuat arah fungsi terbalik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama tuliskan bentuk turunan yang benar, lalu periksa tandanya pada satu titik, kemudian bandingkan dengan arah fungsi, misalnya cos x turun di sekitar nol sehingga turunannya negatif.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: turunan cos x adalah −sin x, bukan sin x, dan turunan tan x adalah sec²x yang selalu positif. Latihan: perbaiki turunan 1/x yang ditulis 1/x².</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak mengulang penurunan aturan hasil bagi; bentuknya sudah dibahas pada Bab 5 Subbab A.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Bab 5 dan Bab 6 dan menjadi kesalahan keempat pada galeri. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.2–3.4 kewaspadaan aturan hasil bagi dan rantai; Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §3.3 &amp; §3.6 aturan diferensiasi dan rantai.</p>
<h4>Kesalahan umum</h4>
<p>Membuang tanda negatif karena dianggap hanya hiasan, sehingga arah fungsi seluruhnya terbalik.</p>

  </details>

  <details>
  <summary><h3>E. Menurunkan fungsi yang tidak terturunkan di suatu titik</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan tidak mengulang penggolongan titik tak terturunkan; hal itu sudah dibahas pada Bab 11.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu mengenali titik yang tidak boleh dimasuki ke rumus turunan, lalu memilih cara lain untuk titik itu.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Titik sudut, titik ujung, dan titik dengan garis singgung tegak</li>
<li>Gejala: hasil di titik itu bertentangan dengan grafik</li>
<li>Contoh |x| di x = 0 dan ∛x di x = 0</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Rumus turunan hanya berlaku di titik yang termasuk daerah terturunkan. Memasukkan titik sudut ke rumus menghasilkan nilai yang tidak bermakna.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama periksa apakah titik itu berada di daerah terturunkan, lalu pilih cara lain bila tidak, kemudian laporkan hasilnya secara eksplisit, misalnya |x| tidak terturunkan di x = 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: |x| diturunkan menjadi 1 untuk x &gt; 0 dan −1 untuk x &lt; 0, tetapi tidak ada di x = 0; ∛x mempunyai garis singgung tegak di x = 0. Latihan: periksa turunan √x di x = 0.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak mengulang penggolongan titik tak terturunkan; hal itu sudah dibahas pada Bab 11.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Bab 10 sampai Bab 12 dan menjadi kesalahan kelima pada galeri. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.2–3.4 kewaspadaan aturan hasil bagi dan rantai; Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §3.3 &amp; §3.6 aturan diferensiasi dan rantai.</p>
<h4>Kesalahan umum</h4>
<p>Memakai rumus turunan tanpa memeriksa domainnya, sehingga titik sudut dilaporkan memiliki turunan tertentu.</p>

  </details>

  <details>
  <summary><h3>F. Menganggap hasil turunan selalu dapat disederhanakan lebih jauh</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan tidak membahas penyederhanaan yang mengubah domain; keadaan itu sudah dibahas pada Bab 16 Subbab E.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu membedakan bentuk yang masih dapat disederhanakan dari bentuk yang sudah final, lalu berhenti pada waktu yang tepat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penyederhanaan berlebihan yang menghilangkan tanda atau domain</li>
<li>Gejala: pekerjaan panjang tanpa perubahan nilai yang berarti</li>
<li>Contoh turunan x/(x² + 1)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Tidak setiap bentuk hasil turunan perlu disederhanakan lebih jauh. Penyederhanaan yang berlebihan menghabiskan waktu dan membuka peluang kesalahan baru.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama periksa apakah penyederhanaan mengubah nilai atau domain, lalu berhenti bila tidak ada manfaat, kemudian tuliskan bentuk akhir yang paling terbaca, misalnya (1 − x²)/(x² + 1)² sudah final.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: turunan x/(x² + 1) adalah (1 − x²)/(x² + 1)² dan tidak perlu dipecah menjadi dua pecahan. Latihan: tentukan bentuk akhir turunan x²/(x + 1).</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas penyederhanaan yang mengubah domain; keadaan itu sudah dibahas pada Bab 16 Subbab E.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Bab 16 Subbab D dan menjadi kesalahan keenam pada galeri. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.2–3.4 kewaspadaan aturan hasil bagi dan rantai; Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §3.3 &amp; §3.6 aturan diferensiasi dan rantai.</p>
<h4>Kesalahan umum</h4>
<p>Memecah pecahan hasil turunan menjadi dua suku yang justru menyulitkan penentuan tanda.</p>

  </details>

  <details>
  <summary><h3>G. Kasus batas: kesalahan yang hanya muncul pada fungsi majemuk panjang</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan berhenti pada pilihan pemeriksaan; penyusunan laporan pemeriksaan dibahas pada Bab 20.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menemukan kesalahan yang tersembunyi pada fungsi majemuk panjang, lalu memilih pemeriksaan yang paling mungkin menangkapnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kesalahan yang tidak muncul pada soal pendek</li>
<li>Pemeriksaan bertahap per lapisan</li>
<li>Contoh y = ln(√(x² + 1)) sin(2x)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Sebagian kesalahan hanya muncul ketika beberapa aturan dipakai bersamaan. Pada bentuk semacam itu, pemeriksaan bertahap per lapisan lebih berguna daripada pemeriksaan menyeluruh di akhir.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama pecah fungsi menjadi lapisan, lalu periksa turunan setiap lapisan, kemudian susun kembali, misalnya ln(√(x² + 1)) disederhanakan menjadi ½ ln(x² + 1) lebih dahulu.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: y = ln(√(x² + 1)) sin(2x) = ½ ln(x² + 1) sin(2x) menghasilkan y′ = [x/(x² + 1)] sin(2x) + ln(x² + 1) cos(2x); di x = 0 nilainya 0 dan di x = 1 nilainya ½ sin(2) + ln(2) cos(2) ≈ 0,1662. Latihan: tentukan urutan pemeriksaan untuk y = e^{sin(x²)}.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan berhenti pada pilihan pemeriksaan; penyusunan laporan pemeriksaan dibahas pada Bab 20.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menutup Bab 18 dan menjadi bahan Bab 19 dan Bab 20. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.2–3.4 kewaspadaan aturan hasil bagi dan rantai; Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §3.3 &amp; §3.6 aturan diferensiasi dan rantai.</p>
<h4>Kesalahan umum</h4>
<p>Memeriksa hasil akhir secara menyeluruh tanpa memeriksa lapisan, sehingga kesalahan kecil sulit dilacak.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Pratinjau Pemakaian Turunan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menunjukkan ke mana turunan dibawa setelah aturannya dikuasai. Setiap subbab hanya membuka pintu dan menegaskan buku mana yang melanjutkannya, sehingga pembaca mengetahui peta jalan tanpa mendahului isi buku berikutnya.</p>

  <details>
  <summary><h3>A. Optimasi: dari turunan nol sampai nilai terbesar</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan berhenti pada pengenalan; penyusunan model, kendala, dan uji ekstrem lengkap dibahas pada Buku 05.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan mengapa titik dengan turunan nol menjadi calon nilai ekstrem, lalu menyebut buku yang melanjutkan pembahasannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Titik stasioner sebagai calon ekstrem</li>
<li>Peran uji turunan pertama dan kedua</li>
<li>Contoh L(x) = x(20 − x) yang mencapai terbesar di x = 10</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Optimasi mencari nilai terbesar atau terkecil sebuah fungsi pada daerah yang dibatasi. Turunan menjadi alat utamanya karena titik ekstrem di bagian dalam daerah selalu memiliki turunan nol atau tidak terturunkan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama susun fungsi sasaran, lalu tentukan turunannya, kemudian cari titik turunan nol dan bandingkan nilainya dengan titik ujung, misalnya x(20 − x) berturunan 20 − 2x sehingga titik stasionernya x = 10.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: L(x) = x(20 − x) mempunyai turunan 20 − 2x sehingga L′(x) = 0 di x = 10 dengan L = 100. Latihan: tentukan calon titik ekstrem A(x) = x(12 − x).</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan berhenti pada pengenalan; penyusunan model, kendala, dan uji ekstrem lengkap dibahas pada Buku 05.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Bab 1 Subbab D dan Bab 4 Subbab C dan membuka jalan ke Buku 05 Bab 1 sampai Bab 7. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.5, §3.9, &amp; §3.10 implisit, laju, dan hampiran linear; Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §3.8 &amp; §4.2–4.3 pratinjau implisit, hampiran, dan ekstrem.</p>
<h4>Kesalahan umum</h4>
<p>Memilih titik turunan nol tanpa membandingkan dengan titik ujung, sehingga nilai terbesar di ujung terlewat.</p>

  </details>

  <details>
  <summary><h3>B. Bentuk kurva: naik, turun, dan kecekungan</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan tidak menggambar kurva secara lengkap; asimtot, daerah terlarang, dan sketsa akhir dibahas pada Buku 06.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menafsirkan tanda turunan pertama dan kedua pada bentuk kurva, lalu menyebut kelanjutannya di buku berikutnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tanda f′ menentukan arah naik atau turun</li>
<li>Tanda f″ menentukan kecekungan dan titik belok</li>
<li>Contoh f(x) = x³ − 3x</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Bentuk kurva dibaca dari dua turunan: turunan pertama memberi arah, turunan kedua memberi kelengkungan. Keduanya menjadi bahan analisis kualitatif yang lebih lengkap.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama tentukan tanda f′, lalu tentukan tanda f″, kemudian susun gambaran bentuknya, misalnya x³ − 3x naik di luar selang (−1, 1) dan turun di dalamnya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: f(x) = x³ − 3x mempunyai f′ = 3x² − 3 dan f″ = 6x, sehingga titik beloknya di x = 0. Latihan: tentukan arah dan kecekungan f(x) = x⁴ − 2x².</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak menggambar kurva secara lengkap; asimtot, daerah terlarang, dan sketsa akhir dibahas pada Buku 06.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Bab 7 Subbab A dan membuka jalan ke Buku 06 Bab 1 sampai Bab 8. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.5, §3.9, &amp; §3.10 implisit, laju, dan hampiran linear; Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §3.8 &amp; §4.2–4.3 pratinjau implisit, hampiran, dan ekstrem.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan kecekungan dari tanda f′ saja, sehingga kurva yang naik diperkirakan selalu cekung ke atas.</p>

  </details>

  <details>
  <summary><h3>C. Fungsi implisit dan turunan fungsi invers</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan tidak membahas turunan implisit orde tinggi maupun titik singular; keduanya dibahas pada Buku 07.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan gagasan penurunan fungsi yang tidak ditulis sebagai y = f(x), lalu menyebut buku yang membahasnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penurunan kedua ruas persamaan sebagai gagasan dasar</li>
<li>Fungsi invers dan turunannya</li>
<li>Contoh x² + y² = r² dan y = arcsin x</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Sebagian fungsi hanya dikenal melalui persamaan yang mengaitkan x dan y. Menurunkan kedua ruas persamaan memungkinkan kemiringan dicari tanpa menulis y secara eksplisit.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama turunkan kedua ruas terhadap x dengan memperlakukan y sebagai fungsi x, lalu selesaikan untuk y′, kemudian periksa hasilnya pada satu titik, misalnya x² + y² = r² memberi 2x + 2yy′ = 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada hubungan implisit seperti kurva tertutup x² + y² = r², kemiringan garis singgung lokal di setiap titik tetap terdefinisi lewat aturan rantai tanpa mengisolasi y(x) secara eksplisit (teknik aljabar lengkapnya dibahas di Buku 07). Untuk fungsi invers y = arcsin x, hubungan sin y = x memberi pratinjau y′ = 1/√(1 − x²) untuk |x| &lt; 1 (di x = 0 nilainya y′(0) = 1; penurunan lengkap dibahas di Buku 07). Latihan: jelaskan mengapa persamaan lingkaran tidak dapat ditulis sebagai satu fungsi y = f(x) tunggal.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas turunan implisit orde tinggi maupun titik singular; keduanya dibahas pada Buku 07.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Bab 3 Subbab C dan Bab 13 Subbab B dan membuka jalan ke Buku 07 Bab 1 sampai Bab 7. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.5, §3.9, &amp; §3.10 implisit, laju, dan hampiran linear; Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §3.8 &amp; §4.2–4.3 pratinjau implisit, hampiran, dan ekstrem.</p>
<h4>Kesalahan umum</h4>
<p>Menurunkan y sebagai konstanta, sehingga persamaan x² + y² = r² hanya menghasilkan 2x = 0.</p>

  </details>

  <details>
  <summary><h3>D. Hampiran linear dan pengantar teorema nilai rata-rata</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan tidak membahas batas galat, diferensial, dan pembuktian teorema nilai rata-rata.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu memperkirakan nilai fungsi melalui garis singgung, lalu menjelaskan gagasan teorema nilai rata-rata secara lisan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Hampiran f(a + h) ≈ f(a) + f′(a)h</li>
<li>Galat hampiran sebagai persoalan tersendiri</li>
<li>Teorema nilai rata-rata sebagai jaminan keberadaan titik</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Hampiran linear memakai garis singgung sebagai pengganti kurva di sekitar sebuah titik. Teorema nilai rata-rata memberi jaminan bahwa hampiran semacam itu memiliki dasar yang dapat diperiksa.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama pilih titik a dan simpangan h yang kecil, lalu hitung f(a) dan f′(a), kemudian susun hampirannya, misalnya √4,1 dihampiri dari √4 dengan turunan 1/(2√4).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: √4,1 dihampiri sebagai 2 + 0,1/4 = 2,025, sedangkan nilai sebenarnya sekitar 2,0248. Latihan: hampiri √9,2 dan sebutkan arah galatnya.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas batas galat, diferensial, dan pembuktian teorema nilai rata-rata; semuanya dibahas pada Buku 08 Bab 1 sampai Bab 10.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Bab 4 Subbab A dan membuka jalan ke Buku 08 Bab 1 sampai Bab 10. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.5, §3.9, &amp; §3.10 implisit, laju, dan hampiran linear; Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §3.8 &amp; §4.2–4.3 pratinjau implisit, hampiran, dan ekstrem.</p>
<h4>Kesalahan umum</h4>
<p>Memakai hampiran di titik yang jauh dari a, sehingga galatnya membesar tanpa disadari.</p>

  </details>

  <details>
  <summary><h3>E. Laju berkaitan sebagai jembatan ke pemodelan</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan tidak mengulang lima langkah penyusunan model; langkah itu sudah dilatih pada Bab 14.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan bagaimana laju berkaitan dipakai pada soal nyata, lalu menyebut kelanjutannya pada buku aplikasi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Laju berkaitan sebagai penerapan aturan rantai pada waktu</li>
<li>Peran model geometri dalam pemodelan</li>
<li>Contoh persegi panjang A = p · l dengan dua ukuran yang berubah</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Laju berkaitan menghubungkan laju perubahan satu besaran dengan laju besaran lain melalui aturan rantai. Pola ini menjadi kerangka pemodelan pada banyak soal terapan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama tuliskan hubungan antar besaran, lalu turunkan terhadap waktu, kemudian masukkan nilai yang diketahui, misalnya A = p · l memberi dA/dt = p(dl/dt) + l(dp/dt).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada persegi panjang dengan luas A = p · l yang panjang dan lebarnya berubah terhadap waktu t, aturan hasil kali dan rantai menghubungkan dA/dt = p(dl/dt) + l(dp/dt); pemodelan penuh lintas-domain dilanjutkan di Buku 05. Latihan: tuliskan hubungan laju perubahan keliling K = 2(p + l) terhadap t.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak mengulang lima langkah penyusunan model; langkah itu sudah dilatih pada Bab 14.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Bab 14 Subbab B dan membuka jalan ke Buku 05 Bab 8 dan Buku 06 Bab 16. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.5, §3.9, &amp; §3.10 implisit, laju, dan hampiran linear; Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §3.8 &amp; §4.2–4.3 pratinjau implisit, hampiran, dan ekstrem.</p>
<h4>Kesalahan umum</h4>
<p>Menurunkan besaran yang berubah terhadap waktu sebagai konstanta, sehingga laju yang dicari menjadi nol.</p>

  </details>

  <details>
  <summary><h3>F. Peta jalan: apa yang belum dibahas di buku ini</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan hanya memetakan isi; tidak ada materi baru yang diperkenalkan pada subbab ini.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menyusun peta isi buku lanjutan berdasarkan pertanyaan yang belum terjawab, lalu memilih buku yang tepat untuk setiap pertanyaan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Lima pertanyaan yang belum terjawab oleh Buku 04</li>
<li>Pemetaan pertanyaan ke Buku 05 sampai Buku 08</li>
<li>Contoh pertanyaan tentang nilai terbesar dan tentang galat</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Buku ini berhenti pada aturan dan pemeriksaan turunan. Pertanyaan tentang pemakaian, pembalikan, dan ketelitian sengaja ditinggalkan agar pembaca mengetahui batas dirinya sendiri.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama kumpulkan pertanyaan yang muncul selama membaca, lalu golongkan menurut jenisnya, kemudian cocokkan dengan buku lanjutan, misalnya pertanyaan tentang nilai terbesar masuk ke Buku 05.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada f(x) = x e^{−x}, pencarian nilai maksimum di x = 1 masuk ke Buku 05, bentuk asimtot mendatar y = 0 ke Buku 06, inversnya ke Buku 07, dan hampiran di sekitar x = 0 sebesar f(0,1) ≈ 0 + 1(0,1) = 0,1 ke Buku 08. Latihan: susun peta tiga pertanyaanmu sendiri.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan hanya memetakan isi; tidak ada materi baru yang diperkenalkan pada subbab ini.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menutup Bab 19 dan menjadi jembatan ke studi kasus Bab 20. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.5, §3.9, &amp; §3.10 implisit, laju, dan hampiran linear; Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §3.8 &amp; §4.2–4.3 pratinjau implisit, hampiran, dan ekstrem.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap buku ini sudah memuat seluruh pemakaian turunan, sehingga pembaca berhenti sebelum aplikasinya dikuasai.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Studi Kasus Terpadu: Fungsi Majemuk dan Pelaporan</h2></summary>

<p><strong>Catatan:</strong> Bab terakhir ini menyatukan seluruh isi buku pada satu rangkaian kasus. Setiap kasus diturunkan, diperiksa, ditafsirkan, lalu dilaporkan dengan bentuk yang dapat dibaca orang lain.</p>

  <details>
  <summary><h3>A. Kasus satu: pemilihan aturan pada fungsi berlapis empat</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan tidak memperkenalkan aturan baru; seluruh aturan yang dipakai sudah dibahas pada Bab 3, Bab 6, dan Bab 15.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menurunkan fungsi dengan empat lapisan secara berurutan, lalu menuliskan laporan singkat berisi aturan yang dipakai.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penandaan lapisan dan urutan aturan pada satu fungsi panjang</li>
<li>Penulisan alasan pemilihan setiap aturan dalam laporan</li>
<li>Kasus y = ln(sin²(3x + 1))</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Fungsi berlapis empat menuntut pemilihan aturan yang sadar pada setiap lapisan. Laporan singkat berisi urutan aturan membuat pekerjaan dapat diperiksa ulang oleh pembaca lain.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama tandai keempat lapisan, lalu turunkan dari luar ke dalam sambil menulis aturannya, kemudian kalikan dan sederhanakan, misalnya ln(sin²(3x + 1)) memuat logaritma, pangkat, sinus, dan linear.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: y = ln(sin²(3x + 1)) menghasilkan y′ = 6 cos(3x + 1)/sin(3x + 1). Latihan: turunkan y = √(e^{2x} + 1) dan tuliskan urutan aturannya.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak memperkenalkan aturan baru; seluruh aturan yang dipakai sudah dibahas pada Bab 3, Bab 6, dan Bab 15.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Bab 15 Subbab B dan Bab 16 Subbab C dan menjadi kasus pembuka rangkaian ini. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.1–3.6 sintesis aturan diferensiasi; Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §3.3 &amp; §3.6 studi kasus aturan diferensiasi.</p>
<h4>Kesalahan umum</h4>
<p>Menuliskan hasil akhir tanpa urutan aturan, sehingga kesalahan pada satu lapisan tidak dapat dilacak.</p>

  </details>

  <details>
  <summary><h3>B. Kasus dua: verifikasi hasil dengan tiga pemeriksaan</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan tidak membahas taksiran galat kuantitatif; batas galat dibahas pada Buku 08 Bab 3.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menjalankan pemeriksaan tanda, titik, dan bentuk pada satu hasil turunan, lalu menyimpulkan kewajarannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tiga pemeriksaan berurutan pada satu hasil</li>
<li>Pencatatan hasil setiap pemeriksaan</li>
<li>Kasus y = x² e^{−x}</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Verifikasi tidak menuntut perhitungan ulang penuh. Tiga pemeriksaan murah yang dijalankan berurutan sudah cukup untuk menangkap sebagian besar kesalahan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama periksa tanda pada satu titik, lalu bandingkan dengan hasil bagi selisih, kemudian periksa bentuk dan jumlah sukunya, misalnya x² e^{−x} berturunan (2x − x²)e^{−x}.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: y = x² e^{−x} mempunyai y′ = (2x − x²)e^{−x} yang bernilai nol di x = 0 dan x = 2, sesuai perkiraan bentuknya. Latihan: verifikasi y′ dari y = x e^{−x²}.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas taksiran galat kuantitatif; batas galat dibahas pada Buku 08 Bab 3.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Bab 17 Subbab A sampai D dan menjadi kasus kedua. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.1–3.6 sintesis aturan diferensiasi; Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §3.3 &amp; §3.6 studi kasus aturan diferensiasi.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan pemeriksaan hanya pada satu titik lalu menyimpulkan seluruh fungsi benar, padahal kesalahannya lokal.</p>

  </details>

  <details>
  <summary><h3>C. Kasus tiga: menafsirkan turunan pada soal nyata</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan tidak membahas model ekonomi lanjutan; penerapan pada ekonomi dibahas pada Buku 05 Bab 16.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menafsirkan nilai turunan sebagai laju beserta satuannya, lalu menuliskannya dalam kalimat yang utuh.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pembacaan satuan turunan pada konteks nyata</li>
<li>Penerjemahan nilai turunan menjadi kalimat</li>
<li>Kasus biaya marginal dan laju pendinginan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Tafsiran adalah jembatan antara hasil hitung dan pertanyaan pemakai. Nilai turunan tanpa satuan dan tanpa kalimat penjelas belum menjawab pertanyaan apa pun.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama tentukan satuan masukan dan keluaran, lalu bentuk satuan turunannya, kemudian susun kalimat dengan satuan itu, misalnya C′(x) dalam rupiah per unit.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: bila C(x) menyatakan biaya dalam ribu rupiah untuk x unit, maka C′(50) = 8 berarti biaya unit ke-51 sekitar 8 ribu rupiah. Latihan: tafsirkan T′(10) = −2,5 pada suhu dalam °C dan waktu dalam menit.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas model ekonomi lanjutan; penerapan pada ekonomi dibahas pada Buku 05 Bab 16.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Bab 8 Subbab C dan menjadi kasus ketiga. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.1–3.6 sintesis aturan diferensiasi; Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §3.3 &amp; §3.6 studi kasus aturan diferensiasi.</p>
<h4>Kesalahan umum</h4>
<p>Melaporkan angka turunan tanpa satuan, sehingga pembaca tidak mengetahui laju terhadap besaran apa.</p>

  </details>

  <details>
  <summary><h3>D. Kasus empat: melaporkan titik tak terturunkan dalam laporan</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan tidak mengulang penggolongan lengkap titik tak terturunkan; hal itu sudah dibahas pada Bab 10 sampai Bab 12.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menyusun laporan yang mencantumkan titik tak terturunkan secara eksplisit beserta alasannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pencantuman titik khusus sebagai bagian hasil</li>
<li>Alasan penggolongan: sudut, garis tegak, atau ketakkontinuan</li>
<li>Kasus f(x) = |x² − 4|</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Laporan yang lengkap menyebut bukan hanya rumus turunan, tetapi juga titik tempat rumus itu tidak berlaku. Tanpa keterangan itu, pembaca dapat memakai rumus di luar daerah sahnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama cari titik yang mencurigakan, lalu golongkan alasannya, kemudian tuliskan rumus turunan per selang, misalnya |x² − 4| mempunyai dua titik sudut di x = ±2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: f(x) = |x² − 4| terturunkan di semua titik kecuali x = −2 dan x = 2, dengan f′ = 2x untuk |x| &gt; 2 dan −2x untuk |x| &lt; 2. Latihan: laporkan titik tak terturunkan g(x) = |x + 1|.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak mengulang penggolongan lengkap titik tak terturunkan; hal itu sudah dibahas pada Bab 10 sampai Bab 12.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Bab 11 Subbab D dan Bab 12 Subbab C dan menjadi kasus keempat. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.1–3.6 sintesis aturan diferensiasi; Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §3.3 &amp; §3.6 studi kasus aturan diferensiasi.</p>
<h4>Kesalahan umum</h4>
<p>Menuliskan satu rumus tunggal untuk fungsi bernilai mutlak tanpa menyebut titik tempat rumus itu gagal.</p>

  </details>

  <details>
  <summary><h3>E. Kasus lima: memilih antara menurunkan langsung dan menyederhanakan</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan tidak membahas penyederhanaan yang mengubah domain secara mendalam; hal itu sudah dibahas pada Bab 16 Subbab E.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu membandingkan dua jalur penurunan pada satu fungsi, lalu memilih jalur yang lebih pendek disertai alasannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbandingan panjang pekerjaan dua jalur</li>
<li>Penulisan alasan pemilihan jalur</li>
<li>Kasus y = (x³ − 8)/(x − 2) dan y = ln(x²/√x)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pemilihan jalur adalah keputusan yang dapat dipertanggungjawabkan. Laporan yang baik menyebut jalur yang dipakai beserta alasan singkat mengapa jalur itu lebih murah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama perkirakan panjang kedua jalur, lalu pilih yang lebih pendek, kemudian tuliskan alasannya dalam satu kalimat, misalnya (x³ − 8)/(x − 2) disederhanakan menjadi x² + 2x + 4 (untuk x ≠ 2).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: y = (x³ − 8)/(x − 2) lebih singkat disederhanakan menjadi x² + 2x + 4 dengan catatan x ≠ 2 (di x = 3, y′(3) = 8), sedangkan ln(x²/√x) disederhanakan menjadi 1,5 ln x. Latihan: pilih jalur untuk y = (x³ − 27)/(x − 3) (x ≠ 3).</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak membahas penyederhanaan yang mengubah domain secara mendalam; hal itu sudah dibahas pada Bab 16 Subbab E.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai Bab 16 Subbab A sampai D dan menjadi kasus kelima. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.1–3.6 sintesis aturan diferensiasi; Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §3.3 &amp; §3.6 studi kasus aturan diferensiasi.</p>
<h4>Kesalahan umum</h4>
<p>Memilih jalur yang lebih panjang tanpa alasan, lalu kehabisan waktu dan menambah peluang kesalahan.</p>

  </details>

  <details>
  <summary><h3>F. Kasus enam: laporan akhir dan daftar periksa penyerahan</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan tidak menetapkan format baku penulisan; susunan yang dianjurkan bersifat praktis dan dapat disesuaikan.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menyusun laporan akhir penurunan fungsi yang memuat hasil, pemeriksaan, tafsiran, dan titik khusus, lalu memeriksanya dengan daftar periksa.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Enam butir daftar periksa penyerahan laporan</li>
<li>Susunan laporan: fungsi, turunan, pemeriksaan, tafsiran, titik khusus</li>
<li>Kasus laporan lengkap untuk y = x² ln(3x)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Laporan akhir adalah bentuk jadi pekerjaan diferensiasi. Daftar periksa membuat penyerahan dapat diperiksa sebelum dikirim, bukan setelah kesalahannya ditemukan pembaca.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama tuliskan fungsinya, lalu turunannya, kemudian pemeriksaan dan tafsirannya, dan terakhir titik khusus, misalnya laporan x² ln(3x) memuat pemberitahuan domain x &gt; 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: laporan untuk y = x² ln(3x) memuat y′ = 2x ln(3x) + x, pemeriksaan pada x = 1 yang memberi y′(1) = 2 ln 3 + 1 ≈ 3,1972, dan catatan domain x &gt; 0. Latihan: susun laporan lengkap untuk y = x e^{−x}.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak menetapkan format baku penulisan; susunan yang dianjurkan bersifat praktis dan dapat disesuaikan.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menutup Bab 20 dan menutup Buku 04 secara keseluruhan. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.1–3.6 sintesis aturan diferensiasi; Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §3.3 &amp; §3.6 studi kasus aturan diferensiasi.</p>
<h4>Kesalahan umum</h4>
<p>Menyerahkan laporan tanpa memeriksa daftar periksa, sehingga domain dan satuan sering tertinggal.</p>

  </details>

  <details>
  <summary><h3>G. Penutup: apa yang sudah dikuasai setelah Buku 04</h3></summary>

  
<p><strong>Catatan:</strong> Pembahasan tidak memberi ujian akhir; penilaian dilakukan melalui latihan mandiri dan pemeriksaan diri sendiri.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menilai kesiapan dirinya untuk buku lanjutan berdasarkan daftar kemampuan yang sudah dilatih.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Delapan kemampuan yang menjadi hasil belajar Buku 04</li>
<li>Tanda kesiapan sebelum masuk Buku 05 sampai Buku 08</li>
<li>Latihan mandiri sebagai penutup</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Bagian penutup menegaskan hasil belajar yang nyata. Pembaca yang dapat melakukan delapan hal berikut sudah siap memakai turunan pada buku lanjutan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama periksa setiap kemampuan pada daftar, lalu tandai yang belum mantap, kemudian kerjakan latihan tambahan pada topik itu, misalnya menurunkan fungsi majemuk tanpa melihat contoh.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pembaca yang dapat menurunkan tolok ukur y = e^{2x} sin x menjadi y′ = e^{2x}(2 sin x + cos x) dengan pemeriksaan y′(0) = 1 dan menafsirkan satuannya sudah siap masuk ke Buku 05. Latihan: tandai satu topik yang perlu diulang dan kerjakan tiga soal tambahan.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak memberi ujian akhir; penilaian dilakukan melalui latihan mandiri dan pemeriksaan diri sendiri.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menutup Buku 04 dan menyerahkan pembaca ke Buku 05 sampai Buku 08. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.1–3.6 sintesis aturan diferensiasi; Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §3.3 &amp; §3.6 studi kasus aturan diferensiasi.</p>
<h4>Kesalahan umum</h4>
<p>Merasa sudah menguasai seluruh isi karena pernah membacanya, padahal belum pernah menurunkan fungsi majemuk tanpa contoh.</p>

  </details>

</details>
