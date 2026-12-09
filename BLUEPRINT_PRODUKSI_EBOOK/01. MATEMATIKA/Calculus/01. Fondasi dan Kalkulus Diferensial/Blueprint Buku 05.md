<h1>Aplikasi Turunan dalam Optimasi: Ekstrem, Kendala, dan Metode Numerik</h1>

<p><strong>Catatan:</strong> Batas: seluruh buku bekerja pada optimasi fungsi satu peubah beserta pratinjau terbatas untuk kendala dan dua peubah; analisis kualitatif grafik menjadi milik Buku 06, diferensiasi implisit dan fungsi invers menjadi milik Buku 07, aproksimasi serta teorema nilai rata-rata menjadi milik Buku 08, dan pemilik sebenarnya pengali Lagrange, Hessian, serta metode gradien adalah Aljabar Linier Buku 18 dan Ilmu Komputer Buku 33 yang disebut pada bab terkait.</p>

<h2>Daftar Bab Buku 05</h2>

<p><strong>Batas Cakupan:</strong> Buku “Aplikasi Turunan dalam Optimasi” menguraikan 20 bab berikut: Bab 1 Konsep Dasar Optimasi dan Ekstremum; Bab 2 Titik Kritis dan Uji Turunan Pertama; Bab 3 Uji Turunan Kedua dan Kekonkavan; Bab 4 Optimasi pada Interval Tertutup; Bab 5 Optimasi Fungsi Rasional; Bab 6 Optimasi Fungsi Trigonometri; Bab 7 Aplikasi Optimasi dalam Geometri: Luas dan Volume; Bab 8 Aplikasi Optimasi dalam Geometri: Jarak dan Lintasan; Bab 9 Aplikasi Optimasi dalam Ekonomi: Keuntungan dan Biaya; Bab 10 Aplikasi Optimasi dalam Ekonomi: Elastisitas dan Pendapatan; Bab 11 Aplikasi Optimasi dalam Fisika: Waktu dan Lintasan; Bab 12 Aplikasi Optimasi dalam Fisika: Daya dan Efisiensi; Bab 13 Aplikasi Optimasi dalam Teknik dan Desain; Bab 14 Optimasi dengan Kendala Satu Variabel (Substitusi); Bab 15 Optimasi dengan Kendala (Pengali Lagrange); Bab 16 Pengantar Optimasi Multivariabel; Bab 17 Optimasi Numerik: Metode Newton dan Sekan; Bab 18 Optimasi Numerik: Metode Gradien; Bab 19 Kasus Batas dan Analisis Sensitivitas; Bab 20 Verifikasi, Kesalahan Umum, dan Studi Kasus Terpadu. Kedua puluh bab itu seluruhnya menjadi cakupan buku ini. Buku-buku lain dalam rumpun 01. Fondasi dan Kalkulus Diferensial — Buku 04 Turunan dan Aturan Diferensiasi, Buku 06 Analisis Kualitatif Fungsi, Buku 07 Diferensiasi Implisit dan Fungsi Invers, Buku 08 Aproksimasi Linear dan Teorema Nilai Rata-Rata — membahas pokoknya masing-masing dan tidak diulang di sini. Buku 01 sampai Buku 03 pada rumpun yang sama memuat prasyarat yang dipakai, yaitu fungsi dan geometri analitik, transformasi grafik, serta limit dan kekontinuan.</p>

<details>
<summary><h2>Bab 1: Konsep Dasar Optimasi dan Ekstremum</h2></summary>

