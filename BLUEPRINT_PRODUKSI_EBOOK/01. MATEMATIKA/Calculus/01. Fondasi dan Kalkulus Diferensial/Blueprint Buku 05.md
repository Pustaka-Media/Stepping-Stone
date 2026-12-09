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

</details>
