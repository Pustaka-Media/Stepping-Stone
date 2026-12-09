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

  <details>
  <summary><h3>F. Ringkasan kosakata dan peta alat optimasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan setiap pertanyaan optimasi ke alat yang tersedia pada buku ini, lalu menyebutkan bab tempat alat itu dibangun.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peta empat pertanyaan: apakah ada kendala, apakah kendalanya dapat diselesaikan, apakah selangnya tertutup, dan apakah selesaian eksaknya tersedia</li>
    <li>Peta lima alat: prosedur selang tertutup, substitusi, pengali Lagrange, Newton dan sekan, serta metode gradien</li>
    <li>Peta bab rujukan tiap alat beserta batasnya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta alat adalah daftar pertanyaan yang menuntun pemilihan metode: tanpa kendala memakai prosedur selang tertutup Bab 4, dengan kendala yang dapat diselesaikan memakai substitusi Bab 14, kendala yang tidak dapat diselesaikan memakai pengali Lagrange Bab 15, selesaian eksak yang tidak tersedia memakai Newton atau sekan Bab 17, dan masalah berdimensi banyak memakai metode gradien Bab 18.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tandai ada tidaknya kendala pada soal, lalu periksa apakah kendalanya dapat diselesaikan terhadap satu peubah, kemudian periksa apakah selesaian eksaknya tersedia, dan terakhir pilih alat yang sesuai dengan urutan itu, misalnya memaksimumkan x·y dengan x + y = 10 memakai substitusi Bab 14.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kotak bervolume tetap dengan bahan terbatas memakai prosedur selang tertutup setelah kendalanya dipakai, sedangkan kendala x³ + y³ + xy = 4 memaksa pemakaian pengali Lagrange Bab 15. Latihan: sebutkan alat dan babnya untuk soal memaksimumkan laba dengan kapasitas produksi yang terbatas.</p>
  <h4>Batas Cakupan</h4>
  <p>Peta ini hanya mencakup alat yang dibangun pada Buku 05; masalah dengan kendala pertidaksamaan banyak dan masalah tak linear berskala besar tidak dibahas di rumpun ini dan menjadi bahan Aljabar Linier Buku 18 serta Ilmu Komputer Buku 33.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 1 dengan pandangan menyeluruh, sehingga pembaca mengetahui bahwa setiap bab berikutnya menempati satu kotak pada peta ini. Sumber: Chiang dan Wainwright, *Fundamental Methods of Mathematical Economics* 4e, McGraw-Hill (2005), Bab 12 peta metode optimasi berkendala.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih alat yang paling baru dipelajari untuk semua soal, tanpa memeriksa bentuk kendalanya lebih dahulu.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Titik Kritis dan Uji Turunan Pertama</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengubah daftar calon dari Bab 1 menjadi keputusan yang pasti: setelah titik kritis ditemukan, tanda f′ di antara titik-titik itu menentukan apakah fungsi naik, turun, atau berhenti berbalik. Fokusnya penetapan jenis ekstrem dan pembuktian optimalitas; tabel tanda dan sketsa kurva yang lengkap menjadi milik Buku 06 Bab 3.</p>

  <details>
  <summary><h3>A. Menyusun garis bilangan titik kritis dan selang uji</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah domain menjadi selang-selang yang dipisahkan titik kritis dan memilih satu titik uji di dalam tiap selang, sehingga tanda f′ dapat ditetapkan tanpa menggambar kurva.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penataan titik kritis menaik pada garis bilangan sehingga domain terpecah menjadi selang terbuka yang tidak bertumpang tindih</li>
    <li>Pemilihan titik uji di dalam selang, bukan pada titik kritisnya, karena f′ bernilai nol atau tidak ada di titik itu</li>
    <li>Penulisan hasil sebagai tabel dua baris: selang dan tanda f′</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik uji adalah bilangan sembarang di dalam satu selang yang dipakai menghitung tanda f′ untuk seluruh selang itu. Garis bilangan titik kritis adalah garis yang memuat semua titik kritis secara menaik dan membagi domain menjadi selang-selang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama urutkan titik kritis dari kecil ke besar, lalu tandai titik itu pada garis bilangan dan bentuk selang di antaranya, kemudian pilih satu titik uji per selang dan hitung tanda f′ di titik itu, misalnya f(x) = x³ − 3x dengan titik kritis −1 dan 1 menghasilkan selang (−∞, −1), (−1, 1), dan (1, ∞) dengan titik uji −2, 0, dan 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk f′(x) = 3(x − 1)(x + 1), titik uji x = 0 memberi f′(0) = −3 sehingga selang (−1, 1) bertanda negatif. Latihan: susun garis bilangan titik kritis f(x) = x³ − 3x² beserta titik uji tiap selangnya, yaitu 0 dan 2 dengan titik uji −1, 1, dan 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Penyusunan berhenti pada penataan selang dan titik uji; penafsiran tanda sebagai kenaikan dan penurunan dibahas pada Subbab B, sedangkan gambar tabel tanda lengkap sebagai alat sketsa menjadi milik Buku 06 Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Garis bilangan ini dipakai Subbab B sampai Subbab E bab ini, dan bahan pertidaksamaan tanda yang melandasinya sudah dilatih pada Buku 01 Bab 3. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §3.1 tabel tanda turunan pertama.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih titik kritis itu sendiri sebagai titik uji, sehingga f′ bernilai nol dan tanda selang tidak dapat ditentukan.</p>

  </details>

  <details>
  <summary><h3>B. Kemonotonan dari tanda turunan pertama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyimpulkan selang naik dan selang turun sebuah fungsi dari tanda f′ pada tiap selang uji, lalu menuliskannya sebagai pertidaksamaan yang dapat diperiksa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kaitan tanda f′ dengan arah fungsi: f′ > 0 berarti naik dan f′ < 0 berarti turun pada selang terbuka</li>
    <li>Penulisan kesimpulan sebagai daftar selang, bukan sebagai satu kalimat umum</li>
    <li>Kasus f′ bertanda sama di kiri dan kanan sebuah titik kritis sehingga fungsi tidak berbalik arah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi f disebut naik pada selang I bila untuk setiap a < b di I berlaku f(a) < f(b). Fungsi f disebut turun pada I bila untuk setiap a < b di I berlaku f(a) > f(b). Tanda f′ pada selang terbuka menetapkan sifat itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung tanda f′ di tiap selang uji, lalu terjemahkan tanda positif menjadi naik dan tanda negatif menjadi turun, kemudian tuliskan hasilnya sebagai gabungan selang, misalnya f(x) = x³ − 3x naik pada (−∞, −1) dan (1, ∞) serta turun pada (−1, 1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = x² turun pada (−∞, 0) karena f′(x) = 2x negatif di sana, dan naik pada (0, ∞) karena f′(x) positif. Latihan: tentukan selang naik dan turun f(x) = x³ − 3x², yang memberi f′(x) = 3x(x − 2) sehingga naik pada (−∞, 0) dan (2, ∞) serta turun pada (0, 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Kesimpulan dibatasi pada selang terbuka di antara titik kritis; penyajian gabungan kemonotonan dengan kecekungan dalam satu tabel sketsa menjadi milik Buku 06 Bab 3 dan Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Hasil kemonotonan ini menjadi bahan uji turunan pertama pada Subbab C, dan pembuktian hubungan tanda f′ dengan kemonotonan memakai teorema nilai rata-rata Buku 08 Bab 8. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.3 uji kenaikan dan penurunan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan fungsi naik pada titik kritis karena f′ bernilai nol di sana, padahal sifat naik dan turun ditetapkan pada selang, bukan pada satu titik.</p>

  </details>

  <details>
  <summary><h3>C. Uji turunan pertama untuk menetapkan jenis ekstrem</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan sebuah titik kritis sebagai maksimum lokal, minimum lokal, atau bukan ekstrem berdasarkan perubahan tanda f′ ketika melewati titik itu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan perubahan tanda: positif ke negatif berarti maksimum lokal, negatif ke positif berarti minimum lokal, tanda tetap berarti bukan ekstrem</li>
    <li>Penerapan aturan pada titik kritis yang lahir dari ketiadaan turunan</li>
    <li>Penyusunan kalimat kesimpulan yang menyebut titik dan nilainya sekaligus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji turunan pertama menyatakan bahwa bila f kontinu di titik kritis c dan f′ berganti tanda dari positif ke negatif di c, maka f(c) adalah maksimum lokal; bila berganti dari negatif ke positif, f(c) adalah minimum lokal; bila tandanya tetap, f(c) bukan ekstrem.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pastikan f kontinu di titik kritis, lalu baca tanda f′ tepat di kiri dan tepat di kanan titik itu dari garis bilangan Subbab A, kemudian terapkan aturan perubahan tanda dan hitung nilai f(c), misalnya f(x) = x³ − 3x memberi maksimum lokal di x = −1 dengan nilai 2 karena tanda berubah positif ke negatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = x³ − 3x mempunyai minimum lokal di x = 1 dengan nilai f(1) = −2 karena tanda f′ berubah negatif ke positif. Latihan: tetapkan jenis titik kritis f(x) = x + 4/x pada domain x > 0, yang memberi f′(x) = 1 − 4/x² sehingga x = 2 adalah minimum lokal dengan nilai 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Uji ini hanya menetapkan status lokal; penetapan status global pada selang tertutup dikerjakan pada Bab 4 buku ini, sedangkan penggolongan titik kritis tempat f′ tidak ada secara umum menjadi milik Buku 04 Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Uji ini melanjutkan garis bilangan Subbab A dan menjadi alternatif yang lebih murah daripada uji turunan kedua pada Bab 3 bila f″ sulit dihitung. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.5 uji turunan pertama.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan maksimum hanya karena f′ positif sebelum titik kritis tanpa memeriksa tanda sesudahnya, sehingga titik belok datar dikira maksimum.</p>

  </details>

  <details>
  <summary><h3>D. Titik kritis di ujung domain dan titik tak terturunkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperlakukan titik ujung domain dan titik tempat f′ tidak ada sebagai titik kritis yang wajib masuk pemeriksaan, termasuk pada fungsi yang domainnya terbatas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik ujung selang tertutup sebagai calon ekstrem walaupun f′ tidak nol di sana</li>
    <li>Titik sudut dan titik ujung akar sebagai titik kritis tanpa turunan</li>
    <li>Pemeriksaan sepihak pada titik ujung, yaitu tanda f′ hanya dari satu arah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik ujung domain adalah titik batas tempat fungsi masih terdefinisi tetapi lingkungan di sekitarnya tidak penuh. Titik tak terturunkan adalah titik tempat f′ tidak ada, sehingga uji berbasis nilai f′ tidak dapat dipakai dan pemeriksaan harus memakai perbandingan nilai fungsi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama daftarkan titik kritis interior dan titik ujung domain, lalu periksa tanda f′ dari satu arah saja pada titik ujung, kemudian bandingkan nilai fungsi di semua calon itu, misalnya f(x) = √x pada 0 ≤ x ≤ 4 memberi titik kritis di x = 0 yang merupakan minimum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = x pada 1 ≤ x ≤ 3 tidak punya titik kritis interior, sehingga nilai ekstremnya hanya di ujung, yaitu f(1) = 1 dan f(3) = 3; contoh kedua f(x) = |x| pada −1 ≤ x ≤ 2 memberi minimum f(0) = 0 pada titik tak terturunkan. Latihan: tentukan nilai minimum dan maksimum f(x) = x² pada [−1, 2] dengan memeriksa ujung dan titik kritisnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemberlakuan titik ujung di sini masih dibahas sebagai pelengkap uji turunan pertama; prosedur baku membandingkan ujung dan titik kritis pada selang tertutup menjadi isi Bab 4 buku ini, dan klasifikasi titik tak terturunkan menjadi milik Buku 04 Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menjembatani uji turunan pertama dengan prosedur Bab 4, dan pemeriksaan sepihak yang dipakai sudah dilatih pada Buku 04 Bab 1 Subbab E. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.1 metode selang tertutup.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewati titik ujung karena f′ di sana tidak pernah nol, sehingga nilai terbesar pada selang tertutup tidak ditemukan.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: perubahan tanda yang tidak menentu pada titik kritis berderajat genap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani titik kritis yang tanda f′-nya sukar dibaca langsung karena faktor berpangkat genap, dengan memfaktorkan ulang dan menetapkan tanda lewat uji titik, bukan lewat dugaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktor berpangkat genap pada f′ yang tidak berganti tanda ketika dilewati</li>
    <li>Contoh f(x) = x⁴ dengan f′(x) = 4x³ dan f(x) = x⁵ dengan f′(x) = 5x⁴</li>
    <li>Pembacaan tanda lewat bentuk terfaktor, bukan lewat besar nilai f′</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor berpangkat genap pada f′ adalah faktor (x − c) dengan pangkat 2, 4, 6, dan seterusnya. Faktor semacam itu tidak mengubah tanda f′ ketika x melewati c, sehingga titik c bukan titik balik arah fungsi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama faktorkan f′ selengkap mungkin dan catat pangkat tiap faktor, lalu hitung tanda f′ di satu titik uji per selang tanpa menghitung nilainya secara penuh, kemudian simpulkan perubahan tanda hanya dari faktor berpangkat ganjil, misalnya f(x) = x⁵ memberi f′(x) = 5x⁴ yang bertanda positif di kedua sisi x = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = x⁴ mempunyai titik kritis x = 0 yang bukan ekstrem karena f′(x) = 4x³ negatif di kiri dan positif di kanan, sehingga sebenarnya x = 0 adalah minimum; sedangkan g(x) = x⁵ dengan g′(x) = 5x⁴ bertanda positif di kedua sisi sehingga x = 0 bukan ekstrem. Latihan: tetapkan jenis titik kritis f(x) = (x − 1)⁴.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembacaan tanda lewat pangkat faktor berhenti pada fungsi polinomial terfaktor; analisis bentuk kurva di sekitar titik itu dan penamaan titik belok menjadi milik Buku 06 Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 2 dengan menunjukkan batas uji turunan pertama; kelanjutannya ialah uji turunan kedua pada Bab 3 yang memakai tanda f″, bukan tanda f′. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §3.1 pengaruh multiplisitas faktor turunan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan ekstrem dari pangkat faktor yang tinggi, misalnya mengira x⁵ mempunyai titik belok karena kurvanya tampak datar di sekitar nol.</p>

  </details>

  <details>
  <summary><h3>F. Membaca fungsi naik dan turun pada grafik sebelum menghitung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperkirakan letak selang naik dan turun sebuah fungsi hanya dengan membaca grafiknya, lalu memakai perkiraan itu sebagai pemeriksa hasil hitung tanda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembacaan arah kurva per ruas antara dua titik kritis yang tampak pada grafik</li>
    <li>Pencocokan perkiraan grafik dengan garis bilangan hasil hitung pada Subbab A</li>
    <li>Penandaan ruas grafik yang datar sebagai calon titik kritis berderajat genap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perkiraan grafik adalah dugaan selang naik dan turun yang dibaca dari gambar kurva. Dugaan itu dipakai sebagai pembanding hasil hitung, bukan sebagai pengganti hitung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tandai titik puncak dan lembah yang tampak, lalu baca arah kurva di antara titik itu, kemudian cocokkan dengan garis bilangan titik kritis hasil hitung, misalnya grafik f(x) = x³ − 3x tampak naik di kiri −1, turun di antara −1 dan 1, dan naik sesudah 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada grafik f(x) = x³ − 3x, arah kurva yang terbaca cocok dengan hasil hitung f′(x) = 3x² − 3 pada ketiga selang. Latihan: baca arah kurva f(x) = x³ − 3x² dari gambarnya, lalu cocokkan dengan hasil 3x(x − 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembacaan grafik ini hanya dipakai sebagai pemeriksa; penentuan selang secara pasti tetap memakai tanda f′, dan penggambaran grafik lengkap beserta tabel tanda menjadi milik Buku 06 Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menyiapkan Subbab B dengan dugaan yang dapat diuji, dan memakai keterampilan membaca arah kurva dari Buku 02 Bab 2. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §3.1 membaca grafik turunan dari grafik fungsi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan selang naik dari grafik yang skalanya tidak seragam, sehingga ruas yang tampak turun sebenarnya naik sangat landai.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Uji Turunan Kedua dan Kekonkavan</h2></summary>

<p><strong>Catatan:</strong> Bab ini memakai f″ untuk memutuskan jenis titik kritis tanpa harus menghitung tanda f′ di dua selang, sekaligus menetapkan kecekungan di sekitar titik itu. Uji di sini dipakai sebagai alat penyelesaian optimasi; klasifikasi bentuk kurva secara lengkap beserta daftar titik belok sebagai bahan sketsa menjadi milik Buku 06 Bab 4.</p>

  <details>
  <summary><h3>A. Turunan kedua sebagai laju perubahan kemiringan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung turunan kedua sebuah fungsi dan menafsirkan tandanya sebagai perubahan kemiringan, bukan sebagai kecuraman kurva itu sendiri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi f″(x) dan d²y/dx² beserta cara membacanya</li>
    <li>Perhitungan turunan kedua polinomial, hasil kali, dan fungsi rasional sederhana</li>
    <li>Tafsir tanda f″: kemiringan bertambah atau berkurang ketika x bertambah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan kedua f″ adalah turunan dari f′. Bila f′ menyatakan kemiringan garis singgung, f″ menyatakan laju perubahan kemiringan itu terhadap x. Notasi Leibniznya d²y/dx², notasi aksennya f″(x).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama turunkan f untuk memperoleh f′, lalu turunkan f′ sekali lagi, kemudian sederhanakan hasilnya, misalnya f(x) = x³ − 3x memberi f′(x) = 3x² − 3 dan f″(x) = 6x sehingga f″(1) = 6 dan f″(−1) = −6.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = x + 4/x pada x > 0 memberi f′(x) = 1 − 4/x² dan f″(x) = 8/x³, sehingga f″(2) = 1. Latihan: hitung f″(x) untuk f(x) = x² e^x dan nilai f″(0), yang memberi f″(x) = e^x(x² + 4x + 2) dan f″(0) = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan berhenti pada bentuk f″ dan nilainya; penafsiran tanda sebagai kecekungan dibahas pada Subbab B, sedangkan turunan tingkat tiga dan seterusnya menjadi isi Buku 04 Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menyiapkan bahan uji turunan kedua pada Subbab C dan D, dan aturan turunan hasil kali yang dipakai sudah tuntas di Buku 04 Bab 3. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.3 hubungan turunan kedua dengan kecekungan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira f″ besar berarti kurva curam, padahal kecuraman diukur oleh f′ sedangkan f″ mengukur perubahan kecuraman.</p>

  </details>

  <details>
  <summary><h3>B. Kecekungan dari tanda turunan kedua</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan selang cekung ke atas dan cekung ke bawah dari tanda f″ dan menjelaskan arti geometrisnya terhadap letak kurva terhadap garis singgungnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi cekung ke atas dan cekung ke bawah melalui letak kurva terhadap garis singgung</li>
    <li>Kaitan tanda f″ dengan kedua jenis kecekungan, termasuk syarat fungsi terturunkan dua kali</li>
    <li>Penentuan selang cekung dari tanda f″ yang sudah difaktorkan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kurva cekung ke atas pada selang bila kurvanya terletak di atas setiap garis singgungnya di selang itu, dan f″ > 0 di sana. Kurva cekung ke bawah bila terletak di bawah setiap garis singgungnya, dan f″ < 0 di sana.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung f″ dan faktorkan, lalu tentukan titik tempat f″ = 0 atau tidak ada sebagai batas selang, kemudian hitung tanda f″ di tiap selang, misalnya f(x) = x³ − 3x memberi f″(x) = 6x sehingga cekung ke bawah pada x < 0 dan cekung ke atas pada x > 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = x² cekung ke atas di seluruh garis bilangan karena f″(x) = 2 positif, sedangkan f(x) = −x² cekung ke bawah karena f″(x) = −2. Latihan: tentukan selang kecekungan f(x) = x⁴ − 6x², yang memberi f″(x) = 12x² − 12 sehingga cekung ke atas pada |x| > 1 dan cekung ke bawah pada |x| < 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Penetapan selang kecekungan di sini dipakai hanya untuk keperluan uji ekstrem; penyajian kecekungan bersama kemonotonan dalam tabel sketsa dan penentuan titik belok secara lengkap menjadi milik Buku 06 Bab 4 dan Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Hasil kecekungan dipakai Subbab C untuk menetapkan jenis ekstrem dan dipinjamkan ke Buku 06 Bab 4, sementara bahan garis singgung yang dipakai sebagai pembanding sudah dibangun pada Buku 04 Bab 4. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.5 definisi kecekungan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar arti kedua kecekungan, sehingga kurva yang membuka ke atas disebut cekung ke bawah.</p>

  </details>

  <details>
  <summary><h3>C. Uji turunan kedua pada titik kritis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan jenis titik kritis memakai tanda f″ di titik itu, dan menyatakan dengan tepat kapan uji ini tidak memberi keputusan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan uji: f′(c) = 0 dan f″(c) > 0 berarti minimum lokal, f″(c) < 0 berarti maksimum lokal</li>
    <li>Kasus f″(c) = 0 yang membuat uji gagal dan harus dikembalikan ke uji turunan pertama</li>
    <li>Perbandingan biaya hitung antara uji turunan pertama dan uji turunan kedua</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji turunan kedua menyatakan bahwa bila f′(c) = 0 dan f″(c) > 0, maka f(c) adalah minimum lokal; bila f″(c) < 0, maka f(c) adalah maksimum lokal; bila f″(c) = 0, uji ini tidak menentukan apa pun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama cari titik kritis c dari f′(c) = 0, lalu hitung f″(c), kemudian terapkan aturan tanda dan hitung f(c), misalnya f(x) = x³ − 3x memberi f″(−1) = −6 sehingga x = −1 adalah maksimum lokal bernilai 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = x + 4/x pada x > 0 memberi f′(2) = 0 dan f″(2) = 1 > 0 sehingga x = 2 adalah minimum lokal bernilai 4. Latihan: tetapkan jenis titik kritis f(x) = x³ − 6x² + 9x, yang memberi f′(x) = 3(x − 1)(x − 3) dengan f″(1) = −6 sehingga x = 1 maksimum lokal dan f″(3) = 6 sehingga x = 3 minimum lokal.</p>
  <h4>Batas Cakupan</h4>
  <p>Uji ini hanya berlaku pada titik kritis yang membuat f″ terdefinisi dan tidak nol; bila f″(c) = 0 atau f″ tidak ada, penyelesaian wajib memakai uji turunan pertama Bab 2 buku ini, sedangkan penamaan titik belok tetap milik Buku 06 Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Uji ini menggantikan uji turunan pertama sebagai jalan pintas pada Bab 2 Subbab C, dan hasilnya dipakai pada penyelesaian masalah optimasi Bab 7 sampai Bab 13. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §3.1 uji turunan kedua.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan uji ketika f″(c) = 0 lalu menyimpulkan titik itu bukan ekstrem, padahal uji tersebut hanya tidak memberi keputusan.</p>

  </details>

  <details>
  <summary><h3>D. Membandingkan kedua uji dan memilih yang murah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih uji turunan pertama atau uji turunan kedua berdasarkan bentuk fungsi, jumlah titik kritis, dan kemudahan menghitung f″, serta mempertanggungjawabkan pilihannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kriteria pemilihan: jumlah titik kritis, kerumitan f″, dan keberadaan titik kritis tanpa turunan</li>
    <li>Contoh fungsi yang lebih murah diselesaikan uji turunan pertama karena f″ rumit</li>
    <li>Contoh fungsi yang lebih murah diselesaikan uji turunan kedua karena f′ sulit difaktorkan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji turunan pertama memerlukan tanda f′ di dua selang, sedangkan uji turunan kedua memerlukan satu nilai f″ di titik kritis. Pemilihan uji disebut murah bila jumlah langkah hitung dan peluang salahnya lebih kecil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung daftar titik kritis, lalu perkirakan biaya menghitung f″ di tiap titik, kemudian pilih uji turunan kedua bila f″ sederhana dan pilih uji turunan pertama bila ada titik kritis tanpa turunan, misalnya f(x) = |x|(x − 2) wajib memakai uji turunan pertama karena f″ tidak ada di x = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = x³ e^x lebih murah diuji dengan turunan pertama karena f″ memuat tiga suku, sedangkan f(x) = x² e^{−x} lebih murah dengan turunan kedua karena f′(x) = e^{−x}(2x − x²) dan f″(2) = −2e^{−2} < 0 langsung menetapkan maksimum. Latihan: tentukan uji mana yang dipakai untuk f(x) = x^{2/3}(x − 5) dan sebutkan alasannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan ini berhenti pada dua uji klasik; uji berbasis turunan tingkat lebih tinggi untuk kasus f″(c) = 0 diserahkan ke Buku 04 Bab 8, dan analisis bentuk kurva menjadi milik Buku 06 Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 2 dan Bab 3 sebagai dua alat setara, lalu menyerahkan pemakaiannya kepada prosedur selang tertutup pada Bab 4 dan masalah terapan pada Bab 7 sampai Bab 13. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.3 ringkasan uji turunan pertama dan kedua.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai uji turunan kedua pada titik kritis yang lahir dari ketiadaan f′, sehingga f″(c) dihitung padahal tidak terdefinisi.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: titik kritis dengan f″ nol yang tetap ekstrem</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa f″(c) = 0 tidak berarti titik kritis bukan ekstrem, dengan membedah f(x) = x⁴ dan f(x) = −x⁴ yang keduanya ekstrem di x = 0.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh f(x) = x⁴ dengan f′(0) = 0 dan f″(0) = 0 tetapi x = 0 minimum global</li>
    <li>Pembedaan kasus f″(0) = 0 yang ekstrem dari kasus f″(0) = 0 yang bukan ekstrem, yaitu f(x) = x³</li>
    <li>Kesimpulan bahwa f″(c) = 0 menuntut pemeriksaan tanda f′</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik kritis dengan f″(c) = 0 disebut titik kritis merosot. Pada titik semacam itu sifat fungsi ditentukan oleh turunan pertama: tanda f′ di kiri dan kanan c.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung f′ dan f″ di titik kritis, lalu bila f″(c) = 0 periksa tanda f′ di kedua sisi c, kemudian tetapkan jenisnya melalui perubahan tanda, misalnya f(x) = x⁴ memberi f′(−0,1) < 0 dan f′(0,1) > 0 sehingga x = 0 minimum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = x⁴ mempunyai minimum global di x = 0 walaupun f″(0) = 0, sedangkan g(x) = x³ hanya mempunyai titik belok datar di x = 0. Latihan: periksa x = 0 pada f(x) = x⁶ dan pada f(x) = x⁷, lalu sebutkan jenis titiknya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembedahan berhenti pada dua contoh polinomial berpangkat; penggolongan umum titik kritis merosot dan kaitannya dengan titik belok berderajat tinggi menjadi milik Buku 06 Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 3 dengan menunjukkan batas uji turunan kedua, lalu menyerahkan kasus sisa itu kepada uji turunan pertama Bab 2. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.5 kasus uji turunan kedua yang gagal.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bukan ekstrem hanya karena f″(c) = 0, sehingga minimum pada x⁴ terlewat.</p>

  </details>

  <details>
  <summary><h3>F. Menyusun fungsi waktu dari gambar rute</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memindahkan sebuah rute ke gambar berskala, memberi lambang pada titik persinggahan, dan menyusun panjang tiap tahap dari gambar itu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggambaran rute dengan sumbu mendatar sebagai tepian dan sumbu tegak sebagai arah menyeberang</li>
    <li>Pemberian lambang x pada jarak titik persinggahan dari titik proyeksi titik awal</li>
    <li>Penyusunan panjang tahap pertama dan tahap kedua dari gambar itu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gambar rute berskala adalah sketsa yang memuat semua titik penting dengan jarak sebenarnya tertulis. Titik persinggahan adalah titik tempat rute berpindah dari satu tahap ke tahap berikutnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama gambar rute dan tandai titik awal, titik akhir, serta titik persinggahan, lalu beri lambang x pada posisi persinggahan, kemudian susun panjang tiap tahap dengan Pythagoras atau selisih lurus, misalnya rute perahu 3 km tegak lurus tepian dan jalan kaki 8 km di tepian memberi tahap pertama √(9 + x²) dan tahap kedua 8 − x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: perahu menyeberang dari titik 3 km di seberang tepian dan berjalan 8 km di tepian menghasilkan panjang tahap √(9 + x²) dan 8 − x untuk x jarak titik persinggahan dari titik proyeksi awal. Latihan: susun panjang kedua tahap bila jarak menyeberang 4 km dan panjang tepian 10 km.</p>
  <h4>Batas Cakupan</h4>
  <p>Penyusunan di sini hanya menghasilkan panjang; pembagiannya dengan kecepatan dan pencarian waktu terpendek dikerjakan pada Subbab A, dan rute dengan lebih dari satu persinggahan tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menyiapkan Subbab A dan B dengan gambar yang sama, dan memakai Pythagoras dari Buku 01 Bab 8. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.7 penyusunan gambar pada masalah waktu tempuh.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan panjang tahap pertama sebagai jarak mendatar saja, padahal perahu bergerak miring sehingga panjangnya adalah sisi miring segitiga.</p>

  </details>

  <details>
  <summary><h3>G. Latihan terpadu: dua uji pada satu fungsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengerjakan satu fungsi dari awal sampai akhir, yaitu menentukan titik kritis, menetapkan jenisnya dengan kedua uji, dan memilih nilai ekstrem globalnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satu fungsi lengkap dengan tiga titik kritis yang harus ditetapkan jenisnya</li>
    <li>Pengerjaan ganda: uji turunan pertama dan uji turunan kedua pada fungsi yang sama</li>
    <li>Pembandingan hasil kedua uji sebagai pemeriksaan silang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengerjaan ganda adalah prosedur mengerjakan satu fungsi dengan dua uji berbeda untuk memastikan hasilnya sama. Titik kritis yang jenisnya berbeda antara kedua uji menandakan kesalahan hitung pada salah satu langkah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan titik kritis dari f′(x) = 0, lalu tetapkan jenisnya dengan perubahan tanda f′, kemudian tetapkan jenisnya sekali lagi dengan tanda f″ di tiap titik, dan terakhir bandingkan hasilnya, misalnya f(x) = x³ − 3x² memberi titik kritis 0 dan 2 dengan f″(0) = −6 serta f″(2) = 6.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = x³ − 3x² mempunyai maksimum lokal f(0) = 0 dan minimum lokal f(2) = −4, dan kedua uji memberi jawaban yang sama. Latihan: kerjakan f(x) = x⁴ − 4x² dengan kedua uji dan sebutkan seluruh ekstrem lokalnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Latihan gabungan ini tidak memperkenalkan gagasan baru; fungsi dengan titik kritis tempat f″ tidak terdefinisi tetap diselesaikan dengan uji turunan pertama sebagaimana dinyatakan pada Bab 2.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 3 dengan latihan yang memakai Bab 2 dan Bab 3 sekaligus, dan menyiapkan pemakaiannya pada Bab 4. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §3.1 latihan gabungan uji turunan pertama dan kedua.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghentikan pengerjaan setelah satu uji tanpa memeriksa hasilnya dengan uji yang lain, sehingga kesalahan hitung pada satu uji tidak pernah tertangkap.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Optimasi pada Interval Tertutup</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyusun prosedur baku yang paling banyak dipakai dalam soal optimasi: nilai fungsi dibandingkan di titik kritis interior dan di kedua ujung selang, sehingga jawaban akhir adalah yang terbesar atau terkecil di antara semua calon. Analisis perilaku ujung selang tak berhingga dan bentuk kurva tidak digarap di sini karena menjadi milik Buku 06 Bab 16.</p>

  <details>
  <summary><h3>A. Prosedur membandingkan nilai di titik kritis dan titik ujung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan prosedur tiga langkah secara lengkap, yaitu mendaftar calon, menghitung nilai fungsi, dan memilih nilai terbesar atau terkecil beserta titiknya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah satu: daftar titik kritis interior beserta titik ujung selang</li>
    <li>Langkah dua: hitung f di setiap calon secara terpisah dan catat satuannya</li>
    <li>Langkah tiga: pilih nilai terbesar dan terkecil, lalu sebutkan titik tempat nilai itu dicapai</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Metode selang tertutup adalah prosedur mencari nilai maksimum dan minimum global fungsi kontinu pada selang tertutup dengan membandingkan nilai fungsi di titik kritis dan di kedua titik ujung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pastikan f kontinu pada [a, b], lalu susun daftar calon yang berisi a, b, dan seluruh titik kritis di (a, b), kemudian hitung nilai fungsi di tiap calon dan pilih yang terbesar serta terkecil, misalnya f(x) = x³ − 3x pada [−2, 3] menghasilkan daftar calon −2, −1, 1, 3 dengan nilai −2, 2, −2, 18 sehingga maksimum global 18 di x = 3 dan minimum global −2 di x = −2 dan x = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = x³ − 3x pada [−2, 3] memberi maksimum 18 di x = 3 dan minimum −2 di x = −2 serta x = 1. Latihan: cari nilai maksimum dan minimum f(x) = x² − 4x + 3 pada [0, 3], yang memberi f′(x) = 2x − 4 dengan calon x = 2, sehingga nilai di 0, 2, dan 3 berturut-turut 3, −1, dan 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Prosedur ini terbatas pada selang tertutup dan fungsi yang kontinu di sana; selang terbuka dan selang tak berhingga memerlukan pemeriksaan ujung yang menjadi isi Subbab C dan D, sedangkan analisis limit di ujung tak hingga menjadi milik Buku 06 Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Prosedur ini merangkum alat Bab 2 dan Bab 3 dan menjadi tulang punggung seluruh penerapan Bab 7 sampai Bab 13; syarat keberadaannya dijamin oleh teorema pada Bab 1 Subbab D. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.1 metode selang tertutup.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan hanya titik kritis lalu melupakan titik ujung, sehingga jawaban terbesar pada selang tertutup sering tidak ditemukan.</p>

  </details>

  <details>
  <summary><h3>B. Menyusun fungsi sasaran satu peubah dari kendala soal cerita</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah soal cerita berselang tertutup menjadi fungsi satu peubah beserta selang tertutupnya, dengan memakai hubungan kendala untuk menghapus peubah yang berlebih.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan peubah keputusan dan penulisan kendala sebagai persamaan</li>
    <li>Penghapusan peubah kedua melalui substitusi kendala ke dalam fungsi sasaran</li>
    <li>Penetapan selang tertutup dari batas fisis soal, misalnya panjang tidak negatif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi sasaran satu peubah adalah fungsi yang seluruhnya dinyatakan dalam satu lambang saja setelah kendala dipakai. Selang tertutup soal adalah batas nilai yang masih masuk akal secara fisis maupun geometris.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tulis fungsi sasaran dua peubah beserta persamaan kendalanya, lalu nyatakan satu peubah dari kendala dan substitusikan sehingga fungsi sasaran tinggal satu peubah, kemudian tetapkan batas peubah dari keadaan fisis, misalnya pagar keliling 40 m memberi L(x) = x(20 − x) dengan 0 ≤ x ≤ 20.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: selembar karton 12 cm × 12 cm dipotong persegi bersisi x cm di keempat sudutnya lalu dilipat menjadi kotak, sehingga V(x) = x(12 − 2x)² dengan 0 ≤ x ≤ 6. Latihan: sebuah tabung tanpa tutup bervolume 1.000 cm³; tuliskan luas bahannya sebagai fungsi jari-jari r, yaitu A(r) = πr² + 2000/r dengan r > 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Penyusunan berhenti pada fungsi dan selangnya; penyelesaiannya dikerjakan pada Subbab C dan pada Bab 7 buku ini, sedangkan kendala yang tidak dapat dihapus menjadi isi Bab 14 dan Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Kemampuan menyusun fungsi ini melanjutkan Bab 1 Subbab A dan menjadi prasyarat seluruh soal terapan Bab 7 sampai Bab 13. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.7 penyusunan fungsi sasaran.</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan selang yang terlalu lebar sehingga memuat nilai yang tidak mungkin secara geometris, misalnya x = 7 pada karton 12 cm yang hanya menyisakan sisi negatif.</p>

  </details>

  <details>
  <summary><h3>C. Optimasi pada selang setengah terbuka dan terbuka</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani selang yang salah satu atau kedua ujungnya tidak termasuk, dengan memeriksa nilai limit di ujung itu sebagai pembanding.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perlakuan ujung terbuka: nilai fungsi di ujung tidak boleh diambil, hanya limitnya</li>
    <li>Contoh kotak bervolume dengan syarat x > 0 yang ujungnya tidak boleh dipakai</li>
    <li>Penentuan ada tidaknya nilai ekstrem pada selang terbuka</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selang setengah terbuka adalah selang yang salah satu ujungnya tidak termasuk, misalnya (0, 6]. Pada selang semacam itu ekstrem global dapat tidak ada walaupun fungsi kontinu di seluruh titiknya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung titik kritis interior seperti biasa, lalu hitung limit fungsi di ujung yang terbuka, kemudian simpulkan nilai terbaik hanya bila nilai itu tercapai di titik kritis interior, misalnya V(x) = x(12 − 2x)² pada 0 < x < 6 mencapai maksimum V(2) = 128 di dalam selang sehingga kesimpulannya sah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: V(x) = x(12 − 2x)² pada 0 ≤ x ≤ 6 memberi maksimum 128 cm³ di x = 2; bila syaratnya diubah menjadi 0 < x < 6, maksimum tetap ada karena tercapai di dalam. Latihan: tentukan maksimum f(x) = x(10 − x) pada 0 < x < 10 dan jelaskan mengapa jawabannya sah.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan ujung terbuka di sini memakai limit hingga; perilaku menuju tak hingga pada selang tak berbatas diserahkan ke Subbab D dan ke Buku 06 Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melengkapi prosedur Subbab A untuk selang yang tidak tertutup, dan keterampilan menghitung limit di ujung sudah dibangun pada Buku 03 Bab 12. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.1 catatan tentang selang buka.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil nilai fungsi di ujung terbuka sebagai jawaban, padahal titik itu bukan anggota domain.</p>

  </details>

  <details>
  <summary><h3>D. Perilaku ujung selang tak berhingga dalam soal optimasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memutuskan ada tidaknya nilai ekstrem pada selang tak berhingga dengan membandingkan nilai di titik kritis terhadap kecenderungan fungsi di ujung, tanpa menggambar kurvanya lebih dahulu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan nilai titik kritis dengan kecenderungan nilai fungsi di ujung, misalnya menuju nol atau menuju tak hingga</li>
    <li>Contoh fungsi yang punya maksimum global tanpa batas domain, yaitu f(x) = x e^{−x}</li>
    <li>Pernyataan kesimpulan yang menyebut alasan tidak adanya nilai ekstrem</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selang tak berhingga adalah selang yang salah satu ujungnya berupa ∞ atau −∞. Pada selang semacam itu nilai ekstrem global hanya ada bila fungsi tidak melampaui nilai di titik kritisnya ketika x menjauh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama cari titik kritis dan nilainya, lalu periksa kecenderungan f(x) ketika x menuju ∞ dan −∞, kemudian simpulkan nilai terbesar hanya bila kecenderungan itu tidak melampaui nilai titik kritis, misalnya f(x) = x e^{−x} pada x ≥ 0 memberi f′(x) = e^{−x}(1 − x) sehingga maksimum f(1) = e^{−1} ≈ 0,368.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = x e^{−x} pada x ≥ 0 mencapai maksimum 0,368 di x = 1 dan nilai di ujung kanan menuju 0, sedangkan f(x) = x³ tidak punya maksimum karena nilainya membesar tanpa batas. Latihan: tentukan ada tidaknya nilai maksimum f(x) = ln x / x pada x > 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembandingan di sini berhenti pada kecenderungan yang sudah dikenal; penentuan asimtot dan analisis limit secara sistematis menjadi milik Buku 06 Bab 6 sampai Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menjembatani prosedur selang tertutup ke Bab 6, dan bahan limit di tak hingga yang dipakai sudah dibangun pada Buku 03 Bab 12. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §3.3 optimasi global.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa titik kritis selalu menjadi maksimum global pada selang tak berhingga, padahal fungsi seperti x³ tidak punya maksimum.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: titik kritis di luar selang yang diberikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali bahwa titik kritis dapat jatuh di luar selang soal, sehingga jawaban hanya ditentukan oleh titik ujung dan titik kritis di dalam selang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan keanggotaan titik kritis pada selang sebelum nilainya dihitung</li>
    <li>Contoh fungsi yang titik kritisnya di luar selang sehingga nilainya monoton</li>
    <li>Akibatnya pada penyusunan kalimat jawaban: hanya calon yang sah boleh dilaporkan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik kritis di luar selang adalah bilangan c dengan f′(c) = 0 tetapi c bukan anggota [a, b]. Titik semacam itu tidak boleh dipakai sebagai calon jawaban karena fungsi tidak pernah dinilai di sana.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama cari seluruh titik kritis fungsi, lalu saring yang terletak di dalam [a, b] saja, kemudian hitung nilai fungsi di calon yang tersisa bersama kedua ujung, misalnya f(x) = x³ − 12x pada [1, 3] memberi f′(x) = 3(x − 2)(x + 2) sehingga hanya x = 2 yang masuk selang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = x³ − 12x pada [1, 3] mempunyai calon 1, 2, 3 dengan nilai −11, −16, −9 sehingga minimum −16 di x = 2 dan maksimum −9 di x = 3. Latihan: cari nilai maksimum dan minimum f(x) = x³ − 3x pada [2, 4] dan perhatikan bahwa titik kritis −1 serta 1 tidak dapat dipakai.</p>
  <h4>Batas Cakupan</h4>
  <p>Penyaringan ini hanya menolak calon di luar selang; perilaku fungsi di luar selang tetap tidak dibahas, dan pembacaannya sebagai grafik menjadi milik Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 4 dengan menegaskan bahwa daerah layak yang benar adalah setengah pekerjaan, sebagaimana sudah dirumuskan pada Bab 1 Subbab A. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.3 langkah metode selang tertutup.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung nilai fungsi di titik kritis luar selang lalu membandingkannya, sehingga jawaban yang dilaporkan bukan nilai pada daerah soal.</p>

  </details>

  <details>
  <summary><h3>F. Menetapkan selang tertutup yang benar dari soal cerita</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan selang tertutup sebuah soal dari batas fisis yang disebut maupun yang tersirat, lalu mempertanggungjawabkan kedua ujungnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas fisis yang tersurat, misalnya panjang bahan yang tersedia</li>
    <li>Batas fisis yang tersirat, misalnya panjang dan lebar tidak boleh negatif</li>
    <li>Pemeriksaan bahwa fungsi sasaran terdefinisi di seluruh selang yang dipilih</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas fisis adalah batas nilai yang berasal dari keadaan nyata soal, bukan dari rumus. Selang tertutup yang sah adalah selang yang seluruh titiknya dapat diwujudkan menurut batas itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama sebut bahan atau ukuran yang tersedia, lalu turunkan batas peubah dari bahan itu, kemudian periksa tanda fungsi di ujung selang, misalnya karton 12 cm memberi 0 ≤ x ≤ 6 karena potongan lebih dari 6 cm membuat sisi alas negatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari karton 12 cm × 12 cm, potongan sudut x harus memenuhi 0 ≤ x ≤ 6 sehingga V(x) = x(12 − 2x)² terdefinisi di seluruh selang itu. Latihan: tentukan selang tertutup untuk jari-jari tabung bervolume 1.000 cm³ yang tingginya tidak boleh melebihi 20 cm.</p>
  <h4>Batas Cakupan</h4>
  <p>Penetapan selang ini hanya memakai batas yang disebut atau tersirat pada soal; batas yang datang dari aturan luar seperti faktor keamanan dibahas pada Bab 13 Subbab E.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memperbaiki kesalahan pemodelan yang disebut pada Bab 20 Subbab B, dan menjadi syarat sahnya prosedur Subbab C. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.7 penetapan daerah layak pada soal terapan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih selang dari kebiasaan, misalnya selalu 0 ≤ x ≤ 10, tanpa menurunkannya dari bahan yang benar-benar tersedia.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Optimasi Fungsi Rasional</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan prosedur optimasi pada hasil bagi dua polinomial, dengan dua tambahan yang tidak muncul pada polinomial: domain berlubang di titik penyebut nol dan perilaku nilai fungsi yang membesar di dekat titik itu. Pembahasan berhenti pada penetapan ekstrem dan pemilihan jawaban yang sah; penggambaran asimtot beserta bentuk kurvanya menjadi milik Buku 06 Bab 6 sampai Bab 8.</p>

  <details>
  <summary><h3>A. Domain fungsi rasional dan titik yang harus dikeluarkan dari calon</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan domain sebuah fungsi rasional lebih dahulu, lalu memastikan bahwa tidak satu pun titik kritis yang dilaporkan jatuh di luar domain itu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penentuan penyebut nol dan pengeluaran titik itu dari domain</li>
    <li>Pembedaan titik penyebut nol dari titik kritis, walaupun keduanya sama-sama membuat f′ tidak ada</li>
    <li>Penyaringan calon jawaban memakai domain, bukan memakai selang yang diberikan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi rasional adalah fungsi berbentuk p(x)/q(x) dengan p dan q polinomial. Domainnya seluruh bilangan real kecuali titik dengan q(x) = 0; titik itu disebut titik kutub dan tidak pernah menjadi tempat nilai ekstrem.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama faktorkan penyebut dan kumpulkan akarnya sebagai titik terlarang, lalu tentukan domain sebagai garis bilangan tanpa titik itu, kemudian cari titik kritis hanya di dalam domain, misalnya f(x) = (x² + 1)/(x − 1) berdomain x ≠ 1 dan f′(x) = (x² − 2x − 1)/(x − 1)² sehingga titik kritisnya x = 1 ± √2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = (x² + 1)/(x − 1) mempunyai titik kritis x = 1 + √2 ≈ 2,414 dan x = 1 − √2 ≈ −0,414, keduanya di dalam domain. Latihan: tentukan domain dan titik kritis f(x) = x/(x² + 1), yang memberi f′(x) = (1 − x²)/(x² + 1)² sehingga titik kritisnya x = −1 dan x = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Penetapan domain di sini dipakai sebagai penyaring calon; penggambaran perilaku fungsi di dekat titik kutub menjadi milik Buku 06 Bab 8 tentang asimtot tegak.</p>
  <h4>Keterkaitan</h4>
  <p>Penyaringan domain melanjutkan pemeriksaan calon pada Bab 4 Subbab E, dan bahan penyederhanaan bentuk aljabar yang dipakai sudah dilatih pada Buku 01 Bab 7. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.2 domain hasil bagi dan aturan hasil bagi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyertakan titik penyebut nol sebagai calon jawaban karena f′ tidak ada di sana, padahal titik itu bukan anggota domain.</p>

  </details>

  <details>
  <summary><h3>B. Turunan hasil bagi dan penyederhanaan sebelum mencari titik kritis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan fungsi rasional dengan aturan hasil bagi, lalu menyederhanakan pembilangnya sampai titik kritisnya mudah dibaca.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penerapan aturan hasil bagi pada p(x)/q(x) beserta penulisan hasilnya sebagai satu pecahan</li>
    <li>Penyederhanaan pembilang hasil turunan sampai berbentuk polinomial terfaktor</li>
    <li>Pemanfaatan bahwa penyebut kuadrat tidak pernah mengubah tanda, sehingga tanda f′ hanya ditentukan pembilang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan hasil bagi menyatakan bahwa turunan p/q adalah (p′q − pq′)/q². Karena q² selalu positif pada domain, tanda f′ sama dengan tanda p′q − pq′.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tulis p, q, p′, dan q′ secara terpisah, lalu susun p′q − pq′ dan sederhanakan pembilangnya, kemudian tetapkan titik kritis dari pembilang itu saja, misalnya f(x) = (x² + 1)/(x − 1) memberi f′(x) = (x² − 2x − 1)/(x − 1)² sehingga titik kritisnya akar x² − 2x − 1 = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = x/(x² + 1) memberi f′(x) = (1 − x²)/(x² + 1)² sehingga tanda f′ hanya ditentukan 1 − x², yaitu positif pada −1 < x < 1. Latihan: turunkan f(x) = (x − 2)/x² dan tentukan titik kritisnya, yang memberi f′(x) = (4 − x)/x³ sehingga x = 4 titik kritis.</p>
  <h4>Batas Cakupan</h4>
  <p>Penyederhanaan di sini berhenti pada bentuk yang cukup untuk membaca tanda; pemfaktoran lanjut dan penanganan akar tak rasional diserahkan ke Buku 01 Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Hasil turunan ini dipakai Subbab C sampai E, dan aturan hasil bagi yang dipakai sudah dibangun pada Buku 04 Bab 5. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §2.3 aturan hasil bagi.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengembangkan pembilang secara berlebihan sampai kehilangan faktor bersama, sehingga titik kritis yang seharusnya tampak jelas menjadi tidak terbaca.</p>

  </details>

  <details>
  <summary><h3>C. Optimasi bentuk x + k/x dan penerapannya pada biaya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengoptimalkan keluarga fungsi x + k/x untuk k > 0, lalu memakainya menyelesaikan masalah biaya bahan dan biaya penyimpanan yang lazim berbentuk demikian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan titik kritis x = √k dari f′(x) = 1 − k/x²</li>
    <li>Sifat bahwa titik kritis itu minimum global pada x > 0, dibuktikan dengan uji turunan kedua</li>
    <li>Penerapan pada biaya bahan yang berbentuk a·x + b/x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keluarga fungsi x + k/x dengan k > 0 dan x > 0 mencapai minimum di x = √k dengan nilai 2√k. Bentuk ini muncul setiap kali satu suku biaya tumbuh sebanding x dan suku lain mengecil sebanding 1/x.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama turunkan f(x) = x + k/x sehingga f′(x) = 1 − k/x², lalu selesaikan f′(x) = 0 dan peroleh x = √k, kemudian periksa f″(x) = 2k/x³ > 0 untuk memastikan minimum, misalnya k = 4 memberi minimum di x = 2 dengan nilai 4.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: biaya total pemesanan dan penyimpanan sebuah toko ditulis B(x) = 3x + 300/x ratus ribu rupiah untuk x kali pemesanan per tahun, sehingga B′(x) = 3 − 300/x² dan x = 10 memberi biaya 30 + 30 = 60 ratus ribu rupiah, yaitu nilai terkecil. Latihan: cari x yang meminimumkan B(x) = 5x + 245/x untuk x > 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Bentuk yang digarap di sini hanya dua suku; bentuk biaya tiga suku atau bersuku pangkat lain diselesaikan dengan prosedur umum Subbab B, dan penafsiran ekonominya yang lebih lengkap menjadi milik Bab 9 buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menjadi jembatan ke penerapan ekonomi Bab 9 dan Bab 10, sementara keterampilan turunan yang dipakai sudah tuntas di Buku 04 Bab 5. Sumber: Chiang dan Wainwright, *Fundamental Methods of Mathematical Economics* 4e, McGraw-Hill (2005), Bab 9 optimasi fungsi satu peubah pada model biaya.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan syarat x > 0 lalu memakai titik kritis negatif −√k yang bukan anggota domain soal.</p>

  </details>

  <details>
  <summary><h3>D. Nilai ekstrem fungsi rasional pada selang terbatas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan prosedur selang tertutup pada fungsi rasional, dengan memeriksa lebih dahulu bahwa selangnya tidak memuat titik kutub.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan titik kutub terhadap selang sebelum prosedur dijalankan</li>
    <li>Penerapan prosedur tiga langkah Bab 4 pada fungsi rasional</li>
    <li>Pembacaan hasil ketika fungsi sangat curam di dekat ujung selang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi rasional kontinu pada selang tertutup selama selang itu tidak memuat titik kutub. Bila memuat, teorema nilai ekstrem tidak berlaku dan prosedur selang tertutup tidak sah dipakai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa apakah q(x) = 0 terjadi di dalam [a, b], lalu bila tidak ada lanjutkan prosedur biasa dengan calon a, b, dan titik kritis interior, kemudian bandingkan nilainya, misalnya f(x) = (x² + 1)/(x − 1) pada [2, 4] memberi calon 2, 1 + √2, 4 dengan nilai 5, ≈ 4,83, dan ≈ 5,67 sehingga minimum di x = 1 + √2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = (x² + 1)/(x − 1) pada [2, 4] mencapai minimum ≈ 4,828 di x = 1 + √2 ≈ 2,414 dan maksimum ≈ 5,667 di x = 4. Latihan: cari nilai maksimum dan minimum f(x) = x/(x² + 1) pada [0, 2], yang memberi calon 0, 1, 2 dengan nilai 0, 0,5, dan 0,4.</p>
  <h4>Batas Cakupan</h4>
  <p>Prosedur ini hanya berlaku bila selang bersih dari titik kutub; bila titik kutub masuk selang, pembacaannya sebagai perilaku menuju tak hingga menjadi milik Buku 06 Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menerapkan prosedur Bab 4 pada keluarga fungsi Bab 5, dan pemeriksaan kekontinuan yang dipakai sudah dibangun pada Buku 03 Bab 9. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.1 penerapan metode selang tertutup pada fungsi rasional.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan prosedur selang tertutup pada selang yang memuat titik kutub lalu melaporkan nilainya sebagai maksimum, padahal nilainya tidak terhingga.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: titik kritis yang berimpit dengan batas domain</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani fungsi rasional yang titik kritisnya berimpit dengan batas domain, sehingga pemeriksaan harus memakai limit, bukan nilai fungsi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh f(x) = x + 1/x pada x > 0 yang batas domainnya 0 dan titik kritisnya di dalam</li>
    <li>Perbandingan dengan g(x) = x + 1/x pada x ≥ 1 yang titik kritisnya di luar selang</li>
    <li>Kesimpulan bahwa batas domain terbuka harus diperiksa dengan limit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik kritis berimpit dengan batas domain adalah titik kritis yang terletak tepat di ujung domain, tempat fungsi mungkin tidak terdefinisi. Pada keadaan itu nilai pembanding diambil dari limit satu sisi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan batas domain dan titik kritis, lalu bandingkan letaknya, kemudian bila berimpit hitung limit satu sisi dan gunakan hasilnya sebagai pembanding, misalnya f(x) = x + 1/x pada x > 0 memberi limit ∞ di x → 0⁺ sehingga nilai minimum datang dari titik kritis x = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = x + 1/x pada x > 0 memberi minimum 2 di x = 1 karena limit di batas kiri menuju tak hingga; sebaliknya pada selang 1 ≤ x ≤ 4 fungsi itu naik sehingga minimumnya di x = 1 bernilai 2 dan maksimumnya di x = 4 bernilai 4,25. Latihan: tentukan nilai minimum f(x) = x² + 4/x pada x > 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan limit di batas domain di sini hanya dipakai sebagai pembanding; penggambaran perilaku itu sebagai asimtot tegak menjadi milik Buku 06 Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 5 dan menyiapkan pola yang sama untuk fungsi trigonometri pada Bab 6, yaitu batas domain yang harus diperiksa dengan limit. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.6 perilaku di batas domain fungsi rasional.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil nilai fungsi di batas domain terbuka seolah-olah titik itu termasuk, padahal fungsinya tidak terdefinisi di sana.</p>

  </details>

  <details>
  <summary><h3>F. Membaca perilaku fungsi rasional di dekat titik kutub</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperkirakan arah nilai fungsi rasional ketika x mendekati titik kutub dari kiri dan dari kanan, lalu memakainya untuk menolak calon jawaban yang salah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembacaan tanda pembilang dan penyebut di dekat titik kutub</li>
    <li>Pembedaan nilai menuju positif tak hingga dan negatif tak hingga</li>
    <li>Penggunaan hasil pembacaan untuk menolak titik kutub sebagai jawaban</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perilaku dekat titik kutub adalah kecenderungan nilai fungsi ketika x mendekati titik dengan penyebut nol. Nilainya tidak berhingga, dan tandanya ditentukan oleh tanda pembilang serta tanda penyebut di sisi itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama faktorkan penyebut untuk menemukan titik kutub, lalu periksa tanda pembilang dan penyebut di kiri dan kanan titik itu, kemudian simpulkan arah nilainya, misalnya f(x) = 1/(x − 2) menuju negatif tak hingga dari kiri dan positif tak hingga dari kanan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = (x² + 1)/(x − 1) menuju negatif tak hingga ketika x mendekati 1 dari kiri dan positif tak hingga dari kanan, sehingga x = 1 tidak mungkin menjadi titik minimum. Latihan: tentukan arah nilai f(x) = 1/(x² − 4) di dekat x = 2 dari kedua sisi.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembacaan di sini hanya dipakai sebagai penyaring calon; penggambaran asimtot tegak beserta perilaku ujung kurva secara lengkap menjadi milik Buku 06 Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menyiapkan Subbab A dan menutup celah yang ditinggalkan prosedur selang tertutup ketika titik kutub masuk selang. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.6 perilaku fungsi rasional di dekat asimtot tegak.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap nilai fungsi di dekat titik kutub sebagai bilangan sangat besar yang dapat dibandingkan, padahal nilainya tidak berhingga dan tidak dapat dipakai sebagai jawaban.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Optimasi Fungsi Trigonometri</h2></summary>

<p><strong>Catatan:</strong> Bab ini memakai periodisitas dan simetri untuk mempersempit pencarian ekstrem trigonometri ke satu periode, lalu memeriksa titik ujung periode itu sebagai pembanding. Bentuk grafik berosilasi, amplitudo, dan fase tidak digambar ulang di sini karena sudah dibangun pada Buku 02 Bab 14; yang digarap hanya penetapan nilai terbaik beserta titiknya.</p>

  <details>
  <summary><h3>A. Pembatasan pencarian pada satu periode</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mempersempit pencarian ekstrem fungsi trigonometri ke satu periode dasar, lalu menyatakan bahwa pola yang sama berulang pada periode berikutnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penentuan periode dasar fungsi sinus dan kosinus beserta kelipatan sudut di dalamnya</li>
    <li>Penyusunan titik kritis x = π/2 + kπ untuk fungsi sinus sebagai daftar tak berhingga</li>
    <li>Pembatasan daftar ke satu periode, misalnya 0 ≤ x < 2π, tanpa kehilangan nilai terbesar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Periode dasar fungsi sin x adalah 2π karena sin(x + 2π) = sin x. Bila f periodik dengan periode T, nilai ekstremnya berulang setiap T sehingga cukup dicari pada satu periode.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan periode dasar fungsi, lalu selesaikan f′(x) = 0 dan tulis jawabannya dengan penanda k bilangan bulat, kemudian pilih nilai k yang menempatkan titik kritis di dalam satu periode, misalnya f(x) = sin x memberi f′(x) = cos x = 0 pada x = π/2 + kπ sehingga dalam [0, 2π) diperoleh x = π/2 dan x = 3π/2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = sin x pada [0, 2π] mencapai maksimum 1 di x = π/2 dan minimum −1 di x = 3π/2, serta bernilai 0 di kedua ujung. Latihan: tentukan titik kritis f(x) = cos x pada [0, 2π] beserta nilai maksimum dan minimumnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembatasan pada satu periode hanya berlaku untuk fungsi periodik murni; fungsi trigonometri yang ditambah suku lain seperti x + sin x tidak periodik dan diselesaikan dengan prosedur umum Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Pembatasan ini memakai bahan periode yang sudah dibangun pada Buku 02 Bab 14, dan turunan fungsi trigonometri yang dipakai sudah tuntas di Buku 04 Bab 6. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.1 optimasi fungsi trigonometri pada selang tertutup.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan hanya satu titik kritis lalu mengabaikan titik kritis lain dalam periode yang sama, sehingga minimum di 3π/2 terlewat.</p>

  </details>

  <details>
  <summary><h3>B. Simetri dan titik kritis trigonometri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai simetri fungsi trigonometri untuk menurunkan jumlah titik kritis yang perlu diperiksa dan memeriksa hasilnya dengan nilai di titik simetrinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Simetri ganjil sin(−x) = −sin x dan simetri genap cos(−x) = cos x</li>
    <li>Pemanfaatan simetri untuk memeriksa nilai pada sudut negatif</li>
    <li>Pemeriksaan silang nilai pada sudut-sudut istimewa 0, π/6, π/4, π/3, π/2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Simetri ganjil berarti grafik fungsi setangkup terhadap titik asal, simetri genap berarti setangkup terhadap sumbu tegak. Nilai fungsi trigonometri pada sudut istimewa dipakai sebagai pemeriksa hasil optimasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kenali jenis simetri fungsi, lalu pakai simetri untuk menyimpulkan nilai di sudut negatif dari nilai di sudut positif, kemudian periksa hasil dengan nilai pada sudut istimewa, misalnya f(x) = sin x + cos x pada [0, π/2] memberi titik kritis x = π/4 dengan nilai √2 ≈ 1,414.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = sin x + cos x mencapai maksimum √2 di x = π/4 dan nilai di ujung f(0) = f(π/2) = 1, sehingga maksimum itu sah. Latihan: tentukan nilai maksimum f(x) = 2 sin x + cos x pada [0, π/2] dan periksa hasilnya dengan nilai di ujungnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Simetri di sini dipakai untuk mempersingkat pemeriksaan, bukan untuk menggambar grafik; penggambaran bentuk gelombang beserta amplitudo dan fasenya tetap menjadi milik Buku 02 Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan pembatasan periode Subbab A dan memakai nilai sudut istimewa yang dihitung pada Buku 01 Bab 15. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §2.4 turunan fungsi trigonometri lain dan penggunaannya pada optimasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap nilai maksimum selalu 1 karena ingat amplitudo fungsi sinus, padahal penjumlahan dua fungsi trigonometri dapat melampaui 1.</p>

  </details>

  <details>
  <summary><h3>C. Nilai ekstrem fungsi berbentuk a sin x + b cos x</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan nilai terbesar dan terkecil fungsi a sin x + b cos x beserta titiknya, dengan dua cara: lewat turunan dan lewat amplitudo gabungan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik kritis dari penurunan a sin x + b cos x dan penyelesaian tan x = a/b</li>
    <li>Rumus amplitudo gabungan √(a² + b²) sebagai nilai ekstrem</li>
    <li>Pemeriksaan kesesuaian kedua cara sebagai verifikasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi a sin x + b cos x mempunyai nilai terbesar √(a² + b²) dan terkecil −√(a² + b²). Amplitudo gabungan itu disebut juga amplitudo resultan, dan titik ekstremnya memenuhi tan x = a/b.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama turunkan f(x) = a sin x + b cos x sehingga f′(x) = a cos x − b sin x, lalu selesaikan f′(x) = 0 menjadi tan x = a/b, kemudian hitung nilai fungsi di titik itu dan bandingkan dengan √(a² + b²), misalnya 2 sin x + cos x memberi amplitudo √5 ≈ 2,236.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = 2 sin x + cos x mempunyai nilai maksimum √5 ≈ 2,236 dan minimum −√5, dengan titik maksimum memenuhi tan x = 2. Latihan: tentukan nilai maksimum f(x) = 3 sin x + 4 cos x beserta titiknya.</p>
  <h4>Batas Cakupan</h4>
  <p>Bentuk yang digarap dibatasi pada dua suku dengan sudut sama; penjumlahan tiga suku atau sudut berbeda diselesaikan dengan prosedur umum pada Subbab A, dan penulisan bentuk sebagai satu sinus tergeser menjadi bahan Buku 02 Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memberi jalan pintas yang diperiksa silang dengan turunan, sehingga memperkuat kebiasaan verifikasi yang dipakai lagi pada Bab 20. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.3 nilai ekstrem fungsi trigonometri gabungan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan amplitudo kedua suku menjadi a + b, padahal amplitudo gabungan adalah √(a² + b²) yang selalu lebih kecil dari penjumlahan itu.</p>

  </details>

  <details>
  <summary><h3>D. Optimasi pada selang yang lebih lebar daripada satu periode</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan nilai ekstrem fungsi trigonometri pada selang yang memuat beberapa periode dengan mendaftar seluruh titik kritis di dalamnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pendaftaran titik kritis x = π/2 + kπ untuk setiap k yang menempatkannya di dalam selang</li>
    <li>Penghitungan nilai fungsi di seluruh titik itu beserta titik ujung</li>
    <li>Kesimpulan bahwa nilai terbesar berulang setiap periode sehingga dapat diperiksa pada satu periode saja</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selang lebih lebar daripada satu periode adalah selang dengan panjang melebihi T. Pada selang semacam itu jumlah titik kritis bertambah, tetapi himpunan nilai fungsinya sama dengan himpunan nilai pada satu periode.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan periode T, lalu bagi selang menjadi kelipatan T dan daftar titik kritis pada tiap penggal, kemudian hitung nilainya dan pilih yang terbesar, misalnya f(x) = sin x pada [0, 4π] memberi maksimum 1 di x = π/2 dan x = 5π/2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = sin x pada [0, 4π] mencapai maksimum 1 di dua titik, yaitu π/2 dan 5π/2, dan minimum −1 di 3π/2 serta 7π/2. Latihan: sebutkan seluruh titik maksimum f(x) = cos x pada [0, 6π].</p>
  <h4>Batas Cakupan</h4>
  <p>Penanganan di sini berhenti pada daftar titik yang berhingga; selang tak berhingga tidak dibahas karena nilai ekstrem fungsi periodik berulang tanpa henti dan pertanyaannya berubah menjadi pertanyaan tentang himpunan nilai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memperluas Subbab A ke selang yang lebih panjang dan menyiapkan kesadaran bahwa jawaban optimasi dapat berupa lebih dari satu titik. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.1 contoh optimasi pada selang beberapa periode.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan satu titik saja sebagai jawaban padahal nilai terbesar tercapai di beberapa titik sekaligus.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: titik kritis yang berimpit dengan titik ujung periode</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa nilai fungsi pada titik ujung periode dan menjelaskan mengapa titik ujung itu tidak boleh dilewati walaupun turunannya tidak nol di sana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh f(x) = cos x pada [0, π/2] yang nilai terbesarnya justru di titik ujung 0</li>
    <li>Perbandingan dengan selang [0, π] yang titik ujungnya bernilai paling kecil</li>
    <li>Kesimpulan bahwa periodisitas tidak membebaskan pemeriksaan titik ujung</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik ujung periode adalah batas selang yang diberikan soal, bukan selalu titik awal periode dasar. Nilai fungsi di titik ujung dapat menjadi jawaban walaupun f′ tidak nol di sana.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama daftar titik kritis di dalam selang, lalu tambahkan kedua titik ujung, kemudian hitung seluruh nilai dan pilih yang terbesar, misalnya f(x) = cos x pada [0, π/2] memberi nilai 1 di x = 0, 0,707 di x = π/4, dan 0 di x = π/2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = cos x pada [0, π/2] mencapai maksimum 1 di titik ujung x = 0, sedangkan pada [0, π] nilai terbesarnya juga 1 di x = 0 tetapi nilai terkecilnya −1 di x = π. Latihan: tentukan nilai maksimum f(x) = sin x pada [π/6, 5π/6] dan sebutkan titiknya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan titik ujung di sini menutup Bab 6; analisis lengkap perilaku fungsi periodik beserta titik beloknya menjadi milik Buku 06 Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 6 dengan mengulang pesan Bab 4: titik ujung selalu calon, dan meminjamkan analisis bentuk gelombangnya kepada Buku 06 Bab 10. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §3.1 pemeriksaan titik ujung selang tertutup.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap titik ujung periode selalu bernilai nol sehingga tidak perlu dihitung, padahal pada [0, π/2] titik ujung 0 justru memberi nilai terbesar.</p>

  </details>

  <details>
  <summary><h3>F. Penyusunan fungsi sasaran trigonometri dari keadaan geometris</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun fungsi sasaran yang memuat sinus atau kosinus dari sebuah keadaan geometris, lalu menetapkan selang sudutnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyusunan panjang atau luas sebagai fungsi satu sudut</li>
    <li>Penetapan selang sudut yang masuk akal, misalnya 0 < θ < π/2</li>
    <li>Contoh segitiga dengan satu sisi tetap dan sudut yang boleh berubah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi sasaran trigonometri adalah fungsi yang memuat sinus atau kosinus dari sudut yang menjadi peubah keputusan. Selang sudutnya ditetapkan dari keadaan geometris, bukan dari kebiasaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih sudut sebagai peubah keputusan, lalu ungkapkan panjang sisi lain dengan sinus atau kosinus sudut itu, kemudian tetapkan selang sudutnya, misalnya segitiga siku-siku dengan sisi miring 10 cm memberi luas L(θ) = 50 sin θ cos θ untuk 0 < θ < π/2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: segitiga siku-siku bersisi miring tetap 10 cm mempunyai luas L(θ) = 50 sin θ cos θ, yang mencapai 25 cm² pada θ = 45°. Latihan: susun luas sebuah juring bersudut θ pada lingkaran berjari-jari 6 cm, yaitu 18θ, lalu jelaskan mengapa soal semacam itu tidak memerlukan turunan.</p>
  <h4>Batas Cakupan</h4>
  <p>Penyusunan berhenti pada fungsi dan selangnya; penyelesaiannya memakai Subbab A sampai D, dan penulisan bentuk gabungan sebagai satu sinus tergeser menjadi bahan Buku 02 Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menyiapkan Subbab B dan memakai perbandingan trigonometri dari Buku 01 Bab 15. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.3 penyusunan fungsi sasaran trigonometri.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai sudut dalam derajat pada rumus turunan trigonometri, sehingga hasil turunannya salah sebesar faktor π/180.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Aplikasi Optimasi dalam Geometri: Luas dan Volume</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan mesin Bab 4 sampai Bab 6 pada masalah geometri yang paling sering muncul di buku ajar: memaksimalkan luas pada keliling tetap dan meminimalkan bahan pada volume tetap. Penekanannya penerjemahan keadaan geometris menjadi fungsi satu peubah beserta selang yang benar, bukan penurunan rumus geometri dasarnya.</p>

  <details>
  <summary><h3>A. Memaksimalkan luas persegi panjang dengan keliling tetap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa persegi panjang berkeliling tetap mencapai luas terbesar ketika berbentuk persegi, dan menghitung luas terbesar itu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyusunan L(x) = x(P/2 − x) dari keliling P yang diberikan</li>
    <li>Penetapan selang 0 < x < P/2 dan alasan bentuk selang itu terbuka</li>
    <li>Penetapan x = P/4 sebagai pemberi luas terbesar beserta nilai P²/16</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keliling persegi panjang dengan panjang p dan lebar l adalah 2p + 2l = P, sehingga l = P/2 − p. Luasnya L(p) = p(P/2 − p) dengan 0 < p < P/2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tulis kendala keliling dan nyatakan lebar sebagai fungsi panjang, lalu susun fungsi luas satu peubah, kemudian turunkan dan selesaikan L′(p) = 0, misalnya P = 40 memberi L(p) = p(20 − p) sehingga L′(p) = 20 − 2p dan p = 10.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: keliling 40 cm memberi luas terbesar L(10) = 10 × 10 = 100 cm² ketika panjang sama dengan lebar, yaitu persegi. Latihan: tentukan ukuran persegi panjang berkeliling 60 m yang luasnya terbesar beserta luasnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Bentuk yang dibuktikan hanya persegi panjang; segi banyak lain dengan keliling tetap tidak dibahas karena memerlukan peubah lebih dari satu, dan bukti bahwa persegi mengalahkan semua segi banyak diserahkan ke pembahasan isoperimetrik di luar rumpun ini.</p>
  <h4>Keterkaitan</h4>
  <p>Hasil ini menerapkan prosedur Bab 4 pada fungsi kuadrat sederhana dan menjadi pola untuk Subbab B sampai E, sementara rumus keliling dan luas dipakai dari Buku 01 Bab 9. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.7 contoh luas persegi panjang berkeliling tetap.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan panjang dan lebar sebagai dua peubah bebas lalu mencari turunan parsial, padahal soal ini dapat diselesaikan dengan satu peubah setelah kendala dipakai.</p>

  </details>

  <details>
  <summary><h3>B. Kotak tanpa tutup bervolume terbesar dari selembar karton</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan ukuran potongan sudut yang membuat kotak tanpa tutup bervolume terbesar, beserta alasan mengapa jawabannya masuk akal secara geometris.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyusunan V(x) = x(s − 2x)² dari karton bersisi s</li>
    <li>Penetapan selang 0 < x < s/2 sebagai batas potongan yang masih mungkin</li>
    <li>Penyelesaian V′(x) = (s − 2x)(s − 6x) = 0 dan pemilihan x = s/6</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kotak tanpa tutup dari karton bersisi s dengan potongan sudut x cm mempunyai volume V(x) = x(s − 2x)² dengan 0 < x < s/2. Volume terbesar dicapai pada x = s/6 dan besarnya 2s³/27.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan dimensi alas s − 2x dan tinggi x, lalu susun fungsi volume, kemudian turunkan dengan aturan hasil kali sehingga V′(x) = (s − 2x)(s − 6x), lalu pilih akar yang masuk selang, misalnya s = 12 cm memberi x = 2 cm.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: karton 12 cm × 12 cm menghasilkan kotak terbesar bila sudutnya dipotong 2 cm, dengan volume V(2) = 2 × 8² = 128 cm³. Latihan: tentukan ukuran potongan yang memaksimumkan volume kotak dari karton 18 cm × 18 cm beserta volumenya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berhenti pada karton persegi dengan potongan sudut persegi; karton persegi panjang dan potongan berbentuk lain diselesaikan dengan pola penyusunan yang sama pada Subbab D.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai aturan hasil kali Buku 04 Bab 3 dan prosedur Bab 4, dan menjadi contoh baku yang dipakai lagi pada Bab 13 tentang desain kemasan. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.7 contoh kotak dari karton.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih akar x = s/2 yang membuat alas berukuran nol, sehingga volumenya nol dan bukan maksimum.</p>

  </details>

  <details>
  <summary><h3>C. Tabung bervolume tetap dengan bahan paling sedikit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan jari-jari dan tinggi tabung tertutup bervolume tetap yang meminimumkan luas permukaannya, dan menyatakan hubungan tinggi terhadap jari-jari pada keadaan optimum.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyusunan A(r) = 2πr² + 2V/r dari volume V yang tetap</li>
    <li>Penurunan A′(r) = 4πr − 2V/r² dan penyelesaian r³ = V/(2π)</li>
    <li>Hubungan h = 2r pada keadaan optimum dan pemeriksaan dengan uji turunan kedua</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabung tertutup berjari-jari r dan tinggi h bervolume V = πr²h, sehingga h = V/(πr²). Luas permukaannya A(r) = 2πr² + 2V/r. Keadaan optimum terjadi ketika h = 2r.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama nyatakan tinggi dari volume, lalu susun luas permukaan sebagai fungsi r, kemudian turunkan dan selesaikan A′(r) = 0, lalu periksa A″(r) > 0, misalnya V = 1.000 cm³ memberi r³ = 1000/(2π) sehingga r ≈ 5,42 cm dan h ≈ 10,84 cm.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tabung bervolume 1.000 cm³ paling hemat bahan ketika r ≈ 5,42 cm dan h ≈ 10,84 cm, yaitu tinggi dua kali jari-jari. Latihan: tentukan perbandingan tinggi terhadap jari-jari tabung tanpa tutup bervolume tetap yang meminimumkan bahannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Yang digarap hanya tabung tegak berpenampang lingkaran; bentuk lain seperti kerucut dan kotak bersisi banyak diserahkan ke Bab 13, dan penurunan rumus luas permukaan tabung dipakai dari Buku 01 Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melengkapi pasangan masalah geometri klasik bersama Subbab B, dan menjadi rujukan pada Bab 12 ketika efisiensi alat pemanas dibahas. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.7 contoh tabung bervolume tetap.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan A(r) tanpa menyatakan h sebagai fungsi r lebih dahulu, sehingga turunannya masih memuat dua peubah.</p>

  </details>

  <details>
  <summary><h3>D. Memilih bentuk wadah: kotak terbuka, kotak tertutup, dan silinder</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan bahan yang dibutuhkan beberapa bentuk wadah bervolume sama dan menyimpulkan bentuk mana yang paling hemat beserta alasan matematisnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyusunan fungsi bahan untuk kotak tertutup bervolume V, yaitu A(s) = 2s² + 4V/s</li>
    <li>Penyusunan fungsi bahan untuk silinder tertutup, yaitu A(r) = 2πr² + 2V/r</li>
    <li>Perbandingan angka bahan pada volume yang sama, misalnya V = 1.000 cm³</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan bentuk wadah adalah perbandingan nilai minimum fungsi bahan masing-masing bentuk pada volume yang sama. Bentuk yang memberi nilai terkecil disebut paling hemat bahan untuk volume itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun fungsi bahan tiap bentuk, lalu cari nilai minimum masing-masing, kemudian bandingkan angkanya dan sebutkan bentuk pemenangnya, misalnya kotak tertutup bervolume 1.000 cm³ optimum pada sisi 10 cm dengan bahan 600 cm².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada volume 1.000 cm³, kotak tertutup beraturan memerlukan 600 cm² bahan, sedangkan silinder tertutup optimum memerlukan sekitar 554 cm², sehingga silinder lebih hemat. Latihan: ulangi perbandingan untuk volume 500 cm³ dan sebutkan bentuk paling hemat.</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan dibatasi pada tiga bentuk beraturan dengan tebal bahan yang dianggap seragam; biaya sambungan, ketebalan, dan bentuk tak beraturan menjadi isi Bab 13, sedangkan pembuktian bahwa bola paling hemat diserahkan ke cabang Geometri.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memerlukan dua penyelesaian Subbab B dan C sekaligus, dan menjadi contoh awal penalaran perbandingan yang dipakai lagi pada Bab 19. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §3.4 masalah terapan perbandingan wadah.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan nilai fungsi pada titik kritis tanpa memastikan kedua bentuk memang berada pada optimumnya masing-masing, sehingga perbandingannya tidak setara.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: volume tetap yang tidak dapat dipenuhi bentuk yang diminta</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali keadaan ketika kendala geometris membuat daerah layak kosong atau jawaban optimum jatuh di batas, lalu menyatakan kesimpulannya dengan benar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh tabung bervolume 1.000 cm³ yang tingginya dibatasi maksimum 10 cm</li>
    <li>Perhitungan jari-jari minimum yang masih memenuhi batas tinggi itu</li>
    <li>Kesimpulan bahwa jawaban berpindah dari titik kritis ke batas kendala</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daerah layak kosong adalah keadaan ketika tidak ada ukuran yang memenuhi semua kendala sekaligus. Jawaban di batas kendala terjadi ketika titik kritis optimum jatuh di luar daerah layak sehingga nilai terbaik diambil di batas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tulis seluruh kendala sebagai pertidaksamaan, lalu periksa apakah titik kritis optimum memenuhinya, kemudian bila tidak, nilai terbaik dicari di batas kendala itu, misalnya h ≤ 10 cm pada V = 1.000 cm³ memaksa r ≥ √(1000/(10π)) ≈ 5,64 cm.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tabung bervolume 1.000 cm³ dengan tinggi paling banyak 10 cm tidak dapat memakai r ≈ 5,42 cm karena tingginya menjadi 10,84 cm, sehingga jawaban optimum berpindah ke r ≈ 5,64 cm dengan h = 10 cm. Latihan: tentukan ukuran tabung bervolume 500 cm³ bertinggi paling banyak 8 cm yang paling hemat bahan.</p>
  <h4>Batas Cakupan</h4>
  <p>Penanganan di sini memakai pemeriksaan langsung pada batas; penanganan kendala secara sistematis dengan fungsi bantu baru menjadi isi Bab 14 dan Bab 15 buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 7 dan memberi alasan mengapa Bab 14 dan Bab 15 diperlukan, yaitu kendala yang tidak lagi dapat dihapus dengan substitusi sederhana. Sumber: Chiang dan Wainwright, *Fundamental Methods of Mathematical Economics* 4e, McGraw-Hill (2005), Bab 9 optimasi dengan kendala ketaksamaan pada batas daerah layak.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan batas kendala karena titik kritis sudah ditemukan, sehingga jawaban yang dilaporkan tidak dapat dibuat secara nyata.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan luas dan keliling sebagai dua sasaran yang berlawanan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa memaksimumkan luas dan meminimumkan keliling pada bangun yang sama menuntut perumusan berbeda, lalu menyusun kedua rumusan itu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan masalah keliling tetap dengan luas sebagai sasaran</li>
    <li>Perumusan masalah luas tetap dengan keliling sebagai sasaran</li>
    <li>Kesimpulan bahwa kedua masalah memberi bentuk optimum yang sama tetapi jalur hitungnya berbeda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua sasaran berlawanan adalah dua masalah yang satu memaksimumkan besaran dan yang lain meminimumkan besaran pasangannya pada kendala yang sama. Pada persegi panjang, keduanya memberi jawaban berbentuk persegi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tulis kendala yang tetap, lalu pilih sasaran yang diminta soal, kemudian susun fungsi satu peubah untuk sasaran itu, misalnya keliling 40 cm memberi L = x(20 − x) yang dimaksimumkan, sedangkan luas 100 cm² memberi K = 2x + 200/x yang diminimumkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: keliling 40 cm memberi luas terbesar 100 cm² pada persegi 10 × 10, dan luas 100 cm² memberi keliling terkecil 40 cm pada persegi yang sama. Latihan: tentukan ukuran persegi panjang berkeliling 60 cm yang luasnya terbesar, lalu tentukan ukuran berlawanannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan ini berbatas pada persegi panjang; pernyataan umum bahwa persegi paling hemat keliling di antara semua persegi panjang dibuktikan lewat pola yang sama, sedangkan perbandingan dengan bangun lain berada di luar rumpun ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memperjelas langkah pertama Bab 1 Subbab A, yaitu menetapkan sasaran sebelum menyusun fungsi. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.7 dua rumusan masalah persegi panjang.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar sasaran dan kendala, sehingga yang dimaksimumkan justru besaran yang seharusnya tetap.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Aplikasi Optimasi dalam Geometri: Jarak dan Lintasan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyelesaikan masalah jarak terpendek dan lintasan tercepat, termasuk pantulan yang dijelaskan prinsip Fermat. Verifikasi hasil dikerjakan secara geometris, yaitu membandingkan jawaban turunan dengan keadaan setangkup yang dapat dilihat langsung pada gambar, bukan hanya dengan uji turunan kedua.</p>

  <details>
  <summary><h3>A. Jarak titik ke kurva dengan fungsi jarak kuadrat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan titik pada sebuah kurva yang terdekat ke titik tertentu dengan meminimumkan kuadrat jarak, lalu menyatakan alasan mengapa kuadrat jarak boleh dipakai sebagai pengganti jarak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus jarak dua titik dan penyusunan kuadrat jarak D(x) = (x − a)² + (f(x) − b)²</li>
    <li>Alasan meminimumkan kuadrat jarak setara dengan meminimumkan jarak karena akar kuadrat naik monoton</li>
    <li>Contoh titik (0, 2) terhadap parabola y = x² dan penurunan titik terdekatnya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jarak titik (a, b) ke titik (x, f(x)) pada kurva adalah √((x − a)² + (f(x) − b)²). Kuadrat jarak D(x) = (x − a)² + (f(x) − b)² mencapai minimum di titik yang sama dengan jarak itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun kuadrat jarak sebagai fungsi satu peubah x, lalu turunkan dan selesaikan D′(x) = 0, kemudian hitung jarak sebenarnya dengan akar kuadrat, misalnya titik (0, 2) ke y = x² memberi D(x) = x² + (x² − 2)² dan D′(x) = 2x(2x² − 3) sehingga x² = 3/2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: titik terdekat pada parabola y = x² ke titik (0, 2) adalah x = ±√1,5 ≈ ±1,2247 dengan y = 1,5, sehingga jaraknya √(1,5 + 0,25) ≈ 1,3229. Latihan: tentukan titik pada garis y = 2x yang terdekat ke titik (1, 0) beserta jaraknya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berhenti pada kurva yang dapat ditulis sebagai fungsi y = f(x); kurva implisit seperti lingkaran ditangani dengan turunan implisit pada Buku 07 Bab 1, dan jarak dalam ruang tiga dimensi tidak dibahas di rumpun ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai rumus jarak dari Buku 01 Bab 8 dan menjadi contoh pertama penggunaan kuadrat jarak yang muncul lagi pada Bab 17 ketika galat minimum dicari. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.7 contoh jarak titik ke kurva.</p>
  <h4>Kesalahan umum</h4>
  <p>Meminimumkan jarak tanpa mengkuadratkannya lalu menurunkan bentuk berakar, sehingga turunannya menjadi jauh lebih rumit daripada perlu.</p>

  </details>

  <details>
  <summary><h3>B. Lintasan terpendek melalui dua titik dengan kendala garis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan titik pada sebuah garis yang meminimumkan jumlah jarak ke dua titik tetap, dan memeriksa hasilnya dengan gambar setangkup.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyusunan S(x) sebagai jumlah dua jarak dari titik pada garis ke dua titik tetap</li>
    <li>Penyelesaian S′(x) = 0 beserta kesulitan aljabarnya</li>
    <li>Verifikasi geometris memakai pencerminan salah satu titik terhadap garis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah jarak terpendek dari dua titik tetap ke sebuah garis dicapai di titik potong garis itu dengan garis yang menghubungkan satu titik dengan cerminan titik lainnya. Sifat ini disebut sifat pantulan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun jumlah jarak sebagai fungsi posisi titik pada garis, lalu cari titik kritisnya, kemudian periksa hasilnya dengan mencerminkan salah satu titik dan menarik garis lurus, misalnya titik (1, 3) dan (5, 3) ke sumbu x memberi titik terbaik x = 3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: titik A(1, 3) dan B(5, 3) dihubungkan melalui sebuah titik pada sumbu x; jumlah jarak terkecil terjadi di x = 3 dan besarnya 2√13 ≈ 7,211. Latihan: tentukan titik pada sumbu x yang meminimumkan jumlah jarak ke A(2, 4) dan B(8, 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berhenti pada satu garis kendala; lintasan melalui dua garis atau melalui bidang lengkung tidak dibahas karena memerlukan kalkulus variasi yang berada di luar rumpun ini.</p>
  <h4>Keterkaitan</h4>
  <p>Sifat pantulan yang dibuktikan di sini menjadi dasar Subbab C tentang prinsip Fermat, dan bahan pencerminan titik dipakai dari Buku 01 Bab 8. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.7 masalah lintasan terpendek.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyelesaikan S′(x) = 0 dengan mengkuadratkan dua kali lalu memunculkan akar asing, sehingga jawaban yang diperoleh tidak memenuhi persamaan asal.</p>

  </details>

  <details>
  <summary><h3>C. Prinsip Fermat dan hukum pantulan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan hukum pantulan, yaitu sudut datang sama dengan sudut pantul, dari prinsip Fermat yang menyatakan cahaya menempuh waktu terpendek.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pernyataan prinsip Fermat: lintasan cahaya meminimumkan waktu tempuh</li>
    <li>Penyusunan waktu tempuh sebagai jumlah dua jarak dibagi kecepatan yang sama</li>
    <li>Penurunan hubungan sinar datang dan sinar pantul beserta kesimpulan sudutnya sama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip Fermat menyatakan bahwa di antara semua lintasan yang mungkin, cahaya memilih lintasan dengan waktu tempuh paling singkat. Bila kecepatan di kedua ruas sama, lintasan tercepat sama dengan lintasan terpendek.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama nyatakan waktu tempuh sebagai jumlah dua panjang lintasan dibagi kecepatan, lalu turunkan terhadap posisi titik pantul, kemudian selesaikan persamaannya dan baca hasilnya sebagai perbandingan sudut, misalnya titik pantul pada cermin datar memenuhi sin θ₁ = sin θ₂ sehingga θ₁ = θ₂.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sumber cahaya di (1, 2) dan penerima di (5, 2) dengan cermin pada sumbu x memberi titik pantul x = 3 dan kedua sudut sama besar, yaitu sekitar 63,4°. Latihan: tentukan titik pantul bila sumber di (0, 3) dan penerima di (4, 1) terhadap sumbu x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya mencakup pantulan pada cermin datar dengan satu medium; pembiasan yang melibatkan dua kecepatan berbeda, yaitu hukum Snellius, diserahkan ke cabang Fisika, sedangkan pembuktian variasionalnya berada di luar rumpun ini.</p>
  <h4>Keterkaitan</h4>
  <p>Prinsip ini menghubungkan Bab 8 dengan Bab 11 tentang waktu tempuh, dan bahan trigonometri yang dipakai sudah dibangun pada Buku 01 Bab 15. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.7 prinsip Fermat dan hukum pantulan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan sudut datang sama dengan sudut pantul hanya dari gambar tanpa menurunkan persamaan waktunya, sehingga prinsip Fermat tidak benar-benar dipakai.</p>

  </details>

  <details>
  <summary><h3>D. Jarak terpendek pada bangun ruang sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan jarak terpendek antara dua titik pada permukaan bangun ruang dengan membuka permukaan itu menjadi bidang datar, lalu memakai jarak garis lurus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembukaan (net) permukaan kubus dan silinder menjadi bidang datar</li>
    <li>Penyusunan jarak garis lurus pada bidang hasil pembukaan sebagai fungsi posisi</li>
    <li>Contoh titik pada dua sisi kubus dan titik pada selimut silinder</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jarak terpendek pada permukaan adalah panjang garis lurus pada bidang hasil pembukaan permukaan itu. Sifat ini berlaku karena pembukaan tidak mengubah panjang setiap ruas yang terletak di permukaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih pembukaan yang memuat kedua titik, lalu gambarkan kedua titik itu pada bidang hasil pembukaan, kemudian hitung jarak garis lurusnya dengan rumus Pythagoras, misalnya kubus bersisi 1 dengan titik di dua sisi bersebelahan memberi jarak √(2² + 1²) = √5 ≈ 2,236.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada kubus bersisi 1, jarak terpendek dari titik tengah rusuk alas ke titik tengah rusuk tegak di seberangnya adalah √5 ≈ 2,236 satuan melalui pembukaan dua sisi. Latihan: tentukan jarak terpendek sepanjang selimut silinder berjari-jari 3 cm dan tinggi 8 cm dari titik di tepi alas ke titik di tepi atas yang berseberangan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berhenti pada bangun yang permukaannya dapat dibuka menjadi bidang datar; permukaan lengkung ganda seperti bola memerlukan geometri diferensial yang berada di luar rumpun ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memperluas jarak bidang ke permukaan bangun dan memakai rumus Pythagoras yang sudah dilatih pada Buku 01 Bab 8. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §3.4 masalah jarak pada permukaan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung jarak lurus menembus bangun ruang, padahal lintasan yang diminta harus terletak di permukaan.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: titik terdekat yang tidak tunggal atau tidak ada</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan keadaan ketika masalah jarak terpendek mempunyai lebih dari satu jawaban atau tidak mempunyai jawaban sama sekali, dan menjelaskan penyebabnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh titik pusat lingkaran yang semua titik lingkarannya berjarak sama</li>
    <li>Contoh titik pada garis yang jaraknya menuju nol tanpa pernah tercapai</li>
    <li>Kesimpulan bahwa persamaan D′(x) = 0 dapat memberi banyak akar atau tak satu pun</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jawaban tidak tunggal berarti ada lebih dari satu titik yang memberi jarak minimum. Jawaban tidak ada berarti jarak minimum hanya didekati sebagai limit tanpa pernah dicapai oleh titik mana pun pada kurva.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama selesaikan D′(x) = 0 dan hitung banyaknya akar, lalu periksa apakah nilai minimumnya tercapai di titik yang sah, kemudian nyatakan kesimpulan beserta alasannya, misalnya titik pusat lingkaran berjari-jari 5 memberi jarak 5 di semua titik sehingga jawabannya tidak tunggal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jarak titik (0, 0) ke lingkaran x² + y² = 25 selalu 5 sehingga semua titik lingkaran itu sama jauhnya; jarak titik (0, 0) ke kurva y = 1/x tidak pernah nol walaupun dapat dibuat sekecil apa pun. Latihan: jelaskan mengapa jarak titik (0, 0) ke kurva y = x² + 1 mencapai minimum di x = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berhenti pada pengenalan keadaan jawaban banyak atau tiada; cara menyatakan keadaan itu secara formal sebagai himpunan penyelesaian menjadi bahan Buku 01 Bab 3, dan perilaku menuju nol di dekat asimtot menjadi milik Buku 06 Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 8 dengan mengingatkan bahwa persamaan turunan tidak selalu memberi satu jawaban, pesan yang diulang pada Bab 19. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.7 catatan tentang masalah jarak tanpa jawaban tunggal.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan jawaban tidak ada hanya karena D′(x) = 0 tidak punya akar, padahal minimum dapat tercapai di titik ujung atau di titik tak terturunkan.</p>

  </details>

  <details>
  <summary><h3>F. Menyusun jarak sebagai fungsi satu peubah dari gambar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun jarak antara dua titik bergerak sebagai fungsi satu peubah dengan memakai gambar dan rumus Pythagoras.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemberian lambang pada posisi titik bergerak di sepanjang garis atau kurva</li>
    <li>Penyusunan jarak dengan selisih koordinat dan rumus Pythagoras</li>
    <li>Penetapan selang posisi yang masuk akal dari keadaan soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jarak antara dua titik bergerak adalah panjang ruas yang menghubungkan keduanya, dihitung dari selisih koordinat. Bila kedua titik bergerak bersama satu peubah, jaraknya menjadi fungsi satu peubah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama beri lambang posisi titik yang bergerak, lalu tulis selisih koordinat mendatar dan tegaknya, kemudian susun jarak dengan Pythagoras dan tetapkan selangnya, misalnya titik (x, 0) pada sumbu x dan titik tetap (1, 3) memberi d(x) = √((x − 1)² + 9).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jarak titik (x, 0) ke titik (1, 3) adalah d(x) = √((x − 1)² + 9) yang terkecil di x = 1 dengan nilai 3. Latihan: susun jarak titik (x, x²) ke titik (0, 2) dan sebutkan selang x yang masuk akal.</p>
  <h4>Batas Cakupan</h4>
  <p>Penyusunan berhenti pada fungsi jarak; pemakaian kuadrat jarak untuk menyederhanakan turunan dibahas pada Subbab A, dan penanganan kurva implisit diserahkan ke Buku 07.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menyiapkan Subbab A sampai C dan memakai rumus jarak dari Buku 01 Bab 8. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §3.4 penyusunan fungsi jarak pada masalah terapan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung jarak sebagai selisih satu koordinat saja, padahal kedua koordinat berubah bersama sehingga selisih tegak juga harus diperhitungkan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Aplikasi Optimasi dalam Ekonomi: Keuntungan dan Biaya</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan turunan pada fungsi biaya, pendapatan, dan keuntungan dengan model yang benar-benar dipakai di buku ekonomi: biaya tetap ditambah biaya berubah, harga yang menurun ketika jumlah yang diminta bertambah, dan keuntungan sebagai selisih keduanya. Pembahasannya berhenti pada penetapan jumlah dan harga yang optimum; elastisitas dan hubungannya dengan penerimaan marginal menjadi isi Bab 10.</p>

  <details>
  <summary><h3>A. Fungsi biaya, pendapatan, dan keuntungan dalam satu model</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun fungsi biaya total, pendapatan total, dan keuntungan total dari keterangan harga dan biaya, lalu menyatakan domain jumlah yang masuk akal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Susunan biaya total C(q) = biaya tetap + biaya berubah per unit dikali q</li>
    <li>Pendapatan total R(q) = p(q) dikali q dengan p(q) fungsi permintaan menurun</li>
    <li>Keuntungan total sebagai selisih, yaitu π(q) = R(q) − C(q)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya total C(q) adalah seluruh pengeluaran untuk memproduksi q unit. Pendapatan total R(q) adalah harga per unit dikali jumlah terjual. Keuntungan π(q) = R(q) − C(q), dan lambang π di sini dipakai untuk keuntungan, bukan untuk bilangan 3,14.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tulis biaya tetap dan biaya berubah per unit, lalu tulis fungsi permintaan p(q), kemudian susun R(q) = p(q)·q dan π(q) = R(q) − C(q), misalnya p(q) = 20 − 0,5q dan C(q) = 3q + 10 memberi π(q) = −0,5q² + 17q − 10.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan p(q) = 20 − 0,5q dan C(q) = 3q + 10, keuntungannya π(q) = −0,5q² + 17q − 10; pada q = 10 keuntungannya 110 satuan uang. Latihan: susun fungsi keuntungan bila p(q) = 50 − 2q dan C(q) = 5q + 20, lalu hitung keuntungan pada q = 8.</p>
  <h4>Batas Cakupan</h4>
  <p>Penyusunan berhenti pada fungsi total; penentuan q yang memaksimumkan π dikerjakan pada Subbab B, sedangkan pembahasan biaya rata-rata dan biaya marginal secara rinci menjadi bahan Bab 10 dan Bab 19.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menjadi bahan baku Bab 9 dan Bab 10, dan fungsi linear serta kuadrat yang dipakai sudah dibangun pada Buku 01 Bab 5 dan Buku 02 Bab 13. Sumber: Chiang dan Wainwright, *Fundamental Methods of Mathematical Economics* 4e, McGraw-Hill (2005), Bab 9 fungsi pendapatan dan biaya total.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar lambang q sebagai jumlah unit dengan p sebagai harga, sehingga fungsi pendapatan tertulis p + q atau p·q yang tertukar dengan fungsi permintaan.</p>

  </details>

  <details>
  <summary><h3>B. Keuntungan maksimum dari pendapatan marginal sama dengan biaya marginal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan jumlah produksi yang memaksimumkan keuntungan dengan menyamakan pendapatan marginal dan biaya marginal, lalu memeriksa syarat keduanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembedaan pendapatan marginal R′(q) dari biaya marginal C′(q)</li>
    <li>Penurunan syarat π′(q) = 0 menjadi R′(q) = C′(q)</li>
    <li>Pemeriksaan π″(q) < 0 untuk memastikan maksimum, bukan minimum</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pendapatan marginal adalah R′(q), yaitu tambahan pendapatan dari satu unit tambahan. Biaya marginal adalah C′(q), yaitu tambahan biaya dari satu unit tambahan. Keuntungan maksimum terjadi ketika R′(q) = C′(q) dan π″(q) < 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama turunkan R dan C, lalu selesaikan R′(q) = C′(q) untuk q, kemudian periksa π″(q) < 0 dan hitung π(q), misalnya R′(q) = 20 − q dan C′(q) = 3 memberi q = 17 dan π(17) = 134,5.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan p(q) = 20 − 0,5q dan C(q) = 3q + 10, syarat R′(q) = C′(q) memberi 20 − q = 3 sehingga q = 17, dan π(17) = −0,5(289) + 17(17) − 10 = 134,5. Latihan: tentukan jumlah yang memaksimumkan keuntungan bila R(q) = 40q − q² dan C(q) = 4q + 30.</p>
  <h4>Batas Cakupan</h4>
  <p>Syarat ini hanya menetapkan maksimum keuntungan jangka pendek tanpa memperhitungkan kapasitas produksi; keuntungan dengan kendala kapasitas menjadi isi Bab 14, dan pembahasan biaya rata-rata sebagai pembanding menjadi bahan Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menjadi pusat Bab 9 dan memakai aturan turunan polinomial dari Buku 04 Bab 2, sementara penafsiran marginalnya disempurnakan pada Bab 10. Sumber: Chiang dan Wainwright, *Fundamental Methods of Mathematical Economics* 4e, McGraw-Hill (2005), Bab 9 syarat keuntungan maksimum.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan R(q) dengan C(q), padahal yang disamakan adalah turunannya; titik temu kedua fungsi itu adalah titik pulang pokok, bukan titik keuntungan maksimum.</p>

  </details>

  <details>
  <summary><h3>C. Biaya rata-rata minimum dan hubungannya dengan biaya marginal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan jumlah yang meminimumkan biaya rata-rata dan menjelaskan mengapa pada titik itu biaya rata-rata sama dengan biaya marginal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi biaya rata-rata AC(q) = C(q)/q</li>
    <li>Penurunan syarat AC′(q) = 0 menjadi C′(q) = AC(q)</li>
    <li>Contoh biaya total kuadrat dan titik biaya rata-rata minimumnya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya rata-rata adalah biaya per unit, yaitu AC(q) = C(q)/q. Pada titik biaya rata-rata minimum berlaku C′(q) = AC(q), sehingga kurva biaya marginal memotong kurva biaya rata-rata tepat di titik minimumnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama bagi C(q) dengan q, lalu turunkan AC(q) dan selesaikan AC′(q) = 0, kemudian periksa bahwa hasilnya minimum, misalnya C(q) = q² + 100 memberi AC(q) = q + 100/q sehingga minimum di q = 10.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: C(q) = q² + 100 memberi AC(q) = q + 100/q dengan minimum AC(10) = 20, dan pada q = 10 biaya marginalnya C′(10) = 20 juga. Latihan: tentukan q yang meminimumkan biaya rata-rata bila C(q) = 2q² + 200, beserta nilai biaya rata-rata dan biaya marginalnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan dibatasi pada biaya total berbentuk sederhana; biaya rata-rata yang memotong asimtot dan bentuk kurvanya dibaca sebagai grafik pada Buku 06 Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Sifat pemotongan di titik minimum ini melanjutkan bentuk x + k/x dari Bab 5 Subbab C, dan menjadi bahan perbandingan pada Bab 10. Sumber: Rowland dan Tozer, *Clinical Pharmacokinetics and Pharmacodynamics* 4e, Lippincott Williams &amp; Wilkins (2011), prinsip besaran per satuan waktu dan dosis yang dipakai sebagai analogi biaya per unit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap biaya rata-rata minimum sama dengan keuntungan maksimum, padahal keduanya menjawab pertanyaan yang berbeda.</p>

  </details>

  <details>
  <summary><h3>D. Titik pulang pokok dan batas daerah untung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan batas jumlah produksi tempat usaha mulai untung dan berhenti untung, lalu menyatakan daerah layak produksi yang menguntungkan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyelesaian R(q) = C(q) sebagai persamaan kuadrat dalam q</li>
    <li>Penafsiran dua akar sebagai titik pulang pokok bawah dan atas</li>
    <li>Penentuan selang q yang memberi keuntungan positif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik pulang pokok adalah jumlah q dengan R(q) = C(q), yaitu keuntungannya nol. Bila modelnya kuadrat, ada dua titik pulang pokok dan keuntungan positif di antaranya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun π(q) = R(q) − C(q), lalu selesaikan π(q) = 0, kemudian tentukan tanda π(q) di antara kedua akar untuk menetapkan daerah untung, misalnya π(q) = −0,5q² + 17q − 10 memberi akar q ≈ 0,6 dan q ≈ 33,4.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: π(q) = −0,5q² + 17q − 10 memberi keuntungan positif pada 0,6 < q < 33,4, dengan puncak keuntungan di q = 17. Latihan: tentukan titik pulang pokok dan selang untung untuk R(q) = 30q − q² dan C(q) = 5q + 50.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berhenti pada model satu produk dengan harga mengikuti fungsi permintaan; model dengan beberapa produk atau dengan pajak per unit menjadi bahan Bab 19.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai penyelesaian persamaan kuadrat dari Buku 01 Bab 6 dan menetapkan daerah layak yang dipakai lagi pada Bab 19 tentang analisis sensitivitas. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.7 contoh titik pulang pokok.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut titik pulang pokok sebagai titik keuntungan maksimum, padahal di titik itu keuntungannya justru nol.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: keuntungan maksimum di batas kapasitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani model keuntungan ketika jumlah optimum hasil turunan melampaui kapasitas produksi, sehingga jawaban berpindah ke batas kapasitas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh kapasitas 12 unit yang lebih kecil daripada q optimum 17</li>
    <li>Perbandingan keuntungan di q = 12 dan di q = 17</li>
    <li>Kesimpulan bahwa batas kapasitas mengubah jawaban dari titik kritis menjadi titik ujung</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas kapasitas adalah jumlah maksimum yang dapat diproduksi, ditulis q ≤ Q. Bila q optimum tanpa kendala melampaui Q, maka keuntungan terbesar pada daerah layak tercapai di q = Q.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama cari q optimum tanpa kendala, lalu bandingkan dengan kapasitas Q, kemudian bila melampaui hitung π(Q) dan nyatakan jawabannya di batas, misalnya π(q) = −0,5q² + 17q − 10 dengan q ≤ 12 memberi π(12) = 122.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada model π(q) = −0,5q² + 17q − 10 dengan kapasitas 12 unit, keuntungan terbesar adalah π(12) = 122, lebih kecil daripada π(17) = 134,5 yang tidak dapat dicapai. Latihan: tentukan jumlah produksi terbaik bila kapasitasnya 15 unit pada model yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Penanganan di sini memakai pemeriksaan langsung di batas; penanganan kendala secara umum dengan pengali Lagrange menjadi isi Bab 15, dan pengaruh perubahan kapasitas terhadap keuntungan menjadi bahan Bab 19.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 9 dan menyiapkan Bab 19 tentang sensitivitas, dengan pesan yang sama seperti Bab 7 Subbab E: batas kendala dapat memindahkan jawaban. Sumber: Chiang dan Wainwright, *Fundamental Methods of Mathematical Economics* 4e, McGraw-Hill (2005), Bab 9 optimasi dengan batas produksi.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan q optimum tanpa kendala walaupun kapasitas tidak mencukupi, sehingga jawabannya tidak dapat dilaksanakan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Aplikasi Optimasi dalam Ekonomi: Elastisitas dan Pendapatan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menghubungkan perubahan harga dengan perubahan penerimaan melalui elastisitas permintaan, lalu memakainya untuk menentukan harga yang memaksimumkan penerimaan. Model yang dipakai tetap model satu produk dari Bab 9; keuntungan sudah dibahas di sana dan tidak diulang, sedangkan pembahasan elastisitas sebagai nisbah turunan ditekankan di sini.</p>

  <details>
  <summary><h3>A. Elastisitas permintaan sebagai nisbah perubahan relatif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung elastisitas permintaan pada suatu harga dan menafsirkan angkanya sebagai ukuran kepekaan jumlah yang diminta.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus elastisitas titik E = (p/q)(dq/dp) beserta tanda negatifnya</li>
    <li>Penulisan elastisitas dengan nilai mutlak dan arti elastis, inelastis, dan unit</li>
    <li>Contoh q = 20 − 2p pada p = 5 yang memberi E = −1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Elastisitas permintaan titik adalah E = (p/q)·(dq/dp), yaitu perubahan relatif jumlah dibagi perubahan relatif harga. Karena permintaan turun ketika harga naik, E bernilai negatif; nilai mutlaknya dipakai untuk menamai keadaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama nyatakan q sebagai fungsi p, lalu hitung dq/dp, kemudian substitusikan p dan q pada titik yang ditanyakan, misalnya q = 20 − 2p memberi dq/dp = −2 sehingga pada p = 5 dan q = 10 diperoleh E = (5/10)(−2) = −1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: q = 20 − 2p pada p = 5 memberi E = −1, yaitu permintaan berelastisitas unit; pada p = 8 dan q = 4 diperoleh E = −2, yaitu permintaan elastis. Latihan: hitung elastisitas q = 30 − 3p pada p = 4 dan pada p = 9, lalu sebutkan keadaannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Yang digarap hanya elastisitas titik pada fungsi permintaan linear dan sederhana; elastisitas busur dan elastisitas silang antarproduk berada di luar rumpun ini, sedangkan penurunan rumus melalui logaritma menjadi bahan Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai turunan hasil bagi dan aturan rantai dari Buku 04 Bab 3, dan hasilnya dipakai pada Subbab B sampai E. Sumber: Chiang dan Wainwright, *Fundamental Methods of Mathematical Economics* 4e, McGraw-Hill (2005), Bab 8 elastisitas titik.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan rumus elastisitas terbalik menjadi (q/p)(dp/dq) lalu menyimpulkan permintaan elastis padahal hasilnya inelastis.</p>

  </details>

  <details>
  <summary><h3>B. Penerimaan total dan pengaruh harga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan harga yang memaksimumkan penerimaan total dan menjelaskan mengapa titik itu terjadi tepat ketika elastisitasnya satu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyusunan R(p) = p·q(p) sebagai fungsi harga</li>
    <li>Penurunan syarat R′(p) = 0 dan hubungannya dengan E = −1</li>
    <li>Contoh R(p) = 20p − 2p² dengan puncak di p = 5</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penerimaan total adalah R(p) = p·q(p). Penerimaan mencapai maksimum ketika elastisitas permintaan bernilai −1, yaitu pada batas antara daerah elastis dan inelastis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun R sebagai fungsi p, lalu turunkan dan selesaikan R′(p) = 0, kemudian periksa bahwa E = −1 di titik itu, misalnya q = 20 − 2p memberi R(p) = 20p − 2p² sehingga R′(p) = 20 − 4p = 0 dan p = 5.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: q = 20 − 2p memberi penerimaan terbesar R(5) = 50 satuan uang pada p = 5, dan di titik itu E = −1. Latihan: tentukan harga yang memaksimumkan penerimaan bila q = 30 − 3p, beserta penerimaan terbesarnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berhenti pada penerimaan; biaya produksi tidak dimasukkan sehingga harga optimum di sini belum tentu sama dengan harga yang memaksimumkan keuntungan pada Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan model Bab 9 dan hasilnya dibandingkan dengan keuntungan maksimum pada Subbab C. Sumber: Chiang dan Wainwright, *Fundamental Methods of Mathematical Economics* 4e, McGraw-Hill (2005), Bab 8 penerimaan total dan penerimaan marginal.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan harga tertinggi selalu memberi penerimaan terbesar, padahal pada permintaan elastis kenaikan harga justru menurunkan penerimaan.</p>

  </details>

  <details>
  <summary><h3>C. Membandingkan harga penerimaan maksimum dan harga keuntungan maksimum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa harga yang memaksimumkan penerimaan tidak sama dengan harga yang memaksimumkan keuntungan, dan menghitung selisihnya pada satu model.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyusunan keuntungan sebagai fungsi harga, yaitu π(p) = R(p) − C(q(p))</li>
    <li>Perbandingan titik optimum kedua sasaran pada model yang sama</li>
    <li>Penjelasan mengapa biaya membuat harga optimum keuntungan lebih tinggi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Harga penerimaan maksimum adalah p yang memaksimumkan R(p). Harga keuntungan maksimum adalah p yang memaksimumkan π(p). Keduanya berbeda bila biaya produksi bergantung pada jumlah yang terjual.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun R(p) dan C(q(p)), lalu susun π(p), kemudian cari p optimum masing-masing dan bandingkan, misalnya q = 20 − 2p dengan C = 3q + 10 memberi harga penerimaan maksimum 5 dan harga keuntungan maksimum 6,5.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada q = 20 − 2p dan C(q) = 3q + 10, penerimaan terbesar di p = 5 sedangkan keuntungan terbesar di p = 6,5 dengan q = 7 dan π = 14,5. Latihan: bandingkan kedua harga optimum bila q = 30 − 3p dan C(q) = 4q + 8.</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan dibatasi pada biaya linear; biaya yang naik tidak sebanding menuntut penyelesaian persamaan yang lebih rumit dan hanya disinggung pada Bab 19.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menyatukan Bab 9 dan Bab 10 dan menjadi contoh bahwa sasaran optimasi wajib dinyatakan lebih dahulu, sebagaimana ditegaskan pada Bab 1 Subbab A. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.7 contoh penerimaan dan keuntungan pada model harga.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap harga optimum selalu sama untuk semua sasaran, sehingga laporan menghitung satu harga saja untuk dua pertanyaan berbeda.</p>

  </details>

  <details>
  <summary><h3>D. Elastisitas dan keputusan harga pada daerah elastis dan inelastis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai tanda elastisitas untuk memutuskan arah perubahan harga yang menaikkan penerimaan, lalu menyatakan syarat berlakunya keputusan itu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan arah: pada permintaan inelastis kenaikan harga menaikkan penerimaan, pada permintaan elastis penurunan harga menaikkan penerimaan</li>
    <li>Pembacaan aturan dari tanda turunan R terhadap p</li>
    <li>Contoh keputusan harga pada q = 20 − 2p di p = 2 dan di p = 8</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daerah inelastis adalah keadaan dengan |E| < 1, daerah elastis dengan |E| > 1, dan elastisitas unit dengan |E| = 1. Pada daerah inelastis, kenaikan harga menaikkan R; pada daerah elastis, penurunan harga menaikkan R.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung E pada harga yang berlaku, lalu tentukan daerahnya, kemudian putuskan arah perubahan harga, misalnya pada q = 20 − 2p di p = 2 diperoleh E = −0,2 sehingga harga layak dinaikkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada q = 20 − 2p, harga p = 2 memberi |E| = 0,2 sehingga kenaikan harga menaikkan penerimaan dari 32 menjadi lebih besar, sedangkan p = 8 memberi |E| = 4 sehingga penurunan harga justru menaikkan penerimaan. Latihan: tentukan arah perubahan harga yang menaikkan penerimaan pada q = 50 − 5p di p = 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Aturan ini hanya berlaku untuk perubahan harga kecil dan fungsi permintaan yang tetap; perubahan besar yang melewati titik elastisitas unit harus dihitung ulang dengan fungsi penerimaan, dan pajak per unit menjadi bahan Bab 19.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup rangkaian ekonomi Bab 9 dan Bab 10 dan memakai aturan tanda turunan yang sama seperti uji turunan pertama pada Bab 2. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §3.4 masalah penerimaan dan kepekaan harga.</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik aturan, yaitu menaikkan harga pada permintaan elastis dan berharap penerimaan naik, padahal yang terjadi sebaliknya.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: elastisitas yang tidak terdefinisi pada harga nol dan jumlah nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan titik tempat rumus elastisitas gagal dipakai, yaitu pada harga nol dan pada jumlah nol, serta menyatakan kesimpulan yang benar untuk titik itu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagian oleh nol pada rumus E = (p/q)(dq/dp) ketika q = 0</li>
    <li>Penerimaan nol pada harga nol dan pada jumlah nol tanpa perubahan tanda</li>
    <li>Kesimpulan bahwa elastisitas titik bukan alat untuk dua titik ujung itu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Elastisitas titik tidak terdefinisi pada q = 0 karena rumusnya memuat pembagian oleh q. Pada harga nol penerimaannya juga nol, sehingga titik itu bukan titik optimum.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa apakah q = 0 pada harga yang ditanyakan, lalu bila ya nyatakan elastisitas tidak terdefinisi, kemudian nilai penerimaan langsung dari R(p), misalnya q = 20 − 2p memberi q = 0 pada p = 10 sehingga penerimaannya nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: q = 20 − 2p memberi R(0) = 0 dan R(10) = 0, sedangkan penerimaan terbesar R(5) = 50 berada di antaranya. Latihan: jelaskan mengapa elastisitas q = 30 − 3p tidak terdefinisi pada p = 10.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berhenti pada penandaan titik gagal; perlakuan formal pembagian oleh nol dan limitnya sudah dibahas pada Buku 03 Bab 5, dan perilaku penerimaan di ujung harga sebagai grafik dibaca pada Buku 06 Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 10 dengan mengingatkan batas keberlakuan rumus, pola yang diulang pada Bab 17 ketika pembagi nol pada metode Newton dibahas. Sumber: Chiang dan Wainwright, *Fundamental Methods of Mathematical Economics* 4e, McGraw-Hill (2005), Bab 8 batas keberlakuan elastisitas titik.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan nilai q = 0 ke rumus elastisitas lalu melaporkan hasilnya sebagai bilangan tak hingga yang bermakna, padahal rumusnya tidak terdefinisi di sana.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Aplikasi Optimasi dalam Fisika: Waktu dan Lintasan</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengoptimalkan waktu tempuh, bukan jarak, sehingga lintasan terpendek belum tentu tercepat. Prinsip Fermat dari Bab 8 dipakai kembali di sini untuk dua medium, dan masalah brakistokron diperkenalkan sebagai batas kemampuan alat turunan biasa. Mekanika gerak itu sendiri, yaitu hubungan posisi, kecepatan, dan percepatan, sudah dibangun pada cabang Fisika dan tidak diulang.</p>

  <details>
  <summary><h3>A. Waktu tempuh sebagai fungsi posisi titik persinggahan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun waktu tempuh sebuah perjalanan dua tahap sebagai fungsi satu peubah dan menentukan posisi persinggahan yang membuat total waktunya paling singkat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyusunan t(x) = jarak dibagi kecepatan untuk tiap tahap perjalanan</li>
    <li>Contoh perahu yang menyeberang sungai lalu berjalan di tepian</li>
    <li>Penyelesaian t′(x) = 0 beserta pemeriksaan titik ujung rute</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Waktu tempuh satu tahap adalah panjang lintasan dibagi kecepatan pada tahap itu. Total waktu tempuh adalah jumlah waktu seluruh tahap, dan bila rute melalui satu titik persinggahan berjarak x, total waktu itu menjadi fungsi t(x).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama gambar rute dan beri lambang x pada posisi persinggahan, lalu tulis panjang tiap tahap dengan rumus Pythagoras, kemudian bagi dengan kecepatan masing-masing dan jumlahkan, misalnya perahu 3 km dari tepian dengan kecepatan 5 km/jam dan jalan kaki 4 km/jam sepanjang 8 km memberi t(x) = √(9 + x²)/5 + (8 − x)/4.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: t(x) = √(9 + x²)/5 + (8 − x)/4 memberi t′(x) = x/(5√(9 + x²)) − 1/4 sehingga x = 1 km, dengan t(1) = 2,061 jam; bandingkan t(0) = 2,600 jam dan t(8) = 2,475 jam. Latihan: tentukan x terbaik bila kecepatan perahu 4 km/jam dan kecepatan jalan kaki 5 km/jam pada rute yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berbatas pada kecepatan tetap di tiap tahap dan rute dengan satu titik persinggahan; kecepatan yang berubah dan persinggahan lebih dari satu tidak diselesaikan dengan turunan biasa, dan perilaku gerak yang melahirkan kecepatan itu menjadi bahan cabang Fisika.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai prinsip Fermat dari Bab 8 Subbab C dan rumus jarak dari Buku 01 Bab 8, lalu hasilnya dipakai Subbab B. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.7 contoh perjalanan dua tahap.</p>
  <h4>Kesalahan umum</h4>
  <p>Meminimumkan panjang lintasan total padahal yang dioptimalkan adalah waktu, sehingga rute yang lebih pendek tetapi lebih lambat justru terpilih.</p>

  </details>

  <details>
  <summary><h3>B. Hukum Snellius sebagai hasil optimasi waktu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan hubungan sinus sudut datang dan sudut bias dari syarat waktu tempuh minimum, lalu menyatakan bentuk hukum Snellius yang diperoleh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyusunan waktu tempuh lintasan cahaya melalui dua medium dengan kecepatan berbeda</li>
    <li>Penurunan syarat sin θ₁/v₁ = sin θ₂/v₂ dari turunan waktu terhadap posisi</li>
    <li>Pembacaan indeks bias n = c/v sebagai bentuk baku hukum Snellius</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hukum Snellius menyatakan sin θ₁/sin θ₂ = v₁/v₂ = n₂/n₁, dengan θ sudut terhadap garis normal bidang batas. Hukum ini merupakan akibat prinsip Fermat ketika kecepatan cahaya berbeda di kedua medium.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tulis waktu tempuh sebagai jumlah dua panjang dibagi kecepatan masing-masing, lalu turunkan terhadap posisi titik pada bidang batas, kemudian susun hasilnya sebagai perbandingan sinus, misalnya v₁ = 3×10⁸ m/det dan v₂ = 2×10⁸ m/det memberi sin θ₁/sin θ₂ = 1,5.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cahaya yang masuk air dengan v₂ = 2,25×10⁸ m/det dari udara v₁ = 3×10⁸ m/det dengan sudut datang 40° dibiaskan pada sin θ₂ = sin 40° × 2,25/3 ≈ 0,482 sehingga θ₂ ≈ 28,8°. Latihan: hitung sudut bias bila sudut datangnya 30° dan perbandingan kecepatannya 1,5.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berhenti pada dua medium dengan bidang batas datar; medium berlapis dan pembiasan pada permukaan lengkung tidak dibahas, sedangkan gejala optiknya menjadi bahan cabang Fisika.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menyempurnakan prinsip Fermat Bab 8 Subbab C dengan kecepatan berbeda, dan bahan trigonometri yang dipakai sudah dibangun pada Buku 01 Bab 15. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.7 penerapan prinsip Fermat pada dua medium.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai perbandingan sudut secara langsung, yaitu θ₁/θ₂ = v₁/v₂, padahal yang sebanding adalah sinus sudutnya.</p>

  </details>

  <details>
  <summary><h3>C. Jarak tempuh dan waktu pada gerak dengan laju tetap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengoptimalkan waktu tempuh perjalanan yang terdiri atas beberapa tahap dengan laju tetap, termasuk saat tahap yang lebih cepat dan lebih lambat disusun berurutan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penulisan waktu total sebagai jumlah panjang dibagi laju tiap tahap</li>
    <li>Pengaruh urutan tahap terhadap waktu total pada rute dengan laju berbeda</li>
    <li>Contoh perjalanan tiga tahap dengan satu tahap berkecepatan paling rendah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laju tetap berarti kecepatan tidak berubah selama satu tahap, sehingga waktu tahap itu sama dengan panjangnya dibagi lajunya. Waktu total bersifat menambah, bukan merata-ratakan laju.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pecah rute menjadi tahap dengan laju masing-masing, lalu hitung waktu tiap tahap, kemudian jumlahkan dan bandingkan dengan rute alternatif, misalnya 6 km pada 60 km/jam ditambah 2 km pada 20 km/jam memberi 0,1 + 0,1 = 0,2 jam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rute A sepanjang 8 km seluruhnya pada 40 km/jam memerlukan 0,2 jam, sedangkan rute B 6 km pada 60 km/jam ditambah 2 km pada 20 km/jam juga 0,2 jam, sehingga kedua rute setara walaupun panjangnya berbeda. Latihan: bandingkan waktu rute 10 km pada 50 km/jam dengan rute 8 km pada 40 km/jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berbatas pada laju tetap per tahap; laju yang berubah terhadap waktu memerlukan integral yang belum dibahas pada rumpun ini dan menjadi bahan kalkulus integral.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melengkapi pandangan waktu tempuh Subbab A dan memakai aritmetika laju dari Buku 01 Bab 23. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §3.5 masalah laju dan waktu tempuh.</p>
  <h4>Kesalahan umum</h4>
  <p>Merata-ratakan laju kedua tahap, padahal waktu total dihitung dari jumlah panjang dibagi laju masing-masing tahap.</p>

  </details>

  <details>
  <summary><h3>D. Masalah brakistokron sebagai batas alat turunan biasa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa lintasan tercepat antara dua titik bukan garis lurus dan menyatakan bahwa penentuan bentuk lintasannya memerlukan alat di luar turunan biasa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pernyataan masalah: lintasan mana yang memberi waktu terpendek bagi benda yang meluncur tanpa gesekan</li>
    <li>Alasan garis lurus bukan jawaban karena laju bertambah ketika benda turun</li>
    <li>Kurva siklois sebagai jawaban yang dikenal, disebut tanpa diturunkan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Masalah brakistokron adalah masalah mencari kurva yang menghubungkan dua titik sehingga waktu luncur benda di bawah gaya berat paling singkat. Kata brakistokron berasal dari bahasa Yunani untuk waktu terpendek.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama bandingkan waktu pada garis lurus dan pada lintasan yang turun lebih dahulu, lalu tunjukkan bahwa lintasan yang turun dahulu membuat laju benda bertambah lebih awal, kemudian sebutkan bahwa penentuan bentuk pastinya memerlukan kalkulus variasi, misalnya lintasan turun tajam lebih dahulu mencapai titik akhir lebih cepat daripada garis lurus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua titik berjarak mendatar 1 m dan beda tinggi 1 m; lintasan lurus memerlukan waktu yang lebih panjang daripada kurva yang turun tajam lebih dahulu, dan bentuk pastinya adalah siklois. Latihan: jelaskan dengan kata sendiri mengapa garis lurus tidak mungkin menjadi lintasan tercepat.</p>
  <h4>Batas Cakupan</h4>
  <p>Bentuk kurva jawaban hanya disebut, tidak diturunkan; penurunannya memerlukan kalkulus variasi yang berada di luar rumpun ini dan tidak dibahas di buku mana pun pada rumpun 01.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup pembahasan waktu tempuh dengan menyatakan batas alat, dan menjadi pengingat akan prinsip Fermat pada Bab 8 Subbab C. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.7 catatan sejarah masalah brakistokron.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan garis lurus selalu tercepat karena jaraknya terpendek, padahal yang dioptimalkan adalah waktu, bukan jarak.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: titik persinggahan yang terpaksa jatuh di luar rute</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan masalah waktu tempuh ketika titik optimum hasil turunan tidak terletak pada rute yang diperbolehkan, sehingga jawabannya berpindah ke ujung rute.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh titik optimum bernilai negatif padahal rute dimulai di x = 0</li>
    <li>Perbandingan waktu di ujung rute sebagai penentu jawaban</li>
    <li>Kesimpulan bahwa batas rute harus diperiksa sebelum melaporkan jawaban</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik persinggahan di luar rute adalah nilai x hasil turunan yang tidak terletak pada selang rute. Pada keadaan itu waktu terpendek diambil di salah satu ujung rute yang masih diperbolehkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama selesaikan t′(x) = 0 tanpa memperhatikan batas, lalu periksa apakah hasilnya terletak di dalam selang rute, kemudian bila tidak, bandingkan waktu di kedua ujung, misalnya t(x) = √(9 + x²)/3 + (2 − x)/5 memberi x = 2,25 yang di luar rute 0 ≤ x ≤ 2 sehingga jawabannya di x = 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada t(x) = √(9 + x²)/3 + (2 − x)/5 dengan rute 0 ≤ x ≤ 2, titik kritis x = 2,25 jatuh di luar sehingga waktu terpendek ada di ujung x = 2 dengan t = 1,803 jam. Latihan: tentukan x terbaik bila rutenya dibatasi 0 ≤ x ≤ 1 pada fungsi yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berhenti pada pemeriksaan ujung rute; cara menyatakan kendala secara sistematis dengan fungsi bantu menjadi isi Bab 14 dan Bab 15 buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 11 dengan pesan yang sama seperti Bab 7 dan Bab 9: kendala dapat memindahkan jawaban dari titik kritis ke batas. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.7 pemeriksaan batas pada masalah waktu tempuh.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan titik kritis yang berada di luar rute, sehingga rute yang disarankan tidak dapat ditempuh.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Aplikasi Optimasi dalam Fisika: Daya dan Efisiensi</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengoptimalkan daya yang dipindahkan dan efisiensi sebuah sistem dengan menurunkan rumus terhadap satu parameter rangkaian atau mesin, lalu memeriksa hasilnya dengan satuan dan dengan batas fisis yang wajar. Hukum rangkaian yang dipakai, yaitu hukum Ohm dan hukum daya listrik, diambil dari cabang Kelistrikan dan tidak diturunkan ulang.</p>

  <details>
  <summary><h3>A. Daya pada beban sebagai fungsi hambatan beban</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun daya yang diserap sebuah beban sebagai fungsi hambatan beban, lalu menentukan nilai hambatan yang membuat dayanya terbesar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Susunan arus I = V/(R + r) pada rangkaian sumber V dengan hambatan dalam r</li>
    <li>Daya beban P(R) = I²R sehingga P(R) = V²R/(R + r)²</li>
    <li>Penurunan P′(R) = 0 menjadi R = r beserta nilai daya terbesarnya V²/(4r)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daya yang diserap beban berhambatan R pada rangkaian dengan sumber V dan hambatan dalam r adalah P(R) = V²R/(R + r)². Daya itu terbesar ketika R = r, dan keadaan itu disebut kesesuaian hambatan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tulis arus dari hukum Ohm, lalu susun daya beban, kemudian turunkan terhadap R dan selesaikan P′(R) = 0, misalnya V = 12 volt dan r = 2 ohm memberi P′(R) = 0 pada R = 2 ohm dengan daya 18 watt.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sumber 12 volt berhambatan dalam 2 ohm memberi daya terbesar 18 watt pada beban 2 ohm, sedangkan beban 6 ohm hanya menerima 13,5 watt. Latihan: tentukan hambatan beban yang menyerap daya terbesar pada sumber 9 volt berhambatan dalam 1,5 ohm beserta dayanya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berbatas pada rangkaian arus searah dengan satu sumber dan beban resistif; rangkaian arus bolak-balik dan beban reaktif tidak dibahas, sedangkan hukum Ohm yang dipakai menjadi bahan cabang Kelistrikan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menjadi pola bagi Subbab B sampai E dan memakai bentuk fungsi rasional Bab 5 sebagai pembanding hasil. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.7 contoh daya listrik pada beban.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan daya terbesar terjadi pada hambatan beban paling besar, padahal setelah R = r daya justru menurun kembali.</p>

  </details>

  <details>
  <summary><h3>B. Efisiensi rangkaian dan trade-off dengan daya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung efisiensi rangkaian sebagai nisbah daya beban terhadap daya total, lalu menunjukkan bahwa efisiensi tertinggi tidak berimpit dengan daya terbesar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus efisiensi η = R/(R + r) pada rangkaian sumber tunggal</li>
    <li>Perbandingan daya terbesar di R = r dengan efisiensi 50 persen</li>
    <li>Pembacaan efisiensi ketika R jauh lebih besar daripada r</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi rangkaian adalah nisbah daya yang diserap beban terhadap daya total yang dikeluarkan sumber, yaitu η = R/(R + r). Pada kesesuaian hambatan R = r efisiensinya tepat 50 persen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung daya total V²/(R + r), lalu bagi daya beban dengan daya total, kemudian amati kecenderungannya ketika R membesar, misalnya R = 2 ohm dan r = 2 ohm memberi η = 0,5 sedangkan R = 18 ohm memberi η = 0,9.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada r = 2 ohm, beban 2 ohm memberi daya terbesar 18 watt dengan efisiensi 50 persen, sedangkan beban 18 ohm hanya menerima 6,48 watt tetapi efisiensinya 90 persen. Latihan: tentukan efisiensi beban 8 ohm pada r = 2 ohm dan bandingkan dengan dayanya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan dibatasi pada rugi daya di hambatan dalam; rugi daya pada saluran panjang dan pada mesin berputar tidak dibahas, sedangkan model saluran transmisi menjadi bahan cabang Kelistrikan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menunjukkan bahwa optimasi dua sasaran dapat memberi jawaban berbeda, sehingga sasaran wajib dinyatakan lebih dahulu sebagaimana ditegaskan pada Bab 1 Subbab A. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.7 efisiensi dan rugi daya.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap daya terbesar selalu berarti efisiensi terbaik, padahal pada R = r efisiensi baru mencapai 50 persen.</p>

  </details>

  <details>
  <summary><h3>C. Daya maksimum pada saluran dengan hambatan tetap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengoptimalkan daya yang sampai ke ujung saluran berhambatan tetap dengan memilih tegangan kirim yang sesuai, lalu menyatakan asumsi yang dipakai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Susunan daya terkirim P(V) = V²R/(R + r)² dengan r hambatan saluran yang tetap</li>
    <li>Penurunan syarat optimum dan pembacaan hasilnya sebagai perbandingan tegangan</li>
    <li>Pemeriksaan batas tegangan yang diizinkan peralatan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daya terkirim ke beban berhambatan tetap R melalui saluran berhambatan r bergantung pada tegangan kirim V. Fungsi P(V) naik sebanding V², sehingga pada saluran dengan r dan R tetap daya terkirim tidak mempunyai maksimum interior dan dibatasi oleh batas tegangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tulis P sebagai fungsi V, lalu periksa apakah turunannya pernah nol, kemudian bila tidak, tetapkan jawaban di batas tegangan yang diizinkan, misalnya peralatan berbatas 24 volt memberi daya terbesar pada V = 24 volt.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: beban 10 ohm melalui saluran 1 ohm pada tegangan 24 volt menerima daya ≈ 47,6 watt, dan tegangan yang lebih tinggi selalu menaikkan daya itu sehingga batas peralatan yang menentukan. Latihan: hitung daya terkirim pada tegangan 12 volt dan bandingkan dengan 24 volt pada susunan yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berhenti pada hambatan saluran yang dianggap tetap; saluran yang memanas sehingga hambatannya berubah menjadi persoalan gabungan yang berada di luar rumpun ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memberi contoh masalah tanpa maksimum interior, berbeda dengan Subbab A, dan menyiapkan pemeriksaan batas pada Subbab E. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §3.3 optimasi tanpa titik kritis interior.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari titik kritis fungsi yang sebenarnya naik monoton, lalu menyimpulkan tidak ada jawaban padahal jawabannya ada di batas.</p>

  </details>

  <details>
  <summary><h3>D. Optimasi daya angkat dan kecepatan pada mesin sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun daya keluaran sebuah mesin sederhana sebagai hasil gaya dan kecepatan, lalu menentukan kecepatan kerja yang memberi daya terbesar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Susunan daya P(v) = F(v)·v dengan gaya yang menurun ketika kecepatan bertambah</li>
    <li>Contoh gaya dorong F(v) = 200 − 5v yang memberi P(v) = 200v − 5v²</li>
    <li>Penentuan kecepatan optimum dan pemeriksaan satuannya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daya mekanik adalah hasil gaya dan kecepatan, P = F·v. Bila gaya yang tersedia menurun ketika kecepatan bertambah, daya mencapai puncak pada kecepatan tertentu dan menurun setelahnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tulis gaya sebagai fungsi kecepatan, lalu susun daya sebagai hasil kalinya, kemudian turunkan dan selesaikan P′(v) = 0, misalnya F(v) = 200 − 5v memberi P(v) = 200v − 5v² sehingga v = 20 dan P = 2.000 satuan daya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mesin dengan gaya dorong 200 − 5v satuan menghasilkan daya terbesar 2.000 satuan pada v = 20 satuan kecepatan; pada v = 30 dayanya turun menjadi 1.500. Latihan: tentukan kecepatan yang memberi daya terbesar bila gaya dorongnya 120 − 3v.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berbatas pada model gaya linear terhadap kecepatan; gaya yang bergantung pada kecepatan pangkat dua seperti hambatan udara ditangani dengan pola penyusunan yang sama pada Subbab E.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai aturan hasil kali dan turunan polinomial dari Buku 04 Bab 2, dan menjadi contoh model daya yang paling sederhana pada bab ini. Sumber: Nocedal dan Wright, *Numerical Optimization* 2e, Springer (2006), Bab 1 contoh memaksimumkan besaran hasil kali dua fungsi yang berlawanan arah.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung daya pada kecepatan tertinggi karena mengira mesin selalu memberi daya terbesar pada kecepatan maksimum.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: efisiensi yang didekati tetapi tidak pernah dicapai</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa efisiensi rangkaian mendekati 100 persen tanpa pernah mencapainya, dan menjelaskan akibatnya pada pemilihan hambatan beban.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Limit η = R/(R + r) ketika R menuju tak hingga</li>
    <li>Penurunan daya beban menuju nol pada limit yang sama</li>
    <li>Kesimpulan bahwa efisiensi sempurna bukan sasaran yang dapat dicapai</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi batas adalah nilai yang didekati η ketika satu parameter menuju tak hingga atau nol, tanpa pernah dicapai oleh nilai berhingga. Pada rangkaian sumber tunggal, efisiensi batasnya 100 persen ketika R menuju tak hingga.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tulis η sebagai fungsi R, lalu hitung limitnya ketika R menuju tak hingga, kemudian periksa daya beban pada keadaan yang sama, misalnya R = 1.000 ohm dan r = 2 ohm memberi η ≈ 0,998 tetapi dayanya hanya ≈ 0,14 watt.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada r = 2 ohm, beban 1.000 ohm memberi efisiensi 99,8 persen tetapi daya hanya 0,143 watt, sedangkan beban 2 ohm memberi daya 18 watt dengan efisiensi 50 persen. Latihan: tentukan efisiensi dan daya beban 200 ohm pada r = 2 ohm dengan sumber 12 volt.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berhenti pada penandaan limit; perhitungan limit di tak hingga secara formal sudah dibahas pada Buku 03 Bab 12 dan bentuk kurvanya dibaca pada Buku 06 Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 12 dengan pesan bahwa sasaran optimasi dapat berupa nilai batas yang hanya didekati, berbeda dari jawaban titik kritis pada Subbab A. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.7 catatan tentang nilai batas yang tidak tercapai.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan efisiensi 100 persen sebagai hasil yang tercapai, padahal nilai itu hanya limit ketika hambatan beban tak berhingga.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Aplikasi Optimasi dalam Teknik dan Desain</h2></summary>

<p><strong>Catatan:</strong> Bab ini membawa optimasi ke masalah perancangan: dimensi komponen, kapasitas wadah, dan pemilihan ukuran yang tunduk pada batas kekuatan atau kenyamanan. Bedanya dengan Bab 7 ialah adanya batas rencana yang datang dari luar matematika, misalnya tinggi maksimum meja atau lendutan yang diizinkan, sehingga pemeriksaan batas menjadi wajib.</p>

  <details>
  <summary><h3>A. Optimasi dimensi balok dengan kekuatan bahan sebagai kendala</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan dimensi penampang balok yang paling ringan atau paling murah pada kekuatan lentur yang ditetapkan, lalu menyatakan asumsi kekuatannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pernyataan kekuatan lentur balok persegi panjang sebanding lebar dikali kuadrat tinggi, yaitu b·h²</li>
    <li>Susunan fungsi bahan atau berat dari luas penampang yang harus memenuhi kekuatan itu</li>
    <li>Penyelesaian nisbah optimum h terhadap b pada luas penampang minimum</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kekuatan lentur balok berpenampang persegi panjang sebanding dengan b·h², dengan b lebar dan h tinggi penampang. Pada kekuatan yang ditetapkan, b·h² tetap sehingga bahan terhemat ketika nisbah h/b sebesar mungkin di dalam batas rencana.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tulis syarat kekuatan b·h² = K, lalu susun luas penampang A = b·h sebagai fungsi satu peubah, kemudian minimumkan A dengan turunan, misalnya K = 32 memberi b = 4 cm dan h = 8 cm untuk A = 32 cm².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: balok berkekuatan b·h² = 32 cm³ memerlukan bahan paling sedikit pada b = 4 cm dan h = 8 cm, yaitu A = 32 cm², sedangkan b = 8 cm dan h = 2 cm memberi kekuatan yang sama dengan A = 16 cm² tetapi bentuk yang jauh lebih rendah. Latihan: tentukan b dan h pada K = 54 cm³ yang meminimumkan luas penampang bila h paling banyak 9 cm.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berbatas pada penampang persegi panjang dan kekuatan lentur yang disederhanakan; penampang I dan perhitungan tegangan lengkap menjadi bahan cabang Teknik Sipil.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai pola kendala-substitusi Bab 7 dan bahan kuadrat yang dipakai sudah dibangun pada Buku 01 Bab 5. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.7 contoh kekuatan balok.</p>
  <h4>Kesalahan umum</h4>
  <p>Meminimumkan luas penampang tanpa memeriksa syarat kekuatan, sehingga balok yang dihasilkan terlalu lemah untuk bebannya.</p>

  </details>

  <details>
  <summary><h3>B. Desain kemasan dengan bahan dan batas tinggi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang kotak kemasan bervolume tetap yang paling hemat bahan sambil memenuhi batas tinggi yang ditetapkan pengiriman.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Susunan fungsi bahan kotak tertutup bervolume V, yaitu A(s) = 2s² + 4V/s</li>
    <li>Penerapan batas tinggi h ≤ H sebagai pembatas tambahan</li>
    <li>Penentuan apakah jawaban jatuh di titik kritis atau di batas tinggi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kemasan hemat bahan adalah kemasan yang luas permukaannya terkecil pada volume yang ditetapkan. Batas tinggi adalah syarat tambahan h ≤ H yang dapat memindahkan jawaban dari titik kritis ke batas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan ukuran optimum tanpa batas tinggi, lalu periksa apakah tingginya memenuhi h ≤ H, kemudian bila tidak, pakai h = H dan hitung turunannya ulang, misalnya V = 1.000 cm³ memberi sisi 10 cm dan tinggi 10 cm</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kotak bervolume 1.000 cm³ paling hemat bahan berukuran 10 × 10 × 10 cm, tetapi bila tinggi maksimum 8 cm maka ukuran terbaik menjadi 11,18 × 11,18 × 8 cm dengan bahan sekitar 608 cm². Latihan: tentukan ukuran hemat bahan untuk volume 512 cm³ bertinggi paling banyak 4 cm.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berbatas pada kotak bersisi tegak dan bahan seragam; kemasan bersisi miring, bertutup dalam, dan bergaya lipat menjadi bahan cabang Teknik Mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B Bab 7 dengan tambahan batas rencana, dan menjadi contoh baku pemeriksaan batas yang dipakai pada Bab 19. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §3.4 masalah desain kemasan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai ukuran optimum tanpa batas lalu mengabaikan batas pengiriman, sehingga rancangan tidak dapat dipakai.</p>

  </details>

  <details>
  <summary><h3>C. Ukuran talang dan saluran dengan penampang optimum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan ukuran penampang talang atau saluran yang mengalirkan air terbanyak pada bahan yang tersedia, lalu menyatakan asumsi alirannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Susunan luas penampang talang dari selembar bahan panjang tetap</li>
    <li>Pemakaian asumsi aliran yang sebanding luas penampang, bukan keliling basah</li>
    <li>Penentuan ukuran optimum beserta pemeriksaan batas panjang lembaran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penampang optimum talang adalah penampang dengan luas terbesar pada panjang bahan yang tetap. Banyaknya air yang mengalir dianggap sebanding dengan luas penampang itu, sehingga masalahnya menjadi masalah luas maksimum.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tulis keliling basah sebagai panjang bahan tetap, lalu nyatakan luas penampang sebagai fungsi satu sudut atau satu panjang, kemudian maksimumkan dengan turunan, misalnya lembaran 12 cm dilipat menjadi talang bersisi tegak memberi lebar 6 cm dan tinggi 3 cm dengan luas 18 cm².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lembaran 12 cm yang dilipat menjadi penampang persegi panjang bersisi tegak memberi luas terbesar 18 cm² pada lebar 6 cm dan tinggi 3 cm. Latihan: tentukan ukuran penampang terbesar bila lebar lembarannya 20 cm.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi aliran sebanding luas penampang hanya berlaku pada kemiringan dan kekasaran yang sama; perhitungan debit sesungguhnya memakai rumus hidraulika yang menjadi bahan cabang Teknik Sipil.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai pola luas maksimum Bab 7 Subbab A dan menjadi contoh asumsi penyederhanaan yang wajib dinyatakan pada kalimat jawaban. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.7 masalah penampang talang.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksimumkan luas penampang tanpa menyatakan asumsi aliran, sehingga hasilnya dipakai untuk menyimpulkan debit yang tidak pernah dihitung.</p>

  </details>

  <details>
  <summary><h3>D. Optimasi kekakuan dan berat pada batang penopang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan sudut penopang yang membuat gaya pada batang paling kecil, lalu menjelaskan mengapa sudut itu bukan sudut yang paling mudah dipasang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Susunan gaya batang sebagai fungsi sudut penopang terhadap mendatar</li>
    <li>Penentuan sudut yang meminimumkan gaya tarik atau tekan batang</li>
    <li>Pembandingan sudut optimum dengan batas pemasangan yang praktis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gaya pada batang penopang bergantung pada sudutnya terhadap mendatar. Sudut optimum adalah sudut yang membuat gaya batang paling kecil, dan sudut itu belum tentu dapat dipasang pada bangunan nyata.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama nyatakan komponen gaya dari keseimbangan, lalu susun besar gaya batang sebagai fungsi sudut, kemudian cari sudut yang meminimumkannya, misalnya gaya batang sebanding 1/sin θ sehingga θ = 90° memberi gaya terkecil tetapi pemasangan tegak jarang praktis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: batang penopang yang menahan beban 100 kg pada sudut 30° menerima gaya sekitar 200 kg, sedangkan pada sudut 60° gayanya sekitar 115 kg. Latihan: tentukan sudut yang membuat gaya batang paling kecil bila batas pemasangan sudutnya antara 30° dan 60°.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berbatas pada keseimbangan gaya dua dimensi dengan satu batang; rangka batang banyak titik simpul memerlukan aljabar linear dan menjadi bahan cabang Teknik Sipil.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai trigonometri dari Buku 01 Bab 15 dan pola penentuan optimum pada selang tertutup dari Bab 4. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.7 contoh gaya pada penopang.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih sudut tegak karena memberi gaya terkecil, tanpa memeriksa apakah sudut itu dapat dipasang dan apakah bahannya tersedia.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: faktor keamanan yang menggeser jawaban optimum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan faktor keamanan pada hasil optimasi dan menjelaskan akibatnya terhadap ukuran akhir yang dipilih.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengertian faktor keamanan sebagai pengali pada beban atau pembagi pada kekuatan</li>
    <li>Pergeseran ukuran optimum ketika faktor keamanan diterapkan</li>
    <li>Penyusunan kalimat kesimpulan yang menyebut ukuran akhir beserta faktor keamanannya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor keamanan adalah bilangan lebih besar dari satu yang dipakai mengalikan beban rencana atau membagi kekuatan izin. Penerapannya membuat ukuran komponen membesar dari ukuran optimum teoretis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung ukuran optimum pada beban nominal, lalu kalikan beban itu dengan faktor keamanan, kemudian hitung ulang ukuran dan sebutkan keduanya, misalnya balok dengan K = 32 cm³ pada faktor keamanan 1,5 menuntut K = 48 cm³.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: balok yang pada beban nominal cukup dengan b = 4 cm dan h = 8 cm memerlukan b = 4,62 cm dan h = 9,24 cm bila faktor keamanannya 1,5, karena K naik dari 32 menjadi 48 cm³. Latihan: tentukan ukuran balok pada faktor keamanan 2 untuk beban nominal yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berbatas pada faktor keamanan tunggal yang dikalikan pada beban; aturan keamanan bangunan yang memuat beberapa faktor sekaligus menjadi bahan cabang Teknik Sipil.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 13 dan menyiapkan Bab 19 tentang sensitivitas, karena faktor keamanan adalah salah satu parameter yang perubahannya diuji di sana. Sumber: Chiang dan Wainwright, *Fundamental Methods of Mathematical Economics* 4e, McGraw-Hill (2005), Bab 9 pengaruh parameter pada nilai optimum sebagai pola analisis sensitivitas.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan faktor keamanan pada hasil akhir luas penampang, bukan pada beban, sehingga bentuk penampangnya tidak lagi optimum.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Optimasi dengan Kendala Satu Variabel (Substitusi)</h2></summary>

<p><strong>Catatan:</strong> Bab ini merumuskan masalah optimasi berkendala secara terbuka, yaitu memaksimumkan atau meminimumkan f(x, y) dengan syarat g(x, y) = 0, lalu menyelesaikannya dengan menyatakan satu peubah dari kendala dan menyubstitusikannya. Metode ini berhasil bila kendalanya masih dapat diselesaikan terhadap salah satu peubah; bila tidak, pembaca diarahkan ke pengali Lagrange pada Bab 15.</p>

  <details>
  <summary><h3>A. Bentuk umum masalah optimasi berkendala</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan masalah optimasi berkendala dalam bentuk baku, yaitu fungsi sasaran dua peubah beserta satu persamaan kendala, dan menyebutkan daerah layaknya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penulisan bentuk baku: optimumkan f(x, y) dengan syarat g(x, y) = 0</li>
    <li>Pembedaan fungsi sasaran dari fungsi kendala pada soal cerita</li>
    <li>Penggambaran daerah layak sebagai kurva kendala, bukan sebagai bidang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Masalah optimasi berkendala adalah masalah mencari nilai terbaik f(x, y) hanya di antara pasangan (x, y) yang memenuhi g(x, y) = 0. Himpunan pasangan itu disebut kurva kendala atau daerah layak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama sebut besaran yang dioptimalkan sebagai f(x, y), lalu tulis syarat yang mengikat sebagai g(x, y) = 0, kemudian pastikan keduanya tidak tertukar, misalnya luas kotak L = x·y yang dimaksimumkan dengan kendala keliling 2x + 2y = 40.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: luas L(x, y) = x·y dengan kendala 2x + 2y = 40 mempunyai daerah layak berupa ruas garis lurus dari (20, 0) sampai (0, 20). Latihan: tuliskan bentuk baku masalah memaksimumkan volume kotak beralas persegi dengan bahan 300 cm², yaitu V(s, h) = s²h dengan kendala s² + 4sh = 300.</p>
  <h4>Batas Cakupan</h4>
  <p>Perumusan berhenti pada penulisan bentuk baku; penyelesaiannya dikerjakan pada Subbab B sampai E, sedangkan kendala yang tidak dapat diselesaikan terhadap satu peubah diserahkan ke Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Bentuk baku ini memakai bahasa Bab 1 Subbab A dan menambahkan satu persamaan pengikat, sehingga menjadi jembatan ke metode pengali Lagrange. Sumber: Chiang dan Wainwright, *Fundamental Methods of Mathematical Economics* 4e, McGraw-Hill (2005), Bab 12 bentuk umum optimasi berkendala.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar fungsi sasaran dengan fungsi kendala, sehingga yang dioptimalkan justru syarat pengikatnya.</p>

  </details>

  <details>
  <summary><h3>B. Menyatakan satu peubah dari kendala</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan persamaan kendala terhadap salah satu peubah dan memilih peubah yang paling mudah dinyatakan, sehingga fungsi sasaran berubah menjadi satu peubah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyelesaian kendala linear dan kendala kuadrat sederhana terhadap satu peubah</li>
    <li>Kriteria pemilihan peubah yang dinyatakan: kemudahan aljabar dan keabsahan tanda</li>
    <li>Contoh kendala x² + y² = 25 yang memberi y = ±√(25 − x²) beserta pemilihan cabang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menyatakan satu peubah berarti menulis y = φ(x) dari persamaan g(x, y) = 0. Fungsi φ disebut fungsi yang dinyatakan dari kendala, dan hanya berlaku pada cabang yang dipilih.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih peubah yang paling sederhana untuk dinyatakan, lalu selesaikan kendala terhadap peubah itu, kemudian tentukan cabang tanda yang sesuai dengan soal, misalnya 2x + 2y = 40 memberi y = 20 − x sedangkan x² + y² = 25 memberi y = √(25 − x²) untuk y ≥ 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kendala x² + y² = 25 dengan y ≥ 0 memberi y = √(25 − x²) sehingga fungsi sasaran f(x, y) = x + y menjadi f(x) = x + √(25 − x²). Latihan: nyatakan y dari kendala x·y = 12 untuk x > 0 dan tuliskan fungsi sasaran f(x, y) = x + y sebagai fungsi x.</p>
  <h4>Batas Cakupan</h4>
  <p>Penyelesaian kendala di sini dibatasi pada kendala yang dapat diselesaikan secara aljabar; kendala seperti x³ + y³ + xy = 4 tidak dapat diselesaikan dan menjadi contoh pembuka Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Kemampuan menyatakan peubah ini memakai manipulasi aljabar Buku 01 Bab 5 dan cabang tanda dari Buku 01 Bab 4. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.7 metode substitusi pada masalah berkendala.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan cabang tanda negatif pada akar, sehingga jawaban yang sah di kuadran lain tidak diperiksa.</p>

  </details>

  <details>
  <summary><h3>C. Menyelesaikan masalah berkendala dengan turunan satu peubah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan titik optimum masalah berkendala dengan menyubstitusikan hasil Subbab B ke fungsi sasaran, lalu memakai prosedur Bab 4 pada fungsi satu peubah yang terbentuk.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Susunan f(x) = F(x, φ(x)) sebagai fungsi sasaran satu peubah</li>
    <li>Penentuan selang x yang sah dari cabang kendala yang dipilih</li>
    <li>Penyelesaian f′(x) = 0 beserta pemeriksaan titik ujung selang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi sasaran terbatas adalah fungsi satu peubah yang diperoleh setelah kendala dipakai. Titik optimum masalah berkendala adalah titik optimum fungsi terbatas itu pada selang yang sah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama substitusikan y = φ(x) ke F, lalu tentukan selang sah x dari cabang kendala, kemudian jalankan prosedur Bab 4 pada fungsi terbatas itu, misalnya memaksimumkan f = x + y dengan x² + y² = 25 memberi f(x) = x + √(25 − x²) dan f′(x) = 0 pada x = 5/√2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memaksimumkan x + y dengan kendala x² + y² = 25 memberi x = y = 5/√2 ≈ 3,536 dan nilai terbesar 5√2 ≈ 7,071. Latihan: maksimumkan x·y dengan kendala x + y = 10 untuk x, y > 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Penyelesaian berbatas pada kendala yang sudah dinyatakan pada Subbab B; bila fungsi terbatas terlalu rumit untuk diturunkan, penyelesaian alternatif dengan pengali Lagrange dibahas pada Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menerapkan prosedur Bab 4 pada masalah berkendala dan menjadi pembanding hasil metode Lagrange pada Bab 15. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.7 langkah metode substitusi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyelesaikan f′(x) = 0 tanpa memeriksa selang sah, sehingga titik di luar cabang kendala ikut dilaporkan.</p>

  </details>

  <details>
  <summary><h3>D. Pemilihan peubah yang paling murah dinyatakan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan dua pilihan penyataan peubah pada kendala yang sama dan memilih yang memberi fungsi terbatas paling sederhana, lalu mempertanggungjawabkan pilihannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan turunan fungsi terbatas pada dua pilihan penyataan peubah</li>
    <li>Contoh kendala x²y = 8 yang lebih murah dinyatakan sebagai y = 8/x²</li>
    <li>Kriteria murah: derajat turunan, jumlah suku, dan ada tidaknya akar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pilihan murah adalah pilihan yang menghasilkan fungsi terbatas dengan turunan paling sedikit suku dan tanpa akar. Kedua pilihan selalu memberi nilai optimum yang sama, tetapi biaya hitungnya berbeda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama coba nyatakan y sebagai fungsi x, lalu coba sebaliknya, kemudian bandingkan bentuk turunannya dan pilih yang lebih sederhana, misalnya kendala x²y = 8 memberi y = 8/x² dengan turunan satu pecahan, sedangkan x = √(8/y) memuat akar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: meminimumkan x + y dengan kendala x²y = 8 memberi y = 8/x² sehingga fungsi terbatasnya x + 8/x² dengan f′(x) = 1 − 16/x³ dan titik kritis x = ∛16 ≈ 2,52. Latihan: pilih penyataan peubah yang paling murah untuk kendala x + y² = 9 pada y ≥ 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan ini hanya menyangkut biaya hitung, bukan keabsahan; kedua pilihan tetap sah selama cabang tandanya diperhatikan, dan pilihan yang keduanya rumit menjadi alasan memakai Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menegaskan bahwa metode substitusi adalah pilihan, bukan keharusan, dan menyiapkan perbandingan dengan pengali Lagrange. Sumber: Chiang dan Wainwright, *Fundamental Methods of Mathematical Economics* 4e, McGraw-Hill (2005), Bab 12 pemilihan cara substitusi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih penyataan yang menghasilkan akar lalu menghabiskan waktu menurunkan bentuk berakar, padahal pilihan lain memberi pecahan sederhana.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: kendala yang tidak dapat diselesaikan terhadap satu peubah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kendala yang tidak dapat dinyatakan sebagai y = φ(x) dengan fungsi elementer, lalu menyatakan bahwa masalahnya harus diselesaikan dengan cara lain.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh kendala x³ + y³ + xy = 4 yang tidak dapat diselesaikan secara elementer</li>
    <li>Pengenalan kendala yang hanya dapat diselesaikan secara implisit</li>
    <li>Pernyataan bahwa masalah semacam itu menjadi bahan Bab 15 dan Buku 07</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kendala tak terselesaikan secara elementer adalah persamaan g(x, y) = 0 yang tidak dapat ditulis sebagai y = φ(x) dengan fungsi elementer. Pada keadaan itu hubungan antara x dan y tetap ada, tetapi tidak dapat dinyatakan secara eksplisit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama coba selesaikan kendala terhadap tiap peubah, lalu bila keduanya gagal karena persamaannya berderajat tinggi atau bercampur, simpulkan bahwa metode substitusi tidak dapat dipakai, kemudian catat bahwa cara lain diperlukan, misalnya kendala x³ + y³ + xy = 4 gagal diselesaikan untuk y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kendala x³ + y³ + xy = 4 tidak memberi bentuk y = φ(x) yang elementer, sehingga memaksimumkan f = x + y dengan kendala itu tidak dapat dikerjakan lewat substitusi. Latihan: periksa apakah kendala x² + y² + xy = 1 dapat diselesaikan terhadap y, lalu jelaskan jawabannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengenalan kegagalan ini menghasilkan jawaban negatif, bukan penyelesaian; cara menyelesaikannya dengan pengali Lagrange menjadi isi Bab 15, dan turunan implisit yang dipakai di sana sudah dibangun pada Buku 07 Bab 1.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 14 dengan alasan mengapa Bab 15 diperlukan, dan menghubungkan kembali jalur baca ke Buku 07. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.7 catatan tentang kendala yang sukar dinyatakan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan substitusi dengan mengkuadratkan atau memangkatkan kendala, sehingga muncul akar asing dan jawaban yang tidak memenuhi kendala asal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Optimasi dengan Kendala (Pengali Lagrange)</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan pengali Lagrange sebagai cara menyelesaikan masalah berkendala tanpa harus menyatakan satu peubah dari kendalanya. Perlakuan di sini sengaja dibatasi pada kendala satu persamaan dengan dua peubah dan pada penetapan titik stasioner; penggolongan lengkap dengan matriks Hessian berkait, kendala lebih dari satu, serta penafsiran pengali sebagai harga bayangan menjadi milik Aljabar Linier Buku 18 Bab 8 yang wajib dibaca untuk pemakaian teknis.</p>

  <details>
  <summary><h3>A. Fungsi Lagrange dan syarat stasionernya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun fungsi Lagrange dari masalah berkendala dan menuliskan ketiga syarat stasioner yang harus dipenuhi bersama kendalanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Susunan fungsi Lagrange L(x, y, λ) = f(x, y) − λ(g(x, y) − c)</li>
    <li>Tiga syarat stasioner: Lx = 0, Ly = 0, dan Lλ = 0 yang mengembalikan kendala</li>
    <li>Pembacaan λ sebagai pengali, bukan sebagai peubah keputusan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi Lagrange adalah L(x, y, λ) = f(x, y) − λ(g(x, y) − c) untuk masalah dengan kendala g(x, y) = c. Pengali Lagrange ditulis λ, dan syarat stasionernya ∂L/∂x = 0, ∂L/∂y = 0, serta ∂L/∂λ = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun L dengan mengurangkan kendala yang sudah dipindah ruas, lalu turunkan L terhadap x, y, dan λ, kemudian selesaikan ketiga persamaan secara bersama, misalnya memaksimumkan x·y dengan kendala x + y = 10 memberi L = xy − λ(x + y − 10).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: L = xy − λ(x + y − 10) memberi y − λ = 0, x − λ = 0, dan x + y = 10 sehingga x = y = 5 dan λ = 5. Latihan: susun fungsi Lagrange untuk memaksimumkan x²y dengan kendala x + y = 6.</p>
  <h4>Batas Cakupan</h4>
  <p>Penyusunan berhenti pada penulisan fungsi dan syaratnya; penyelesaian sistemnya dikerjakan pada Subbab B, dan syarat cukup orde kedua dengan matriks Hessian berkait tidak dibahas di sini karena menjadi milik Buku 18 Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Fungsi Lagrange memakai turunan parsial yang dibangun pada Buku 16 Bab 2, dan menjadi alat utama Bab 15. Sumber: Chiang dan Wainwright, *Fundamental Methods of Mathematical Economics* 4e, McGraw-Hill (2005), Bab 12 fungsi Lagrange.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan L = f + λ(g − c) lalu mengubah tanda λ pada penyelesaian tanpa menyadarinya, sehingga tanda pengalinya terbalik dari yang seharusnya.</p>

  </details>

  <details>
  <summary><h3>B. Menyelesaikan sistem syarat Lagrange pada kendala linear</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan sistem tiga persamaan Lagrange pada kendala linear dengan mengeliminasi pengali, lalu memeriksa bahwa jawabannya memenuhi kendala.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Eliminasi λ dengan menyamakan dua persamaan turunan parsial</li>
    <li>Penyelesaian pasangan persamaan yang tersisa bersama kendala</li>
    <li>Pemeriksaan jawaban dengan menyubstitusikan kembali ke kendala asal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mengeliminasi pengali berarti menyatakan λ dari satu persamaan lalu menyubstitusikannya ke persamaan lain, sehingga sistem tiga persamaan menyusut menjadi dua persamaan dalam x dan y.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama nyatakan λ dari persamaan Lx = 0, lalu substitusikan ke Ly = 0 sehingga diperoleh hubungan antara x dan y, kemudian pakai kendala untuk menutup sistem, misalnya memaksimumkan x²y dengan kendala x + y = 6 memberi 2xy = x² sehingga x = 2y dan y = 2, x = 4.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: maksimum x²y dengan kendala x + y = 6 tercapai di x = 4 dan y = 2 dengan nilai 32 dan λ = 8. Latihan: minimumkan x² + y² dengan kendala x + 2y = 5.</p>
  <h4>Batas Cakupan</h4>
  <p>Penyelesaian dibatasi pada kendala linear dengan dua peubah; kendala lengkung diselesaikan pada Subbab C, dan kendala lebih dari satu diserahkan ke Buku 18 Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menjadi inti hitung Bab 15 dan memakai penyelesaian sistem persamaan linear dari Buku 01 Bab 5. Sumber: Chiang dan Wainwright, *Fundamental Methods of Mathematical Economics* 4e, McGraw-Hill (2005), Bab 12 penyelesaian syarat orde pertama.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi dua persamaan tanpa memeriksa kemungkinan pembagi nol, sehingga kasus x = 0 atau y = 0 hilang dari jawaban.</p>

  </details>

  <details>
  <summary><h3>C. Kendala lengkung dan penafsiran geometris garis singgung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan masalah berkendala lengkung dengan pengali Lagrange dan menjelaskan hasilnya secara geometris, yaitu kurva sasaran yang menyinggung kurva kendala.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyelesaian sistem Lagrange pada kendala lingkaran atau hiperbola sederhana</li>
    <li>Penafsiran geometris: gradien f sejajar gradien g di titik optimum</li>
    <li>Perbandingan hasil dengan metode substitusi Bab 14</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada titik optimum berkendala, kurva tingkat f(x, y) = k menyinggung kurva kendala g(x, y) = c. Keadaan itu setara dengan gradien f sejajar gradien g, yaitu ∇f = λ∇g.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun L dan syarat stasionernya, lalu selesaikan sistemnya dengan memanfaatkan bentuk kendala, kemudian bandingkan hasilnya dengan penyelesaian substitusi, misalnya memaksimumkan x + y dengan x² + y² = 25 memberi 1 = 2λx dan 1 = 2λy sehingga x = y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: maksimum x + y pada lingkaran x² + y² = 25 tercapai di x = y = 5/√2 ≈ 3,536 dengan nilai 5√2 ≈ 7,071 dan λ = 1/(2·3,536) ≈ 0,1414. Latihan: maksimumkan x·y dengan kendala x² + y² = 8 dan bandingkan dengan hasil substitusi.</p>
  <h4>Batas Cakupan</h4>
  <p>Penafsiran geometris di sini hanya dipakai sebagai pemeriksa; penggambaran kurva tingkat dan gradien secara lengkap menjadi bahan Buku 16 dan Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memberi verifikasi silang terhadap Bab 14 dan menyiapkan penafsiran λ pada Subbab D. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.7 penafsiran geometris pengali Lagrange.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan titik stasioner selalu titik optimum, padahal kesejajaran gradien juga terjadi pada titik minimum atau titik pelana berkendala.</p>

  </details>

  <details>
  <summary><h3>D. Makna pengali Lagrange sebagai kepekaan nilai optimum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan nilai λ sebagai perkiraan perubahan nilai optimum ketika kendala dilonggarkan sedikit, dan memakainya menjawab pertanyaan “berapa harga satu satuan tambahan”.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pernyataan bahwa λ mendekati perubahan nilai optimum per satuan perubahan kendala</li>
    <li>Penerapan pada kendala kapasitas atau anggaran yang dilonggarkan</li>
    <li>Pemeriksaan tanda λ sesuai arah pelonggaran kendala</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengali Lagrange λ mendekati laju perubahan nilai optimum f terhadap konstanta kendala c, yaitu λ ≈ Δf/Δc untuk perubahan kecil. Karena itu λ disebut harga bayangan dari kendala.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama selesaikan masalah pada nilai kendala c, lalu selesaikan lagi pada c + Δc, kemudian bandingkan selisih nilai optimumnya dengan λ pada jawaban pertama, misalnya memaksimumkan x·y dengan x + y = 10 memberi λ = 5 dan menaikkan kendala menjadi 10,2 menaikkan nilai optimum sekitar 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: maksimum x·y dengan kendala x + y = 10 adalah 25 dengan λ = 5; bila anggaran kendala naik menjadi 11, nilai optimumnya 30,25 sehingga per satuan tambahan bernilai sekitar 5,25, berdekatan dengan λ pada titik awal. Latihan: tafsirkan λ = 8 pada masalah x²y dengan kendala x + y = 6 bila kendalanya dinaikkan menjadi 6,1.</p>
  <h4>Batas Cakupan</h4>
  <p>Penafsiran ini hanya perkiraan orde pertama dan berlaku untuk perubahan kendala yang kecil; perlakuan eksak dengan teorema selubung dan pembuktian formalnya menjadi milik Buku 18 Bab 8, sedangkan penerapan ekonominya yang lengkap dibahas pada cabang ekonomi.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menjadi alasan mengapa pengali Lagrange penting di luar soal ujian, dan menyambung ke analisis sensitivitas Bab 19. Sumber: Chiang dan Wainwright, *Fundamental Methods of Mathematical Economics* 4e, McGraw-Hill (2005), Bab 12 tafsiran pengali Lagrange.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap λ sebagai nilai optimumnya sendiri, padahal λ adalah laju perubahan nilai optimum terhadap kendala dan satuannya pun berbeda.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: titik stasioner yang bukan optimum berkendala</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa solusi syarat Lagrange dapat berupa minimum, maksimum, atau bukan keduanya, dan menyatakan bahwa penggolongan itu memerlukan pemeriksaan tambahan di luar bab ini.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh kendala lingkaran dengan dua titik stasioner yang satu maksimum dan satu minimum</li>
    <li>Contoh kendala yang memberi titik stasioner bukan optimum, yaitu pada fungsi yang tidak terbatas</li>
    <li>Pernyataan bahwa penggolongan memerlukan matriks Hessian berkait dari Buku 18 Bab 8</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik stasioner berkendala adalah pasangan (x, y, λ) yang memenuhi ketiga syarat Lagrange. Titik itu baru dapat disebut optimum setelah syarat orde kedua diperiksa, dan pemeriksaan itu memakai matriks Hessian berkait.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kumpulkan seluruh titik stasioner, lalu hitung nilai f di setiap titik, kemudian bandingkan nilainya untuk memilih yang terbesar dan terkecil di antara kandidat itu, misalnya x + y pada x² + y² = 25 memberi dua titik dengan nilai 7,071 dan −7,071.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada x² + y² = 25, fungsi x + y mempunyai dua titik stasioner, yaitu (3,536; 3,536) dengan nilai 7,071 dan (−3,536; −3,536) dengan nilai −7,071, sehingga yang pertama maksimum dan yang kedua minimum. Latihan: tentukan kedua titik stasioner x·y pada x² + y² = 8 beserta jenisnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Penggolongan lengkap dengan syarat orde kedua tidak dibuktikan dan tidak dijalankan di sini; pembaca diarahkan ke Aljabar Linier Buku 18 Bab 8 untuk matriks Hessian berkait, dan ke Bab 16 buku ini untuk gambaran ekstrem dua peubah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 15 dengan menyatakan batasnya secara tegas, sehingga bab ini berfungsi sebagai jembatan dan bukan sebagai sumber prasyarat. Sumber: Nocedal dan Wright, *Numerical Optimization* 2e, Springer (2006), Bab 12 syarat orde pertama dan orde kedua pada masalah berkendala persamaan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih satu titik stasioner sebagai jawaban tanpa membandingkan nilainya dengan titik stasioner lain.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Pengantar Optimasi Multivariabel</h2></summary>

<p><strong>Catatan:</strong> Bab ini memberikan gambaran tentang apa yang berubah ketika sasaran optimasi bergantung pada dua peubah bebas: titik kritis menjadi pasangan nilai, dan pemeriksaan jenisnya memerlukan turunan parsial orde dua. Bab ini adalah jembatan, bukan sumber prasyarat: turunan parsial dibangun di Buku 16 dan penggolongan lengkap dengan matriks Hessian menjadi milik Buku 18.</p>

  <details>
  <summary><h3>A. Fungsi dua peubah dan titik kritisnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan fungsi sasaran dua peubah bebas dan menyebutkan syarat yang harus dipenuhi titik kritisnya, yaitu kedua turunan parsial sama dengan nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengertian turunan parsial sebagai turunan terhadap satu peubah dengan peubah lain dianggap tetap</li>
    <li>Syarat titik kritis dua peubah: fx = 0 dan fy = 0 secara bersama</li>
    <li>Contoh f(x, y) = x² + y² − 4x − 6y dengan titik kritis (2, 3)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan parsial fx adalah turunan f terhadap x dengan y dianggap tetap. Titik kritis fungsi dua peubah adalah pasangan (x, y) yang memenuhi fx = 0 dan fy = 0 sekaligus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama turunkan f terhadap x dengan y dianggap tetap, lalu turunkan f terhadap y dengan x dianggap tetap, kemudian selesaikan kedua persamaan itu bersama, misalnya f = x² + y² − 4x − 6y memberi fx = 2x − 4 dan fy = 2y − 6 sehingga titik kritisnya (2, 3).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + y² − 4x − 6y mempunyai titik kritis (2, 3) dengan nilai f(2, 3) = −13. Latihan: tentukan titik kritis f(x, y) = x² + 2y² + 2x − 8y.</p>
  <h4>Batas Cakupan</h4>
  <p>Penetapan titik kritis di sini memakai turunan parsial yang dibangun pada Buku 16 Bab 2; pemeriksaan jenis titiknya memerlukan matriks Hessian yang dibahas pada Buku 18 Bab 8 dan hanya digambarkan pada Subbab C di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menjadi pintu masuk bab dan memakai pola titik kritis satu peubah dari Bab 1. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.1 fungsi dua peubah dan turunan parsial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan terhadap x lalu menyelesaikan persamaannya saja tanpa menyelesaikan persamaan terhadap y, sehingga titik kritisnya belum lengkap.</p>

  </details>

  <details>
  <summary><h3>B. Pembacaan titik kritis pada peta kontur</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca letak ekstrem fungsi dua peubah dari peta konturnya, yaitu pada pusat lingkaran kontur yang tertutup atau pada titik pelana di antara dua bukit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengertian kurva kontur f(x, y) = k sebagai garis dengan nilai fungsi tetap</li>
    <li>Ciri peta kontur pada maksimum lokal, minimum lokal, dan titik pelana</li>
    <li>Contoh kontur lingkaran x² + y² yang memusat di titik minimum</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kurva kontur adalah himpunan titik dengan f(x, y) = k. Pada maksimum lokal, kontur berupa lingkaran tertutup yang mengecil menuju titik puncak; pada titik pelana, kontur berbentuk seperti dua lembah yang berhadapan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama gambar beberapa kontur pada nilai k yang berbeda, lalu amati arah mengecil atau membesarnya nilai, kemudian tentukan titik pusatnya dan bandingkan dengan hasil turunan parsial, misalnya f = x² + y² memberi kontur lingkaran berpusat di (0, 0) yang mengecil menuju nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kontur f(x, y) = x² + y² berupa lingkaran yang mengecil menuju titik (0, 0) sehingga titik itu minimum, sedangkan f(x, y) = x² − y² memberi kontur hiperbola dengan titik pelana di (0, 0). Latihan: gambarkan tiga kontur f(x, y) = x² + 4y² dan tentukan jenis titik kritisnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembacaan kontur di sini hanya dipakai sebagai gambaran; penggambaran kurva tingkat secara lengkap dan hubungannya dengan gradien menjadi bahan Buku 16 dan Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memberi cara memeriksa hasil Subbab A secara visual, dan bahan kontur yang dipakai melanjutkan pembacaan grafik Buku 02 Bab 3. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.1 peta kontur fungsi dua peubah.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan maksimum dari kontur yang membesar ke luar, padahal arah nilai itulah yang menentukan jenis titik pusatnya.</p>

  </details>

  <details>
  <summary><h3>C. Pratinjau uji turunan kedua dengan matriks Hessian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan bentuk uji turunan kedua dua peubah dan memakainya pada contoh sederhana, sambil menyatakan bahwa pembuktian serta kasus rumitnya berada di Buku 18.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Susunan turunan parsial orde dua fxx, fyy, dan fxy</li>
    <li>Penentu D = fxx·fyy − (fxy)² dan aturan tandanya</li>
    <li>Contoh f = x² + y² dengan D = 4 > 0 dan fxx > 0 yang menandakan minimum</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penentu Hessian dua peubah adalah D = fxx·fyy − (fxy)². Bila D > 0 dan fxx > 0, titik itu minimum lokal; bila D > 0 dan fxx < 0, titik itu maksimum lokal; bila D < 0, titik itu titik pelana.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung fxx, fyy, dan fxy, lalu susun D, kemudian terapkan aturan tanda pada titik kritis yang diperiksa, misalnya f = x² + y² − 4x − 6y memberi fxx = 2, fyy = 2, fxy = 0 sehingga D = 4 > 0 dan titik (2, 3) adalah minimum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + y² − 4x − 6y mempunyai D = 4 > 0 dan fxx = 2 > 0 sehingga (2, 3) minimum dengan nilai −13; sedangkan f = x² − y² memberi D = −4 < 0 sehingga (0, 0) titik pelana. Latihan: periksa jenis titik kritis f(x, y) = x² + 2y² + 2x − 8y.</p>
  <h4>Batas Cakupan</h4>
  <p>Uji ini diperkenalkan tanpa pembuktian dan tanpa kasus D = 0; pembuktian, bentuk matriks Hessian lengkap, serta kendala lebih dari satu menjadi milik Aljabar Linier Buku 18 Bab 8, dan pemakaian optimasi skala besar di Ilmu Komputer Buku 33.</p>
  <h4>Keterkaitan</h4>
  <p>Pratinjau ini menutup Bab 16 dan menjadi tanda bahwa bab ini jembatan, sebagaimana dinyatakan pada Batas Cakupan buku. Sumber: Nocedal dan Wright, *Numerical Optimization* 2e, Springer (2006), Bab 2 syarat orde kedua pada optimasi tanpa kendala.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap D > 0 selalu berarti maksimum, padahal jenisnya ditentukan juga oleh tanda fxx di titik itu.</p>

  </details>

  <details>
  <summary><h3>D. Membandingkan optimasi satu peubah dan dua peubah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan perbedaan-perbedaan pokok antara masalah optimasi satu peubah dan dua peubah, lalu menyatakan alat mana yang tetap berlaku dan mana yang tidak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan titik kritis: satu bilangan versus pasangan bilangan</li>
    <li>Alat yang tetap berlaku, yaitu penyusunan fungsi sasaran dan pemeriksaan batas</li>
    <li>Alat yang tidak dapat dipindahkan, yaitu uji turunan pertama berbasis selang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Optimasi satu peubah mencari satu bilangan x, sedangkan optimasi dua peubah mencari pasangan (x, y). Konsep maksimum lokal dan global tetap sama, tetapi cara memeriksanya berbeda karena tidak ada garis bilangan tunggal untuk diuji.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama sebut jumlah peubah keputusan, lalu tentukan alat yang sesuai dengan jumlah itu, kemudian periksa apakah daerah layaknya berupa selang atau bidang, misalnya masalah kotak bervolume tetap tetap satu peubah setelah kendala dipakai, sedangkan memilih dua ukuran bebas sekaligus menjadi masalah dua peubah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memaksimumkan x·y dengan kendala x + y = 10 dapat dikerjakan sebagai satu peubah lewat substitusi atau sebagai dua peubah lewat Lagrange, dan keduanya memberi jawaban x = y = 5. Latihan: sebutkan dua masalah pada bab ini yang tetap dapat diselesaikan sebagai satu peubah beserta alasannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan di sini hanya menyangkut pilihan alat; pembahasan tuntas optimasi dua peubah tanpa kendala menjadi bahan Buku 18, dan pembahasannya dengan kendala lebih dari satu juga menjadi milik Buku 18 Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum posisi Bab 14 sampai Bab 16 dan menegaskan jalur baca ke Buku 18 sebelum pemakaian teknisnya. Sumber: Boyd dan Vandenberghe, *Convex Optimization*, Cambridge University Press (2004), Bab 1 perbandingan masalah optimasi menurut jumlah peubah keputusan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memindahkan uji turunan pertama berbasis selang ke masalah dua peubah, padahal pada dua peubah tidak ada selang tunggal yang dapat diuji.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: titik kritis dua peubah yang tidak menghasilkan nilai ekstrem</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan contoh titik kritis dua peubah yang bukan ekstrem, yaitu titik pelana, dan menjelaskan cirinya dengan dua arah pemeriksaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh f(x, y) = x² − y² dengan titik pelana di (0, 0)</li>
    <li>Pemeriksaan dua arah: sepanjang sumbu x fungsi minimum, sepanjang sumbu y maksimum</li>
    <li>Kesimpulan bahwa satu titik dapat berperilaku berbeda menurut arah pendekatan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik pelana adalah titik kritis yang bukan maksimum maupun minimum karena fungsi naik pada satu arah dan turun pada arah lain. Namanya diambil dari bentuk pelana kuda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tetapkan titik kritisnya, lalu periksa nilai fungsi sepanjang dua garis lurus yang melewati titik itu, kemudian bandingkan hasilnya, misalnya f = x² − y² memberi minimum di sepanjang sumbu x dan maksimum di sepanjang sumbu y pada titik (0, 0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² − y² mempunyai titik pelana di (0, 0) karena f(x, 0) = x² mencapai minimum di x = 0 sedangkan f(0, y) = −y² mencapai maksimum di y = 0. Latihan: periksa titik kritis f(x, y) = xy dan sebutkan jenisnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berhenti pada pengenalan titik pelana; penggolongan umum dan bentuk permukaan di sekitar titik itu menjadi bahan Buku 18 Bab 8 serta Buku 16 Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 16 dengan contoh yang menjelaskan mengapa uji turunan kedua dua peubah memerlukan penentu D, berbeda dari uji satu peubah. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.7 titik pelana fungsi dua peubah.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan titik kritis dua peubah sebagai ekstrem hanya karena kedua turunan parsialnya nol, sehingga titik pelana dilaporkan sebagai maksimum.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Optimasi Numerik: Metode Newton dan Sekan</h2></summary>

<p><strong>Catatan:</strong> Bab ini berpindah dari penyelesaian eksak ke hampiran berulang: titik kritis yang tidak dapat diselesaikan secara aljabar dicari dengan pendekatan garis singgung (Newton) atau dengan pendekatan garis potong (sekan). Penekanannya pada susunan langkah, kriteria berhenti, dan cara mengenali kegagalan, bukan pada pembuktian laju konvergensi yang menjadi bahan analisis numerik lanjut.</p>

  <details>
  <summary><h3>A. Masalah yang menuntut penyelesaian numerik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali keadaan ketika titik kritis tidak dapat dicari secara eksak, lalu memutuskan bahwa pendekatan berulang diperlukan beserta alasannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ciri fungsi yang titik kritisnya tidak dapat dinyatakan dalam bentuk tertutup</li>
    <li>Contoh f′(x) = x⁵ − x − 1 yang akarnya tidak dapat ditulis dengan akar sederhana</li>
    <li>Pernyataan bahwa jawaban numerik selalu disertai batas ketelitian</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penyelesaian numerik adalah hampiran nilai yang dicari melalui langkah berulang sampai memenuhi batas ketelitian. Hasilnya selalu berupa nilai hampiran dengan galat yang dapat diperkirakan, bukan nilai eksak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama coba selesaikan persamaannya secara aljabar, lalu bila bentuknya tidak dapat dipecahkan dengan cara elementer, tentukan batas ketelitian yang diminta, kemudian pilih metode berulang yang sesuai, misalnya akar x⁵ − x − 1 = 0 dicari dengan batas 10⁻⁶.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: persamaan x⁵ − x − 1 = 0 tidak dapat diselesaikan dengan rumus akar sederhana, sehingga pendekatan berulang diperlukan dan jawabannya dilaporkan sebagai x ≈ 1,167304 dengan galat. Latihan: sebutkan mengapa x³ − 2x − 5 = 0 juga menuntut pendekatan serupa.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengenalan keadaan ini tidak menyelesaikan apa pun; metodenya disusun pada Subbab B sampai D, dan pembahasan galat secara formal menjadi bahan analisis numerik lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab D Bab 4 yang sudah menyebut penyelesaian tanpa bentuk tertutup, dan memakai bahan persamaan polinomial dari Buku 01 Bab 6. Sumber: Burden, Faires, dan Burden, *Numerical Analysis* 10e, Cengage (2016), Bab 2 pengantar penyelesaian persamaan tak linear.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan hasil pendekatan sebagai nilai eksak tanpa menyebutkan batas ketelitiannya, sehingga angka yang dilaporkan terkesan lebih tepat daripada kenyataannya.</p>

  </details>

  <details>
  <summary><h3>B. Metode Newton berdasarkan garis singgung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan metode Newton pada sebuah fungsi dan menyusun rumus perulangannya dari persamaan garis singgung di titik tebakan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan rumus perulangan xn+1 = xn − f(xn)/f′(xn) dari garis singgung</li>
    <li>Pengerjaan tiga langkah pertama pada contoh f(x) = x² − 2 dengan tebakan awal 1</li>
    <li>Pemeriksaan hasil dengan menghitung f(xn) pada langkah terakhir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Metode Newton memakai perulangan xn+1 = xn − f(xn)/f′(xn), yaitu titik potong garis singgung di xn dengan sumbu x. Metode ini dipakai mencari titik kritis dengan menerapkannya pada f′.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tetapkan tebakan awal x₀, lalu hitung f(xn) dan f′(xn), kemudian susun xn+1 dengan rumus perulangan dan ulangi sampai selisih dua langkah kecil, misalnya f(x) = x² − 2 memberi x₁ = 1,5 dan x₂ ≈ 1,4167.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mencari akar f(x) = x² − 2 dari x₀ = 1 memberi x₁ = 1,5, x₂ ≈ 1,41667, dan x₃ ≈ 1,41422 yang sudah dekat √2 ≈ 1,414214. Latihan: jalankan tiga langkah metode Newton untuk f(x) = x³ − 2 dari x₀ = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Metode ini dipakai sebagai alat hitung tanpa pembahasan laju konvergensinya; bukti konvergensi kuadratik dan penanganan akar berganda menjadi bahan Burden Bab 2.4 yang tidak disalin di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai aturan turunan dari Buku 04 Bab 2 dan garis singgung dari Buku 04 Bab 4, lalu hasilnya dipakai Subbab C sampai E. Sumber: Burden, Faires, dan Burden, *Numerical Analysis* 10e, Cengage (2016), Bab 2.3 metode Newton.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membagi dengan f′(xn) sehingga perulangannya berhenti di nilai yang sama, atau memakai f alih-alih f′ pada pembaginya.</p>

  </details>

  <details>
  <summary><h3>C. Metode sekan sebagai pengganti turunan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan metode sekan pada fungsi yang turunannya mahal atau tidak tersedia, dan menjelaskan perbedaannya dengan metode Newton.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus perulangan sekan xn+1 = xn − f(xn)(xn − xn−1)/(f(xn) − f(xn−1))</li>
    <li>Kebutuhan dua tebakan awal, berbeda dari Newton yang cukup satu</li>
    <li>Pengerjaan pada contoh yang sama dengan Subbab B agar dapat dibandingkan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Metode sekan menghampiri turunan dengan hasil bagi beda hingga antara dua titik terakhir, sehingga tidak memerlukan f′. Rumusnya memakai dua nilai awal x₀ dan x₁.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tetapkan dua tebakan awal, lalu hitung f di keduanya, kemudian susun xn+1 dengan rumus sekan dan ulangi, misalnya f(x) = x² − 2 dari x₀ = 1 dan x₁ = 2 memberi x₂ ≈ 1,3333.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: akar f(x) = x² − 2 dari x₀ = 1 dan x₁ = 2 memberi x₂ ≈ 1,33333, x₃ ≈ 1,40000, dan x₄ ≈ 1,41463, lebih lambat daripada Newton tetapi tanpa memerlukan turunan. Latihan: jalankan dua langkah metode sekan untuk f(x) = x³ − 2 dari x₀ = 1 dan x₁ = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan laju kedua metode hanya disebut secara kualitatif; orde konvergensi 1,618 pada sekan dan 2 pada Newton tidak dibuktikan di sini dan menjadi bahan Burden Bab 2.4.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memberi alternatif ketika f′ sukar dihitung, melanjutkan Subbab B dan memakai hasil bagi beda hingga dari Buku 01 Bab 23. Sumber: Burden, Faires, dan Burden, *Numerical Analysis* 10e, Cengage (2016), Bab 2.3 metode sekan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai satu tebakan awal saja pada metode sekan sehingga rumusnya tidak dapat dijalankan, atau menukar urutan pengurangan pada pembilang sehingga tandanya terbalik.</p>

  </details>

  <details>
  <summary><h3>D. Kriteria berhenti dan tafsiran galat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan kriteria berhenti sebuah perulangan dan melaporkan hasil hampiran beserta galat yang menyertainya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga kriteria berhenti: selisih dua langkah, besar f(xn), dan jumlah langkah maksimum</li>
    <li>Hubungan selisih dua langkah dengan galat sebenarnya yang tidak diketahui</li>
    <li>Penulisan hasil akhir beserta batas ketelitiannya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria berhenti adalah syarat yang dipakai menghentikan perulangan, misalnya |xn+1 − xn| < ε dengan ε batas ketelitian. Selisih dua langkah itu bukan galat sebenarnya, melainkan perkiraan galat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tetapkan ε dan jumlah langkah maksimum, lalu jalankan perulangan sampai salah satu syarat terpenuhi, kemudian laporkan hasil bersama banyaknya langkah, misalnya mencari akar x² − 2 dengan ε = 10⁻⁶ berhenti setelah empat langkah pada x ≈ 1,414214.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada pencarian akar x² − 2 dengan ε = 10⁻⁶, perulangan berhenti di x₄ ≈ 1,414214 dengan selisih langkah terakhir sekitar 4 × 10⁻⁷, dan galat terhadap √2 hanya sekitar 3 × 10⁻⁷. Latihan: tentukan banyaknya langkah yang diperlukan bila ε = 10⁻³ pada soal yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan galat dibatasi pada perkiraan praktis; batas galat yang dibuktikan secara formal dan analisis orde konvergensi menjadi bahan analisis numerik lanjut, sedangkan galat pembulatan pada hitungan desimal dibahas pada Buku 08 Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup rangkaian metode Subbab B dan C dengan syarat praktis yang dipakai pada setiap perhitungan berulang, termasuk metode gradien Bab 18. Sumber: Nocedal dan Wright, *Numerical Optimization* 2e, Springer (2006), Bab 3 kriteria berhenti pada algoritme iteratif.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghentikan perulangan karena dua langkah berturut-turut sama padahal fungsinya belum mendekati nol, sehingga kegagalan metode dilaporkan sebagai keberhasilan.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: kegagalan metode Newton pada turunan nol dan tebakan jauh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali dua penyebab kegagalan metode Newton, yaitu f′(xn) = 0 dan tebakan awal yang terlalu jauh, lalu menyatakan tindakan yang harus diambil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kegagalan berupa pembagian oleh nol ketika f′(xn) = 0</li>
    <li>Contoh f(x) = x³ − 2x + 1 dari tebakan 1 yang berakhir di titik kritis f′</li>
    <li>Tindakan: ganti tebakan awal atau beralih ke metode yang lebih aman</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kegagalan metode Newton terjadi ketika f′(xn) = 0 sehingga pembaginya nol, atau ketika perulangannya berayun jauh dari akar karena tebakan awal tidak cukup dekat. Metode ini tidak dijamin konvergen untuk sembarang tebakan awal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa f′ di sekitar tebakan awal, lalu bila ada titik dengan f′ = 0 di dekatnya pilih tebakan lain, kemudian pantau nilai f(xn) pada setiap langkah dan hentikan bila nilainya membesar, misalnya f(x) = x³ − 2x + 1 dari x₀ = 1 memberi f′(1) = 1 sehingga aman, tetapi dari x₀ = 0,577 hampir gagal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = x³ − 2x + 1 mempunyai akar dekat 1,618; tebakan awal 1 memberi deretan yang konvergen, sedangkan tebakan awal 0,577 membuat f′ hampir nol sehingga langkahnya melompat jauh. Latihan: jelaskan mengapa tebakan awal 0 pada f(x) = x³ − 3x gagal dipakai pada metode Newton.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berhenti pada pengenalan dua penyebab kegagalan; syarat cukup konvergensi dan metode yang dijamin konvergen seperti bagi dua menjadi bahan Burden Bab 2.1 dan Bab 2.4.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 17 dan memberi alasan mengapa Bab 18 memakai metode yang berbeda, yaitu metode gradien yang tidak memerlukan turunan kedua. Sumber: Burden, Faires, dan Burden, *Numerical Analysis* 10e, Cengage (2016), Bab 2.3 kasus kegagalan metode Newton.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai hasil perulangan yang berayun sebagai jawaban, padahal nilainya belum menuju akar dan selisih dua langkahnya hanya kebetulan kecil.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Optimasi Numerik: Metode Gradien</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan cara mencari nilai terbaik dengan bergerak ke arah turun atau naik yang paling curam, yaitu metode gradien. Perlakuan di sini berupa pratinjau: rumus langkah, pemilihan besar langkah, dan kondisi penghentian dibahas sampai dapat dijalankan dengan tangan; analisis konvergensi, pemilihan laju belajar yang adaptif, dan penerapan pada jaringan syaraf menjadi milik Ilmu Komputer Buku 33 Bab 19.</p>

  <details>
  <summary><h3>A. Gagasan langkah menurun berdasarkan tanda turunan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan logika metode gradien, yaitu bergerak ke arah yang menurunkan nilai fungsi, beserta aturan tanda yang dipakai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan tanda: bila f′ > 0 bergerak ke kiri, bila f′ < 0 bergerak ke kanan</li>
    <li>Rumus langkah xn+1 = xn − α f′(xn) dengan α besar langkah</li>
    <li>Penerapan tiga langkah pada f(x) = x² dengan α = 0,1 dari x₀ = 4</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Metode gradien menurun memakai perulangan xn+1 = xn − α f′(xn), dengan α > 0 disebut laju belajar atau besar langkah. Pada fungsi dua peubah, f′ diganti gradien ∇f.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tetapkan titik awal dan besar langkah, lalu hitung f′ di titik itu, kemudian terapkan rumus langkah dan ulangi sampai perubahan nilai fungsi kecil, misalnya f(x) = x² memberi f′(x) = 2x sehingga dengan α = 0,1 dari x₀ = 4 diperoleh x₁ = 3,2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = x² dengan α = 0,1 dari x₀ = 4 memberi x₁ = 3,2, x₂ = 2,56, dan x₃ = 2,048, sehingga nilainya mengecil menuju nol. Latihan: jalankan tiga langkah pada f(x) = x² dari x₀ = 2 dengan α = 0,25.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus langkah di sini berlaku untuk fungsi satu peubah; bentuk dua peubah hanya disebut, dan penerapan berskala besar dengan data banyak menjadi bahan Ilmu Komputer Buku 33.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan gagasan uji turunan pertama Bab 2 sebagai penentu arah gerak, dan menyiapkan Subbab B sampai E. Sumber: Nocedal dan Wright, *Numerical Optimization* 2e, Springer (2006), Bab 3 metode penurunan tercuram.</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik tanda langkah sehingga gerakannya justru menaikkan nilai fungsi, misalnya memakai xn+1 = xn + αf′(xn) pada pencarian minimum.</p>

  </details>

  <details>
  <summary><h3>B. Pengaruh besar langkah terhadap gerak perulangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan beberapa nilai besar langkah pada fungsi yang sama dan menjelaskan akibat besar langkah terlalu kecil, tepat, dan terlalu besar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh α = 0,1 yang menurun perlahan tetapi pasti</li>
    <li>Contoh α = 1 pada f(x) = x² yang berayun antara dua nilai</li>
    <li>Contoh α = 1,1 yang menjauh dari titik minimum</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Besar langkah adalah bilangan α pada rumus perulangan. Nilai α yang terlalu kecil membuat perulangan lambat, nilai yang terlalu besar membuatnya berayun atau menjauh, dan nilai yang tepat membuatnya menurun cepat menuju titik minimum.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih beberapa nilai α, lalu jalankan perulangan tiga langkah untuk tiap nilai, kemudian bandingkan deret hasilnya, misalnya f(x) = x² dari x₀ = 4 memberi deret menurun pada α = 0,1, berayun 4 dan −4 pada α = 1, dan makin besar pada α = 1,1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada f(x) = x² dari x₀ = 4, α = 1 menghasilkan 4, −4, 4, −4 yang tidak pernah menuju nol, sedangkan α = 1,1 menghasilkan 4, −4,8, 5,76 yang makin besar. Latihan: tentukan nilai α terbesar pada f(x) = x² dari x₀ = 4 yang masih membuat perulangannya menuju nol.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan batas α di sini hanya dicoba secara berangka; penurunan syarat batas α secara analitis dan pemilihan α adaptif menjadi bahan Ilmu Komputer Buku 33 Bab 19.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menunjukkan bahwa metode gradien tidak otomatis berhasil, pesan yang sama seperti kegagalan Newton pada Bab 17 Subbab E. Sumber: Boyd dan Vandenberghe, *Convex Optimization*, Cambridge University Press (2004), Bab 9 pemilihan besar langkah pada metode gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan besar langkah untuk mempercepat perulangan tanpa memeriksa hasilnya, sehingga perulangannya menjauh dari jawaban.</p>

  </details>

  <details>
  <summary><h3>C. Metode gradien pada fungsi dua peubah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan satu langkah metode gradien pada fungsi dua peubah dengan menggerakkan kedua koordinat sekaligus menurut komponen gradiennya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penulisan langkah vektor (x, y) menjadi (x − α fx, y − α fy)</li>
    <li>Pengerjaan dua langkah pada f(x, y) = x² + y² dari titik (3, 4)</li>
    <li>Pembacaan arah gerak sebagai tegak lurus garis kontur</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gradien fungsi dua peubah adalah vektor (fx, fy). Metode gradien menurun memakai perulangan (x, y) menjadi (x − α fx, y − α fy), sehingga kedua koordinat bergerak sekaligus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung fx dan fy di titik berjalan, lalu susun titik baru dengan mengurangkan α kali komponen gradien, kemudian ulangi, misalnya f = x² + y² dari (3, 4) dengan α = 0,1 memberi (3 − 0,6; 4 − 0,8) = (2,4; 3,2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + y² dari (3, 4) dengan α = 0,1 memberi (2,4; 3,2) lalu (1,92; 2,56), dan panjang gradien awalnya 10 karena √(6² + 8²) = 10. Latihan: jalankan dua langkah metode gradien pada f(x, y) = x² + 4y² dari titik (2, 1) dengan α = 0,1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berhenti pada dua langkah tangan; penggolongan titik kritis dua peubah tetap memakai pratinjau Bab 16 dan pembahasan tuntasnya menjadi milik Buku 18 Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memperluas Subbab A ke dua peubah dan memakai turunan parsial yang dibangun pada Buku 16 Bab 2. Sumber: Nocedal dan Wright, *Numerical Optimization* 2e, Springer (2006), Bab 3 metode gradien pada beberapa peubah.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggerakkan hanya satu koordinat per langkah, sehingga perulangannya tidak mengikuti arah gradien yang sebenarnya.</p>

  </details>

  <details>
  <summary><h3>D. Kondisi penghentian dan pemantauan penurunan nilai</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan kapan perulangan gradien dihentikan dengan memantau penurunan nilai fungsi dan besar gradien, lalu melaporkan hasilnya dengan jujur.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga penanda berhenti: besar gradien, penurunan nilai fungsi, dan jumlah langkah</li>
    <li>Pencatatan nilai fungsi setiap langkah sebagai bukti penurunan</li>
    <li>Pelaporan hasil beserta banyaknya langkah dan sisa besar gradien</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kondisi penghentian metode gradien adalah syarat yang dipakai mengakhiri perulangan, misalnya |f′| < ε atau selisih nilai fungsi antar-langkah < ε. Sisa besar gradien menunjukkan seberapa dekat titik berjalan ke titik kritis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan ε, lalu catat besar gradien dan nilai fungsi setiap langkah, kemudian hentikan bila salah satu syarat terpenuhi, misalnya f(x) = x² dengan α = 0,5 dari x₀ = 4 memberi |f′| berturut-turut 8; 4; 2; 1 sehingga syarat |f′| < 0,5 terpenuhi pada langkah keempat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = x² dengan α = 0,5 dari x₀ = 4 memberi deret 4 → 0 → 0 sehingga berhenti pada langkah kedua dengan sisa besar gradien nol. Latihan: tentukan langkah berhenti bila ε = 0,1 pada f(x) = x² dengan α = 0,25 dari x₀ = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan kondisi berhenti di sini bersifat praktis; syarat yang menjamin galat akhir terbatas dan analisis laju penurunannya menjadi bahan Ilmu Komputer Buku 33 Bab 19.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai gagasan kriteria berhenti Bab 17 Subbab D dan menutup rangkaian metode numerik pada buku ini. Sumber: Burden, Faires, dan Burden, *Numerical Analysis* 10e, Cengage (2016), Bab 2.4 kriteria penghentian dan tafsiran galat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghentikan perulangan setelah jumlah langkah tetap tanpa memeriksa besar gradien, sehingga titik yang dilaporkan belum tentu dekat ke titik kritis.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: perulangan yang berhenti di titik pelana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa metode gradien dapat berhenti di titik pelana karena gradiennya nol di sana, lalu menjelaskan mengapa hal itu terjadi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh f(x, y) = x² − y² yang gradiennya nol di (0, 0) padahal titik itu bukan optimum</li>
    <li>Pergerakan sepanjang arah yang justru menaikkan nilai fungsi</li>
    <li>Kesimpulan bahwa gradien nol hanya syarat perlu, bukan syarat cukup</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik pelana adalah titik dengan gradien nol yang bukan maksimum maupun minimum. Metode gradien berhenti di titik semacam itu karena tidak ada arah menurun yang terdeteksi, walaupun nilainya bukan nilai terbaik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa besar gradien di titik berhenti, lalu bila nol periksa jenis titiknya dengan uji turunan kedua, kemudian bila ternyata titik pelana ubah titik awal, misalnya f(x, y) = x² − y² dari (0,1; 0,1) bergerak menjauh dari sumbu y tetapi tetap mendekati titik pelana pada arah x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² − y² mempunyai gradien nol di (0, 0) sehingga perulangan berhenti di sana, padahal titik itu bukan optimum karena nilainya dapat dibesarkan dengan menambah y. Latihan: jelaskan mengapa titik awal (0, 0) pada fungsi itu membuat metode gradien berhenti seketika.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berhenti pada pengenalan keadaan berhenti palsu; penggolongan titik kritis secara lengkap dan teknik keluar dari titik pelana menjadi bahan Ilmu Komputer Buku 33 serta Buku 18 Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 18 dan menyatukan pesan Bab 16 Subbab E dengan metode numerik, yaitu gradien nol belum tentu optimum. Sumber: Boyd dan Vandenberghe, *Convex Optimization*, Cambridge University Press (2004), Bab 4 syarat titik stasioner dan perangkap titik pelana.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan titik berhenti metode gradien sebagai jawaban akhir hanya karena gradiennya nol, tanpa memeriksa jenis titiknya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Kasus Batas dan Analisis Sensitivitas</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguji ketahanan jawaban optimasi: seberapa besar jawaban berubah ketika parameter model bergeser, kapan jawaban berpindah dari titik kritis ke batas, dan kapan jawaban tidak ada sama sekali. Alat yang dipakai tetap turunan; analisis statistik atas ketidakpastian parameter tidak dibahas dan menjadi bahan cabang Statistika.</p>

  <details>
  <summary><h3>A. Analisis sensitivitas dengan menurunkan jawaban terhadap parameter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung seberapa cepat jawaban optimum berubah ketika satu parameter model berubah, dengan menurunkan titik optimum terhadap parameter itu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penulisan titik optimum sebagai fungsi parameter, misalnya x*(k) untuk kendala bertanda k</li>
    <li>Penurunan x*(k) terhadap k sebagai ukuran kepekaan</li>
    <li>Penerapan pada biaya bahan dan pada kendala keliling</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Analisis sensitivitas adalah pemeriksaan perubahan jawaban optimum ketika parameter model bergeser. Kepekaannya diukur oleh turunan titik optimum terhadap parameter, ditulis dx*/dk.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tulis titik optimum sebagai fungsi parameter, lalu turunkan terhadap parameter, kemudian hitung nilainya pada parameter yang berlaku, misalnya meminimumkan A = 2s² + 4V/s memberi s* = V^{1/3} sehingga ds*/dV = (1/3)V^{−2/3}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada kemasan bervolume V, titik optimum s* = V^{1/3}; bila V = 1.000 cm³ maka s* = 10 cm dan kenaikan volume sebesar 1 cm³ hanya menaikkan s* sekitar 0,033 cm. Latihan: hitung kepekaan s* terhadap V pada V = 512 cm³.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berbatas pada satu parameter dan fungsi sederhana; kepekaan terhadap beberapa parameter sekaligus dengan matriks dan analisis statistik atas ketidakpastian menjadi bahan cabang Statistika dan Buku 18 Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai pengali Lagrange Bab 15 Subbab D sebagai pembanding, dan menjadi alat utama pada Bab 19. Sumber: Chiang dan Wainwright, *Fundamental Methods of Mathematical Economics* 4e, McGraw-Hill (2005), Bab 9 analisis statika komparatif.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan model tidak sensitif karena nilainya hanya berubah sedikit, tanpa menghitung turunannya pada parameter yang sebenarnya berubah.</p>

  </details>

  <details>
  <summary><h3>B. Pergeseran jawaban dari titik kritis ke batas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan nilai parameter ambang tempat jawaban berpindah dari titik kritis interior ke batas, lalu menyebutkan ambang itu secara eksplisit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh batas tinggi kemasan yang mulai aktif pada nilai H tertentu</li>
    <li>Penentuan ambang H tempat jawaban berpindah</li>
    <li>Pernyataan kesimpulan yang menyebut dua daerah perilaku</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai parameter ambang adalah nilai parameter tempat jawaban optimum berpindah jenis, misalnya dari titik kritis interior ke batas. Di bawah ambang, jawaban interior; di atas ambang, jawaban di batas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama cari jawaban tanpa batas sebagai fungsi parameter, lalu cari nilai parameter yang membuat jawaban itu tepat menyentuh batas, kemudian bandingkan dengan nilai di batas untuk parameter di atasnya, misalnya kemasan 1.000 cm³ memberi tinggi 10 cm sehingga ambangnya H = 10 cm.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada kemasan bervolume 1.000 cm³, batas tinggi H mulai aktif pada H = 10 cm; untuk H ≥ 10 cm jawabannya interior dengan s ≈ 10 cm, sedangkan untuk H < 10 cm jawabannya di batas dengan s = √(250/H). Latihan: tentukan ambang batas tinggi untuk volume 512 cm³.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berbatas pada satu batas sederhana; kasus beberapa batas yang aktif bersamaan memerlukan syarat komplementer yang menjadi bahan Buku 18 Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menghubungkan pemeriksaan batas pada Bab 7, Bab 9, dan Bab 13 menjadi satu kerangka analisis. Sumber: Nocedal dan Wright, *Numerical Optimization* 2e, Springer (2006), Bab 12 kendala aktif dan pengaruhnya pada penyelesaian.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan jawaban di batas sebagai jawaban interior, sehingga pembaca tidak mengetahui bahwa kendalanya aktif.</p>

  </details>

  <details>
  <summary><h3>C. Jawaban yang tidak ada dan daerah layak kosong</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan keadaan ketika masalah optimasi tidak mempunyai jawaban, membedakan sebabnya, dan menyatakan kesimpulan yang tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga sebab: daerah layak kosong, fungsi tak terbatas, dan nilai terbaik tidak tercapai</li>
    <li>Contoh tabung bervolume besar dengan bahan terbatas</li>
    <li>Pernyataan kesimpulan yang menyebut sebab, bukan hanya ketiadaan jawaban</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Masalah tanpa jawaban adalah masalah yang tidak mempunyai titik optimum pada daerah layaknya. Sebabnya dapat berupa daerah layak kosong, fungsi yang membesar tanpa batas di dalam daerah layak, atau nilai terbaik yang hanya didekati.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa apakah ada titik yang memenuhi semua kendala, lalu periksa batas nilai fungsi di daerah layak, kemudian nyatakan sebab ketiadaan jawaban, misalnya tabung bervolume 10.000 cm³ dengan bahan paling banyak 500 cm² tidak mungkin dibuat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tabung bervolume 10.000 cm³ memerlukan bahan paling sedikit sekitar 2.400 cm² pada keadaan optimum, sehingga batas bahan 500 cm² membuat daerah layaknya kosong. Latihan: periksa apakah kotak bervolume 1.000 cm³ dengan bahan paling banyak 400 cm² dapat dibuat.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan dibatasi pada penandaan tiga sebab; perlakuan formal daerah layak sebagai himpunan penyelesaian sistem pertidaksamaan menjadi bahan Buku 01 Bab 2 dan Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup rangkaian pemeriksaan atas jawaban, dan menjadi pemeriksaan pertama yang harus dijalankan sebelum optimasi dimulai. Sumber: Boyd dan Vandenberghe, *Convex Optimization*, Cambridge University Press (2004), Bab 4 daerah layak kosong dan ketakterbatasan masalah.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan jawaban dari titik kritis walaupun tidak ada titik yang memenuhi semua kendala, sehingga jawaban itu tidak dapat dilaksanakan.</p>

  </details>

  <details>
  <summary><h3>D. Ketahanan hasil terhadap galat pembulatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa jawaban optimasi dapat kehilangan ketelitian karena pembulatan, dan memeriksa ketahanannya dengan mengubah angka masukan sedikit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan perilaku fungsi di dekat titik optimum yang umumnya datar</li>
    <li>Contoh fungsi kuadrat yang nilainya berubah sangat sedikit di sekitar puncak</li>
    <li>Pemeriksaan ketahanan dengan mengubah masukan sebesar satu persen</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketahanan hasil adalah sifat jawaban yang tidak berubah banyak ketika masukan berubah sedikit. Fungsi yang datar di dekat titik optimum menghasilkan nilai optimum yang tahan, tetapi titik optimumnya sendiri dapat bergeser cukup jauh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama ubah satu angka masukan sebesar satu persen, lalu hitung ulang jawaban, kemudian bandingkan kedua hasilnya, misalnya laba maksimum pada model permintaan linear berubah kurang dari satu persen ketika biaya per unit naik satu persen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada π(q) = −0,5q² + 17q − 10, kenaikan biaya per unit dari 3 menjadi 3,03 menggeser q optimum dari 17 menjadi 16,985 dan menurunkan laba maksimum hanya sekitar 0,255. Latihan: periksa ketahanan q optimum bila biaya per unit turun satu persen.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berbatas pada pemeriksaan berangka; analisis galat yang dibuktikan dan galat pembulatan pada hitungan desimal menjadi bahan Buku 08 Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menghubungkan optimasi dengan pembahasan galat Buku 08 dan menutup pemeriksaan ketahanan Bab 19. Sumber: Burden, Faires, dan Burden, *Numerical Analysis* 10e, Cengage (2016), Bab 1.2 galat pembulatan dan kepekaan hasil.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan jawaban tidak tahan karena nilai fungsinya berubah, padahal yang penting ialah besar perubahannya dibandingkan dengan besar perubahan masukan.</p>

  </details>

  <details>
  <summary><h3>E. Laporan sensitivitas: menyusun kesimpulan yang dapat diperiksa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun laporan singkat hasil analisis sensitivitas yang memuat parameter yang diuji, besar pergeseran, dan kesimpulan tindakan yang disarankan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Susunan laporan tiga bagian: parameter yang diuji, hasil pergeseran, dan tindakan</li>
    <li>Contoh laporan pada model keuntungan Bab 9 dan model kemasan Bab 13</li>
    <li>Pemeriksaan bahwa setiap angka pada laporan dapat ditelusuri ke perhitungan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laporan sensitivitas adalah catatan hasil pengujian parameter yang menyebut nilai awal, nilai uji, jawaban pada kedua keadaan, dan kesimpulan yang diambil dari perbandingan itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tetapkan parameter yang diuji beserta rentangnya, lalu catat jawaban pada setiap nilai uji, kemudian susun kesimpulan berupa tindakan yang masih aman, misalnya biaya per unit boleh naik sampai 4 sebelum laba puncak turun di bawah batas rencana.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada π(q) = −0,5q² + (20 − c)q − 10 dengan c biaya per unit, q optimum = 10 − c/2 sehingga kenaikan c sebesar 1 menurunkan q optimum 0,5 unit dan laba maksimum sekitar 0,25. Latihan: susun laporan sensitivitas untuk kemasan bervolume tetap terhadap perubahan volume sebesar lima persen.</p>
  <h4>Batas Cakupan</h4>
  <p>Laporan di sini bersifat kualitatif dan berangka sederhana; penyajian statistik dan selang kepercayaan atas ketidakpastian parameter menjadi bahan cabang Statistika.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 19 dan menyiapkan laporan studi kasus terpadu pada Bab 20. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §3.4 penafsiran hasil optimasi pada konteks terapan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan kesimpulan tindakan tanpa menyebut angka parameter yang diuji, sehingga kesimpulannya tidak dapat diperiksa ulang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Verifikasi, Kesalahan Umum, dan Studi Kasus Terpadu</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyatukan seluruh alat buku dalam satu prosedur pemeriksaan jawaban, yaitu memeriksa daerah layak, memeriksa jenis titik, memeriksa kewajaran satuan, dan memeriksa ketahanan hasil. Penutupnya satu studi kasus terpadu yang menuntut tiga alat sekaligus: prosedur selang tertutup, optimasi berkendala, dan analisis sensitivitas.</p>

  <details>
  <summary><h3>A. Empat pemeriksaan wajib atas setiap jawaban optimasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan empat pemeriksaan berurutan atas sebuah jawaban optimasi dan menyatakan lulus atau tidaknya jawaban itu pada tiap pemeriksaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan daerah layak: apakah titik jawaban memenuhi semua kendala</li>
    <li>Pemeriksaan jenis titik: apakah benar maksimum atau minimum menurut uji yang dipakai</li>
    <li>Pemeriksaan satuan dan kewajaran: apakah besaran dan tandanya masuk akal secara fisis</li>
    <li>Pemeriksaan ketahanan: apakah jawaban bertahan ketika parameter diubah sedikit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi jawaban adalah rangkaian pemeriksaan yang dijalankan setelah sebuah jawaban diperoleh, dengan tujuan menemukan kesalahan sebelum jawaban itu dilaporkan. Empat pemeriksaan pada subbab ini bersifat berurutan dan seluruhnya wajib.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama masukkan titik jawaban ke semua kendala, lalu periksa jenisnya dengan uji turunan yang sesuai, kemudian periksa satuan dan tanda hasilnya, dan terakhir ulangi perhitungan dengan parameter yang digeser sedikit, misalnya jawaban q = 17 pada model Bab 9 lulus keempat pemeriksaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jawaban q = 17 pada π(q) = −0,5q² + 17q − 10 lulus pemeriksaan daerah layak bila kapasitas mencukupi, lulus pemeriksaan jenis karena π″ = −1 < 0, lulus pemeriksaan satuan karena q bersatuan unit, dan lulus pemeriksaan ketahanan karena pergeseran biaya satu persen hanya menggeser q sekitar 0,015 unit. Latihan: jalankan keempat pemeriksaan pada jawaban x = 2 untuk f(x) = x + 4/x.</p>
  <h4>Batas Cakupan</h4>
  <p>Prosedur ini hanya memeriksa jawaban yang sudah diperoleh; ia tidak dapat memperbaiki kesalahan pemodelan, dan pemeriksaan statistik atas ketidakpastian parameter tidak termasuk di dalamnya karena menjadi bahan cabang Statistika.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum alat Bab 1 sampai Bab 19 dan menjadi daftar periksa yang dipakai pada seluruh buku, termasuk studi kasus Subbab E. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.7 pemeriksaan kewajaran jawaban.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa satuan lalu melaporkan jawaban sebagai benar, padahal jenis titiknya belum diperiksa dan dapat saja berupa titik belok.</p>

  </details>

  <details>
  <summary><h3>B. Galeri kesalahan pemodelan yang paling sering terjadi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali lima kesalahan pemodelan yang khas beserta tanda-tandanya, lalu memperbaikinya sebelum perhitungan dimulai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi sasaran masih memuat dua peubah karena kendala belum dipakai</li>
    <li>Kendala ditulis sebagai fungsi sasaran sehingga yang dioptimalkan justru syaratnya</li>
    <li>Selang daerah layak terlalu lebar sehingga memuat ukuran yang tidak mungkin</li>
    <li>Satuan tercampur antara sentimeter dan meter dalam satu fungsi</li>
    <li>Tanda pertidaksamaan terbalik ketika kendala dipindah ruas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan pemodelan adalah kesalahan yang terjadi sebelum turunan dihitung, yaitu pada penyusunan fungsi sasaran, kendala, atau daerah layak. Kesalahan semacam ini tidak dapat tertangkap oleh uji turunan karena perhitungannya sendiri benar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa jumlah peubah pada fungsi sasaran, lalu periksa kedudukan kendala, kemudian periksa satuan seluruh suku, dan terakhir periksa tanda pertidaksamaan, misalnya L(x) = x(20 − x) sudah satu peubah dan bersatuan cm².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menuliskan L(x, y) = xy tanpa memakai kendala 2x + 2y = 40 adalah kesalahan jenis pertama, dan menuliskan A(r) = πr² + 2000/r dengan satuan campuran cm² dan cm adalah kesalahan jenis keempat. Latihan: periksa model V(x) = x(12 − 2x)² dan sebutkan kesalahan yang mungkin muncul bila batas 0 ≤ x ≤ 6 tidak ditulis.</p>
  <h4>Batas Cakupan</h4>
  <p>Galeri ini memuat kesalahan pemodelan saja; kesalahan aturan turunan sudah dibahas pada Buku 04 Bab 17 dan tidak diulang di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Galeri ini melanjutkan peringatan pada Bab 1 Subbab A dan Bab 7 Subbab E, dan menjadi bahan pemeriksaan pertama pada studi kasus Subbab E. Sumber: Chiang dan Wainwright, *Fundamental Methods of Mathematical Economics* 4e, McGraw-Hill (2005), Bab 9 pemeriksaan model sebelum optimasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Membetulkan hasil hitung tanpa memeriksa modelnya, padahal kesalahannya berasal dari pemodelan sehingga jawaban yang dirapikan tetap salah.</p>

  </details>

  <details>
  <summary><h3>C. Memilih alat: selang tertutup, substitusi, atau Lagrange</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih alat penyelesaian yang tepat untuk sebuah masalah berdasarkan bentuk kendalanya, lalu mempertanggungjawabkan pilihan itu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Patokan pemilihan: ada tidaknya kendala, dapat tidaknya kendala diselesaikan, dan bentuk daerah layak</li>
    <li>Pohon keputusan tiga cabang beserta contoh masalah untuk tiap cabang</li>
    <li>Pemeriksaan bahwa alat yang dipilih memberi jawaban yang dapat diverifikasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pohon keputusan alat adalah urutan pertanyaan yang menuntun pemilihan metode: tanpa kendala memakai prosedur selang tertutup Bab 4, dengan kendala yang dapat diselesaikan memakai substitusi Bab 14, dan dengan kendala yang tidak dapat diselesaikan memakai pengali Lagrange Bab 15.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tanyakan apakah ada kendala, lalu bila ada tanyakan apakah kendala dapat diselesaikan terhadap satu peubah, kemudian pilih alat yang sesuai dan jalankan, misalnya kotak bervolume tetap memakai substitusi, sedangkan kendala x³ + y³ + xy = 4 memakai Lagrange.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: masalah kemasan Bab 13 memakai substitusi karena volumenya dapat diselesaikan, sedangkan masalah x²y dengan x + y = 6 dapat diselesaikan dengan keduanya dan memberi jawaban sama. Latihan: tentukan alat untuk memaksimumkan x·y dengan kendala x² + y³ = 9 dan sebutkan alasannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pohon keputusan ini hanya memuat tiga alat pada buku ini; masalah dengan kendala pertidaksamaan dan peubah lebih dari dua tidak diselesaikan di rumpun ini dan menjadi bahan Buku 18 Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum jalur Bab 4, Bab 14, dan Bab 15, dan menjadi panduan kerja studi kasus Subbab E. Sumber: Nocedal dan Wright, *Numerical Optimization* 2e, Springer (2006), Bab 12 pemilihan metode menurut bentuk kendala.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai Lagrange untuk masalah tanpa kendala, sehingga pengali yang diperkenalkan tidak mempunyai arti apa pun.</p>

  </details>

  <details>
  <summary><h3>D. Membaca hasil optimasi dengan alat teknologi secara kritis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai tabel atau grafik bantuan sebagai pemeriksa hasil turunan, sekaligus mengenali batas ketelitian alat itu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan hasil turunan dengan tabel nilai fungsi di sekitar titik kritis</li>
    <li>Batas ketelitian tampilan grafik dan risiko kehilangan titik yang berdekatan</li>
    <li>Contoh titik kritis yang berdekatan pada fungsi berosilasi cepat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Alat bantu hitung adalah tabel, lembar hitung, atau grafik yang dipakai memeriksa hasil, bukan menggantikan turunan. Ketelitian tampilannya terbatas pada jarak antartitik yang digambarkan atau antarbaris tabel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung titik kritis secara analitis, lalu periksa nilai fungsi di beberapa titik di sekitarnya melalui tabel, kemudian bandingkan dengan tampilan grafik dan curigai perbedaan yang besar, misalnya f(x) = x + 0,1 sin 20x memuat titik kritis sekitar 7,1 dan 7,4.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada f(x) = x² − 4x + 3, tabel nilai di x = 1,9; 2; 2,1 memberi 2,01; 2; 2,01 sehingga x = 2 memang minimum. Latihan: periksa titik kritis f(x) = x³ − 3x dengan tabel nilai di sekitar x = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berbatas pada pemeriksaan berangka sederhana; analisis ketelitian alat dan galat pembulatan lanjut menjadi bahan Buku 08 Bab 14, dan penggambaran grafik terperinci menjadi milik Buku 06 Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan gagasan pemeriksaan silang yang sudah dipakai pada Bab 6 Subbab B dan Bab 17 Subbab D. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §3.2 penggunaan teknologi pada analisis fungsi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan titik kritis tidak ada karena grafiknya tampak datar, padahal dua titik kritis berdekatan dapat menyatu dalam satu piksel tampilan.</p>

  </details>

  <details>
  <summary><h3>E. Studi kasus terpadu: kemasan, keuntungan, dan ketahanan dalam satu soal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan satu kasus yang menuntut tiga alat sekaligus, yaitu optimasi berkendala, optimasi penerimaan atau keuntungan, dan analisis sensitivitas, lalu menyusun laporannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumusan kasus: kemasan bervolume tetap yang juga harus lulus batas bahan dan batas tinggi</li>
    <li>Tahap kedua: penentuan harga jual yang memaksimumkan keuntungan pada biaya kemasan hasil tahap pertama</li>
    <li>Tahap ketiga: pengujian ketahanan jawaban terhadap kenaikan biaya bahan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Studi kasus terpadu adalah soal yang jawabannya hanya diperoleh setelah beberapa alat dipakai berurutan, dan setiap tahapnya menjadi masukan bagi tahap berikutnya. Pada kasus ini tahap pertama menetapkan biaya bahan, tahap kedua menetapkan harga, dan tahap ketiga menguji ketahanan keduanya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama selesaikan optimasi kemasan untuk memperoleh luas bahan minimum, lalu ubah luas itu menjadi biaya dan susun fungsi keuntungan terhadap harga, kemudian cari harga optimum, dan terakhir uji ketahanannya, misalnya volume 1.000 cm³ memberi bahan sekitar 554 cm² pada bentuk silinder dan harga optimum mengikuti model permintaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kemasan silinder bervolume 1.000 cm³ memerlukan bahan sekitar 554 cm² pada r ≈ 5,42 cm; bila biaya bahan Rp2 per cm², biaya kemasannya sekitar Rp1.108, dan dengan biaya lain Rp4.000 per unit serta permintaan q = 200 − 4p diperoleh harga optimum sekitar Rp27,6 per unit. Latihan: ulangi tahap ketiga dengan biaya bahan naik sepuluh persen dan sebutkan pergeseran harga optimumnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus ini memakai model linear sederhana untuk biaya dan permintaan; model nyata dengan pajak, diskon kuantitas, dan kapasitas gudang menjadi bahan Bab 19 serta cabang ekonomi, dan tidak dikerjakan di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Studi kasus ini merangkum Bab 7, Bab 9, Bab 10, dan Bab 19 sekaligus, dan menutup buku dengan pola kerja yang dapat diulang pada masalah lain. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.7 masalah terapan gabungan sebagai penutup bab optimasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengerjakan tahap kedua dengan biaya kemasan yang belum dioptimalkan, sehingga harga optimumnya dihitung dari biaya yang lebih tinggi daripada yang seharusnya.</p>

  </details>

</details>