<p><strong>Catatan:</strong> Bab ini menetapkan kosakata optimasi yang dipakai sepanjang buku, yaitu pembedaan maksimum dan minimum, pembedaan nilai ekstrem lokal dari global, serta syarat keberadaan nilai ekstrem pada fungsi kontinu di interval tertutup, sehingga pembaca mengenali jenis masalah yang dihadapinya sebelum memilih alat. Pembuktian formal teorema nilai ekstrem tidak dikerjakan di sini karena menjadi milik Buku 03 Bab 16.</p>

  <details>
  <summary><h3>A. Masalah optimasi sebagai pencarian nilai terbaik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan sebuah masalah nyata menjadi pertanyaan optimasi yang menyebut besaran sasaran, peubah keputusan, dan wilayah nilai yang boleh dipakai, sehingga soal cerita berubah menjadi masalah matematis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ciri masalah optimasi: ada satu besaran yang hendak dimaksimalkan atau diminimalkan dan ada peubah yang bebas dipilih di dalam batas tertentu</li>
    <li>Perumusan tiga bagian: besaran sasaran ditulis sebagai fungsi, peubah keputusan diberi lambang, dan batas nilai peubah dinyatakan sebagai selang</li>
    <li>Penerjemahan kata “terbesar”, “terkecil”, “termurah”, dan “tercepat” menjadi maksimum atau minimum yang eksplisit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Masalah optimasi adalah masalah memilih nilai peubah keputusan di dalam daerah yang diizinkan supaya besaran sasaran mencapai nilai terbaik. Fungsi sasaran ditulis f(x) dengan x peubah keputusan, sedangkan daerah yang diizinkan ditulis D dan disebut daerah layak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama sebut besaran yang dioptimalkan beserta satuannya, lalu pilih satu lambang untuk peubah keputusan dan tuliskan batasnya, kemudian susun f(x) dari hubungan yang diketahui dan pastikan f hanya memuat peubah keputusan itu, misalnya luas pagar persegi panjang berpagar keliling 40 meter menjadi L(x) = x(20 − x) dengan 0 ≤ x ≤ 20.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah kawat 40 cm dibentuk persegi panjang, luasnya ditulis L(x) = x(20 − x) cm² untuk lebar x cm dengan 0 ≤ x ≤ 20, sehingga masalahnya menjadi mencari x yang membuat L terbesar. Latihan: sebuah kotak tanpa tutup bervolume 500 cm³ beralas persegi bersisi s cm; tuliskan luas bahan sebagai fungsi s, yaitu 2s² + 2000/s, dan sebutkan batas s > 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Perumusan berhenti pada penyusunan fungsi sasaran dan daerah layak; pencarian nilai terbaiknya belum dikerjakan di sini karena menjadi isi Subbab B sampai Subbab E bab ini, sedangkan penggabungan dua peubah menjadi satu peubah melalui kendala menjadi isi Bab 14 buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menjadi pintu masuk seluruh buku; rumus turunan yang dipakai untuk mencari nilai terbaik sudah tuntas di Buku 04 Bab 3, sedangkan penulisan selang sebagai daerah layak dilatih di Buku 01 Bab 3. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.7 langkah penyusunan masalah optimasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan fungsi sasaran yang masih memuat dua peubah lalu mencari turunannya, padahal fungsi dua peubah tidak dapat diturunkan terhadap satu peubah sebelum hubungan antar-peubah dipakai untuk menghapus salah satunya.</p>

  </details>

  <details>
  <summary><h3>B. Maksimum dan minimum lokal serta global</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan nilai ekstrem lokal dari global pada sebuah grafik dan menyebutkan nilai beserta titik tempat nilai itu dicapai, bukan hanya salah satunya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi maksimum lokal dan minimum lokal melalui perbandingan dengan nilai di sekitar titik, bukan dengan seluruh domain</li>
    <li>Definisi maksimum global dan minimum global melalui perbandingan dengan seluruh nilai fungsi pada domain</li>
    <li>Pembedaan nilai ekstrem dari titik ekstrem: satu bilangan hasil versus satu titik masukan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>f(c) disebut maksimum lokal bila f(c) ≥ f(x) untuk semua x di suatu selang terbuka yang memuat c. f(c) disebut maksimum global bila f(c) ≥ f(x) untuk semua x di domain. Titik c disebut titik maksimum, sedangkan f(c) disebut nilai maksimum.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tandai seluruh titik puncak dan lembah pada grafik, lalu periksa apakah titik itu lebih tinggi atau lebih rendah daripada titik di kiri dan kanannya saja untuk menetapkan status lokal, kemudian bandingkan dengan seluruh kurva untuk menetapkan status global, misalnya f(x) = x³ − 3x pada −2 ≤ x ≤ 3 memberi maksimum lokal f(−1) = 2, minimum lokal f(1) = −2, maksimum global f(3) = 18, dan minimum global f(1) = −2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada f(x) = x² dengan domain semua bilangan real, f(0) = 0 adalah minimum global sekaligus minimum lokal, dan fungsi itu tidak punya maksimum karena nilainya membesar tanpa batas. Latihan: untuk f(x) = x³ − 3x pada −2 ≤ x ≤ 3, sebutkan maksimum lokal, minimum lokal, maksimum global, dan minimum global beserta nilainya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembedaan ini berhenti pada pembacaan grafik dan penetapan status; cara mencari titiknya secara aljabar dibangun pada Bab 2 dan Bab 3 buku ini, sedangkan perilaku fungsi di ujung selang tak berhingga menjadi milik Buku 06 Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Kosakata lokal dan global dipakai terus sampai Bab 20 buku ini; bahan grafik yang dibaca di sini sudah dibangun pada Buku 02 Bab 3 tentang pembacaan domain dan range dari grafik. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.1 definisi maksimum dan minimum lokal serta global.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut titik ekstrem padahal yang dimaksud nilai ekstrem, misalnya menjawab “maksimumnya x = 2” ketika nilai maksimumnya f(2) = 5.</p>

  </details>

  <details>
  <summary><h3>C. Titik kritis sebagai calon ekstremum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendaftar seluruh titik kritis sebuah fungsi dengan menyelesaikan f′(x) = 0 dan memeriksa titik tempat f′ tidak ada, lalu menyatakan bahwa daftar itu memuat semua calon ekstremum interior.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi titik kritis: titik interior domain tempat f′(x) = 0 atau tempat f′(x) tidak ada</li>
    <li>Penyelesaian f′(x) = 0 untuk polinomial dan fungsi rasional sederhana</li>
    <li>Contoh titik kritis yang lahir dari ketiadaan turunan, yaitu titik sudut nilai mutlak dan titik ujung domain akar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik kritis fungsi f adalah bilangan c di dalam domain f dengan f′(c) = 0 atau f′(c) tidak ada. Setiap ekstrem lokal interior wajib terjadi di titik kritis, tetapi tidak setiap titik kritis menghasilkan ekstrem.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama turunkan f dan tulis f′ dalam bentuk terfaktor, lalu selesaikan f′(x) = 0 dan catat akar realnya, kemudian periksa penyebut atau batas domain untuk menemukan titik tempat f′ tidak ada, misalnya f(x) = x³ − 3x memberi f′(x) = 3x² − 3 = 3(x − 1)(x + 1) sehingga titik kritisnya x = −1 dan x = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = |x − 2| mempunyai titik kritis x = 2 karena turunannya tidak ada di sana, dan titik itu memang minimum global. Latihan: daftarkan seluruh titik kritis f(x) = x³ − 3x² + 1, yang memberikan f′(x) = 3x(x − 2) sehingga titik kritisnya x = 0 dan x = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pendaftaran berhenti pada penetapan calon; penetapan jenis ekstremum memakai uji turunan pertama pada Bab 2 dan uji turunan kedua pada Bab 3 buku ini, sedangkan penggolongan lengkap titik tak terturunkan menjadi milik Buku 04 Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Daftar titik kritis menjadi bahan baku Bab 2 sampai Bab 4 buku ini, dan pemeriksaan ketiadaan turunan memakai hasil Buku 04 Bab 12 tentang titik balik tajam. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.1 definisi bilangan kritis.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menyelesaikan f′(x) = 0 lalu melupakan titik tempat f′ tidak ada, sehingga minimum pada titik sudut nilai mutlak terlewat.</p>

  </details>

  <details>
  <summary><h3>D. Syarat keberadaan nilai ekstrem pada selang tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan syarat teorema nilai ekstrem dan menunjukkan contoh fungsi yang gagal memenuhinya sehingga nilai ekstremnya tidak dijamin ada.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pernyataan teorema nilai ekstrem: fungsi kontinu pada selang tertutup pasti mencapai maksimum dan minimum global</li>
    <li>Kegagalan syarat kekontinuan pada contoh fungsi berlubang di dalam selang tertutup</li>
    <li>Kegagalan syarat ketertutupan selang pada contoh fungsi naik monoton di selang buka</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema nilai ekstrem menyatakan bahwa bila f kontinu pada [a, b], maka ada c dan d di [a, b] dengan f(c) ≤ f(x) ≤ f(d) untuk semua x di [a, b]. Kedua syarat, yaitu kekontinuan dan ketertutupan selang, wajib dipenuhi bersama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa kekontinuan f pada seluruh titik di dalam selang, lalu periksa bahwa kedua ujung selang termasuk domain, kemudian simpulkan ada tidaknya jaminan, misalnya f(x) = 1/x pada (0, 1] tidak pernah mencapai maksimum karena nilainya membesar tanpa batas saat x mendekati 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = x² pada [−1, 2] memenuhi kedua syarat sehingga mencapai minimum f(0) = 0 dan maksimum f(2) = 4. Latihan: tunjukkan bahwa f(x) = x pada (0, 1) tidak mencapai maksimum maupun minimum walaupun fungsinya kontinu di seluruh titiknya.</p>
  <h4>Batas Cakupan</h4>
  <p>Jaminan keberadaan berhenti pada pernyataan ada atau tidak ada; cara menemukan nilai itu diuraikan pada Bab 4 buku ini, sedangkan pembuktian formal teorema menjadi milik Buku 03 Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Jaminan ini menjadi dasar prosedur Bab 4 buku ini, dan bahan kekontinuannya sudah dibangun pada Buku 03 Bab 9 tentang kekontinuan satu titik. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.3 teorema nilai ekstrem.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa fungsi kontinu selalu mencapai ekstrem padahal selangnya terbuka, misalnya pada f(x) = x pada (0, 1).</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: titik kritis yang bukan ekstremum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa sebuah titik kritis dapat sama sekali bukan ekstremum dengan memeriksa tanda turunan di kiri dan kanannya, sehingga pembaca berhenti menyamakan titik kritis dengan jawaban.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh titik belok datar: f(x) = x³ di x = 0 dengan f′(0) = 0 tetapi fungsi tetap naik di kedua sisinya</li>
    <li>Perbandingan dua titik kritis pada satu fungsi yang salah satunya ekstrem dan yang lain bukan</li>
    <li>Kesimpulan mengapa daftar titik kritis hanya daftar calon</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik kritis yang bukan ekstrem disebut titik belok datar pada fungsi satu peubah. Pada titik itu f′ berganti dari positif ke positif atau dari negatif ke negatif, sehingga arah fungsi tidak berbalik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih titik kritis yang dicurigai, lalu hitung f′ pada satu nilai di kiri dan satu nilai di kanan titik itu, kemudian bandingkan tandanya, misalnya f(x) = x³ memberi f′(−0,1) = 0,03 dan f′(0,1) = 0,03 sehingga x = 0 bukan ekstrem.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = x³ − 3x mempunyai titik kritis x = −1 dan x = 1 yang keduanya ekstrem, sedangkan g(x) = x³ hanya mempunyai titik kritis x = 0 yang bukan ekstrem. Latihan: periksa apakah x = 0 pada f(x) = x⁴ merupakan ekstrem, lalu bandingkan hasilnya dengan x³.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan berhenti pada penetapan bukan-ekstrem; penamaan titik itu sebagai titik belok beserta analisis kecekungannya menjadi milik Buku 06 Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Hasil subbab ini menutup rangkaian Bab 1 dan menyiapkan uji yang lebih murah pada Bab 2, sementara penafsiran geometris titik belok dipinjamkan ke Buku 06 Bab 4. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §3.1 contoh bilangan kritis yang bukan ekstrem.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa f′(c) = 0 pasti menghasilkan ekstrem, sehingga x³ dikira mempunyai minimum di x = 0.</p>

  </details>

</details>
