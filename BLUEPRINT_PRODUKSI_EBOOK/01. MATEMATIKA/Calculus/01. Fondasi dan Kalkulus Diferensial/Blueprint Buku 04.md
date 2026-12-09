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
